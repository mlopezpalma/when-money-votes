#!/usr/bin/env python3
"""R6 (confirmación de R1b), R7 (horizonte) y R8 (deuda y crecimiento). Ver docs/PREREGISTRO_ROBUSTEZ.md.
    python robustez3.py R6 R7 R8"""
import sys, json, csv
import numpy as np
from concurrent.futures import ProcessPoolExecutor
from simpol import Sociedad, Parametros
REF = dict(poder_dinero=2.0, canal_captura=False, menu_desregulador=True, donacion_beneficios=0.10)
R6 = {}
for psi in (0.5, 1.0, 1.5, 2.0):
    R6[f"psi={psi:g} | no money"] = dict(rendimientos_escala=psi, poder_dinero=0.0)
    R6[f"psi={psi:g} | capture only"] = dict(rendimientos_escala=psi, poder_dinero=2.0, canal_agenda=False, canal_persuasion=False)
    for m in (1, 2, 3):
        R6[f"psi={psi:g} | electoral reinforced, persuasion x{m}"] = dict(REF, rendimientos_escala=psi, fuerza_persuasion=0.35 * m)
# R6c (revisión H01, ejecución nueva del 20-11-2026, NO prerregistrada): control de la ruta de voz en la rejilla de R6
R6c = {}
for psi in (0.5, 1.0, 1.5, 2.0):
    R6c[f"psi={psi:g} | voice only"] = dict(rendimientos_escala=psi, poder_dinero=2.0, canal_agenda=False, canal_persuasion=False, canal_captura=False)
    R6c[f"psi={psi:g} | voice only, dereg. menu"] = dict(rendimientos_escala=psi, poder_dinero=2.0, canal_agenda=False, canal_persuasion=False, canal_captura=False, menu_desregulador=True)
R7 = {"no money": dict(poder_dinero=0.0), "electoral only": dict(poder_dinero=2.0, canal_captura=False),
      "capture only": dict(poder_dinero=2.0, canal_agenda=False, canal_persuasion=False), "all three": dict(poder_dinero=2.0)}
W = dict(estado_bienestar=True, restriccion_credito=True)
R8 = {}
for g in (0.004, 0.008, 0.012, 0.020):
    R8[f"g={g:g} | no debt"] = dict(W, crecimiento_ptf=g)
    R8[f"g={g:g} | debt"] = dict(W, crecimiento_ptf=g, deuda_publica=True)
    R8[f"g={g:g} | debt, loyalty 3"] = dict(W, crecimiento_ptf=g, deuda_publica=True, clientelismo=3.0)
B = {"R6": (R6, 30, 100, 200), "R6c": (R6c, 30, 100, 200), "R7": (R7, 30, 0, 300), "R8": (R8, 30, 0, 200)}


def run(a):
    c, sd, T = a
    s = Sociedad(Parametros(**c, semilla=sd)); h = s.simular(T)
    cm = np.array([f["consumo_mediano"] for f in h]); m = lambda k, a, b: float(np.mean([f[k] for f in h[a:b]]))
    d = {"consumo_mediano": m("consumo_mediano", -20, None), "top1_riqueza": m("top1_riqueza", -20, None), "hhi": m("hhi", -20, None),
         "antimonopolio": m("antimonopolio", -20, None), "bienestar": m("bienestar", -20, None),
         "log_consumo_periodo": float(np.mean(np.log(cm[20:]))), "impagos": s.impagos, "deuda_pib": m("deuda_pib", -20, None),
         "crecimiento": float(np.log(h[-1]["pib_pc"] / h[99]["pib_pc"]) / (len(h) - 100))}
    for y in (100, 200, 300):
        if len(h) >= y: d[f"consumo_{y}"] = m("consumo_mediano", y - 20, y)
    return d


if __name__ == "__main__":
    rng = np.random.default_rng(0)
    for b in sys.argv[1:]:
        esc, S, s0, T = B[b]
        with ProcessPoolExecutor(2) as ex: r = list(ex.map(run, [(c, s0 + sd, T) for c in esc.values() for sd in range(S)], chunksize=4))
        claves = sorted(r[0]); out = {}
        with open(f"resultados_articulo/robustez_{b}_individual.csv", "w", newline="") as f:
            w = csv.writer(f); w.writerow(["escenario", "semilla"] + claves)
            for i, n in enumerate(esc):
                x = r[i * S:(i + 1) * S]; out[n] = {"semillas": S, "_log": [q["log_consumo_periodo"] for q in x]}
                for k in claves:
                    v = np.array([q[k] for q in x], float); bs = rng.choice(v, (2000, S)).mean(1)
                    out[n][k] = [round(float(v.mean()), 4), round(float(np.percentile(bs, 2.5)), 4), round(float(np.percentile(bs, 97.5)), 4)]
                for sd, q in enumerate(x): w.writerow([n, s0 + sd] + [q[k] for k in claves])
        if b == "R8":
            for n, o in out.items():
                base = np.mean(out[n.split(" | ")[0] + " | no debt"]["_log"]); lv = np.array(o["_log"]) - base; bs = rng.choice(lv, (2000, S)).mean(1)
                o["consumo_periodo_vs_sin_deuda"] = [round(float(np.exp(lv.mean()) - 1), 4), round(float(np.exp(np.percentile(bs, 2.5)) - 1), 4), round(float(np.exp(np.percentile(bs, 97.5)) - 1), 4)]
        for o in out.values(): o.pop("_log")
        json.dump(out, open(f"resultados_articulo/robustez_{b}.json", "w"), indent=1)
        print("==", b, flush=True)
        for n, o in out.items():
            c = o["consumo_mediano"]
            extra = (f" a100 {o['consumo_100'][0]:.2f} a200 {o['consumo_200'][0]:.1f} [{o['consumo_200'][1]:.1f},{o['consumo_200'][2]:.1f}] a300 {o['consumo_300'][0]:.0f} [{o['consumo_300'][1]:.0f},{o['consumo_300'][2]:.0f}]" if b == "R7"
                     else f" periodo {o['consumo_periodo_vs_sin_deuda']} deuda {o['deuda_pib'][0]:.2f} impagos {o['impagos'][0]:.2f} crec {100*o['crecimiento'][0]:.2f}%" if b == "R8" else f" antimon {o['antimonopolio'][0]:.2f} HHI {o['hhi'][0]:.2f} top1 {o['top1_riqueza'][0]:.2f}")
            print(f"  {n:46s} consumo {c[0]:6.1f} [{c[1]:.1f},{c[2]:.1f}]{extra}", flush=True)
