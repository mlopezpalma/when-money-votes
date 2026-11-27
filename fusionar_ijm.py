#!/usr/bin/env python3
"""Funde las dos partes adaptadas al IJM (docs/ijm_parte_1.md y docs/ijm_parte_2.md) en un solo artículo.
    python fusionar_ijm.py   ->  docs/ijm_articulo.md
El editor del International Journal of Microsimulation indicó (26-11-2026) que un envío combinado es coherente con la
extensión habitual de la revista. No cambia ningún resultado: reordena, renumera tablas, figuras y secciones, y reescribe
las frases que remitían de una parte a la otra. Cada sustitución se comprueba con assert."""
import re, os
from adaptar_ijm import rep, div, rotulo, nota, comprobar, MARCA_VERSION, MARCA_ENLACE
AQUI = os.path.dirname(os.path.abspath(__file__)); DOCS = os.path.join(AQUI, "docs")
P1 = open(os.path.join(DOCS, "ijm_parte_1.md"), encoding="utf-8").read()
P2 = open(os.path.join(DOCS, "ijm_parte_2.md"), encoding="utf-8").read()

def tramo(md, desde, hasta):
    """Texto entre dos marcas (incluye la primera, excluye la segunda); cada marca debe aparecer una sola vez."""
    assert md.count(desde) == 1 and md.count(hasta) == 1, (md.count(desde), desde[:50], md.count(hasta), hasta[:50])
    return md[md.index(desde):md.index(hasta)]

TITULO = "When Money Votes: private money, benefit-linked loyalty and public debt in an agent-based democracy"
RESUMEN = ("Two concerns about democracy involve money: that private money sways elections or captures the regulator, and that governments earn votes with public money through "
           "benefits and debt. A dynamic agent-based microsimulation of a synthetic population examines both. Individuals work, save, inherit and vote on taxes, spending, antitrust "
           "policy, benefits and the deficit; firms earn margins that rise with concentration. Private money, with weight κ, acts through agenda-setting, "
           "persuasion, regulatory capture and a loss of voice. In the baseline economy, raising κ to 2 halves median consumption and raises the top 1% wealth share from 6% to 35%; "
           "the loss appears after about a century and persists at least 100 years after money is removed. Against a control with the three channels off, capture alone lowers median "
           "consumption by 52%, while the electoral channels alone do not lower it; they do where markets concentrate without help and persuasion is two to three times stronger. "
           "Across 300 parameter points money lowers it in 87%. Three exploratory experiments without private money follow. "
           "Weighting votes by taxes paid raises median consumption by 17%, with lower trust, in a model that gives transfers no insurance or demand role. When benefit recipients reward "
           "platforms that maintain their benefits, median consumption falls by 9% at loyalty λ = 3 with the menu held fixed. In a slow-growing economy the option to borrow "
           "lowers consumption by about 5%, and loyalty raises defaults from 3 to 20 in 40 runs. No parameter is estimated from data; results are qualitative.")

# ---------- cabecera, resumen, introducción ----------
cab = tramo(P1, '::: {custom-style="IJMTitle"}', "## Abstract")
cab = rep(cab, "When Money Votes, Part I: regulatory capture, electoral money and voice in an agent-based democracy", TITULO)
intro = tramo(P1, "## 1 Introduction", "## 2 Related work")
intro = rep(intro, "This is the first of two papers. Part I is about private money: how it changes a democracy through elections, through the regulator and through citizens' voice. "
                   "Part II (López Palma, submitted) uses the same model, with no private money, to study public money and the composition of the electorate.",
            "A second, older concern runs the other way: that under universal suffrage governments buy votes with public money, through benefits and debt, and that this erodes work and growth. "
            "The historical record links franchise extension to more social spending and public schooling (Acemoglu et al., 2013; Lindert, 2004), but causal evidence is harder to establish. "
            "The same model, with the weight of private money set to zero, answers three conditional questions about it: what happens to the median citizen when the electorate is weighted "
            "towards taxpayers, when benefit recipients vote for whoever keeps their benefits, and when the state may borrow. Because the rules are the same, the answers can be set beside "
            "the effect of private money, with the caveat that the two dials have no common unit. The two halves of the paper do not carry the same weight of evidence: the experiments on "
            "private money (E1 to E4) come with a global sensitivity analysis and robustness checks, while those on public money (E5 to E7) are exploratory.")
