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

## Pendiente (no hecho todavía)

Índices de Sobol (requiere un muestreo de Saltelli nuevo); horizontes de 100 y 300 años; varias tasas de crecimiento en E7;
sensibilidad conjunta de parámetros económicos y políticos; repetir R1b como prueba prerregistrada con más valores de ψ y de persuasión; sensibilidad global de E5–E7; fuentes verificadas para la validación; auditoría de
referencias; ODD completo; versión anonimizada; documentos Word y PDF; comprobación de las normas y de la política de
IA de JASSS; depósito en CoMSES; revisión independiente.
