"""Escenarios del libro. Cada escenario es un conjunto de cambios sobre `Parametros`.

Para crear uno nuevo basta añadir una entrada: no hay que tocar el modelo.
"""
from .modelo import Parametros

FORMAS_DE_GOBIERNO = {
    "Democracia (el dinero no pesa)": dict(regimen="democracia", poder_dinero=0.0),
    "Democracia del dinero": dict(regimen="democracia", poder_dinero=1.5),
    "Sorteo ciudadano": dict(regimen="sorteo"),
    "Tecnocracia": dict(regimen="tecnocracia"),
    "Oligarquía": dict(regimen="oligarquia"),
    "Autocracia": dict(regimen="autocracia"),
    "Estado mínimo (reglas fijas)": dict(regimen="democracia", politica_inicial="estado_minimo", politica_fija=True),
    "Colectivismo (reglas fijas)": dict(regimen="autocracia", politica_inicial="colectivista", politica_fija=True,
                                        propiedad_recursos="estatal", permitir_revolucion=False),
}

# El experimento central del libro: girar el dial del dinero en una democracia.
DIAL_DEL_DINERO = {f"kappa = {k:g}": dict(regimen="democracia", poder_dinero=k)
                   for k in (0.0, 0.25, 0.5, 1.0, 2.0, 4.0)}

# Materias primas: país pobre o rico en minerales, bajo tres formas de gobierno.
RECURSOS = {}
for etiqueta, ab in (("pocos minerales", 0.3), ("muchos minerales", 8.0)):
    for nombre, cambios in (("Democracia", dict(regimen="democracia", poder_dinero=0.0)),
                            ("Democracia del dinero", dict(regimen="democracia", poder_dinero=1.5)),
                            ("Autocracia", dict(regimen="autocracia"))):
        RECURSOS[f"{nombre} · {etiqueta}"] = dict(abundancia_minerales=ab, **cambios)

# Monopolios: mercados con fuertes efectos de red, con y sin dinero en la política.
MONOPOLIOS = {
    "Mercado normal · sin dinero": dict(rendimientos_escala=0.5, poder_dinero=0.0),
    "Efectos de red · sin dinero": dict(rendimientos_escala=2.0, poder_dinero=0.0),
    "Mercado normal · con dinero": dict(rendimientos_escala=0.5, poder_dinero=1.5),
    "Efectos de red · con dinero": dict(rendimientos_escala=2.0, poder_dinero=1.5),
}

# Poblaciones distintas bajo la misma democracia sin dinero.
POBLACIONES = {
    "Referencia": dict(),
    "Muy desigual al nacer": dict(desigualdad_inicial=1.8),
    "Poco formada": dict(educacion_inicial=0.15),
    "Individualista": dict(altruismo_medio=0.05),
    "Solidaria": dict(altruismo_medio=0.45),
    "Talento muy hereditario": dict(herencia_habilidad=0.8),
}

# Tipos de democracia: ¿cuánto vale el voto de cada uno?
TIPOS_DE_DEMOCRACIA = {
    "Una persona, un voto": dict(tipo_voto="igual"),
    "Voto = 1 + impuestos pagados": dict(tipo_voto="impuestos", factor_impuestos=1.0),
    "Voto = 1 + 5 x impuestos": dict(tipo_voto="impuestos", factor_impuestos=5.0),
    "Voto proporcional a impuestos": dict(tipo_voto="impuestos_puro"),
    "Censitario (mitad que más paga)": dict(tipo_voto="censitario"),
    "Un voto, pero con dinero": dict(tipo_voto="igual", poder_dinero=1.5),
    "Sorteo ciudadano": dict(regimen="sorteo"),
}

# Un mundo de cinco países que compiten por capital y personas (ver mundo.py).
MUNDO = {
    "A · Democracia, un voto": dict(regimen="democracia"),
    "B · Democracia, voto por impuestos": dict(regimen="democracia", tipo_voto="impuestos", factor_impuestos=5.0),
    "C · Democracia del dinero": dict(regimen="democracia", poder_dinero=1.5),
    "D · Autocracia rica en minerales": dict(regimen="autocracia", abundancia_minerales=8.0),
    "E · Estado mínimo (refugio fiscal)": dict(regimen="democracia", politica_inicial="estado_minimo", politica_fija=True),
}

# ¿Empobrece el voto por impuestos cuando los pobres no pueden pagar la educación?
EDUCACION_Y_VOTO = {
    "Un voto · educación sin restricción": dict(tipo_voto="igual"),
    "Voto por impuestos · sin restricción": dict(tipo_voto="impuestos_puro"),
    "Un voto · familias con restricción": dict(tipo_voto="igual", restriccion_credito=True),
    "Voto por impuestos · con restricción": dict(tipo_voto="impuestos_puro", restriccion_credito=True),
}

# Compra de votos con subsidios: jubilación, pensión y subsidio de inactividad se votan.
_B = dict(estado_bienestar=True, restriccion_credito=True)
COMPRA_DE_VOTOS = {
    "Un voto · sin compra de votos": dict(_B, tipo_voto="igual"),
    "Un voto · compra de votos": dict(_B, tipo_voto="igual", clientelismo=1.0),
    "Un voto · compra de votos fuerte": dict(_B, tipo_voto="igual", clientelismo=3.0),
    "Un voto · compra, poca formación": dict(_B, tipo_voto="igual", clientelismo=1.0, educacion_inicial=0.15),
    "Voto 1+5x impuestos · compra": dict(_B, tipo_voto="impuestos", factor_impuestos=5.0, clientelismo=1.0),
    "Voto por impuestos · compra": dict(_B, tipo_voto="impuestos_puro", clientelismo=1.0),
    "Voto por impuestos · sin compra": dict(_B, tipo_voto="impuestos_puro"),
}

# Deuda pública: ¿es más fácil comprar votos cuando se paga con dinero prestado?
_D = dict(_B, deuda_publica=True)
DEUDA = {
    "Un voto · sin compra": dict(_D),
    "Un voto · compra de votos": dict(_D, clientelismo=1.0),
    "Un voto · compra fuerte": dict(_D, clientelismo=3.0),
    "Un voto · compra fuerte · déficit máx. 1 %": dict(_D, clientelismo=3.0, regla_fiscal=0.01),
    "Voto por impuestos · sin compra": dict(_D, tipo_voto="impuestos_puro"),
    "Voto por impuestos · compra fuerte": dict(_D, tipo_voto="impuestos_puro", clientelismo=3.0),
}

EXPERIMENTOS = {
    "deuda": DEUDA,
    "educacion_y_voto": EDUCACION_Y_VOTO,
    "compra_de_votos": COMPRA_DE_VOTOS,
    "tipos_de_democracia": TIPOS_DE_DEMOCRACIA,
    "formas_de_gobierno": FORMAS_DE_GOBIERNO,
    "dial_del_dinero": DIAL_DEL_DINERO,
    "recursos": RECURSOS,
    "monopolios": MONOPOLIOS,
    "poblaciones": POBLACIONES,
}


def parametros(cambios: dict, semilla: int = 0, **extra) -> Parametros:
    return Parametros(**{**cambios, **extra, "semilla": semilla})
