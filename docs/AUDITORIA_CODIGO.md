# Auditoría de código frente al artículo

Fecha: 20-11-2026. Versión auditada: etiqueta git `v1-original`. Auditor: la misma IA que escribió el código,
por lo que esta auditoría NO es independiente; está pensada para que un segundo revisor la compruebe.

Gravedad: **alta** = puede cambiar una conclusión; **media** = el artículo no describe lo que hace el código;
**baja** = detalle omitido sin efecto apreciable.

## 1. Correspondencia entre ecuaciones y código

| Ecuación o regla del artículo | Código | ¿Coincide? | Problema | Acción |
|---|---|---|---|---|
| Producción Y = A·L^0,61·K^0,33·R^0,06·(1−ℓ_ins)(1−ℓ_dw) | `modelo._economia` | Parcial | El código multiplica además por (1 − 0,3·corrupción), (1 − ineficiencia·propiedad estatal) y (1 − crisis), y suma un sector mineral. **Media** | Completar la ecuación en el artículo y en el ODD |
| Pérdida de peso muerto ℓ_dw = ½·ε·m² | `_economia` | Sí | — | — |
| Margen de Lerner m = min(HHI/ε; 0,5) | `_economia` | Parcial | El código lo multiplica por (1 − propiedad estatal), que los votantes pueden mover poco a poco con las reformas. **Baja** | Añadir el factor |
| Beneficio de monopolio = m·Y | `_economia` | Parcial | Es m·(1 − γ)·Y del núcleo, sin el sector mineral. **Baja** | Corregir |
| Rentas del capital ∝ riqueza^1,06 | `_economia` | Sí | — | — |
| Esfuerzo = (1 − tipo marginal)^0,3 | `_economia` | Sí | Incluye además (1 − compresión salarial). **Baja** | Añadir |
| HHI = Σ cuotas² | `metricas.hhi` | Sí | Probado (`test_cuotas_de_mercado_suman_uno`) | — |
| Cuotas: crecimiento 0,02·ψ·(tamaño relativo − 1) + N(0; 0,08) | `_empresas` | Parcial | El tamaño relativo se recorta a [−1, 5]; las empresas con cuota < 0,25 % salen. **Baja** | Describir recorte y salida |
| Entrada ~ Poisson(e₀(1 − b)) | `_empresas` | Parcial | El artículo no da la fórmula: b = 3·HHI·(1 − antimonopolio efectivo) + 0,5·captura, recortada a [0; 0,95]; además se multiplica por (1 − propiedad estatal). **Media** | Escribir la fórmula |
| Antimonopolio efectivo = instrumento·(1 − captura) | `_empresas` | **No** | El código multiplica además por la raíz del índice de seguridad y justicia. Un Estado que gasta poco en justicia aplica peor la política aunque no haya captura. **Media** | Corregir el artículo |
| Tope de cuota = 0,6 − 0,5·antimonopolio efectivo | `_empresas` | Sí | Solo actúa si el antimonopolio efectivo supera 0,05 | Añadir el umbral |
| Captura = 1 − exp(−8·κ·m) | `regimenes.captura` | Sí | Probado: vale 0 con κ = 0 | Ahora parametrizada (4 formas) |
| Efectos de la captura: antimonopolio, barreras, evasión, +10 puntos de desvío | `_empresas`, `_economia`, `tasa_corrupcion` | Sí | — | — |
| Agenda: techo(13/(1 + 2κ)), mínimo 2 | `regimenes.decidir` | Sí | Con el estado de bienestar el menú tiene 13 o 14 programas | Precisar |
| Donación: 1 % de la riqueza del decil superior + cuota fija | `decidir` | Sí | La cuota fija es 0,2 % de la riqueza mediana | Añadir la cifra |
| Persuasión: 0,35·κ·(1 − educación)·(dinero / máximo) | `decidir` | Sí | — | — |
| Participación = 0,35 + 0,40·educación + 0,25·confianza | `decidir` | Sí | — | — |
| Segunda vuelta entre los dos primeros | `_dos_vueltas` | Sí | — | — |
| Utilidad del votante: log de la renta neta real + servicios + altruismo + futuro ponderado por educación | `regimenes.incidencia` | Parcial | El artículo no describe tres piezas: el factor de «tarta» (1 − ½·tipo efectivo²), el valor de los servicios decreciente con la riqueza (1 − 0,6·rango) y los pesos del término de futuro. **Media** | Llevar la función completa al ODD |
| Evasión | `_economia` | Parcial | Fórmula ausente: 0,5·rango³·(1 − seguridad)·(1 + captura). **Baja** | Añadir |
| Herencia: a los hijos tras el impuesto | `_demografia` | Parcial | Sin hijos heredan los hermanos; sin familia, un adulto al azar. **Baja** | Añadir |
| Educación a los 18 | `_demografia` | Parcial | Fórmula ausente: 0,10 + 0,55·pública + 0,40·cuna·(1 − 0,6·pública) + ruido. **Baja** | Añadir |
| Movilidad: correlación de rangos padre–hijo | `_registrar` | Sí, con matiz | Es de rangos de **riqueza** (padre cuando el hijo cumple 18; hijo entre 30 y 59), no de renta. La comparación con Chetty et al. (renta) no es homogénea. **Media** | Corregir la tabla de validación |
| Confianza y revolución | `_legitimidad` | Parcial | Pesos ausentes del artículo. **Baja** | ODD |
| Gasto: cinco partidas normalizadas | `politica.normalizada` | Sí | Probado | — |
| Deuda: desplaza capital uno por uno | `_economia` | Parcial | Con tope del 70 % del capital residente. **Baja** | Añadir |
| Interés 2 % + 5 puntos por unidad de deuda/PIB sobre 0,6 + prima | `_economia` | Sí | — | — |
| Impago: quita del 60 %, PIB −10 %, ahorro −10 %, 10 años sin déficit | `_economia` | Sí | Probado (`test_deuda`). Además la confianza cae un 20 % | Añadir |
| Compra de votos: 0,3·λ·ln(ofrecido/recibido), recortado | `incidencia` | Sí | — | — |
| Consumo y bienestar | `_registrar` | Sí, con matiz | El artículo solo informa del consumo mediano; el código calcula además `bienestar` (media del log del consumo sobre la subsistencia). **Media** | Informar de ambos; no llamar bienestar al consumo |