intro = rep(intro, "The paper makes four contributions:", "The paper makes seven contributions, four on private money and three on public money and the electorate:")
intro = rep(intro, "4. A global sensitivity analysis that states where the effect of money holds and where it fails.\n",
            "4. A global sensitivity analysis that states where the effect of money holds and where it fails.\n"
            "5. A comparison of four electorates (equal votes, two tax-weighted rules and a census rule) with endogenous taxes and spending.\n"
            "6. A test of benefit-linked electoral loyalty with a crossed control that separates the loyalty of recipients from the presence of an additional electoral platform on the ballot.\n"
            "7. A test of votable public debt, with defaults, under four rates of productivity growth.\n")

# ---------- trabajo relacionado ----------
rel = tramo(P1, "## 2 Related work", "## 3 The model")
rel = rep(rel, "Three strands of work meet in this paper. None of the models reviewed below joins electoral money, regulatory capture and market structure.",
          "Several strands of work meet in this paper. None of the models reviewed below joins electoral money, regulatory capture and market structure, or varies who votes.")
franq = tramo(P2, "**Franchise and public spending.**", "**Benefits and votes.**")
franq = rep(franq, "The AI Economist (Zheng et al., 2022) optimises tax schedules with a planner, and Democratic AI (Koster et al., 2022) designs a redistribution mechanism that wins majority "
                   "votes among human players; neither varies who votes or lets recipients reward the platform that pays them.",
            "The learning planners reviewed above do not vary who votes or let recipients reward the platform that pays them.")
rel = rel.rstrip() + "\n\n" + franq + tramo(P2, "**Benefits and votes.**", "**The companion paper.**")

# ---------- modelo ----------
mod = tramo(P1, "## 3 The model", "### 3.7 Extensions not used in this paper")
mod = rep(mod, "and under which economic conditions it does so. We judge the model",
          "and under which economic conditions it does so. A second purpose, pursued with κ = 0, is to identify how the composition of the electorate, the loyalty of benefit recipients "
          "and the option to borrow change long-run median consumption in a society that chooses its own taxes and spending. We judge the model")
ext = tramo(P2, "### 3.7 Extensions used in this paper", "### 3.8 Use of generative AI in the research process")
ext = rep(ext, "### 3.7 Extensions used in this paper", "### 3.7 Extensions used in experiments E5 to E7")
ext = rep(ext, "Four switches extend the base model. With all of them off, runs are identical seed by seed to those of Part I at κ = 0.",
          "Four switches extend the base model. They are off in experiments E1 to E4 and used, with κ = 0, in E5 to E7. With κ = 0 the agenda, persuasion and capture channels are inactive, "
          "regulatory capture is zero and every citizen's voice is 1 under equal votes.")
ext = rep(ext, "or 1 for the top half of taxpayers and 0 for the rest (census).",
          "or 1 for the top half of taxpayers and 0 for the rest (census). Under weighted votes a citizen's voice is her vote weight relative to the mean, capped at 1.")
ext = rep(ext, "a crossed control separates them (Section 5.2)", "a crossed control separates them (Section 5.7)")
ia = tramo(P1, "### 3.8 Use of generative AI in the research process", "## 4 Experimental design")

