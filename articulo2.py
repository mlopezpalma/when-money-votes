#!/usr/bin/env python3
"""Experimentos E5-E7 del artículo: peso del voto, compra de votos y deuda. 40 semillas, IC 95 % bootstrap.
    python articulo2.py      -> resultados_articulo/voto.json y figuras/fig6_voting.png"""
import json, os
import numpy as np
from concurrent.futures import ProcessPoolExecutor
from simpol import Sociedad, Parametros

W = dict(estado_bienestar=True, restriccion_credito=True)
LENTO = dict(W, crecimiento_ptf=0.004)
BLOQUES = {
 "E5 vote weighting": {
    "one person, one vote": dict(),
    "vote = 1 + 5 x taxes paid": dict(tipo_voto="impuestos", factor_impuestos=5.0),
    "vote proportional to taxes": dict(tipo_voto="impuestos_puro"),
    "census (top half of taxpayers)": dict(tipo_voto="censitario"),
    "one vote, credit-constrained schooling": dict(restriccion_credito=True),
    "tax-proportional, credit-constrained": dict(tipo_voto="impuestos_puro", restriccion_credito=True)},
 "E6 vote buying": {
    "equal vote, no vote buying": dict(W),
    "equal vote, loyalty 1": dict(W, clientelismo=1.0),
    "equal vote, loyalty 3": dict(W, clientelismo=3.0),
    "tax-proportional, no vote buying": dict(W, tipo_voto="impuestos_puro"),
    "tax-proportional, loyalty 3": dict(W, tipo_voto="impuestos_puro", clientelismo=3.0)},
 "E7 debt, slow growth": {
    "no debt, no vote buying": dict(LENTO),
    "debt, no vote buying": dict(LENTO, deuda_publica=True),
    "debt, loyalty 3": dict(LENTO, deuda_publica=True, clientelismo=3.0),
    "debt, loyalty 3, costless default": dict(LENTO, deuda_publica=True, clientelismo=3.0, coste_impago=0.0, perdida_bancaria=0.0),
    "debt, loyalty 3, deficit cap 1%": dict(LENTO, deuda_publica=True, clientelismo=3.0, regla_fiscal=0.01),
    "debt, loyalty 3, tax-proportional vote": dict(LENTO, deuda_publica=True, clientelismo=3.0, tipo_voto="impuestos_puro")},
}
FIN = ["consumo_mediano", "pib_pc", "top1_riqueza", "gini_consumo", "pobreza_relativa", "confianza", "presion_fiscal", "imp_capital",
       "irpf_prog", "gasto_transferencias", "gasto_educacion", "educacion", "edad_muerte", "herencia_posicion", "tasa_actividad",
       "prestaciones_pib", "pension", "subsidio_inactividad", "edad_jubilacion", "deuda_pib", "gasto_infra"]


def run(a):
    c, sd = a
    s = Sociedad(Parametros(**c, semilla=sd)); h = s.simular(200)
    cm = np.array([f["consumo_mediano"] for f in h]); ev = [e["anio"] for e in s.eventos if e["evento"] == "impago"]
    el = [e for e in s.eventos if e["evento"] == "cambio_politica"]
    d = {k: float(np.mean([f[k] for f in h[-20:]])) for k in FIN}
    d.update(log_consumo_periodo=float(np.mean(np.log(cm[20:]))), impagos=len(ev), gana_electoralista=sum(e["programa"] == "electoralista" for e in el),
             actividad_min=float(min(f["tasa_actividad"] for f in h)), deuda_max=float(max(f["deuda_pib"] for f in h)),
             caidas=[float(cm[t:t + 5].mean() / cm[t - 2] - 1) for t in ev if 3 <= t <= 194])
    return d


def ic(v, rng, B=2000):
    v = np.asarray(v, float); b = rng.choice(v, (B, v.size)).mean(1)
    return [round(float(v.mean()), 4), round(float(np.percentile(b, 2.5)), 4), round(float(np.percentile(b, 97.5)), 4)]


