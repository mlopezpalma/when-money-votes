#!/usr/bin/env python3
"""Pruebas de robustez R1-R3 (ver docs/PREREGISTRO_ROBUSTEZ.md).
    python robustez.py R1 R2 R3   ->  resultados_articulo/robustez_*.json y robustez_individual.csv"""
import sys, json, os, csv
import numpy as np
from concurrent.futures import ProcessPoolExecutor
from simpol import Sociedad, Parametros

MET = ["consumo_mediano", "bienestar", "pib_pc", "top1_riqueza", "gini_riqueza", "hhi", "captura", "confianza", "congruencia",
       "antimonopolio", "imp_capital", "presion_fiscal", "gasto_transferencias"]
OUT = "resultados_articulo"
EL = dict(poder_dinero=2.0, canal_captura=False)
R1 = {"no money (kappa=0)": dict(poder_dinero=0.0),
      "electoral, original": dict(EL),
      "+ deregulation platform": dict(EL, menu_desregulador=True),
      "+ donations from profits": dict(EL, donacion_beneficios=0.10),
      "+ both": dict(EL, menu_desregulador=True, donacion_beneficios=0.10),
      "+ both, persuasion x3": dict(EL, menu_desregulador=True, donacion_beneficios=0.10, fuerza_persuasion=1.05),
      "+ both, persuasion x3, agenda x2": dict(EL, menu_desregulador=True, donacion_beneficios=0.10, fuerza_persuasion=1.05, agenda_dureza=4.0),
      "capture only": dict(poder_dinero=2.0, canal_agenda=False, canal_persuasion=False),
      "capture + reinforced electoral": dict(poder_dinero=2.0, menu_desregulador=True, donacion_beneficios=0.10)}
R2 = {f"{f}, kappa={k:g}": dict(forma_captura=f, poder_dinero=k) for f in ("exp", "lineal", "logistica", "potencia") for k in (0.5, 1.0, 2.0, 4.0)}
R2.update({f"{f}, capture only, kappa=2": dict(forma_captura=f, poder_dinero=2.0, canal_agenda=False, canal_persuasion=False)
           for f in ("exp", "lineal", "logistica", "potencia")})
R3 = {}
for par, vals in (("intensidad_captura", (4.0, 16.0)), ("fuerza_persuasion", (0.175, 0.70)), ("tasa_donacion", (0.005, 0.02)), ("agenda_dureza", (1.0, 4.0))):
    for v in vals:
        R3[f"{par}={v:g} | all"] = {par: v, "poder_dinero": 2.0}
        R3[f"{par}={v:g} | capture only"] = {par: v, "poder_dinero": 2.0, "canal_agenda": False, "canal_persuasion": False}
        R3[f"{par}={v:g} | electoral only"] = {par: v, "poder_dinero": 2.0, "canal_captura": False}
# R1b (EXPLORATORIO, no prerregistrado: se añadió al ver que en R1 no hay rentas que financien la política).
# Misma prueba en una economía que se concentra sola (rendimientos de escala psi = 2).
PSI = dict(rendimientos_escala=2.0)
R1b = {"psi=2, no money": dict(PSI, poder_dinero=0.0),
       "psi=2, electoral original": dict(PSI, **EL),
       "psi=2, electoral reinforced": dict(PSI, **EL, menu_desregulador=True, donacion_beneficios=0.10),
       "psi=2, reinforced, persuasion x3": dict(PSI, **EL, menu_desregulador=True, donacion_beneficios=0.10, fuerza_persuasion=1.05),
       "psi=2, capture only": dict(PSI, poder_dinero=2.0, canal_agenda=False, canal_persuasion=False)}
BLOQUES = {"R1": (R1, 40), "R2": (R2, 20), "R3": (R3, 20), "R1b": (R1b, 40)}


def run(a):
    c, sd = a
    h = Sociedad(Parametros(**c, semilla=sd)).simular(200)
    return {k: (float(np.nanmean([f[k] for f in h[-20:]])) if any(f[k] == f[k] for f in h[-20:]) else None) for k in MET}


def ic(v, rng):
    v = np.array([x for x in v if x is not None], float)
    if v.size == 0: return [None] * 3
    b = rng.choice(v, (2000, v.size)).mean(1)
    return [round(float(v.mean()), 4), round(float(np.percentile(b, 2.5)), 4), round(float(np.percentile(b, 97.5)), 4)]


if __name__ == "__main__":
    rng = np.random.default_rng(0)
    os.makedirs(OUT, exist_ok=True)
    for b in sys.argv[1:]:
        esc, S = BLOQUES[b]
        with ProcessPoolExecutor(2) as ex:
            r = list(ex.map(run, [(c, sd) for c in esc.values() for sd in range(S)], chunksize=4))
        out = {}
        with open(f"{OUT}/robustez_{b}_individual.csv", "w", newline="") as f:
            w = csv.writer(f); w.writerow(["bloque", "escenario", "semilla"] + MET)
            for i, n in enumerate(esc):
                x = r[i * S:(i + 1) * S]
                out[n] = {"parametros": esc[n], "semillas": S, **{k: ic([q[k] for q in x], rng) for k in MET}}
                for sd, q in enumerate(x): w.writerow([b, n, sd] + [q[k] for k in MET])
        json.dump(out, open(f"{OUT}/robustez_{b}.json", "w"), indent=1)
        print("==", b, flush=True)
        for n, o in out.items():
            cm = o["consumo_mediano"]
            print(f"  {n:44s} consumo {cm[0]:6.1f} [{cm[1]:.1f},{cm[2]:.1f}]  top1 {o['top1_riqueza'][0]:.3f}  HHI {o['hhi'][0]:.2f}  captura {o['captura'][0]:.2f}  antimon. votado {o['antimonopolio'][0]:.2f}  congr {o['congruencia'][0] if o['congruencia'][0] is not None else float('nan'):.2f}  imp.cap {o['imp_capital'][0]:.2f}  conf {o['confianza'][0]:.2f}", flush=True)