## 2. Vector de política

El código tiene **16 instrumentos votables** en el modelo base, como dice el artículo: 6 impuestos (nivel y progresividad
del IRPF, capital, patrimonio, IVA, sucesiones), regalía, antimonopolio, extracción, 2 de colectivización y 5 partidas
(transferencias, educación, sanidad, infraestructura, seguridad). La exención del impuesto de patrimonio es un campo fijo,
no votable. Las ampliaciones añaden 4 (edad de jubilación, pensión, subsidio, déficit): **20** en E6 y E7.

## 3. Hallazgos que afectan a conclusiones

1. **Afirmación errónea en el artículo (corregida).** Decía que ningún programa elimina la política antimonopolio. Tres
   de los trece la dejan en 0 o 0,05. **Alta**, porque era el argumento sobre la debilidad de los canales electorales.
2. **Las donaciones por beneficios pesan poco en una economía sin concentrar.** El 10 % del beneficio de monopolio es
   en torno al 0,25 % del PIB, menos que lo que aporta la regla por riqueza. El prerregistro decía lo contrario; era un
   cálculo mío equivocado. No cambia lo ejecutado, pero sí cómo leer R1.
3. **Comparación de ahorro mal planteada.** El artículo comparaba la tasa de ahorro sobre la renta neta (40 %) con el
   ahorro de los hogares. La magnitud comparable es la inversión bruta sobre el PIB, que en el modelo es del 29–34 %.
4. **La validación de la movilidad mezcla riqueza y renta** (véase la tabla).
5. **Los votantes pueden mover la propiedad estatal y la compresión salarial** con reformas pequeñas. No se informa de
   cuánto derivan; hay que añadirlo a las series.

## 4. Magnitudes macroeconómicas del modelo sin dinero (κ = 0, año 200, 6 semillas)

| Magnitud | Modelo |
|---|---|
| Capital / producto | 3,9 |
| Parte del trabajo en la renta | 0,59 |
| Inversión bruta / PIB | 0,29–0,34 |
| Gasto público / PIB | 0,35 |
| Crecimiento del PIB por habitante (años 100–200) | 2,4 % anual |
| Crecimiento de la población | 0,6 % anual |

Son órdenes de magnitud verosímiles salvo la inversión, algo alta. Falta contrastarlos con fuentes (fase de validación).
La concentración de riqueza sin dinero sigue muy por debajo de la real y se deja como resultado, no como objetivo de
calibración, porque las economías reales ya tienen dinero en la política.

## 5. Pruebas

`tests/test_basico.py` (6 pruebas) y `tests/test_ampliado.py` (9 pruebas: captura nula con κ = 0 en las cuatro formas,
cuotas de mercado, presupuesto, independencia de canales, contabilidad de la deuda, reproducibilidad, resultados
originales intactos, reglas de decisión de cada régimen, consistencia contable). Registro en `tests/registro_pruebas.txt`.
Una prueba falló en la primera ejecución por un error de la propia prueba (no descontaba la propiedad estatal del margen);
corregida.

## 6. Estado de las acciones (cierre de la revisión)

| Hallazgo | Estado |
|---|---|
| Ecuación de producción incompleta; margen, beneficio y esfuerzo | Corregido en el artículo (3.6) y completo en `docs/ODD.md` 7.1–7.3 |
| Fórmula de barreras, antimonopolio efectivo × √seguridad, umbral de troceo, salida de empresas | Corregido en el artículo (3.6) y en el ODD 7.7 |
| Utilidad del votante incompleta | Completa en el ODD 7.9; el artículo remite al ODD |
| Evasión, educación, herencia, legitimidad | Educación y herencia en el artículo; todo en el ODD 7.4, 7.10 y 7.11 |
| Movilidad: riqueza frente a renta | La tabla de validación declara que los estadísticos no son homogéneos y añade Charles y Hurst (2003), que mide riqueza |
| Consumo frente a bienestar | Artículo 5.1 informa de mediana, media, Gini de consumo y log-consumo (`bienestar_e1.py`) |
| Deriva de propiedad estatal y compresión salarial | **Sin hacer**: no se informa de sus series |
| Afirmación falsa sobre el menú antimonopolio | Corregida; R1 y R6 comprueban el argumento |
| Comparación de ahorro | Corregida (inversión bruta/PIB) |
