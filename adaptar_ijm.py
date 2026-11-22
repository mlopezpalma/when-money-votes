#!/usr/bin/env python3
"""Adapta las dos partes (docs/articulo_N_fuente.md) a las normas del International Journal of Microsimulation.
    python adaptar_ijm.py            ->  docs/ijm_parte_1.md, docs/ijm_parte_2.md
No cambia ningún resultado: solo formato (resumen <= 250 palabras, 4 palabras clave, rótulos de tablas y figuras
encima y numerados, ecuaciones numeradas, citas APA, declaraciones obligatorias) y la presentación del modelo
para lectores de microsimulación. Cada sustitución se comprueba con assert."""
import re, os
AQUI = os.path.dirname(os.path.abspath(__file__)); DOCS = os.path.join(AQUI, "docs")
MARCA_ENLACE = "[LINK TO BE INSERTED BEFORE SUBMISSION]"
MARCA_VERSION = "[MODEL VERSIONS TO BE CONFIRMED BY THE AUTHOR]"
TAB = "`<w:r><w:tab/></w:r>`{=openxml}"

def rep(md, viejo, nuevo, n=1):
    assert md.count(viejo) == n, (md.count(viejo), viejo[:90])
    return md.replace(viejo, nuevo)

def div(estilo, texto): return f'::: {{custom-style="{estilo}"}}\n{texto}\n:::'
def rotulo(t): return div("FloatLabel", t)
def nota(t): return div("FloatNote", t)

ECUACIONES = "\n\n".join(div("Equation", f"{TAB}{e}{TAB}({i})") for i, e in enumerate([
    "Y = A · L^0.61^ · K^0.33^ · R^0.06^ · (1 − ℓ~ins~)(1 − ℓ~dw~)", "ℓ~dw~ = ½ · ε · m^2^", "m = min(HHI/ε, 0.5)"], 1))

def citas_apa(md):
    """[Autores 2020](url) -> Autores, 2020 dentro de paréntesis; Autores ([2020](url)) -> Autores (2020)."""
    def par(m):
        a = m.group(1).replace(" and ", " & ")
        return f"({a}, {m.group(2)})"
    md = re.sub(r"\(\[([^\]\[]+?) (\d{4})\]\(https?://[^)\s]+\)\)", par, md)
    md = re.sub(r"\(\[(\d{4})\]\(https?://[^)\s]+\)\)", r"(\1)", md)
    return md

def referencias_apa(md):
    cab, refs = md.split("## References\n")
    refs = re.sub(r"doi:(10\.\S+)", r"https://doi.org/\1", refs)
    refs = re.sub(r"arXiv:(\d{4}\.\d{5})\.?", r"arXiv. https://arxiv.org/abs/\1", refs)
    refs = refs.replace("*NeurIPS 2024*. arXiv. ", "*NeurIPS 2024*. ")
    refs = rep(refs, "Grimm, V., Railsback, S. F., Vincenot, C. E., et al. (2020)",
               "Grimm, V., Railsback, S. F., Vincenot, C. E., Berger, U., Gallagher, C., DeAngelis, D. L., Edmonds, B., Ge, J., Giske, J., Groeneveld, J., "
               "Johnston, A. S. A., Milles, A., Nabe-Nielsen, J., Polhill, J. G., Radchuk, V., Rohwäder, M.-S., Stillman, R. A., Thiele, J. C., & Ayllón, D. (2020)")
    nuevas = ["Li, J., & O'Donoghue, C. (2013). A survey of dynamic microsimulation models: Uses, model structure and methodology. "
              "*International Journal of Microsimulation*, 6(2), 3–55. https://doi.org/10.34196/ijm.00082",
              "Richiardi, M. (2014). The missing link: AB models and dynamic microsimulation. In S. Leitner & F. Wall (Eds.), "
              "*Artificial Economics and Self Organization* (pp. 3–15). Springer. https://doi.org/10.1007/978-3-319-00912-4_1"]
    lista = [r.strip() for r in refs.strip().split("\n\n") if r.strip()] + nuevas
    clave = lambda r: re.sub(r"[^a-z ]", "", r.lower().replace("ó", "o"))
    lista = sorted(set(lista), key=clave)
    return cab + "## References\n\n" + "\n\n".join(lista) + "\n"