# ---------- diseño experimental ----------
d1 = tramo(P1, "## 4 Experimental design", "## 5 Results"); d2 = tramo(P2, "## 4 Experimental design", "## 5 Results")
d1 = rep(d1, "Four experiments isolate the size, the channel, the persistence and the robustness of the effect of money. All use one-person-one-vote democracy; only κ, the channel switches "
             "or the economic parameters change. Table 2 summarises them.",
         "Seven experiments are reported; Table 2 summarises them. E1 to E4 isolate the size, the channel, the persistence and the robustness of the effect of private money. All four use "
         "one-person-one-vote democracy; only κ, the channel switches or the economic parameters change. E5 to E7 set κ = 0 and vary the electorate, the loyalty of benefit recipients and "
         "the option to borrow, with one-person-one-vote democracy as the reference, 200-year runs and 40 seeds per scenario (seeds 0–39).")
d1 = rep(d1, "| Experiment | What varies | Runs | Horizon |", "| Experiment | What varies | Runs | Horizon and setting |")
d1 = rep(d1, "300 points × 2 × 10 seeds (originally 2) | 200 years |\n",
         "300 points × 2 × 10 seeds (originally 2) | 200 years |\n"
         "| E5 Vote weighting | equal, 1 + 5·(taxes paid / mean taxes), proportional to taxes paid, census; with and without credit-constrained schooling | 6 × 40 seeds | 200 years; baseline model |\n"
         "| E6 Benefit-linked loyalty | loyalty λ ∈ {0, 1, 3} under equal votes; λ ∈ {0, 3} under tax-proportional votes; plus a crossed control of loyalty {0, 3} and electoral platform {off, on} "
         "| 9 × 40 seeds (5 + 4 of the crossed control) | 200 years; welfare instruments and credit constraint on |\n"
         "| E7 Debt | no debt; debt; debt with λ = 3; the same with default without recession or bank loss, with a 1% deficit cap, and with tax-proportional votes; plus the crossed control "
         "| 8 × 40 seeds (6 + 2 of the crossed control) | 200 years; as E6, slow growth (maximum productivity growth 0.4% a year) |\n")
for fila in ("| E5 Vote weighting | equal, 1 + 5·(taxes paid / mean taxes), proportional to taxes paid, census; with and without credit-constrained schooling | 6 | baseline model |",
             "| 9 (5 + 4 of the crossed control) | welfare instruments and credit constraint on |", "| 8 (6 + 2 of the crossed control) | as E6, slow growth (maximum productivity growth 0.4% a year) |"):
    assert d2.count(fila) == 1, fila                       # las filas añadidas arriba son las de la Parte II
d1 = rep(d1, "Notes: Seeds are shared across the scenarios of an experiment. E4 samples the parameter ranges listed below the table.",
         "Notes: Seeds are shared across the scenarios of an experiment. E4 samples the parameter ranges listed below the table. E5 to E7 use κ = 0 and seeds 0–39; "
         "their crossed control was added after a review of the draft.")
cola2 = d2[d2.index("Percentage effects in E5 and E6 are"):]
assert cola2.startswith("Percentage effects in E5 and E6") and "Two further sets of runs support the experiments." in cola2
cola2 = rep(cola2, "Two further sets of runs support the experiments.", "Two further sets of runs support experiments E6 and E7.")
dis = d1.rstrip() + "\n\n" + cola2

# ---------- resultados ----------
r1 = tramo(P1, "## 5 Results", "## 6 Plausibility check against stylised facts")
r2 = tramo(P2, "### 5.1 Vote weighting: less redistribution, more output, less trust", "## 6 Plausibility of the base model")
for viejo, nuevo in (("### 5.1 Vote weighting", "### 5.6 Vote weighting"), ("### 5.2 Benefit-linked loyalty", "### 5.7 Benefit-linked loyalty"), ("### 5.3 Debt:", "### 5.8 Debt:"),
                     ("(Table 3, Figure 1)", "(Table 6, Figure 7)"), ("Figure 1: Experiments E5 to E7", "Figure 7: Experiments E5 to E7"), ("Table 3: Vote weighting (E5)", "Table 6: Vote weighting (E5)"),
                     ("(paired contrast; Table 4)", "(paired contrast; Table 7)"), ("Table 4: Debt in a slow-growing economy (E7)", "Table 7: Debt in a slow-growing economy (E7)"),
                     ("Unlike private money at κ = 2 in Part I, tax-weighted voting", "Unlike private money at κ = 2 (Section 5.2), tax-weighted voting")):
    r2 = rep(r2, viejo, nuevo)
