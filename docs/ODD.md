# ODD description of SIMPol

This document follows the ODD protocol (Overview, Design concepts, Details) in its second update (Grimm et al. 2020, *JASSS* 23(2) 7, doi:10.18564/jasss.4259). It describes the model as implemented in `simpol/modelo.py`, `simpol/regimenes.py` and `simpol/politica.py` at the commit that accompanies the article. Parameter names in `code font` are the names used in the source. Where the article simplifies an equation, the full form is given here.

Model version: the commit after `cefe62c` on `main` (see `REPRODUCIBILITY.md`). Language: Python 3 with NumPy.

---

## 1. Purpose and patterns

**Purpose.** The model is explanatory, not predictive. It asks through which channels private money, once it carries weight in a democracy, changes the long-run living standard of the median citizen, and how that compares with buying voters with public money (benefits, debt) and with weighting votes by taxes paid. Three channels of private money (agenda, persuasion, capture) can be switched off separately. A fourth route, voice, has no switch (section 7.11) and stays active whenever κ > 0.

**Patterns used to judge fitness for purpose.** The model is not fitted to data. Its baseline (no money in politics) is compared with orders of magnitude of five stylised facts, reported in the article's validation table:

1. the wealth share of the top 1 % and top 10 % of adults;
2. public revenue as a share of output;
3. gross investment as a share of output;
4. intergenerational persistence of economic position (rank–rank correlation);
5. the capital–output ratio and the labour share (reported, with no external source attached).

No pattern about money in politics is used for calibration; the money results are model outputs.

---

## 2. Entities, state variables and scales

**Scales.** One time step is one year. Runs last 200 years (300 in robustness test R7). Space is not represented. One run simulates one closed country; the multi-country module (`simpol/mundo.py`) is not used in the article. Neither is the optional LLM layer (`simpol/llm.py`), which, when enabled, can add programmes to the menu and shift voters' utilities; it is off in every reported experiment.

### 2.1 Individuals

Stored as parallel NumPy arrays, one entry per living person.

| Variable (`code`) | Meaning | Range / unit | Changes |
|---|---|---|---|
| `uid`, `padre` | identifier, parent's identifier (−1 for founders) | integer | fixed |
| `edad` | age | years | +1 per step |
| `habilidad` | innate ability | lognormal, mean 1 | fixed at birth |
| `educacion` | education | 0–1 | set once at age 18 |
| `riqueza` | wealth (productive capital and public debt held) | ≥ 0, output units | every step |
| `consumo` | real consumption of the last year | ≥ 0 | every step |
| `ahorro` | saving propensity | 0–1 | fixed at birth |
| `altruismo` | weight of others' welfare when voting | 0–1 | fixed at birth |
| `riesgo` | propensity to found a firm | 0–1 | fixed at birth |
| `confianza` | trust in the system | 0–1 | every step |
| `ruido_vida` | individual shift of lifespan | years, N(0, 6) | fixed at birth |
| `rango_origen` | wealth rank of the parent at the individual's 18th birthday | 0–1 | set once |
| `cuota_recurso` | share of private resource rights | 0–1 | inherited |
| `elite` | member of the ruling clique (autocracy only) | boolean | inherited, reset by revolution |
| `impuestos` | direct taxes paid last year | ≥ 0 | every step |
| `tipo_marginal` | marginal labour tax rate faced | 0–0.95 | every step |
| `apego` | attachment to work (welfare-state extension) | 0–1 | fixed at birth |
| `salario_pot` | net wage the person expects if working | ≥ 0 | every step |

Adults are aged 18 or more. Without the welfare-state extension, people work from 18 to 66.

### 2.2 Firms

| Variable | Meaning |
|---|---|
| `emp_cuota` | market share (shares sum to 1) |
| `emp_dueno` | owner's `uid` (a single individual; shares of dead owners without heirs accrue to the state) |

There is one market. Firms have no other state.

