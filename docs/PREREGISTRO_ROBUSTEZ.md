# Prerregistro de las pruebas de robustez (escrito y confirmado en git ANTES de ejecutarlas)

Fecha: 20-11-2026. Versión del modelo: etiqueta git `v1-original` más la parametrización de constantes
(los valores por defecto reproducen los resultados originales semilla a semilla; comprobado).

Pregunta: ¿sobrevive la conclusión «el daño del dinero privado viene de la captura del regulador y no de los
canales electorales» cuando (R1) los canales electorales tienen más capacidad de actuar, (R2) cambia la forma
matemática de la captura y (R3) cambian las constantes políticas fijadas a mano?

Criterio de lectura, fijado de antemano. Se compara el consumo mediano (media de los últimos 20 años) con el de
kappa = 0, con IC al 95 % por bootstrap sobre semillas.
- «El canal electoral daña» si su IC queda entero por debajo del IC de kappa = 0.
- «La captura domina» si la pérdida con solo captura es mayor que con solo canales electorales y los IC no se solapan.
Se informará de todos los escenarios, salgan como salgan. No se cambia ningún valor después de ver resultados.

## R1. Canales electorales reforzados (kappa = 2, captura apagada, 40 semillas)

| Escenario | Cambio | Justificación |
|---|---|---|
| Electoral original | — | referencia (E2) |
| + menú desregulador | se ofrece el statu quo con antimonopolio = 0 | la desregulación solo existía dentro de paquetes |
| + donación por beneficios | los dueños donan el 10 % de su beneficio de monopolio | hasta ahora se donaba por riqueza, no por interés empresarial |
| + ambos | | |
| + ambos, persuasión x3 | fuerza_persuasion = 1,05 | prueba de estrés: una persuasión tres veces más eficaz |
| + ambos, persuasión x3, agenda x2 | agenda_dureza = 4 | prueba de estrés máxima |

El 10 % es un valor redondo elegido sin exploración previa: con margen del 2,5 % sobre el PIB supone un 0,25 % del
PIB en donaciones, por encima de lo que aporta la regla original. Los multiplicadores x3 y x2 son de estrés, no realistas.

## R2. Forma de la función de captura (todos los canales, 20 semillas, kappa en {0,5; 1; 2; 4})

Cuatro formas que valen 0 en el origen, están acotadas en [0, 1] y coinciden en C = 0,5 en x* = ln2/8:
exponencial (referencia), lineal con techo, logística normalizada (ab = 2) y exponencial de potencia 2.
Sus parámetros quedan determinados por esa condición; no hay ninguno libre. Además, con kappa = 2, solo captura.

## R3. Constantes políticas, de una en una (20 semillas, kappa = 2)

intensidad_captura {4, 16}; fuerza_persuasion {0,175; 0,70}; tasa_donacion {0,005; 0,02}; agenda_dureza {1; 4}.
Para cada variante: todos los canales, solo captura y solo electorales.

## Lo que estas pruebas no cubren

Calibración contra hechos estilizados, E4 con 10 semillas, Sobol, población de 3000 adultos y horizontes distintos.
Van después de congelar la versión del modelo.

---

# Segundo prerregistro (20-11-2026, confirmado en git antes de ejecutar R6-R8 y Sobol)

## R6. Confirmación de R1b: ¿daña el dinero electoral por sí solo cuando el mercado se concentra?

R1b fue exploratoria. Se repite aquí con el diseño fijado de antemano y semillas nuevas (100-129, no usadas antes).
Rejilla: psi en {0,5; 1,0; 1,5; 2,0}. Para cada psi, cinco escenarios con kappa = 2 salvo el primero:
sin dinero; solo captura; canales electorales reforzados (programa desregulador + donación del 10 % del beneficio,
captura apagada) con persuasión x1, x2 y x3. 30 semillas. Total: 600 simulaciones.

Hipótesis H6: con persuasión x3 y psi = 2, el IC al 95 % del consumo mediano queda entero por debajo del IC del
escenario sin dinero de la misma psi. Si no se cumple, R1b se declara no confirmada y el artículo vuelve a decir que
el dinero electoral por sí solo no baja el consumo. Se informará de las 20 celdas.

## R7. Horizonte

Los cuatro escenarios de E2 (sin dinero, solo electoral, solo captura, los tres) a 300 años, 30 semillas (0-29).
Se informa del consumo mediano en los años 81-100, 181-200 y 281-300. Pregunta: ¿se mantiene el orden de los canales?

## R8. Deuda y crecimiento

crecimiento_ptf en {0,004; 0,008; 0,012; 0,020}; para cada uno: sin deuda, con deuda, con deuda y lealtad 3
(estado de bienestar activo). 30 semillas. Resultado: consumo mediano medio de los años 21-200 respecto al escenario
sin deuda del mismo crecimiento; impagos por simulación. Pregunta: ¿a partir de qué crecimiento deja de costar la deuda?

## Índices de Sobol

Muestreo de Saltelli sobre los 12 parámetros de E4 con secuencia de Sobol (N = 64 puntos base, 14 matrices,
896 puntos), kappa = 0 y 2, 2 semillas por punto: 3584 simulaciones. Resultado: log del cociente de consumo mediano.
Estimadores: Saltelli (2010) para el índice de primer orden y Jansen para el total, con IC por bootstrap sobre los
puntos base. N = 64 es pequeño para 12 parámetros; los índices se presentarán con sus intervalos y, si estos son
demasiado anchos para ordenar los parámetros, se dirá así y no se interpretarán.

---

## Nota posterior (20-11-2026, tras la revisión externa)

- Este documento es un plan local versionado en git. No es un registro en un repositorio público independiente.
- Los dos prerregistros hablan de «canales electorales» frente a «sin dinero» (κ = 0). La revisión señaló que κ actúa además por una cuarta ruta sin interruptor (voz → confianza → participación). El control correcto para aislar los tres canales es κ = 2 con los tres apagados. Se ha ejecutado **después** y no está prerregistrado: `h01_control.py` (E2, semillas 0–39) y `robustez3.py R6c` (rejilla de R6, semillas 100–129).
- Los intervalos pareados de R8 se calcularon después de ejecutar, a raíz de la revisión; el diseño no cambió.
