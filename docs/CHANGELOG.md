# Registro de cambios de la revisión para JASSS

Versión original conservada en la etiqueta git `v1-original`. Los resultados originales siguen en
`resultados_articulo/` (`dial.json`, `canales.json`, `reversibilidad.json`, `global.json`, `voto.json`).

| Fecha | Sección o archivo | Cambio | Justificación científica | Experimento | Resultado |
|---|---|---|---|---|---|
| 20-11 | `simpol/modelo.py`, `regimenes.py` | Las constantes políticas pasan a ser parámetros: `intensidad_captura` (8), `fuerza_persuasion` (0,35), `tasa_donacion` (0,01), `agenda_dureza` (2) | Estaban fijadas a mano y fuera de todo análisis de sensibilidad | `test_resultados_originales_intactos` | Con los valores por defecto, E1 se reproduce con 4 decimales |
| 20-11 | `regimenes.captura` | Cuatro formas de captura (exponencial, lineal, logística normalizada, potencia), todas nulas en el origen y con el mismo punto medio | Comprobar que el resultado no depende de la forma; la logística propuesta por el revisor externo no era nula con κ = 0 y se sustituyó por una normalizada | R2 | Con κ = 2 el consumo mediano va de 27,7 a 31,0 según la forma; la forma desplaza el umbral (κ = 1: de 47,4 a 60,0) |
| 20-11 | `regimenes.decidir` | `menu_desregulador` y `donacion_beneficios` | Los canales electorales podían ser débiles por construcción | R1 | En la economía de referencia ningún refuerzo baja el consumo (65,5–69,3 frente a 62,6 sin dinero) |
| 20-11 | — | Prueba exploratoria en economía con ψ = 2 | En R1 no hay rentas que financien la política | R1b (no prerregistrada) | Con persuasión triple, el dinero electoral solo deja el consumo en 27,0 [21,3–33,6] frente a 50,1 sin dinero; la captura sola, 11,4 |
| 20-11 | — | Constantes políticas de una en una | Sensibilidad política | R3 | Solo electoral: 63,5–68,5 en las 8 variantes; la intensidad de captura a la mitad deja una pérdida parcial (52,9) |
| 20-11 | Artículo, resumen, 5.2, 5.8, 7 y 8 | La tesis pasa de «daña la captura, no la urna» a «la captura domina; el dinero electoral amplifica y puede dañar por sí solo donde los mercados se concentran y la persuasión es fuerte» | Resultado de R1b | — | — |
| 20-11 | Artículo, limitaciones | Corregida la afirmación de que ningún programa elimina la política antimonopolio | Era falsa: tres programas la dejan en 0–0,05 | Auditoría | — |
| 20-11 | Artículo, tabla 3 | La tasa de ahorro deja de compararse con el ahorro de los hogares; se añade capital/producto, parte del trabajo e inversión bruta | Comparación no homogénea | Medición directa, 6 semillas | K/Y 3,9; parte del trabajo 0,59; inversión 29–34 % del PIB |
| 20-11 | `tests/test_ampliado.py` | 9 pruebas nuevas y registro | Auditoría de software | — | 0 fallos (`tests/registro_pruebas.txt`) |
| 20-11 | `e4_ampliado.py` | E4 con 10 semillas por punto, reanudable, con resultados individuales en CSV | 2 semillas eran pocas | E4 ampliado | Ver `resultados_articulo/e4_ampliado.json` |
| 20-11 | `docs/AUDITORIA_CODIGO.md` | Tabla de correspondencia ecuación–código | Auditoría | — | 7 discrepancias de descripción de gravedad media, ninguna de cálculo |