def comun(md, parte):
    md = re.sub(r"\n[A-Z][a-z]{2} \d{1,2}, \d{4} · @.*?\n", "\n", md, count=1)
    md = md.replace("&#91;", "[").replace("\\[", "[").replace("\\]", "]")
    # --- cabecera ---
    titulo = re.match(r"# (.*)\n", md).group(1)
    md = re.sub(r"^# .*\n", "", md, count=1)
    md = rep(md, "Manuel López Palma, PhD in Engineering, Licenciado (MSc) in Physics — Adjunct Professor (professor associat), Department of Electronic "
                 "Engineering, Universitat Politècnica de Catalunya (UPC), Terrassa, Spain",
             div("IJMAuthor", "Manuel López Palma") + "\n\n" +
             div("IJMAffil", "Department of Electronic Engineering, Universitat Politècnica de Catalunya (UPC), Terrassa, Spain. "
                             "Corresponding author: manuel.lopez@upc.edu"))
    md = div("IJMTitle", titulo) + "\n" + md
    # --- títulos numerados al estilo 1, 1.1 ---
    md = re.sub(r"^(#{2,3}) (\d+(?:\.\d+)?)\. ", r"\1 \2 ", md, flags=re.M)
    md = re.sub(r"^(#{2,3}) (\d+\.\d+) ", r"\1 \2 ", md, flags=re.M)
    md = rep(md, "### Limitations", "### 7.1 Limitations")
    md = rep(md, "### References", "## References")
    # --- ecuaciones numeradas ---
    md, k = re.subn(r"```latex\n.*?\n```", lambda m: ECUACIONES, md, flags=re.S); assert k == 1
    md = rep(md, "For brevity the equation leaves out four elements", "Equation 2 gives the deadweight loss and Equation 3 the Lerner margin. For brevity Equations 1 to 3 leave out four elements")
    md = rep(md, "m is the Lerner margin, ε the demand elasticity", "In Equation 1, m is the Lerner margin, ε the demand elasticity")
    # --- tablas sin rótulo del modelo y del diseño ---
    md = rep(md, "### 3.2 Entities, state variables and scales\n\n", "### 3.2 Entities, state variables and scales\n\nTable 1 lists the entities of the model and their state variables.\n\n"
             + rotulo("Table 1: Entities and state variables") + "\n\n")
    md = rep(md, "| Environment | total factor productivity A, renewable stock, mineral stock, regulatory capture (0–1) |\n",
             "| Environment | total factor productivity A, renewable stock, mineral stock, regulatory capture (0–1) |\n\n"
             + nota("Notes: Ranges in parentheses are the bounds of the variable. The policy vector is described in the text.") + "\n")
    # --- ODD / archivo ---
    md = md.replace("The ODD supplement gives every weight.", "The ODD description in the supplementary archive gives every weight.")
    md = md.replace("the ODD supplement gives in full", "the ODD description gives in full")
    md = citas_apa(md)
    return md

SEC_IA = """### 3.8 Use of generative AI in the research process

The journal asks that any use of generative AI in research design, coding or analysis be described with the methods. The author set the research questions and directed and approved the work. The design of the mechanisms, the functional forms and the default parameter values were proposed by a generative AI system (Claude, Anthropic; {v}), which also wrote the model code, the experiment and analysis scripts and the plotting scripts over several working sessions. No parameter value was estimated from data by the AI system or by the author; all defaults are listed in the ODD description. Drafts of the manuscript and the code were then reviewed in three rounds by a second AI system (ChatGPT, OpenAI; {v}) at the author's request. Those reviews led to the controls that the text marks as added after review and to corrections of the model description.

Every number in the paper is produced by deterministic scripts from fixed random seeds and can be regenerated from the archive without any AI system, so the prompts are not needed for reproduction. No generative model is active in any run reported here; the repository contains an optional language-model layer that is switched off. The figures are drawn by Matplotlib scripts from the stored outputs of the runs, and no generative model produced or altered an image.
""".format(v=MARCA_VERSION)

