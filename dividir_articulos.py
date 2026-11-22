#!/usr/bin/env python3
"""Divide el manuscrito único (docs/manuscrito_fuente.md) en dos artículos, por decisión del autor (21-11-2026):
  Parte I  -> docs/articulo_1_fuente.md : dinero privado (E1-E4, R1-R3, R5-R7 y control de voz)
  Parte II -> docs/articulo_2_fuente.md : peso del voto, lealtad vinculada a prestaciones y deuda (E5-E7, R4, R8, control de menú)
No cambia ninguna cifra: reordena el texto existente y añade resumen, introducción, discusión y conclusión de cada parte.
Cada sustitución lleva un assert, de modo que si cambia la fuente el guion falla en vez de producir un texto incoherente."""
import re
SRC = "docs/manuscrito_fuente.md"
L = open(SRC, encoding="utf-8").read().split("\n")
def ln(a, b=None): return "\n".join(L[a - 1:(b or a)])          # líneas 1-indexadas, ambas incluidas
def que(n, ini): assert L[n - 1].startswith(ini), (n, L[n - 1][:60]); return L[n - 1]
def cambia(t, a, b, veces=1):
    assert t.count(a) >= 1, a[:70]; return t.replace(a, b) if veces is None else t.replace(a, b, veces)

AUTOR = ln(3, 5)
T1 = "When Money Votes, Part I: regulatory capture, electoral money and voice in an agent-based democracy"
T2 = "When Money Votes, Part II: vote weighting, benefit-linked loyalty and public debt in an agent-based democracy"
PAREJA1 = ("This is the first of two papers. Part I is about private money: how it changes a democracy through elections, through the regulator and through "
           "citizens' voice. Part II (*" + T2 + "*) uses the same model, with no private money, to study public money and the composition of the electorate.")
PAREJA2 = ("This is the second of two papers. Part I (*" + T1 + "*) is about private money: elections, the regulator and citizens' voice. Part II is about public "
           "money and the composition of the electorate: who votes, how benefit recipients vote, and what public debt adds. Private money has no weight in any experiment of Part II.")

# ============================================================ PARTE I ============================================================
RES1 = ("Private money can shape a democracy by swaying elections or by capturing the regulator, and the two call for different remedies. An agent-based model compares "
        "them by ablation. Individuals work, save, inherit and vote on taxes, spending and antitrust policy; firms grow with returns to scale and earn margins that rise "
        "with concentration. A dial κ sets the weight of money, which acts through four routes: agenda-setting, persuasion, regulatory capture and a loss of voice that "
        "lowers trust. In 200-year runs of the baseline economy, raising κ to 2 halves median consumption and raises the top 1% wealth share from 6% to 35%. The loss "
        "appears after about a century of model time and persists at least 100 years after money is removed, although concentration reverses within decades. Against a "
        "control that keeps κ = 2 with agenda, persuasion and capture switched off, capture alone lowers median consumption by 52%, while the electoral channels alone "
        "change who wins four elections in ten and do not lower it. Electoral money lowers consumption where markets concentrate without help and persuasion is two to "
        "three times stronger; capture is worse in every configuration examined. Across 300 parameter points money lowers median consumption in 87%, and the effect "
        "follows returns to scale and demand elasticity. Voters keep choosing strong antitrust at every κ examined; the failure is one of enforcement. Without money the "
        "model is far more equal than France or the United States, so results are qualitative. This is Part I of two; Part II studies vote weighting, benefit-linked "
        "loyalty and public debt with the same model.")
