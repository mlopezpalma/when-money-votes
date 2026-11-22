::: {custom-style="IJMTitle"}
When Money Votes, Part II: vote weighting, benefit-linked loyalty and public debt in an agent-based democracy
:::


::: {custom-style="IJMAuthor"}
Manuel López Palma
:::

::: {custom-style="IJMAffil"}
Department of Electronic Engineering, Universitat Politècnica de Catalunya (UPC), Terrassa, Spain. Corresponding author: manuel.lopez@upc.edu
:::

## Abstract

A recurrent claim holds that universal suffrage lets governments earn votes with public money, through benefits and debt, at the expense of work and growth. We test three versions in a dynamic agent-based microsimulation with no private money in politics. Individuals vote on taxes, spending, pensions, benefits and the deficit. First, weighting votes by taxes paid raises median consumption by 17%, while the top 1% wealth share stays close to 6%: the weighted electorate chooses a smaller state, fewer transfers and more public education, at the price of lower trust and more relative poverty. The model gives transfers no insurance or demand role, which favours this result. Second, when benefit recipients reward any platform that maintains their benefits, median consumption falls by 9% at loyalty λ = 3 with the menu of platforms held fixed; no fall is detected under tax-weighted votes. Lower values of λ were run only with an additional electoral platform, which has no detectable effect by itself, so they do not locate a threshold. Third, in a slow-growing economy the option to borrow lowers consumption by about 5% without any loyalty; there, loyalty lowers it by about 5% relative to debt alone and raises defaults from 3 to 20 in 40 runs. The two experiments differ in scenarios and time windows; their percentages should not be added. Where growth exceeds the interest rate, debt without loyalty has no detectable cost. No parameter is estimated from data, and the experiments are exploratory, without a global sensitivity analysis.

**Keywords:** agent-based microsimulation, vote weighting, public debt, redistribution

## 1 Introduction

A long-standing concern about democracy is that under universal suffrage governments buy votes with public money, through benefits and debt, and that this erodes work and growth. The historical record links franchise extension to more social spending and public schooling (Acemoglu et al., 2013; Lindert, 2004), but causal evidence is harder to establish.

This is the second of two papers. Part I (López Palma, submitted) is about private money: elections, the regulator and citizens' voice. Part II is about public money and the composition of the electorate: who votes, how benefit recipients vote, and what public debt adds. Private money has no weight in any experiment of Part II.

A simulation cannot settle the historical question. It can answer a conditional one: in a society where voters choose taxes, benefits and the deficit, what happens to the median citizen when the electorate is weighted towards taxpayers, when benefit recipients vote for whoever keeps their benefits, and when the state may borrow? The three questions use the same rules as Part I, so their answers can be set beside the effect of private money, with the caveat that the dials of the two papers have no common unit.