def agradecimientos(extra_dep):
    return f"""## Acknowledgements

**Conflict of interest.** The author declares no conflict of interest.

**Funding.** This research received no funding.

**Data and code availability.** No external dataset is used: the population is synthetic and every number in the paper comes from the model's own runs. The model code is open-source. It is written in Python with NumPy as its only dependency; {extra_dep}. Code, the full ODD description, a reproducibility statement, the experiment scripts and the output of every individual run are available at {MARCA_ENLACE} and will be deposited in a public archive with a permanent identifier on acceptance. A 200-year run of 800 initial adults takes under one second on a laptop core.

**Use of generative AI.** The model code, the experiment and analysis scripts and the first draft of the text were produced with a generative AI system (Claude, Anthropic; {MARCA_VERSION}) under the direction of the author, and successive drafts were reviewed by a second AI system (ChatGPT, OpenAI; {MARCA_VERSION}) and corrected in response. Section 3.8 describes this use. The author has checked the content and is responsible for it. No independent human review has taken place before submission.

"""

POSICION = (" In the terms of the microsimulation literature, the model is a dynamic, closed, discrete-time microsimulation with behavioural responses "
            "(Li & O'Donoghue, 2013), built as an agent-based model, a family with which dynamic microsimulation shares its origins (Richiardi, 2014). "
            "It follows individuals year by year through work, saving, taxes and benefits, schooling, fertility, death and inheritance, and makes the tax and spending rules "
            "themselves the outcome of their votes. Unlike most models in that literature, its population is synthetic and no parameter is estimated from microdata: "
            "it is a tool for comparing mechanisms and not for costing a policy in a particular country.")

