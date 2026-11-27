::: {custom-style="IJMTitle"}
When Money Votes: private money, benefit-linked loyalty and public debt in an agent-based democracy
:::


::: {custom-style="IJMAuthor"}
Manuel López Palma
:::

::: {custom-style="IJMAffil"}
Department of Electronic Engineering, Universitat Politècnica de Catalunya (UPC), Terrassa, Spain. Corresponding author: manuel.lopez@upc.edu
:::

## Abstract

Two concerns about democracy involve money: that private money sways elections or captures the regulator, and that governments earn votes with public money through benefits and debt. A dynamic agent-based microsimulation of a synthetic population examines both. Individuals work, save, inherit and vote on taxes, spending, antitrust policy, benefits and the deficit; firms earn margins that rise with concentration. Private money, with weight κ, acts through agenda-setting, persuasion, regulatory capture and a loss of voice. In the baseline economy, raising κ to 2 halves median consumption and raises the top 1% wealth share from 6% to 35%; the loss appears after about a century and persists at least 100 years after money is removed. Against a control with the three channels off, capture alone lowers median consumption by 52%, while the electoral channels alone do not lower it; they do where markets concentrate without help and persuasion is two to three times stronger. Across 300 parameter points money lowers it in 87%. Three exploratory experiments without private money follow. Weighting votes by taxes paid raises median consumption by 17%, with lower trust, in a model that gives transfers no insurance or demand role. When benefit recipients reward platforms that maintain their benefits, median consumption falls by 9% at loyalty λ = 3 with the menu held fixed. In a slow-growing economy the option to borrow lowers consumption by about 5%, and loyalty raises defaults from 3 to 20 in 40 runs. No parameter is estimated from data; results are qualitative.

**Keywords:** agent-based microsimulation, regulatory capture, vote weighting, public debt

## 1 Introduction

Whether money distorts democratic outcomes is disputed empirically, and the dispute is hard to settle with observational data. Gilens and Page (2014) find that US policy follows the preferences of economic elites; Bashir (2015) shows that the evidence is weaker than it looks, in part because the preferences of the affluent and of the middle class usually coincide. A second difficulty is that “money in politics” names several mechanisms with different remedies: campaign finance rules address elections, while revolving-door and lobbying rules address enforcement.

A simulation cannot settle the empirical question. It can answer a conditional one that data cannot isolate: given a weight of money, which mechanism produces which outcome, how long does it take, and on which features of the economy does it depend?