| 20-11 | Artículo 5.4, figuras 5a y 5b | E4 con 10 semillas (6000 simulaciones) | Separar el efecto del ruido entre semillas | `e4_ampliado.py`, `analiza_e4.py` | Pérdida de consumo en el 87 % de los puntos [83–90]; mediana del cociente 0,51; PRCC de ψ −0,77 [−0,82; −0,71] y de ε +0,63 [0,56; 0,70]; signo negativo distinguible del ruido en el 80 % de los puntos, positivo en el 5 % |
| 20-11 | Nota de reproducibilidad | Las semillas 0–1 de E4 ampliado no coinciden cifra a cifra con el E4 original | `global.json` guardó los parámetros redondeados a 5 decimales y el modelo es sensible a diferencias de 5·10⁻⁶; con los parámetros sin redondear el original se reproduce exactamente (comprobado en 3 puntos) | — | Los dos diseños son estadísticamente equivalentes (87 % y 0,51 en ambos); el original se conserva en `global.json` |
| 20-11 | Artículo 5.6 | Ocho valores de lealtad en E6 y diagnóstico del mecanismo | Relación no lineal; la explicación anterior («el daño viene de la inversión») era incompleta | R4 (`robustez2.py`) | Sin efecto hasta λ = 1, caída gradual hasta λ = 3 (−10 %) y meseta. Mecanismo: jubilación más temprana (69,4 frente a 72,0 años), más impuestos y menos inversión; los inactivos en edad de trabajar no aumentan |
| 20-11 | Artículo 5.8 | Población de 3000 adultos | Robustez al tamaño | R5 | La descomposición de canales no cambia (64,4 / 64,8 / 34,5 / 30,5 frente a 62,7 / 64,9 / 33,1 / 26,6) |
| 20-11 | `docs/PREREGISTRO_ROBUSTEZ.md` | Segundo prerregistro (R6, R7, R8, Sobol), confirmado en git (`cefe62c`) antes de ejecutar | R1b era exploratoria y había que confirmarla con semillas nuevas | — | — |
| 20-11 | Artículo 5.8, tabla 7; `robustez3.py` | Rejilla ψ × fuerza de persuasión, semillas 100–129 | Confirmar R1b y ver dónde empieza a dañar el dinero electoral | R6 | Confirma H6. Con ψ = 0,5 el dinero electoral no daña (65,6–67,7 frente a 60,7); con ψ = 2 y persuasión ×2 o ×3 deja 30,4 [27,6–33,5] y 21,6 [17,7–26,6] frente a 54,7 [52,1–57,4]. La captura sola sigue siendo peor en todas las celdas (11,3–31,1) |
| 20-11 | Artículo 5.8; `robustez3.py` | Horizonte de 300 años | El daño es tardío; comprobar que no es transitorio | R7 | Año 100: sin diferencias (5,0–5,8). Año 300: 720 sin dinero, 759 solo electoral, 208 solo captura, 165 los tres canales |
| 20-11 | Artículo 5.7; `robustez3.py` | Deuda con cuatro tasas de crecimiento | El coste de la deuda se midió con un solo crecimiento | R8 | −4,7 % [−7,3; −2,0] con g = 0,4 %; −5,6 % con 0,8 %; no distinguible de cero con 1,2 % y 2 %. Con compra de votos (λ = 3): entre −6,9 % y −10,5 % |
| 20-11 | Artículo 5.4; `sobol.py` | Índices de Sobol (Saltelli, N = 64, 896 puntos, 2 semillas, 3584 simulaciones) | Lo pidió la revisión; PRCC solo ve efectos monótonos | Sobol | **No convergen**: la suma de primer orden es 1,76 y la de orden total 2,90. Solo vale el orden, que coincide con PRCC: ψ (0,74 [0,48–1,09]) y ε (0,51 [0,31–0,75]). Se informa así en el artículo, sin interpretar magnitudes |
| 20-11 | Artículo 5.1; `bienestar_e1.py` | Consumo medio, Gini de consumo y `bienestar` en E1 (mismas semillas) | La auditoría pidió no llamar bienestar al consumo mediano e informar de ambas medidas | E1 repetido | Reproduce E1 cifra a cifra. Consumo medio 69,1 → 46,2 (−33 %, frente a −50 % la mediana); Gini de consumo 0,25 → 0,43; log-consumo medio 4,85 → 4,12 |
| 20-11 | Artículo 3.6 | Descripción completada: factores omitidos en la producción, margen × (1 − propiedad estatal), beneficio sobre el núcleo, esfuerzo con compresión salarial, fórmula de barreras, antimonopolio efectivo × √seguridad, umbral del troceo, salida de empresas, cuota fija de donación, fórmula de educación, herencia sin hijos | Discrepancias de gravedad media y baja de `AUDITORIA_CODIGO.md` | — | Ninguna afecta al cálculo; solo a la descripción |
| 20-11 | Artículo 6, tabla 3 | Validación con fuentes: World Inequality Report 2022 (Francia y EE. UU.), OCDE Revenue Statistics 2024, Chetty et al. (2014), Charles y Hurst (2003), Banco Mundial (vía TheGlobalEconomy, fuente secundaria). Eliminada la fila del Gini de riqueza (sin fuente) | Las celdas decían «to be sourced» | — | El modelo sin dinero es mucho más igualitario que Francia o EE. UU. (10 % superior: 28–35 % frente a 59,5 % y 70,7 %); se declara como desajuste |
| 20-11 | Artículo, referencias | Auditoría de las referencias contra la fuente | Varias estaban escritas de memoria | — | Corregidas: OLIGO pasa a Wright y Sengupta (2013); autores completos de Koster, Karten, Piao, Piatti y AL; EconAgent con actas y páginas de ACL 2024; el enlace de Zheng et al. apuntaba a otro artículo (arXiv:2004.13332) y ahora va al DOI de Science Advances; DOI añadidos a Boghosian, Chetty y Zheng; añadidas Charles y Hurst (2003) y OCDE (2024). No se encontró ninguna referencia inexistente |
| 20-11 | `docs/ODD.md`, `REPRODUCIBILITY.md`, `requirements.txt` | ODD completo (Grimm et al. 2020) con todas las fórmulas; declaración de reproducibilidad; dependencias | Requisito de JASSS y de CoMSES | — | — |
| 20-11 | Artículo, «Model availability» | Declaración de uso de IA | Transparencia; la política de JASSS no se ha podido consultar | — | Pendiente de que el autor la valide |
| 20-11 | `construir_manuscrito.py` | Manuscrito en Word y PDF, y versión anonimizada, generados desde el documento de trabajo; se quitan las notas internas | Entregables | — | — |


