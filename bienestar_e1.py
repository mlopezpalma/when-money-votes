#!/usr/bin/env python3
"""E1 con otras dos medidas de nivel de vida (mismas semillas 0-39 que el artículo): consumo medio y `bienestar`
(media del log del consumo sobre la subsistencia). Salida: resultados_articulo/bienestar_e1.json y CSV individual."""
import json, csv
import numpy as np
from concurrent.futures import ProcessPoolExecutor
from simpol import Sociedad, Parametros
KS = (0.0, 0.5, 1.0, 2.0, 4.0); S = 40; MET = ("consumo_mediano", "consumo_medio", "bienestar", "gini_consumo", "pobreza_relativa")

def run(a):
    k, sd = a; h = Sociedad(Parametros(poder_dinero=k, semilla=sd)).simular(200)
    return [k, sd] + [float(np.mean([f[m] for f in h[-20:]])) for m in MET]

if __name__ == "__main__":
    with ProcessPoolExecutor(2) as ex: r = list(ex.map(run, [(k, sd) for k in KS for sd in range(S)], chunksize=4))
    with open("resultados_articulo/bienestar_e1_individual.csv", "w", newline="") as f:
        w = csv.writer(f); w.writerow(["kappa", "semilla"] + list(MET)); w.writerows(r)
    rng = np.random.default_rng(0); out = {}
    for k in KS:
        x = np.array([q[2:] for q in r if q[0] == k]); out[str(k)] = {}
        for j, m in enumerate(MET):
            b = rng.choice(x[:, j], (2000, S)).mean(1)
            out[str(k)][m] = [round(float(x[:, j].mean()), 3), round(float(np.percentile(b, 2.5)), 3), round(float(np.percentile(b, 97.5)), 3)]
    json.dump(out, open("resultados_articulo/bienestar_e1.json", "w"), indent=1); print(json.dumps(out))