### 2.3 Collectives and global variables

| Variable | Meaning |
|---|---|
| `politica` | current policy vector (section 2.4) |
| `regimen` | form of government: democracy, sortition, technocracy, oligarchy, autocracy |
| `A` | total factor productivity |
| `Rr`, `Rr_cap` | renewable resource stock and carrying capacity |
| `Rn` | non-renewable (mineral) stock |
| `idx` | four public-service indices in 0–1: education, health, infrastructure, security/justice |
| `captura` | regulatory capture C, 0–1 |
| `deuda`, `prima_rep`, `crisis`, `austeridad`, `impagos` | public debt, reputation premium, post-default recession, years of forced balanced budget left, number of defaults |
| `malestar`, `congruencia` | unrest; whether the last election chose what a money-free one-person-one-vote election would have chosen |

### 2.4 Policy vector

Sixteen instruments (twenty with the extensions). Bounds in brackets.

Taxes: level of labour income tax `irpf_nivel` [0, 0.7], progressivity `irpf_prog` [−0.3, 0.8], capital income tax `imp_capital` [0, 0.8], wealth tax `imp_patrimonio` [0, 0.08] above an exemption `exencion_patrimonio` (multiples of mean wealth), consumption tax `iva` [0, 0.35], inheritance tax `imp_sucesiones` [0, 0.9], resource royalty `regalia` [0, 1].

Regulation: antitrust `antimonopolio` [0, 1], extraction multiplier `extraccion` [0.2, 2.5], state ownership `propiedad_estatal` [0, 1], wage compression `compresion_salarial` [0, 0.95].

Spending shares (normalised to 1): transfers, education, health, infrastructure, security.

Extensions: retirement age `edad_jubilacion` [55, 75], pension and inactivity benefit as multiples of the median net wage [0, 1] and [0, 0.9], target total deficit `deficit` [0, 0.08] of output (interest included; see 7.5).

---

## 3. Process overview and scheduling

Each year, in this fixed order (`Sociedad.paso`):

1. **Economy** (`_economia`): labour supply, production, losses, primary distribution, taxes, public budget (including debt service, deficit, default), benefits, public services, consumption and saving, resource stocks, productivity growth.
2. **Politics** (`regimenes.decidir`), only every `legislatura` = 4 years and unless the policy is fixed: a menu of programmes is built, each adult evaluates each programme, and the regime's decision rule selects one.
3. **Firms** (`_empresas`): regulatory capture is updated, market shares grow, small firms exit, new firms enter, antitrust breaks up dominant firms.
4. **Demography** (`_demografia`): ageing, education of those turning 18, deaths, births, inheritance.
5. **Legitimacy** (`_legitimidad`): trust is updated, unrest is computed, and a revolution may occur.
6. **Recording** of about 60 indicators.

Timing in an election year (`Sociedad.paso`). The economy (step 1) runs under the policy chosen at the previous election. The policy elected in step 2 is assigned immediately, so steps 3 and 4 of the same year already use it: effective antitrust, entry barriers and break-ups in `_empresas`, and the inheritance tax in `_demografia`. Production, taxes and public spending use it from the next year's step 1. Recording (`_registrar`): HHI, margin, output and the budget are those computed in step 1, before the firm update of the year; the consumption flows are those of step 1, but their statistics (median, mean, Gini) are computed after demography over the adults alive at the end of the year, and output per head divides the year's output by the end-of-year population; capture, wealth shares, trust and population are as they stand at the end of the year; the policy instruments recorded are those just elected.

All individuals are updated synchronously within each process (vectorised). The run stops early if fewer than 20 adults remain.

---

## 4. Design concepts

