#!/usr/bin/env python3
"""Compacta resultados/*.json en panel/datos.json para el panel web (panel/index.html)."""
import json, csv, math
M = ["consumo_mediano", "pib_pc", "top1_riqueza", "gini_riqueza", "hhi", "captura", "confianza",
     "recurso_renovable", "presion_fiscal", "corrupcion", "herencia_posicion", "extraccion",
     "salario_mediano", "tasa_ahorro", "poblacion", "fuga_capital", "capital_extranjero", "saldo_migratorio",
     "tasa_actividad", "prestaciones_pib", "pension", "subsidio_inactividad", "edad_jubilacion", "deuda_pib", "educacion"]
EXPS = ["dial_del_dinero", "tipos_de_democracia", "educacion_y_voto", "compra_de_votos", "deuda", "mundo", "formas_de_gobierno", "monopolios", "recursos", "poblaciones"]
PASO = 4
def r3(x):
    if x is None or (isinstance(x, float) and math.isnan(x)): return None
    return float(f"{x:.3g}")
def fin(e):
    return {r["escenario"]: r for r in csv.DictReader(open(f"resultados/{e}_final.csv"))}
out = {"metricas": M, "experimentos": {}}
for e in EXPS:
    d = json.load(open(f"resultados/{e}.json"))
    f = fin(e)
    anios = list(range(PASO, d["anios"] + 1, PASO))
    esc = {}
    for n, v in d["escenarios"].items():
        esc[n] = {"s": {m: [[r3(v["series"][m][q][a - 1]) for a in anios] for q in ("media", "p10", "p90")] for m in M},
                  "fin": {m: r3(float(f[n][m])) for m in M + ["congruencia", "edad_muerte", "pobreza_relativa", "impagos", "gasto_educacion", "gasto_transferencias"]},
                  "rev": v["revoluciones_por_simulacion"]}
    out["experimentos"][e] = {"anios": anios, "semillas": d["semillas"], "n": d["n_inicial"], "escenarios": esc}
