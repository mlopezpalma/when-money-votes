# when-money-votes

Agent-based model of money, voting and public finances in a simulated democracy. Code, model description and run outputs for the manuscript **"When Money Votes: private money, benefit-linked loyalty and public debt in an agent-based democracy"** (Manuel López Palma, Universitat Politècnica de Catalunya), submitted to the *International Journal of Microsimulation*.

- **Model:** Python package `simpol/` (NumPy is the only dependency of the model; SciPy for the Sobol sample, Matplotlib for figures). A 200-year run of 800 initial adults takes under one second on a laptop core.
- **English documentation:** start at [`docs/en/README.md`](docs/en/README.md): user guide, glossary of the Spanish identifiers, pre-registered protocols and revision history.
- **Model description:** `docs/ODD.md` (ODD protocol, in English).
- **Reproduction:** `REPRODUCIBILITY.md` lists the command that regenerates each table and figure, the seeds and the file each number comes from.
- **Outputs of every individual run:** `resultados_articulo/`.
- **Manuscript source:** `docs/ijm_articulo.md`, built by `adaptar_ijm.py`, `fusionar_ijm.py` and `construir_ijm.py`.
- **Tests:** `python -m pytest tests` (17 tests).

The population is synthetic and no parameter is estimated from data: the model compares mechanisms and does not forecast or cost a policy for any country.

**Use of generative AI.** The code, the analysis and plotting scripts and the first drafts of the manuscript were produced with a generative AI system (Claude Fable 5.2, Anthropic, through Claude Code) under the direction of the author, and reviewed by a second AI system (ChatGPT, OpenAI; model GPT-6 Astra Pro). The author is responsible for the content. See Section 3.8 of the manuscript.

**Licence:** MIT (see `LICENSE`). Most internal documentation, code comments and identifiers are in Spanish.

---

# simpol (documentación en español)

Simulador de sociedades artificiales para estudiar formas de gobierno, dinero en la política, monopolios, materias primas, prestaciones y deuda pública. Modelo basado en agentes en Python; la única dependencia del modelo es NumPy (matplotlib solo para las figuras).

Acompaña al libro en preparación «La democracia del dinero» y al artículo «When Money Votes».

**Aviso.** Es un modelo explicativo, no predictivo. Sus resultados dependen de supuestos que se documentan en `docs/REGLAS_DEL_UNIVERSO.md` y se someten a análisis de sensibilidad.

## Uso rápido

```bash
pip install -r requirements.txt
python tests/test_basico.py              # pruebas (unos 20 s)
python ejecutar.py                       # los 10 experimentos generales, 16 semillas (unos 8 min con 2 núcleos)
python ejecutar.py dial_del_dinero --anios 300 --semillas 30 --n 1500
python articulo.py canales dial reversibilidad global   # E1-E4 del artículo (unos 15 min)
python articulo2.py                      # E5-E7 del artículo (unos 8 min)
python analiza_articulo.py               # tablas con IC y figuras 1-5
python robustez.py R1 R1b R2 R3          # canales reforzados, formas de captura, constantes políticas
python robustez2.py R4 R5                # lealtad intermedia y población de 3000 adultos
python e4_ampliado.py && python analiza_e4.py   # E4 con 10 semillas (6000 simulaciones, unos 45 min)
python robustez3.py R6 R7 R8             # rejilla psi x persuasión (prerregistrada), 300 años, deuda por crecimiento
python sobol.py ejecutar 64 && python sobol.py analizar   # índices de Sobol (3584 simulaciones; no convergen, ver CHANGELOG)
python bienestar_e1.py                   # E1 con consumo medio y log-consumo
python tests/test_ampliado.py            # 9 pruebas de auditoría con registro
python sensibilidad.py                   # sensibilidad de un parámetro cada vez
python construir_panel.py                # datos del panel web (panel/index.html)
```

```python
from simpol import Sociedad, Parametros, Mundo

s = Sociedad(Parametros(regimen="democracia", poder_dinero=1.5, semilla=1))
historial = s.simular(200)               # lista de dicts, uno por año

m = Mundo({"A": dict(regimen="democracia"),
           "B": dict(regimen="autocracia", abundancia_minerales=8)})
m.simular(200); print(m.migr, m.inv)     # migración y capital cruzado entre países
```

## Qué se puede cambiar

| Parámetro de `Parametros` | Efecto |
|---|---|
| `regimen` | `democracia`, `sorteo`, `tecnocracia`, `oligarquia`, `autocracia` |
| `poder_dinero` (kappa) | peso del dinero: agenda, persuasión y captura del regulador (`canal_*` los apaga por separado) |
| `tipo_voto` | `igual`, `impuestos`, `impuestos_puro`, `censitario` |
| `estado_bienestar` | se votan edad de jubilación, pensión y subsidio de inactividad |
| `clientelismo` | compra de votos con prestaciones |
| `deuda_publica`, `regla_fiscal`, `coste_impago` | déficit votable, tope legal e impago |
| `restriccion_credito` | la educación privada depende de la renta familiar |
| `rendimientos_escala`, `elasticidad_demanda`, `entrada_base` | tendencia al monopolio |
| `abundancia_minerales`, `propiedad_recursos` | materias primas |

## Estructura

| Ruta | Contenido |
|---|---|
| `simpol/modelo.py` | individuos, empresas, recursos, Estado, demografía, deuda, legitimidad |
| `simpol/politica.py` | vector de política y programas tipo |
| `simpol/regimenes.py` | quién decide y cómo evalúa cada votante un programa |
| `simpol/mundo.py` | varios países: migración, capital, precio de minerales |
| `simpol/escenarios.py` | definición de los experimentos |
| `simpol/llm.py` | capa opcional con LLM (probada solo con un LLM simulado) |
| `docs/` | ODD completo (`ODD.md`), reglas del universo, auditoría, prerregistro, registro de cambios, estado del arte y encargo del libro |
| `REPRODUCIBILITY.md` | versiones, órdenes, semillas y desviaciones conocidas |
| `resultados/`, `resultados_articulo/` | salidas de las simulaciones |
| `panel/` | panel web interactivo (abrir con un servidor local: `python -m http.server` dentro de `panel/`) |

## Reproducibilidad

Cada simulación queda fijada por su semilla. Los interruptores añadidos después del artículo vienen apagados por defecto y no alteran los resultados de E1-E4.

## Autor

Manuel López Palma, doctor ingeniero y licenciado en Ciencias Físicas. Profesor asociado del Departament d'Enginyeria Electrònica de la Universitat Politècnica de Catalunya (UPC), Terrassa.