r2, k = re.subn(r"paired contrasts over 40 seeds, Figure 1\)", "paired contrasts over 40 seeds, Figure 7)", r2); assert k == 1
for malo in ("Part I", "Figure 1", "Table 3", "Table 4", "Section 5.1", "Section 5.3", "this paper"): assert malo not in r2, malo
assert r2.count("Section 5.2") == 1          # la remisión a la descomposición por canales, añadida arriba
puente = ("The remaining three sections set the weight of private money to zero and turn to public money and the electorate. They are exploratory: they rest on reference values and "
          "one-parameter sweeps, with no global sensitivity analysis.\n\n")
r2 = rep(r2, "### 5.6 Vote weighting: less redistribution, more output, less trust\n\n", "### 5.6 Vote weighting: less redistribution, more output, less trust\n\n" + puente)

# ---------- verosimilitud ----------
ver = tramo(P1, "## 6 Plausibility check against stylised facts", "## 7 Discussion")
ver = rep(ver, "Table 6 compares the range", "Table 8 compares the range")
ver = rep(ver, "Table 6: Plausibility comparison with stylised facts", "Table 8: Plausibility comparison with stylised facts")

# ---------- discusión, limitaciones, conclusión ----------
dc1 = tramo(P1, "## 7 Discussion", "### 7.1 Limitations")
dc2 = tramo(P2, "Within the model, changing who votes changes the size of the state", "### 7.1 Limitations")
dc2 = rep(dc2, "Within the model, changing who votes changes the size of the state", "Turning to public money and the electorate (E5 to E7): within the model, changing who votes changes the size of the state")
dc2 = rep(dc2, "Part I shows, under equal votes only, that a captured regulator does not apply what voters choose; capture was not combined with weighted votes in either paper.",
          "E2 shows, under equal votes only, that a captured regulator does not apply what voters choose. Capture was not combined with weighted votes.")
dc2 = rep(dc2, "Both concerns that motivate the paper appear in the model with the expected sign. In Part I, capture at κ = 2 halves median consumption;",
          "Both concerns that motivate the paper appear in the model with the expected sign. Capture at κ = 2 halves median consumption;")
assert "Part I" not in dc2
l1 = tramo(P1, "### 7.1 Limitations", "## 8 Conclusion"); l2 = tramo(P2, "### 7.1 Limitations", "## 8 Conclusion")
def vineta(md, inicio):
    m = re.search(r"^- \*\*" + re.escape(inicio) + r".*\n", md, flags=re.M); assert m, inicio; return m.group(0)
l1 = l1.replace(vineta(l1, "Transfers have no demand or insurance role here."), vineta(l2, "Transfers have no demand or insurance role here."))
l1 = l1.replace(vineta(l1, "Wealth concentration is under-reproduced"),
                "- **Wealth concentration is under-reproduced** without money (Section 6), so the taxpayers who gain weight under tax-proportional votes are less concentrated than in real economies.\n")
nuevas = (vineta(l2, "No global sensitivity analysis.").replace("**No global sensitivity analysis.** The three experiments rest", "**No global sensitivity analysis of E5 to E7.** These three experiments rest")
          + vineta(l2, "Only λ = 3 has a menu control.") + vineta(l2, "Loyalty is an assumed parameter.") + vineta(l2, "The electorate is young.") + vineta(l2, "Debt is domestic."))
