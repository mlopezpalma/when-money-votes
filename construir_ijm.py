#!/usr/bin/env python3
"""Construye el PDF (y el Word) de una parte con el formato del International Journal of Microsimulation.
    python construir_ijm.py docs/ijm_parte_1.md carpeta_salida NOMBRE [--anonimo]
Normas aplicadas: A4, márgenes de 1,5 pulgadas, Times New Roman 12 a 1,5 líneas, títulos numerados, ecuaciones centradas y
numeradas a la derecha, rótulo encima de cada tabla o figura, texto de tablas en Arial 10 sin bordes, notas debajo en
Times 10, referencias APA, páginas numeradas. Requiere pandoc, python-docx y LibreOffice."""
import sys, re, os, subprocess, shutil, copy
from docx import Document
from docx.shared import Pt, Inches, RGBColor, Emu
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_TAB_ALIGNMENT, WD_LINE_SPACING
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

src, out, nombre = sys.argv[1], sys.argv[2], sys.argv[3]; anon = "--anonimo" in sys.argv
AQUI = os.path.dirname(os.path.abspath(__file__)); FIG = os.path.join(AQUI, "resultados_articulo", "figuras_ijm")
F = {"Figure 1": "fig1_dial.png", "Figure 2": "fig2_series.png", "Figure 3": "fig3_channels.png", "Figure 4": "fig4_reversibility.png",
     "Figure 5": "fig5_global.png", "Figure 5b": "fig5b_global_10seeds.png", "Figure 6": "fig6_voting.png"}
SERIF, SANS = "Times New Roman", "Arial"
ANCHO = Inches(8.27 - 3.0)                                   # A4 menos dos márgenes de 1,5 pulgadas

md = open(src, encoding="utf-8").read()
os.makedirs(out, exist_ok=True)
for k in sorted(F, key=len, reverse=True):
    if f"[image: {k}]" in md:
        shutil.copy(os.path.join(FIG, F[k]), os.path.join(out, F[k]))
        md = md.replace(f"[image: {k}]", f"![]({F[k]})")
assert "[image:" not in md

def _anchos(m):
    """Anchos de columna en puntos (Arial 10): cada columna recibe al menos su palabra o cifra más larga y el resto se reparte
    según el contenido. Dentro de los corchetes de un intervalo el espacio es indivisible, para que no se parta."""
    filas = m.group(0).strip("\n").split("\n")
    filas = [re.sub(r"\[([^\]\[|]*)\]", lambda x: "[" + x.group(1).replace(" ", "\u00a0") + "]", f) if i != 1 else f for i, f in enumerate(filas)]
    cel = [[c.strip() for c in f.strip().strip("|").split("|")] for f in filas]
    n = len(cel[0])
    if any(len(c) != n for c in cel): return "\n".join(filas) + "\n"
    PT, RELLENO, TOTAL = 5.7, 9.0, 379.0
    cuerpo = [c for i, c in enumerate(cel) if i != 1]
    minimo = [max(len(t) for c in cuerpo for t in (c[j].split(" ") or [""])) * PT + RELLENO for j in range(n)]
    deseo = [min(max(len(c[j]) for c in cuerpo) * PT + RELLENO, 150.0) for j in range(n)]
    sobra = max(TOTAL - sum(minimo), 0.0); falta = [max(d - mi, 0.0) for d, mi in zip(deseo, minimo)]
    w = [mi + (sobra * f / sum(falta) if sum(falta) else sobra / n) for mi, f in zip(minimo, falta)]
    filas[1] = "|" + "|".join("-" * max(3, round(200 * x / sum(w))) for x in w) + "|"
    return "\n".join(filas) + "\n"
md = re.sub(r"(?:^\|.*\|[ ]*\n){3,}", _anchos, md, flags=re.M)

