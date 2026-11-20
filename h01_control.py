#!/usr/bin/env python3
"""H01 (revisión independiente, 20-11-2026): control de la cuarta ruta de kappa (voz -> confianza -> participación).
Cinco condiciones con las mismas 40 semillas y medida que E2. Ejecución NUEVA, no prerregistrada.
Salida: resultados_articulo/h01_individual.csv y h01.json (contrastes pareados, bootstrap de semillas, B=20000, semilla 20261120)."""
import json, csv
import numpy as np
from concurrent.futures import ProcessPoolExecutor
from simpol import Sociedad, Parametros
C = {"Y0": dict(poder_dinero=0.0),
     "YV": dict(poder_dinero=2.0, canal_agenda=False, canal_persuasion=False, canal_captura=False),
     "YVC": dict(poder_dinero=2.0, canal_agenda=False, canal_persuasion=False, canal_captura=True),
     "YVE": dict(poder_dinero=2.0, canal_agenda=True, canal_persuasion=True, canal_captura=False),
     "YTodos": dict(poder_dinero=2.0)}
MET = ("consumo_mediano", "confianza", "hhi", "captura", "antimonopolio", "congruencia", "top1_riqueza", "gini_riqueza", "pib_pc", "imp_capital", "presion_fiscal", "gasto_transferencias")
S = 40

def run(a):
    n, sd = a; h = Sociedad(Parametros(**C[n], semilla=sd)).simular(200)
    return [n, sd] + [float(np.mean([f.get(m, np.nan) for f in h[-20:]])) for m in MET]

if __name__ == "__main__":
    with ProcessPoolExecutor(2) as ex: r = list(ex.map(run, [(n, sd) for n in C for sd in range(S)], chunksize=4))
    with open("resultados_articulo/h01_individual.csv", "w", newline="") as f:
        w = csv.writer(f); w.writerow(["condicion", "semilla"] + list(MET)); w.writerows(r)
    y = {n: np.array([q[2:] for q in r if q[0] == n]) for n in C}
    rng = np.random.default_rng(20261120); idx = rng.integers(0, S, (20000, S)); out = {"medias": {}, "contrastes_consumo": {}}
    for n in C: out["medias"][n] = {m: round(float(np.nanmean(y[n][:, j])), 4) for j, m in enumerate(MET)}
    for a, b in (("YV", "Y0"), ("YVC", "YV"), ("YVE", "YV"), ("YTodos", "Y0"), ("YVC", "YVE"), ("YTodos", "YVC"), ("YVC", "Y0"), ("YVE", "Y0")):
        d = y[a][:, 0] - y[b][:, 0]; bs = d[idx].mean(1)
        out["contrastes_consumo"][f"{a}-{b}"] = [round(float(d.mean()), 2), round(float(np.percentile(bs, 2.5)), 2), round(float(np.percentile(bs, 97.5)), 2)]
    json.dump(out, open("resultados_articulo/h01.json", "w"), indent=1); print(json.dumps(out, indent=1))
