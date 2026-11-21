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
| E5–E7 (rerun 20-11-2026 to keep per-run data; aggregates identical to the first run) | `python articulo2.py` | 0–39 | 40 per scenario | `voto.json`, `voto_individual.csv` | 8 min |
| Tables and figures 1–5 | `python analiza_articulo.py` | — | — | `tablas.json`, `figuras/` | 1 min |
| R1, R1b, R2, R3 | `python robustez.py R1 R1b R2 R3` | 0–39 | 40 per scenario | `robustez_R*.json`, `robustez_R*_individual.csv` | 25 min |
| R4, R5 | `python robustez2.py R4 R5` | see script | — | idem | 15 min |
| R6, R7, R8 | `python robustez3.py R6 R7 R8` | R6: 100–129 | — | idem | 30 min |
| H01 voice-route control (new, 20-11-2026, not pre-registered) | `python h01_control.py` | 0–39 | 200 | `h01_individual.csv`, `h01.json` | 2 min |
| R6c voice-route control on the R6 grid (new, not pre-registered) | `python robustez3.py R6c` | 100–129 | 240 | `robustez_R6c*` | 3 min |
| Paired contrasts for all of the above | `python contrastes.py` | — | — | `contrastes.json` | 1 min |
| N01 crossed control: loyalty {0, 3} × electoral platform {off, on}, in E6 (both electorates) and E7 (new, 21-11-2026, not pre-registered). It also archives the 200-year averages that replace the unarchived 24-seed diagnostic | `python n01_control.py` | 0–39 | 520 | `n01_individual.csv`, `n01.json` | 6 min |
| Figures 3 and 6 (no simulation) | `python figuras_v3.py` | — | — | `figuras/fig3_channels.png`, `figuras/fig6_voting.png` | 1 min |
| Sobol indices | `python sobol.py ejecutar 64 && python sobol.py analizar` | 0–1 | 3584 | `sobol_individual.csv`, `sobol.json` | 17 min |
| Tests | `python tests/test_basico.py && python tests/test_ampliado.py` | — | — | `tests/registro_pruebas.txt` | 2 min |

Long scripts (`e4_ampliado.py`, `sobol.py`) append one row per run to a CSV and resume where they stopped.

Every `*_individual.csv` file holds one row per simulation (scenario, seed, outcome), so every mean and confidence interval in the article can be recomputed without rerunning the model.

## Statistics

The outcome is median adult consumption averaged over years 181–200 (years 21–200 for the debt experiment E7, as stated in the article). Confidence intervals of single scenarios are percentile bootstrap intervals at 95 % over seeds (2000 resamples; 400 for the PRCC intervals; fixed generator seed). Differences between scenarios are paired contrasts by seed with 20 000 resamples and generator seed 20261120 (`contrastes.py`); a scenario contrasted with itself gives exactly 0 [0, 0]. In E7 and R8 the measure is the relative change of the geometric mean of yearly median consumption over years 21–200. In E4 the per-point interval resamples seed pairs and recomputes the log ratio of mean consumption (`analiza_e4.py`); PRCC uses average ranks for ties. E4 uses a Latin hypercube with 300 points over the 12 ranges in `articulo.RANGOS` and partial rank correlation coefficients. Sobol indices use a scrambled Sobol sequence with seed 2026 and Saltelli's design with N = 64 base points (14 × 64 = 896 parameter points).

## Which file feeds each table and figure of the article

| Item | Source file | Script |
|---|---|---|
| E1 numbers, Figures 1–2 | `dial.json`, `bienestar_e1.json` | `analiza_articulo.py`, `bienestar_e1.py` |
| Table 1, Figure 3, contrasts of 5.2 | `canales.json`, `h01_individual.csv`, `contrastes.json` (key `H01_E2`) | `figuras_v3.py`, `contrastes.py` |
| Figure 4 | `reversibilidad.json` | `analiza_articulo.py` |
| 5.4, Figures 5a–5b | `global.json` (original), `e4_individual.csv`, `e4_ampliado.json`, `sobol.json` | `analiza_articulo.py`, `analiza_e4.py`, `sobol.py` |
| Table 2, E5 contrast | `voto.json`, `contrastes.json` (key `E5`) | `articulo2.py`, `contrastes.py` |
| 5.6 | `voto_individual.csv`, `contrastes.json` (`H08_E6`), `n01.json`, `robustez_R4.json` | `contrastes.py`, `n01_control.py` |
| Table 3, 5.7 | `voto_individual.csv`, `contrastes.json` (`H03_E7`, `H11_*`, `H03_R8`), `n01.json` | same |
| Figure 6 | `voto.json` (paired E7 intervals), `n01_individual.csv` | `figuras_v3.py` |
| Tables 4–5, 5.8 | `robustez_R1…R7*.json` and CSV, `contrastes.json` (`H01_R6`, `H07_R2`, `R7_anio_300`) | `robustez*.py`, `contrastes.py` |
| Table 6 | `global.json` (model ranges); external sources cited in the table | `analiza_articulo.py` |

`robustez_R8.json` is a legacy file: its intervals are not paired and the article does not use them. The manuscript source exported from the working document is `docs/manuscrito_fuente.md`; `python construir_manuscrito.py docs/manuscrito_fuente.md <dir> [--anonimo]` rebuilds the Word and PDF files.

## Pre-registration

`docs/PREREGISTRO_ROBUSTEZ.md` contains two pre-registrations with their reading criteria. Each was committed to git before the corresponding runs (`dbcfdc0` for R1–R3, `cefe62c` for R6–R8 and Sobol). R1b, R4, R5, the H01 control and R6c were not pre-registered and are labelled exploratory or new. The pre-registration is internal to this repository; it was not lodged with an external registry.

## Known deviations

0. **Provenance of each result.** Old and verified: E1–E4, R1–R5 (runs unchanged). Recovered and verified: R6, R7, R8 (scripts and per-run CSV were missing from the package sent to the external reviewer; they are in this one). New runs of 20-11-2026 after the review: H01 control, R6c, rerun of E5–E7. The 24-seed diagnostic of E6 was never archived; it has been replaced by the 40-seed averages of `n01_control.py`, and the article now quotes those. The 6-seed macroeconomic check (gross investment, capital–output ratio, labour share) was never archived either; its figures have been removed from the article.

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