que(13, "## 1. Introduction"); que(19, "A symmetric concern"); que(21, "We build an artificial society"); que(23, "The paper makes five")
p21 = cambia(L[20], "taxes, spending, antitrust policy, pensions, benefits and the deficit are chosen by voters", "taxes, spending and antitrust policy are chosen by voters")
p21 = cambia(p21, " A second parameter sets how strongly benefit recipients reward the platforms that maintain or raise their benefits. Votes can be equal or weighted by taxes paid.", "")
c1 = cambia(que(25, "1. A model"), ", votable benefits and debt", "")
intro1 = "\n\n".join(["## 1. Introduction", ln(15), ln(17), p21, PAREJA1, "The paper makes four contributions:",
                      "\n".join([c1, que(26, "2. A decomposition"), que(27, "3. Evidence"), cambia(que(29, "5. A global"), "5. A global", "4. A global")])])
que(31, "## 2. Related work"); que(113, "### 3.7"); que(127, "## 4."); que(142, "Three further experiments"); que(152, "## 5. Results"); que(226, "### 5.5"); que(273, "### 5.8")
ext1 = ("### 3.7 Extensions not used in this paper\n\nThe code also contains switches for vote weighting, credit-constrained schooling, votable pensions and benefits, "
        "benefit-linked electoral loyalty and public debt. All of them are off in every experiment reported here; Part II studies them.")
dis4 = ln(127, 141)
dis4 = cambia(dis4, " Percentage effects in E5 and E6 are the exponential of the mean over seeds of the within-seed difference in log outcomes, minus one. This is not the ratio of the "
                    "two means: for tax-proportional votes in E5 it gives +17.3% where the ratio of means gives +16.8%.", "")
rob = cambia(ln(273, 317), "### 5.8 Robustness", "### 5.5 Robustness")
rob = cambia(rob, "R1–R3 and R6–R8 were fixed", "R1–R3, R6 and R7 were fixed")
rob = cambia(rob, "exploratory, as are R4 and the population check R5", "exploratory, as is the population check R5")
rob = cambia(rob, "*Table 4. Reinforced", "*Table 2. Reinforced"); rob = cambia(rob, "*Table 5. Median", "*Table 3. Median")
rob = cambia(rob, "A control added afterwards in response to that review", "A control added afterwards, in response to a review of the draft by a second AI system")
que(318, "## 6."); que(335, "## 7. Discussion"); que(347, "**The largest loss"); que(349, "**Who votes"); que(351, "**Debt is governed"); que(353, "### Limitations")
val = cambia(ln(318, 334), "Table 6", "Table 4", None)
disc = "\n\n".join([ln(335), ln(337), ln(339), ln(341), ln(343), ln(345)])
lim = "\n".join(["### Limitations", "", que(355, "- **Capture"), que(356, "- **The electoral"),
                 cambia(que(357, "- **Transfers"), "no insurance value and, in E1–E4, no credit constraint on education", "no insurance value and no credit constraint on education"),
                 que(358, "- **Wealth"), que(359, "- **One market"),
                 cambia(que(360, "- **Closed economy"), " The extensions add only a credit constraint on schooling (E5–E7) and domestic public debt (E7).", ""), que(361, "- **E4 uses")])
CON1 = ("In an artificial society where voters choose taxes, spending and antitrust policy, the route by which money costs most, in the configurations examined, is "
        "enforcement. In the baseline economy (E2) private electoral money makes outcomes less congruent with the majority and less redistributive without lowering median "
        "consumption; it lowers it where firms gain strongly from size and persuasion is two to three times stronger (R6). Capture alone halves median consumption against "
        "the voice control (E2); the loss appears after about a century of model time (E1) and its size follows returns to scale and demand elasticity (E4); a reform "
        "restores competition, and the loss of level persists for at least the following 100 years (E3). The loss of voice lowers trust and has no detectable effect on "
        "consumption. All of this holds within a model that, without money, is far more equal than France or the United States.")