def parte1():
    md = comun(open(os.path.join(DOCS, "articulo_1_fuente.md"), encoding="utf-8").read(), 1)
    # resumen (<= 250 palabras) y 4 palabras clave
    md, k = re.subn(r"## Abstract\n\n.*?\n\n\*\*Keywords:\*\*.*?\n", lambda m: "## Abstract\n\n" + RES1 + "\n\n**Keywords:** agent-based microsimulation, regulatory capture, market concentration, campaign finance\n", md, flags=re.S); assert k == 1
    # posición respecto a la microsimulación
    md = rep(md, "LLM-agent societies are too costly to replicate thousands of times.", "LLM-agent societies are too costly to replicate thousands of times." + POSICION)
    md = rep(md, "OLIGO (Wright & Sengupta, 2015), published in this journal, simulates", "OLIGO (Wright & Sengupta, 2015) simulates")
    md = rep(md, "Part I is about private money", "Part I is about private money", 1)
    md = rep(md, "(*When Money Votes, Part II: vote weighting, benefit-linked loyalty and public debt in an agent-based democracy*)", "(López Palma, submitted)")
    # tabla del diseño
    md = rep(md, "only κ, the channel switches or the economic parameters change.\n\n", "only κ, the channel switches or the economic parameters change. Table 2 summarises them.\n\n" + rotulo("Table 2: Experimental design") + "\n\n")
    md = rep(md, "300 points × 2 × 10 seeds (originally 2) | 200 years |\n", "300 points × 2 × 10 seeds (originally 2) | 200 years |\n\n" + nota("Notes: Seeds are shared across the scenarios of an experiment. E4 samples the parameter ranges listed below the table.") + "\n")
    # renumeración de referencias a tablas y figuras en el texto (las leyendas se sustituyen enteras después)
    md = rep(md, "(Table 1, Figure 3)", "(Table 3, Figure 3)")
    md = rep(md, "Table 4 compares the range", "Table 6 compares the range")
    md = rep(md, "(Figures 5a and 5b)", "(Figures 5 and 6)")
    md = rep(md, "triple the strength of persuasion and double the severity of agenda-setting.", "triple the strength of persuasion and double the severity of agenda-setting. Table 4 gives the outcomes.")
    md = rep(md, "and reinforced electoral channels with persuasion at 1, 2 and 3 times the original strength.", "and reinforced electoral channels with persuasion at 1, 2 and 3 times the original strength. Table 5 gives median consumption in each cell.")
    # leyendas: rótulo encima, notas debajo
    def figura(md, n_img, n, titulo, notas, vieja):
        md = rep(md, f"[image: Figure {n_img}]\n\n{vieja}\n", rotulo(f"Figure {n}: {titulo}") + f"\n\n[image: Figure {n_img}]\n\n" + nota("Notes: " + notas) + "\n")
        return md
    md = figura(md, "1", 1, "Outcomes by money weight κ", "Mean of the last 20 years over 40 seeds, with 95% bootstrap intervals. Median consumption is in model units.",
                "*Figure 1. Outcomes by money weight κ: mean of the last 20 years over 40 seeds, with 95% bootstrap intervals.*")
    md = figura(md, "2", 2, "Trajectories by money weight κ", "Mean trajectories over 40 seeds for each κ. Darker lines are higher κ.",
                "*Figure 2. Mean trajectories over 40 seeds for each κ. Darker lines are higher κ.*")
    md = figura(md, "3", 3, "Channel decomposition at κ = 2", "Means of the last 20 years over 40 seeds, with 95% bootstrap intervals. Same runs as Table 3.",
                "*Figure 3. Channel decomposition at κ = 2, with 95% bootstrap intervals.*")
    md = figura(md, "4", 4, "Reversibility of the effect of money", "Mean trajectories over 30 seeds. Dotted lines mark the switches at years 100 and 200.",
                "*Figure 4. Reversibility: mean trajectories over 30 seeds. Dotted lines mark the switches at years 100 and 200.*")
    md = figura(md, "5", 5, "Global sensitivity, original design with 2 seeds per point",
                "300 Latin hypercube points. Left: partial rank correlation of each parameter with the log consumption ratio (κ = 2 over κ = 0). Centre and right: the ratio against the two leading parameters.",
                "*Figure 5a. Original design, 2 seeds per point: global sensitivity over 300 Latin hypercube points. Left: partial rank correlation of each parameter with the log consumption ratio (κ = 2 over κ = 0). Centre and right: the ratio against the two leading parameters.*")
    md = figura(md, "5b", 6, "Global sensitivity, extended design with 10 seeds per point",
                "6,000 runs. Left: PRCC with 95% bootstrap intervals over points. Centre: distribution of the consumption ratio κ = 2 over κ = 0. Right: the ratio by returns to scale and demand elasticity.",
                "*Figure 5b. Extended design, 10 seeds per point (6,000 runs). Left: PRCC with 95% bootstrap intervals over points. Centre: distribution of the consumption ratio κ = 2 over κ = 0. Right: the ratio by returns to scale and demand elasticity.*")
    def tabla(md, primera_fila, n, titulo, notas, vieja):
        md = rep(md, primera_fila, rotulo(f"Table {n}: {titulo}") + "\n\n" + primera_fila)
        return rep(md, vieja + "\n", nota("Notes: " + notas) + "\n")
    md = tabla(md, "| Configuration at κ = 2 | Median consumption |", 3, "Channel decomposition at κ = 2",
               "Means of the last 20 years over 40 seeds; 95% bootstrap intervals for median consumption, in model units. The first row is the economy without money (κ = 0).",
               "*Table 1. Channel decomposition at κ = 2: means of the last 20 years over 40 seeds; 95% bootstrap intervals for median consumption.*")
    md = tabla(md, "| Electoral channels only | Median consumption |", 4, "Reinforced electoral channels in the baseline economy (R1)",
               "κ = 2 with capture off, 40 seeds; means of the last 20 years with 95% bootstrap intervals for median consumption.",
               "*Table 2. Reinforced electoral channels in the baseline economy (R1).*")
    # la tabla de R6 se traspone (escenarios en filas, ψ en columnas) para que quepa a 10 pt en la caja de texto; mismas cifras
    t = re.search(r"\| ψ \| No money \| Electoral, persuasion × 1 \|.*?\n((?:\|.*\n)+)", md); filas = [[c.strip() for c in f.strip().strip("|").split("|")] for f in t.group(0).strip().split("\n")]
    cab, datos = filas[0], filas[2:]; assert len(datos) == 4 and len(cab) == 6
    nombres = ["No money (κ = 0)", "Electoral, persuasion × 1", "Electoral, persuasion × 2", "Electoral, persuasion × 3", "Capture only"]
    nueva = "| Scenario | " + " | ".join(f"ψ = {f[0]}" for f in datos) + " |\n|---|" + "---|" * 4 + "\n" + "".join(f"| {nombres[j]} | " + " | ".join(f[j + 1] for f in datos) + " |\n" for j in range(5))
    md = md.replace(t.group(0), nueva)
    md = tabla(md, "| Scenario | ψ = 0.5 | ψ = 1.0 |", 5, "Median consumption by returns to scale and strength of the electoral channels (R6)",
               "30 seeds per cell (seeds 100–129); means of the last 20 years with 95% bootstrap intervals.",
               "*Table 3. Median consumption by returns to scale and strength of the electoral channels (R6), with 95% bootstrap intervals.*")
    # tabla de verosimilitud: la columna de fuentes pasa a la nota (las normas ponen las fuentes bajo la tabla) para que quepa a 10 pt
    t = re.search(r"\| Pattern \| Model, κ = 0 \|.*?\n((?:\|.*\n)+)", md); filas = t.group(0).strip().split("\n"); assert len(filas) == 6
    md = md.replace(t.group(0), "".join("|" + "|".join(f.strip().strip("|").split("|")[:-1]) + "|\n" for f in filas))
    md = tabla(md, "| Pattern | Model, κ = 0 | Model, κ = 2 |", 6, "Plausibility comparison with stylised facts",
               "Model columns give the 10th–90th percentile range over the 300 sampled points of the original two-seed design. No parameter was fitted to the empirical values. "
               "Sources: wealth shares, Chancel et al. (2022), country sheets; public revenue, OECD (2024); persistence, Chetty et al. (2014) and Charles and Hurst (2003).",
               "*Table 4. Plausibility comparison with stylised facts.*")
    # sección de IA en métodos, agradecimientos con las declaraciones obligatorias
    md = rep(md, "## 4 Experimental design", SEC_IA + "\n## 4 Experimental design")
    md, k = re.subn(r"### Model availability\n.*?(?=## References)", lambda m: agradecimientos("SciPy is used for the Sobol sample and Matplotlib for figures"), md, flags=re.S); assert k == 1
    md = rep(md, "Wright, M., & Sengupta, P. (2015). Modeling oligarchs' campaign donations and ideological preferences with simulated agent-based spatial elections. Journal of Artificial Societies and Social Simulation, 18(2), 3.",
             "Wright, M., & Sengupta, P. (2015). Modeling oligarchs' campaign donations and ideological preferences with simulated agent-based spatial elections. *Journal of Artificial Societies and Social Simulation*, 18(2), 3.")
    md = md.rstrip() + "\n\nLópez Palma, M. (submitted). When Money Votes, Part II: vote weighting, benefit-linked loyalty and public debt in an agent-based democracy. Companion manuscript, submitted together with this one.\n"
    return referencias_apa(md)