**Basic principles.** Production is neoclassical (Cobb–Douglas) with a market-power wedge: concentration (HHI) sets a Lerner margin, which produces a deadweight loss and monopoly profit. Returns to scale in firm growth make concentration the default tendency; entry and antitrust oppose it. Politics is a choice among programmes by myopic, partly altruistic voters. Money acts through three switchable channels drawn from political economy (agenda setting by donors, persuasion of less-educated voters, and regulatory capture between elections) and through a fourth, unswitched route: a higher κ lowers the voice of everyone below the top of the wealth distribution, which lowers trust, and trust enters turnout and unrest. Vote weighting, benefit-linked electoral loyalty (parameter `clientelismo` in the code) and public debt are extensions of the same voting rule.

**Emergence.** Wealth distribution, market concentration, the policy path, the size of the state, debt dynamics, defaults, revolutions and regime changes emerge. The mapping from concentration to margin, from margin to capture, and from spending to service indices is imposed.

**Adaptation.** Individuals adapt in three ways: labour effort responds to the marginal tax rate; in the welfare-state extension a person works only if the expected net wage, raised by attachment to work, is at least the inactivity benefit; and voters choose the programme with the highest evaluated utility. Saving propensity and all traits are fixed.

**Objectives.** A voter's objective is the logarithm of next year's real net income under the programme, plus a forward-looking term weighted by the voter's education, mixed with the population mean according to altruism (section 7.9). Regimes differ in whose objective counts.

**Learning.** None. Policies evolve by variation and selection: five random reforms of the current policy compete with seven fixed archetypes every election.

**Prediction.** Voters use a static incidence calculation with this year's economy. They do not anticipate general-equilibrium or dynamic effects, except through a reduced-form "future" index and, with debt, a perceived debt burden.

**Sensing.** Voters know their own income sources, the programme contents and the aggregate quantities needed for the incidence calculation. Persuasion adds a perceived utility unrelated to programme contents.

**Interaction.** Indirect only: through factor markets, the public budget, the vote, inheritance and firm ownership. There is no network.

**Stochasticity.** Initial traits; idiosyncratic firm growth shocks; Poisson firm entry and random choice of founders; turnout; Gumbel noise in voters' evaluations; random reforms; deaths from deprivation; births; inherited traits; revolution and its outcome. All draws come from one NumPy generator seeded with `semilla`, so a run is reproducible from its seed and parameters.

**Collectives.** The ruling clique in autocracy; the richest 5 % in oligarchy; a random assembly of 60 adults in sortition.

**Observation.** Yearly aggregates are stored in `Sociedad.historial`. The article's main outcome is the median adult consumption averaged over the last 20 years of each run. Mean log consumption relative to subsistence (`bienestar`) is also recorded. Uncertainty across seeds is reported with bootstrap 95 % confidence intervals.

---

## 5. Initialisation

`n_inicial` = 800 adults with ages uniform on 18–69. Ability is lognormal with log-sd 0.5 and mean 1; education is N(0.45, 0.2) clipped to 0–1; saving propensity Beta(2, 4); altruism 2·`altruismo_medio`·Beta(2, 2) with mean 0.25; risk Beta(2, 5); trust 0.6. Wealth is lognormal with log-sd 0.9, rescaled so that the capital–output ratio is 3. Subsistence consumption is 0.30 of initial output per head. The mineral stock is set so that mineral rent is 5 % of initial output times `abundancia_minerales`. The renewable stock starts at 90 % of capacity. Resource rights belong to the richest 2 % in proportion to wealth (`propiedad_recursos` = "concentrada"). Forty firms have Dirichlet(8) shares; owners are drawn from the richest fifth. The initial policy is the "liberal" archetype. Productivity A = 1, service indices 0.5 (security 0.6), capture 0, debt 0. Initialisation is the same for all experiments except for the parameters each experiment varies and the seed.

---

## 6. Input data

The model uses no external input data or time series.

---

## 7. Submodels

Notation: α = 0.33 (`alfa`), γ = 0.06 (`gamma`), ε = 2 (`elasticidad_demanda`), ψ = 0.5 (`rendimientos_escala`), κ = `poder_dinero`, s = state ownership, z = wage compression, a = antitrust.