In the terms of the microsimulation literature, the model is a dynamic, closed, discrete-time microsimulation with behavioural responses (Li & O'Donoghue, 2013), built as an agent-based model, a family with which dynamic microsimulation shares its origins (Richiardi, 2014). It follows individuals year by year through work, saving, taxes and benefits, schooling, fertility, death and inheritance, and makes the tax and spending rules themselves the outcome of their votes. Unlike most models in that literature, its population is synthetic and no parameter is estimated from microdata: it is a tool for comparing mechanisms and not for costing a policy in a particular country.

The paper makes three contributions:

1. A comparison of four electorates (equal votes, two tax-weighted rules and a census rule) with endogenous taxes and spending.
2. A test of benefit-linked electoral loyalty with a crossed control that separates the loyalty of recipients from the presence of an additional electoral platform on the ballot.
3. A test of votable public debt, with defaults, under four rates of productivity growth.

## 2 Related work

**Franchise and public spending.** The historical record links the extension of the franchise to more social spending and public schooling (Acemoglu et al., 2013; Lindert, 2004). Agent-based models of taxation and redistribution usually take the electorate as given. The AI Economist (Zheng et al., 2022) optimises tax schedules with a planner, and Democratic AI (Koster et al., 2022) designs a redistribution mechanism that wins majority votes among human players; neither varies who votes or lets recipients reward the platform that pays them.

**Benefits and votes.** The mechanism studied here is not clientelism in the strict sense, in which a benefit is delivered to an individual on condition of her vote. It is a reduced form in which recipients of universal benefits reward any platform that maintains or raises them. We use the term benefit-linked electoral loyalty.

**The companion paper.** Part I describes the base model in full and studies private money. It finds that regulatory capture halves median consumption in the baseline economy and that electoral money does not lower it there. Part II keeps the weight of private money at zero and changes the electorate and the fiscal instruments.

## 3 The model

The model is the one of Part I (López Palma, submitted), described there with the ODD protocol (Grimm et al., 2020); the full ODD and the code are in the supplementary archive. This section summarises the base model and then describes the extensions that Part II switches on.

### 3.1 Purpose

The purpose is to explain, not to predict: to identify how the composition of the electorate, the loyalty of benefit recipients and the option to borrow change long-run median consumption in a society that chooses its own taxes and spending.

### 3.2 Entities, state variables and scales

Table 1 lists the entities of the model and their state variables.

::: {custom-style="FloatLabel"}
Table 1: Entities and state variables
:::

| Entity | State variables |
| --- | --- |
| Individual | age, innate skill, education (0–1), wealth, saving propensity, altruism (0–1), risk taste, trust (0–1), parent, taxes paid, resource rights |
| Firm | market share, owner |
| Government | policy vector (16 instruments), regime, money weight κ |
| Environment | total factor productivity A, renewable stock, mineral stock, regulatory capture (0–1) |

::: {custom-style="FloatNote"}
Notes: Ranges in parentheses are the bounds of the variable. The policy vector is described in the text.
:::

One time step is one year. A run starts with 800 adults and lasts 200 years; population is endogenous. There is no space. The policy vector holds six tax instruments (labour income level and progressivity, capital income, wealth, consumption, inheritance), the resource royalty, antitrust strength, extraction rate, two collectivisation instruments and five budget shares (transfers, education, health, infrastructure, security and justice).

### 3.3 Process overview and scheduling

Each year, in this order (in an election year the new policy is in force from step 3 onwards: antitrust, firm entry and the inheritance tax use it in that same year, while production, taxes and spending use it from the following year. HHI and the economic outcomes are recorded as computed in step 1, before the firm update of the year; capture, wealth and the policy instruments are recorded as they stand at the end of the year):

1. **Economy.** Production, primary incomes, taxes, public spending, consumption and saving.
2. **Politics** (every 4 years). Citizens evaluate 13 candidate platforms; the regime selects one.
3. **Firms.** Market shares evolve; firms exit and enter; antitrust breaks up dominant firms.
4. **Demography.** Ageing, coming of age, deaths, bequests, births.
5. **Legitimacy.** Trust is updated; a revolution may occur.

### 3.4 Design concepts

- **Emergence.** Wealth distribution, market concentration, the policy mix and regulatory capture emerge. Tax rates are never imposed.
- **Objectives.** A voter ranks platforms by the log of the real net income each would give her next year, computed with this year's economy and including transfers, benefits, and public education and health valued at cost and weighted (1 − 0.6·wealth rank). A forward-looking index of infrastructure, education, health, competition, depletion and debt enters with weight 0.5 times her education, and the result is mixed with the population mean according to her altruism. The ODD description in the supplementary archive gives every weight.
- **Prediction.** Voters are myopic. Future effects (education, infrastructure, competition, depletion) enter with a weight of 0.5 times the voter's education.
- **Interaction.** Indirect, through markets, the budget, elections and inheritance.
- **Stochasticity.** Initial traits, firm growth shocks, entry, births, deaths, turnout and preference noise.
- **Observation.** Yearly: median consumption, wealth Gini, top 1% and 10% wealth shares, Herfindahl–Hirschman index (HHI), capture, trust, tax revenue over output, and *congruence*: whether the winning platform is the one that wins with equal votes and no money.

### 3.5 Initialisation

Skill is lognormal (σ = 0.5); initial wealth is lognormal (σ = 0.9) scaled to a capital–output ratio of 3; ages are uniform on 18–69; 40 firms draw shares from a Dirichlet distribution; the initial policy is a low-tax platform. Subsistence consumption is 30% of initial output per head. No external input data are used.

### 3.6 Submodels of the base model

**Production.** With effective labour L, private capital K and renewable extraction R:

::: {custom-style="Equation"}
`<w:r><w:tab/></w:r>`{=openxml}Y = A · L^0.61^ · K^0.33^ · R^0.06^ · (1 − ℓ~ins~)(1 − ℓ~dw~)`<w:r><w:tab/></w:r>`{=openxml}(1)
:::

::: {custom-style="Equation"}
`<w:r><w:tab/></w:r>`{=openxml}ℓ~dw~ = ½ · ε · m^2^`<w:r><w:tab/></w:r>`{=openxml}(2)
:::

::: {custom-style="Equation"}
`<w:r><w:tab/></w:r>`{=openxml}m = min(HHI/ε, 0.5)`<w:r><w:tab/></w:r>`{=openxml}(3)
:::

In Equation 1, m is the Lerner margin, ε the demand elasticity (default 2), and the insecurity loss falls with spending on security and justice. Equation 2 gives the deadweight loss and Equation 3 the Lerner margin. For brevity Equations 1 to 3 leave out four elements that the code includes and the ODD description gives in full: output is also multiplied by (1 − 0.3·corruption rate), by (1 − 0.15·state ownership) and, in the years after a default, by (1 − recession); the margin m is multiplied by (1 − state ownership); and a mineral rent sector is added to Y. Monopoly profit, m times the 94% of non-mineral output that is not resource rent, goes to firm owners in proportion to market share. Individual effort is ((1 − wage compression)·(1 − marginal tax rate))^0.3. Capital income is distributed in proportion to wealth^1.06.

**Firms.** Log market share grows by 0.02·ψ·(relative size − 1) plus a normal shock (σ = 0.08), where ψ measures returns to scale and relative size is clipped to the range −1 to 5; firms whose share falls below 0.25% exit. Entry is Poisson with mean e₀(1 − b)(1 − state ownership), with barrier b = 3·HHI·(1 − effective antitrust) + 0.5·capture, clipped to 0–0.95. Effective antitrust is the policy instrument times (1 − capture) times the square root of the security and justice index, so a state that spends little on justice enforces competition policy poorly even without capture. When effective antitrust exceeds 0.05, a firm above the share cap 0.6 − 0.5·(effective antitrust) is split.

**Money.** The weight of private money κ is zero in every experiment of this paper, so the agenda, persuasion and capture channels of Part I are inactive, regulatory capture is zero and every citizen's voice is 1 under equal votes. Under weighted votes, a citizen's voice is her vote weight relative to the mean, capped at 1, and voice enters the trust signal with weight 0.25.

**Election.** Turnout probability is 0.35 + 0.40·education + 0.25·trust. The two platforms with most first preferences go to a run-off.

**Demography and inheritance.** Adults aged 22–40 have children with a probability that rises with consumption relative to subsistence and falls with education. Education at 18 is 0.10 + 0.55·(public education index) + 0.40·(parent's wealth rank)·(1 − 0.6·public education index) plus normal noise (σ = 0.10), clipped to the range 0–1. Estates pass to children after inheritance tax; without children, to siblings; without family, to a randomly chosen adult. Wealth and resource rights are split equally among the heirs; all the firms of the deceased go to the first heir.

**Legitimacy.** Trust moves towards a signal that rises with consumption, relative position, voice and growth, and falls with corruption. Revolutions are possible but did not occur in any run reported here.

### 3.7 Extensions used in this paper

Four switches extend the base model. With all of them off, runs are identical seed by seed to those of Part I at κ = 0.

**Vote weighting.** A citizen's vote weighs 1 (equal), 1 + f·(direct taxes paid / mean), the taxes paid alone (proportional), or 1 for the top half of taxpayers and 0 for the rest (census).

**Credit-constrained schooling.** The private component of education at 18 depends on the household's net income, transfers included, relative to a cost of 1.5 median incomes. Public education spending reduces the weight of that component.

**Welfare instruments.** Three instruments join the policy vector: the retirement age (55–75), a pension and an inactivity benefit, both in multiples of the median net wage. Benefits are paid before the rest of the budget is allocated; if they exceed 80% of the budget they are scaled down proportionally. Each individual has an attachment to work a, uniform on [0, 1], and works while the net wage exceeds benefit / (1 + a). Working voters count half the pension they expect, weighted by the cube of their proximity to retirement.

**Benefit-linked electoral loyalty.** With loyalty λ > 0, the utility that a person who receives a benefit today assigns to a platform rises by 0.3·λ·c, where c is ln((benefit offered + c₀) / (benefit received + c₀)) clipped to [−1, 1] before the multiplication, and c₀ is 5% of subsistence consumption: recipients reward any platform that maintains or raises their benefits. A second element is an *electoral* platform added to the ballot: +0.10 on pension and benefit, one year less of retirement age and 30% more transfers, paid by halving infrastructure and cutting education by 40%, or, when debt is allowed, by three more points of deficit. In experiments E6 and E7 a positive λ switches on both the loyalty term and this platform; a crossed control separates them (Section 5.2). This is a reduced form. It is not clientelism in the strict sense of a benefit delivered to an individual on condition of her vote: benefits are universal within their category, and no party observes or enforces votes.

**Public debt.** Voters also choose a deficit d of 0–8% of output, subject to an optional legal cap. It is a total deficit, interest included: outside defaults, debt rises by d·Y each year, and spending equals revenue minus diverted revenue minus interest, floored at zero, plus d·Y. When that floor does not bind, the primary deficit is d·Y minus interest. Debt is held by residents and displaces productive capital one for one, up to 70% of private wealth. The interest rate is 2% plus 5 points per unit of debt-to-output above 0.6, plus a reputation premium. Default occurs when debt exceeds 150% of output or interest exceeds 40% of revenue: 60% of the debt is written off at the expense of wealth holders, output falls by 10% the next year (decaying by 25% a year), all savers lose a further 10% of wealth, trust falls by a fifth, deficits are barred for 10 years and the premium rises by 2 points. Voters discount the future cost of debt by their education.

### 3.8 Use of generative AI in the research process

The journal asks that any use of generative AI in research design, coding or analysis be described with the methods. The author set the research questions and directed and approved the work. The design of the mechanisms, the functional forms and the default parameter values were proposed by a generative AI system (Claude, Anthropic; [MODEL VERSIONS TO BE CONFIRMED BY THE AUTHOR]), which also wrote the model code, the experiment and analysis scripts and the plotting scripts over several working sessions. No parameter value was estimated from data by the AI system or by the author; all defaults are listed in the ODD description. Drafts of the manuscript and the code were then reviewed in three rounds by a second AI system (ChatGPT, OpenAI; [MODEL VERSIONS TO BE CONFIRMED BY THE AUTHOR]) at the author's request. Those reviews led to the controls that the text marks as added after review and to corrections of the model description.

Every number in the paper is produced by deterministic scripts from fixed random seeds and can be regenerated from the archive without any AI system, so the prompts are not needed for reproduction. No generative model is active in any run reported here; the repository contains an optional language-model layer that is switched off. The figures are drawn by Matplotlib scripts from the stored outputs of the runs, and no generative model produced or altered an image.

## 4 Experimental design

Three experiments use one-person-one-vote democracy as the reference, with κ = 0 throughout, 200-year runs and 40 seeds per scenario (seeds 0–39); Table 2 summarises them. Their labels, E5 to E7, continue the numbering of Part I and of the code repository.

::: {custom-style="FloatLabel"}
Table 2: Experimental design
:::

| Experiment | What varies | Scenarios | Setting |
| --- | --- | --- | --- |
| E5 Vote weighting | equal, 1 + 5·(taxes paid / mean taxes), proportional to taxes paid, census; with and without credit-constrained schooling | 6 | baseline model |
| E6 Benefit-linked loyalty | loyalty λ ∈ {0, 1, 3} under equal votes; λ ∈ {0, 3} under tax-proportional votes; plus a crossed control of loyalty {0, 3} and electoral platform {off, on} | 9 (5 + 4 of the crossed control) | welfare instruments and credit constraint on |
| E7 Debt | no debt; debt; debt with λ = 3; the same with default without recession or bank loss, with a 1% deficit cap, and with tax-proportional votes; plus the crossed control | 8 (6 + 2 of the crossed control) | as E6, slow growth (maximum productivity growth 0.4% a year) |

::: {custom-style="FloatNote"}
Notes: All scenarios use κ = 0, 200-year runs and seeds 0–39. The crossed control was added after a review of the draft.
:::

Outcomes are means over the last 20 years of each run. Consumption statistics of a year are taken at the end of that year over the adults then alive, after the year's deaths and comings of age, using the consumption each of them had in the year's economy step. Output per head divides the year's output by the population at the end of the year. Intervals are 95% bootstrap confidence intervals over seeds (2,000 resamples). Differences between scenarios that share seeds are reported as paired contrasts: the mean over seeds of the within-seed difference, with a bootstrap interval that resamples seeds (20,000 resamples). Shared seeds pair the initial populations; they do not make later random draws identical across scenarios. Percentage effects in E5 and E6 are the exponential of the mean over seeds of the within-seed difference in log outcomes, minus one. This is not the ratio of the two means: for tax-proportional votes in E5 it gives +17.3% where the ratio of means gives +16.8%.

E7 uses a slow-growing economy because in the baseline, where output grows by more than 2% a year, debt stays at 15–20% of output and defaults are rare. Since economies recover after a default, E7 does not use the last 20 years. For each run we average the logarithm of yearly median consumption over years 21–200 (the mean of the logs, not the log of the mean); the reported effect is the exponential of the mean over seeds of the difference in that average between a scenario and the no-debt scenario, minus one. It is a relative change in the geometric mean of median consumption, with equal weight for every year and seed, and not a change in cumulative consumption. Its interval is a paired bootstrap: scenario and control are resampled with the same seed indices (20,000 resamples).

Two further sets of runs support the experiments. A sweep of eight values of λ (40 seeds each) traces the relation between loyalty and consumption. A grid of four rates of maximum productivity growth (30 seeds per cell) tests whether the cost of debt depends on growth; its design was fixed in a protocol committed to the code repository before running, which is a local, versioned plan and not a registration with an independent public registry. The crossed control of loyalty and electoral platform was added after a review of the draft and was not planned in advance.

## 5 Results

### 5.1 Vote weighting: less redistribution, more output, less trust

Weighting votes by taxes paid raises median consumption by 17% [12, 22] (paired contrast), while the top 1% wealth share stays between 5.6% and 6.3% in every electorate (Table 3, Figure 1). The weighted electorate chooses a smaller state, 22% of output against 31%, cuts the transfer share of the budget from 24% to 9% and raises the education share from 29% to 35%. Lower marginal rates raise effort. The costs are a fall in trust from 0.83 to 0.75 and a rise in relative poverty from 6.8% to 9.8%.

::: {custom-style="FloatLabel"}
Figure 1: Experiments E5 to E7
:::

[image: Figure 6]

::: {custom-style="FloatNote"}
Notes: 40 seeds per scenario, 95% bootstrap intervals. E5 and E6 show median consumption over the last 20 years; E7 shows the relative change in the geometric mean of median consumption over years 21–200 against the no-debt scenario, with paired intervals. Green bars are the crossed control that separates loyalty from the electoral platform.
:::

::: {custom-style="FloatLabel"}
Table 3: Vote weighting (E5)
:::

| Electorate | Median consumption | Top 1% share | Revenue / output | Transfer share | Trust |
| --- | --- | --- | --- | --- | --- |
| One person, one vote | 62.6 [60.3, 65.1] | 6.0% | 31% | 24% | 0.83 |
| Vote = 1 + 5 × (taxes paid / mean) | 71.6 [70.1, 73.0] | 5.8% | 23% | 9% | 0.76 |
| Proportional to taxes | 73.0 [71.4, 74.7] | 5.9% | 22% | 9% | 0.75 |
| Census (top half of taxpayers) | 72.6 [70.7, 74.5] | 5.6% | 21% | 9% | 0.74 |
| One vote, credit-constrained schooling | 63.0 [61.0, 65.0] | 6.3% | 31% | 23% | 0.83 |
| Proportional, credit-constrained schooling | 71.7 [69.7, 73.7] | 6.0% | 22% | 8% | 0.75 |

::: {custom-style="FloatNote"}
Notes: Means of the last 20 years over 40 seeds; 95% bootstrap intervals for median consumption, in model units.
:::

Making schooling depend on family income does not change the comparison, because the weighted electorate spends more on public education, not less. Unlike private money at κ = 2 in Part I, tax-weighted voting does not raise HHI or the top 1% share: it changes what voters choose, and leaves enforcement alone.

### 5.2 Benefit-linked loyalty: a cost at λ = 3

In E6 a positive λ switches on two things at once: the loyalty term in recipients' utility and the additional electoral platform on the ballot. Under equal votes this joint intervention lowers median consumption by 10.1% [6.4, 13.9] at λ = 3, and no clear effect is detected at λ = 1 (+0.9% [−2.9, +4.8]; paired contrasts over 40 seeds, Figure 1). A crossed control added after a review of the draft by a second AI system (same seeds; not preregistered) separates the two. The platform alone, with λ = 0, changes median consumption by −0.7% [−4.8, +3.5]. Loyalty at λ = 3 lowers it by 4.7% [0.9, 8.6] without the platform and by 9.5% [4.9, 13.9] with the platform on the ballot in both arms; the difference between those two estimates has an interval that includes zero. The loss therefore comes with loyalty and not with the extra platform alone. Median consumption is 70.0 [68.4, 71.7] with neither, 70.8 [68.5, 73.2] at λ = 1 and 63.1 [61.0, 65.1] at λ = 3. Under tax-proportional votes the joint intervention gives −2.3% [−6.4, +2.2] and loyalty with the menu held fixed −0.2% [−3.2, +2.9]: no cost is detected, which does not show that none exists.

The relation with loyalty is graded (joint intervention, 40 seeds each). Eight values of λ give 70.0, 70.7, 70.8, 68.4, 66.8, 64.3, 63.1 and 64.5 for λ = 0, 0.5, 1, 1.5, 2, 2.5, 3 and 4: no clear change is detected up to λ = 1, consumption declines from there to λ = 3, and the value at λ = 4 is close to that at λ = 3. The largest fall observed is at λ = 3. Every point of this sweep switches on loyalty and the electoral platform together; only λ = 3 has the crossed control, so the sweep does not by itself establish a threshold for loyalty alone.

The electoral platform itself wins about one election in fifty; loyalty acts by tilting every election towards whichever platform keeps benefits. Averaged over the 200 years and 40 seeds, with the platform on the ballot in both arms, λ = 3 against λ = 0 gives benefits of 4.1% of output against 2.3%, public revenue of 35% against 32%, a retirement age of 69.3 against 72.4, a working share of adults of 86.7% against 91.1%, and less of the budget for education (28% against 30%); the infrastructure share is 16% in both. At the end of the run productivity is 3% lower and output per head 8% lower. Working-age adults living on the inactivity benefit stay near 2% in both arms, so the fall in work is consistent with earlier retirement. These averages describe what differs between the two arms; they do not by themselves establish which difference causes the loss. In the last 20 years the working share is 93–94% in every arm.

### 5.3 Debt: the cost is the stock, and defaults are more frequent with loyalty

In a slow-growing economy, the option to borrow lowers the geometric mean of median consumption over years 21–200 by 4.8% [1.4, 8.3] with no loyalty at all (paired contrast; Table 4). Debt settles near 44% of output, displaces capital and absorbs revenue as interest.

::: {custom-style="FloatLabel"}
Table 4: Debt in a slow-growing economy (E7)
:::

| Scenario | Geometric mean of median consumption, years 21–200, vs no debt (paired) | Debt / output | Defaults per run | Consumption in the 5 years after a default vs the year before it |
| --- | --- | --- | --- | --- |
| Debt, no loyalty | −4.8% [−8.3, −1.4] | 0.44 | 0.10 | −4.8% (4 events) |
| Debt, λ = 3 | −7.2% [−10.0, −4.3] | 0.43 | 0.50 | −8.4% (20 events) |
| Debt, λ = 3, default without recession or bank loss | −6.7% [−9.5, −3.6] | 0.43 | 0.50 | −1.7% (20 events) |
| Debt, λ = 3, deficit cap 1% | −8.0% [−10.8, −5.1] | 0.72 | 0.00 | – |
| Debt, λ = 3, tax-proportional votes | +6.0% [+3.1, +9.2] | 0.35 | 0.15 | −14.8% (6 events) |

::: {custom-style="FloatNote"}
Notes: 40 seeds, 200 years. In the rows with λ = 3 the electoral platform is also on the ballot. The first column is a paired contrast with its 95% bootstrap interval.
:::

Defaults are more frequent with loyalty. With the platform on the ballot in both arms there are 20 events in 40 runs at λ = 3 against 3 at λ = 0, a paired difference of 0.43 defaults per run [0.28, 0.58]; the joint intervention gives 20 against 4 (0.40 [0.20, 0.60]). No run had more than one. In the five years after a default, median consumption is on average 8% lower than in the year before it (20 events). This is a before-and-after comparison within runs, not an estimate of the causal effect of defaulting. With the menu held fixed, loyalty at λ = 3 lowers consumption by 4.6% [1.7, 7.5] relative to debt alone, and by 5.4% [2.4, 8.4] without the platform. The joint intervention gives −2.5% [−5.6, +0.8], because the platform alone moves the estimate the other way (+2.2% [−1.6, +6.2]). All of these are relative changes against the comparator named, not percentage points. Removing the recession and the bank loss that follow a default, while keeping the write-off, the fall in trust, the ten years without deficits and the higher premium, changes consumption by +0.6% [−1.0, +2.1] relative to the scenario that has them, because defaults are rare. The 1% deficit cap removes defaults and does not help: without write-offs debt reaches 72% of output. In the baseline economy, where growth exceeds the interest rate, debt without loyalty stays at 15–20% of output and has no detectable cost; with λ = 3 a cost remains at every growth rate examined (growth grid, below).

The cost of debt depends on growth (growth grid, 30 seeds per cell; the design was fixed before running, the paired intervals were computed afterwards, in response to a review of the draft by a second AI system). With maximum productivity growth of 0.4% and 0.8% a year the option to borrow lowers consumption by 4.7% [0.6, 8.6] and 5.6% [1.0, 9.9]. At 1.2% and 2.0% the estimates are −1.2% [−4.2, +1.8] and −1.3% [−4.7, +2.0]. Debt with λ = 3 costs between 6.9% and 10.5% at every growth rate, with intervals that exclude zero; that figure includes the cost of loyalty itself.

## 6 Plausibility of the base model

Part I compares the base model with stylised facts. Its public-sector size (25–40% of output without money) and its parent–child rank persistence (0.30–0.49) fall within plausible ranges. Its wealth concentration is far too low: the top 10% hold 28–35% of wealth, against 59.5% in France and 70.7% in the United States (Chancel et al., 2022). No parameter was fitted to data. The conclusions below are therefore qualitative, and magnitudes in model units carry no empirical meaning.

## 7 Discussion

Within the model, changing who votes changes the size of the state, and the loyalty of benefit recipients has a cost that is established here at λ = 3. In the runs analysed neither moved the top 1% wealth share or market concentration appreciably.

**Who votes matters less than who enforces.** Tax-weighted voting shifts policy towards lower taxes and transfers and raises output in this model, which has no insurance or demand role for transfers. In E5 it did not concentrate wealth or markets. An electorate of taxpayers and an electorate of all adults both keep choosing strong antitrust; Part I shows, under equal votes only, that a captured regulator does not apply what voters choose; capture was not combined with weighted votes in either paper.

**The largest loss from benefit-linked loyalty is a fifth of the loss from capture, in the configurations studied.** Both concerns that motivate the paper appear in the model with the expected sign. In Part I, capture at κ = 2 halves median consumption; loyalty at λ = 3, the largest fall observed among the values tried, lowers it by 10% as a joint intervention and by 9% with the menu held fixed. The two dials have no common unit, so this does not mean that one mechanism costs five times more than the other at equal budget or at empirically equal intensity. A structural difference may explain the gap: benefits are paid from a budget that the working majority funds and votes on, so the electorate limits them; capture operates between elections, where no vote constrains it.

**Debt is governed by growth and interest.** Where growth exceeds the interest rate, the option to borrow has no detectable effect on consumption. Where it does not, the standing stock of debt is the main cost, and loyalty comes with more frequent defaults.

### 7.1 Limitations

- **Transfers have no demand or insurance role here.** There is no demand shortfall, no insurance value and, outside the credit-constraint scenarios, no credit constraint on education, so the usual channels by which redistribution supports output are missing. Indirect ones remain in the code (transfers feed saving, survival, fertility and schooling), and in the configurations run here less redistribution did not lower output. Models with demand or insurance mechanisms could reverse the sign of the electoral result.
- **No global sensitivity analysis.** The three experiments rest on reference values and on one-parameter sweeps of loyalty and growth. They are exploratory.
- **Only λ = 3 has a menu control.** The intermediate values of λ in the sweep switch on loyalty and the electoral platform together.
- **Loyalty is an assumed parameter.** The strength with which recipients reward the platforms that pay them is not measured, and the government is not a strategic agent: the electoral platform is fixed.
- **The electorate is young.** Most voters work and pay for benefits, so they vote a late retirement age. An ageing population could reverse the result on loyalty.
- **Debt is domestic.** There are no foreign creditors, no currency and no inflation.
- **Wealth concentration is under-reproduced** by the base model (Section 6), so the taxpayers who gain weight under tax-proportional votes are less concentrated than in real economies.
- **Closed economy with no monetary system, no private credit and no involuntary unemployment.**

## 8 Conclusion

In an artificial society with no private money in politics, weighting votes by taxes paid raised median consumption by 17% and left the top 1% wealth share close to 6%, in a model that gives transfers no insurance or demand role. Loyalty of benefit recipients at λ = 3 lowered median consumption by about 9% with the menu held fixed, came with earlier retirement and a lower working share, and, in the separate debt experiment under slow growth, loyalty lowered the geometric mean of median consumption by about 5% relative to debt without loyalty, with the menu held fixed and with more frequent defaults. Debt without loyalty had a detectable cost only where growth was slow. The concern that motivates the paper therefore appears in the model with the expected sign and a moderate size at the loyalty level for which it was isolated, λ = 3. Two extensions follow: a global sensitivity analysis of these experiments, and a government that chooses its electoral platform strategically.

## Acknowledgements

**Conflict of interest.** The author declares no conflict of interest.

**Funding.** This research received no funding.

**Data and code availability.** No external dataset is used: the population is synthetic and every number in the paper comes from the model's own runs. The model code is open-source. It is written in Python with NumPy as its only dependency; Matplotlib is used for figures. Code, the full ODD description, a reproducibility statement, the experiment scripts and the output of every individual run are available at [LINK TO BE INSERTED BEFORE SUBMISSION] and will be deposited in a public archive with a permanent identifier on acceptance. A 200-year run of 800 initial adults takes under one second on a laptop core.

**Use of generative AI.** The model code, the experiment and analysis scripts and the first draft of the text were produced with a generative AI system (Claude, Anthropic; [MODEL VERSIONS TO BE CONFIRMED BY THE AUTHOR]) under the direction of the author, and successive drafts were reviewed by a second AI system (ChatGPT, OpenAI; [MODEL VERSIONS TO BE CONFIRMED BY THE AUTHOR]) and corrected in response. Section 3.8 describes this use. The author has checked the content and is responsible for it. No independent human review has taken place before submission.

## References

Acemoglu, D., Naidu, S., Restrepo, P., & Robinson, J. A. (2013). Democracy, redistribution and inequality. NBER Working Paper 19746. https://www.nber.org/papers/w19746

Chancel, L., Piketty, T., Saez, E., & Zucman, G. (2022). *World Inequality Report 2022*. World Inequality Lab.

Grimm, V., Railsback, S. F., Vincenot, C. E., Berger, U., Gallagher, C., DeAngelis, D. L., Edmonds, B., Ge, J., Giske, J., Groeneveld, J., Johnston, A. S. A., Milles, A., Nabe-Nielsen, J., Polhill, J. G., Radchuk, V., Rohwäder, M.-S., Stillman, R. A., Thiele, J. C., & Ayllón, D. (2020). The ODD protocol for describing agent-based and other simulation models: A second update to improve clarity, replication, and structural realism. *Journal of Artificial Societies and Social Simulation*, 23(2), 7. https://doi.org/10.18564/jasss.4259

Koster, R., Balaguer, J., Tacchetti, A., Weinstein, A., Zhu, T., Hauser, O., Williams, D., Campbell-Gillingham, L., Thacker, P., Botvinick, M., & Summerfield, C. (2022). Human-centred mechanism design with Democratic AI. *Nature Human Behaviour*, 6(10), 1398–1407. https://doi.org/10.1038/s41562-022-01383-x

Li, J., & O'Donoghue, C. (2013). A survey of dynamic microsimulation models: Uses, model structure and methodology. *International Journal of Microsimulation*, 6(2), 3–55. https://doi.org/10.34196/ijm.00082

Lindert, P. H. (2004). *Growing Public: Social Spending and Economic Growth since the Eighteenth Century*. Cambridge University Press.

López Palma, M. (submitted). When Money Votes, Part I: regulatory capture, electoral money and voice in an agent-based democracy. Companion manuscript, submitted together with this one.

Richiardi, M. (2014). The missing link: AB models and dynamic microsimulation. In S. Leitner & F. Wall (Eds.), *Artificial Economics and Self Organization* (pp. 3–15). Springer. https://doi.org/10.1007/978-3-319-00912-4_1

Zheng, S., Trott, A., Srinivasa, S., Parkes, D. C., & Socher, R. (2022). The AI Economist: Taxation policy design via two-level deep multiagent reinforcement learning. *Science Advances*, 8(18), eabk2607. https://doi.org/10.1126/sciadv.abk2607