RES1 = ("Private money can shape a democracy by swaying elections or by capturing the regulator; the two call for different remedies. "
        "A dynamic agent-based microsimulation of a synthetic population compares them by ablation. Individuals work, save, inherit and vote on taxes, spending and antitrust policy; "
        "firms grow with returns to scale and earn margins that rise with concentration. Money, with weight κ, acts through four routes: agenda-setting, persuasion, "
        "regulatory capture and a loss of voice that lowers trust. In the baseline economy, raising κ to 2 halves median consumption and raises the top 1% wealth share "
        "from 6% to 35%. The loss appears after about a century and persists at least 100 years after money is removed, although concentration reverses within decades. "
        "Against a control with κ = 2 and the three channels off, capture alone lowers median consumption by 52%, while the electoral channels alone change who wins "
        "four elections in ten and do not lower it. Electoral money lowers consumption where markets concentrate without help and persuasion is two to three times stronger; capture is worse "
        "in every configuration examined. Across 300 parameter points money lowers it in 87%; the effect follows returns to scale and demand elasticity. "
        "Voters keep choosing strong antitrust at every κ examined; the failure is one of enforcement. No parameter is estimated from data and, without money, the model is far more equal "
        "than France or the United States, so results are qualitative. Part II studies vote weighting, benefit-linked loyalty and public debt.")

