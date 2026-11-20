# Las reglas del universo simulado

Versión 0.1 · código en `simpol/` · un paso = un año · todo supuesto es un parámetro de `Parametros` (modelo.py)

## 1. Los individuos

Cada persona tiene, de por vida o heredado:

| Rasgo | Qué es | De dónde sale |
|---|---|---|
| Talento | productividad innata | lotería al nacer, en parte heredada del padre (`herencia_habilidad`) |
| Educación (0–1) | multiplica la productividad | se fija a los 18: escuela pública + riqueza de la familia. Cuanta más escuela pública, menos pesa la cuna |
| Riqueza | capital que posee | ahorro propio + herencias |
| Propensión al ahorro | parte de la renta que no gasta | rasgo personal; sube con la riqueza |
| Altruismo (0–1) | peso del bienestar ajeno al votar | rasgo personal, medio heredado |
| Gusto por el riesgo | probabilidad de fundar empresa | lotería |
| Confianza (0–1) | legitimidad que concede al sistema | se actualiza cada año (regla 7) |

**Nacer.** Entre los 22 y los 40 años cada adulto puede tener hijos. La probabilidad depende de sus recursos: con consumo por debajo de la subsistencia nacen (y sobreviven) menos; con holgura, más; y la educación la reduce (transición demográfica).
**Morir.** De viejo (la sanidad pública alarga la vida de todos; sin ella, solo la del rico) o de privación si no alcanza la subsistencia.
**Heredar.** La riqueza, las empresas y los derechos sobre recursos pasan a los hijos (o hermanos) tras el impuesto de sucesiones.

## 2. Sueldos, ahorro y gastos

1. **Producción** = productividad total × trabajo^0,61 × capital^0,33 × recurso renovable^0,06, más la venta de minerales.
2. **Sueldo** de cada uno = su parte del trabajo total (talento × educación × esfuerzo). El esfuerzo baja cuando sube su tipo marginal de impuestos (`elasticidad_trabajo`).
3. **Rentas del capital**: proporcionales a la riqueza, con una pequeña ventaja para las fortunas grandes (`ventaja_riqueza`).
4. **Beneficios de monopolio**: van a los dueños de las empresas y salen del bolsillo de los demás (regla 3).
5. **Gasto**: primero la subsistencia; del resto se gasta lo que no se ahorra, más un 3 % de la riqueza. Quien no llega, tira de ahorros.
6. **Ahorro** = renta neta − gasto; se suma a la riqueza, que se deprecia un 5 % anual.

## 3. Empresas y monopolios

- 40 empresas iniciales con dueño. Crecen al azar, y la grande crece algo más (`rendimientos_escala`, efectos de red).
- El margen que cobran sube con la concentración (HHI / elasticidad de la demanda) y causa una pérdida de producción.
- Entran empresas nuevas fundadas por gente con algo de capital y gusto por el riesgo; la concentración y la captura del regulador levantan barreras.
- La política antimonopolio trocea a quien supera un tope de cuota, salvo que el regulador esté capturado.

## 4. Materias primas

- **Renovable** (tierra, bosque, pesca): se regenera con una curva logística. Si se extrae más de lo que crece, se agota y la producción cae.
- **Minerales**: no se regeneran; dan una renta a quien tenga los derechos (pocos propietarios, todos por igual o el Estado, `propiedad_recursos`). El gobierno fija el ritmo de extracción y la regalía.
- Supuesto discutible: la dependencia de rentas minerales frena la productividad (`mal_holandes`).

## 5. Impuestos y gasto público

Impuestos: IRPF con nivel y progresividad, impuesto plano al capital, patrimonio (con exención), IVA, sucesiones y regalías. Los ricos evaden más cuanto menos se gasta en justicia y seguridad.
Gasto, en cinco partidas: transferencias (igual para todos), educación (movilidad y productividad), sanidad (esperanza de vida), infraestructura (productividad), seguridad y justicia (menos evasión, menos pérdida por inseguridad, y represión en regímenes autoritarios).
Una parte de los ingresos se desvía (corrupción): más cuanto menor es el grupo al que el gobierno debe contentar, menos con justicia independiente y población formada.

## 6. Quién decide: regímenes y tipos de democracia

Cada 4 años se elige entre el statu quo, cinco reformas pequeñas y siete programas tipo (socialdemócrata, liberal, estado mínimo, pro capital, redistributivo, conservacionista, colectivista). Cada adulto calcula cuánto ganaría o perdería él el año que viene con cada programa. Es miope: el futuro (educación, infraestructura, agotamiento de recursos) solo le pesa en proporción a su formación.