que(368, "## 8. Conclusion"); que(372, "Two extensions follow"); que(374, "### Model availability"); que(380, "### References"); que(382, "Acemoglu"); que(406, "Lindert"); que(420, "## Notas")
refs1 = "\n".join(l for i, l in enumerate(L[379:418], start=380) if i not in (382, 383, 406, 407))
a1 = "\n\n".join(["# " + T1, AUTOR, "## Abstract", RES1,
                  "**Keywords:** agent-based model, regulatory capture, market concentration, campaign finance, political voice, antitrust",
                  intro1, ln(31, 112).rstrip(), ext1, dis4.rstrip(), ln(152, 225).rstrip(), rob.rstrip(), val.rstrip(), disc, lim, "## 8. Conclusion", CON1,
                  ln(372) + " Part II takes up the extensions that this paper leaves switched off.", ln(374, 379).rstrip(), refs1]) + "\n"
a1 = cambia(a1, "(Section 5.8)", "(Section 5.5)", None)
for mal in ("E5", "E6", "E7", "λ", "loyalty", "Figure 6", "Table 5", "Table 6", "R8", "R4"):
    assert mal not in a1.split("### Model availability")[0].replace("Part II studies vote weighting, benefit-linked loyalty", "").replace("benefit-linked electoral loyalty and public debt. All of them are off", "").replace(T2, ""), mal

# ============================================================ PARTE II ===========================================================
RES2 = ("A recurrent claim about democracy holds that universal suffrage lets governments earn votes with public money, through benefits and debt, at the expense of work "
        "and growth. We test three versions of it in an agent-based society with no private money in politics. Individuals vote on taxes, "
        "spending, the retirement age, pensions, benefits and the deficit. First, weighting votes by taxes paid raises median consumption by 17% and leaves "
        "wealth concentration unchanged: the weighted electorate chooses a smaller state, fewer transfers and more public education, at the price of lower trust and more "
        "relative poverty. The model gives transfers no insurance or demand role, which favours this result. Second, when benefit recipients reward any platform that "
        "maintains their benefits, median consumption falls by 9% at loyalty λ = 3 with the menu of platforms held fixed; no clear effect is detected at λ = 1, and none "
        "under tax-weighted votes. It comes with earlier retirement and higher taxes. An additional electoral platform on the ballot has no "
        "detectable effect by itself. Third, in a slow-growing economy the option to borrow lowers consumption by about 5% without any loyalty; loyalty lowers it by a "
        "further 5% and raises defaults from 3 to 20 in 40 runs. Where growth exceeds the interest rate, debt without loyalty has no detectable cost. These experiments are exploratory: they have "
        "no global sensitivity analysis.")
INTRO2 = "\n\n".join(["## 1. Introduction",
    que(19, "A symmetric concern").replace("A symmetric concern is voiced from the other side of the debate: that under universal suffrage", "A long-standing concern about democracy is that under universal suffrage") .replace(" A model of money in democracy should be able to test both concerns with the same rules.", ""),
    PAREJA2,
    "A simulation cannot settle the historical question. It can answer a conditional one: in a society where voters choose taxes, benefits and the deficit, what happens "
    "to the median citizen when the electorate is weighted towards taxpayers, when benefit recipients vote for whoever keeps their benefits, and when the state may borrow? "
    "The three questions use the same rules as Part I, so their answers can be set beside the effect of private money, with the caveat that the dials of the two papers "
    "have no common unit.",
    "The paper makes three contributions:",
    "1. A comparison of four electorates (equal votes, two tax-weighted rules and a census rule) with endogenous taxes and spending.\n"
    "2. A test of benefit-linked electoral loyalty with a crossed control that separates the loyalty of recipients from the presence of an additional electoral platform on the ballot.\n"
    "3. A test of votable public debt, with defaults, under four rates of productivity growth."])