RES2 = ("A recurrent claim holds that universal suffrage lets governments earn votes with public money, through benefits and debt, at the expense of work and growth. "
        "We test three versions in a dynamic agent-based microsimulation with no private money in politics. Individuals vote on taxes, spending, "
        "pensions, benefits and the deficit. First, weighting votes by taxes paid raises median consumption by 17%, while the top 1% wealth share stays close to 6%: "
        "the weighted electorate chooses a smaller state, fewer transfers and more public education, at the price of lower trust and more relative poverty. The model gives transfers no insurance "
        "or demand role, which favours this result. Second, when benefit recipients reward any platform that maintains their benefits, median consumption falls by 9% at loyalty λ = 3 with the menu "
        "of platforms held fixed; no fall is detected under tax-weighted votes. Lower values of λ were run only with an additional electoral "
        "platform, which has no detectable effect by itself, so they do not locate a threshold. Third, in a slow-growing economy the option to borrow lowers consumption by about 5% "
        "without any loyalty; there, loyalty lowers it by about 5% relative to debt alone and raises defaults from 3 to 20 in 40 runs. The two experiments differ in scenarios and time windows; "
        "their percentages should not be added. Where growth exceeds the interest rate, debt without loyalty has no detectable cost. "
        "No parameter is estimated from data, and the experiments are exploratory, without a global sensitivity analysis.")

def parte2():
    md = comun(open(os.path.join(DOCS, "articulo_2_fuente.md"), encoding="utf-8").read(), 2)
    md, k = re.subn(r"## Abstract\n\n.*?\n\n\*\*Keywords:\*\*.*?\n", lambda m: "## Abstract\n\n" + RES2 + "\n\n**Keywords:** agent-based microsimulation, vote weighting, public debt, redistribution\n", md, flags=re.S); assert k == 1
    md = rep(md, "(Lindert 2004; Acemoglu et al. 2013)", "(Acemoglu et al., 2013; Lindert, 2004)", 2)
    md = rep(md, "(World Inequality Report 2022)", "(Chancel et al., 2022)")
    md = rep(md, "Part I (*When Money Votes, Part I: regulatory capture, electoral money and voice in an agent-based democracy*) is about private money",
             "Part I (López Palma, submitted) is about private money")
    md = rep(md, "with the caveat that the dials of the two papers have no common unit.",
             "with the caveat that the dials of the two papers have no common unit." + POSICION.replace(" In the terms", "\n\nIn the terms"))
    md = rep(md, "The model is the one of Part I, described there with the ODD protocol (Grimm et al., 2020)", "The model is the one of Part I (López Palma, submitted), described there with the ODD protocol (Grimm et al., 2020)")
    md = rep(md, "40 seeds per scenario (seeds 0–39). Their labels,", "40 seeds per scenario (seeds 0–39); Table 2 summarises them. Their labels,")
    md = rep(md, "| Experiment | What varies | Scenarios | Setting |", rotulo("Table 2: Experimental design") + "\n\n| Experiment | What varies | Scenarios | Setting |")
    md = rep(md, "| as E6, slow growth (maximum productivity growth 0.4% a year) |\n", "| as E6, slow growth (maximum productivity growth 0.4% a year) |\n\n"
             + nota("Notes: All scenarios use κ = 0, 200-year runs and seeds 0–39. The crossed control was added after a review of the draft.") + "\n")
    md = rep(md, "(Table 1, Figure 1)", "(Table 3, Figure 1)")
    md = rep(md, "[image: Figure 6]\n\n*Figure 1. Experiments E5–E7: 40 seeds per scenario, 95% bootstrap intervals. E5 and E6 show median consumption over the last 20 years; E7 shows the relative change in the geometric mean of median consumption over years 21–200 against the no-debt scenario, with paired intervals. Green bars are the crossed control that separates loyalty from the electoral platform.*\n",
             rotulo("Figure 1: Experiments E5 to E7") + "\n\n[image: Figure 6]\n\n" + nota("Notes: 40 seeds per scenario, 95% bootstrap intervals. E5 and E6 show median consumption over the last 20 years; E7 shows the relative change in the geometric mean of median consumption over years 21–200 against the no-debt scenario, with paired intervals. Green bars are the crossed control that separates loyalty from the electoral platform.") + "\n")
    md = rep(md, "| Electorate | Median consumption |", rotulo("Table 3: Vote weighting (E5)") + "\n\n| Electorate | Median consumption |")
    md = rep(md, "*Table 1. Vote weighting (E5): means of the last 20 years over 40 seeds; 95% bootstrap intervals for median consumption.*\n",
             nota("Notes: Means of the last 20 years over 40 seeds; 95% bootstrap intervals for median consumption, in model units.") + "\n")
    md = rep(md, "| Scenario | Geometric mean of median consumption,", rotulo("Table 4: Debt in a slow-growing economy (E7)") + "\n\n| Scenario | Geometric mean of median consumption,")
    md = rep(md, "*Table 2. Debt in a slow-growing economy (E7): 40 seeds, 200 years. In the rows with λ = 3 the electoral platform is also on the ballot.*\n",
             nota("Notes: 40 seeds, 200 years. In the rows with λ = 3 the electoral platform is also on the ballot. The first column is a paired contrast with its 95% bootstrap interval.") + "\n")
    md = rep(md, "with no loyalty at all (paired contrast). Debt settles", "with no loyalty at all (paired contrast; Table 4). Debt settles")
    md = rep(md, "## 4 Experimental design", SEC_IA + "\n## 4 Experimental design")
    md, k = re.subn(r"### Model availability\n.*?(?=## References)", lambda m: agradecimientos("Matplotlib is used for figures"), md, flags=re.S); assert k == 1
    return referencias_apa(md)

