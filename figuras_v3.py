#!/usr/bin/env python3
"""Figuras 3 y 6 regeneradas tras la segunda revisión (21-11-2026). No ejecuta simulaciones: lee los datos por ejecución.
Figura 3: añade la barra del control de voz (h01_individual.csv). Figura 6: rótulos nuevos, medida geométrica de E7 con intervalos
pareados (los de voto.json) y las barras del control de menú (n01_individual.csv)."""
import csv, json, collections
import numpy as np
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
R = "resultados_articulo"; F = f"{R}/figuras"
plt.rcParams.update({"font.size": 11, "axes.spines.top": False, "axes.spines.right": False, "figure.dpi": 150})
AZ, GR, NA, VE = "#2a78d6", "#9aa3b2", "#eb6834", "#1baf7a"

def ic(v, B=2000):
    v = np.asarray(v, float); b = np.random.default_rng(0).choice(v, (B, len(v))).mean(1); return v.mean(), *np.percentile(b, [2.5, 97.5])

def barras(a, filas, tit, xlabel=None, cero=False, etiquetas=True):
    y = np.array([f[1] for f in filas]); pos = np.arange(len(filas))[::-1]
    a.barh(pos, y[:, 0], xerr=[y[:, 0] - y[:, 1], y[:, 2] - y[:, 0]], color=[f[2] for f in filas], height=.62, capsize=3)
    a.set_yticks(pos); a.set_yticklabels([f[0] for f in filas] if etiquetas else [], fontsize=10.5); a.set_title(tit, fontsize=11); a.grid(axis="x", alpha=.2)
    if cero: a.axvline(0, color="#444", lw=.8)
    if xlabel: a.set_xlabel(xlabel)

# ---------- figura 3 ----------
d = json.load(open(f"{R}/canales.json")); h = collections.defaultdict(list)
for q in csv.DictReader(open(f"{R}/h01_individual.csv")): h[q["condicion"]].append(q)
orden = [("No money (κ = 0)", d["no money (kappa=0)"]["fin"], AZ), ("Voice route only (κ = 2, three switches off)", h["YV"], VE), ("Agenda only", d["agenda only"]["fin"], GR),
         ("Persuasion only", d["persuasion only"]["fin"], GR), ("Agenda + persuasion", d["agenda + persuasion"]["fin"], GR), ("Capture only", d["capture only"]["fin"], GR),
         ("All three (κ = 2)", d["all three (kappa=2)"]["fin"], NA)]
fig, ax = plt.subplots(1, 3, figsize=(13.5, 3.9))
for i, (m, t) in enumerate([("consumo_mediano", "Median consumption"), ("top1_riqueza", "Top 1% wealth share"), ("hhi", "Market concentration (HHI)")]):
    barras(ax[i], [(n, ic([float(f[m]) for f in fin]), c) for n, fin, c in orden], t, etiquetas=(i == 0))
fig.tight_layout(); fig.savefig(f"{F}/fig3_channels.png"); plt.close(fig)

# ---------- figura 6 ----------
v = json.load(open(f"{R}/voto.json")); n01 = collections.defaultdict(dict)
for q in csv.DictReader(open(f"{R}/n01_individual.csv")): n01[(q["bloque"], q["escenario"])][int(q["semilla"])] = q
def n01c(b, e): return ic([float(n01[(b, e)][s]["consumo_mediano"]) for s in range(40)])
def n01g(e):   # efecto relativo pareado frente a sin deuda, media geométrica de los años 21-200
    x = np.array([float(n01[("E7 deuda", e)][s]["log_consumo_periodo"]) - float(n01[("E7 deuda", "sin deuda")][s]["log_consumo_periodo"]) for s in range(40)])
    bs = x[np.random.default_rng(20261120).integers(0, 40, (20000, 40))].mean(1); return tuple(100 * (np.exp(z) - 1) for z in (x.mean(), *np.percentile(bs, [2.5, 97.5])))
e5, e6, e7 = v["E5 vote weighting"], v["E6 vote buying"], v["E7 debt, slow growth"]; c = lambda o: tuple(o["consumo_mediano"]); g = lambda o: tuple(100 * x for x in o["consumo_periodo_vs_sin_deuda"])
fig, ax = plt.subplots(3, 1, figsize=(8.6, 11.4))   # tres paneles apilados: rótulos legibles a ancho de página
barras(ax[0], [("One person, one vote", c(e5["one person, one vote"]), AZ), ("Vote = 1 + 5 × taxes paid", c(e5["vote = 1 + 5 x taxes paid"]), AZ), ("Proportional to taxes", c(e5["vote proportional to taxes"]), AZ),
               ("Census (top half of taxpayers)", c(e5["census (top half of taxpayers)"]), AZ), ("One vote, credit-constrained schooling", c(e5["one vote, credit-constrained schooling"]), AZ),
               ("Proportional, credit-constrained", c(e5["tax-proportional, credit-constrained"]), AZ)], "E5: median consumption, last 20 years", "model units")
barras(ax[1], [("Equal vote, no loyalty, no platform", c(e6["equal vote, no vote buying"]), AZ), ("Equal vote, platform only (λ = 0)", n01c("E6 voto igual", "lealtad 0, con plataforma"), VE),
               ("Equal vote, loyalty only (λ = 3, no platform)", n01c("E6 voto igual", "lealtad 3, sin plataforma"), VE), ("Equal vote, λ = 1 + platform", c(e6["equal vote, loyalty 1"]), AZ),
               ("Equal vote, λ = 3 + platform", c(e6["equal vote, loyalty 3"]), AZ), ("Tax-proportional, no loyalty, no platform", c(e6["tax-proportional, no vote buying"]), GR),
               ("Tax-proportional, platform only (λ = 0)", n01c("E6 voto por impuestos", "lealtad 0, con plataforma"), VE), ("Tax-proportional, λ = 3 + platform", c(e6["tax-proportional, loyalty 3"]), GR)],
       "E6: median consumption, last 20 years", "model units")
barras(ax[2], [("Debt, no loyalty, no platform", g(e7["debt, no vote buying"]), AZ), ("Debt, platform only (λ = 0)", n01g("lealtad 0, con plataforma"), VE), ("Debt, loyalty only (λ = 3, no platform)", n01g("lealtad 3, sin plataforma"), VE),
               ("Debt, λ = 3 + platform", g(e7["debt, loyalty 3"]), AZ), ("… default without recession or bank loss", g(e7["debt, loyalty 3, costless default"]), AZ),
               ("… deficit cap 1%", g(e7["debt, loyalty 3, deficit cap 1%"]), AZ), ("… tax-proportional votes", g(e7["debt, loyalty 3, tax-proportional vote"]), GR)],
       "E7: geometric mean of median consumption, years 21–200, vs no debt (paired)", "%", cero=True)
fig.tight_layout(); fig.savefig(f"{F}/fig6_voting.png"); plt.close(fig); print("ok")