REL2 = "\n\n".join(["## 2. Related work",
    "**Franchise and public spending.** The historical record links the extension of the franchise to more social spending and public schooling (Lindert 2004; Acemoglu et al. 2013). "
    "Agent-based models of taxation and redistribution usually take the electorate as given. The AI Economist ([Zheng et al. 2022](https://doi.org/10.1126/sciadv.abk2607)) "
    "optimises tax schedules with a planner, and Democratic AI ([Koster et al. 2022](https://doi.org/10.1038/s41562-022-01383-x)) designs a redistribution mechanism that wins "
    "majority votes among human players; neither varies who votes or lets recipients reward the platform that pays them.",
    "**Benefits and votes.** The mechanism studied here is not clientelism in the strict sense, in which a benefit is delivered to an individual on condition of her vote. "
    "It is a reduced form in which recipients of universal benefits reward any platform that maintains or raises them. We use the term benefit-linked electoral loyalty.",
    "**The companion paper.** Part I describes the base model in full and studies private money. It finds that regulatory capture halves median consumption in the "
    "baseline economy and that electoral money does not lower it there. Part II keeps the weight of private money at zero and changes the electorate and the fiscal instruments."])
que(43, "## 3. The model"); que(47, "### 3.1"); que(51, "### 3.2"); que(85, "### 3.6"); que(87, "**Production.**"); que(97, "**Money.**"); que(109, "**Demography"); que(111, "**Legitimacy")
MOD2 = "\n\n".join(["## 3. The model",
    "The model is the one of Part I, described there with the ODD protocol ([Grimm et al. 2020](https://www.jasss.org/23/2/7.html)); the full ODD and the code are in the "
    "supplementary archive. This section summarises the base model and then describes the extensions that Part II switches on.",
    "### 3.1 Purpose\n\nThe purpose is to explain, not to predict: to identify how the composition of the electorate, the loyalty of benefit recipients and the option to borrow "
    "change long-run median consumption in a society that chooses its own taxes and spending.",
    ln(51, 84).rstrip(), "### 3.6 Submodels of the base model", ln(87, 96).rstrip(),
    "**Money.** The weight of private money κ is zero in every experiment of this paper, so the agenda, persuasion and capture channels of Part I are inactive, regulatory "
    "capture is zero and every citizen's voice is 1 under equal votes. Under weighted votes, a citizen's voice is her vote weight relative to the mean, capped at 1, and "
    "voice enters the trust signal with weight 0.25.",
    que(107, "**Election.**"), ln(109), ln(111),
    "### 3.7 Extensions used in this paper", "Four switches extend the base model. With all of them off, runs are identical seed by seed to those of Part I at κ = 0.",
    ln(117), ln(119), ln(121), cambia(ln(123), "In E6 and E7 a positive λ", "In experiments E6 and E7 a positive λ").replace("(Section 5.6)", "(Section 5.2)"), ln(125)])
que(138, "Outcomes are means"); que(144, "| Experiment"); que(150, "E7 uses a slow")
metodo = L[137].split(" In E4 the quantity of interest")[0]
DIS2 = "\n\n".join(["## 4. Experimental design",
    "Three experiments use one-person-one-vote democracy as the reference, with κ = 0 throughout, 200-year runs and 40 seeds per scenario (seeds 0–39). Their labels, "
    "E5 to E7, continue the numbering of Part I and of the code repository.",
    ln(144, 148), metodo, ln(150),
    "Two further sets of runs support the experiments. A sweep of eight values of λ (40 seeds each) traces the relation between loyalty and consumption. A grid of four "
    "rates of maximum productivity growth (30 seeds per cell) tests whether the cost of debt depends on growth; its design was fixed in a protocol committed to the code "
    "repository before running, which is a local, versioned plan and not a registration with an independent public registry. The crossed control of loyalty and "
    "electoral platform was added after a review of the draft and was not planned in advance."])