We build an artificial society in which taxes, spending and antitrust policy are chosen by voters. A dial κ sets the weight of private money. It acts through three channels that can be switched off separately (agenda-setting, persuasion and regulatory capture) and through a fourth route that has no switch: the more money weighs, the less voice citizens below the top of the wealth distribution have, which lowers their trust and turnout. Existing models cover parts of this. Asset-exchange models produce oligarchy without a polity; reinforcement-learning planners optimise taxes without private influence; LLM-agent societies are too costly to replicate thousands of times. In the terms of the microsimulation literature, the model is a dynamic, closed, discrete-time microsimulation with behavioural responses (Li & O'Donoghue, 2013), built as an agent-based model, a family with which dynamic microsimulation shares its origins (Richiardi, 2014). It follows individuals year by year through work, saving, taxes and benefits, schooling, fertility, death and inheritance, and makes the tax and spending rules themselves the outcome of their votes. Unlike most models in that literature, its population is synthetic and no parameter is estimated from microdata: it is a tool for comparing mechanisms and not for costing a policy in a particular country.

A second, older concern runs the other way: that under universal suffrage governments buy votes with public money, through benefits and debt, and that this erodes work and growth. The historical record links franchise extension to more social spending and public schooling (Acemoglu et al., 2013; Lindert, 2004), but causal evidence is harder to establish. The same model, with the weight of private money set to zero, answers three conditional questions about it: what happens to the median citizen when the electorate is weighted towards taxpayers, when benefit recipients vote for whoever keeps their benefits, and when the state may borrow. Because the rules are the same, the answers can be set beside the effect of private money, with the caveat that the two dials have no common unit. The two halves of the paper do not carry the same weight of evidence: the experiments on private money (E1 to E4) come with a global sensitivity analysis and robustness checks, while those on public money (E5 to E7) are exploratory.

The paper makes seven contributions, four on private money and three on public money and the electorate:

1. A model with an endogenous policy vector, firm concentration, three switchable channels of private money and a voice route, described with the ODD protocol and released as open code.
2. A decomposition by ablation, against a control that keeps κ and switches the three channels off, showing that in the baseline economy capture accounts for the loss of median consumption and the electoral channels for the loss of congruence and redistribution.
3. Evidence of a century-long delay and of partial irreversibility.
4. A global sensitivity analysis that states where the effect of money holds and where it fails.
5. A comparison of four electorates (equal votes, two tax-weighted rules and a census rule) with endogenous taxes and spending.
6. A test of benefit-linked electoral loyalty with a crossed control that separates the loyalty of recipients from the presence of an additional electoral platform on the ballot.
7. A test of votable public debt, with defaults, under four rates of productivity growth.

## 2 Related work

Several strands of work meet in this paper. None of the models reviewed below joins electoral money, regulatory capture and market structure, or varies who votes.

**Agent-based models of wealth concentration.** In asset-exchange models, fair random trades are enough to concentrate wealth. Without redistribution the yard-sale model ends with one agent holding everything, and oligarchy appears as a phase transition (Boghosian et al., 2017). These models have no polity: redistribution is a fixed parameter, not a choice that the wealthy can influence. OLIGO (Wright & Sengupta, 2015) simulates spatial elections in which oligarchs' campaign donations influence the outcome. It has no production, market structure or regulatory enforcement, which are the parts added here. HANDY (Motesharrei et al., 2014) links elite extraction to collapse with four aggregate equations and no individual heterogeneity.

**Learning policy makers.** The AI Economist (Zheng et al., 2022) trains a planner and workers by two-level reinforcement learning to find tax schedules. Democratic AI (Koster et al., 2022) designs a redistribution mechanism that wins majority votes among human players. Both treat the policy maker as a benevolent or majority-seeking optimiser. Neither lets private money alter who sets the policy.

**Societies of language-model agents.** EconAgent (Li et al., 2024), the LLM Economist (Karten et al., 2025), AgentSociety (Piao et al., 2025) and Project Sid (Altera.AL et al., 2024) replace behavioural rules with LLM calls. They gain behavioural richness and lose the cheap replication that a global sensitivity analysis needs. GovSim (Piatti et al., 2024) shows that most LLM agents deplete a commons. Our model uses rules for all results. The code includes an optional LLM layer that can propose platforms and shift voters' utilities; it is switched off in every experiment reported here.

**Empirical motivation.** Gilens and Page (2014) report that economic elites and business groups have substantial influence on US policy outcomes while average citizens have little. Bashir (2015) disputes the strength of that evidence. We do not take a side on the empirical question. The model asks a conditional one: if money has a given weight, through which channel does it change long-run outcomes, and under which economic conditions?

**Franchise and public spending.** The historical record links the extension of the franchise to more social spending and public schooling (Acemoglu et al., 2013; Lindert, 2004). Agent-based models of taxation and redistribution usually take the electorate as given. The learning planners reviewed above do not vary who votes or let recipients reward the platform that pays them.

**Benefits and votes.** The mechanism studied here is not clientelism in the strict sense, in which a benefit is delivered to an individual on condition of her vote. It is a reduced form in which recipients of universal benefits reward any platform that maintains or raises them. We use the term benefit-linked electoral loyalty.

## 3 The model

The description follows the ODD protocol (Grimm et al., 2020). This section is the summary ODD; the full version and the code go in the supplementary archive.

### 3.1 Purpose and patterns

The purpose is to explain, not to predict: to identify through which channel a given weight of private money in elections changes long-run median consumption and concentration, and under which economic conditions it does so. A second purpose, pursued with κ = 0, is to identify how the composition of the electorate, the loyalty of benefit recipients and the option to borrow change long-run median consumption in a society that chooses its own taxes and spending. We judge the model by three patterns: (i) a right-skewed wealth distribution with a top 1% share far above 1%; (ii) persistence of rank between parents and children; (iii) a public sector of 20–45% of output chosen endogenously by voters.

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

### 3.6 Submodels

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

**Money.** With money weight κ, three channels operate, each with a switch:

- *Agenda.* Citizens in the top wealth decile donate 1% of wealth to their preferred platform; all citizens give a small flat amount (0.2% of median wealth). Only the best-funded ⌈13/(1 + 2κ)⌉ platforms (at least two) reach the ballot.
- *Persuasion.* A voter's utility for a platform rises by 0.35·κ·(1 − education)·(platform money / largest platform money).
- *Capture.* Between elections, capture = 1 − exp(−8κm). It weakens antitrust, raises entry barriers, raises evasion by the wealthy and adds up to 10 points to the share of revenue diverted.

Each channel has an on/off switch, which the decomposition experiment uses.

**Voice: a fourth route without a switch.** In a democracy each citizen's voice is (her vote weight relative to the mean, capped at 1) × (1/(1 + κ) + κ/(1 + κ)·r⁴), where r is her wealth rank. Under equal votes voice is 1 for everyone at κ = 0; at κ = 2 it is close to one third for most citizens and close to 1 only at the top. Voice enters the trust signal with weight 0.25, and trust enters turnout and unrest. This route stays active when the three switches are off, so the decomposition uses a control that keeps it (Section 5.2).

**Election.** Turnout probability is 0.35 + 0.40·education + 0.25·trust. The two platforms with most first preferences go to a run-off.

**Demography and inheritance.** Adults aged 22–40 have children with a probability that rises with consumption relative to subsistence and falls with education. Education at 18 is 0.10 + 0.55·(public education index) + 0.40·(parent's wealth rank)·(1 − 0.6·public education index) plus normal noise (σ = 0.10), clipped to the range 0–1. Estates pass to children after inheritance tax; without children, to siblings; without family, to a randomly chosen adult. Wealth and resource rights are split equally among the heirs; all the firms of the deceased go to the first heir.

**Legitimacy.** Trust moves towards a signal that rises with consumption, relative position, voice and growth, and falls with corruption. Revolutions are possible but did not occur in any run reported here.

### 3.7 Extensions used in experiments E5 to E7

Four switches extend the base model. They are off in experiments E1 to E4 and used, with κ = 0, in E5 to E7. With κ = 0 the agenda, persuasion and capture channels are inactive, regulatory capture is zero and every citizen's voice is 1 under equal votes.

**Vote weighting.** A citizen's vote weighs 1 (equal), 1 + f·(direct taxes paid / mean), the taxes paid alone (proportional), or 1 for the top half of taxpayers and 0 for the rest (census). Under weighted votes a citizen's voice is her vote weight relative to the mean, capped at 1.

**Credit-constrained schooling.** The private component of education at 18 depends on the household's net income, transfers included, relative to a cost of 1.5 median incomes. Public education spending reduces the weight of that component.

**Welfare instruments.** Three instruments join the policy vector: the retirement age (55–75), a pension and an inactivity benefit, both in multiples of the median net wage. Benefits are paid before the rest of the budget is allocated; if they exceed 80% of the budget they are scaled down proportionally. Each individual has an attachment to work a, uniform on [0, 1], and works while the net wage exceeds benefit / (1 + a). Working voters count half the pension they expect, weighted by the cube of their proximity to retirement.

**Benefit-linked electoral loyalty.** With loyalty λ > 0, the utility that a person who receives a benefit today assigns to a platform rises by 0.3·λ·c, where c is ln((benefit offered + c₀) / (benefit received + c₀)) clipped to [−1, 1] before the multiplication, and c₀ is 5% of subsistence consumption: recipients reward any platform that maintains or raises their benefits. A second element is an *electoral* platform added to the ballot: +0.10 on pension and benefit, one year less of retirement age and 30% more transfers, paid by halving infrastructure and cutting education by 40%, or, when debt is allowed, by three more points of deficit. In experiments E6 and E7 a positive λ switches on both the loyalty term and this platform; a crossed control separates them (Section 5.7). This is a reduced form. It is not clientelism in the strict sense of a benefit delivered to an individual on condition of her vote: benefits are universal within their category, and no party observes or enforces votes.

**Public debt.** Voters also choose a deficit d of 0–8% of output, subject to an optional legal cap. It is a total deficit, interest included: outside defaults, debt rises by d·Y each year, and spending equals revenue minus diverted revenue minus interest, floored at zero, plus d·Y. When that floor does not bind, the primary deficit is d·Y minus interest. Debt is held by residents and displaces productive capital one for one, up to 70% of private wealth. The interest rate is 2% plus 5 points per unit of debt-to-output above 0.6, plus a reputation premium. Default occurs when debt exceeds 150% of output or interest exceeds 40% of revenue: 60% of the debt is written off at the expense of wealth holders, output falls by 10% the next year (decaying by 25% a year), all savers lose a further 10% of wealth, trust falls by a fifth, deficits are barred for 10 years and the premium rises by 2 points. Voters discount the future cost of debt by their education.

### 3.8 Use of generative AI in the research process

The journal asks that any use of generative AI in research design, coding or analysis be described with the methods. The author set the research questions and directed and approved the work. The design of the mechanisms, the functional forms and the default parameter values were proposed by a generative AI system (Claude Fable 5.2, Anthropic, used through Claude Code), which also wrote the model code, the experiment and analysis scripts and the plotting scripts over several working sessions. No parameter value was estimated from data by the AI system or by the author; all defaults are listed in the ODD description. Drafts of the manuscript and the code were then reviewed in three rounds by a second AI system (ChatGPT, OpenAI; model GPT-6 Astra Pro) at the author's request. Those reviews led to the controls that the text marks as added after review and to corrections of the model description.

Every number in the paper is produced by deterministic scripts from fixed random seeds and can be regenerated from the archive without any AI system, so the prompts are not needed for reproduction. No generative model is active in any run reported here; the repository contains an optional language-model layer that is switched off. The figures are drawn by Matplotlib scripts from the stored outputs of the runs, and no generative model produced or altered an image.

## 4 Experimental design

Seven experiments are reported; Table 2 summarises them. E1 to E4 isolate the size, the channel, the persistence and the robustness of the effect of private money. All four use one-person-one-vote democracy; only κ, the channel switches or the economic parameters change. E5 to E7 set κ = 0 and vary the electorate, the loyalty of benefit recipients and the option to borrow, with one-person-one-vote democracy as the reference, 200-year runs and 40 seeds per scenario (seeds 0–39).

::: {custom-style="FloatLabel"}
Table 2: Experimental design
:::

| Experiment | What varies | Runs | Horizon and setting |
| --- | --- | --- | --- |
| E1 Dial | κ ∈ {0, 0.25, 0.5, 1, 1.5, 2, 3, 4} | 8 × 40 seeds | 200 years |
| E2 Channels | at κ = 2: no channel (voice route only), each channel alone, the two electoral channels together, all three; plus κ = 0 | 7 × 40 seeds | 200 years |
| E3 Reversibility | κ switched from 0 to 2 at year 100; from 2 to 0 at year 100 or 200; two constant controls | 5 × 30 seeds | 300 years |
| E4 Global sensitivity | 12 economic and population parameters, Latin hypercube, each point at κ = 0 and κ = 2 | 300 points × 2 × 10 seeds (originally 2) | 200 years |
| E5 Vote weighting | equal, 1 + 5·(taxes paid / mean taxes), proportional to taxes paid, census; with and without credit-constrained schooling | 6 × 40 seeds | 200 years; baseline model |
| E6 Benefit-linked loyalty | loyalty λ ∈ {0, 1, 3} under equal votes; λ ∈ {0, 3} under tax-proportional votes; plus a crossed control of loyalty {0, 3} and electoral platform {off, on} | 9 × 40 seeds (5 + 4 of the crossed control) | 200 years; welfare instruments and credit constraint on |
| E7 Debt | no debt; debt; debt with λ = 3; the same with default without recession or bank loss, with a 1% deficit cap, and with tax-proportional votes; plus the crossed control | 8 × 40 seeds (6 + 2 of the crossed control) | 200 years; as E6, slow growth (maximum productivity growth 0.4% a year) |

::: {custom-style="FloatNote"}
Notes: Seeds are shared across the scenarios of an experiment. E4 samples the parameter ranges listed below the table. E5 to E7 use κ = 0 and seeds 0–39; their crossed control was added after a review of the draft.
:::

Outcomes are means over the last 20 years of each run. Consumption statistics of a year are taken at the end of that year over the adults then alive, after the year's deaths and comings of age, using the consumption each of them had in the year's economy step. Output per head divides the year's output by the population at the end of the year. Intervals are 95% bootstrap confidence intervals over seeds (2,000 resamples). Differences between scenarios that share seeds are reported as paired contrasts: the mean over seeds of the within-seed difference, with a bootstrap interval that resamples seeds (20,000 resamples). Shared seeds pair the initial populations; they do not make later random draws identical across scenarios. In E4 the quantity of interest is the paired effect of money at each sampled point: the log ratio of median consumption at κ = 2 over κ = 0, and the differences in top 1% share and HHI. We report partial rank correlation coefficients (PRCC) between each parameter and that effect.

The twelve parameters and ranges of E4 are: labour elasticity [0.1, 0.6]; wealth return advantage [0, 0.15]; returns to scale ψ [0, 2]; demand elasticity ε [1.2, 4]; baseline entry e₀ [0.5, 4]; maximum evasion [0.2, 0.8]; insecurity loss [0.05, 0.35]; maximum productivity growth [0.01, 0.03]; mean altruism [0.05, 0.45]; skill dispersion [0.3, 0.8]; skill heritability [0.1, 0.7]; initial education [0.2, 0.7].

Percentage effects in E5 and E6 are the exponential of the mean over seeds of the within-seed difference in log outcomes, minus one. This is not the ratio of the two means: for tax-proportional votes in E5 it gives +17.3% where the ratio of means gives +16.8%.

E7 uses a slow-growing economy because in the baseline, where output grows by more than 2% a year, debt stays at 15–20% of output and defaults are rare. Since economies recover after a default, E7 does not use the last 20 years. For each run we average the logarithm of yearly median consumption over years 21–200 (the mean of the logs, not the log of the mean); the reported effect is the exponential of the mean over seeds of the difference in that average between a scenario and the no-debt scenario, minus one. It is a relative change in the geometric mean of median consumption, with equal weight for every year and seed, and not a change in cumulative consumption. Its interval is a paired bootstrap: scenario and control are resampled with the same seed indices (20,000 resamples).

Two further sets of runs support experiments E6 and E7. A sweep of eight values of λ (40 seeds each) traces the relation between loyalty and consumption. A grid of four rates of maximum productivity growth (30 seeds per cell) tests whether the cost of debt depends on growth; its design was fixed in a protocol committed to the code repository before running, which is a local, versioned plan and not a registration with an independent public registry. The crossed control of loyalty and electoral platform was added after a review of the draft and was not planned in advance.

## 5 Results

### 5.1 The dial: a threshold near κ = 1

Median consumption is flat up to κ = 0.5 and falls by half at κ = 2. It is 62.6 [60.2, 65.1] at κ = 0, 61.3 [58.8, 63.6] at κ = 0.5, 47.8 [44.7, 50.9] at κ = 1, 31.2 [28.1, 34.6] at κ = 2 and 23.2 [20.0, 27.1] at κ = 4 (model units; Figure 1).

Concentration rises over the same range. The top 1% wealth share goes from 6.0% to 35.2% at κ = 2 and 46.7% at κ = 4. HHI goes from 0.05 to 0.65 and 0.78. Congruence, the share of elections won by the platform that would win without money, falls from 1 to 0.48 and 0.23. Mean trust falls from 0.83 to 0.58. The fall is smaller for mean consumption than for the median, because consumption inequality rises: mean consumption goes from 69.1 [66.5, 71.7] at κ = 0 to 46.2 [42.3, 50.5] at κ = 2, a fall of 33% against 50% for the median, and the Gini coefficient of consumption goes from 0.25 to 0.43. Mean log consumption relative to subsistence, the welfare measure the code records, falls from 4.85 [4.82, 4.89] to 4.12 [4.01, 4.22]. The paper reports the median throughout; where it says welfare, it means this consumption measure within the model and nothing broader.

::: {custom-style="FloatLabel"}
Figure 1: Outcomes by money weight κ
:::

[image: Figure 1]

::: {custom-style="FloatNote"}
Notes: Mean of the last 20 years over 40 seeds, with 95% bootstrap intervals. Median consumption is in model units.
:::

The damage is late. At year 100 the ratio of median consumption at κ = 2 to κ = 0 is 1.00; at year 150 it is 0.68 and at year 200 it is 0.47 (Figure 2). No revolution occurred in a check of 40 runs across κ ∈ {0, 1, 2, 4}.

::: {custom-style="FloatLabel"}
Figure 2: Trajectories by money weight κ
:::

[image: Figure 2]

::: {custom-style="FloatNote"}
Notes: Mean trajectories over 40 seeds for each κ. Darker lines are higher κ.
:::

### 5.2 Channels: in the baseline economy, capture does the damage

The decomposition compares seven configurations with the same 40 seeds (Table 3, Figure 3). Because the voice route has no switch, the control for the three channels is κ = 2 with all of them off, not κ = 0.

::: {custom-style="FloatLabel"}
Table 3: Channel decomposition at κ = 2
:::

| Configuration at κ = 2 | Median consumption | Top 1% share | HHI | Congruence | Trust |
| --- | --- | --- | --- | --- | --- |
| No money (κ = 0) | 62.6 [60.3, 65.0] | 6.0% | 0.05 | 1.00 | 0.83 |
| Voice route only (three switches off) | 63.1 [61.0, 65.1] | 5.9% | 0.06 | 1.00 | 0.71 |
| Agenda only | 63.7 [61.5, 65.9] | 6.6% | 0.06 | 0.90 | 0.71 |
| Persuasion only | 66.3 [63.7, 68.8] | 6.8% | 0.04 | 0.60 | 0.71 |
| Agenda + persuasion | 66.7 [64.3, 69.2] | 6.9% | 0.04 | 0.58 | 0.71 |
| Capture only | 30.5 [27.7, 33.3] | 31.3% | 0.68 | 1.00 | 0.60 |
| All three | 31.2 [28.2, 34.5] | 35.2% | 0.65 | 0.48 | 0.61 |

::: {custom-style="FloatNote"}
Notes: Means of the last 20 years over 40 seeds; 95% bootstrap intervals for median consumption, in model units. The first row is the economy without money (κ = 0).
:::

::: {custom-style="FloatLabel"}
Figure 3: Channel decomposition at κ = 2
:::

[image: Figure 3]

::: {custom-style="FloatNote"}
Notes: Means of the last 20 years over 40 seeds, with 95% bootstrap intervals. Same runs as Table 3.
:::

The voice route alone lowers trust, and no change in median consumption is detected. With the three switches off, trust falls from 0.83 to 0.71 and the transfer share of the budget from 24% to 20%, and median consumption differs from the no-money economy by +0.5 [−1.8, +2.7] (paired contrast over 40 seeds). Against that control, capture alone lowers median consumption by 32.6 [29.2, 35.8], and the two electoral channels together raise it by 3.7 [0.4, 6.9], because the winning platforms tax and transfer less. The direct contrast between capture alone and the electoral channels alone is −36.2 [−40.0, −32.3]. Capture alone and all three channels differ by 0.7 [−4.3, +5.7]; that interval is too wide to call the two equivalent.

With only the electoral channels, money changes who wins four elections in ten, and the wealth Gini rises from 0.44 to 0.49. With only capture, every election is won by the majority's platform and voters keep choosing strong antitrust, 0.84 on average, while capture reaches 0.98: the regulator does not apply what voters choose. With all three channels voters choose 0.73 and capture reaches 0.96.

The mechanism is a feedback loop. Capture rises with the monopoly margin; capture weakens antitrust and raises entry barriers; concentration and the margin rise further. The loop explains the threshold in κ and the long delay.

### 5.3 Reversibility: concentration reverses, lost growth does not

Removing money restores competition within decades but leaves a level loss that is still there 100 years later, at the end of the run (Figure 4). After a reform at year 200, HHI falls from 0.71 to 0.09 by year 250, and the top 1% share from 35% to 9%. Median consumption then grows at the control rate but from a lower base: over years 281–300 it is 480 [443, 520] against 720 [690, 750] in the control, a ratio of 0.67.

::: {custom-style="FloatLabel"}
Figure 4: Reversibility of the effect of money
:::

[image: Figure 4]

::: {custom-style="FloatNote"}
Notes: Mean trajectories over 30 seeds. Dotted lines mark the switches at years 100 and 200.
:::

A reform at year 100, before concentration has built up, leaves no measurable loss (748 [707, 787]). When money enters a clean system at year 100, HHI needs about 50 years to reach 0.28 and 100 years to reach 0.63.

### 5.4 Global sensitivity: the result holds where markets tend to concentrate

Across 300 sampled parameter points with 10 seeds each (6,000 runs), money lowers median consumption in 87% of the points (261 of 300; resampling the sampled points gives 83–90%, an approximation conditional on this design and not a population interval) and by more than 10% in 79%. The median consumption ratio is 0.51 (10th–90th percentile: 0.24–1.02). Money raises median consumption by more than 10% in 3% of the points. The top 1% share rises in every point and HHI in 94%. Resampling seed pairs within each point, the 95% interval of the log ratio of mean consumption lies below zero in 241 points (80%), above zero in 17 (6%) and includes zero in 42 (14%). This classification is exploratory: 10 seeds per point and no adjustment for 300 comparisons. E4 varies κ with every route active, so it estimates the total effect of κ in this implementation, voice included, and not the effect of capture alone.

The original design used 2 seeds per point. It gave the same picture: 87% of points with a loss, a median ratio of 0.51, and 6% of points with a gain above 10%, about half of which were seed noise.

Two parameters govern the size of the effect (Figures 5 and 6). Returns to scale ψ has a PRCC of −0.77 [−0.82, −0.71] with the consumption effect, and demand elasticity ε has +0.63 [0.56, 0.70]. Maximum productivity growth follows at −0.30 [−0.42, −0.19] and baseline entry at +0.21 [0.09, 0.32]; the other eight parameters are below 0.11 in absolute value. The rank correlation between the change in HHI and the consumption effect across points is −0.92.

The effect of money is small where firms have no size advantage. In the lowest third of ψ the median ratio is 0.91–0.97 whatever the demand elasticity, and money lowers consumption in 62% of those points; in the other two thirds it does so in 99–100%. Within the upper two thirds, elastic demand halves the loss: the median ratio goes from 0.21–0.31 in the lowest third of ε to 0.59–0.66 in the highest. Easy entry helps only when ψ is low. The 16% of points without a loss above 5% (a ratio of 0.95 or more, gains included) have a median ψ of 0.19, against 1.16 for the rest, and a median change in HHI of zero, against 0.67: where there is no concentration to protect, no loss above 5% is observed.

A variance-based analysis was run as a pre-registered check: a Saltelli design with 64 base points (896 parameter points, 2 seeds, 3,584 runs). It does not support quantitative statements. First-order indices sum to 1.76 and total-order indices to 2.90, and the intervals are wide. A first-order sum above one is not possible for converged estimates with independent inputs; a total-order sum above one is, because interactions are counted in several indices, so the 2.90 is not by itself a sign of non-convergence. The two largest total-order point estimates are returns to scale (0.74, bootstrap 95% interval 0.48–1.09) and demand elasticity (0.51, 0.31–0.75), the same two parameters that lead the PRCC; their intervals overlap, so their order is not established. The other ten lie between 0.12 and 0.24. We treat the Sobol analysis as inconclusive and rest the interpretation on the PRCC.

::: {custom-style="FloatLabel"}
Figure 5: Global sensitivity, original design with 2 seeds per point
:::

[image: Figure 5]

::: {custom-style="FloatNote"}
Notes: 300 Latin hypercube points. Left: partial rank correlation of each parameter with the log consumption ratio (κ = 2 over κ = 0). Centre and right: the ratio against the two leading parameters.
:::

::: {custom-style="FloatLabel"}
Figure 6: Global sensitivity, extended design with 10 seeds per point
:::

[image: Figure 5b]

::: {custom-style="FloatNote"}
Notes: 6,000 runs. Left: PRCC with 95% bootstrap intervals over points. Centre: distribution of the consumption ratio κ = 2 over κ = 0. Right: the ratio by returns to scale and demand elasticity.
:::

### 5.5 Robustness of the channel result

The ranking of the channels survives changes in the capture function and in the political constants, but the claim that electoral money is harmless does not survive in an economy that concentrates on its own. The designs and reading criteria of R1–R3, R6 and R7 were fixed in a protocol committed to the code repository before running. That is a local, versioned plan and not a registration with an independent public registry; the text says preregistered in that sense only. R1b was added after seeing R1 and is exploratory, as is the population check R5. R6 is the preregistered replication of R1b.

**R1. Reinforced electoral channels** (κ = 2, capture off, 40 seeds). We add a platform that removes antitrust without any other change, let firm owners donate 10% of their monopoly profit, triple the strength of persuasion and double the severity of agenda-setting. Table 4 gives the outcomes.

::: {custom-style="FloatLabel"}
Table 4: Reinforced electoral channels in the baseline economy (R1)
:::

| Electoral channels only | Median consumption | Antitrust chosen by voters | HHI |
| --- | --- | --- | --- |
| No money (κ = 0) | 62.6 [60.2, 65.1] | 0.91 | 0.05 |
| Original | 66.7 [64.3, 69.1] | 0.98 | 0.04 |
| + deregulation platform | 69.3 [67.1, 71.5] | 0.98 | 0.04 |
| + donations from profits | 65.5 [63.1, 68.1] | 0.96 | 0.05 |
| + both | 67.8 [65.6, 70.1] | 0.97 | 0.04 |
| + both, persuasion × 3 | 66.1 [63.3, 68.5] | 0.95 | 0.05 |
| + both, persuasion × 3, agenda × 2 | 67.3 [64.1, 70.2] | 0.96 | 0.05 |

::: {custom-style="FloatNote"}
Notes: κ = 2 with capture off, 40 seeds; means of the last 20 years with 95% bootstrap intervals for median consumption.
:::

In the baseline economy no reinforcement lowers consumption or the antitrust strength voters choose. The reason is that without capture concentration stays low (HHI of 0.04–0.05) and rents are small: profit-based donations amount to about 0.25% of output, less than wealth-based ones. When capture is on, the reinforced electoral channels do bite: voters' antitrust choice falls to 0.51 and median consumption to 25.9 [23.7, 28.3], against 31.2 [28.2, 34.5] with the original channels.

**R1b. An economy that concentrates on its own** (returns to scale ψ = 2, 40 seeds; exploratory). Here HHI reaches 0.15 without money and median consumption is 50.1 [48.0, 52.5]. Reinforced electoral channels with the original persuasion leave it at 56.4 [53.2, 59.2]. With persuasion tripled, voters' antitrust choice falls to 0.33, HHI rises to 0.52, the top 1% share to 39% and median consumption falls to 27.0 [21.3, 33.6], with no capture at all. Capture alone is still worse: 11.4 [10.6, 12.2], with HHI at 0.98.

**R6. Preregistered replication of R1b** (new seeds 100–129, 30 per cell). The design was fixed before running: ψ ∈ {0.5, 1, 1.5, 2} and, for each, no money, capture only, and reinforced electoral channels with persuasion at 1, 2 and 3 times the original strength. Table 5 gives median consumption in each cell.

::: {custom-style="FloatLabel"}
Table 5: Median consumption by returns to scale and strength of the electoral channels (R6)
:::

| Scenario | ψ = 0.5 | ψ = 1.0 | ψ = 1.5 | ψ = 2.0 |
|---|---|---|---|---|
| No money (κ = 0) | 60.7 [58.6, 62.7] | 56.0 [53.2, 59.0] | 51.1 [48.5, 53.8] | 54.7 [52.1, 57.4] |
| Electoral, persuasion × 1 | 67.7 [65.6, 69.6] | 62.0 [59.4, 64.6] | 57.5 [53.2, 61.5] | 53.3 [49.2, 57.3] |
| Electoral, persuasion × 2 | 65.6 [62.5, 68.4] | 55.2 [49.3, 60.7] | 41.9 [36.4, 47.9] | 30.4 [27.6, 33.5] |
| Electoral, persuasion × 3 | 66.4 [63.4, 69.3] | 45.1 [37.9, 52.4] | 36.2 [29.9, 42.8] | 21.6 [17.7, 26.6] |
| Capture only | 31.1 [26.5, 35.6] | 15.2 [14.1, 16.5] | 12.7 [11.2, 15.0] | 11.3 [10.5, 12.0] |

::: {custom-style="FloatNote"}
Notes: 30 seeds per cell (seeds 100–129); means of the last 20 years with 95% bootstrap intervals.
:::

The hypothesis fixed before running is confirmed: at ψ = 2 and triple persuasion the interval lies entirely below the no-money interval. A control added afterwards, in response to a review of the draft by a second AI system (same seeds; not preregistered) keeps κ = 2 and the deregulation platform with the three channels off. The voice route alone changes median consumption by between +0.6 and +2.0 at every ψ, with intervals that include zero; adding the deregulation platform to that control moves it by +1.9 [−1.1, +5.1], −3.8 [−7.2, −0.5], +2.7 [−1.5, +6.8] and −5.8 [−9.7, −2.0] at ψ = 0.5, 1, 1.5 and 2. Against that control, paired, the reinforced electoral channels lower median consumption by 19.2 [14.9, 23.3] and 28.0 [22.8, 32.5] at ψ = 2 with double and triple persuasion, by 13.9 [6.6, 21.0] and 19.6 [12.1, 26.8] at ψ = 1.5, and by 7.9 [0.3, 15.9] at ψ = 1 with triple persuasion. With the original persuasion strength they lower it at no value of ψ. In the harmful cells the antitrust strength chosen by voters falls to between 0.16 and 0.59 and the top 1% share rises to between 25% and 44%. Capture alone is worse than the electoral channels in all twelve cells; the smallest paired difference is −10.3 [−15.6, −6.2], at ψ = 2 with triple persuasion.

**R2. Functional form of capture** (all channels, 20 seeds). Four forms that are zero at the origin, bounded and equal to 0.5 at the same point give similar outcomes at κ = 2: 27.7 [24.4, 31.2] exponential, 28.6 [24.1, 33.6] capped linear, 31.0 [27.8, 34.6] normalised logistic, 28.0 [24.8, 31.4] power-exponential. The form moves the threshold: at κ = 1 median consumption is 49.7, 47.4, 60.0 and 52.4 respectively. With capture alone the four forms give 33.8, 26.8, 32.4 and 27.9. The paired difference between capture alone and all channels is +6.2 [0.2, 12.1] for the exponential form and has an interval that includes zero for the other three, so these 20 seeds do not show that capture alone reproduces the whole loss under every form.

**R3. Political constants** (one at a time, κ = 2, 20 seeds). Halving or doubling persuasion strength, the donation rate and agenda severity leaves the electoral-only outcome between 63.5 and 68.5 and the capture-only outcome at 33.8. The capture intensity matters: at half the reference value the loss is partial, 52.9 [48.2, 57.9] with all channels; at double, 27.7 [23.0, 32.8].

**R5. Population size** (16 seeds). With 3,000 initial adults in place of 800 and the same 40 initial firms, median consumption is 64.4 [62.1, 67.0] without money, 64.8 [61.3, 69.1] with the electoral channels only, 34.5 [29.2, 40.4] with capture only and 30.5 [25.5, 35.8] with all three. The corresponding values with 800 adults and the same seeds are 62.7, 64.9, 33.1 and 26.6. The order of the four scenarios is the same at both sizes. Sixteen seeds do not establish independence of size in general, and R1b was not repeated at the larger size.

**R7. Horizon** (30 seeds, 300 years; preregistered). The order of the channels is the same at every horizon at which they differ. At year 100 the four scenarios are indistinguishable (5.0–5.8). At year 300 median consumption is 720 [692, 749] without money, 759 [727, 789] with the electoral channels only, 208 [179, 241] with capture only and 165 [147, 186] with all three. Paired, the electoral channels differ from no money by +38 [−8, +81], and all three from capture alone by −43 [−81, −8].

Taken together: in every configuration examined, the runs with capture lose far more median consumption than the runs with electoral money alone. Electoral money does not lower it in the baseline economy, and does where markets concentrate without help and persuasion is two to three times the reference strength. These are ablation contrasts, conditional on the other routes; they are not shares of a total that add up.

### 5.6 Vote weighting: less redistribution, more output, less trust

The remaining three sections set the weight of private money to zero and turn to public money and the electorate. They are exploratory: they rest on reference values and one-parameter sweeps, with no global sensitivity analysis.

Weighting votes by taxes paid raises median consumption by 17% [12, 22] (paired contrast), while the top 1% wealth share stays between 5.6% and 6.3% in every electorate (Table 6, Figure 7). The weighted electorate chooses a smaller state, 22% of output against 31%, cuts the transfer share of the budget from 24% to 9% and raises the education share from 29% to 35%. Lower marginal rates raise effort. The costs are a fall in trust from 0.83 to 0.75 and a rise in relative poverty from 6.8% to 9.8%.

::: {custom-style="FloatLabel"}
Figure 7: Experiments E5 to E7
:::

[image: Figure 6]

::: {custom-style="FloatNote"}
Notes: 40 seeds per scenario, 95% bootstrap intervals. E5 and E6 show median consumption over the last 20 years; E7 shows the relative change in the geometric mean of median consumption over years 21–200 against the no-debt scenario, with paired intervals. Green bars are the crossed control that separates loyalty from the electoral platform.
:::

::: {custom-style="FloatLabel"}
Table 6: Vote weighting (E5)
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

Making schooling depend on family income does not change the comparison, because the weighted electorate spends more on public education, not less. Unlike private money at κ = 2 (Section 5.2), tax-weighted voting does not raise HHI or the top 1% share: it changes what voters choose, and leaves enforcement alone.

### 5.7 Benefit-linked loyalty: a cost at λ = 3

In E6 a positive λ switches on two things at once: the loyalty term in recipients' utility and the additional electoral platform on the ballot. Under equal votes this joint intervention lowers median consumption by 10.1% [6.4, 13.9] at λ = 3, and no clear effect is detected at λ = 1 (+0.9% [−2.9, +4.8]; paired contrasts over 40 seeds, Figure 7). A crossed control added after a review of the draft by a second AI system (same seeds; not preregistered) separates the two. The platform alone, with λ = 0, changes median consumption by −0.7% [−4.8, +3.5]. Loyalty at λ = 3 lowers it by 4.7% [0.9, 8.6] without the platform and by 9.5% [4.9, 13.9] with the platform on the ballot in both arms; the difference between those two estimates has an interval that includes zero. The loss therefore comes with loyalty and not with the extra platform alone. Median consumption is 70.0 [68.4, 71.7] with neither, 70.8 [68.5, 73.2] at λ = 1 and 63.1 [61.0, 65.1] at λ = 3. Under tax-proportional votes the joint intervention gives −2.3% [−6.4, +2.2] and loyalty with the menu held fixed −0.2% [−3.2, +2.9]: no cost is detected, which does not show that none exists.

The relation with loyalty is graded (joint intervention, 40 seeds each). Eight values of λ give 70.0, 70.7, 70.8, 68.4, 66.8, 64.3, 63.1 and 64.5 for λ = 0, 0.5, 1, 1.5, 2, 2.5, 3 and 4: no clear change is detected up to λ = 1, consumption declines from there to λ = 3, and the value at λ = 4 is close to that at λ = 3. The largest fall observed is at λ = 3. Every point of this sweep switches on loyalty and the electoral platform together; only λ = 3 has the crossed control, so the sweep does not by itself establish a threshold for loyalty alone.

The electoral platform itself wins about one election in fifty; loyalty acts by tilting every election towards whichever platform keeps benefits. Averaged over the 200 years and 40 seeds, with the platform on the ballot in both arms, λ = 3 against λ = 0 gives benefits of 4.1% of output against 2.3%, public revenue of 35% against 32%, a retirement age of 69.3 against 72.4, a working share of adults of 86.7% against 91.1%, and less of the budget for education (28% against 30%); the infrastructure share is 16% in both. At the end of the run productivity is 3% lower and output per head 8% lower. Working-age adults living on the inactivity benefit stay near 2% in both arms, so the fall in work is consistent with earlier retirement. These averages describe what differs between the two arms; they do not by themselves establish which difference causes the loss. In the last 20 years the working share is 93–94% in every arm.

### 5.8 Debt: the cost is the stock, and defaults are more frequent with loyalty

In a slow-growing economy, the option to borrow lowers the geometric mean of median consumption over years 21–200 by 4.8% [1.4, 8.3] with no loyalty at all (paired contrast; Table 7). Debt settles near 44% of output, displaces capital and absorbs revenue as interest.

::: {custom-style="FloatLabel"}
Table 7: Debt in a slow-growing economy (E7)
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

## 6 Plausibility check against stylised facts

The model's public-sector size and rank persistence fall within plausible ranges, and its wealth concentration is far too low when money has no weight. Table 8 compares the range of model outcomes over the 300 sampled points of the original two-seed design (10th–90th percentile; the ten-seed rerun did not record all of these indicators) with empirical values. This is a comparison of stylised patterns and a plausibility check. It is not a calibration: no parameter was fitted to these or any other data, and the statistics are not always the same on both sides, as the table states.

::: {custom-style="FloatLabel"}
Table 8: Plausibility comparison with stylised facts
:::

| Pattern | Model, κ = 0 | Model, κ = 2 | Empirical reference | Country and year |
| --- | --- | --- | --- | --- |
| Top 1% share of net household wealth | 5–12% | 7–41% | 27.0%; 34.9% | France; United States, c. 2021 |
| Top 10% share of net household wealth | 28–35% | 33–55% | 59.5%; 70.7% | France; United States, c. 2021 |
| Public revenue over output | 25–40% | 21–53% | 33.9%; 43.8% (tax revenue, including social contributions) | OECD unweighted average; France, 2023 |
| Parent–child persistence | 0.30–0.49 (rank correlation of wealth) | 0.29–0.49 | 0.34 (rank–rank slope of income); 0.37 (elasticity of wealth) | United States |

::: {custom-style="FloatNote"}
Notes: Model columns give the 10th–90th percentile range over the 300 sampled points of the original two-seed design. No parameter was fitted to the empirical values. Sources: wealth shares, Chancel et al. (2022), country sheets; public revenue, OECD (2024); persistence, Chetty et al. (2014) and Charles and Hurst (2003).
:::

Two mismatches matter. First, without money the model economy is much more equal than the two reference economies: its top 10% hold 28–35% of wealth, against 59.5% in France and 70.7% in the United States. Concentration at those levels appears in the model only at κ ≥ 1.5. This is consistent with the hypothesis under study but is not evidence for it, because the model omits other concentrating forces: financial returns, housing, and lifetime income risk. Second, the model's persistence statistic is a rank correlation of wealth, while the references are a rank–rank slope of income and an elasticity of wealth. These are three different statistics; the table shows that the model's value is not implausible and nothing more.

The conclusions that follow are therefore qualitative: the sign of the effect, its channel, its delay and its dependence on returns to scale and demand elasticity. The magnitudes in model units carry no empirical meaning.

## 7 Discussion

Within the model, private money lowers the median citizen's consumption mainly through the regulator. The ballot box becomes a second route where markets concentrate without help and persuasion is strong (Section 5.5); the loss of voice, taken alone, has no detectable effect on consumption. This separates two things that public debate often merges: money that changes who wins elections, and money that changes how rules are enforced afterwards.

**In the baseline economy, electoral money redistributes and capture destroys.** With the electoral channels alone, the capital income tax falls from 25% to about 1%, public revenue from 31% to 23% of output and the transfer share of the budget from 24% to 11%. The outcome is less redistribution with no loss of output; trust is no lower than under the voice route alone (0.71 in both). With capture alone, output per head falls by 36%, and voters respond by raising the capital tax to 55% and transfers to 40% of the budget. They tax the monopoly rents they cannot prevent. The first half of the statement fails in the economies of Section 5.5 where firms gain strongly from size and persuasion is two to three times stronger: there electoral money also lowers consumption.

**Voters keep voting for competition.** In E1, at every κ examined, the electorate chooses antitrust strength above 0.57. The failure is one of enforcement. This matches the observation that a policy can be popular, enacted and ineffective.

**Delay hides the cause.** For a century the economy with money and the one without are indistinguishable in consumption. An observer comparing them at year 100 would conclude that money in politics is harmless. The feedback between margins and capture needs concentration to start, and concentration builds slowly.

**Conditions.** The effect requires firms that gain from size and demand that is inelastic enough to yield margins. Where returns to scale are absent, capture has nothing to protect. This yields a testable ordering: the cost of political money should be larger in economies and periods dominated by network industries.

Turning to public money and the electorate (E5 to E7): within the model, changing who votes changes the size of the state, and the loyalty of benefit recipients has a cost that is established here at λ = 3. In the runs analysed neither moved the top 1% wealth share or market concentration appreciably.

**Who votes matters less than who enforces.** Tax-weighted voting shifts policy towards lower taxes and transfers and raises output in this model, which has no insurance or demand role for transfers. In E5 it did not concentrate wealth or markets. An electorate of taxpayers and an electorate of all adults both keep choosing strong antitrust; E2 shows, under equal votes only, that a captured regulator does not apply what voters choose. Capture was not combined with weighted votes.

**The largest loss from benefit-linked loyalty is a fifth of the loss from capture, in the configurations studied.** Both concerns that motivate the paper appear in the model with the expected sign. Capture at κ = 2 halves median consumption; loyalty at λ = 3, the largest fall observed among the values tried, lowers it by 10% as a joint intervention and by 9% with the menu held fixed. The two dials have no common unit, so this does not mean that one mechanism costs five times more than the other at equal budget or at empirically equal intensity. A structural difference may explain the gap: benefits are paid from a budget that the working majority funds and votes on, so the electorate limits them; capture operates between elections, where no vote constrains it.

**Debt is governed by growth and interest.** Where growth exceeds the interest rate, the option to borrow has no detectable effect on consumption. Where it does not, the standing stock of debt is the main cost, and loyalty comes with more frequent defaults.

### 7.1 Limitations

- **Capture is a reduced form.** It is a function of κ and the margin, not the outcome of lobbying decisions by firms. A model with explicit lobbying budgets and a regulator with career incentives could give different thresholds. The voice route has no switch, so its effect is measured only through the control of Section 5.2, and the feedback from wealth ranks to voice is not held fixed across configurations.
- **The electoral channels may be too weak by construction.** In the original design deregulation was only offered bundled with other policies and donations were proportional to wealth, not to monopoly profits. Section 5.5 relaxes both. The strengths used there are stress values, not estimates, and electoral money becomes harmful by itself only at two or three times the original persuasion strength. The finding that electoral money does not lower consumption should be read with this in mind.
- **Transfers have no demand or insurance role here.** There is no demand shortfall, no insurance value and, outside the credit-constraint scenarios, no credit constraint on education, so the usual channels by which redistribution supports output are missing. Indirect ones remain in the code (transfers feed saving, survival, fertility and schooling), and in the configurations run here less redistribution did not lower output. Models with demand or insurance mechanisms could reverse the sign of the electoral result.
- **Wealth concentration is under-reproduced** without money (Section 6), so the taxpayers who gain weight under tax-proportional votes are less concentrated than in real economies.
- **One market.** All firms share one product market; sectoral differences in returns to scale are not represented.
- **Closed economy with no monetary system, no private credit and no involuntary unemployment.**
- **E4 uses 10 seeds per point** and PRCC, which captures monotonic effects only. The Sobol analysis run as a check did not converge (Section 5.4), so the contribution of interactions between parameters is not quantified.
- **No global sensitivity analysis of E5 to E7.** These three experiments rest on reference values and on one-parameter sweeps of loyalty and growth. They are exploratory.
- **Only λ = 3 has a menu control.** The intermediate values of λ in the sweep switch on loyalty and the electoral platform together.
- **Loyalty is an assumed parameter.** The strength with which recipients reward the platforms that pay them is not measured, and the government is not a strategic agent: the electoral platform is fixed.
- **The electorate is young.** Most voters work and pay for benefits, so they vote a late retirement age. An ageing population could reverse the result on loyalty.
- **Debt is domestic.** There are no foreign creditors, no currency and no inflation.

## 8 Conclusion

In an artificial society where voters choose taxes, spending and antitrust policy, the route by which money costs most, in the configurations examined, is enforcement. In the baseline economy (E2) private electoral money makes outcomes less congruent with the majority and less redistributive without lowering median consumption; it lowers it where firms gain strongly from size and persuasion is two to three times stronger (R6). Capture alone halves median consumption against the voice control (E2); the loss appears after about a century of model time (E1) and its size follows returns to scale and demand elasticity (E4); a reform restores competition, and the loss of level persists for at least the following 100 years (E3). The loss of voice lowers trust and has no detectable effect on consumption. All of this holds within a model that, without money, is far more equal than France or the United States.

With no private money in politics, weighting votes by taxes paid raised median consumption by 17% and left the top 1% wealth share close to 6%, in a model that gives transfers no insurance or demand role. Loyalty of benefit recipients at λ = 3 lowered median consumption by about 9% with the menu held fixed, came with earlier retirement and a lower working share, and, in the separate debt experiment under slow growth, loyalty lowered the geometric mean of median consumption by about 5% relative to debt without loyalty, with the menu held fixed and with more frequent defaults. Debt without loyalty had a detectable cost only where growth was slow. The concern about public money therefore appears in the model with the expected sign and a moderate size at the loyalty level for which it was isolated, λ = 3.

Four extensions follow. The first is an explicit lobbying game in place of the reduced-form capture function. The second is calibration to a specific economy, with wealth concentration matched at κ = 0 by adding financial returns and income risk. The third is a global sensitivity analysis of the experiments on public money. The fourth is a government that chooses its electoral platform strategically.

## Acknowledgements

**Conflict of interest.** The author declares no conflict of interest.

**Funding.** This research received no funding.

**Data and code availability.** No external dataset is used: the population is synthetic and every number in the paper comes from the model's own runs. The model code is open-source (MIT licence). It is written in Python with NumPy as its only dependency; SciPy is used for the Sobol sample and Matplotlib for figures. Code, the full ODD description, a reproducibility statement, the experiment scripts and the output of every individual run are available at https://github.com/mlopezpalma/when-money-votes and will be deposited in a public archive with a permanent identifier on acceptance. A 200-year run of 800 initial adults takes under one second on a laptop core.

**Use of generative AI.** The model code, the experiment and analysis scripts and the first draft of the text were produced with a generative AI system (Claude Fable 5.2, Anthropic, used through Claude Code) under the direction of the author, and successive drafts were reviewed by a second AI system (ChatGPT, OpenAI; model GPT-6 Astra Pro) and corrected in response. Section 3.8 describes this use. The author has checked the content and is responsible for it. No independent human review has taken place before submission.

## References

Acemoglu, D., Naidu, S., Restrepo, P., & Robinson, J. A. (2013). Democracy, redistribution and inequality. NBER Working Paper 19746. https://www.nber.org/papers/w19746

Altera.AL, Ahn, A., Becker, N., Carroll, S., Christie, N., Cortes, M., Demirci, A., Du, M., Li, F., Luo, S., Wang, P. Y., Willows, M., Yang, F., & Yang, G. R. (2024). Project Sid: Many-agent simulations toward AI civilization. arXiv. https://arxiv.org/abs/2411.00114

Bashir, O. S. (2015). Testing inferences about American politics: A review of the “oligarchy” result. *Research & Politics*, 2(4). https://doi.org/10.1177/2053168015608896

Boghosian, B. M., Devitt-Lee, A., Johnson, M., Li, J., Marcq, J. A., & Wang, H. (2017). Oligarchy as a phase transition: The effect of wealth-attained advantage in a Fokker–Planck description of asset exchange. *Physica A*, 476, 15–37. https://doi.org/10.1016/j.physa.2017.01.071

Chancel, L., Piketty, T., Saez, E., & Zucman, G. (2022). *World Inequality Report 2022*. World Inequality Lab.

Charles, K. K., & Hurst, E. (2003). The correlation of wealth across generations. *Journal of Political Economy*, 111(6), 1155–1182. https://doi.org/10.1086/378526

Chetty, R., Hendren, N., Kline, P., & Saez, E. (2014). Where is the land of opportunity? The geography of intergenerational mobility in the United States. *Quarterly Journal of Economics*, 129(4), 1553–1623. https://doi.org/10.1093/qje/qju022

Gilens, M., & Page, B. I. (2014). Testing theories of American politics: Elites, interest groups, and average citizens. *Perspectives on Politics*, 12(3), 564–581. https://doi.org/10.1017/S1537592714001595

Grimm, V., Railsback, S. F., Vincenot, C. E., Berger, U., Gallagher, C., DeAngelis, D. L., Edmonds, B., Ge, J., Giske, J., Groeneveld, J., Johnston, A. S. A., Milles, A., Nabe-Nielsen, J., Polhill, J. G., Radchuk, V., Rohwäder, M.-S., Stillman, R. A., Thiele, J. C., & Ayllón, D. (2020). The ODD protocol for describing agent-based and other simulation models: A second update to improve clarity, replication, and structural realism. *Journal of Artificial Societies and Social Simulation*, 23(2), 7. https://doi.org/10.18564/jasss.4259

Karten, S., Li, W., Ding, Z., Kleiner, S., Bai, Y., & Jin, C. (2025). LLM Economist: Large population models and mechanism design in multi-agent generative simulacra. arXiv. https://arxiv.org/abs/2507.15815

Koster, R., Balaguer, J., Tacchetti, A., Weinstein, A., Zhu, T., Hauser, O., Williams, D., Campbell-Gillingham, L., Thacker, P., Botvinick, M., & Summerfield, C. (2022). Human-centred mechanism design with Democratic AI. *Nature Human Behaviour*, 6(10), 1398–1407. https://doi.org/10.1038/s41562-022-01383-x

Li, J., & O'Donoghue, C. (2013). A survey of dynamic microsimulation models: Uses, model structure and methodology. *International Journal of Microsimulation*, 6(2), 3–55. https://doi.org/10.34196/ijm.00082

Li, N., Gao, C., Li, M., Li, Y., & Liao, Q. (2024). EconAgent: Large language model-empowered agents for simulating macroeconomic activities. In *Proceedings of the 62nd Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers)* (pp. 15523–15536). https://doi.org/10.18653/v1/2024.acl-long.829

Lindert, P. H. (2004). *Growing Public: Social Spending and Economic Growth since the Eighteenth Century*. Cambridge University Press.

Motesharrei, S., Rivas, J., & Kalnay, E. (2014). Human and nature dynamics (HANDY): Modeling inequality and use of resources in the collapse or sustainability of societies. *Ecological Economics*, 101, 90–102. https://doi.org/10.1016/j.ecolecon.2014.02.014

OECD (2024). *Revenue Statistics 2024*. OECD Publishing. https://doi.org/10.1787/c87a3da5-en

Piao, J., Yan, Y., Zhang, J., Li, N., Yan, J., Lan, X., Lu, Z., Zheng, Z., Wang, J. Y., Zhou, D., Gao, C., Xu, F., Zhang, F., Rong, K., Su, J., & Li, Y. (2025). AgentSociety: Large-scale simulation of LLM-driven generative agents advances understanding of human behaviors and society. arXiv. https://arxiv.org/abs/2502.08691

Piatti, G., Jin, Z., Kleiman-Weiner, M., Schölkopf, B., Sachan, M., & Mihalcea, R. (2024). Cooperate or collapse: Emergence of sustainable cooperation in a society of LLM agents. *NeurIPS 2024*. https://arxiv.org/abs/2404.16698

Richiardi, M. (2014). The missing link: AB models and dynamic microsimulation. In S. Leitner & F. Wall (Eds.), *Artificial Economics and Self Organization* (pp. 3–15). Springer. https://doi.org/10.1007/978-3-319-00912-4_1

Wright, M., & Sengupta, P. (2015). Modeling oligarchs' campaign donations and ideological preferences with simulated agent-based spatial elections. *Journal of Artificial Societies and Social Simulation*, 18(2), 3. https://doi.org/10.18564/jasss.2736

Zheng, S., Trott, A., Srinivasa, S., Parkes, D. C., & Socher, R. (2022). The AI Economist: Taxation policy design via two-level deep multiagent reinforcement learning. *Science Advances*, 8(18), eabk2607. https://doi.org/10.1126/sciadv.abk2607
