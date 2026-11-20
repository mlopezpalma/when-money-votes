#!/usr/bin/env python3
"""Tablas (media e IC 95 % por bootstrap) y figuras del artículo a partir de resultados_articulo/*.json"""
import json, os, sys
import numpy as np
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
R = "resultados_articulo"; F = f"{R}/figuras"; os.makedirs(F, exist_ok=True)
rng = np.random.default_rng(0)
plt.rcParams.update({"font.size": 10, "axes.spines.top": False, "axes.spines.right": False, "figure.dpi": 150})
AZ = ["#a9cdf5", "#7fb2ec", "#5596e0", "#2a78d6", "#1f66bd", "#1c5aa8", "#154a8f", "#103c78"]
CAT = ["#2a78d6", "#eb6834", "#1baf7a", "#eda100", "#e87ba4", "#6250d6"]

def ic(v, B=2000):
    v = np.array([x for x in v if x is not None], float)
    if v.size == 0: return (np.nan,) * 3
    b = rng.choice(v, (B, v.size)).mean(1)
    return v.mean(), np.percentile(b, 2.5), np.percentile(b, 97.5)
def col(fin, k): return [f[k] for f in fin]
out = {}

if os.path.exists(f"{R}/dial.json"):
    d = json.load(open(f"{R}/dial.json")); ks = list(d)
    T = {k: {m: ic(col(d[k]["fin"], m)) for m in d[k]["fin"][0]} for k in ks}
    out["dial"] = {k: {m: [round(x, 4) for x in v] for m, v in T[k].items()} for k in ks}
    fig, ax = plt.subplots(1, 4, figsize=(13, 3.1))
    for a, (m, t) in zip(ax, [("consumo_mediano", "Median consumption"), ("top1_riqueza", "Top 1% wealth share"),
                              ("hhi", "Market concentration (HHI)"), ("congruencia", "Congruence with majority")]):
        x = np.arange(len(ks)); y = np.array([T[k][m] for k in ks])
        a.errorbar(x, y[:, 0], yerr=[y[:, 0] - y[:, 1], y[:, 2] - y[:, 0]], fmt="o-", color=CAT[0], capsize=3, lw=1.8, ms=4)
        a.set_xticks(x); a.set_xticklabels(ks); a.set_xlabel("money weight κ"); a.set_title(t, fontsize=10); a.set_ylim(0); a.grid(alpha=.2)
    fig.tight_layout(); fig.savefig(f"{F}/fig1_dial.png"); plt.close(fig)
    fig, ax = plt.subplots(1, 2, figsize=(9, 3.3))
    for i, k in enumerate(ks):
        ax[0].plot(range(1, 201), d[k]["ser"]["consumo_mediano"], color=AZ[i], lw=1.6, label=f"κ = {k}")
        ax[1].plot(range(1, 201), d[k]["ser"]["hhi"], color=AZ[i], lw=1.6)
    ax[0].set_yscale("log"); ax[0].set_title("Median consumption (log scale)", fontsize=10); ax[1].set_title("Market concentration (HHI)", fontsize=10)
    for a in ax: a.set_xlabel("year"); a.grid(alpha=.2)
    ax[0].legend(fontsize=7.5, ncol=2, frameon=False); fig.tight_layout(); fig.savefig(f"{F}/fig2_series.png"); plt.close(fig)
    # año en que kappa=2 se separa >10 % de kappa=0
    a0, a2 = np.array(d["0"]["ser"]["consumo_mediano"]), np.array(d["2"]["ser"]["consumo_mediano"])
    gap = a2 / a0
    out["divergencia"] = {"primer_anio_10pct": int(np.argmax(gap < 0.9)) + 1 if (gap < 0.9).any() else None,
                          "ratio_100": round(float(gap[99]), 3), "ratio_150": round(float(gap[149]), 3), "ratio_200": round(float(gap[199]), 3)}

if os.path.exists(f"{R}/canales.json"):
    d = json.load(open(f"{R}/canales.json")); ns = list(d)
    T = {n: {m: ic(col(d[n]["fin"], m)) for m in ("consumo_mediano", "top1_riqueza", "hhi", "congruencia", "confianza", "gini_riqueza")} for n in ns}
    out["canales"] = {n: {m: [round(x, 4) for x in v] for m, v in T[n].items()} for n in ns}
    fig, ax = plt.subplots(1, 3, figsize=(12, 3.4))
    for a, (m, t) in zip(ax, [("consumo_mediano", "Median consumption"), ("top1_riqueza", "Top 1% wealth share"), ("hhi", "Market concentration (HHI)")]):
        y = np.array([T[n][m] for n in ns]); pos = np.arange(len(ns))[::-1]
        a.barh(pos, y[:, 0], xerr=[y[:, 0] - y[:, 1], y[:, 2] - y[:, 0]], color=[CAT[0]] + ["#9aa3b2"] * 4 + [CAT[1]], height=.62, capsize=3)
        a.set_yticks(pos); a.set_yticklabels(ns if a is ax[0] else []); a.set_title(t, fontsize=10); a.grid(axis="x", alpha=.2)
    fig.tight_layout(); fig.savefig(f"{F}/fig3_channels.png"); plt.close(fig)

