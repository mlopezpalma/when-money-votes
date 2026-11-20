#!/usr/bin/env python3
"""Análisis de E4 ampliado (10 semillas): PRCC con IC, percentiles, fracciones, interacciones y comparación con el
diseño original de 2 semillas. Entrada: resultados_articulo/e4_individual.csv. Salida: e4_ampliado.json y fig5b."""
import csv, json
import numpy as np
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
R = "resultados_articulo"
G = json.load(open(f"{R}/global.json")); P = G["params"]; X = np.array(G["X"]); N = len(X)
filas = [r for r in csv.DictReader(open(f"{R}/e4_individual.csv"))]
S = sorted({int(r["semilla"]) for r in filas})
A = {m: np.full((N, 2, len(S)), np.nan) for m in ("consumo_mediano", "top1_riqueza", "hhi")}
for r in filas:
    for m in A: A[m][int(r["punto"]), int(float(r["kappa"]) > 0), S.index(int(r["semilla"]))] = float(r[m])
completo = not np.isnan(A["consumo_mediano"]).any()
rng = np.random.default_rng(0)
from scipy.stats import rankdata
def rk(a): return rankdata(a, method="average")   # rangos medios: el remuestreo introduce empates (H06)
def prcc(Xm, y):
    Xr = np.column_stack([rk(c) for c in Xm.T]); yr = rk(y); out = []
    for j in range(Xr.shape[1]):
        Z = np.column_stack([np.ones(len(yr)), np.delete(Xr, j, 1)])
        ex = Xr[:, j] - Z @ np.linalg.lstsq(Z, Xr[:, j], rcond=None)[0]; ey = yr - Z @ np.linalg.lstsq(Z, yr, rcond=None)[0]
        out.append(float(np.corrcoef(ex, ey)[0, 1]))
    return np.array(out)
def efectos(sel):
    c = np.nanmean(A["consumo_mediano"][:, :, sel], 2)
    return np.log(c[:, 1] / c[:, 0]), np.nanmean(A["top1_riqueza"][:, 1, sel], 1) - np.nanmean(A["top1_riqueza"][:, 0, sel], 1), np.nanmean(A["hhi"][:, 1, sel], 1) - np.nanmean(A["hhi"][:, 0, sel], 1)
def resumen(sel):
    e, dt, dh = efectos(sel)
    pr = prcc(X, e); bs = np.array([prcc(X[i], e[i]) for i in (rng.integers(0, N, N) for _ in range(400))])
    fr = lambda cond: round(float(cond.mean()), 3)
    bfr = [(e[rng.integers(0, N, N)] < 0).mean() for _ in range(2000)]
    return {"semillas": len(sel),
            "prcc": {p: [round(float(v), 3), round(float(np.percentile(bs[:, j], 2.5)), 3), round(float(np.percentile(bs[:, j], 97.5)), 3)] for j, (p, v) in enumerate(zip(P, pr))},
            "frac_consumo_baja": [fr(e < 0), round(float(np.percentile(bfr, 2.5)), 3), round(float(np.percentile(bfr, 97.5)), 3)],
            "frac_baja_mas_10pct": fr(e < np.log(.9)), "frac_sube_mas_10pct": fr(e > np.log(1.1)),
            "ratio_p10_p50_p90": [round(float(np.exp(np.percentile(e, q))), 3) for q in (10, 50, 90)],
            "frac_top1_sube": fr(dt > 0), "frac_hhi_sube": fr(dh > 0),
            "corr_rangos_dHHI_efecto": round(float(np.corrcoef(rk(dh), rk(e))[0, 1]), 3)}
out = {"completo": bool(completo), "puntos": N, "semillas_disponibles": S, "diseno_original_2_semillas": resumen([0, 1]) if len(S) >= 2 else None,
       "ampliado": resumen(list(range(len(S))))}
e, dt, dh = efectos(list(range(len(S))))
# Variabilidad entre semillas (corrección H06): el estimando es log(media kappa=2 / media kappa=0) por punto.
# Se remuestrean los PARES de semillas dentro de cada punto y se recalcula ese mismo cociente de medias.
# Clasificación exploratoria: 10 semillas por punto y sin ajuste por las 300 comparaciones.
rb = np.random.default_rng(20261120); idx = rb.integers(0, len(S), (20000, len(S))); lo = np.empty(N); hi = np.empty(N)
for i in range(N):
    c = A["consumo_mediano"][i]; bsr = np.log(c[1][idx].mean(1) / c[0][idx].mean(1)); lo[i], hi[i] = np.percentile(bsr, [2.5, 97.5])
ee = (hi - lo) / 3.92
out["variabilidad"] = {"metodo": "bootstrap pareado de semillas por punto, B=20000, semilla 20261120; exploratorio, sin ajuste por multiplicidad",
                       "puntos_ic_negativo": int((hi < 0).sum()), "puntos_ic_positivo": int((lo > 0).sum()), "puntos_ic_incluye_cero": int(((lo <= 0) & (hi >= 0)).sum()),
                       "puntos_efecto_puntual_negativo": int((e < 0).sum()), "semiancho_mediano_ic": round(float(np.median((hi - lo) / 2)), 3)}
