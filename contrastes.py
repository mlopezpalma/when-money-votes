#!/usr/bin/env python3
"""Contrastes pareados por semilla (revisión independiente del 20-11-2026: H01, H03, H07, H08, H11).
Bootstrap de índices de semilla compartidos entre tratamiento y control, B=20000, semilla 20261120.
Entradas: CSV por ejecución de resultados_articulo/. Salida: resultados_articulo/contrastes.json."""
import csv, json, collections
import numpy as np
R = "resultados_articulo"; B = 20000

def carga(f, col, esc="escenario", filtro=None):
    d = collections.defaultdict(dict)
    for q in csv.DictReader(open(f"{R}/{f}")):
        if filtro and not filtro(q): continue
        d[q[esc]][int(q["semilla"])] = float(q[col])
    return d

def par(d, a, b, log=False):
    """media de (a-b) con IC; si log, efecto relativo exp(media de diferencias de logaritmos)-1."""
    s = sorted(set(d[a]) & set(d[b])); x = np.array([d[a][i] - d[b][i] for i in s])
    idx = np.random.default_rng(20261120).integers(0, len(s), (B, len(s))); bs = x[idx].mean(1)
    m, lo, hi = x.mean(), *np.percentile(bs, [2.5, 97.5])
    if log: m, lo, hi = np.exp(m) - 1, np.exp(lo) - 1, np.exp(hi) - 1
    return [round(float(m), 4), round(float(lo), 4), round(float(hi), 4), len(s)]

out = {"_metodo": "contrastes pareados por semilla; bootstrap B=20000, semilla 20261120; [efecto, IC inf, IC sup, n semillas]"}
# H01: E2 con control de voz (h01_control.py)
d = carga("h01_individual.csv", "consumo_mediano", "condicion")
out["H01_E2"] = {f"{a}-{b}": par(d, a, b) for a, b in (("YV", "Y0"), ("YVC", "YV"), ("YVE", "YV"), ("YTodos", "YV"), ("YTodos", "Y0"), ("YVC", "YVE"), ("YTodos", "YVC"))}
# H01 en R6: control de voz por psi
d = carga("robustez_R6_individual.csv", "consumo_mediano"); d.update(carga("robustez_R6c_individual.csv", "consumo_mediano")); out["H01_R6"] = {}
for psi in ("0.5", "1", "1.5", "2"):
    p = f"psi={psi} | "; o = {"voz - sin dinero": par(d, p + "voice only", p + "no money"), "voz con menú desregulador - sin dinero": par(d, p + "voice only, dereg. menu", p + "no money"),
                              "captura - voz": par(d, p + "capture only", p + "voice only"),
                              "menú desregulador solo (voz con menú - voz)": par(d, p + "voice only, dereg. menu", p + "voice only")}
    for m in (1, 2, 3):
        e = p + f"electoral reinforced, persuasion x{m}"
        o[f"electoral x{m} - voz con menú"] = par(d, e, p + "voice only, dereg. menu"); o[f"captura - electoral x{m}"] = par(d, p + "capture only", e)
    out["H01_R6"][f"psi={psi}"] = o
# H07: captura sola frente a todos los canales, por forma funcional (R2, 20 semillas)
d = carga("robustez_R2_individual.csv", "consumo_mediano")
out["H07_R2"] = {f: par(d, f"{f}, capture only, kappa=2", f"{f}, kappa=2") for f in ("exp", "lineal", "logistica", "potencia")}
# H08: lealtad con voto igual y con voto proporcional a impuestos (E6), en consumo de los últimos 20 años (relativo)
try:
    d = carga("voto_individual.csv", "consumo_mediano", filtro=lambda q: q["bloque"].startswith("E6")); d = {k: {s: np.log(v) for s, v in x.items()} for k, x in d.items()}
    out["H08_E6"] = {"voto igual, lealtad 1 vs 0": par(d, "equal vote, loyalty 1", "equal vote, no vote buying", True), "voto igual, lealtad 3 vs 0": par(d, "equal vote, loyalty 3", "equal vote, no vote buying", True),
                     "voto por impuestos, lealtad 3 vs 0": par(d, "tax-proportional, loyalty 3", "tax-proportional, no vote buying", True),
                     "voto por impuestos vs igual (lealtad 0)": par(d, "tax-proportional, no vote buying", "equal vote, no vote buying", True)}
    d = carga("voto_individual.csv", "consumo_mediano", filtro=lambda q: q["bloque"].startswith("E5")); d = {k: {s: np.log(v) for s, v in x.items()} for k, x in d.items()}
    out["E5"] = {f"{k} vs one person, one vote": par(d, k, "one person, one vote", True) for k in d if k != "one person, one vote"}
    out["E5"]["tax-proportional vs one vote, both credit-constrained"] = par(d, "tax-proportional, credit-constrained", "one vote, credit-constrained schooling", True)
    # H03/H11: E7, media geométrica años 21-200 del consumo mediano, relativa
    f7 = lambda q: q["bloque"].startswith("E7"); d = carga("voto_individual.csv", "log_consumo_periodo", filtro=f7); c0 = "no debt, no vote buying"
    out["H03_E7"] = {f"{k} vs sin deuda": par(d, k, c0, True) for k in d}
    out["H03_E7"]["lealtad 3 con deuda vs deuda"] = par(d, "debt, loyalty 3", "debt, no vote buying", True)
    out["H03_E7"]["sin recesión ni pérdida bancaria vs deuda con lealtad 3"] = par(d, "debt, loyalty 3, costless default", "debt, loyalty 3", True)
    n = carga("voto_individual.csv", "impagos", filtro=f7)
    out["H11_impagos"] = {"eventos_totales": {k: int(sum(v.values())) for k, v in n.items()}, "ejecuciones_con_impago": {k: int(sum(x > 0 for x in v.values())) for k, v in n.items()},
                          "impagos por ejecución, lealtad 3 - sin lealtad": par(n, "debt, loyalty 3", "debt, no vote buying")}
    ca = collections.defaultdict(list)
    for q in csv.DictReader(open(f"{R}/voto_individual.csv")):
        if f7(q) and q["caidas_tras_impago"]: ca[q["escenario"]] += [float(v) for v in q["caidas_tras_impago"].split(";")]
    out["H11_antes_despues"] = {k: [round(float(np.mean(v)), 4), len(v)] for k, v in ca.items()}
except FileNotFoundError: print("falta voto_individual.csv")
# H03 en R8: deuda por tasa de crecimiento (30 semillas)
d = carga("robustez_R8_individual.csv", "log_consumo_periodo"); out["H03_R8"] = {}
for g in ("0.004", "0.008", "0.012", "0.02"):
    out["H03_R8"][f"g={g}"] = {"deuda vs sin deuda": par(d, f"g={g} | debt", f"g={g} | no debt", True), "deuda con lealtad 3 vs sin deuda": par(d, f"g={g} | debt, loyalty 3", f"g={g} | no debt", True)}
# R4 (lealtad) y R7 (horizonte) pareados
try:
    d = carga("robustez_R7_individual.csv", "consumo_300"); out["R7_anio_300"] = {f"{a} - {b}": par(d, a, b) for a, b in (("electoral only", "no money"), ("capture only", "no money"), ("all three", "capture only"))}
except Exception as ex: print("R7:", ex)
json.dump(out, open(f"{R}/contrastes.json", "w"), indent=1, ensure_ascii=False)
for k, v in out.items(): print(k, json.dumps(v, ensure_ascii=False))