## Segunda ronda: respuesta a la revisión externa (H01–H16), 20-11-2026 por la tarde

| Incidencia | Cambio | Dónde | Resultado |
|---|---|---|---|
| H01 | Documentada la cuarta ruta de κ (voz → confianza → participación). Control nuevo: κ = 2 con los tres canales apagados, en E2 (40 semillas) y en la rejilla de R6 (30 semillas). Prueba nueva `test_ruta_de_voz`; eliminada la aserción falsa de que κ = 2 con los canales apagados equivale a κ = 0 | `h01_control.py`, `robustez3.py R6c`, `contrastes.py`, `regimenes.voz`, artículo 3.6 y 5.2, ODD 7.11 | La voz sola: +0,5 [−1,8; +2,7] en consumo; la confianza baja de 0,83 a 0,71. Captura frente al control: −32,6 [−35,8; −29,2]. Captura frente a electoral: −36,2 [−40,0; −32,3] |
| H02 | R6–R8 y `global.json` ya estaban en el repositorio (no en el paquete que recibió el revisor). Procedencia de cada resultado en `REPRODUCIBILITY.md`. No archivados: diagnóstico de 24 semillas de E6 y comprobación de 6 semillas; el artículo lo dice | `REPRODUCIBILITY.md`, artículo 5.6 | — |
| H03 | E5–E7 repetidos guardando cada ejecución (agregados idénticos). Bootstrap pareado por semilla; el control contra sí mismo da 0 [0; 0]. Medida definida: media geométrica del consumo mediano, años 21–200 | `articulo2.py`, `voto_individual.csv`, `contrastes.py`, artículo 4 y 5.7 | Deuda: −4,8 % [−8,3; −1,4] (antes [−7,0; −2,6]); con lealtad 3: −7,2 % [−10,0; −4,3]. Los intervalos pareados son más anchos |
| H04 | «Déficit primario» era falso: el déficit votado es total. Corregido en artículo, ODD, comentarios y pruebas; nueva aserción de la identidad presupuestaria | `politica.py`, `tests/test_ampliado.py`, artículo 3.7, ODD 7.5 | Sin cambio de modelo ni de cifras |
| H06 | E4: el intervalo por punto remuestrea pares de semillas y recalcula el cociente de medias; PRCC con rangos medios | `analiza_e4.py` | 241 puntos con intervalo negativo, 17 positivo, 42 con cero (coincide con el recálculo del revisor). El 87 % (261 de 300) y los PRCC no cambian |
| H07 | Retirada la afirmación de que la captura sola reproduce toda la pérdida | artículo, resumen y 5.8 | R2 pareado: +6,2 [0,2; 12,1] con la forma exponencial; con las otras tres el intervalo incluye el cero. En E2 (40 semillas): 0,7 [−4,3; +5,7] |
| H08 | Contraste pareado de la lealtad con voto por impuestos | artículo 5.6 | −2,3 % [−6,4; +2,2]: no detectado con claridad; no se afirma que desaparezca. Voto igual: −10,1 % [−13,9; −6,4] |
| H05, H09, H10 | Ecuación de producción visible en el PDF (LibreOffice la dejaba en blanco); cifras de «solo captura» corregidas (0,84 y 0,98); orden anual, utilidad del votante, tope del 70 % y del 80 %, módulo LLM | `construir_manuscrito.py`, artículo 3, ODD | — |
| H11 | «Impago sin coste» pasa a «sin recesión ni pérdida bancaria»; impagos como eventos con contraste; la caída tras el impago descrita como comparación antes-después | artículo 5.7 | 20 eventos frente a 4 en 40 ejecuciones; diferencia 0,40 [0,20; 0,60] por ejecución |
| H12 | «Clientelismo» y «compra de votos» pasan a «lealtad electoral vinculada a prestaciones»; retirada la comparación «cinco veces»; título propuesto | artículo | El parámetro del código sigue llamándose `clientelismo` |
| H13 | Validación rebajada a comparación de plausibilidad; origen de la tabla (E4 de 2 semillas) declarado | artículo 6 | — |
| H14 | «Permanente» pasa a «persiste al menos 100 años»; R5 y «redistribuye/destruye» acotados | artículo 5.3, 5.8, 7, 8 | — |
| H15 | OLIGO: Wright y Sengupta (2015), JASSS 18(2) 3; Project Sid con autor Altera.AL | artículo 2 y referencias | Comprobado en la página de JASSS |
| H16 | Tablas renumeradas (1–6); limitaciones separadas entre modelo base y extensiones; NaN → null en los JSON; declaración de IA ampliada | artículo, `resultados_articulo/` | Pendiente: figuras 3 y 6 sin regenerar, enlace al depósito, guía de JASSS |