F = {e: fin(e) for e in EXPS}
g = lambda e, n, m: float(F[e][n][m])
pc = lambda x: f"{100 * x:.0f} %"
D, G, R, MO, P = (F[e] for e in ("dial_del_dinero", "formas_de_gobierno", "recursos", "monopolios", "poblaciones"))
d0, d4 = "kappa = 0", "kappa = 4"
out["lecturas"] = {
 "dial_del_dinero": [
  f"Con el dial a cero, el ciudadano mediano acaba consumiendo {g('dial_del_dinero', d0, 'consumo_mediano'):.0f} unidades; con el dial a 4, {g('dial_del_dinero', d4, 'consumo_mediano'):.0f}. La caída empieza a notarse a partir de kappa = 1.",
  f"El 1 % más rico pasa de poseer el {pc(g('dial_del_dinero', d0, 'top1_riqueza'))} de la riqueza al {pc(g('dial_del_dinero', d4, 'top1_riqueza'))}, y la concentración empresarial (HHI) de {g('dial_del_dinero', d0, 'hhi'):.2f} a {g('dial_del_dinero', d4, 'hhi'):.2f}.",
  f"Con kappa = 4 solo el {pc(g('dial_del_dinero', d4, 'congruencia'))} de las elecciones las gana el programa que habría ganado sin dinero.",
  "Durante el primer siglo las curvas apenas se separan: el daño llega tarde, cuando los monopolios ya están consolidados y el regulador capturado."],
 "formas_de_gobierno": [
  f"Consumo final del ciudadano mediano: democracia sin dinero {g('formas_de_gobierno', 'Democracia (el dinero no pesa)', 'consumo_mediano'):.0f}, sorteo {g('formas_de_gobierno', 'Sorteo ciudadano', 'consumo_mediano'):.0f}, tecnocracia {g('formas_de_gobierno', 'Tecnocracia', 'consumo_mediano'):.0f}, democracia del dinero {g('formas_de_gobierno', 'Democracia del dinero', 'consumo_mediano'):.0f}, oligarquía {g('formas_de_gobierno', 'Oligarquía', 'consumo_mediano'):.0f}, colectivismo {g('formas_de_gobierno', 'Colectivismo (reglas fijas)', 'consumo_mediano'):.0f}, estado mínimo {g('formas_de_gobierno', 'Estado mínimo (reglas fijas)', 'consumo_mediano'):.0f}, autocracia {g('formas_de_gobierno', 'Autocracia', 'consumo_mediano'):.0f}.",
  f"La autocracia agota el recurso renovable (queda el {pc(g('formas_de_gobierno', 'Autocracia', 'recurso_renovable'))}) y el 1 % acumula el {pc(g('formas_de_gobierno', 'Autocracia', 'top1_riqueza'))} de la riqueza.",
  f"La tecnocracia iguala a la democracia en consumo, pero con menos confianza ({g('formas_de_gobierno', 'Tecnocracia', 'confianza'):.2f} frente a {g('formas_de_gobierno', 'Democracia (el dinero no pesa)', 'confianza'):.2f}). Ojo: optimiza justo lo que el modelo mide, así que parte con ventaja.",
  "El colectivismo se simula con las revoluciones desactivadas; con ellas activadas cae entre los años 11 y 15 en las 8 pruebas hechas."],
 "monopolios": [
  f"Los efectos de red por sí solos cuestan poco si el regulador es independiente: el consumo mediano baja de {g('monopolios', 'Mercado normal · sin dinero', 'consumo_mediano'):.0f} a {g('monopolios', 'Efectos de red · sin dinero', 'consumo_mediano'):.0f}.",
  f"Con dinero en la política y efectos de red a la vez, el HHI llega a {g('monopolios', 'Efectos de red · con dinero', 'hhi'):.2f} y el consumo mediano se queda en {g('monopolios', 'Efectos de red · con dinero', 'consumo_mediano'):.0f}.",
  "La combinación hace más daño que la suma de las dos causas por separado."],
 "recursos": [
  f"Con muchos minerales, la democracia acaba con menos consumo mediano ({g('recursos', 'Democracia · muchos minerales', 'consumo_mediano'):.0f}) que con pocos ({g('recursos', 'Democracia · pocos minerales', 'consumo_mediano'):.0f}).",
  f"En la autocracia la diferencia es de {g('recursos', 'Autocracia · pocos minerales', 'consumo_mediano'):.1f} a {g('recursos', 'Autocracia · muchos minerales', 'consumo_mediano'):.1f}.",
  "Esta «maldición de los recursos» depende de un supuesto explícito del modelo (parámetro mal_holandes): las rentas minerales frenan la productividad. Con mal_holandes = 0 hay que repetir el experimento antes de afirmarlo."],
 "poblaciones": [
  "Bajo una misma democracia sin dinero, la desigualdad de partida se borra: el reparto final es casi idéntico al de referencia.",
  f"Una población poco formada llega más pobre ({g('poblaciones', 'Poco formada', 'consumo_mediano'):.0f} frente a {g('poblaciones', 'Referencia', 'consumo_mediano'):.0f}).",
  f"Cuando el talento es muy hereditario, la posición de los padres predice mucho más la de los hijos (correlación {g('poblaciones', 'Talento muy hereditario', 'herencia_posicion'):.2f} frente a {g('poblaciones', 'Referencia', 'herencia_posicion'):.2f})."],
}
T = "tipos_de_democracia"
F.update({e: fin(e) for e in EXPS if e not in F})
C_ESC = list(F["compra_de_votos"]); D_ESC = list(F["deuda"])
mundo = json.load(open("resultados/mundo.json"))
mig = mundo["migracion_media"]; nom = mundo["paises"]
ent = [sum(mig[i][j] for i in range(len(nom))) for j in range(len(nom))]
sal = [sum(mig[i]) for i in range(len(nom))]
jmax = max(range(len(nom)), key=lambda j: ent[j]); imax = max(range(len(nom)), key=lambda i: sal[i])
out["lecturas"][T] = [
  f"Cuando el voto pesa según los impuestos pagados, los votantes eligen impuestos más bajos y menos transferencias (del {pc(g(T, 'Una persona, un voto', 'gasto_transferencias'))} del presupuesto al {pc(g(T, 'Voto proporcional a impuestos', 'gasto_transferencias'))}) y un IRPF casi plano.",
  f"En este modelo eso no empobrece al ciudadano mediano: consume {g(T, 'Voto proporcional a impuestos', 'consumo_mediano'):.0f} frente a {g(T, 'Una persona, un voto', 'consumo_mediano'):.0f}. Sí baja la confianza en el sistema ({g(T, 'Voto proporcional a impuestos', 'confianza'):.2f} frente a {g(T, 'Una persona, un voto', 'confianza'):.2f}).",
  f"El voto ponderado por impuestos no concentra la riqueza como lo hace el dinero en campaña: con un voto por persona pero con dinero (kappa = 1,5), el 1 % llega al {pc(g(T, 'Un voto, pero con dinero', 'top1_riqueza'))} y el consumo mediano cae a {g(T, 'Un voto, pero con dinero', 'consumo_mediano'):.0f}.",
  "Cautela: el modelo no tiene crisis de demanda ni servicios que solo el Estado pueda dar a los pobres más allá de escuela y sanidad; con esos mecanismos el resultado podría cambiar."]
