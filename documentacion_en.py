#!/usr/bin/env python3
"""Genera docs/en/GLOSSARY.md: glosario en inglés de los identificadores en español del código.
    python documentacion_en.py
Los nombres y los valores por defecto se leen de las clases del modelo, así que el glosario no puede quedar desfasado:
si se añade un parámetro, un campo de política o un indicador sin descripción en inglés, el script falla."""
import os
from dataclasses import fields
from simpol import Sociedad, Parametros, Politica

P = {  # Parametros
 "n_inicial": "Initial number of adults.", "poblacion_max": "Technical cap on population size.",
 "sigma_habilidad": "Dispersion of innate skill (lognormal).", "herencia_habilidad": "Share of skill inherited from the parent (0 = none).",
 "desigualdad_inicial": "Lognormal dispersion of initial wealth.", "altruismo_medio": "Mean weight of others' welfare in a voter's utility (0–1).",
 "educacion_inicial": "Mean initial education (0–1).", "fecundidad": "Children per adult (one-parent households); about 1 = replacement.",
 "alfa": "Capital share in production.", "gamma": "Share of the renewable resource in production.", "depreciacion": "Capital depreciation rate.",
 "elasticidad_trabajo": "Elasticity of work effort to the marginal tax rate.", "ventaja_riqueza": "Extra return on large fortunes (wealth-attained advantage).",
 "prima_educacion": "Education premium: productivity = skill × (1 + premium × education).", "crecimiento_ptf": "Maximum yearly growth of total factor productivity.",
 "subsistencia_rel": "Subsistence consumption relative to initial income per head.",
 "n_empresas": "Initial number of firms.", "rendimientos_escala": "Returns to scale ψ in firm growth (0 = pure Gibrat; higher = large firms grow faster).",
 "elasticidad_demanda": "Demand elasticity ε; Lerner margin = HHI / ε.", "entrada_base": "Baseline firm entry per year, e₀, without barriers.",
 "abundancia_minerales": "Mineral abundance (1 ≈ mineral rent of 5% of initial output).", "regeneracion": "Logistic regeneration rate of the renewable resource.",
 "extraccion_renovable": "Baseline extraction rate of the renewable resource.", "extraccion_mineral": "Baseline extraction rate of minerals.",
 "propiedad_recursos": "Ownership of natural resources: `concentrada` (concentrated), `comunal` (communal) or `estatal` (state).",
 "mal_holandes": "Drag on productivity growth from dependence on mineral rents (Dutch disease).",
 "regimen": "Form of government: `democracia`, `sorteo` (sortition), `tecnocracia`, `oligarquia`, `autocracia`.",
 "poder_dinero": "Weight of private money κ (0 = money has no weight).",
 "estado_bienestar": "Welfare instruments on: retirement age, pension and inactivity benefit are voted.",
 "deuda_publica": "Public debt on: the state may run a deficit, which is voted.", "regla_fiscal": "Legal cap on the deficit, as a share of output.",
 "coste_impago": "Fall in output the year after a default (decays by 25% a year).", "perdida_bancaria": "Share of everyone's savings lost in the banking crisis that follows a default.",
 "limite_deuda": "Debt-to-output ratio at which lending stops and default occurs.",
 "clientelismo": "Benefit-linked electoral loyalty λ (0 = off). The identifier keeps its original Spanish name; the paper does not call this clientelism.",
 "plataforma_electoral": "Electoral platform on the ballot: `None` = present whenever λ > 0 (original behaviour); `True`/`False` forces it, to separate loyalty from the menu.",
 "restriccion_credito": "Credit-constrained schooling: private education depends on what the household can pay.",
 "coste_educacion": "Income, in medians, with which a household pays for all of a child's education.",
 "intensidad_captura": "Capture intensity c in capture = 1 − exp(−c·κ·m).", "forma_captura": "Functional form of capture: `exp`, `lineal`, `logistica`, `potencia`.",
 "fuerza_persuasion": "Utility that advertising adds for a voter with no education (persuasion strength).", "tasa_donacion": "Share of wealth donated by the top wealth decile.",
 "agenda_dureza": "Agenda severity: platforms on the ballot = ceil(n / (1 + severity·κ)).", "donacion_beneficios": "Share of monopoly profit donated by firm owners (0 = original).",
 "menu_desregulador": "Adds to the ballot the status quo without antitrust policy (deregulation platform).",
 "canal_agenda": "Switch of the agenda channel.", "canal_persuasion": "Switch of the persuasion channel.", "canal_captura": "Switch of the capture channel.",
 "tipo_voto": "Vote weighting: `igual` (equal), `impuestos` (1 + factor × taxes/mean), `impuestos_puro` (proportional to taxes), `censitario` (top half of taxpayers).",
 "factor_impuestos": "Weight of taxes paid in the vote when `tipo_voto = impuestos`.",
 "movilidad_capital": "Capital mobility between countries (0 = capital cannot leave). Only used inside a `Mundo`.",
 "apertura_inmigracion": "Openness to immigration (0 = closed border). Only used inside a `Mundo`.",
 "legislatura": "Years between elections.", "politica_inicial": "Name of the initial policy platform (a key of `ARQUETIPOS`).",
 "politica_fija": "If true, the regime never changes the policy (fixed rules).", "evasion_max": "Maximum tax evasion by the wealthy.",
 "perdida_inseguridad": "Fall in output without spending on security and justice.", "ineficiencia_plan": "Output loss under full state ownership (a debatable assumption).",
 "umbral_revuelta": "Unrest threshold above which a revolution can occur.", "permitir_revolucion": "Allows revolutions (regime change).",
 "decisor_llm": "Optional language-model decision layer (see `simpol/llm.py`); `None` in every reported run.", "semilla": "Random seed.",
}
POL = {  # Politica
 "nombre": "Name of the platform.", "irpf_nivel": "Average income-tax rate paid by the median labour income.", "irpf_prog": "Progressivity: rate_i = level × (income_i / median)^prog.",
 "imp_capital": "Flat tax on capital income, profits and resource rents.", "imp_patrimonio": "Yearly wealth tax on wealth above the exemption.",
 "exencion_patrimonio": "Wealth-tax exemption, in multiples of mean wealth.", "iva": "Consumption tax.", "imp_sucesiones": "Inheritance tax on bequests above mean wealth.",
 "regalia": "Share of natural-resource rent kept by the state (royalty).", "antimonopolio": "Antitrust strength (0 = none, 1 = aggressive break-up of dominant firms).",
 "extraccion": "Multiplier of the resource extraction rate.", "propiedad_estatal": "Share of productive capital owned by the state.",
 "compresion_salarial": "Wage compression (0 = market wages, 1 = equal wages).", "gasto_transferencias": "Budget share: transfers.", "gasto_educacion": "Budget share: education.",
 "gasto_sanidad": "Budget share: health.", "gasto_infra": "Budget share: infrastructure.", "gasto_seguridad": "Budget share: security and justice.",
 "edad_jubilacion": "Retirement age (welfare instruments on).", "pension": "Public pension, in multiples of the median net wage.",
 "subsidio_inactividad": "Inactivity benefit for working-age people who do not work, in multiples of the median net wage.",
 "deficit": "Target total deficit, interest included, as a share of output (public debt on).",
}
IND = {  # indicadores anuales (Sociedad.historial)
 "anio": "Year.", "regimen": "Form of government in force.", "programa": "Name of the platform in force.", "poblacion": "Population, children included.", "adultos": "Adults.",
 "pib": "Output.", "pib_pc": "Output per head (population at the end of the year).", "ptf": "Total factor productivity A.",
 "consumo_medio": "Mean consumption of adults.", "consumo_mediano": "Median consumption of adults; the main outcome of the paper.",
 "bienestar": "Mean log consumption relative to subsistence. The paper reports it as a consumption measure, not as welfare in a broad sense.",
 "gini_riqueza": "Gini coefficient of wealth.", "gini_consumo": "Gini coefficient of consumption.", "top1_riqueza": "Wealth share of the top 1%.", "top10_riqueza": "Wealth share of the top 10%.",
 "pobreza": "Share of adults consuming below subsistence.", "pobreza_relativa": "Share of adults consuming below half the median.",
 "congruencia": "Congruence: whether the winning platform is the one that would win without money (averaged over years and seeds in the paper).",
 "hhi": "Herfindahl–Hirschman index of firm shares.", "margen_monopolio": "Lerner margin m.", "n_empresas": "Number of firms.", "captura": "Regulatory capture (0–1).",
 "recurso_renovable": "Renewable stock relative to its carrying capacity.", "recurso_mineral": "Mineral stock relative to the initial stock.", "renta_mineral_pib": "Mineral rent over output.",
 "salario_mediano": "Median labour income of those who work.", "tasa_ahorro": "Saving rate of adults.", "crisis": "Crisis state after a default.",
 "deuda_pib": "Public debt over output.", "deficit_pib": "Realised deficit over output.", "interes_ingresos": "Interest payments over public revenue.", "impagos": "Cumulative number of defaults.",
 "gasto_publico_pib": "Public spending over output.", "prestaciones_pib": "Pensions and benefits over output.", "tasa_actividad": "Share of adults who work.",
 "inactivos_con_subsidio": "Working-age adults who do not work, as a share of adults.", "jubilados": "Retired adults as a share of adults.",
 "edad_jubilacion": "Retirement age in force.", "pension": "Pension in force.", "subsidio_inactividad": "Inactivity benefit in force.",
 "fuga_capital": "Residents' capital invested abroad over residents' capital (world runs).", "capital_extranjero": "Foreign capital over installed capital (world runs).",
 "saldo_migratorio": "Net migration over the initial population (world runs).", "presion_fiscal": "Public revenue over output.", "corrupcion": "Share of revenue diverted.",
 "confianza": "Mean trust of adults (0–1).", "malestar": "Unrest index.", "herencia_posicion": "Correlation between the wealth rank of adults aged 30–59 and the rank of their household of origin.",
 "educacion": "Mean education of adults.", "muertes_privacion": "Deaths from deprivation in the year.", "edad_muerte": "Mean age at death in the year.",
 "irpf_nivel": "Policy in force: income-tax level.", "irpf_prog": "Policy in force: income-tax progressivity.", "imp_capital": "Policy in force: capital tax.",
 "imp_patrimonio": "Policy in force: wealth tax.", "iva": "Policy in force: consumption tax.", "imp_sucesiones": "Policy in force: inheritance tax.", "regalia": "Policy in force: royalty.",
 "antimonopolio": "Policy in force: antitrust strength chosen by voters.", "extraccion": "Policy in force: extraction multiplier.",
 "gasto_transferencias": "Policy in force: transfer share of the budget.", "gasto_educacion": "Policy in force: education share.", "gasto_infra": "Policy in force: infrastructure share.",
 "gasto_seguridad": "Policy in force: security share.",
}

