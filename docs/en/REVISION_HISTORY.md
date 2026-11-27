# Revision history

This file summarises, in English, what changed in the model and the manuscript and why. The complete log, row by row, is in Spanish in [`../CHANGELOG.md`](../CHANGELOG.md); the git history has every change.

The first version of the model and its results are kept under the git tag `v1-original`. With default parameters the current code reproduces experiment E1 of that version seed by seed (`tests/test_ampliado.py::test_resultados_originales_intactos`).

The manuscript was reviewed in three rounds by a second AI system (ChatGPT, OpenAI; model GPT-6 Astra Pro) at the author's request. No human reviewer has read it before submission. The reviews found real errors, listed below, and the corrections changed the claims of the paper.

## Round 1 (20 November 2026): robustness

| Change | Why | Result |
|---|---|---|
| Political constants that were hard-coded became parameters (`intensidad_captura`, `fuerza_persuasion`, `tasa_donacion`, `agenda_dureza`). | They were outside any sensitivity analysis. | Defaults reproduce E1 to four decimals. |
| Four functional forms of capture. | To check that the result does not depend on the form. | The form moves the threshold, not the conclusion (R2). |
| Deregulation platform and donations from monopoly profits. | The electoral channels could be weak by construction. | No reinforcement lowers consumption in the baseline economy (R1). |
| Exploratory run in an economy with ψ = 2 (R1b), then a pre-registered replication with new seeds (R6). | In R1 there are no rents to finance politics. | Electoral money does lower consumption where markets concentrate without help and persuasion is two to three times stronger. **The thesis changed** from "capture damages, the ballot box does not" to "capture dominates; electoral money can damage by itself under those conditions". |
| E4 rerun with 10 seeds per point (6,000 runs). | Two seeds per point were too few. | Loss of consumption in 87% of points; PRCC of ψ −0.77 and of ε +0.63. |
| Sobol indices. | PRCC sees monotonic effects only. | Did not converge; reported as inconclusive. |
| Horizon of 300 years (R7), population of 3,000 adults (R5), debt under four growth rates (R8), eight values of loyalty (R4). | Robustness to horizon, size and growth. | Reported in Sections 5.5, 5.7 and 5.8. |
| Equation-to-code audit; full ODD; reproducibility statement; references checked against their sources. | Software audit and journal requirements. | Seven discrepancies of description, none of computation; several references corrected. |

## Round 2 (20 November 2026): response to the first external review

| Issue found by the review | Correction |
|---|---|
| The paper said money acts through three separable channels. It acts through a **fourth route with no switch**: voice, which lowers trust and turnout. A test asserting that κ = 2 with the channels off equals κ = 0 was false. | Route documented; new control (κ = 2, three channels off) in E2 and on the R6 grid; false test removed and a new one added. Voice alone has no detectable effect on consumption (+0.5 [−1.8, +2.7]). |
| The voted deficit was described as primary. It is a **total** deficit. | Corrected in the manuscript, the ODD, comments and tests. No change of model or numbers. |
| The bootstrap of E7 was not paired by seed, and per-run data had not been kept. | E5 to E7 rerun keeping every run (aggregates identical); paired bootstrap. Debt: −4.8% [−8.3, −1.4]. |
| The per-point interval of E4 was the standard error of a different quantity. | Recomputed by resampling seed pairs: 241 points negative, 17 positive, 42 including zero. |
| The claim that capture alone reproduces the whole loss. | Withdrawn: paired contrasts do not support it for three of the four functional forms. |
| "Clientelism" and "vote buying". | Renamed benefit-linked electoral loyalty; the comparison "five times" qualified. The code parameter is still called `clientelismo`. |
| "Validation" against stylised facts. | Downgraded to a plausibility comparison. |
| "Permanent" loss. | Now "persists at least 100 years". |
| The production equation was blank in the PDF; the OLIGO reference was wrong. | Fixed; OLIGO is Wright and Sengupta (2015), checked on the journal's page. |

## Round 3 (21 November 2026): response to the second external review

| Issue found by the review | Correction |
|---|---|
| Loyalty and the electoral platform were switched on together, so their effects could not be told apart. | New switch `plataforma_electoral` and a crossed control, loyalty {0, 3} × platform {off, on}, in E6 and E7 (520 runs, not pre-registered). The platform alone has no detectable effect; loyalty with the menu held fixed lowers median consumption by 9.5% [4.9, 13.9]. |
| The calendar of the yearly step was described differently from the code. | Described as the engine runs it: the chosen policy applies at once to firms and inheritance in the same year. No code change. |
| A false statement about Sobol indices (that total-order indices cannot sum above one). | Corrected; the analysis is declared inconclusive. |
| The reference year after a default was said to be two years before. | It is the previous year. Numbers unchanged. |
| Several over-strong phrases. | Replaced by the scoped wording the review listed. |

## Third review and the two-part version (21–22 November 2026)

The manuscript was split into two parts to fit a journal's length limit. A third review judged both parts ready with minor changes and asked for no new simulations; its remarks on scope and wording were applied.

## Version for the International Journal of Microsimulation (22–27 November 2026)

- Reformatted to the journal's rules: abstract of at most 250 words, four keywords, numbered equations, labels above tables and figures, APA references, compulsory statements, and a methods section on the use of generative AI (`adaptar_ijm.py`, `construir_ijm.py`, `figuras_ijm.py`).
- A paragraph was added that places the model with respect to dynamic microsimulation and says that its population is synthetic.
- After the editor confirmed that agent-based models are in scope and that a combined submission fits the journal's usual length, the two parts were merged into one article (`fusionar_ijm.py`).
- No result changed in any of these steps.

## Known open points

- Voice-route controls were not run for R1, R1b, R2, R3, R5 and R7; the text scopes those results accordingly.
- Experiments E5 to E7 have no global sensitivity analysis.
- Only λ = 3 has a control with the menu of platforms held fixed.
- No human has reviewed the work independently.
