#!/usr/bin/env python3
"""R4: lealtad intermedia en E6. R5: tamaño de población (800 frente a 3000 adultos) en la descomposición de canales.
    python robustez2.py R4 R5  ->  resultados_articulo/robustez_R4.json, robustez_R5.json y CSV individuales"""
import sys, json, csv
import numpy as np
from concurrent.futures import ProcessPoolExecutor
from simpol import Sociedad, Parametros
W = dict(estado_bienestar=True, restriccion_credito=True)
R4 = {f"equal vote, loyalty {l:g}": dict(W, clientelismo=l) for l in (0.0, 0.5, 1.0, 1.5, 2.0, 2.5, 3.0, 4.0)}
R5 = {f"{n} adults, {e}": dict(n_inicial=n, poblacion_max=8 * n, n_empresas=40, **c)
      for n in (800, 3000) for e, c in (("no money", dict(poder_dinero=0.0)), ("electoral only", dict(poder_dinero=2.0, canal_captura=False)),
                                        ("capture only", dict(poder_dinero=2.0, canal_agenda=False, canal_persuasion=False)), ("all three", dict(poder_dinero=2.0)))}
MET = ["consumo_mediano", "bienestar", "top1_riqueza", "hhi", "captura", "tasa_actividad", "prestaciones_pib", "gasto_infra", "gasto_educacion", "confianza"]
B = {"R4": (R4, 40), "R5": (R5, 16)}
def run(a):
    c, sd = a; s = Sociedad(Parametros(**c, semilla=sd)); h = s.simular(200)
    d = {k: float(np.mean([f[k] for f in h[-20:]])) for k in MET}
    d["gana_electoralista"] = sum(e.get("programa") == "electoralista" for e in s.eventos)
    return d
if __name__ == "__main__":
    rng = np.random.default_rng(0)
    for b in sys.argv[1:]:
        esc, S = B[b]
        with ProcessPoolExecutor(2) as ex: r = list(ex.map(run, [(c, sd) for c in esc.values() for sd in range(S)], chunksize=2))
        out = {}
        with open(f"resultados_articulo/robustez_{b}_individual.csv", "w", newline="") as f:
            w = csv.writer(f); w.writerow(["escenario", "semilla"] + MET + ["gana_electoralista"])
            for i, n in enumerate(esc):
                x = r[i * S:(i + 1) * S]; out[n] = {"semillas": S}
                for k in MET + ["gana_electoralista"]:
                    v = np.array([q[k] for q in x]); bs = rng.choice(v, (2000, S)).mean(1)
                    out[n][k] = [round(float(v.mean()), 4), round(float(np.percentile(bs, 2.5)), 4), round(float(np.percentile(bs, 97.5)), 4)]
                for sd, q in enumerate(x): w.writerow([n, sd] + [q[k] for k in MET + ["gana_electoralista"]])
                o = out[n]; print(f"  {n:32s} consumo {o['consumo_mediano'][0]:6.1f} [{o['consumo_mediano'][1]:.1f},{o['consumo_mediano'][2]:.1f}] bienestar {o['bienestar'][0]:.2f} top1 {o['top1_riqueza'][0]:.3f} HHI {o['hhi'][0]:.2f} activ {o['tasa_actividad'][0]:.3f} infra {o['gasto_infra'][0]:.2f} elect {o['gana_electoralista'][0]:.2f}", flush=True)
        json.dump(out, open(f"resultados_articulo/robustez_{b}.json", "w"), indent=1)
