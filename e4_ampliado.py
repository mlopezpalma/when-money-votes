#!/usr/bin/env python3
"""E4 ampliado: los mismos 300 puntos del hipercubo latino, kappa = 0 y 2, con 10 semillas (0-9).
Reanudable: escribe cada simulación en resultados_articulo/e4_individual.csv y salta las ya hechas.
    python e4_ampliado.py [semilla_inicial semilla_final]"""
import sys, json, csv, os
import numpy as np
from concurrent.futures import ProcessPoolExecutor
from simpol import Sociedad, Parametros
OUT = "resultados_articulo/e4_individual.csv"
G = json.load(open("resultados_articulo/global.json")); P, X = G["params"], G["X"]


def run(a):
    i, k, sd = a
    h = Sociedad(Parametros(**dict(zip(P, X[i])), poder_dinero=k, semilla=sd)).simular(200)
    f = h[-20:]
    return [i, k, sd] + [round(float(np.mean([q[m] for q in f])), 5) for m in ("consumo_mediano", "top1_riqueza", "hhi", "captura", "gini_riqueza")]


if __name__ == "__main__":
    s0, s1 = (int(sys.argv[1]), int(sys.argv[2])) if len(sys.argv) > 2 else (0, 9)
    hechas = set()
    if os.path.exists(OUT):
        for r in csv.reader(open(OUT)):
            if r and r[0] != "punto": hechas.add((int(r[0]), float(r[1]), int(r[2])))
    else:
        csv.writer(open(OUT, "w", newline="")).writerow(["punto", "kappa", "semilla", "consumo_mediano", "top1_riqueza", "hhi", "captura", "gini_riqueza"])
    tareas = [(i, k, sd) for sd in range(s0, s1 + 1) for i in range(len(X)) for k in (0.0, 2.0) if (i, k, sd) not in hechas]
    print(len(tareas), "simulaciones pendientes", flush=True)
    with ProcessPoolExecutor(2) as ex, open(OUT, "a", newline="") as f:
        w = csv.writer(f)
        for n, r in enumerate(ex.map(run, tareas, chunksize=8)):
            w.writerow(r)
            if n % 200 == 0: f.flush(); print(n, flush=True)