## Tercera ronda: respuesta a la segunda revisión externa (N01–N08), 21-11-2026

| Incidencia | Cambio | Dónde | Resultado |
|---|---|---|---|
| N01 | La lealtad y la plataforma electoralista se activaban juntas. Interruptor nuevo `plataforma_electoral` (por defecto, el comportamiento original) y control cruzado lealtad {0, 3} × plataforma {no, sí} en E6 (dos electorados) y E7, semillas 0–39. No prerregistrado | `modelo.py`, `regimenes.decidir`, `n01_control.py`, `test_plataforma_electoral_separable`; artículo 3.7, 5.6, 5.7, resumen, conclusión | E6, voto igual: plataforma sola −0,7 % [−4,8; +3,5]; lealtad sin plataforma −4,7 % [−8,6; −0,9]; lealtad con el mismo menú −9,5 % [−13,9; −4,9]; conjunta −10,1 % (reproduce la cifra anterior). Voto por impuestos, mismo menú: −0,2 % [−3,2; +2,9]. E7: lealtad con el mismo menú −4,6 % [−7,5; −1,7] frente a deuda sola (la conjunta daba −2,5 %, sin distinguirse de cero); impagos 20 frente a 3, +0,43 [0,28; 0,58] por ejecución |
| N02 | Calendario descrito según el motor: la política elegida rige ya para empresas y sucesiones del mismo año; momento de registro de cada indicador; peso de previsión 0,5 × educación | Artículo 3.3 y 3.4; ODD 3 | Sin cambio de código |
| N03 | Herencia de empresas (todas al primer heredero), suelo de la utilidad y regularizador de la lealtad; E1 y E3 bien descritos | ODD 7.9, 7.10 y 8; artículo 3.6 y 3.7 | Sin cambio de código |
| N04 | Sobol: corregida la propiedad matemática (la suma de índices totales puede superar 1); no se afirma el orden entre ψ y ε; retirada la frase sobre el ruido entre semillas; el análisis se declara no concluyente | Artículo 5.4 | — |
| N05 | El efecto del programa de desregulación se da con el contraste que lo aísla (voz con menú − voz) | `contrastes.py`; artículo 5.8 | +1,9 [−1,1; +5,1]; −3,8 [−7,2; −0,5]; +2,7 [−1,5; +6,8]; −5,8 [−9,7; −2,0] para ψ = 0,5; 1; 1,5; 2 (coincide con el recálculo del revisor) |
| N06 | Estimandos definidos por experimento; «por ciento» frente al comparador nombrado en lugar de «puntos» | Artículo 4 y 5.7 | — |
| N07 | La referencia tras el impago es el año anterior, no dos años antes | Artículo 5.7, tabla 3 | Cifras sin cambio |
| N08 | Retirada la imposibilidad de pérdida productiva por menor redistribución | Artículo 7, limitaciones | — |
| Frases | Aplicada la lista de la sección 5 del informe: «strongest examined», «none of them joins», «changes little», «disappears», «costs nothing», «no effect», «none of these effects», «no concentration, hence no rents», «validation», «at every κ», atribución electoral de la menor confianza, «real economies», declaración sobre aprendizaje automático | Artículo | — |
| Diagnósticos | El de 24 semillas de E6 se sustituye por promedios de 40 semillas archivados (`n01_individual.csv`); las cifras de la comprobación macroeconómica de 6 semillas se retiran del artículo | Artículo 5.6 y 6 | Con el mismo menú: prestaciones 4,1 % frente a 2,3 % del producto; jubilación 69,3 frente a 72,4; trabajan 86,7 % frente a 91,1 %; productividad final −3 %; producto por persona −8 % |
| Figuras y tablas | Figura 3 con la barra del control de voz; figura 6 con rótulos nuevos, medida geométrica y el control de menú; tabla 6 con rótulo y sin cifras partidas; resumen de 284 palabras | `figuras_v3.py`, `construir_manuscrito.py` | Las figuras nuevas están en el PDF y el Word; el documento de trabajo conserva las antiguas |
| Paquete | Fuente del manuscrito en `docs/manuscrito_fuente.md`; tabla «qué archivo alimenta cada tabla y figura»; `robustez_R8.json` marcado como heredado | `REPRODUCIBILITY.md` | — |
| Rectificación | El aviso de que la figura 6 de v2 tenía intervalos no pareados era erróneo: ya eran los corregidos, como comprobó el revisor | — | — |

