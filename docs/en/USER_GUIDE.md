# User guide

`simpol` is an agent-based model of an artificial society: individuals who work, save, inherit and vote; firms that compete in one market; natural resources; and a state whose taxes, spending and regulation are chosen by a form of government. It was built to compare mechanisms, not to forecast. The population is synthetic and no parameter is estimated from data.

The code is in Spanish. [`GLOSSARY.md`](GLOSSARY.md) translates every identifier you will meet; the ones used below are explained where they appear.

## 1. Install

The model was developed and run with Python 3.13.

```bash
git clone https://github.com/mlopezpalma/when-money-votes
cd when-money-votes
pip install -r requirements.txt
python -m pytest tests          # 17 tests, a few seconds
```

NumPy is the only dependency of the model. SciPy is needed only for the Sobol sample and Matplotlib only for the figures. The versions used for the paper are listed in `REPRODUCIBILITY.md`.

## 2. A first run

A society is created from a set of parameters (`Parametros`) and advanced one year at a time. `simular(n)` runs `n` years and returns the history: a list with one dictionary of indicators per year.

```python
import numpy as np
from simpol import Sociedad, Parametros

def median_consumption(seed, **changes):
    history = Sociedad(Parametros(semilla=seed, **changes)).simular(200)
    return np.mean([year["consumo_mediano"] for year in history[-20:]])

no_money = [median_consumption(s) for s in range(3)]
money    = [median_consumption(s, poder_dinero=2.0) for s in range(3)]
print(np.round(no_money, 1))    # [58.8 53.4 72. ]
print(np.round(money, 1))       # [40.4 23.4 16.7]
```

`semilla` is the random seed, `poder_dinero` is the weight of private money κ, and `consumo_mediano` is median consumption. A 200-year run of 800 initial adults takes under one second. Three seeds are enough to see that the code works and far too few to conclude anything: the paper uses 40 per scenario and reports bootstrap intervals.

A run is fully determined by its parameters, seed included, so the numbers above should match yours digit for digit with the software versions of `REPRODUCIBILITY.md`.

## 3. How the package is organised

| File | Content |
|---|---|
| `simpol/modelo.py` | `Parametros` (every assumption of the model is a field of this class) and `Sociedad`, the society: the yearly step (`paso`), the economy, firms, demography, legitimacy and the recording of indicators. |
| `simpol/politica.py` | `Politica`, the policy vector a government chooses (taxes, budget shares, antitrust, extraction, welfare instruments, deficit); the starting platforms (`ARQUETIPOS`); and the generation of candidate platforms. |
| `simpol/regimenes.py` | Who chooses the policy and how: the election, vote weights, the three channels of private money, voice, regulatory capture, and the non-democratic forms of government. |
| `simpol/metricas.py` | Gini coefficient, top shares, HHI and ranks. |
| `simpol/escenarios.py` | Named sets of parameter changes used by the general experiments. |
| `simpol/mundo.py` | `Mundo`, several societies linked by capital flows and migration. Not used in the paper. |
| `simpol/llm.py` | Optional layer in which a language model proposes platforms. Switched off in every reported run. |

The order of events within a year is: economy, election (the chosen policy applies at once), firms, demography and inheritance, legitimacy, recording. Section 3 of [`../ODD.md`](../ODD.md) gives the details.

## 4. The dials of the paper

Everything the paper varies is a field of `Parametros`.

| What | How to set it |
|---|---|
| Weight of private money κ | `poder_dinero=2.0` |
| Switch off a channel of money | `canal_agenda=False`, `canal_persuasion=False`, `canal_captura=False` |
| Returns to scale ψ and demand elasticity ε | `rendimientos_escala=2.0`, `elasticidad_demanda=1.5` |
| Vote weighting | `tipo_voto="igual"` (equal), `"impuestos"` with `factor_impuestos=5.0`, `"impuestos_puro"` (proportional to taxes paid), `"censitario"` (top half of taxpayers) |
| Credit-constrained schooling | `restriccion_credito=True` |
| Welfare instruments (retirement age, pension, inactivity benefit are voted) | `estado_bienestar=True` |
| Benefit-linked loyalty λ | `clientelismo=3.0` |
| Electoral platform on or off regardless of λ | `plataforma_electoral=True` or `False` |
| Public debt, and the legal cap on the deficit | `deuda_publica=True`, `regla_fiscal=0.01` |
| Slow growth | `crecimiento_ptf=0.004` |
| Form of government | `regimen="democracia"`, `"sorteo"`, `"tecnocracia"`, `"oligarquia"`, `"autocracia"` |