if __name__ == "__main__":
    S = 40; rng = np.random.default_rng(0)
    tareas = [(c, sd) for bl in BLOQUES.values() for c in bl.values() for sd in range(S)]
    with ProcessPoolExecutor(2) as ex:
        r = list(ex.map(run, tareas, chunksize=4))
    # datos por ejecución (revisión H03): sin ellos no se pueden hacer contrastes pareados
    import csv
    with open("resultados_articulo/voto_individual.csv", "w", newline="") as f:
        w = csv.writer(f); cols = FIN + ["log_consumo_periodo", "impagos", "gana_electoralista", "actividad_min", "deuda_max"]
        w.writerow(["bloque", "escenario", "semilla"] + cols + ["caidas_tras_impago"]); j = 0
        for nb, bl in BLOQUES.items():
            for n in bl:
                for sd in range(S):
                    q = r[j]; j += 1; w.writerow([nb, n, sd] + [q[k] for k in cols] + [";".join(f"{v:.5f}" for v in q["caidas"])])
    out, i = {}, 0
    for nb, bl in BLOQUES.items():
        out[nb] = {}
        for n in bl:
            x = r[i:i + S]; i += S
            o = {k: ic([q[k] for q in x], rng) for k in FIN + ["log_consumo_periodo", "impagos", "gana_electoralista", "actividad_min", "deuda_max"]}
            ca = [v for q in x for v in q["caidas"]]
            o["caida_tras_impago"] = [round(float(np.mean(ca)), 4) if ca else None, len(ca)]
            o["_log"] = [q["log_consumo_periodo"] for q in x]
            out[nb][n] = o
    # E7: consumo medio del periodo relativo al escenario sin deuda
    # Medida: cambio relativo de la media geométrica (años 21-200, igual peso por año y semilla) del consumo mediano.
    # Bootstrap PAREADO por semilla: tratamiento y control se remuestrean con los mismos índices (corrección H03).
    e7 = out["E7 debt, slow growth"]; base = np.array(e7["no debt, no vote buying"]["_log"])
    for n, o in e7.items():
        lv = np.array(o["_log"]) - base; b = lv[rng.integers(0, S, (20000, S))].mean(1)
        o["consumo_periodo_vs_sin_deuda"] = [round(float(np.exp(lv.mean()) - 1), 4), round(float(np.exp(np.percentile(b, 2.5)) - 1), 4), round(float(np.exp(np.percentile(b, 97.5)) - 1), 4)]
    for bl in out.values():
        for o in bl.values(): o.pop("_log")
    os.makedirs("resultados_articulo/figuras", exist_ok=True)
    json.dump(out, open("resultados_articulo/voto.json", "w"), indent=1)
    import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
    plt.rcParams.update({"font.size": 10, "axes.spines.top": False, "axes.spines.right": False, "figure.dpi": 150})
    fig, ax = plt.subplots(1, 3, figsize=(14, 3.6))
    for a, (nb, key, tit, pct) in zip(ax, [("E5 vote weighting", "consumo_mediano", "E5: median consumption by vote weighting", False),
                                           ("E6 vote buying", "consumo_mediano", "E6: median consumption under vote buying", False),
                                           ("E7 debt, slow growth", "consumo_periodo_vs_sin_deuda", "E7: period-average consumption vs no debt", True)]):
        ns = list(out[nb]); y = np.array([out[nb][n][key] for n in ns]) * (100 if pct else 1); pos = np.arange(len(ns))[::-1]
        a.barh(pos, y[:, 0], xerr=[y[:, 0] - y[:, 1], y[:, 2] - y[:, 0]], color="#2a78d6", height=.6, capsize=3)
        a.set_yticks(pos); a.set_yticklabels(ns, fontsize=8); a.set_title(tit, fontsize=10); a.grid(axis="x", alpha=.2)
        if pct: a.axvline(0, color="#444", lw=.8); a.set_xlabel("%")
    fig.tight_layout(); fig.savefig("resultados_articulo/figuras/fig6_voting.png"); plt.close(fig)
    for nb, bl in out.items():
        print("==", nb)
        for n, o in bl.items():
            print(f"  {n:40s} cons {o['consumo_mediano'][0]:6.2f} [{o['consumo_mediano'][1]:.2f},{o['consumo_mediano'][2]:.2f}] top1 {o['top1_riqueza'][0]:.3f} conf {o['confianza'][0]:.2f} rev {o['presion_fiscal'][0]:.2f} transf {o['gasto_transferencias'][0]:.2f} edu$ {o['gasto_educacion'][0]:.2f} povrel {o['pobreza_relativa'][0]:.3f} vida {o['edad_muerte'][0]:.1f} activ {o['tasa_actividad'][0]:.3f} (min {o['actividad_min'][0]:.2f}) elect {o['gana_electoralista'][0]:.2f} deuda {o['deuda_pib'][0]:.2f} impagos {o['impagos'][0]:.2f} caida {o['caida_tras_impago']} periodo {o.get('consumo_periodo_vs_sin_deuda')}")