def tabla(titulo, clase, desc):
    campos = fields(clase); nombres = [f.name for f in campos]
    assert set(nombres) == set(desc), (set(nombres) ^ set(desc))
    filas = "".join(f"| `{f.name}` | `{f.default!r}` | {desc[f.name]} |\n" for f in campos)
    return f"## {titulo}\n\n| Identifier | Default | Meaning |\n|---|---|---|\n{filas}\n"

if __name__ == "__main__":
    ind = list(Sociedad(Parametros(semilla=0)).simular(2)[-1])
    assert set(ind) == set(IND), (set(ind) ^ set(IND))
    md = ("# Glossary of identifiers\n\nThe code was written in Spanish. This file gives the English meaning of every model parameter, every field of the policy vector and "
          "every yearly indicator. It is generated by `documentacion_en.py` from the classes of the model, so names and defaults always match the code.\n\n"
          + tabla("Model parameters (`simpol.Parametros`)", Parametros, P)
          + tabla("Policy vector (`simpol.Politica`)", Politica, POL)
          + "## Yearly indicators (`Sociedad.historial`)\n\nEach element of `historial` is a dictionary with these keys, recorded at the end of the year.\n\n| Key | Meaning |\n|---|---|\n"
          + "".join(f"| `{k}` | {IND[k]} |\n" for k in ind)
          + "\n## Other Spanish terms that appear in file and function names\n\n| Spanish | English |\n|---|---|\n"
          + "".join(f"| {a} | {b} |\n" for a, b in [
              ("sociedad", "society (one country)"), ("mundo", "world (several countries linked by capital and migration)"), ("paso", "step (one year)"), ("simular", "simulate"),
              ("semilla", "seed"), ("anios", "years"), ("escenario", "scenario"), ("regímenes / regimenes", "forms of government"), ("decidir", "decide (the election or the ruler's choice)"),
              ("voz", "voice"), ("captura", "capture"), ("incidencia", "incidence (who pays and who receives under a platform)"), ("candidatas", "candidate platforms"),
              ("electoralista", "the additional electoral platform of experiments E6 and E7"), ("mutar", "mutate (generate a reform of the current policy)"),
              ("resultados", "results"), ("figuras", "figures"), ("robustez", "robustness"), ("contrastes", "paired contrasts"), ("sensibilidad", "sensitivity"),
              ("lealtad", "loyalty"), ("plataforma / programa", "platform"), ("deuda", "debt"), ("impago", "default"), ("voto", "vote")]))
    os.makedirs(os.path.join("docs", "en"), exist_ok=True)
    open(os.path.join("docs", "en", "GLOSSARY.md"), "w", encoding="utf-8").write(md)
    print("ok docs/en/GLOSSARY.md", len(P), "parameters,", len(POL), "policy fields,", len(ind), "indicators")
