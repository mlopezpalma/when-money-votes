# Encargo para la fábrica: libro sobre la democracia del dinero, contado con simulaciones

Autor: Manuel López Palma, doctor ingeniero, licenciado en Ciencias Físicas y profesor asociado de la Universitat Politècnica de Catalunya (UPC). Así debe figurar en la solapa, la portadilla y la nota sobre el autor.
Idioma: español · Versión 2 (20-11-2026), sustituye a la anterior.
Este documento es la orden de trabajo completa; léelo entero antes de escribir.

## 1. Qué libro es

Un ensayo de divulgación que responde con experimentos, no con opiniones, a una pregunta: **¿qué le pasa a una sociedad según quién decide sus reglas, y qué ocurre cuando esa decisión se puede comprar?**

La versión 1 partía de «la democracia del dinero empobrece». Los experimentos obligan a afinar. En el universo simulado hay **dos maneras de comprar la política** y no cuestan lo mismo:

1. **Comprar al regulador** (dinero privado que consigue que las reglas no se apliquen). Es lo que más empobrece: reduce a la mitad el consumo del ciudadano mediano, tarda un siglo en notarse y solo se revierte en parte.
2. **Comprar al votante**, sea con dinero privado en campaña o con dinero público en subsidios y deuda. Cambia quién gana y quién recibe, resta confianza y, en el caso de los subsidios con lealtad fuerte, cuesta alrededor de un 10 % de consumo. No hunde la economía.

El libro cuenta cómo se llega a esas dos conclusiones, de qué supuestos dependen y qué no puede decir el simulador.

- Título de trabajo: «La democracia del dinero. Sociedades simuladas para entender quién manda» (proponed tres alternativas que recojan la idea de las dos compras).
- Lector: adulto curioso sin formación en economía ni programación. Las matemáticas van en recuadros opcionales.
- Extensión: 70 000–85 000 palabras, 14 capítulos más apéndices.
- Tono: claro, concreto, sin jerga y sin sermón. El libro enseña a dudar del propio modelo.

## 2. Materiales (repositorio `simpol`)

| Archivo | Para qué |
|---|---|
| `docs/REGLAS_DEL_UNIVERSO.md` | las reglas del mundo simulado (12 apartados); base de los capítulos 2 y 3 |
| `docs/ESTADO_DEL_ARTE.md` | trabajos previos con enlaces; base del capítulo 1 y de la bibliografía |
| `resultados/*.json`, `*_final.csv`, `*.png` | los 10 experimentos generales (16 semillas, 200 años) |
| `resultados_articulo/tablas.json` y `voto.json` | los 7 experimentos del artículo, con intervalos de confianza (40 semillas) |
| `resultados_articulo/figuras/` | figuras del artículo |
| `ejecutar.py`, `articulo.py`, `articulo2.py`, `sensibilidad.py` | para repetir o ampliar experimentos |
| `simpol/escenarios.py` | definición de cada escenario; añadir uno es añadir un diccionario |
| `simpol/llm.py` | grupo de discusión de votantes sintéticos: testimonios en primera persona |
| Panel web «Sociedades simuladas» | para explorar las curvas antes de escribir |
| Artículo «When Money Votes» (borrador JASSS) | la versión académica; el libro no lo traduce, lo cuenta |

## 3. Reglas de oro (el revisor rechaza el capítulo si se incumple una)

1. **Toda cifra sale de un archivo de resultados** y se anota en `registro_de_cifras.csv` con experimento, escenario y métrica. Ninguna cifra de memoria. Si falta un dato, se lanza la simulación; no se inventa.
2. **Simulación no es predicción.** Prohibido «esto demuestra que en el mundo real…». Fórmula válida: «en este universo, con estas reglas, ocurre X; el mecanismo es Y; el supuesto del que depende es Z».
3. **Cada resultado va con su supuesto y su prueba de sensibilidad.** Si al mover un parámetro el resultado desaparece o se invierte, se cuenta.
4. **Neutralidad política.** El libro no pide el voto ni señala partidos o países actuales. De cada forma de gobierno y de cada política (impuestos, subsidios, deuda, voto ponderado) se expone primero su mejor defensa, tal como la haría un partidario serio, y después lo que muestra la simulación. Los resultados incomodan a todos los bandos por igual y así deben contarse:
   - el voto ponderado por impuestos no empobrece al ciudadano mediano en este modelo, aunque baja la confianza y acorta la vida media;
   - el dinero en campaña no reduce la producción, aunque cambia cuatro de cada diez resultados electorales;
   - la compra de votos con subsidios existe y cuesta, pero no crea una masa permanente de inactivos;
   - el estado mínimo y el colectivismo de reglas fijas acaban ambos muy por debajo de la democracia.
5. **La evidencia real se presenta con sus críticos** (Gilens y Page junto a Bashir; Lindert sobre sufragio y gasto social junto a los estudios que hallan efectos pequeños). Las referencias marcadas (m) en el estado del arte se verifican antes de citarlas.
6. **Reproducible.** Cada figura lleva en el pie el comando que la genera.
7. **Decir lo que el modelo no tiene** cada vez que condicione una conclusión (apartado 6).
8. Sin frases de relleno ni moralejas al final de cada sección.

## 4. Estructura