### 7.1 Labour supply

Productivity of person i: q_i = ability_i · (1 + `prima_educacion` · education_i). Effort: e_i = [clip((1 − z)(1 − marginal rate_i), 0.02, 1)]^0.30. Labour input: l_i = q_i e_i if active, else 0; L = Σ l_i.

Activity. Baseline: aged 18–66. Welfare-state extension: aged 18 up to the voted retirement age, and expected net wage × (1 + attachment_i) ≥ inactivity benefit, where the benefit is the voted multiple of last year's median net wage.

### 7.2 Production and losses

Productive capital: K = Σ wealth − capital abroad + foreign capital − min(debt, 0.7 Σ wealth). Public debt therefore crowds out capital one for one.

Potential output: Y_pot = A · L^(1−α−γ) · K^α · E_r^γ, with renewable extraction E_r = min(`extraccion`·0.02, 0.5) · R_r.

Market power: H = Σ share²; Lerner margin m = min(H/ε, 0.5) · (1 − s); deadweight loss D = ½ ε m².

Core output: Y_core = Y_pot · [1 − 0.20 (1 − I_sec)] · (1 − D) · (1 − 0.15 s) · (1 − 0.3 χ) · (1 − crisis), where I_sec is the security index, χ the corruption rate (7.8) and `crisis` the post-default recession, which decays by 25 % a year. The article's production equation omits the factors other than (1 − D) for brevity.

Mineral sector: Y_min = min(`extraccion`·0.012, 0.5) · R_n · price · A^0.7. Total output Y = Y_core + Y_min.

### 7.3 Primary distribution

Resource rent: γ Y_core + Y_min. Monopoly profit: Π = m (1 − γ) Y_core. Remainder: (1 − γ) Y_core − Π, split α/(1 − γ) to capital and the rest to labour.

Labour income: (1 − z) × market wage (proportional to l_i) + z × equal share among active people.

Capital income: the private part (1 − s), plus interest on public debt, is distributed in proportion to wealth^(1+0.06) (`ventaja_riqueza`: larger fortunes earn a higher return). The state receives the share s.

Profit: distributed to firm owners in proportion to market share.

Resource rent: the state takes the royalty; the rest goes to holders of resource rights (or equally to adults if communal).

### 7.4 Taxes and evasion

Labour tax rate: τ_i = clip(`irpf_nivel` · (labour income_i / median)^`irpf_prog`, 0, 0.85); marginal rate τ_i (1 + `irpf_prog`).

Evasion of capital, wealth and inheritance taxes: clip(0.5 · rank_i³ · (1 − I_sec) · (1 + C), 0, 0.9), where rank is the wealth rank and C is capture.

Capital tax applies to capital income, profit and private resource rent net of evasion. Wealth tax applies to wealth above the exemption. The consumption tax is collected on spending and enters next year's revenue.

### 7.5 Public budget, debt and default

Revenue R = labour, capital and wealth taxes + royalties + state capital income + unowned profit and rent + last year's consumption tax + inheritance tax and estates without heirs.

Leakage: χ R goes to the best-connected 1 % (to the clique in autocracy).

Debt extension (`deuda_publica`). Interest rate: 0.02 + reputation premium + 0.05 · max(debt/Y − 0.6, 0). Deficit: D = min(voted deficit, `regla_fiscal` = 0.08) · Y, zero during austerity. D is a **total** deficit: outside defaults, debt(t+1) = debt(t) + D, and spending is G = max(R − leakage − interest, 0) + D, so the primary deficit is D − interest (larger than that only when the floor at zero binds). Interest is paid to wealth holders as capital income. Default occurs if debt/Y > `limite_deuda` = 1.5 or interest > 40 % of revenue. On default: 60 % of the debt is written off and charged to wealth holders in proportion to their capital weights; all wealth then falls by `perdida_bancaria` = 10 %; output falls by `coste_impago` = 10 % the next year (decaying 25 % a year); the reputation premium rises by 2 points (decaying 2 % a year); trust is multiplied by 0.8; and the budget must balance for 10 years.