r55 = cambia(ln(226, 246), "### 5.5 Vote weighting", "### 5.1 Vote weighting")
r55 = cambia(r55, "(Table 2, Figure 6)", "(Table 1, Figure 1)"); r55 = cambia(r55, "*Figure 6. Experiments", "*Figure 1. Experiments"); r55 = cambia(r55, "*Table 2. Vote weighting", "*Table 1. Vote weighting")
r55 = cambia(r55, "Unlike private money at κ = 2, tax-weighted voting", "Unlike private money at κ = 2 in Part I, tax-weighted voting")
r56 = cambia(ln(247, 254), "### 5.6 Benefit-linked", "### 5.2 Benefit-linked"); r56 = cambia(r56, "Figure 6)", "Figure 1)"); r56 = cambia(r56, "added after the second review", "added after a review of the draft by a second AI system")
r57 = cambia(ln(255, 272), "### 5.7 Debt", "### 5.3 Debt"); r57 = cambia(r57, "*Table 3. Debt", "*Table 2. Debt"); r57 = cambia(r57, "(R8, below)", "(growth grid, below)")
r57 = cambia(r57, "(R8, 30 seeds per cell;", "(growth grid, 30 seeds per cell;")
PLA2 = ("## 6. Plausibility of the base model\n\nPart I compares the base model with stylised facts. Its public-sector size (25–40% of output without money) and its "
        "parent–child rank persistence (0.30–0.49) fall within plausible ranges. Its wealth concentration is far too low: the top 10% hold 28–35% of wealth, against "
        "59.5% in France and 70.7% in the United States (World Inequality Report 2022). No parameter was fitted to data. The conclusions below are therefore qualitative, "
        "and magnitudes in model units carry no empirical meaning.")
d347 = cambia(que(347, "**The largest loss"), "Capture at κ = 2 halves median consumption;", "In Part I, capture at κ = 2 halves median consumption;")
d349 = cambia(que(349, "**Who votes"), "neither can make a captured regulator apply it.", "Part I shows that neither could make a captured regulator apply it.")
DISC2 = "\n\n".join(["## 7. Discussion",
    "Within the model, changing who votes changes the size of the state, and the loyalty of benefit recipients has a cost that appears only when loyalty is strong. "
    "Neither changes the concentration of wealth or of markets.",
    d349, d347, que(351, "**Debt is governed"),
    "### Limitations\n\n"
    + cambia(que(357, "- **Transfers"), "no insurance value and, in E1–E4, no credit constraint on education", "no insurance value and, outside the credit-constraint scenarios, no credit constraint on education") + "\n"
    + "- **No global sensitivity analysis.** The three experiments rest on reference values and on one-parameter sweeps of loyalty and growth. They are exploratory.\n"
    + "- **Only λ = 3 has a menu control.** The intermediate values of λ in the sweep switch on loyalty and the electoral platform together.\n"
    + que(363, "* **Loyalty is an assumed").replace("* ", "- ", 1) + "\n" + que(364, "* **The electorate is young").replace("* ", "- ", 1).replace("the result of E6", "the result on loyalty") + "\n"
    + que(365, "* **Debt is domestic").replace("* ", "- ", 1) + "\n"
    + "- **Wealth concentration is under-reproduced** by the base model (Section 6), so the taxpayers who gain weight under tax-proportional votes are less concentrated than in real economies.\n"
    + "- **Closed economy with no monetary system, no private credit and no involuntary unemployment.**"])
CON2 = ("In an artificial society with no private money in politics, weighting votes by taxes paid raised median consumption by 17% and left wealth concentration close "
        "to unchanged, in a model that gives transfers no insurance or demand role. Loyalty of benefit recipients at λ = 3 lowered median consumption by about 9% with "
        "the menu held fixed, came with earlier retirement and a lower working share, and under slow growth with a further loss of about 5% and more frequent defaults. "
        "Debt without loyalty had a detectable cost only where growth was slow. The concern that motivates the paper therefore appears in the model with the expected "
        "sign and a moderate size, and only under strong loyalty. Two extensions follow: a global sensitivity analysis of these experiments, and a government that "
        "chooses its electoral platform strategically.")