assert "No global sensitivity analysis of E5 to E7" in nuevas
lim = l1.rstrip() + "\n" + nuevas + "\n"
assert lim.count("\n- **") == 12, lim.count("\n- **")
c1 = tramo(P1, "## 8 Conclusion", "## Acknowledgements"); c2 = tramo(P2, "## 8 Conclusion", "## Acknowledgements")
c1 = c1[:c1.index("Two extensions follow.")].rstrip()
c2 = rep(c2, "## 8 Conclusion\n\n", "")
c2 = rep(c2, "In an artificial society with no private money in politics, weighting votes", "With no private money in politics, weighting votes")
c2 = rep(c2, "The concern that motivates the paper therefore appears in the model", "The concern about public money therefore appears in the model")
c2 = rep(c2, " Two extensions follow: a global sensitivity analysis of these experiments, and a government that chooses its electoral platform strategically.", "")
con = (c1 + "\n\n" + c2.strip() + "\n\nFour extensions follow. The first is an explicit lobbying game in place of the reduced-form capture function. The second is calibration to a specific "
       "economy, with wealth concentration matched at κ = 0 by adding financial returns and income risk. The third is a global sensitivity analysis of the experiments on public money. "
       "The fourth is a government that chooses its electoral platform strategically.\n\n")

# ---------- agradecimientos y referencias ----------
agr = tramo(P1, "## Acknowledgements", "## References")
refs = set()
for p in (P1, P2):
    refs |= {r.strip() for r in p.split("## References\n")[1].strip().split("\n\n") if r.strip() and not r.startswith("López Palma, M. (submitted)")}
clave = lambda r: re.sub(r"[^a-z ]", "", r.lower().replace("ó", "o"))
referencias = "## References\n\n" + "\n\n".join(sorted(refs, key=clave)) + "\n"

md = (cab + "## Abstract\n\n" + RESUMEN + "\n\n**Keywords:** agent-based microsimulation, regulatory capture, vote weighting, public debt\n\n"
      + intro + rel.rstrip() + "\n\n" + mod + ext + ia + dis.rstrip() + "\n\n" + r1.rstrip() + "\n\n" + r2.rstrip() + "\n\n" + ver + dc1.rstrip() + "\n\n" + dc2 + lim + con + agr + referencias)

# versiones de las herramientas de IA (Claude: la que consta en los 15 commits del repositorio; ChatGPT: GPT-6 Astra Pro, indicada por el autor el 27-11-2026)
assert md.count("(Claude, Anthropic; " + MARCA_VERSION + ")") == 2 and md.count("(ChatGPT, OpenAI; " + MARCA_VERSION + ")") == 2
md = md.replace("(Claude, Anthropic; " + MARCA_VERSION + ")", "(Claude Fable 5.2, Anthropic, used through Claude Code)")
md = md.replace("(ChatGPT, OpenAI; " + MARCA_VERSION + ")", "(ChatGPT, OpenAI; model GPT-6 Astra Pro)")

# enlace al material y licencia
URL = "https://github.com/mlopezpalma/when-money-votes"
assert md.count(MARCA_ENLACE) == 1 and md.count("The model code is open-source.") == 1
md = md.replace(MARCA_ENLACE, URL).replace("The model code is open-source.", "The model code is open-source (MIT licence).")

for malo in ("Part I", "Part II", "submitted)", "companion", "either paper", "first of two", "second of two", MARCA_VERSION):
    assert malo not in md, malo
for cita in re.findall(r"\(([A-Z][^()]*?\d{4})\)", md.split("## References")[0]):          # toda cita tiene su referencia
    for una in cita.split(";"):
        ap = re.match(r"\s*(?:see |e\.g\. )?([A-Z][A-Za-z'’.\-]+)", una)
        if ap and re.search(r"\d{4}", una): assert ap.group(1).rstrip(".") in referencias or ap.group(1) in ("Section", "Table", "Figure", "E", "R"), una
comprobar(md, "única")
open(os.path.join(DOCS, "ijm_articulo.md"), "w", encoding="utf-8").write(md)