| N.º | Capítulo | Experimento | Pregunta |
|---|---|---|---|
| 1 | Jugar a ser dioses con cuidado | — | Qué es una sociedad artificial, qué se ha hecho ya y qué puede enseñar |
| 2 | Los habitantes | — | Cómo nace, estudia, trabaja, ahorra, gasta, hereda y muere un individuo |
| 3 | Las reglas del juego | — | Empresas, recursos, impuestos, gasto, prestaciones, deuda, legitimidad |
| 4 | Un voto, un ciudadano | `formas_de_gobierno` | Qué eligen mil votantes miopes y por qué funciona razonablemente |
| 5 | El dial del dinero | `dial_del_dinero`, E1 | Qué pasa al subir kappa de 0 a 4; el umbral y el siglo de retraso |
| 6 | No es la urna, es el árbitro | E2 canales | Agenda, persuasión y captura por separado: cuál hace el daño |
| 7 | ¿Se puede deshacer? | E3 reversibilidad | Qué se recupera al quitar el dinero y qué no |
| 8 | Cuando una empresa se queda con todo | `monopolios`, E4 | Por qué la captura solo es cara donde el tamaño da ventaja |
| 9 | ¿Y si votan más los que más pagan? | `tipos_de_democracia`, `educacion_y_voto`, E5 | Voto por impuestos, censitario y sorteo; qué cambia y qué no |
| 10 | Comprar al votante | `compra_de_votos`, E6 | Subsidios, pensiones, lealtad del beneficiario y gente que deja de trabajar |
| 11 | Pagar mañana | `deuda`, E7 | Déficit, impago y la carrera entre el interés y el crecimiento |
| 12 | Los que mandan sin preguntar | `formas_de_gobierno` | Oligarquía, autocracia, tecnocracia, estado mínimo y colectivismo |
| 13 | La riqueza bajo tierra y las fronteras | `recursos`, `mundo` | Minerales, y adónde van personas y capital cuando pueden elegir país |
| 14 | Lo que el simulador no sabe | `poblaciones`, `sensibilidad` | Límites, supuestos que mandan y cómo hacer experimentos propios |
| A | Apéndices | — | Tabla de parámetros, instalación, glosario, bibliografía |

## 5. Plantilla de cada capítulo de experimento

1. **Escena** (300–500 palabras): un habitante concreto del modelo, con datos reales de una simulación (decil, sueldo, ahorro, a quién vota y por qué). Usad `simpol/llm.py` para los testimonios e indicad que son voces generadas.
2. **La pregunta** en una frase.
3. **La mejor defensa de cada postura**, antes de ver ningún resultado.
4. **El experimento**: qué se cambia y qué se deja igual, en lenguaje llano.
5. **Lo que pasa**: 2–4 figuras, cada una con una sola idea y un pie que dice qué mirar.
6. **Por qué pasa**: el mecanismo, paso a paso.
7. **De qué depende**: supuesto clave y resultado de la sensibilidad.
8. **Lo que dicen los datos del mundo real**, con críticos.
9. **Pruébalo tú**: el comando y un cambio sugerido.

## 6. Límites del modelo que hay que decir en voz alta

- Sin dinero en política, el universo es mucho más igualitario que cualquier economía real (Gini de riqueza cerca de 0,45) y la tasa de ahorro es demasiado alta. Las conclusiones son de signo y mecanismo, no de magnitud.
- La captura del regulador es una fórmula, no una decisión de lobby de las empresas.
- Los canales electorales pueden ser débiles por construcción. Tres de los 13 programas dejan la política antimonopolio en cero o casi, pero solo dentro de un paquete con otras medidas; las donaciones son proporcionales a la riqueza y no a los beneficios de monopolio, y los dueños de empresas son una minoría entre los donantes.
- Las transferencias no tienen valor de seguro ni sostienen la demanda; el modelo no puede mostrar sus beneficios.
- La fuerza con que el beneficiario premia a quien le paga es un supuesto.
- La mayoría de los votantes trabajan; por eso votan una jubilación tardía. Una población envejecida puede dar otro resultado.
- La deuda es interna; no hay moneda, inflación, crédito privado, desempleo ni comercio de bienes.
- La tecnocracia optimiza lo mismo que se mide.

## 7. Experimentos nuevos que debéis lanzar

- Sensibilidad global (como E4) para E5, E6 y E7.
- Canales electorales reforzados: un programa que elimine la política antimonopolio y donantes con intereses de empresa.
- Población envejecida (fecundidad baja) en `compra_de_votos`: ¿votan los pensionistas una jubilación temprana?
- Transferencias con valor de seguro (riesgo de renta) en `tipos_de_democracia`.
- `recursos` con `mal_holandes=0` y con propiedad comunal y estatal.
- `mundo` con frontera cerrada y con control de capitales.
- Figuras finales con poblaciones de 3000 adultos y 30 semillas.

## 8. Flujo de trabajo (método hacedor + revisor)

1. Hacedor: esquema del capítulo con las cifras ya extraídas y su origen. Revisor: comprueba cada cifra contra el archivo.
2. Hacedor: borrador. Revisor de otra familia de modelos: aplica las ocho reglas de oro y devuelve una lista de incumplimientos, sin reescribir.
3. Revisor de neutralidad: lee el capítulo como lo leería un partidario de cada postura y marca cada frase que considere injusta con la suya.
4. Revisor de lector: marca cada párrafo que obligue a releer.
5. Cierre solo con cero incumplimientos. Si un experimento nuevo contradice un capítulo cerrado, se reabre.

## 9. Entregables

Manuscrito en Markdown por capítulo, figuras en PNG y SVG con su comando, `bibliografia.md` con enlaces verificados, `registro_de_cifras.csv` y una lista de los supuestos que más condicionan cada conclusión.