Spending: G = max(R − leakage − interest, 0) + deficit. Pensions and inactivity benefits are paid first, capped at 80 % of G (scaled down proportionally if they exceed it). The rest is split by the voted shares.

Service indices: I_edu = 1 − exp(−(g_edu/Y)/0.04); I_health = 1 − exp(−(g_health/Y)/0.05); I_infra = 1 − exp(−(g_infra/Y)/0.03); I_sec = 1 − exp(−(g_sec/Y)/0.02). Transfers are paid equally to adults.

### 7.6 Consumption, saving, resources and productivity

Net income: labour and capital incomes net of taxes, plus transfers, benefits and (for beneficiaries) leakage.

Desired spending: c_sub + (1 − σ_i) · max(net income − c_sub, 0) + 0.03 · wealth, with σ_i = clip(saving propensity_i + 0.3 · wealth rank_i, 0, 0.9). Spending cannot exceed net income plus wealth. Real consumption = spending / (1 + consumption tax).

Wealth next year: wealth · (1 − 0.05) + net income − spending, floored at 0.

Renewable stock: logistic growth at 4 % minus extraction. Mineral stock: minus extraction.

Productivity: A ← A · [1 + g · (0.2 + 0.8 · ι) · (1 − 0.5 · Y_min/Y)], with g = `crecimiento_ptf` = 0.02 and ι = 0.4 · mean adult education + 0.3 · I_infra + 0.3 · (1 − H)(1 − 0.5 s). Concentration therefore lowers growth as well as the level of output.

### 7.7 Firms and regulatory capture

Capture: C = f(κ_eff · m), switched off if `canal_captura` is false. Reference form f(x) = 1 − exp(−c x) with c = `intensidad_captura` = 8. Three alternative forms (linear with ceiling, normalised logistic, power) are zero at x = 0, bounded by 1 and equal 0.5 at the same point x* = ln 2 / c. κ_eff = κ in democracy, 0.2 κ in sortition and technocracy, max(κ, 2) in oligarchy and max(κ, 1.5) in autocracy.

Share growth: share_j ← share_j · exp(0.02 · ψ · clip(F · share_j − 1, −1, 5) + N(0, 0.08)), then renormalised (F is the number of firms). Firms below 0.1/40 of the market exit.

Effective antitrust: a_eff = a · (1 − C) · √I_sec.

Entry barrier: b = clip(3 · H · (1 − a_eff) + 0.5 · C, 0, 0.95). Entrants: Poisson(`entrada_base` · (1 − b) · (1 − s)), each with share 0.5/40. Founders are adults drawn with probability proportional to risk · √wealth · (0.5 + education).

Break-up: if a_eff > 0.05, any firm above the cap 0.6 − 0.5 · a_eff loses the excess, which becomes two firms owned by random adults.

### 7.8 Corruption

Base rate by regime: democracy and sortition 0.03, technocracy 0.04, oligarchy 0.12, autocracy 0.25. In democracy 0.10 · C is added. In democracy, sortition and technocracy the rate is multiplied by (1 − 0.4 · I_sec). The result is multiplied by (1.3 − 0.6 · mean adult education) and clipped to 0–0.6.

### 7.9 Voting

**Menu.** The status quo, five random reforms of it (Gaussian perturbations of each instrument; log-normal of spending shares) and seven archetypes: social-democratic, liberal, minimal state, pro-capital, redistributive, conservationist, collectivist. Three archetypes set antitrust at 0–0.05. Optional additions: a "deregulation" programme equal to the status quo with antitrust 0 (`menu_desregulador`); an "electoralist" programme (present when λ > 0 by default; the switch `plataforma_electoral` forces it on or off independently of λ, which is how the crossed control of `n01_control.py` separates loyalty from the menu): benefits +0.10, pension +0.10, retirement one year earlier, transfers × 1.3, paid by halving infrastructure and cutting education by 40 %, or by +3 points of deficit when debt is allowed.