The identifier `clientelismo` is historical. The paper calls the mechanism benefit-linked electoral loyalty and explains why it is not clientelism in the strict sense.

For example, the control that isolates the voice route in experiment E2 keeps κ = 2 and switches the three channels off:

```python
Parametros(poder_dinero=2.0, canal_agenda=False, canal_persuasion=False, canal_captura=False, semilla=0)
```

## 5. Reading the output

`Sociedad.historial` holds one dictionary per year with 64 indicators. The ones the paper reports most:

| Key | Meaning |
|---|---|
| `consumo_mediano` | median consumption of adults |
| `top1_riqueza`, `top10_riqueza` | wealth share of the top 1% and top 10% |
| `hhi` | market concentration |
| `captura` | regulatory capture, 0 to 1 |
| `congruencia` | whether the winning platform is the one that would win without money |
| `confianza` | mean trust |
| `antimonopolio` | antitrust strength chosen by voters |
| `presion_fiscal`, `gasto_transferencias` | public revenue over output; transfer share of the budget |
| `deuda_pib`, `impagos` | debt over output; cumulative defaults |

`Sociedad.eventos` lists discrete events such as revolutions, defaults and demographic collapse.

The outputs of the paper are in `resultados_articulo/`. Every `*_individual.csv` file has one row per simulation (scenario, seed, outcome), so every mean and interval of the paper can be recomputed without running the model. `REPRODUCIBILITY.md` has a table that maps each table and figure of the paper to its file.

## 6. Reproducing the paper

```bash
python articulo.py canales dial reversibilidad     # E1 to E3
python e4_ampliado.py && python analiza_e4.py      # E4 with 10 seeds per point (6,000 runs, about 45 min on 2 cores)
python articulo2.py                                # E5 to E7
python robustez.py R1 R1b R2 R3                    # robustness of the channel result
python robustez2.py R4 R5 && python robustez3.py R6 R7 R8
python h01_control.py && python robustez3.py R6c   # voice-route controls
python n01_control.py                              # crossed control of loyalty and electoral platform
python contrastes.py                               # paired contrasts
python analiza_articulo.py && python figuras_v3.py # tables and figures
python figuras_ijm.py                              # figures in the journal's format
python adaptar_ijm.py && python fusionar_ijm.py    # manuscript source
python construir_ijm.py docs/ijm_articulo.md out IJM_WHEN_MONEY_VOTES   # PDF (needs pandoc, python-docx and LibreOffice)
```

`REPRODUCIBILITY.md` gives seeds, run counts, times and the one known case that does not reproduce digit for digit (the two-seed version of E4, whose stored parameters were rounded).

## 7. The general experiments

`ejecutar.py` runs nine families of scenarios that go beyond the paper (forms of government, natural resources, monopolies, types of democracy, populations, and a world of five countries):

```bash
python ejecutar.py                         # all of them, 12 seeds, 200 years
python ejecutar.py dial_del_dinero --anios 300 --semillas 30 --n 1500
```

`--anios` is the number of years, `--semillas` the number of seeds and `--n` the initial number of adults. Results go to `resultados/`. These experiments are material for a book in preparation; they have not been through the review that the paper's experiments have.

## 8. Adding a scenario

A scenario is a dictionary of changes to `Parametros`. Nothing in the model has to be touched.

```python
from simpol import Sociedad
from simpol.escenarios import parametros

changes = dict(poder_dinero=1.0, rendimientos_escala=1.5, tipo_voto="impuestos_puro")
history = Sociedad(parametros(changes, semilla=7)).simular(200)
```

To add a mechanism, add its parameter to `Parametros` with a default that leaves existing results unchanged, and add a test. `tests/test_ampliado.py::test_resultados_originales_intactos` checks that the defaults still reproduce the first results seed by seed.

## 9. Limits you should know before using the model

- No parameter is estimated from data. Without private money the model is far more equal than France or the United States.
- Regulatory capture is a reduced-form function of κ and the monopoly margin, not the outcome of lobbying decisions.
- Transfers have no insurance or demand role.
- There is one product market, a closed economy in the paper's runs, no monetary system and no involuntary unemployment.
- Experiments E5 to E7 have no global sensitivity analysis.

Section 7.1 of the manuscript lists all twelve limitations.

## 10. Use of generative AI

The code, the analysis and plotting scripts and the first drafts of the manuscript were produced with a generative AI system (Claude Fable 5.2, Anthropic, through Claude Code) under the direction of the author, and reviewed by a second AI system (ChatGPT, OpenAI; model GPT-6 Astra Pro). No AI system is needed to run the model or to reproduce any number: every result comes from deterministic scripts and fixed seeds. The author is responsible for the content.