# interacciones: ratio mediano por terciles de psi y de elasticidad de demanda, y por terciles de entrada
def terc(v): return np.digitize(v, np.percentile(v, [100 / 3, 200 / 3]))
ps, el, en = (terc(X[:, P.index(k)]) for k in ("rendimientos_escala", "elasticidad_demanda", "entrada_base"))
out["interaccion_psi_x_elasticidad"] = [[round(float(np.exp(np.median(e[(ps == i) & (el == j)]))), 2) for j in range(3)] for i in range(3)]
out["interaccion_psi_x_entrada"] = [[round(float(np.exp(np.median(e[(ps == i) & (en == j)]))), 2) for j in range(3)] for i in range(3)]
out["frac_baja_por_tercil_psi"] = [round(float((e[ps == i] < 0).mean()), 2) for i in range(3)]
# ¿dónde desaparece el efecto? condiciones de los puntos con ratio >= 0,95
sin = e >= np.log(0.95)
out["puntos_sin_perdida_mayor_5pct"] = {"fraccion": round(float(sin.mean()), 3),
                            "mediana_parametros_sin_perdida": {p: round(float(np.median(X[sin, j])), 3) for j, p in enumerate(P)},
                            "mediana_parametros_con_perdida": {p: round(float(np.median(X[~sin, j])), 3) for j, p in enumerate(P)},
                            "dHHI_mediano_sin_perdida": round(float(np.median(dh[sin])), 3), "dHHI_mediano_con_perdida": round(float(np.median(dh[~sin])), 3)}
json.dump(out, open(f"{R}/e4_ampliado.json", "w"), indent=1)
with open(f"{R}/e4_por_punto.csv", "w", newline="") as f:
    w = csv.writer(f); w.writerow(["punto"] + P + ["log_ratio_consumo", "ic95_inf", "ic95_sup", "d_top1", "d_hhi"])
    for i in range(N): w.writerow([i] + [round(float(v), 5) for v in X[i]] + [round(float(e[i]), 4), round(float(lo[i]), 4), round(float(hi[i]), 4), round(float(dt[i]), 4), round(float(dh[i]), 4)])
plt.rcParams.update({"font.size": 10, "axes.spines.top": False, "axes.spines.right": False, "figure.dpi": 150})
lab = {"elasticidad_trabajo": "labour elasticity", "ventaja_riqueza": "wealth return advantage", "rendimientos_escala": "returns to scale ψ", "elasticidad_demanda": "demand elasticity ε",
       "entrada_base": "baseline entry e₀", "evasion_max": "max. evasion", "perdida_inseguridad": "insecurity loss", "crecimiento_ptf": "TFP growth", "altruismo_medio": "mean altruism",
       "sigma_habilidad": "skill dispersion", "herencia_habilidad": "skill heritability", "educacion_inicial": "initial education"}
pr = out["ampliado"]["prcc"]; o = sorted(P, key=lambda k: abs(pr[k][0]))
fig, ax = plt.subplots(1, 3, figsize=(14, 3.9), gridspec_kw={"width_ratios": [1.3, 1, 1]})
v = np.array([pr[k] for k in o])
ax[0].barh([lab[k] for k in o], v[:, 0], xerr=[v[:, 0] - v[:, 1], v[:, 2] - v[:, 0]], color=["#eb6834" if x < 0 else "#2a78d6" for x in v[:, 0]], height=.62, capsize=2.5)
ax[0].axvline(0, color="#444", lw=.8); ax[0].set_title(f"PRCC with the log consumption ratio\n({len(S)} seeds per point, 95% bootstrap intervals)", fontsize=10); ax[0].grid(axis="x", alpha=.2)
ax[1].hist(np.exp(e), bins=np.logspace(np.log10(0.08), np.log10(2), 30), color="#2a78d6"); ax[1].set_xscale("log"); ax[1].axvline(1, color="#444", lw=.8)
ax[1].set_title("Distribution of the consumption ratio\nκ = 2 over κ = 0 across 300 points", fontsize=10); ax[1].set_xlabel("ratio"); ax[1].set_ylabel("points")
sc = ax[2].scatter(X[:, P.index("rendimientos_escala")], X[:, P.index("elasticidad_demanda")], c=np.clip(np.exp(e), 0.1, 1.3), cmap="RdBu", vmin=0.1, vmax=1.9, s=16)
ax[2].set_xlabel("returns to scale ψ"); ax[2].set_ylabel("demand elasticity ε"); ax[2].set_title("Consumption ratio by ψ and ε", fontsize=10); fig.colorbar(sc, ax=ax[2], label="ratio")
fig.tight_layout(); fig.savefig(f"{R}/figuras/fig5b_global_10seeds.png"); plt.close(fig)
print(json.dumps(out, indent=0))