**Evaluation (`incidencia`).** For each programme and adult, next year's real net income is computed with this year's economy: labour income (recomputed for who would work under the programme's retirement age and benefit, with the wage adjusting to labour supply), raised by 0.4 · Δantitrust · m; capital income; profit reduced by 0.4 · Δantitrust; resource rent; the programme's taxes; an excess-burden factor (1 − ½ t²)(1 − 0.15 s)(1 − 0.25 z) with t the effective tax rate; the effect of security spending; transfers, benefits, and public education and health valued at cost and weighted (1 − 0.6 · wealth rank). Utility u_i = log(max(net income_i + expected pension, 0.05 · c_sub)), where a worker counts half the pension weighted by proximity to retirement cubed and the floor at 5 % of subsistence avoids the logarithm of a non-positive number (`regimenes.incidencia`).

Future index (enters U_i with weight 0.5 · education_i, see below): Φ = 0.5 I_infra + 0.5 I_edu + 0.2 I_health + 0.2 a (1 − s) − 0.4 (extraction − 1) − 0.2 s − 0.2 z − debt burden, with debt burden = 4 d (1 + debt/Y)(1 + 20 · reputation premium) for a deficit d.

Benefit-linked loyalty: for a person receiving a positive benefit today, λ · 0.3 · clip(log((benefit under programme + 0.05 · c_sub) / (benefit today + 0.05 · c_sub)), −1, 1) is added to u_i (λ = `clientelismo`). The regulariser 0.05 · c_sub keeps the term finite when a programme offers no benefit. Any programme that maintains or raises the benefit is rewarded. This is a reduced form and not clientelism in the strict sense: no benefit is conditional on an individual's vote.

Total: U_i = (1 − h_i)(u_i + 0.5 f_i Φ) + h_i (mean u + 0.5 f_i Φ), with h_i altruism and f_i education.

**Democracy.** Turnout probability clip(0.35 + 0.40 education + 0.25 trust, 0, 1). Evaluation noise: Gumbel(0, 0.05) · (1.2 − education).

Donations: `tasa_donacion` = 1 % of wealth from the richest tenth, plus 0.2 % of median wealth from every adult, plus optionally a share of monopoly profit from firm owners (`donacion_beneficios`). Each adult's donation goes to the programme that adult prefers; M_k is the money behind programme k.

*Agenda channel.* If κ > 0, only the ⌈n / (1 + `agenda_dureza` · κ)⌉ best-funded programmes (at least 2) reach the ballot.

*Persuasion channel.* κ · `fuerza_persuasion` · (1 − education_i) · M_k / max M is added to voter i's evaluation of programme k.

Decision: two-round rule. The two programmes with most weighted first preferences go to a run-off decided by weighted pairwise preference.

Vote weights (`tipo_voto`): equal; 1 + φ · taxes_i / mean taxes; proportional to taxes; or census (only those above the median taxpayer).

Congruence is 1 if the winner equals the winner of a money-free, equal-weight election with the same noise and turnout.

**Other regimes.** Sortition: 60 random adults, two-round rule. Oligarchy: richest 5 %, votes weighted by wealth. Autocracy: the clique picks the programme maximising log(its mean net income + its share of leakage) − 3 · max(0, share of adults below 1.2 c_sub − 0.25). Technocracy: maximises mean u + 0.5 Φ.

### 7.10 Demography and inheritance

Education at 18: clip(0.10 + 0.55 I_edu + P (1 − 0.6 I_edu) + N(0, 0.10), 0, 1), where the private part P = 0.40 · parent's wealth rank; with `restriccion_credito`, P = 0.10 · rank + 0.30 · clip(household net income / (1.5 · median), 0, 1).

Lifespan: 58 + 22 I_health + 8 · wealth rank · (1 − I_health) + individual shift. Deprivation: adults consuming below c_sub die with yearly probability 0.25 · (1 − c/c_sub); their children with 0.10 times the same shortfall.

Births: one parent. People aged 22–40 have a child with yearly probability (`fecundidad`/19) · clip(c/c_sub, 0.3, 1.2) · (1.25 − 0.5 education), zero at the technical population cap of 6000. Child's ability: log-ability = 0.35 · parent's + noise; saving propensity and altruism are half inherited.

Inheritance: tax at the voted rate on the excess over mean wealth (net of evasion); the rest goes to living children, else siblings, else one random adult. Wealth and resource rights are split equally among the heirs. Firms are not split: all the firms of the deceased go to the first heir in the list (`modelo.py`, `_demografia`, `self.emp_dueno[mias] = self.uid[hs[0]]`).

### 7.11 Legitimacy and revolution

Signal_i = 0.30 · clip(c_i / 2c_sub, 0, 1) + 0.20 · relative consumption + 0.25 · voice_i + 0.25 · clip(0.5 + 8 · growth of mean consumption, 0, 1) − 1.2 χ. Trust ← 0.85 trust + 0.15 signal.

Voice in democracy: (vote weight relative to mean, capped at 1) · [1/(1+κ) + κ/(1+κ) · wealth rank⁴]; fixed values in other regimes. **This is a fourth route of κ.** It depends on κ directly and not on the three channel switches: with agenda, persuasion and capture off, κ = 2 still lowers the voice of most citizens to about one third, hence their trust, their turnout probability (7.9) and unrest. In the baseline economy its effect on median consumption is not distinguishable from zero (+0.5 [−1.8, +2.7], 40 paired seeds; `h01_control.py`), but trust falls from 0.83 to 0.71.

Unrest: mean over adults of (1 − trust) × (1 if poor, else 0.5), poor meaning consumption below 1.2 c_sub or below half the median. A revolution occurs with probability min(1, 4 · excess) when unrest − repression exceeds `umbral_revuelta` = 0.35. It destroys 15 % of wealth, expropriates half the wealth of the top 1 % and redistributes it, and installs a democracy with probability mean education × 1.4 (× 0.6 if the old regime was a democracy), otherwise an autocracy.

---

## 8. Parameters varied in the article

| Experiment | Parameters varied |
|---|---|
| E1 dial | κ ∈ {0, 0.25, 0.5, 1, 1.5, 2, 3, 4} |
| E2 channels | `canal_agenda`, `canal_persuasion`, `canal_captura` at κ = 2, including all three off (voice-route control) |
| E3 reversibility | κ from 0 to 2 at year 100; from 2 to 0 at year 100 or 200; two constant controls (κ = 0 and κ = 2); 300 years |
| E4 global sensitivity | 12 parameters in `articulo.RANGOS`, Latin hypercube, 300 points × 10 seeds × κ ∈ {0, 2} |
| E5 vote weighting | `tipo_voto`, `factor_impuestos`, `restriccion_credito` |
| E6 benefit-linked loyalty | `estado_bienestar`, `clientelismo` λ ∈ {0 … 4}; crossed control λ ∈ {0, 3} × `plataforma_electoral` ∈ {off, on} |
| E7 debt | `deuda_publica`, `regla_fiscal`, `coste_impago`, `perdida_bancaria`, `crecimiento_ptf` |
| R1–R8 robustness | see `docs/PREREGISTRO_ROBUSTEZ.md` and `docs/CHANGELOG.md` |

## 9. Known simplifications

One good and one market; a single owner per firm; one-parent households; no banks, money or prices other than the mineral price; myopic voters; no parties, media or lobbying organisations as agents; capture is a reduced-form function of κ and the margin, not the outcome of modelled bargaining. The numerical constants in sections 7.5–7.11 that are not named parameters were set by judgement and have not all been subjected to sensitivity analysis.