que(376, "The model is written"); que(378, "**Use of AI tools.**")
disp2 = "### Model availability\n\n" + ln(376).replace("SciPy is used for the Sobol sample and Matplotlib for figures", "Matplotlib is used for figures") + "\n\n" + ln(378)
quiere = ("Acemoglu", "Chancel", "Grimm", "Koster", "Lindert", "Zheng")
refs2 = "### References\n\n" + "\n\n".join(l for l in L[381:418] if l.startswith(quiere)) + \
        "\n\nLópez Palma, M. (submitted). " + T1 + ". Companion manuscript, submitted together with this one."
a2 = "\n\n".join(["# " + T2, AUTOR, "## Abstract", RES2,
                  "**Keywords:** agent-based model, vote weighting, electoral loyalty, public debt, sovereign default, redistribution",
                  INTRO2, REL2, MOD2, DIS2, "## 5. Results", r55.rstrip(), r56.rstrip(), r57.rstrip(), PLA2, DISC2, "## 8. Conclusion", CON2, disp2, refs2]) + "\n"
sin_marcas = a2.replace("image: Figure 6", "")
for mal in ("Figure 6", "Table 3.", "Section 5.5", "Section 5.6", "Section 5.7", "Section 5.8", "### 5.5", "### 5.8", "R8", "E1–E4", "E4"):
    assert mal not in sin_marcas, mal

# ================================================ TERCERA REVISIÓN (22-11-2026): ajustes menores ================================================
DISP = ("Code, the full ODD description, a reproducibility statement, experiment scripts and the result of every individual run are available to reviewers, in a copy without "
        "author information, at [LINK TO BE INSERTED BEFORE SUBMISSION]. They will be deposited in a public archive with a permanent identifier on acceptance.")
VIEJA = "Code, the full ODD description, a reproducibility statement, experiment scripts and the result of every individual run will be deposited in the CoMSES Computational Model Library on submission."
CUANDO = (" Consumption statistics of a year are taken at the end of that year over the adults then alive, after the year's deaths and comings of age, using the consumption "
          "each of them had in the year's economy step. Output per head divides the year's output by the population at the end of the year.")
# --- Parte I
a1 = cambia(a1, "Section 5.8", "Section 5.5", None)
a1 = cambia(a1, "Voters keep choosing strong antitrust at every κ examined; the failure is one of enforcement.",
            "In the dial experiment voters keep choosing strong antitrust at every κ examined; the failure is one of enforcement.")
a1 = cambia(a1, "Outcomes are means over the last 20 years of each run.", "Outcomes are means over the last 20 years of each run." + CUANDO)
a1 = cambia(a1, VIEJA, DISP)
# --- Parte II
a2 = cambia(a2, "Outcomes are means over the last 20 years of each run.", "Outcomes are means over the last 20 years of each run." + CUANDO)
a2 = cambia(a2, VIEJA, DISP)
a2 = cambia(a2, "raises median consumption by 17% and leaves wealth concentration unchanged: the weighted electorate",
            "raises median consumption by 17%, while the top 1% wealth share stays close to 6% in the runs analysed: the weighted electorate")
a2 = cambia(a2, "(paired contrast) and leaves wealth concentration unchanged (Table 1, Figure 1).",
            "(paired contrast), while the top 1% wealth share stays between 5.6% and 6.3% in every electorate (Table 1, Figure 1).")
a2 = cambia(a2, "has a cost that appears only when loyalty is strong. Neither changes the concentration of wealth or of markets.",
            "has a cost that is established here at λ = 3. In the runs analysed neither moved the top 1% wealth share or market concentration appreciably.")
a2 = cambia(a2, "raised median consumption by 17% and left wealth concentration close to unchanged, in a model",
            "raised median consumption by 17% and left the top 1% wealth share close to 6%, in a model")
a2 = cambia(a2, "### 5.2 Benefit-linked loyalty: costly only when loyalty is strong", "### 5.2 Benefit-linked loyalty: a cost at λ = 3")
a2 = cambia(a2, "no clear effect is detected at λ = 1, and none under tax-weighted votes.",
            "none is detected under tax-weighted votes. Lower values of λ were run only together with an additional electoral platform, so they do not locate a threshold of loyalty by itself.")
