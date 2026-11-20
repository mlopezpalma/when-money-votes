# Reproducibility

Everything reported in the article "When Money Votes" can be regenerated from this repository. This file states what was run, with which software, and what is known not to reproduce digit for digit.

## Software

| Component | Version used | Needed for |
|---|---|---|
| Python | 3.13 | everything |
| NumPy | 2.5 | the model (`simpol/`), its only dependency |
| SciPy | 1.18 | Sobol sampling (`sobol.py`) only |
| Matplotlib | 3.11 | figures only |
| pandoc, LibreOffice | any recent | building the Word and PDF manuscript only |

```bash
pip install -r requirements.txt
```

No GPU, no external data, no network access. The optional LLM layer (`simpol/llm.py`) is not used by any result in the article and was tested only with a simulated LLM.

## Determinism

A run is fully determined by its `Parametros` (including `semilla`) through a single `numpy.random.default_rng(semilla)` generator. Runs are independent, so the order of execution and the number of worker processes do not affect results. Bit-for-bit agreement across NumPy major versions or CPU architectures has not been tested; statistical agreement is expected.

## Versions of the model

| Git reference | Content |
|---|---|
| tag `v1-original` | model and results of the first draft (E1–E7) |
| commit `dbcfdc0` | political constants become parameters; first pre-registration |
| commit `cefe62c` | second pre-registration (R6, R7, R8, Sobol), committed before those runs |
| current `main` | all results in the article |

With default parameters the current code reproduces E1 of `v1-original` seed by seed (`tests/test_ampliado.py::test_resultados_originales_intactos`).

## Experiments, commands and outputs

Times are for 2 cores.

| Experiment | Command | Seeds | Runs | Output in `resultados_articulo/` | Time |
|---|---|---|---|---|---|
| E1 dial, E2 channels, E3 reversibility | `python articulo.py canales dial reversibilidad` | 0–39 | 40 per scenario | `dial.json`, `canales.json`, `reversibilidad.json` | 10 min |
| E4 original (2 seeds) | `python articulo.py global` | 0–1 | 1200 | `global.json` | 5 min |
| E4 with 10 seeds | `python e4_ampliado.py && python analiza_e4.py` | 0–9 | 6000 | `e4_individual.csv`, `e4_ampliado.json`, `e4_por_punto.csv` | 45 min |
| E5–E7 | `python articulo2.py` | 0–39 | 40 per scenario | `voto.json` | 8 min |
| Tables and figures 1–5 | `python analiza_articulo.py` | — | — | `tablas.json`, `figuras/` | 1 min |
| R1, R1b, R2, R3 | `python robustez.py R1 R1b R2 R3` | 0–39 | 40 per scenario | `robustez_R*.json`, `robustez_R*_individual.csv` | 25 min |
| R4, R5 | `python robustez2.py R4 R5` | see script | — | idem | 15 min |
| R6, R7, R8 | `python robustez3.py R6 R7 R8` | R6: 100–129 | — | idem | 30 min |
| Sobol indices | `python sobol.py ejecutar 64 && python sobol.py analizar` | 0–1 | 3584 | `sobol_individual.csv`, `sobol.json` | 17 min |
| Tests | `python tests/test_basico.py && python tests/test_ampliado.py` | — | — | `tests/registro_pruebas.txt` | 2 min |

Long scripts (`e4_ampliado.py`, `sobol.py`) append one row per run to a CSV and resume where they stopped.

Every `*_individual.csv` file holds one row per simulation (scenario, seed, outcome), so every mean and confidence interval in the article can be recomputed without rerunning the model.

## Statistics

The outcome is median adult consumption averaged over years 181–200 (years 21–200 for the debt experiment E7, as stated in the article). Confidence intervals are percentile bootstrap intervals at 95 % over seeds (2000 resamples; 400 for the PRCC intervals; fixed generator seed). E4 uses a Latin hypercube with 300 points over the 12 ranges in `articulo.RANGOS` and partial rank correlation coefficients. Sobol indices use a scrambled Sobol sequence with seed 2026 and Saltelli's design with N = 64 base points (14 × 64 = 896 parameter points).

## Pre-registration

`docs/PREREGISTRO_ROBUSTEZ.md` contains two pre-registrations with their reading criteria. Each was committed to git before the corresponding runs (`dbcfdc0` for R1–R3, `cefe62c` for R6–R8 and Sobol). R1b, R4 and R5 were not pre-registered and are labelled exploratory. The pre-registration is internal to this repository; it was not lodged with an external registry.

## Known deviations

1. **E4 original versus E4 with 10 seeds.** `global.json` stored the sampled parameters rounded to 5 decimals. Rerunning from the rounded values does not reproduce seeds 0–1 digit for digit; rerunning from the unrounded sample does (checked on 3 points). The two designs agree statistically (loss in 87 % of points, median ratio 0.51 in both).
2. **Typo in the first pre-registration.** It states that donations from profits exceed donations from wealth; the opposite holds. Noted in `docs/AUDITORIA_CODIGO.md`; it does not affect any run.
3. **Collectivist scenario.** In the general experiments of `ejecutar.py` (not in the article) it is run with `permitir_revolucion=False`.

## What has not been done

- Independent replication by a third party, or a second implementation of the model.
- Deposit in a public archive (CoMSES or similar) with a DOI. The repository is not yet public.
- Global sensitivity analysis of the extensions E5–E7, and joint sensitivity of economic and political constants.
- Sensitivity analysis of the unnamed numerical constants listed in section 9 of `docs/ODD.md`.

## Use of AI tools

The model code, the experiment scripts, the analysis and the first draft of the text were produced with the assistance of an AI system (Claude, Anthropic) under the direction of the author, who is responsible for the content. The simulation model itself contains no machine-learning component.
