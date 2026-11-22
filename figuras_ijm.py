#!/usr/bin/env python3
"""Figuras con el formato del International Journal of Microsimulation (texto sans de 9 pt a tamaño real, ancho de 5,27 pulgadas).
    python figuras_ijm.py        ->  resultados_articulo/figuras_ijm/*.png
No ejecuta simulaciones ni cambia ningún dato: vuelve a ejecutar los tres scripts de análisis que dibujan las figuras
(analiza_articulo.py, analiza_e4.py, figuras_v3.py) en una copia temporal, cambiando solo la disposición de los paneles
(apilados en vez de en fila), el tamaño de la figura y la tipografía. Los datos y los cálculos son los de esos scripts."""
import os, sys, shutil, tempfile, runpy, textwrap
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt, matplotlib.text, matplotlib.figure, matplotlib.legend

AQUI = os.path.dirname(os.path.abspath(__file__)); DEST = os.path.join(AQUI, "resultados_articulo", "figuras_ijm")
ANCHO = 5.27
DISPOSICION = {(1, 4): ((2, 2), (ANCHO, 4.4)), (1, 2): ((2, 1), (ANCHO, 5.0)), (1, 3): ((3, 1), (ANCHO, 7.3)), (3, 1): ((3, 1), (ANCHO, 7.5))}
_subplots, _savefig = plt.subplots, matplotlib.figure.Figure.savefig

def subplots(nrows=1, ncols=1, **kw):
    (r, c), tam = DISPOSICION[(nrows, ncols)]
    kw.pop("gridspec_kw", None); kw["figsize"] = tam
    plt.rcParams.update({"font.size": 9, "font.family": "Liberation Sans"})
    fig, ax = _subplots(r, c, **kw)
    return fig, ax.ravel()

def savefig(self, ruta, *a, **kw):
    for t in self.findobj(matplotlib.text.Text):
        t.set_fontfamily("Liberation Sans"); t.set_fontsize(9)
    for eje in self.axes:
        if len(eje.get_title()) > 50 and "\n" not in eje.get_title(): eje.set_title(textwrap.fill(eje.get_title(), 44), fontsize=9)
    for leg in self.findobj(matplotlib.legend.Legend):
        for t in leg.get_texts(): t.set_fontsize(8)
    self.tight_layout()
    kw["dpi"] = 300
    return _savefig(self, ruta, *a, **kw)

plt.subplots = subplots; matplotlib.figure.Figure.savefig = savefig
tmp = tempfile.mkdtemp(prefix="simpol_fig_")
try:
    shutil.copytree(os.path.join(AQUI, "resultados_articulo"), os.path.join(tmp, "resultados_articulo"), ignore=shutil.ignore_patterns("figuras_ijm"))
    os.chdir(tmp); sys.argv = ["x", "silencio"]
    sal = sys.stdout; sys.stdout = open(os.devnull, "w")
    runpy.run_path(os.path.join(AQUI, "analiza_articulo.py"), run_name="__main__")
    runpy.run_path(os.path.join(AQUI, "analiza_e4.py"), run_name="__main__")
    fuente = open(os.path.join(AQUI, "figuras_v3.py"), encoding="utf-8").read()
    assert fuente.count("etiquetas=(i == 0)") == 1                      # con paneles apilados, cada panel lleva sus rótulos
    exec(compile(fuente.replace("etiquetas=(i == 0)", "etiquetas=True"), "figuras_v3.py", "exec"), {"__name__": "__main__"})
    sys.stdout = sal
    os.makedirs(DEST, exist_ok=True)
    for f in sorted(os.listdir(os.path.join(tmp, "resultados_articulo", "figuras"))):
        if f.endswith(".png"): shutil.copy(os.path.join(tmp, "resultados_articulo", "figuras", f), os.path.join(DEST, f)); print("ok", f)
finally:
    os.chdir(AQUI); shutil.rmtree(tmp, ignore_errors=True)