a2 = cambia(a2, "The largest fall observed is at λ = 3.",
            "The largest fall observed is at λ = 3. Every point of this sweep switches on loyalty and the electoral platform together; only λ = 3 has the crossed control, so the sweep "
            "does not by itself establish a threshold for loyalty alone.")
a2 = cambia(a2, "loyalty lowers it by a further 5% and raises defaults from 3 to 20 in 40 runs.",
            "in that separate experiment, loyalty lowers consumption by about 5% relative to debt alone and raises defaults from 3 to 20 in 40 runs. The percentages of the two "
            "experiments use different scenarios and time windows and should not be added.")
a2 = cambia(a2, "and under slow growth with a further loss of about 5% and more frequent defaults.",
            "and, in the separate debt experiment under slow growth, loyalty lowered the geometric mean of median consumption by about 5% relative to debt without loyalty, with the menu held fixed and with more frequent defaults.")
a2 = cambia(a2, "with the expected sign and a moderate size, and only under strong loyalty.", "with the expected sign and a moderate size at the loyalty level for which it was isolated, λ = 3.")
a2 = cambia(a2, "Part I shows that neither could make a captured regulator apply it.",
            "Part I shows, under equal votes only, that a captured regulator does not apply what voters choose; capture was not combined with weighted votes in either paper.")
a2 = cambia(a2, "rises by 0.3·λ·ln((benefit offered + c₀) / (benefit received + c₀)), clipped to \\[−1, 1\\], where c₀ is 5% of subsistence consumption",
            "rises by 0.3·λ·c, where c is ln((benefit offered + c₀) / (benefit received + c₀)) clipped to \\[−1, 1\\] before the multiplication, and c₀ is 5% of subsistence consumption")
a2 = cambia(a2, "| E5 Vote weighting | equal, 1 + 5·taxes, proportional to taxes, census;", "| E5 Vote weighting | equal, 1 + 5·(taxes paid / mean taxes), proportional to taxes paid, census;")
a2 = cambia(a2, "| Vote = 1 + 5 × taxes paid |", "| Vote = 1 + 5 × (taxes paid / mean) |")
fila6 = [l for l in a2.split("\n") if l.startswith("| E6 Benefit-linked loyalty")][0]; fila7 = [l for l in a2.split("\n") if l.startswith("| E7 Debt")][0]
assert fila6.split("|")[3].strip() == "5" and fila7.split("|")[3].strip() == "6", (fila6, fila7)
a2 = a2.replace(fila6, fila6.replace("| 5 |", "| 9 (5 + 4 of the crossed control) |")).replace(fila7, cambia(fila7, "with tax-proportional votes |", "with tax-proportional votes; plus the crossed control |").replace("| 6 |", "| 8 (6 + 2 of the crossed control) |"))
open("docs/articulo_1_fuente.md", "w", encoding="utf-8").write(a1); open("docs/articulo_2_fuente.md", "w", encoding="utf-8").write(a2)

IA_A = "Two successive drafts were then reviewed by a second AI system at the author's request and corrected in response."
IA_B = "Successive drafts were then reviewed by a second AI system (ChatGPT, OpenAI) at the author's request and corrected in response."
a1 = cambia(a1, IA_A, IA_B); a2 = cambia(a2, IA_A, IA_B)
open("docs/articulo_1_fuente.md", "w", encoding="utf-8").write(a1); open("docs/articulo_2_fuente.md", "w", encoding="utf-8").write(a2)

def cuenta(t):
    c = t.split("### References")[0]; r = t.split("## Abstract")[1].split("**Keywords")[0]; return len(c.split("## 1. Introduction")[1].split()), len(r.split())
print("Parte I : cuerpo %d palabras, resumen %d" % cuenta(a1)); print("Parte II: cuerpo %d palabras, resumen %d" % cuenta(a2))