out["lecturas"]["mundo"] = [
  f"Las personas se van al país donde más se consume: {nom[jmax]} recibe de media {ent[jmax]:.0f} inmigrantes por simulación y {nom[imax]} pierde {sal[imax]:.0f} emigrantes (partía de {mundo['n_inicial']} adultos).",
  f"El capital sigue al rendimiento neto de impuestos y de riesgo: de la autocracia sale el {pc(g('mundo', nom[3], 'fuga_capital'))} del capital de sus residentes y solo el {pc(g('mundo', nom[3], 'capital_extranjero'))} del capital instalado allí es extranjero.",
  f"El refugio fiscal no atrae capital en este mundo ({pc(g('mundo', nom[4], 'capital_extranjero'))} de capital extranjero): impuestos bajos, pero sin seguridad jurídica ni competencia el rendimiento es peor.",
  "Los dos países que más reciben son las dos democracias sin dinero en campaña; la democracia del dinero queda en medio."]
E, C, DD = "educacion_y_voto", "compra_de_votos", "deuda"
out["lecturas"][E] = [
  f"Sin restricción, el voto proporcional a impuestos da un consumo mediano de {g(E, 'Voto por impuestos · sin restricción', 'consumo_mediano'):.0f} frente a {g(E, 'Un voto · educación sin restricción', 'consumo_mediano'):.0f} con un voto por persona.",
  f"Cuando las familias pobres no pueden pagar la educación, la diferencia se mantiene: {g(E, 'Voto por impuestos · con restricción', 'consumo_mediano'):.0f} frente a {g(E, 'Un voto · familias con restricción', 'consumo_mediano'):.0f}.",
  f"El motivo: con voto por impuestos los votantes dedican más presupuesto a la escuela pública ({pc(g(E, 'Voto por impuestos · con restricción', 'gasto_educacion'))} frente a {pc(g(E, 'Un voto · familias con restricción', 'gasto_educacion'))}) y recortan las transferencias.",
  "El coste aparece en otra parte: menos confianza y más pobreza relativa."]
out["lecturas"][C] = [
  f"Sin compra de votos, consumo mediano de {g(C, 'Un voto · sin compra de votos', 'consumo_mediano'):.0f}; con compra fuerte, {g(C, 'Un voto · compra de votos fuerte', 'consumo_mediano'):.0f}. Con compra moderada la diferencia queda dentro del margen de error.",
  f"Con voto por impuestos la compra de votos apenas se nota: {g(C, 'Voto por impuestos · compra', 'consumo_mediano'):.0f} frente a {g(C, 'Voto por impuestos · sin compra', 'consumo_mediano'):.0f}.",
  f"No aparece una masa permanente de inactivos: al final trabaja entre el {pc(min(g(C, n, 'tasa_actividad') for n in C_ESC))} y el {pc(max(g(C, n, 'tasa_actividad') for n in C_ESC))} de los adultos en todos los escenarios.",
  "El daño viene de la inversión recortada para pagar las prestaciones. La fuerza de la lealtad del beneficiario es un supuesto del modelo."]
out["lecturas"][DD] = [
  f"En esta economía, que crece más del 2 % anual, la deuda se queda entre el {pc(min(g(DD, n, 'deuda_pib') for n in D_ESC))} y el {pc(max(g(DD, n, 'deuda_pib') for n in D_ESC))} del PIB y casi no hay impagos.",
  f"La compra fuerte de votos pagada con déficit deja el consumo mediano en {g(DD, 'Un voto · compra fuerte', 'consumo_mediano'):.0f} frente a {g(DD, 'Un voto · sin compra', 'consumo_mediano'):.0f}; con voto por impuestos, {g(DD, 'Voto por impuestos · compra fuerte', 'consumo_mediano'):.0f} frente a {g(DD, 'Voto por impuestos · sin compra', 'consumo_mediano'):.0f}.",
  "Con crecimiento lento (0,5 % anual, fuera de este panel) poder endeudarse cuesta un 5 % de consumo medio y la compra de votos multiplica por cinco los impagos.",
  "Cada impago cuesta alrededor de un 8 % de consumo durante cinco años."]
s = json.dumps(out, ensure_ascii=False, separators=(",", ":"))
open("panel/datos.json", "w").write(s)
print(len(s) // 1024, "KB")
for k, v in out["lecturas"].items(): print(k, *v, sep="\n  ")
