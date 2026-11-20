#!/usr/bin/env python3
"""Experimentos del artículo (JASSS): dial, canales, reversibilidad y sensibilidad global.
    python articulo.py dial canales reversibilidad global
Salida: resultados_articulo/*.json"""
import sys, json, os
from concurrent.futures import ProcessPoolExecutor
import numpy as np
from simpol import Sociedad, Parametros

MET = ["consumo_mediano", "pib_pc", "top1_riqueza", "gini_riqueza", "hhi", "captura", "confianza", "congruencia",
       "presion_fiscal", "tasa_ahorro", "herencia_posicion", "top10_riqueza", "antimonopolio", "imp_capital",
       "gasto_transferencias", "corrupcion", "margen_monopolio"]
OUT = "resultados_articulo"


def _run(a):
    cambios, anios, plan = a            # plan: {anio: kappa} cambios de kappa en el tiempo
    s = Sociedad(Parametros(**cambios))
    for t in range(1, anios + 1):
        if plan and t in plan:
            s.p.poder_dinero = plan[t]
        if s._adulto().sum() < 20:
            break
        s.paso()
    h = s.historial
    fin = {k: float(np.nanmean([f[k] for f in h[-20:]])) if any(f[k] == f[k] for f in h[-20:]) else None for k in MET}
    ser = {k: [round(float(f[k]), 4) for f in h] for k in ("consumo_mediano", "hhi", "top1_riqueza", "captura", "confianza")}
    return fin, ser


def lote(tareas):
    with ProcessPoolExecutor(2) as ex:
        return list(ex.map(_run, tareas, chunksize=4))


def guarda(nombre, obj):
    os.makedirs(OUT, exist_ok=True)
    open(f"{OUT}/{nombre}.json", "w").write(json.dumps(obj).replace("NaN", "null"))
    print("[ok]", nombre, flush=True)


def dial(S=40):
    ks = [0, 0.25, 0.5, 1, 1.5, 2, 3, 4]
    r = lote([(dict(poder_dinero=k, semilla=sd), 200, None) for k in ks for sd in range(S)])
    guarda("dial", {str(k): {"fin": [x[0] for x in r[i * S:(i + 1) * S]],
                              "ser": {m: np.mean([x[1][m] for x in r[i * S:(i + 1) * S]], 0).round(4).tolist() for m in r[0][1]}}
                    for i, k in enumerate(ks)})


def canales(S=40, k=2.0):
    conf = {"no money (kappa=0)": dict(poder_dinero=0.0),
            "agenda only": dict(poder_dinero=k, canal_persuasion=False, canal_captura=False),
            "persuasion only": dict(poder_dinero=k, canal_agenda=False, canal_captura=False),
            "capture only": dict(poder_dinero=k, canal_agenda=False, canal_persuasion=False),
            "agenda + persuasion": dict(poder_dinero=k, canal_captura=False),
            "all three (kappa=2)": dict(poder_dinero=k)}
    r = lote([({**c, "semilla": sd}, 200, None) for c in conf.values() for sd in range(S)])
    guarda("canales", {n: {"fin": [x[0] for x in r[i * S:(i + 1) * S]]} for i, n in enumerate(conf)})


def reversibilidad(S=30):
    planes = {"always kappa=0": (0.0, None), "always kappa=2": (2.0, None), "money enters at year 100": (0.0, {100: 2.0}),
              "reform at year 100": (2.0, {100: 0.0}), "reform at year 200": (2.0, {200: 0.0})}
    r = lote([(dict(poder_dinero=k0, semilla=sd), 300, plan) for k0, plan in planes.values() for sd in range(S)])
    guarda("reversibilidad", {n: {"fin": [x[0] for x in r[i * S:(i + 1) * S]],
                                  "ser": {m: np.mean([x[1][m] for x in r[i * S:(i + 1) * S]], 0).round(4).tolist() for m in r[0][1]}}
                              for i, n in enumerate(planes)})


RANGOS = {"elasticidad_trabajo": (0.1, 0.6), "ventaja_riqueza": (0.0, 0.15), "rendimientos_escala": (0.0, 2.0),
          "elasticidad_demanda": (1.2, 4.0), "entrada_base": (0.5, 4.0), "evasion_max": (0.2, 0.8),
          "perdida_inseguridad": (0.05, 0.35), "crecimiento_ptf": (0.01, 0.03), "altruismo_medio": (0.05, 0.45),
          "sigma_habilidad": (0.3, 0.8), "herencia_habilidad": (0.1, 0.7), "educacion_inicial": (0.2, 0.7)}


def glob(N=300, S=2, k=2.0):
    rng = np.random.default_rng(123)
    D = len(RANGOS)
    lhs = (np.array([rng.permutation(N) for _ in range(D)]).T + rng.random((N, D))) / N
    X = np.array([[lo + u * (hi - lo) for u, (lo, hi) in zip(fila, RANGOS.values())] for fila in lhs])
    tareas = [({**dict(zip(RANGOS, map(float, x))), "poder_dinero": kk, "semilla": sd}, 200, None)
              for x in X for kk in (0.0, k) for sd in range(S)]
    r = lote(tareas)
    fin = [[[r[(i * 2 + j) * S + sd][0] for sd in range(S)] for j in range(2)] for i in range(N)]
    guarda("global", {"params": list(RANGOS), "rangos": RANGOS, "X": X.round(5).tolist(), "fin": fin})


if __name__ == "__main__":
    for e in sys.argv[1:]:
        {"dial": dial, "canales": canales, "reversibilidad": reversibilidad, "global": glob}[e]()