if anon:
    md, a = re.subn(r'::: \{custom-style="IJMAuthor"\}\n.*?\n:::\n\n::: \{custom-style="IJMAffil"\}\n.*?\n:::\n', "", md, flags=re.S); assert a == 1
    md = md.replace("(López Palma, submitted)", "(Author, submitted)").replace("López Palma, M. (submitted)", "Author (submitted)")
    md = md.replace("are available at [LINK", "are available to reviewers, in a copy without author information, at [LINK")
    md = md.replace("are available at https://github.com/mlopezpalma/when-money-votes", "are available in a public repository whose address is withheld for anonymous review and given to the editor")
    assert "mlopezpalma" not in md
    for dato in ("López", "Lopez", "UPC", "Catalunya", "Terrassa", "upc.edu"): assert dato not in md, dato
    refs = md.split("## References\n")
    lista = sorted([r.strip() for r in refs[1].strip().split("\n\n")], key=lambda r: re.sub(r"[^a-z ]", "", r.lower()))
    md = refs[0] + "## References\n\n" + "\n\n".join(lista) + "\n"
open(os.path.join(out, nombre + ".md"), "w", encoding="utf-8").write(md)
docx = os.path.join(out, nombre + ".docx")
subprocess.run(["pandoc", nombre + ".md", "-o", nombre + ".docx", "--from", "markdown+pipe_tables+fenced_divs+raw_attribute", "--resource-path", "."], cwd=out, check=True)

# ---------- formato ----------
d = Document(docx)
def fuente(rpr_owner, nombre_f, pt=None, negrita=None, cursiva=None, color=True):
    f = rpr_owner.font
    rpr = rpr_owner.element.get_or_add_rPr() if hasattr(rpr_owner.element, "get_or_add_rPr") else rpr_owner._element.get_or_add_rPr()
    for viejo in rpr.findall(qn("w:rFonts")): rpr.remove(viejo)
    rf = OxmlElement("w:rFonts")
    for a in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"): rf.set(qn(a), nombre_f)
    rpr.insert(0, rf)
    if pt: f.size = Pt(pt)
    if negrita is not None: f.bold = negrita
    if cursiva is not None: f.italic = cursiva
    if color: f.color.rgb = RGBColor(0, 0, 0)

def parrafo(st, antes=0, despues=6, interlineado=1.5, alin=None, con_siguiente=None):
    pf = st.paragraph_format
    pf.space_before, pf.space_after, pf.line_spacing = Pt(antes), Pt(despues), interlineado
    if alin is not None: pf.alignment = alin
    if con_siguiente is not None: pf.keep_with_next = con_siguiente

S = {s.name: s for s in d.styles}
# valores por defecto del documento: sin fuentes de tema
dd = d.styles.element.find(qn("w:docDefaults"))
if dd is not None:
    for rf in dd.iter(qn("w:rFonts")):
        for a in list(rf.attrib): del rf.attrib[a]
        for a in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"): rf.set(qn(a), SERIF)
for nom in ("Normal", "Body Text", "First Paragraph", "Compact", "Bibliography", "Block Text"):
    if nom in S: fuente(S[nom], SERIF, 12); parrafo(S[nom])
parrafo(S["Normal"], 0, 6, 1.5, WD_ALIGN_PARAGRAPH.LEFT)
for nom, pt, cur, antes in (("Heading 1", 14, False, 18), ("Heading 2", 13, False, 18), ("Heading 3", 12, False, 12), ("Heading 4", 12, True, 12)):
    if nom in S: fuente(S[nom], SERIF, pt, True, cur); parrafo(S[nom], antes, 6, 1.5, WD_ALIGN_PARAGRAPH.LEFT, True)
for nom, pt, neg, alin, antes, desp in (("IJMTitle", 16, True, WD_ALIGN_PARAGRAPH.CENTER, 0, 12), ("IJMAuthor", 12, False, WD_ALIGN_PARAGRAPH.CENTER, 0, 0),
                                         ("IJMAffil", 11, False, WD_ALIGN_PARAGRAPH.CENTER, 0, 12)):
    if nom in S: fuente(S[nom], SERIF, pt, neg); parrafo(S[nom], antes, desp, 1.15, alin)
