# Pre-registered robustness protocols (English translation)

This is a translation of [`../PREREGISTRO_ROBUSTEZ.md`](../PREREGISTRO_ROBUSTEZ.md). The Spanish file is the original: it was written and committed to this git repository **before** the corresponding runs (first protocol in commit `dbcfdc0`, second in commit `cefe62c`), and the git history is the evidence of that order. It is a local, versioned plan. It is not a registration with an independent public registry.

Decimal commas of the original are written here as decimal points.

---

## First protocol (20 November 2026)

Model version: git tag `v1-original` plus the parametrisation of the political constants. The default values reproduce the original results seed by seed (checked).

**Question.** Does the conclusion "the damage of private money comes from regulatory capture and not from the electoral channels" survive when (R1) the electoral channels are given more capacity to act, (R2) the mathematical form of capture changes, and (R3) the political constants that were set by hand change?

**Reading criterion, fixed in advance.** Median consumption (mean of the last 20 years) is compared with that of κ = 0, with 95% bootstrap confidence intervals over seeds.

- "The electoral channel damages" if its interval lies entirely below the interval of κ = 0.
- "Capture dominates" if the loss with capture only is larger than with the electoral channels only and the intervals do not overlap.

All scenarios will be reported, whatever their outcome. No value is changed after seeing results.

### R1. Reinforced electoral channels (κ = 2, capture off, 40 seeds)

| Scenario | Change | Reason |
|---|---|---|
| Original electoral channels | none | reference (E2) |
| + deregulation platform | the status quo with antitrust = 0 is offered | deregulation existed only inside bundles |
| + donations from profits | owners donate 10% of their monopoly profit | donations followed wealth, not business interest |
| + both | | |
| + both, persuasion × 3 | `fuerza_persuasion` = 1.05 | stress test: persuasion three times as effective |
| + both, persuasion × 3, agenda × 2 | `agenda_dureza` = 4 | maximum stress test |

The 10% is a round value chosen without prior exploration: with a margin of 2.5% of output it amounts to 0.25% of output in donations, above what the original rule yields. The multipliers × 3 and × 2 are stress values, not realistic ones.

### R2. Form of the capture function (all channels, 20 seeds, κ in {0.5, 1, 2, 4})

Four forms that are zero at the origin, bounded in [0, 1] and equal to 0.5 at x* = ln 2 / 8: exponential (reference), capped linear, normalised logistic (ab = 2) and power-2 exponential. Their parameters are determined by that condition; none is free. In addition, with κ = 2, capture only.

### R3. Political constants, one at a time (20 seeds, κ = 2)

`intensidad_captura` {4, 16}; `fuerza_persuasion` {0.175, 0.70}; `tasa_donacion` {0.005, 0.02}; `agenda_dureza` {1, 4}. For each variant: all channels, capture only and electoral channels only.

### What these tests do not cover

Calibration against stylised facts, E4 with 10 seeds, Sobol indices, a population of 3,000 adults and other horizons. They come after the model version is frozen.

---

## Second protocol (20 November 2026, committed before running R6 to R8 and the Sobol analysis)

### R6. Confirmation of R1b: does electoral money damage by itself when the market concentrates?

R1b was exploratory. It is repeated here with the design fixed in advance and new seeds (100–129, not used before). Grid: ψ in {0.5, 1.0, 1.5, 2.0}. For each ψ, five scenarios with κ = 2 except the first: no money; capture only; reinforced electoral channels (deregulation platform plus donation of 10% of profit, capture off) with persuasion × 1, × 2 and × 3. 30 seeds. Total: 600 simulations.

**Hypothesis H6.** With persuasion × 3 and ψ = 2, the 95% interval of median consumption lies entirely below the interval of the no-money scenario of the same ψ. If it does not, R1b is declared unconfirmed and the paper goes back to saying that electoral money by itself does not lower consumption. All 20 cells will be reported.

### R7. Horizon

The four scenarios of E2 (no money, electoral only, capture only, all three) over 300 years, 30 seeds (0–29). Median consumption is reported for years 81–100, 181–200 and 281–300. Question: is the order of the channels maintained?

### R8. Debt and growth

`crecimiento_ptf` in {0.004, 0.008, 0.012, 0.020}; for each: no debt, debt, debt with loyalty 3 (welfare instruments on). 30 seeds. Outcome: mean median consumption over years 21–200 relative to the no-debt scenario of the same growth rate; defaults per simulation. Question: from which growth rate does debt stop having a cost?

### Sobol indices

Saltelli sampling over the 12 parameters of E4 with a Sobol sequence (N = 64 base points, 14 matrices, 896 points), κ = 0 and 2, 2 seeds per point: 3,584 simulations. Outcome: log ratio of median consumption. Estimators: Saltelli (2010) for the first-order index and Jansen for the total index, with bootstrap intervals over base points. N = 64 is small for 12 parameters; the indices will be presented with their intervals and, if these are too wide to rank the parameters, this will be said and they will not be interpreted.

---

## Later note (20 November 2026, after the external review)

- This document is a local plan versioned in git. It is not a registration in an independent public repository.
- Both protocols speak of "electoral channels" against "no money" (κ = 0). The review pointed out that κ also acts through a fourth route with no switch (voice → trust → turnout). The correct control to isolate the three channels is κ = 2 with all three off. It was run **afterwards** and is not pre-registered: `h01_control.py` (E2, seeds 0–39) and `robustez3.py R6c` (the R6 grid, seeds 100–129).
- The paired intervals of R8 were computed after running, in response to the review; the design did not change.

## What happened to each pre-registered item

| Item | Outcome | Where in the manuscript |
|---|---|---|
| R1 | No reinforcement lowers consumption in the baseline economy. | Section 5.5, Table 4 |
| R2 | The form of capture moves the threshold and not the conclusion. | Section 5.5 |
| R3 | Electoral-only outcomes stay between 63.5 and 68.5 in the eight variants; half the capture intensity gives a partial loss. | Section 5.5 |
| R6 | H6 confirmed: at ψ = 2 with persuasion × 3 the interval lies entirely below that of no money. Capture alone is worse in every cell. | Section 5.5, Table 5 |
| R7 | The order of the channels is the same at every horizon at which they differ. | Section 5.5 |
| R8 | Debt has a detectable cost at the two lowest growth rates and none at the two highest. | Section 5.8 |
| Sobol | Did not converge; reported as inconclusive, as the protocol said it would be. | Section 5.4 |