## División en dos artículos (21-11-2026, por decisión del autor)

| Artículo | Contenido | Extensión | Fuente |
|---|---|---|---|
| Parte I: «When Money Votes, Part I: regulatory capture, electoral money and voice in an agent-based democracy» | Dinero privado: E1–E4, control de voz, R1–R3, R5–R7; tablas 1–4, figuras 1–5b | cuerpo de unas 6700 palabras; resumen de 264; 18 páginas | `docs/articulo_1_fuente.md` |
| Parte II: «When Money Votes, Part II: vote weighting, benefit-linked loyalty and public debt in an agent-based democracy» | Sin dinero privado: E5–E7, barrido de lealtad (R4), rejilla de crecimiento (R8), control cruzado de menú; tablas 1–2, figura 1 | cuerpo de unas 4900 palabras; resumen de 263; 12 páginas | `docs/articulo_2_fuente.md` |

`dividir_articulos.py` genera las dos fuentes a partir de `docs/manuscrito_fuente.md`. No cambia ninguna cifra: reordena el texto y añade resumen, introducción, discusión y conclusión de cada parte. Cada artículo dice en el resumen y en la introducción que es la primera o la segunda de dos partes y cuál es el tema de cada una. La Parte II resume el modelo base y remite a la Parte I y al ODD.

