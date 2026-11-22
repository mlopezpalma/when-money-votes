#!/usr/bin/env python3
"""Construye el manuscrito (Markdown, Word y PDF) a partir del Markdown exportado del documento de trabajo.
    python construir_manuscrito.py export.md carpeta_salida [--anonimo]
Sustituye los marcadores de figura por los PNG de resultados_articulo/figuras, quita la línea de fecha/autor del
editor y la sección de notas internas, y convierte la ecuación a formato matemático. Requiere pandoc y LibreOffice."""
import sys, re, os, subprocess, shutil
src, out = sys.argv[1], sys.argv[2]; anon = "--anonimo" in sys.argv
AQUI = os.path.dirname(os.path.abspath(__file__)); FIG = os.path.join(AQUI, "resultados_articulo", "figuras")
F = {"Figure 1": "fig1_dial.png", "Figure 2": "fig2_series.png", "Figure 3": "fig3_channels.png", "Figure 4": "fig4_reversibility.png",
     "Figure 5": "fig5_global.png", "Figure 5b": "fig5b_global_10seeds.png", "Figure 6": "fig6_voting.png"}
md = open(src, encoding="utf-8").read()
md = re.sub(r"\n[A-Z][a-z]{2} \d{1,2}, \d{4} · @.*?\n", "\n", md, count=1)                 # línea de fecha y mención del editor
md = md.split("## Notas para el autor")[0].rstrip() + "\n"                                  # notas internas fuera
md = md.replace("\\\\[", "[").replace("\\\\]", "]").replace("\\[", "[").replace("\\]", "]").replace("&#91;", "[")
os.makedirs(out, exist_ok=True)
for k in sorted(F, key=len, reverse=True):
    shutil.copy(os.path.join(FIG, F[k]), os.path.join(out, F[k]))
    md = md.replace(f"[image: {k}]", f"![]({F[k]}){{width=100%}}")
def vis_txt(x): return re.sub(r"\]\(.*?\)", "", x)

def _anchos(m):
    """Reparte el ancho de las columnas según el contenido (pandoc usa el número de guiones de la fila separadora)."""
    filas = [l for l in m.group(0).strip("\n").split("\n")]
    cel = [[c.strip() for c in f.strip().strip("|").split("|")] for f in filas]
    n = len(cel[0])
    if any(len(c) != n for c in cel): return m.group(0)
    vis = lambda s: len(re.sub(r"\]\(.*?\)", "", s))
    w = [max(14, min(34, max(vis(c[j]) for i, c in enumerate(cel) if i != 1))) for j in range(n)]
    tok = [max(len(t) for i, c in enumerate(cel) if i != 1 for t in vis_txt(c[j]).split() or [""]) for j in range(n)]
    w = [max(x, 1.6 * t + 4) for x, t in zip(w, tok)]      # ninguna palabra o cifra partida
    w = [max(x, 0.14 * sum(w)) for x in w]                 # ninguna columna por debajo del 14 % del ancho
    filas[1] = "|" + "|".join("-" * max(3, round(100 * x / sum(w))) for x in w) + "|"
    return "\n".join(filas) + "\n"
md = re.sub(r"(?:^\|.*\|[ ]*\n){3,}", _anchos, md, flags=re.M)
def _ecuacion(m):
    """LibreOffice sin interfaz no dibuja las fórmulas de Word en el PDF (queda un hueco: incidencia H05 de la revisión).
    La ecuación se escribe como texto con superíndices y subíndices de pandoc, que sí salen en Word y en PDF."""
    tex = m.group(1)
    sub = [(r"\\tfrac\{1\}\{2\}", "½"), (r"\\frac\{([^{}]*)\}\{([^{}]*)\}", r"\1/\2"), (r"\\left|\\right|\\!|\\,", ""), (r"\\varepsilon", "ε"), (r"\\ell", "ℓ"),
           (r"\\min", "min"), (r"\^\{([^{}]*)\}", r"^\1^"), (r"_\{([^{}]*)\}", r"~\1~"), (r"\s+", " ")]
    out = []
    for parte in tex.split("\\qquad"):
        for a, b in sub: parte = re.sub(a, b, parte)
        out.append(parte.strip().rstrip(",").strip().replace("-", "−").replace("A L", "A · L").replace("^K", "^ · K").replace("^R", "^ · R").replace("^ (", "^ · (").replace("½ ε m", "½ · ε · m"))
    assert "\\" not in "".join(out), out
    return "\n\n".join("> " + o for o in out)
md = re.sub(r"```latex\n(.*?)\n```", _ecuacion, md, flags=re.S)
if anon:
    md = re.sub(r"\nManuel López Palma,.*?\n", "\n[Author details removed for peer review]\n", md, count=1)
    md = md.replace("will be deposited in the CoMSES Computational Model Library on submission", "are provided to reviewers as an anonymised supplementary archive and will be deposited in a public model library on acceptance")
    assert "López" not in md and "UPC" not in md and "Catalunya" not in md, "quedan datos del autor"
nombre = "manuscrito_anonimo" if anon else "manuscrito"
open(os.path.join(out, nombre + ".md"), "w", encoding="utf-8").write(md)
subprocess.run(["pandoc", nombre + ".md", "-o", nombre + ".docx", "--from", "markdown+pipe_tables+tex_math_dollars", "--resource-path", "."], cwd=out, check=True)
def _figura_con_su_pie(docx):
    """Marca «conservar con el siguiente» en cada párrafo que contiene una figura, para que no se separe de su pie (tercera revisión)."""
    import zipfile, shutil
    tmp = docx + ".tmp"; zin = zipfile.ZipFile(docx); zout = zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED)
    def marca(m):
        par = m.group(0)
        if "<w:drawing" not in par or "<w:keepNext" in par: return par
        return par.replace("<w:pPr>", "<w:pPr><w:keepNext/>", 1) if "<w:pPr>" in par else re.sub(r"(<w:p(?: [^>]*)?>)", r"\1<w:pPr><w:keepNext/></w:pPr>", par, count=1)
    for it in zin.infolist():
        d = zin.read(it.filename)
        if it.filename == "word/document.xml": d = re.sub(r"<w:p[ >].*?</w:p>", marca, d.decode("utf-8"), flags=re.S).encode("utf-8")
        if not it.filename.endswith("/"): zout.writestr(it, d)
    zout.close(); zin.close(); shutil.move(tmp, docx)
_figura_con_su_pie(os.path.join(out, nombre + ".docx"))
subprocess.run(["soffice", "--headless", "--convert-to", "pdf", nombre + ".docx"], cwd=out, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
print("ok", os.path.join(out, nombre + ".pdf"), len(md.split()), "palabras")
