#!/usr/bin/env python3
"""Índices de Sobol del efecto del dinero (log del cociente de consumo mediano, kappa = 2 sobre kappa = 0).
Muestreo de Saltelli con secuencia de Sobol: N puntos base, matrices A, B y A_B^(i). Reanudable.
    python sobol.py ejecutar [N]     # (D + 2) * N puntos x 2 kappas x 2 semillas
    python sobol.py analizar"""
import sys, csv, os, json
import numpy as np
from scipy.stats import qmc
from concurrent.futures import ProcessPoolExecutor
from simpol import Sociedad, Parametros
from articulo import RANGOS
P = list(RANGOS); D = len(P); OUT = "resultados_articulo/sobol_individual.csv"; SEM = (0, 1)


def diseno(N):
    u = qmc.Sobol(d=2 * D, scramble=True, seed=2026).random(N)
    lo = np.array([RANGOS[p][0] for p in P]); hi = np.array([RANGOS[p][1] for p in P])
    A, B = lo + u[:, :D] * (hi - lo), lo + u[:, D:] * (hi - lo)
    mats = {"A": A, "B": B}
    for i in range(D):
        M = A.copy(); M[:, i] = B[:, i]; mats[f"AB{i}"] = M
    return mats


def run(a):
    m, j, x, k, sd = a
    h = Sociedad(Parametros(**dict(zip(P, map(float, x))), poder_dinero=k, semilla=sd)).simular(200)
    return [m, j, k, sd, round(float(np.mean([f["consumo_mediano"] for f in h[-20:]])), 5), round(float(np.mean([f["hhi"] for f in h[-20:]])), 5)]


def ejecutar(N):
    mats = diseno(N); hechas = set()
    if os.path.exists(OUT):
        for r in csv.reader(open(OUT)):
            if r and r[0] != "matriz": hechas.add((r[0], int(r[1]), float(r[2]), int(r[3])))
    else:
        csv.writer(open(OUT, "w", newline="")).writerow(["matriz", "fila", "kappa", "semilla", "consumo_mediano", "hhi"])
    t = [(m, j, M[j], k, sd) for m, M in mats.items() for j in range(N) for k in (0.0, 2.0) for sd in SEM if (m, j, k, sd) not in hechas]
    print(len(t), "simulaciones pendientes", flush=True)
    with ProcessPoolExecutor(2) as ex, open(OUT, "a", newline="") as f:
        w = csv.writer(f)
        for n, r in enumerate(ex.map(run, t, chunksize=8)):
            w.writerow(r)
            if n % 200 == 0: f.flush(); print(n, flush=True)


def analizar():
    c = {}
    for r in csv.DictReader(open(OUT)):
        c.setdefault((r["matriz"], int(r["fila"]), float(r["kappa"])), []).append(float(r["consumo_mediano"]))
    N = 1 + max(j for (m, j, k) in c if m == "A")
    y = lambda m: np.array([np.log(np.mean(c[(m, j, 2.0)]) / np.mean(c[(m, j, 0.0)])) for j in range(N)])
    fA, fB = y("A"), y("B"); fAB = [y(f"AB{i}") for i in range(D)]
    def indices(idx):
        a, b = fA[idx], fB[idx]; V = np.var(np.concatenate([a, b]), ddof=1)
        S1 = [float(np.mean(b * (fAB[i][idx] - a)) / V) for i in range(D)]
        ST = [float(0.5 * np.mean((a - fAB[i][idx]) ** 2) / V) for i in range(D)]
        return np.array(S1), np.array(ST)
    S1, ST = indices(np.arange(N)); rng = np.random.default_rng(0)
    bs = [indices(rng.integers(0, N, N)) for _ in range(2000)]
    b1 = np.array([x[0] for x in bs]); bt = np.array([x[1] for x in bs])
    out = {"N_base": N, "puntos": (D + 2) * N, "semillas_por_punto": len(SEM), "simulaciones": (D + 2) * N * 2 * len(SEM),
           "suma_primer_orden": round(float(S1.sum()), 3), "suma_total": round(float(ST.sum()), 3),
           "indices": {p: {"S1": [round(float(S1[i]), 3), round(float(np.percentile(b1[:, i], 2.5)), 3), round(float(np.percentile(b1[:, i], 97.5)), 3)],
                           "ST": [round(float(ST[i]), 3), round(float(np.percentile(bt[:, i], 2.5)), 3), round(float(np.percentile(bt[:, i], 97.5)), 3)]} for i, p in enumerate(P)}}
    json.dump(out, open("resultados_articulo/sobol.json", "w"), indent=1)
    print(json.dumps(out, indent=0))


if __name__ == "__main__":
    if sys.argv[1] == "ejecutar": ejecutar(int(sys.argv[2]) if len(sys.argv) > 2 else 64)
    else: analizar()