fuente(S["FloatLabel"], SANS, 10, True); parrafo(S["FloatLabel"], 12, 4, 1.0, WD_ALIGN_PARAGRAPH.LEFT, True)
fuente(S["FloatNote"], SERIF, 10); parrafo(S["FloatNote"], 4, 12, 1.0, WD_ALIGN_PARAGRAPH.LEFT)
fuente(S["Equation"], SERIF, 12); parrafo(S["Equation"], 6, 6, 1.5)
S["Equation"].paragraph_format.tab_stops.add_tab_stop(int(ANCHO / 2), WD_TAB_ALIGNMENT.CENTER)
S["Equation"].paragraph_format.tab_stops.add_tab_stop(int(ANCHO), WD_TAB_ALIGNMENT.RIGHT)
for nom in ("Hyperlink",):
    if nom in S: S[nom].font.color.rgb = RGBColor(0, 0, 0); S[nom].font.underline = False
# estilos de tabla: sin bordes
for el in list(d.styles.element.iter(qn("w:tcBorders"))) + list(d.styles.element.iter(qn("w:tblBorders"))): el.getparent().remove(el)

for sec in d.sections:
    sec.page_width, sec.page_height = Inches(8.27), Inches(11.69)
    sec.left_margin = sec.right_margin = sec.top_margin = sec.bottom_margin = Inches(1.5)
    sec.footer_distance = Inches(0.75)
    p = sec.footer.paragraphs[0]; p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run()
    for tipo, txt in (("begin", None), (None, "PAGE"), ("end", None)):
        if tipo: e = OxmlElement("w:fldChar"); e.set(qn("w:fldCharType"), tipo)
        else: e = OxmlElement("w:instrText"); e.text = txt
        r._r.append(e)
    fuente(r, SERIF, 10, color=False)

# tablas: Arial 10, interlineado sencillo, cabecera en negrita, ancho de página, sin bordes
for t in d.tables:
    tblPr = t._tbl.tblPr
    for b in tblPr.findall(qn("w:tblBorders")): tblPr.remove(b)
    tb = OxmlElement("w:tblBorders")
    for lado in ("top", "left", "bottom", "right", "insideH", "insideV"):
        e = OxmlElement(f"w:{lado}"); e.set(qn("w:val"), "nil"); tb.append(e)
    tblPr.append(tb)
    mar = OxmlElement("w:tblCellMar")
    for lado in ("left", "right"):
        e = OxmlElement(f"w:{lado}"); e.set(qn("w:w"), "60"); e.set(qn("w:type"), "dxa"); mar.append(e)
    tblPr.append(mar)
    for i, fila in enumerate(t.rows):
        for c in fila.cells:
            for b in c._tc.iter(qn("w:tcBorders")): b.getparent().remove(b)
            for p in c.paragraphs:
                p.paragraph_format.line_spacing = 1.0; p.paragraph_format.space_before = Pt(2); p.paragraph_format.space_after = Pt(2)
                p.alignment = WD_ALIGN_PARAGRAPH.LEFT; p.paragraph_format.keep_with_next = True      # la tabla no se separa de su nota
                for r in p.runs: fuente(r, SANS, 10, True if i == 0 else None)
        if i < len(t.rows) - 1:                                   # no partir una fila entre páginas
            trPr = fila._tr.get_or_add_trPr(); e = OxmlElement("w:cantSplit"); trPr.append(e)

# figuras: ancho de la caja de texto, centradas y unidas a su nota
for sh in d.inline_shapes:
    prop = sh.height / sh.width; sh.width = int(ANCHO); sh.height = int(ANCHO * prop)   # las figuras ya miden 5,27 pulgadas: escala 1:1
for p in d.paragraphs:
    if p._p.findall(".//" + qn("w:drawing")):
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER; p.paragraph_format.keep_with_next = True
        p.paragraph_format.space_before = Pt(0); p.paragraph_format.space_after = Pt(0); p.paragraph_format.line_spacing = 1.0
d.save(docx)
subprocess.run(["soffice", "--headless", "--convert-to", "pdf", nombre + ".docx"], cwd=out, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
for f in os.listdir(out):
    if f.endswith(".png") or f == nombre + ".md": os.remove(os.path.join(out, f))      # solo los temporales de esta construcción
print("ok", os.path.join(out, nombre + ".pdf"))
