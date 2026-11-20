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