if os.path.exists(f"{R}/reversibilidad.json"):
    d = json.load(open(f"{R}/reversibilidad.json")); ns = list(d)
    out["reversibilidad"] = {n: {m: [round(x, 4) for x in ic(col(d[n]["fin"], m))] for m in ("consumo_mediano", "top1_riqueza", "hhi", "captura")} for n in ns}
    out["reversibilidad_series"] = {n: {m: [d[n]["ser"][m][t - 1] for t in (100, 150, 200, 250, 300)] for m in ("consumo_mediano", "hhi", "top1_riqueza")} for n in ns}
    fig, ax = plt.subplots(1, 3, figsize=(13, 3.4))
    for a, (m, t) in zip(ax, [("consumo_mediano", "Median consumption (log scale)"), ("hhi", "Market concentration (HHI)"), ("top1_riqueza", "Top 1% wealth share")]):
        for i, n in enumerate(ns): a.plot(range(1, 301), d[n]["ser"][m], color=CAT[i], lw=1.7, label=n)
        a.set_title(t, fontsize=10); a.set_xlabel("year"); a.grid(alpha=.2)
        for v in (100, 200): a.axvline(v, color="#888", lw=.6, ls=":")
    ax[0].set_yscale("log"); ax[1].legend(fontsize=7.5, frameon=False); fig.tight_layout(); fig.savefig(f"{F}/fig4_reversibility.png"); plt.close(fig)

if os.path.exists(f"{R}/global.json"):
    d = json.load(open(f"{R}/global.json")); X = np.array(d["X"]); P = d["params"]
    def m(i, j, k):
        v = [f[k] for f in d["fin"][i][j] if f[k] is not None]; return np.mean(v) if v else np.nan
    N = len(X)
    eff = {"log consumption ratio": np.array([np.log(m(i, 1, "consumo_mediano") / m(i, 0, "consumo_mediano")) for i in range(N)]),
           "Δ top 1% share": np.array([m(i, 1, "top1_riqueza") - m(i, 0, "top1_riqueza") for i in range(N)]),
           "Δ HHI": np.array([m(i, 1, "hhi") - m(i, 0, "hhi") for i in range(N)])}
    def rk(a): return np.argsort(np.argsort(a)).astype(float)
    def prcc(X, y):
        Xr = np.column_stack([rk(c) for c in X.T]); yr = rk(y); res = []
        for j in range(Xr.shape[1]):
            Z = np.column_stack([np.ones(len(yr)), np.delete(Xr, j, 1)])
            ex = Xr[:, j] - Z @ np.linalg.lstsq(Z, Xr[:, j], rcond=None)[0]; ey = yr - Z @ np.linalg.lstsq(Z, yr, rcond=None)[0]
            res.append(float(np.corrcoef(ex, ey)[0, 1]))
        return res
    e = eff["log consumption ratio"]
    out["global"] = {"N": N, "prcc": {k: dict(zip(P, [round(x, 3) for x in prcc(X, v)])) for k, v in eff.items()},
                     "frac_consumo_cae": round(float((e < 0).mean()), 3), "frac_cae_mas_10pct": round(float((e < np.log(.9)).mean()), 3),
                     "frac_sube_mas_10pct": round(float((e > np.log(1.1)).mean()), 3), "mediana_ratio": round(float(np.exp(np.median(e))), 3),
                     "p10_p90_ratio": [round(float(np.exp(np.percentile(e, q))), 3) for q in (10, 90)],
                     "frac_top1_sube": round(float((eff["Δ top 1% share"] > 0).mean()), 3), "frac_hhi_sube": round(float((eff["Δ HHI"] > 0).mean()), 3),
                     "corr_dHHI_efecto": round(float(np.corrcoef(rk(eff["Δ HHI"]), rk(e))[0, 1]), 3),
                     # hechos estilizados a kappa=0 y kappa=2 en todo el espacio muestreado
                     "rangos_modelo": {k: {str(j): [round(float(np.nanpercentile([m(i, j, k) for i in range(N)], q)), 3) for q in (10, 50, 90)] for j in (0, 1)}
                                       for k in ("top1_riqueza", "top10_riqueza", "gini_riqueza", "presion_fiscal", "herencia_posicion", "tasa_ahorro")}}
    lab = {"elasticidad_trabajo": "labour elasticity", "ventaja_riqueza": "wealth return advantage", "rendimientos_escala": "returns to scale ψ",
           "elasticidad_demanda": "demand elasticity ε", "entrada_base": "baseline entry e₀", "evasion_max": "max. evasion", "perdida_inseguridad": "insecurity loss",
           "crecimiento_ptf": "TFP growth", "altruismo_medio": "mean altruism", "sigma_habilidad": "skill dispersion", "herencia_habilidad": "skill heritability",
           "educacion_inicial": "initial education"}
    pr = out["global"]["prcc"]["log consumption ratio"]; o = sorted(P, key=lambda k: abs(pr[k]))
    fig, ax = plt.subplots(1, 3, figsize=(13, 3.8), gridspec_kw={"width_ratios": [1.25, 1, 1]})
    ax[0].barh([lab[k] for k in o], [pr[k] for k in o], color=[CAT[1] if pr[k] < 0 else CAT[0] for k in o], height=.62)
    ax[0].axvline(0, color="#444", lw=.8); ax[0].set_title("PRCC with the effect of money on\nmedian consumption", fontsize=10); ax[0].grid(axis="x", alpha=.2)
    for a, k in zip(ax[1:], ("elasticidad_demanda", "rendimientos_escala")):
        a.scatter(X[:, P.index(k)], np.exp(e), s=9, color=CAT[0], alpha=.55); a.axhline(1, color="#444", lw=.8); a.set_yscale("log")
        a.set_xlabel(lab[k]); a.set_title("Consumption ratio κ=2 / κ=0", fontsize=10); a.grid(alpha=.2)
    fig.tight_layout(); fig.savefig(f"{F}/fig5_global.png"); plt.close(fig)

json.dump(out, open(f"{R}/tablas.json", "w"), indent=1)
print(json.dumps(out, indent=0)[:6000] if len(sys.argv) < 2 else "ok")