## Ajustes tras la tercera revisión externa (22-11-2026)

Dictamen: las dos partes «listas con cambios menores»; sin simulaciones nuevas. Aplicado: referencias de sección de la Parte I; alcance de la frase del resumen sobre antimonopolio (E1); en la Parte II, parte del 1 % más rico en lugar de «concentración sin cambio», efecto aislado de la lealtad solo en λ = 3, E6 y E7 sin sumar, frase sobre la Parte I y el voto ponderado, fórmula de lealtad, recuento de escenarios y normalización del voto en rótulos; momento de cálculo de las estadísticas de consumo (artículos y ODD); figura con su pie; figura de la Parte II con paneles apilados; declaración de disponibilidad igual en versión identificada y anónima; copia del paquete anonimizada para revisores; segundo sistema de IA identificado; borrador de carta al editor. Falta el enlace al material dentro de los PDF y la licencia.

## Pendiente (no hecho)

- El documento de trabajo sigue siendo el texto único; las dos partes se editan en sus fuentes Markdown o en Word.
- La Parte II cita a la Parte I como «en preparación»: decidir si se envían juntas a la misma revista.
- Enlace a código y datos dentro del manuscrito, repositorio público, licencia y depósito: dependen del autor.
- El documento de trabajo conserva el título antiguo y las figuras 3 y 6 antiguas; el PDF y el Word llevan los nuevos.
- Controles de voz en R1, R1b, R2, R3, R5 y R7 (acotados en el texto; el revisor no los exige).
- Sensibilidad global de E5–E7; constantes numéricas sin nombre; Sobol convergido (el revisor no los exige).
- Figuras en formato vectorial (opcional; las PNG separadas ya están en `resultados_articulo/figuras/` y la guía de JASSS las admite).
- Revisión por una persona.

## 22-11-2026 — Versión para el International Journal of Microsimulation

- `adaptar_ijm.py`, `construir_ijm.py`, `figuras_ijm.py`: formato de la revista (PDF A4, resumen <= 250 palabras, 4 palabras clave, rótulos encima, ecuaciones numeradas, APA, declaraciones obligatorias, sección 3.8 sobre IA). Ningún resultado cambia.
- Párrafo de posición frente a la microsimulación dinámica; tabla de R6 traspuesta; fuentes de la tabla de verosimilitud en la nota; figuras redibujadas apiladas a tamaño real.

## 27-11-2026 — Artículo único para el IJM

- El editor (M. Richiardi, 26-11) confirma que la revista admite modelos de agentes y el uso declarado de IA, y que un envío combinado es coherente con la extensión habitual. `fusionar_ijm.py` funde las dos partes en `docs/ijm_articulo.md` (9 400 palabras, 8 tablas, 7 figuras). Ningún resultado cambia.
- Versiones de IA declaradas: Claude Fable 5.2 mediante Claude Code (consta en los commits); ChatGPT, modelo GPT-6 Astra Pro (indicado por el autor).

## 27-11-2026 — Enviado al International Journal of Microsimulation

- Artículo único enviado por el formulario de la revista. Referencia del envío: **2026:44:1**. Archivos: `IJM_WHEN_MONEY_VOTES.pdf` (generado de `docs/ijm_articulo.md`, commit `573d055` o posterior) y carta al editor.
- Repositorio público con licencia MIT y documentación en inglés (`docs/en/`).
