#!/usr/bin/env python3
"""Lanza los experimentos y guarda resultados (CSV + JSON + figuras PNG).

    python ejecutar.py                        # todos los experimentos
    python ejecutar.py dial_del_dinero        # uno solo
    python ejecutar.py --anios 300 --semillas 20 --n 1500
"""
import argparse, csv, json, os, warnings
from concurrent.futures import ProcessPoolExecutor
import numpy as np

from simpol import Sociedad
from simpol.escenarios import EXPERIMENTOS, MUNDO, parametros
from simpol.mundo import Mundo

SERIES = ["pib_pc", "consumo_mediano", "bienestar", "gini_riqueza", "gini_consumo", "top1_riqueza", "top10_riqueza",
          "pobreza", "pobreza_relativa", "hhi", "margen_monopolio", "captura", "recurso_renovable", "recurso_mineral",
          "renta_mineral_pib", "fuga_capital", "capital_extranjero", "saldo_migratorio", "presion_fiscal", "gasto_publico_pib", "deuda_pib", "deficit_pib", "interes_ingresos", "impagos", "prestaciones_pib", "tasa_actividad", "inactivos_con_subsidio", "jubilados", "edad_jubilacion", "pension", "subsidio_inactividad", "gasto_infra", "ptf", "salario_mediano", "tasa_ahorro", "corrupcion", "confianza", "malestar", "herencia_posicion",
          "educacion", "edad_muerte", "poblacion", "congruencia", "irpf_nivel", "irpf_prog", "imp_capital",
          "imp_patrimonio", "imp_sucesiones", "iva", "regalia", "antimonopolio", "extraccion",
          "gasto_transferencias", "gasto_educacion", "gasto_seguridad"]


def _una(args):
    cambios, semilla, anios, n = args
    s = Sociedad(parametros(cambios, semilla, n_inicial=n))
    h = s.simular(anios)
    serie = {k: [fila[k] for fila in h] for k in SERIES}
    revs = [e["anio"] for e in s.eventos if e["evento"] == "revolucion"]
    return dict(serie=serie, revoluciones=revs, regimen_final=s.regimen, anios=len(h),
                colapso=any(e["evento"] == "colapso_demografico" for e in s.eventos))


def _un_mundo(args):
    paises, semilla, anios, n = args
    m = Mundo({k: {**v, "n_inicial": n} for k, v in paises.items()}, semilla)
    m.simular(anios)
    return [dict(serie={k: [fila[k] for fila in s.historial] for k in SERIES},
                 revoluciones=[e["anio"] for e in s.eventos if e["evento"] == "revolucion"],
                 regimen_final=s.regimen, anios=len(s.historial), colapso=len(s.historial) < anios)
            for s in m.paises], m.migr.tolist(), m.inv.tolist()


def correr(nombre, escenarios, anios, semillas, n, salida):
    extra = {}
    if nombre == "mundo":   # los países conviven: una simulación por semilla con todos dentro
        with ProcessPoolExecutor() as ex:
            mundos = list(ex.map(_un_mundo, [(escenarios, sd, anios, n) for sd in range(semillas)]))
        res = [mundos[sd][0][i] for i in range(len(escenarios)) for sd in range(semillas)]
        extra = {"paises": list(escenarios),
                 "migracion_media": np.mean([m[1] for m in mundos], 0).round(1).tolist(),
                 "capital_cruzado_medio": np.mean([m[2] for m in mundos], 0).round(1).tolist()}
    else:
        tareas = [(c, sd, anios, n) for c in escenarios.values() for sd in range(semillas)]
        with ProcessPoolExecutor() as ex:
            res = list(ex.map(_una, tareas))
    out = {"experimento": nombre, "anios": anios, "semillas": semillas, "n_inicial": n, **extra, "escenarios": {}}
    for i, esc in enumerate(escenarios):
        rs = res[i * semillas:(i + 1) * semillas]
        d = {"parametros": escenarios[esc], "series": {},
             "revoluciones_por_simulacion": float(np.mean([len(r["revoluciones"]) for r in rs])),
             "regimen_final": {g: sum(r["regimen_final"] == g for r in rs) for g in {r["regimen_final"] for r in rs}},
             "colapsos": int(sum(r["colapso"] for r in rs))}
        for k in SERIES:
            m = np.full((semillas, anios), np.nan)
            for j, r in enumerate(rs):
                v = np.array(r["serie"][k], dtype=float)
                m[j, :v.size] = v
            with warnings.catch_warnings():
                warnings.simplefilter("ignore")
                d["series"][k] = {"media": np.nanmean(m, 0).round(4).tolist(),
                                  "p10": np.nanpercentile(m, 10, 0).round(4).tolist(),
                                  "p90": np.nanpercentile(m, 90, 0).round(4).tolist()}
        out["escenarios"][esc] = d
    os.makedirs(salida, exist_ok=True)
    with open(os.path.join(salida, f"{nombre}.json"), "w") as f:
        f.write(json.dumps(out, ensure_ascii=False).replace("NaN", "null"))
    with open(os.path.join(salida, f"{nombre}_final.csv"), "w", newline="") as f:
        wr = csv.writer(f)
        wr.writerow(["escenario"] + SERIES + ["revoluciones_por_simulacion"])
        for esc, d in out["escenarios"].items():
            ult = [np.nanmean(np.array(d["series"][k]["media"][-20:], dtype=float)) if any(
                x is not None for x in d["series"][k]["media"][-20:]) else float("nan") for k in SERIES]
            wr.writerow([esc] + [f"{x:.4f}" for x in ult] + [d["revoluciones_por_simulacion"]])
    return out


def figuras(out, salida):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    paneles = [("pib_pc", "PIB por habitante"), ("consumo_mediano", "Consumo del ciudadano mediano"),
               ("gini_riqueza", "Desigualdad de riqueza (Gini)"), ("top1_riqueza", "Riqueza del 1 % más rico"),
               ("hhi", "Concentración empresarial (HHI)"), ("recurso_renovable", "Recurso renovable restante"),
               ("confianza", "Confianza en el sistema"), ("presion_fiscal", "Ingresos públicos / PIB")]
    fig, ax = plt.subplots(2, 4, figsize=(20, 8.5))
    x = np.arange(1, out["anios"] + 1)
    for a, (k, t) in zip(ax.flat, paneles):
        for esc, d in out["escenarios"].items():
            a.plot(x, np.array(d["series"][k]["media"], dtype=float), label=esc, lw=1.8)
        a.set_title(t); a.set_xlabel("año"); a.grid(alpha=.25)
        if k == "pib_pc" or k == "consumo_mediano":
            a.set_yscale("log")
    ax.flat[0].legend(fontsize=7.5)
    fig.suptitle(f"{out['experimento']} — media de {out['semillas']} simulaciones", fontsize=14)
    fig.tight_layout()
    fig.savefig(os.path.join(salida, f"{out['experimento']}.png"), dpi=110)
    plt.close(fig)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("experimentos", nargs="*", default=list(EXPERIMENTOS) + ["mundo"])
    ap.add_argument("--anios", type=int, default=200)
    ap.add_argument("--semillas", type=int, default=12)
    ap.add_argument("--n", type=int, default=800)
    ap.add_argument("--salida", default="resultados")
    a = ap.parse_args()
    for e in a.experimentos:
        o = correr(e, MUNDO if e == "mundo" else EXPERIMENTOS[e], a.anios, a.semillas, a.n, a.salida)
        figuras(o, a.salida)
        print(f"[ok] {e}: {len(o['escenarios'])} escenarios x {a.semillas} semillas -> {a.salida}/{e}.json")