def comprobar(md, parte):
    res = re.search(r"## Abstract\n\n(.*?)\n\n\*\*Keywords:\*\* (.*?)\n", md, flags=re.S)
    n = len(res.group(1).split()); kw = [k.strip() for k in res.group(2).split(",")]
    assert n <= 250, n; assert len(kw) <= 4, kw
    for malo in ["JASSS", "this journal", "](http", "*Table ", "*Figure ", "Figure 5a", "Figure 5b", "doi:", "```"]:
        assert malo not in re.sub(r"\[image: [^\]]*\]", "", md.split("## References")[0]), (parte, malo)
    assert "Draft for" not in md
    rot = re.findall(r"^(Table|Figure) (\d+): ", md, flags=re.M)
    for tipo in ("Table", "Figure"):
        nums = [int(b) for a, b in rot if a == tipo]; assert nums == list(range(1, len(nums) + 1)), (tipo, nums)
        for i in nums: assert re.search(rf"{tipo}s? (?:\d+ (?:and|to) )?{i}\b(?!:)", md), f"{tipo} {i} sin cita en el texto"
    cuerpo = md.split("## References")[0]
    cuerpo = re.sub(r"(?m)^\|.*\n", "", cuerpo); cuerpo = re.sub(r":::.*?\n:::", "", cuerpo, flags=re.S)
    print(f"Parte {parte}: resumen {n} palabras, {len(kw)} palabras clave, {len(cuerpo.split())} palabras de texto (sin tablas, rótulos ni referencias), "
          f"{sum(a == 'Table' for a, b in rot)} tablas, {sum(a == 'Figure' for a, b in rot)} figuras")

if __name__ == "__main__":
    for i, f in ((1, parte1), (2, parte2)):
        md = f(); comprobar(md, i)
        open(os.path.join(DOCS, f"ijm_parte_{i}.md"), "w", encoding="utf-8").write(md)
