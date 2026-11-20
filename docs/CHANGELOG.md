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


## Pendiente (no hecho)

- Índices de Sobol convergidos (diseño mayor y más semillas por punto).
- Sensibilidad global de E5–E7 y sensibilidad conjunta de parámetros económicos y políticos.
- Sensibilidad de las constantes numéricas sin nombre (apartado 9 del ODD).
- Fuente primaria para la inversión bruta (ahora es secundaria) y fuentes para capital/producto y parte del trabajo.
- Normas editoriales y política de IA de JASSS: no se han podido consultar en su web (bloqueada para lectura automática).
- Depósito en CoMSES y repositorio público en GitHub.
- Revisión independiente (otra IA o una persona) y, a ser posible, una segunda implementación.
- Figuras en formato vectorial.