| Régimen | Quién decide |
|---|---|
| Democracia, un voto por persona | mayoría a dos vueltas |
| Democracia con voto por impuestos | voto = 1 + factor × impuestos pagados / media; también proporcional puro o censitario |
| Democracia del dinero (kappa > 0) | un voto por persona, pero el dinero (a) decide qué programas llegan a las urnas, (b) persuade al votante menos formado, (c) captura al regulador entre elecciones |
| Sorteo | asamblea de 60 ciudadanos al azar |
| Tecnocracia | un planificador que maximiza el bienestar medio medido |
| Oligarquía | el 5 % más rico, con voto proporcional a su riqueza |
| Autocracia | una camarilla que maximiza su renta sin provocar una revuelta |
| Reglas fijas | estado mínimo o colectivismo, sin elecciones |

## 7. Legitimidad y revolución

La confianza sube si llego a fin de mes, si no vivo mucho peor que el vecino mediano, si mi voto cuenta y si la economía crece; baja con la corrupción. Cuando el malestar (desconfianza, agravada por la privación) supera un umbral, menos la represión, puede estallar una revolución: se destruye riqueza, se expropia a la cúspide y el régimen cambia a democracia (más probable con población formada) o a autocracia.

## 8. El mundo: varios países

- **Personas**: los adultos jóvenes comparan su consumo con el del ciudadano mediano del país más rico que los admita; si la ganancia supera el coste de emigrar, parte se va con su formación y su dinero.
- **Capital**: los ahorradores comparan el rendimiento neto en casa y fuera (impuestos, corrupción, malestar) y mueven capital hacia el mejor destino; allí produce, paga salarios e impuestos, y repatría el resto.
- **Minerales**: precio mundial único, que sube si la economía mundial crece más que la extracción.

## 9. Qué se mide cada año

PIB, consumo y salario medianos, tasa de ahorro, Gini, riqueza del 1 % y del 10 %, pobreza absoluta y relativa, HHI y margen de monopolio, captura del regulador, recursos restantes, presión fiscal, corrupción, confianza, malestar, herencia de la posición social, educación, edad al morir, población, fuga de capital, capital extranjero, saldo migratorio, la política vigente y si la elección coincide con lo que habría votado la mayoría sin dinero.

## 10. Lo que este universo NO tiene (todavía)

Dinero, inflación, crédito y deuda pública; desempleo y crisis de demanda; comercio de bienes entre países; guerra; medios de comunicación e ideología más allá del interés propio y el altruismo; partidos estables; clima. Cada ausencia es un capítulo posible o una cautela obligada.

## 11. Ampliación (20-11-2026): educación de pago, prestaciones y compra de votos

Tres interruptores de `Parametros`, apagados por defecto para no alterar los resultados anteriores:

- `restriccion_credito=True`. La parte privada de la educación depende de lo que la familia puede pagar: su renta neta (transferencias incluidas) frente a `coste_educacion` medianas. La escuela pública sigue reduciendo ese peso.
- `estado_bienestar=True`. Se votan tres instrumentos más: edad de jubilación, pensión y subsidio de inactividad (los dos últimos en múltiplos del salario neto mediano). Las prestaciones se pagan antes de repartir el resto del presupuesto. Cada persona tiene un «apego al trabajo»: trabaja mientras su salario neto supere subsidio/(1 + apego). Al votar, el trabajador cuenta, descontada, la pensión que espera, más cuanto más cerca está de jubilarse.
- `clientelismo > 0` (compra de votos). En cada elección aparece un programa «electoralista»: +0,10 de subsidio y de pensión, un año menos de edad de jubilación y más transferencias, pagado recortando a la mitad la infraestructura y un 40 % la educación. Quien vive de una prestación premia al programa que se la mantiene o sube, con una fuerza proporcional al parámetro.

No hay deuda pública: toda prestación se paga con ingresos del mismo año.

## 12. Deuda pública (20-11-2026)

Con `deuda_publica=True`:

- Se vota un instrumento más, el **déficit** buscado (0–8 % del PIB), limitado por `regla_fiscal`.
- La deuda la compran los ahorradores del país: ese ahorro deja de ser capital productivo.
- **Intereses**: 2 % más una prima de riesgo de 5 puntos por cada 100 % de deuda/PIB por encima del 60 %. Se pagan antes que cualquier otro gasto y los cobran los tenedores, en proporción a su riqueza.
- **Impago**: si la deuda supera `limite_deuda` (150 % del PIB) o los intereses el 40 % de los ingresos, se hace una quita del 60 % que pierden los tenedores, siguen 10 años sin déficit y la confianza cae un 20 %.
- Al votar, el coste futuro de la deuda solo pesa en proporción a la formación del votante.
- Con compra de votos, el programa electoralista ya no recorta inversión: sube prestaciones con 3 puntos más de déficit.

- **Coste del impago** (añadido después): el PIB cae un 10 % al año siguiente (`coste_impago`, se disipa un 25 % anual), todos los ahorradores pierden un 10 % de su riqueza en la crisis bancaria (`perdida_bancaria`) y el Estado paga 2 puntos más de interés por mala reputación, que se borran despacio. Tras un impago, los votantes pesan más el coste de la deuda.
