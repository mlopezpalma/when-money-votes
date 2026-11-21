#!/usr/bin/env python3
"""N01 (segunda revisión, 21-11-2026): separar la LEALTAD (término de utilidad) de la PLATAFORMA electoralista (menú).
En E6 y E7 pasar de lambda = 0 a lambda > 0 activaba las dos cosas. Aquí se cruzan: lealtad {0, 3} x plataforma {no, sí}.
Mismas semillas 0-39 y configuraciones que articulo2.py. Ejecución NUEVA, no prerregistrada.
Guarda además los promedios de 200 años que sustituyen al diagnóstico de 24 semillas que no se había archivado.
Salida: resultados_articulo/n01_individual.csv y n01.json."""
import csv, json
import numpy as np
from concurrent.futures import ProcessPoolExecutor
from simpol import Sociedad, Parametros
W = dict(estado_bienestar=True, restriccion_credito=True); L = dict(W, crecimiento_ptf=0.004, deuda_publica=True)
def cruce(base):
    return {"lealtad 0, sin plataforma": dict(base, clientelismo=0.0, plataforma_electoral=False), "lealtad 0, con plataforma": dict(base, clientelismo=0.0, plataforma_electoral=True),
            "lealtad 3, sin plataforma": dict(base, clientelismo=3.0, plataforma_electoral=False), "lealtad 3, con plataforma": dict(base, clientelismo=3.0, plataforma_electoral=True)}
B = {"E6 voto igual": cruce(W), "E6 voto por impuestos": cruce(dict(W, tipo_voto="impuestos_puro")), "E7 deuda": cruce(L)}
B["E7 deuda"]["sin deuda"] = dict(W, crecimiento_ptf=0.004)
MED = ["prestaciones_pib", "presion_fiscal", "edad_jubilacion", "tasa_actividad", "gasto_educacion", "gasto_infra", "gasto_transferencias", "inactivos_con_subsidio", "deuda_pib"]
S = 40

def run(a):
    b, n, sd = a; s = Sociedad(Parametros(**B[b][n], semilla=sd)); h = s.simular(200); cm = np.array([f["consumo_mediano"] for f in h])
    el = [e for e in s.eventos if e["evento"] == "cambio_politica"]
    return [b, n, sd, float(cm[-20:].mean()), float(np.mean(np.log(cm[20:]))), sum(e["evento"] == "impago" for e in s.eventos), sum(e["programa"] == "electoralista" for e in el),
            float(np.mean([f["ptf"] for f in h[-20:]])), float(np.mean([f["pib_pc"] for f in h[-20:]])), float(np.mean([f["tasa_actividad"] for f in h[-20:]]))] + [float(np.mean([f[k] for f in h])) for k in MED]

if __name__ == "__main__":
    with ProcessPoolExecutor(2) as ex: r = list(ex.map(run, [(b, n, sd) for b in B for n in B[b] for sd in range(S)], chunksize=4))
    cols = ["bloque", "escenario", "semilla", "consumo_mediano", "log_consumo_periodo", "impagos", "gana_electoralista", "ptf_final", "pib_pc_final", "actividad_final"] + [k + "_media200" for k in MED]
    with open("resultados_articulo/n01_individual.csv", "w", newline="") as f: w = csv.writer(f); w.writerow(cols); w.writerows(r)
    idx = np.random.default_rng(20261120).integers(0, S, (20000, S)); out = {}
    def col(b, n, j): return np.array([q[j] for q in r if q[0] == b and q[1] == n])
    def par(x, log):
        bs = x[idx].mean(1); m, lo, hi = x.mean(), *np.percentile(bs, [2.5, 97.5])
        if log: m, lo, hi = np.exp(m) - 1, np.exp(lo) - 1, np.exp(hi) - 1
        return [round(float(m), 4), round(float(lo), 4), round(float(hi), 4)]
    for b in B:
        o = {}; j = 4 if b.startswith("E7") else 3; f = (lambda v: v) if j == 4 else np.log
        y = {n: f(col(b, n, j)) for n in B[b]}; a00, a01, a10, a11 = (y[k] for k in list(cruce({})))
        o["medias"] = {n: {c: round(float(col(b, n, k).mean()), 4) for k, c in enumerate(cols) if k >= 3} for n in B[b]}
        o["contrastes relativos"] = {"plataforma sola (0,sí - 0,no)": par(a01 - a00, True), "lealtad sola (3,no - 0,no)": par(a10 - a00, True),
                                     "lealtad con el mismo menú (3,sí - 0,sí)": par(a11 - a01, True), "intervención conjunta (3,sí - 0,no)": par(a11 - a00, True),
                                     "interacción (dif. de logaritmos)": par((a11 - a01) - (a10 - a00), False)}
        if b.startswith("E7"):
            o["contrastes relativos"]["deuda sola (0,no - sin deuda)"] = par(a00 - y["sin deuda"], True)
            n = {k: col(b, k, 5) for k in B[b]}
            o["impagos"] = {"eventos": {k: int(v.sum()) for k, v in n.items()}, "lealtad con el mismo menú, por ejecución": par(n["lealtad 3, con plataforma"] - n["lealtad 0, con plataforma"], False),
                            "plataforma sola, por ejecución": par(n["lealtad 0, con plataforma"] - n["lealtad 0, sin plataforma"], False), "conjunta, por ejecución": par(n["lealtad 3, con plataforma"] - n["lealtad 0, sin plataforma"], False)}
        out[b] = o
    json.dump(out, open("resultados_articulo/n01.json", "w"), indent=1, ensure_ascii=False)
    for b in out: print(b, json.dumps(out[b]["contrastes relativos"], ensure_ascii=False), out[b].get("impagos", ""))
