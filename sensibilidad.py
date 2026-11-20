#!/usr/bin/env python3
"""Análisis de sensibilidad: ¿sobrevive el resultado central si cambian los supuestos?

Compara la democracia sin dinero (kappa=0) con la democracia del dinero (kappa=1.5)
moviendo cada supuesto a la mitad y a vez y media, de uno en uno.

    python sensibilidad.py --semillas 8 --anios 150
"""
import argparse, csv, os
from concurrent.futures import ProcessPoolExecutor
import numpy as np
from simpol import Sociedad, Parametros

SUPUESTOS = ["elasticidad_trabajo", "ventaja_riqueza", "rendimientos_escala", "elasticidad_demanda", "entrada_base",
             "evasion_max", "perdida_inseguridad", "crecimiento_ptf", "altruismo_medio", "sigma_habilidad",
             "herencia_habilidad", "legislatura"]


def _una(a):
    cambios, anios = a
    h = Sociedad(Parametros(**cambios)).simular(anios)
    fin = h[-20:]
    return [float(np.mean([f[k] for f in fin])) for k in ("consumo_mediano", "top1_riqueza", "hhi", "confianza")]


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--semillas", type=int, default=8)
    ap.add_argument("--anios", type=int, default=150)
    ap.add_argument("--salida", default="resultados")
    a = ap.parse_args()
    base = Parametros()
    casos = [("referencia", {})]
    for s in SUPUESTOS:
        v = getattr(base, s)
        for m in (0.5, 1.5):
            casos.append((f"{s} x{m}", {s: (max(1, int(round(v * m))) if isinstance(v, int) else v * m)}))
    tareas = [({**c, "poder_dinero": k, "semilla": sd}, a.anios) for _, c in casos for k in (0.0, 1.5)
              for sd in range(a.semillas)]
    with ProcessPoolExecutor() as ex:
        r = np.array(list(ex.map(_una, tareas))).reshape(len(casos), 2, a.semillas, 4).mean(2)
    os.makedirs(a.salida, exist_ok=True)
    with open(os.path.join(a.salida, "sensibilidad.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["supuesto", "consumo_mediano_dinero/sin_dinero", "top1_sin_dinero", "top1_con_dinero",
                    "hhi_sin_dinero", "hhi_con_dinero", "confianza_sin_dinero", "confianza_con_dinero"])
        for (n, _), x in zip(casos, r):
            fila = [n, x[1, 0] / x[0, 0], x[0, 1], x[1, 1], x[0, 2], x[1, 2], x[0, 3], x[1, 3]]
            w.writerow([fila[0]] + [f"{v:.3f}" for v in fila[1:]])
            print(f"{n:28s} consumo mediano x{fila[1]:.2f}   top1 {fila[2]:.2f} -> {fila[3]:.2f}   HHI {fila[4]:.2f} -> {fila[5]:.2f}")
