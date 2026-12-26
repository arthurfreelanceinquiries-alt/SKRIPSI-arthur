r"""
build_proposal_word.py
Generates a publication-grade, FEB UKRIDA 2023-compliant Microsoft Word (.docx)
thesis proposal directly from canonical TeX and Markdown sources.

Standards:
- Paper: ISO A4 (21.0 x 29.7 cm)
- Margins: Left 4.0 cm, Right 3.0 cm, Top 3.0 cm, Bottom 3.0 cm
- Font: Times New Roman 12 pt, 1.5 Line Spacing, Justified, 1.25 cm First-Line Indent
- Frontmatter: Roman numerals (i, ii, iii...), Academic Forms
- Main Text: Arabic numerals (1, 2, 3...)
- Tables: Strict APA 7th Edition open format (top/bottom 1pt, header 0.75pt, no vertical lines)
- Figures: Centered 300 DPI vector-rendered graphics
- Equations: Native Microsoft Word OMML equations
"""

import os
import re
import sys
import subprocess
import tempfile
import shutil
import copy
from pathlib import Path
import docx
from docx import Document
from docx.shared import Pt, Cm, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING, WD_TAB_ALIGNMENT, WD_TAB_LEADER, WD_BREAK
from docx.enum.section import WD_SECTION, WD_SECTION_START
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import parse_xml, OxmlElement
from docx.oxml.ns import nsdecls, qn

# Ensure UTF-8 output
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8', errors='replace')

# ============================================================================
# HYBRID PANDOC OMML ENGINE SETUP
# ============================================================================

def get_pandoc_path():
    """Locate pandoc executable on Windows."""
    p = shutil.which('pandoc')
    if p and os.path.exists(p):
        return p
    candidates = [
        r"C:\Users\arthu\AppData\Local\Pandoc\pandoc.exe",
        r"C:\Program Files\Pandoc\pandoc.exe",
        os.path.expandvars(r"%LOCALAPPDATA%\Pandoc\pandoc.exe"),
        os.path.expandvars(r"%ProgramFiles%\Pandoc\pandoc.exe"),
    ]
    for c in candidates:
        if os.path.exists(c):
            return c
    return None

PANDOC_EXE = get_pandoc_path()
HAS_OMML = PANDOC_EXE is not None
if HAS_OMML:
    print(f"[INFO] Hybrid Pandoc OMML engine active: {PANDOC_EXE}")
else:
    print("[WARN] Pandoc not found. Equations will use fallback format.")


def latex_to_omml_pandoc(formula_latex: str):
    """Converts a LaTeX formula into a native Word OMML (<m:oMathPara> or <m:oMath>) element via Pandoc."""
    if not PANDOC_EXE:
        return None

    clean_tex = formula_latex.strip().strip('$').strip()
    latex_input = f"\\begin{{equation*}}\n{clean_tex}\n\\end{{equation*}}"

    with tempfile.NamedTemporaryFile(suffix='.docx', delete=False) as tmp:
        tmp_path = tmp.name

    try:
        res = subprocess.run(
            [PANDOC_EXE, '-f', 'latex', '-t', 'docx', '-o', tmp_path],
            input=latex_input,
            text=True,
            encoding='utf-8',
            capture_output=True
        )
        if res.returncode == 0 and os.path.exists(tmp_path):
            temp_doc = docx.Document(tmp_path)
            for p in temp_doc.paragraphs:
                for c in p._p:
                    if 'oMathPara' in c.tag or 'oMath' in c.tag:
                        return copy.deepcopy(c)
        return None
    except Exception as e:
        print(f"[WARN] Error converting equation via Pandoc: {e}")
        return None
    finally:
        if os.path.exists(tmp_path):
            try:
                os.remove(tmp_path)
            except Exception:
                pass


# ============================================================================
# XML & STYLING HELPERS
# ============================================================================

def set_cell_margins(cell, top=100, bottom=100, left=150, right=150):
    """Set inner cell padding in twips (1 pt = 20 twips)."""
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = OxmlElement('w:tcMar')
    for m, val in [('top', top), ('bottom', bottom), ('left', left), ('right', right)]:
        node = OxmlElement(f'w:{m}')
        node.set(qn('w:w'), str(val))
        node.set(qn('w:type'), 'dxa')
        tcMar.append(node)
    tcPr.append(tcMar)


def set_cell_shading(cell, color_hex="F2F2F2"):
    """Set background color of a cell."""
    tcPr = cell._tc.get_or_add_tcPr()
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{color_hex}"/>')
    tcPr.append(shd)


def remove_table_borders(table):
    """Remove all borders from a table (for borderless identity & signature blocks)."""
    tblPr = table._tbl.tblPr
    borders = parse_xml(f'''
        <w:tblBorders {nsdecls("w")}>
            <w:top w:val="none"/>
            <w:left w:val="none"/>
            <w:bottom w:val="none"/>
            <w:right w:val="none"/>
            <w:insideH w:val="none"/>
            <w:insideV w:val="none"/>
        </w:tblBorders>
    ''')
    for existing in tblPr.findall(qn('w:tblBorders')):
        tblPr.remove(existing)
    tblPr.append(borders)


def set_col_widths_fixed(table, col_widths):
    """Set explicit fixed column widths at both table grid and cell levels."""
    tblPr = table._tbl.tblPr
    for ex in tblPr.findall(qn('w:tblLayout')):
        tblPr.remove(ex)
    tblLayout = parse_xml(f'<w:tblLayout {nsdecls("w")} w:type="fixed"/>')
    tblPr.append(tblLayout)

    tblGrid = table._tbl.find(qn('w:tblGrid'))
    if tblGrid is None:
        tblGrid = OxmlElement('w:tblGrid')
        table._tbl.insert(list(table._tbl).index(tblPr) + 1, tblGrid)
    else:
        tblGrid.clear()

    for w in col_widths:
        gridCol = OxmlElement('w:gridCol')
        w_dxa = int(w.twips if hasattr(w, 'twips') else (w * 567 if isinstance(w, (int, float)) else w))
        gridCol.set(qn('w:w'), str(w_dxa))
        tblGrid.append(gridCol)

    for row in table.rows:
        for c_idx, cell in enumerate(row.cells):
            if c_idx < len(col_widths):
                cell.width = col_widths[c_idx]
                tcPr = cell._tc.get_or_add_tcPr()
                for tcW in tcPr.findall(qn('w:tcW')):
                    tcPr.remove(tcW)
                w_dxa = int(col_widths[c_idx].twips if hasattr(col_widths[c_idx], 'twips') else (col_widths[c_idx] * 567 if isinstance(col_widths[c_idx], (int, float)) else col_widths[c_idx]))
                new_tcW = parse_xml(f'<w:tcW {nsdecls("w")} w:w="{w_dxa}" w:type="dxa"/>')
                tcPr.append(new_tcW)


def apply_apa7_table_borders(table):
    """Apply strict APA 7th Edition open table borders (no vertical lines, 3 horizontal rules)."""
    tblPr = table._tbl.tblPr
    borders = parse_xml(f'''
        <w:tblBorders {nsdecls("w")}>
            <w:top w:val="single" w:sz="8" w:space="0" w:color="000000"/>
            <w:left w:val="none"/>
            <w:bottom w:val="single" w:sz="8" w:space="0" w:color="000000"/>
            <w:right w:val="none"/>
            <w:insideH w:val="none"/>
            <w:insideV w:val="none"/>
        </w:tblBorders>
    ''')
    for existing in tblPr.findall(qn('w:tblBorders')):
        tblPr.remove(existing)
    tblPr.append(borders)

    # Apply bottom border to header row (row 0)
    if len(table.rows) > 0:
        for cell in table.rows[0].cells:
            tcPr = cell._tc.get_or_add_tcPr()
            tcBorders = parse_xml(f'''
                <w:tcBorders {nsdecls("w")}>
                    <w:bottom w:val="single" w:sz="6" w:space="0" w:color="000000"/>
                </w:tcBorders>
            ''')
            for existing in tcPr.findall(qn('w:tcBorders')):
                tcPr.remove(existing)
            tcPr.append(tcBorders)

    # Ensure rows do not split across pages and header repeats
    for i, row in enumerate(table.rows):
        trPr = row._tr.get_or_add_trPr()
        trPr.append(parse_xml(f'<w:cantSplit {nsdecls("w")}/>'))
        if i == 0:
            trPr.append(parse_xml(f'<w:tblHeader {nsdecls("w")}/>'))


def add_page_number_to_footer(section, is_roman=False, start_num=None):
    """Configure footer per Pedoman FEB UKRIDA 2023 §3.2:
    - Frontmatter (is_roman=True): Roman numeral centered at bottom, no institution prefix.
    - Main text (is_roman=False): Accent Bar 4 ('Universitas Kristen Krida Wacana | N') bottom right.
    """
    footer = section.footer
    p = footer.paragraphs[0]
    try:
        p.style = 'Footer'
    except Exception:
        pass
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER if is_roman else WD_ALIGN_PARAGRAPH.RIGHT
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(0)
    p.paragraph_format.line_spacing = 1.0
    p.paragraph_format.first_line_indent = Cm(0)

    if not is_roman:
        run_text = p.add_run("Universitas Kristen Krida Wacana | ")
        run_text.font.name = "Times New Roman"
        run_text.font.size = Pt(10)
        run_text.font.bold = True
        run_text.font.color.rgb = RGBColor(0, 0, 0)

    # Fallback initial value for Google Docs Web and previewers
    if is_roman:
        def int_to_roman(n):
            val = [1000, 900, 500, 400, 100, 90, 50, 40, 10, 9, 5, 4, 1]
            syb = ["m", "cm", "d", "cd", "c", "xc", "l", "xl", "x", "ix", "v", "iv", "i"]
            res = ""
            for i in range(len(val)):
                while n >= val[i]:
                    res += syb[i]
                    n -= val[i]
            return res
        fallback_val = int_to_roman(start_num) if start_num is not None else "ii"
    else:
        fallback_val = str(start_num if start_num is not None else 1)

    # Insert Word Page Number field with explicit Run Properties (Times New Roman 10pt Bold Black)
    # w:val="20" means 20 half-points = 10 pt.
    fld_xml = (
        f'<w:fldSimple {nsdecls("w")} w:instr="PAGE">'
        f'<w:r>'
        f'<w:rPr>'
        f'<w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman" w:cs="Times New Roman"/>'
        f'<w:b/>'
        f'<w:bCs/>'
        f'<w:sz w:val="20"/>'
        f'<w:szCs w:val="20"/>'
        f'<w:color w:val="000000"/>'
        f'</w:rPr>'
        f'<w:t>{fallback_val}</w:t>'
        f'</w:r>'
        f'</w:fldSimple>'
    )
    fld = parse_xml(fld_xml)
    p._p.append(fld)

    # Configure section page numbering restart and format
    sectPr = section._sectPr
    pgNumType = sectPr.find(qn('w:pgNumType'))
    if pgNumType is None:
        pgNumType = OxmlElement('w:pgNumType')
        sectPr.append(pgNumType)

    if is_roman:
        pgNumType.set(qn('w:fmt'), 'lowerRoman')
    else:
        pgNumType.set(qn('w:fmt'), 'decimal')

    if start_num is not None:
        pgNumType.set(qn('w:start'), str(start_num))


def add_equation_paragraph(doc, formula_latex, align=WD_ALIGN_PARAGRAPH.CENTER, eq_num=None):
    """Insert a native OMML equation or clean fallback formula, optionally with right-aligned equation number (X.Y)."""
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(6)
    p.paragraph_format.space_after = Pt(6)
    p.paragraph_format.line_spacing = 1.5
    p.paragraph_format.first_line_indent = Cm(0)

    if eq_num:
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p.paragraph_format.left_indent = Cm(0)
        p.paragraph_format.right_indent = Cm(0)
        _clear_latent_tab_stops(p)
        pPr = p._p.get_or_add_pPr()
        pPr.append(parse_xml(f'<w:tabs {nsdecls("w")}><w:tab w:val="center" w:pos="3969"/><w:tab w:val="right" w:pos="7938"/></w:tabs>'))
        r_tab1 = p.add_run("\t")
        make_run_pure_black(r_tab1, "Times New Roman", Pt(12))
    else:
        p.alignment = align

    if HAS_OMML:
        elem = latex_to_omml_pandoc(formula_latex)
        if elem is not None:
            if eq_num and elem.tag.endswith('oMathPara'):
                for child in list(elem):
                    if child.tag.endswith('oMath'):
                        p._p.append(copy.deepcopy(child))
                        break
                else:
                    p._p.append(elem)
            else:
                p._p.append(elem)
            if eq_num:
                r_num = p.add_run(f"\t({eq_num})")
                make_run_pure_black(r_num, "Times New Roman", Pt(12))
            return p

    # Fallback clean text — full LaTeX to Unicode conversion
    clean_math = formula_latex
    clean_math = re.sub(r'(\d)\{,\}(\d)', r'\1,\2', clean_math)
    clean_math = clean_math.replace(r'\widehat{Y}', 'Ŷ').replace(r'\hat{Y}', 'Ŷ')
    clean_math = clean_math.replace(r'\alpha', 'α').replace(r'\beta', 'β')
    clean_math = clean_math.replace(r'\ge', '≥').replace(r'\geq', '≥')
    clean_math = clean_math.replace(r'\le', '≤').replace(r'\leq', '≤')
    clean_math = clean_math.replace(r'\cdot', ' · ').replace(r'\times', ' × ').replace(r'\pm', ' ± ')
    clean_math = clean_math.replace(r'\Delta', 'Δ').replace(r'\epsilon', 'ε')
    clean_math = clean_math.replace(r'\partial', '∂').replace(r'\approx', '≈')
    clean_math = clean_math.replace(r'\rightarrow', '→')
    clean_math = re.sub(r"\\text\{([^}]+)\}", r"\1", clean_math)
    clean_math = re.sub(r"\\mathrm\{([^}]+)\}", r"\1", clean_math)
    sub_map = str.maketrans('0123456789', '₀₁₂₃₄₅₆₇₈₉')
    sup_map = str.maketrans('0123456789', '⁰¹²³⁴⁵⁶⁷⁸⁹')
    clean_math = re.sub(r'_\{([0-9]+)\}\^\*', lambda m: m.group(1).translate(sub_map) + '*', clean_math)
    clean_math = re.sub(r'_([0-9])\^\*', lambda m: m.group(1).translate(sub_map) + '*', clean_math)
    clean_math = clean_math.replace(r'M^*', 'M*')
    clean_math = re.sub(r'_\{([0-9]+)\}', lambda m: m.group(1).translate(sub_map), clean_math)
    clean_math = re.sub(r'\^\{([0-9]+)\}', lambda m: m.group(1).translate(sup_map), clean_math)
    clean_math = re.sub(r'_([0-9])', lambda m: m.group(1).translate(sub_map), clean_math)
    clean_math = re.sub(r'\^([0-9])', lambda m: m.group(1).translate(sup_map), clean_math)
    clean_math = re.sub(r'[{}]', '', clean_math)
    clean_math = re.sub(r'\\+', '', clean_math)
    clean_math = re.sub(r'\s+', ' ', clean_math).strip()
    clean_math = re.sub(r'(?<=\s)-(?=\s)', '−', clean_math)
    clean_math = re.sub(r'(?<![A-Za-z0-9⁰¹²³⁴⁵⁶⁷⁸⁹])-(?=\d)', '−', clean_math)
    if eq_num and len(clean_math) > 72:
        split_cands = [m.start() + 1 for m in re.finditer(r'\s[+−]\s', clean_math)]
        if split_cands:
            mid = len(clean_math) // 2
            best_pos = min(split_cands, key=lambda pos: abs(pos - mid))
            part1 = clean_math[:best_pos].strip()
            part2 = clean_math[best_pos:].strip()
            run1 = p.add_run(part1)
            make_run_pure_black(run1, "Cambria Math", Pt(11), italic=True)
            run1.add_break(WD_BREAK.LINE)
            r_tab2 = p.add_run("\t")
            make_run_pure_black(r_tab2, "Times New Roman", Pt(12))
            run2 = p.add_run(part2)
            make_run_pure_black(run2, "Cambria Math", Pt(11), italic=True)
            r_num = p.add_run(f"\t({eq_num})")
            make_run_pure_black(r_num, "Times New Roman", Pt(12))
            return p
    run = p.add_run(clean_math)
    make_run_pure_black(run, "Cambria Math", Pt(11), italic=True)
    if eq_num:
        r_num = p.add_run(f"\t({eq_num})")
        make_run_pure_black(r_num, "Times New Roman", Pt(12))
    return p


def _convert_inline_math_expr(expr: str) -> str:
    """Generic converter for any remaining $...$ inline math expression into clean Word-safe text."""
    m = expr.strip()
    m = re.sub(r'(\d)\{,\}(\d)', r'\1,\2', m)
    m = re.sub(r'\\sqrt\{\\text\{([^}]*)\}\}', r'√\1', m)
    m = re.sub(r'\\sqrt\{([^}]*)\}', r'√\1', m)
    m = m.replace(r'\widehat{Y}', '*Ŷ*').replace(r'\hat{Y}', '*Ŷ*')
    m = m.replace(r'\hat{\sigma}_i', '*σ̂*ᵢ').replace(r'\hat{\sigma}', '*σ̂*')
    m = m.replace(r'\bar{X}_i', '*X̄*ᵢ').replace(r'\bar{X}', '*X̄*').replace(r'\bar{M}', '*M̄*')
    m = m.replace(r'\text{Adjusted } R^2', '*Adjusted R*²')
    m = m.replace(r'\Delta R^2_{\text{kuad}}', 'Δ*R*² kuad')
    m = m.replace(r'\Delta R^2', 'Δ*R*²')
    m = m.replace(r'R^2', '*R*²')
    m = re.sub(r'X_\{(\d+)c\}', r'*X*\1c', m)
    m = re.sub(r'\\text\{([^}]*)\}', r'\1', m)
    m = re.sub(r'\\mathrm\{([^}]*)\}', r'\1', m)
    m = m.replace(r'\max', 'max')
    m = m.replace(r'\Delta', 'Δ').replace(r'\alpha', 'α').replace(r'\beta', 'β')
    m = m.replace(r'r_{\phi}', '*r*φ').replace(r'\varphi', 'φ').replace(r'\phi', 'φ')
    m = m.replace(r'\sigma', 'σ').replace(r'\chi', 'χ').replace(r'\epsilon', 'ε')
    m = m.replace(r'\partial', '∂').replace(r'\approx', '≈').replace(r'\in', '∈')
    m = m.replace(r'\rightarrow', '→').replace(r'\leftarrow', '←').replace(r'\Rightarrow', '⇒')
    m = m.replace(r'\ge', '≥').replace(r'\geq', '≥').replace(r'\le', '≤').replace(r'\leq', '≤')
    m = m.replace(r'\cdot', ' · ').replace(r'\times', ' × ').replace(r'\pm', ' ± ').replace(r'\bullet', '•')
    m = m.replace(r'\,', ' ').replace(r'\;', ' ').replace(r'\%', '%')

    # Centered variables (safe placeholder tokens so bold **...** never collides with trailing *)
    m = re.sub(r'b_\{X_\{?1\}?\^\*\s*(?:\\cdot|·)\s*M\^\*\}', 'b(X₁* · M*)', m)
    m = re.sub(r'b_\{X_\{?3\}?\^\*\s*(?:\\cdot|·)\s*M\^\*\}', 'b(X₃* · M*)', m)
    m = re.sub(r'b_\{X_\{?1\}?\^\*\}', 'b(X₁*)', m)
    m = re.sub(r'b_\{X_\{?2\}?\^\*\}', 'b(X₂*)', m)
    m = re.sub(r'b_\{X_\{?3\}?\^\*\}', 'b(X₃*)', m)
    m = re.sub(r'X_\{?1\}?\^\*', '___C_X1___', m)
    m = re.sub(r'X_\{?2\}?\^\*', '___C_X2___', m)
    m = re.sub(r'X_\{?3\}?\^\*', '___C_X3___', m)
    m = re.sub(r'X_\{?i\}?\^\*', '___C_Xi___', m)
    m = re.sub(r'M\^\*', '___C_M___', m)

    # Subscripted named metrics (e.g. p_{OLS}, t_{HC3}, r_{hitung}, r_{tabel})
    m = re.sub(r'\b([ptrFR])_\{?([A-Za-z0-9 ]+)\}?', r'*\1* \2', m)

    sub_map = str.maketrans('0123456789i', '₀₁₂₃₄₅₆₇₈₉ᵢ')
    sup_map = str.maketrans('0123456789-', '⁰¹²³⁴⁵⁶⁷⁸⁹⁻')
    m = re.sub(r'([A-Za-zαβ])_\{?([0-9i]+)\}?', lambda x: x.group(1) + x.group(2).translate(sub_map), m)
    m = re.sub(r'\^\{([0-9\-]+)\}', lambda x: x.group(1).translate(sup_map), m)
    m = re.sub(r'\^([0-9])', lambda x: x.group(1).translate(sup_map), m)

    # Italicize standalone single-letter stats variables (not inside words or ___C_*___ placeholders)
    m = re.sub(r'(?<![A-Za-z*_])(df|[bnpWtDFNWkXYZMe])(?![A-Za-z*_₀₁₂₃₄₅₆₇₈₉ᵢ])', r'*\1*', m)
    m = m.replace('b(X₁* · M*)', '*b*(X₁* · M*)').replace('b(X₃* · M*)', '*b*(X₃* · M*)')
    m = m.replace('b(X₁*)', '*b*(X₁*)').replace('b(X₂*)', '*b*(X₂*)').replace('b(X₃*)', '*b*(X₃*)')

    # Clean minus sign before digits or standalone
    m = re.sub(r'(?<![A-Za-z0-9⁰¹²³⁴⁵⁶⁷⁸⁹])-(?=\d|\s|$)', '−', m)
    m = re.sub(r'[{}]', '', m)
    m = re.sub(r'\\+', '', m)
    m = re.sub(r'\s+', ' ', m).strip()
    return m


def clean_academic_text(text: str) -> str:
    """Cleans raw LaTeX citations, math expressions, and artifact syntax into publication-grade text."""
    if not text:
        return text

    # 0. Normalisasi aksen LaTeX ke Unicode (mencegah bocoran mentah)
    text = re.sub(r'\\c\{c\}|\\c\s*c|\\c\{C\}|\\c\s*C', 'ç', text)
    text = re.sub(r'\\~\{a\}|\\~\s*a', 'ã', text)
    text = re.sub(r'\\~\{o\}|\\~\s*o', 'õ', text)
    text = re.sub(r"\\'\{a\}|\\'\s*a", 'á', text)
    text = re.sub(r"\\'\{e\}|\\'\s*e", 'é', text)
    text = re.sub(r"\\'\{i\}|\\'\s*i", 'í', text)
    text = re.sub(r"\\'\{o\}|\\'\s*o", 'ó', text)
    text = re.sub(r"\\'\{u\}|\\'\s*u", 'ú', text)
    text = re.sub(r'\\\^\{a\}|\\\^\s*a', 'â', text)
    text = re.sub(r'\\\^\{e\}|\\\^\s*e', 'ê', text)
    text = re.sub(r'\\\^\{o\}|\\\^\s*o', 'ô', text)
    text = re.sub(r'\\\"\{u\}|\\\"\s*u', 'ü', text)
    text = re.sub(r'\\\"\{O\}|\\\"\s*O', 'Ö', text)
    text = re.sub(r'\\\"\{o\}|\\\"\s*o', 'ö', text)
    text = re.sub(r'\\`\{a\}|\\`\s*a', 'à', text)
    text = re.sub(r'\\`\{e\}|\\`\s*e', 'è', text)

    # 0a. Hardening anti-bocoran sintaks (temuan revisi Sylvia 23 Sep 2026 & 03 Okt 2026):
    # \% di ujung paragraf, sisa backslash, \url, \ref, dan \phantomsection yatim.
    text = text.replace(r'\%', '%')
    text = re.sub(r'\\phantomsection\s*', '', text)
    text = re.sub(r'\\noindent\s*', '', text)
    text = re.sub(r'\\centering\s*', '', text)
    text = re.sub(r'\\raggedright\s*', '', text)
    text = re.sub(r'\\clearpage\s*', '', text)
    text = re.sub(r'\\newpage\s*', '', text)
    text = re.sub(r'\\label\{[^}]*\}', '', text)
    text = re.sub(r'\\url\s*\{?([^}\s]+)\}?', r'\1', text)
    text = re.sub(r'~?\\ref\{[^}]+\}', '', text)
    text = re.sub(r'\\+\s*$', '', text)
    text = re.sub(r'[ \t]{2,}', ' ', text)
    text = text.strip()

    # 1. LaTeX Citations
    text = re.sub(r'\\citealp\{babin1994work\}', 'Babin *et al.*, 1994', text)
    text = re.sub(r'\\citealp\{arnold2003hedonic\}', 'Arnold dan Reynolds, 2003', text)
    text = re.sub(r'\\citealp\{gueltekin2012influence\}', 'Gültekin dan Özer, 2012', text)
    text = re.sub(r'\\citep\{aiken1991multiple,\s*ghozali2018aplikasi\}', '(Aiken & West, 1991; Ghozali, 2018)', text)
    text = re.sub(r'\\citet\{green1991subjects\}', 'Green (1991)', text)
    text = re.sub(r'\\citet\{cohen1988statistical\}', 'Cohen (1988)', text)
    text = re.sub(r'\\citealp\{([^}]+)\}', r'\1', text)
    text = re.sub(r'\\citep\{([^}]+)\}', r'(\1)', text)
    text = re.sub(r'\\citet\{([^}]+)\}', r'\1', text)
    text = re.sub(r'\\emph\{([^}]+)\}', r'*\1*', text)
    text = re.sub(r'\\textit\{([^}]+)\}', r'*\1*', text)
    text = re.sub(r'\\textbf\{([^}]+)\}', r'**\1**', text)

    # Standarisasi sitasi dua penulis APA 7th dua arah ('dan' dalam narasi, '&' dalam kurung)
    text = re.sub(r'\b([A-Z][A-Za-zÀ-ÿ]+)\s+(?:&|and)\s+([A-Z][A-Za-zÀ-ÿ]+)\s+(\(\d{4}[a-z]?\))', r'\1 dan \2 \3', text)
    text = re.sub(r'\(([A-Z][A-Za-zÀ-ÿ]+)\s+(?:&|and)\s+([A-Z][A-Za-zÀ-ÿ]+),\s*(\d{4}[a-z]?)\)', r'(\1 & \2, \3)', text)
    text = re.sub(r'\bet al\.?', r'*et al.*', text)
    text = text.replace('**et al.**', '*et al.*').replace('**et al.*', '*et al.*').replace('***et al.***', '*et al.*')

    # Protect US$ currency before math processing
    text = text.replace(r'US\$', '___USD_TOKEN___').replace(r'US\\$', '___USD_TOKEN___').replace('US$', '___USD_TOKEN___')

    # 2. Multi-variable & Complex math expressions
    text = text.replace(r'$X_1^*, X_2^*, X_3^*, M^*, X_1^* \cdot M^*, X_2^* \cdot M^*, X_3^* \cdot M*$', '___C_X1___, ___C_X2___, ___C_X3___, ___C_M___, ___C_X1___ · ___C_M___, ___C_X2___ · ___C_M___, ___C_X3___ · ___C_M___')
    text = text.replace(r'$X_1^* \cdot M^*, X_2^* \cdot M^*, X_3^* \cdot M*$', '___C_X1___ · ___C_M___, ___C_X2___ · ___C_M___, ___C_X3___ · ___C_M___')
    text = text.replace(r'$X_1^*, X_2^*, X_3^*, M^*$', '___C_X1___, ___C_X2___, ___C_X3___, ___C_M___')
    text = text.replace(r'$X_1^*, X_2^*, X_3^*$', '___C_X1___, ___C_X2___, ___C_X3___')
    text = text.replace(r'$X_1, X_2, X_3, M, X_1 \cdot M, X_2 \cdot M, X_3 \cdot M$', '*X*₁, *X*₂, *X*₃, *M*, *X*₁ · *M*, *X*₂ · *M*, *X*₃ · *M*')
    text = text.replace(r'$X_1 \cdot M, X_2 \cdot M, X_3 \cdot M$', '*X*₁ · *M*, *X*₂ · *M*, *X*₃ · *M*')
    text = text.replace(r'$X_1, X_2, X_3$', '*X*₁, *X*₂, *X*₃')
    text = text.replace(r'$Y, X_1, X_2, X_3, M$', '*Y*, *X*₁, *X*₂, *X*₃, *M*')

    # Regression formulas
    text = text.replace(r'$Y = \alpha + \beta_1 X_1^* + \beta_2 X_2^* + \beta_3 X_3^* + \beta_4 M^* + \beta_5 (X_1^* \cdot M^*) + \beta_6 (X_2^* \cdot M^*) + \beta_7 (X_3^* \cdot M^*) + e$',
                        '*Y* = α + β₁___C_X1___ + β₂___C_X2___ + β₃___C_X3___ + β₄___C_M___ + β₅(___C_X1___ · ___C_M___) + β₆(___C_X2___ · ___C_M___) + β₇(___C_X3___ · ___C_M___) + *e*')
    text = text.replace(r'$Y = \alpha + \beta_1 X_1^* + \beta_2 X_2^* + \beta_3 X_3^* + \beta_4 M^* + e$',
                        '*Y* = α + β₁___C_X1___ + β₂___C_X2___ + β₃___C_X3___ + β₄___C_M___ + *e*')
    text = text.replace(r'$Y = \alpha + \beta_1 X_1 + \beta_2 X_2 + \beta_3 X_3 + \beta_4 M + \beta_5 (X_1 \cdot M) + \beta_6 (X_2 \cdot M) + \beta_7 (X_3 \cdot M) + e$',
                        '*Y* = α + β₁*X*₁ + β₂*X*₂ + β₃*X*₃ + β₄*M* + β₅(*X*₁ · *M*) + β₆(*X*₂ · *M*) + β₇(*X*₃ · *M*) + *e*')
    text = text.replace(r'$Y = \alpha + \beta_1 X_1 + \beta_2 X_2 + \beta_3 X_3 + e$',
                        '*Y* = α + β₁*X*₁ + β₂*X*₂ + β₃*X*₃ + *e*')

    # Centering formula & simple slopes
    text = text.replace(r'$X_i^* = X_i - \bar{X}_i; M^* = M - \bar{M}$', '*X*ᵢ* = *X*ᵢ − *X̄*ᵢ; ___C_M___ = *M* − *M̄*')
    text = text.replace(r'$\frac{\partial Y}{\partial X_1^*} = \beta_1 + \beta_5 M^*$', '∂Y/∂___C_X1___ = β₁ + β₅___C_M___')
    text = text.replace(r'$\frac{\partial Y}{\partial X_2^*} = \beta_2 + \beta_6 M^*$', '∂Y/∂___C_X2___ = β₂ + β₆___C_M___')
    text = text.replace(r'$\frac{\partial Y}{\partial X_3^*} = \beta_3 + \beta_7 M^*$', '∂Y/∂___C_X3___ = β₃ + β₇___C_M___')
    text = text.replace(r'$\frac{\partial Y}{\partial X_i^*} = \beta_i + \beta_{\text{int}} M^*$', '∂Y/∂___C_Xi___ = βᵢ + β_int ___C_M___')
    text = text.replace(r'$\beta_5 < 0$', 'β₅ < 0')
    text = text.replace(r'$\beta_6 < 0$', 'β₆ < 0')
    text = text.replace(r'$\beta_7 < 0$', 'β₇ < 0')
    text = text.replace(r'$-1\,\text{SD}$', '−1 SD')
    text = text.replace(r'$0\,\text{SD}$', '0 SD')
    text = text.replace(r'$+1\,\text{SD}$', '+1 SD')
    text = text.replace(r'$M^* = 0$', '___C_M___ = 0')
    text = text.replace(r'$F_{\text{change}}$', '*F* change')

    # Sample size (Green & Cohen)
    text = text.replace(r'$N \ge 104 + 7 = 111\text{ responden}$', '*N* ≥ 104 + 7 = 111 responden')
    text = text.replace(r'$N \ge 104 + k$', '*N* ≥ 104 + *k*')
    text = text.replace(r'$N \ge 50 + 8(7) = 50 + 56 = 106\text{ responden}$', '*N* ≥ 50 + 8(7) = 50 + 56 = 106 responden')
    text = text.replace(r'$N \ge 50 + 8k$', '*N* ≥ 50 + 8*k*')
    text = text.replace(r'$N > 200$', '*N* > 200')
    text = text.replace(r'$r_{\text{hitung}} > r_{\text{tabel}}$', '*r* hitung > *r* tabel')
    text = text.replace(r'$F_{\text{hitung}} > F_{\text{tabel}}$', '*F* hitung > *F* tabel')
    text = text.replace(r'$t_{\text{hitung}} > t_{\text{tabel}}$', '*t* hitung > *t* tabel')

    # Interaction & Single variables
    text = text.replace(r'$(X_1^*)^2$', '(___C_X1___)²')
    text = text.replace(r'$(X_2^*)^2$', '(___C_X2___)²')
    text = text.replace(r'$(X_3^*)^2$', '(___C_X3___)²')
    text = text.replace(r'$(M^*)^2$', '(___C_M___)²')
    text = text.replace(r'$X_1^* \cdot M^*$', '___C_X1___ · ___C_M___')
    text = text.replace(r'$X_2^* \cdot M^*$', '___C_X2___ · ___C_M___')
    text = text.replace(r'$X_3^* \cdot M^*$', '___C_X3___ · ___C_M___')
    text = text.replace(r'$X_1^* \cdot M^*, X_2^* \cdot M^*, X_3^* \cdot M^*$', '___C_X1___ · ___C_M___, ___C_X2___ · ___C_M___, ___C_X3___ · ___C_M___')
    text = text.replace(r'$X_1 \cdot M$', '*X*₁ · *M*')
    text = text.replace(r'$X_2 \cdot M$', '*X*₂ · *M*')
    text = text.replace(r'$X_3 \cdot M$', '*X*₃ · *M*')
    text = text.replace(r'$X_1 \\cdot M$', '*X*₁ · *M*')
    text = text.replace(r'$X_2 \\cdot M$', '*X*₂ · *M*')
    text = text.replace(r'$X_3 \\cdot M$', '*X*₃ · *M*')

    text = text.replace('($X_1^*$)', '(___C_X1___)')
    text = text.replace('($X_2^*$)', '(___C_X2___)')
    text = text.replace('($X_3^*$)', '(___C_X3___)')
    text = text.replace('($M^*$)', '(___C_M___)')
    text = text.replace('$X_1^*, X_2^*, X_3^*, M^*$', '___C_X1___, ___C_X2___, ___C_X3___, ___C_M___')
    text = text.replace('$X_1^*, X_2^*, X_3^*$', '___C_X1___, ___C_X2___, ___C_X3___')
    text = text.replace('$X_1^*$', '___C_X1___')
    text = text.replace('$X_2^*$', '___C_X2___')
    text = text.replace('$X_3^*$', '___C_X3___')
    text = text.replace('$M^*$', '___C_M___')
    text = text.replace('$X_i^*$', '___C_Xi___')

    text = text.replace('($X_1$)', '(*X*₁)')
    text = text.replace('($X_2$)', '(*X*₂)')
    text = text.replace('($X_3$)', '(*X*₃)')
    text = text.replace('$X_1$', '*X*₁')
    text = text.replace('$X_2$', '*X*₂')
    text = text.replace('$X_3$', '*X*₃')
    text = text.replace('$Y$', '*Y*')
    text = text.replace('$M$', '*M*')
    text = text.replace('$Z$', '*Z*')
    text = text.replace('$e$', '*e*')
    text = text.replace('$X_i$', '*X*ᵢ')
    text = text.replace(r'$\bar{X}_i$', '*X̄*ᵢ')
    text = text.replace(r'$\bar{M}$', '*M̄*')

    # Statistical coefficients & metrics
    text = text.replace('$R^2$', '*R*²')
    text = text.replace(r'$\Delta R^2$', 'Δ*R*²')
    text = text.replace(r'$f^2 = 0,15$', '*f*² = 0,15')
    text = text.replace(r'$k = 7$', '*k* = 7')
    text = text.replace('$p < 0,05$', '*p* < 0,05')
    text = text.replace('$p > 0,05$', '*p* > 0,05')
    text = text.replace('$p < 0.05$', '*p* < 0,05')
    text = text.replace(r'$\alpha = 0,05$', 'α = 0,05')
    text = text.replace(r'$\alpha = 0.05$', 'α = 0,05')
    text = text.replace(r'$\alpha \ge 0,60$', 'α ≥ 0,60')
    text = text.replace(r'$\alpha >= 0,60$', 'α ≥ 0,60')
    text = text.replace(r'$\ge 0,60$', '≥ 0,60')
    text = text.replace(r'$\ge 17$', '≥ 17')
    text = text.replace(r'$\alpha$', 'α')
    text = text.replace(r'$\beta_1 \dots \beta_7$', 'β₁ ... β₇')
    text = text.replace(r'$\bullet$', '•')
    text = text.replace(r'$< 10$', '< 10')
    text = text.replace(r'$> 0,10$', '> 0,10')
    text = text.replace(r'$150$', '150')
    text = text.replace(r'$n = 30$', '*n* = 30')
    text = text.replace(r'$n=30$', '*n* = 30')
    text = text.replace(r'$n=120$', '*n* = 120')
    text = text.replace(r'$n=111$', '*n* = 111')
    text = text.replace(r'$n = 111$', '*n* = 111')

    # Generic fallback for all remaining inline math $...$ (Bab IV-V stats, F-tests, p_HC3, t_OLS, etc.)
    text = re.sub(r'\$([^$\n]+)\$', lambda m: _convert_inline_math_expr(m.group(1)), text)

    # Comprehensive LaTeX Greek and math command replacement (outside $...$)
    text = text.replace(r'\rightarrow', '→')
    text = text.replace(r'\leftarrow', '←')
    text = text.replace(r'\Rightarrow', '⇒')
    text = text.replace(r'\ge', '≥')
    text = text.replace(r'\le', '≤')
    text = text.replace(r'\times', '×')
    text = text.replace(r'\pm', '±')
    text = re.sub(r'(\d)\{,\}(\d)', r'\1,\2', text)
    text = re.sub(r'\{([0-9]+)\}', r'\1', text)
    text = re.sub(r'_\{([A-Za-z0-9]+)\}', r' \1', text)
    text = text.replace(r'n.s.\ ', 'n.s. ').replace(r'n.s.\)', 'n.s.)').replace(r'n.s.\,', 'n.s.,')
    text = text.replace(r'(\emph{The Why*):}', '(*The Why*):')
    text = text.replace(r'(\emph{The Why*}):', '(*The Why*):')
    text = text.replace(r'\emph{The Why*}', '*The Why*')

    text = re.sub(r'\\beta_\{?([0-9]+)\}?', lambda m: 'β' + ''.join(chr(0x2080 + int(d)) for d in m.group(1)), text)
    text = text.replace(r'\beta_{\text{int}}', 'β_int')
    text = text.replace(r'\beta_{int}', 'β_int')
    text = text.replace(r'\beta', 'β')
    text = text.replace(r'\alpha', 'α')
    text = text.replace(r'\Delta', 'Δ')
    text = text.replace(r'\cdot', '·')
    text = text.replace(r'\approx', '≈')
    text = text.replace(r'\partial', '∂')
    text = text.replace(r'\epsilon', 'ε').replace(r'\varphi', 'φ').replace(r'\phi', 'φ')
    text = re.sub(r'\\text\{([^}]+)\}', r'\1', text)
    text = text.replace(r'R^2_{Model 2}', 'R² Model 2')
    text = text.replace(r'R^2_{Model 1}', 'R² Model 1')
    text = text.replace(r'R^2', 'R²')

    # Unescape LaTeX escaped symbols and spaces
    text = re.sub(r'\\([,%#&_])', r'\1', text)
    text = re.sub(r'\\(?=\s)', '', text)
    text = text.replace('~', ' ')

    # Guard against M10-parenthetical-dash (unspaced em-dash between alphanumeric)
    text = re.sub(r'([A-Za-z0-9])—([A-Za-z0-9])', r'\1 — \2', text)

    # Remove any remaining stray math dollar signs while preserving currency notation
    text = text.replace('$', '')
    text = text.replace('___USD_TOKEN___', 'US$')
    return text


def add_body_paragraph(doc, text, bold_prefix=None, indent=True):
    """Add standard academic body paragraph."""
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.line_spacing = 1.5
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(0)
    if indent:
        p.paragraph_format.first_line_indent = Cm(1.25)
    else:
        p.paragraph_format.first_line_indent = Cm(0)

    if bold_prefix:
        r_pre = p.add_run(bold_prefix)
        r_pre.font.name = "Times New Roman"
        r_pre.font.size = Pt(12)
        r_pre.font.bold = True

    clean_text = clean_academic_text(text)
    parse_markdown_runs(p, clean_text)
    return p


def make_run_cover_gold(run, font_name="Times New Roman", font_size=Pt(12), bold=None, italic=None):
    """Apply Pedoman 2023 §3.3 hardcover gold #B8860B explicitly (zero themeColor)."""
    if font_name is not None:
        run.font.name = font_name
    if font_size is not None:
        run.font.size = font_size
    if bold is not None:
        run.font.bold = bold
    if italic is not None:
        run.font.italic = italic
    run.font.color.rgb = RGBColor(184, 134, 11)

    rPr = run._r.get_or_add_rPr()
    for c in rPr.findall(qn('w:color')):
        rPr.remove(c)
    rPr.append(parse_xml(f'<w:color {nsdecls("w")} w:val="B8860B"/>'))
    if font_name is not None and font_name != "Cambria Math":
        for rf in rPr.findall(qn('w:rFonts')):
            rPr.remove(rf)
        rPr.append(parse_xml(f'<w:rFonts {nsdecls("w")} w:ascii="{font_name}" w:hAnsi="{font_name}" w:cs="{font_name}"/>'))
    return run


def make_run_pure_black(run, font_name="Times New Roman", font_size=Pt(12), bold=None, italic=None):
    """Guarantees pure black #000000 run formatting at both python-docx and raw OpenXML levels."""
    if font_name is not None:
        run.font.name = font_name
    if font_size is not None:
        run.font.size = font_size
    if bold is not None:
        run.font.bold = bold
    if italic is not None:
        run.font.italic = italic
    run.font.color.rgb = RGBColor(0, 0, 0)

    rPr = run._r.get_or_add_rPr()
    for c in rPr.findall(qn('w:color')):
        rPr.remove(c)
    color_elm = parse_xml(f'<w:color {nsdecls("w")} w:val="000000"/>')
    rPr.append(color_elm)

    if font_name is not None and font_name != "Cambria Math":
        for rf in rPr.findall(qn('w:rFonts')):
            rPr.remove(rf)
        rFonts = parse_xml(f'<w:rFonts {nsdecls("w")} w:ascii="{font_name}" w:hAnsi="{font_name}" w:cs="{font_name}"/>')
        rPr.append(rFonts)
    return run


_CENTERED_SUB = {'1': '₁', '2': '₂', '3': '₃',
                   '₁': '₁', '₂': '₂', '₃': '₃'}
_CENTERED_RE = re.compile(
    r'(?<!\*)(?:\*?X\*?([123₁₂₃])\*(?!\*)|\*?Xᵢ\*(?!\*)|(?<![A-Za-z*])M\*(?!\*))')
_CENTERED_TOKENS = {
    '___C_X1___': 'X₁*',
    '___C_X2___': 'X₂*',
    '___C_X3___': 'X₃*',
    '___C_Xi___': 'Xᵢ*',
    '___C_M___': 'M*',
}


def parse_markdown_runs(paragraph, text, base_size=Pt(12), base_bold=False, base_italic=False):
    """Parse inline bold/italic (***text***, **text**, *text*) into proper Word runs with guaranteed pure black color.

    Notasi terpusat (X1*/M*/X₁*/Xᵢ* — bintang = makna statistik mean-centered,
    BUKAN italic markdown) dilindungi via placeholder lalu dipulihkan sebagai
    run italic. Tokenizer membelah teks inline agar setiap kata yang diapit tanda bintang
    diformat italic/bold secara presisi dan tidak tertelan menjadi teks polos.
    """
    if not text:
        return
    protected = []

    def _hold_tok(m):
        protected.append(_CENTERED_TOKENS[m.group(0)])
        return '___PROT_%d___' % (len(protected) - 1)

    text = re.sub(r'___C_(?:X[123i]|M)___', _hold_tok, text)

    def _hold(m):
        g0 = m.group(0)
        if 'X' in g0 and 'ᵢ' in g0:
            uni = 'Xᵢ*'
        elif 'X' in g0:
            uni = 'X' + _CENTERED_SUB[m.group(1)] + '*'
        else:
            uni = 'M*'
        protected.append(uni)
        return '___PROT_%d___' % (len(protected) - 1)

    text = _CENTERED_RE.sub(_hold, text)

    def _emit(piece, bold, italic):
        if not piece:
            return
        parts = re.split(r'(___PROT_\d+___)', piece)
        for part in parts:
            if not part:
                continue
            m_p = re.fullmatch(r'___PROT_(\d+)___', part)
            if m_p:
                val = protected[int(m_p.group(1))]
                run = paragraph.add_run(val)
                make_run_pure_black(run, "Times New Roman", base_size,
                                    bold=bold, italic=True)
            else:
                run = paragraph.add_run(part)
                make_run_pure_black(run, "Times New Roman", base_size,
                                    bold=bold, italic=italic)

    token_pattern = re.compile(r'(\*\*\*[^*\n]+?\*\*\*|\*\*[^*\n]*(?:\*[^*\n]+\*[^*\n]*)*\*\*|\*[^*\n]+?\*)')
    tokens = token_pattern.split(text)

    for token in tokens:
        if not token:
            continue
        if token.startswith('***') and token.endswith('***') and len(token) >= 6:
            _emit(token[3:-3], bold=True, italic=True)
        elif token.startswith('**') and token.endswith('**') and len(token) >= 4:
            content = token[2:-2]
            sub_tokens = re.split(r'(\*[^*\n]+?\*)', content)
            for st in sub_tokens:
                if not st:
                    continue
                if st.startswith('*') and st.endswith('*') and len(st) >= 2:
                    _emit(st[1:-1], bold=True, italic=True)
                else:
                    _emit(st, bold=True, italic=True if base_italic else False)
        elif token.startswith('*') and token.endswith('*') and len(token) >= 2:
            content = token[1:-1]
            sub_tokens = re.split(r'(\*\*.*?\*\*)', content)
            for st in sub_tokens:
                if not st:
                    continue
                if st.startswith('**') and st.endswith('**') and len(st) >= 4:
                    _emit(st[2:-2], bold=True, italic=True)
                else:
                    _emit(st, bold=True if base_bold else False, italic=True)
        else:
            _emit(token, bold=True if base_bold else False, italic=True if base_italic else False)



def set_paragraph_outline_level(paragraph, level):
    """Sets outline level on a paragraph for Word Navigation Pane & Google Docs Document Tabs."""
    pPr = paragraph._p.get_or_add_pPr()
    existing = pPr.find(qn('w:outlineLvl'))
    if existing is not None:
        existing.set(qn('w:val'), str(level))
    else:
        outline_elm = OxmlElement('w:outlineLvl')
        outline_elm.set(qn('w:val'), str(level))
        pPr.append(outline_elm)


def add_heading_1(doc, title, page_break=True):
    """BAB Heading: Centered, Bold, 12pt, ALL CAPS, Heading 1 style + outlineLvl 0."""
    if page_break:
        doc.add_page_break()
    p = doc.add_paragraph(style='Heading 1')
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(12)
    p.paragraph_format.line_spacing = 1.5
    p.paragraph_format.first_line_indent = Cm(0)
    p.paragraph_format.keep_with_next = True
    set_paragraph_outline_level(p, 0)

    clean_title = clean_academic_text(title.upper())
    m_bab = re.match(r'^(BAB\s+(?:\d+|[IVXLCDM]+))\s+(.*)$', clean_title)
    if m_bab:
        # Judul Bab dua baris via jeda baris lunak (shift+enter): "BAB I" + <w:br/> + "PENDAHULUAN"
        r1 = p.add_run(m_bab.group(1))
        make_run_pure_black(r1, "Times New Roman", Pt(12), bold=True)
        r1.add_break(WD_BREAK.LINE)
        parse_markdown_runs(p, m_bab.group(2), base_size=Pt(12), base_bold=True)
    else:
        parse_markdown_runs(p, clean_title, base_size=Pt(12), base_bold=True)
    return p


def add_heading_2(doc, title):
    """Sub-bab Heading: Left, Bold, 12pt, Heading 2 style + outlineLvl 1."""
    p = doc.add_paragraph(style='Heading 2')
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p.paragraph_format.space_before = Pt(12)
    p.paragraph_format.space_after = Pt(6)
    p.paragraph_format.line_spacing = 1.5
    p.paragraph_format.first_line_indent = Cm(0)
    p.paragraph_format.keep_with_next = True
    set_paragraph_outline_level(p, 1)

    clean_title = clean_academic_text(title)
    parse_markdown_runs(p, clean_title, base_size=Pt(12), base_bold=True)
    return p


def add_heading_3(doc, title):
    """Anak Sub-bab Heading: Left, Bold, 12pt, Heading 3 style + outlineLvl 2."""
    p = doc.add_paragraph(style='Heading 3')
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p.paragraph_format.space_before = Pt(6)
    p.paragraph_format.space_after = Pt(3)
    p.paragraph_format.line_spacing = 1.5
    p.paragraph_format.first_line_indent = Cm(0)
    p.paragraph_format.keep_with_next = True
    set_paragraph_outline_level(p, 2)

    clean_title = clean_academic_text(title)
    parse_markdown_runs(p, clean_title, base_size=Pt(12), base_bold=True)
    return p


def add_frontmatter_heading(doc, title, page_break=False):
    """Frontmatter Heading: Centered, Bold, 12pt, ALL CAPS, Heading 1 style + outlineLvl 0."""
    p = doc.add_paragraph(style='Heading 1')
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(18)
    p.paragraph_format.line_spacing = 1.5
    p.paragraph_format.first_line_indent = Cm(0)
    p.paragraph_format.keep_with_next = True
    if page_break:
        p.paragraph_format.page_break_before = True
    set_paragraph_outline_level(p, 0)

    clean_title = clean_academic_text(title.upper())
    parse_markdown_runs(p, clean_title, base_size=Pt(12), base_bold=True)
    return p


def add_daftar_isi_heading(doc, page_break=True):
    """Frontmatter Heading for DAFTAR ISI: Centered, Bold, 12pt, Pure Black, NO Heading 1 / outline level to prevent recursive inclusion in TOC."""
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(18)
    p.paragraph_format.line_spacing = 1.5
    p.paragraph_format.first_line_indent = Cm(0)
    p.paragraph_format.keep_with_next = True
    if page_break:
        p.paragraph_format.page_break_before = True
    r = p.add_run("DAFTAR ISI")
    make_run_pure_black(r, "Times New Roman", Pt(12), bold=True)
    return p



# ============================================================================
# MAIN BUILDER ENGINE
# ============================================================================


def _setup_doc_base_styles(doc):
    """Configure FEB UKRIDA 2023 base styles (Normal, Footer, Heading 1-3).
    Extracted as standalone function so it can be imported by extract_frontmatter_pages.py.
    """
    import docx
    try:
        style_normal = doc.styles['Normal']
        style_normal.font.name = 'Times New Roman'
        style_normal.font.size = Pt(12)
        style_normal.font.color.rgb = RGBColor(0, 0, 0)
    except Exception as e:
        print(f"[WARN] Could not customize Normal style: {e}")

    try:
        style_footer = doc.styles['Footer']
        style_footer.font.name = 'Times New Roman'
        style_footer.font.size = Pt(10)
        style_footer.font.bold = True
        style_footer.font.color.rgb = RGBColor(0, 0, 0)
        style_footer.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    except Exception as e:
        print(f"[WARN] Could not customize Footer style: {e}")

    for level, style_name in [(1, 'Heading 1'), (2, 'Heading 2'), (3, 'Heading 3')]:
        try:
            h_style = doc.styles[style_name]
            h_style.font.name = 'Times New Roman'
            h_style.font.size = Pt(12)
            h_style.font.bold = True
            h_style.font.color.rgb = RGBColor(0, 0, 0)
            h_style.paragraph_format.line_spacing = 1.5
            h_style.paragraph_format.keep_with_next = True
            h_style.paragraph_format.first_line_indent = Cm(0)
            if level == 1:
                h_style.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
                h_style.paragraph_format.space_before = Pt(0)
                h_style.paragraph_format.space_after = Pt(12)
            elif level == 2:
                h_style.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.LEFT
                h_style.paragraph_format.space_before = Pt(12)
                h_style.paragraph_format.space_after = Pt(6)
            elif level == 3:
                h_style.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.LEFT
                h_style.paragraph_format.space_before = Pt(6)
                h_style.paragraph_format.space_after = Pt(3)

            rPr = h_style.element.get_or_add_rPr()
            for c in rPr.findall(qn('w:color')):
                rPr.remove(c)
            rPr.append(parse_xml(f'<w:color {nsdecls("w")} w:val="000000"/>'))
            for rf in rPr.findall(qn('w:rFonts')):
                rPr.remove(rf)
            rPr.append(parse_xml(f'<w:rFonts {nsdecls("w")} w:ascii="Times New Roman" w:hAnsi="Times New Roman" w:cs="Times New Roman"/>'))
        except Exception as e:
            print(f"[WARN] Could not customize style {style_name}: {e}")


def build_formal_approval_sheets(doc, id_data):
    """Generates the formal academic sheets required by Pedoman FEB UKRIDA 2023 (§2.1.c–f)."""
    # 1. Pernyataan Keaslian (hal. ii, after unnumbered Halaman Judul hal. i)
    add_frontmatter_heading(doc, "PERNYATAAN KEASLIAN KARYA TUGAS AKHIR", page_break=True)

    add_body_paragraph(doc, "Saya mahasiswa Universitas Kristen Krida Wacana:", indent=False)

    # Identity Table (Border-free, snug colon, fixed widths matching 14.0cm text width)
    tbl_id = doc.add_table(rows=4, cols=3)
    tbl_id.alignment = WD_TABLE_ALIGNMENT.CENTER
    col_id_widths = [Cm(3.8), Cm(0.4), Cm(9.8)]
    set_col_widths_fixed(tbl_id, col_id_widths)
    remove_table_borders(tbl_id)

    for row_idx, (col1, col2, col3) in enumerate(id_data):
        row = tbl_id.rows[row_idx]
        for c_idx, val in enumerate([col1, col2, col3]):
            cell = row.cells[c_idx]
            set_cell_margins(cell, top=20, bottom=20, left=0 if c_idx == 0 else 40, right=40)
            p_cell = cell.paragraphs[0]
            p_cell.paragraph_format.space_before = Pt(0)
            p_cell.paragraph_format.space_after = Pt(0)
            p_cell.paragraph_format.line_spacing = 1.15
            p_cell.paragraph_format.first_line_indent = Cm(0)
            p_cell.alignment = WD_ALIGN_PARAGRAPH.CENTER if c_idx == 1 else WD_ALIGN_PARAGRAPH.LEFT
            rc = p_cell.add_run(val)
            make_run_pure_black(rc, "Times New Roman", Pt(12), bold=(c_idx == 2))

    add_body_paragraph(doc, "Dengan ini menyatakan dengan sesungguhnya bahwa Tugas Akhir yang berjudul:", indent=False)

    p_j = doc.add_paragraph()
    p_j.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_j.paragraph_format.space_before = Pt(6)
    p_j.paragraph_format.space_after = Pt(6)
    p_j.paragraph_format.line_spacing = 1.15
    p_j.paragraph_format.first_line_indent = Cm(0)
    rj = p_j.add_run("“PENGARUH HEDONIC MOTIVATION, DESIRE FOR COMPLETENESS, DAN SPECULATIVE MOTIVE TERHADAP IMPULSIVE BUYING BOOSTER PACK KARTU POKÉMON TCG DENGAN SELF-CONTROL SEBAGAI VARIABEL MODERASI (STUDI PADA KONSUMEN DI JAKARTA BARAT)”")
    make_run_pure_black(rj, "Times New Roman", Pt(11), bold=True)

    add_body_paragraph(doc, "adalah:", indent=False)

    points = [
        "Benar-benar hasil karya saya sendiri, bukan merupakan jiplakan, plagiarisme, fabrikasi, atau tiruan dari karya tulis ilmiah orang lain yang pernah diajukan untuk memperoleh gelar akademik di perguruan tinggi manapun.",
        "Seluruh kutipan, data, dan rujukan ilmiah yang digunakan dalam naskah ini telah dicantumkan sumbernya secara jelas dan lengkap sesuai dengan kaidah penulisan ilmiah yang berlaku di Universitas Kristen Krida Wacana.",
        "Apabila di kemudian hari terbukti bahwa pernyataan ini tidak benar atau ditemukan indikasi plagiarisme, saya bersedia menerima sanksi akademik yang berlaku sesuai dengan peraturan perundang-undangan dan ketentuan di lingkungan Universitas Kristen Krida Wacana."
    ]
    for idx, pt_text in enumerate(points):
        p_pt = doc.add_paragraph()
        p_pt.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p_pt.paragraph_format.left_indent = Cm(1.25)
        p_pt.paragraph_format.first_line_indent = Cm(-0.63)
        p_pt.paragraph_format.space_before = Pt(0)
        p_pt.paragraph_format.space_after = Pt(4)
        p_pt.paragraph_format.line_spacing = 1.15
        r_idx = p_pt.add_run(f"{idx+1}.  ")
        make_run_pure_black(r_idx, "Times New Roman", Pt(12), bold=True)
        r_txt = p_pt.add_run(pt_text)
        make_run_pure_black(r_txt, "Times New Roman", Pt(12))

    # Signature Block Pernyataan Keaslian (Border-free, fixed 7.0cm width)
    tbl_sig = doc.add_table(rows=1, cols=2)
    tbl_sig.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_col_widths_fixed(tbl_sig, [Cm(7.0), Cm(7.0)])
    remove_table_borders(tbl_sig)
    c_left = tbl_sig.rows[0].cells[0]
    c_right = tbl_sig.rows[0].cells[1]

    p_l = c_left.paragraphs[0]
    p_l.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_l.paragraph_format.space_before = Pt(24)
    p_l.paragraph_format.first_line_indent = Cm(0)
    rl = p_l.add_run("\n\nMeterai\nRp10.000\n\n")
    make_run_pure_black(rl, "Times New Roman", Pt(10), italic=True)

    p_r = c_right.paragraphs[0]
    p_r.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_r.paragraph_format.space_before = Pt(12)
    p_r.paragraph_format.line_spacing = 1.15
    p_r.paragraph_format.first_line_indent = Cm(0)
    r_hdr = p_r.add_run("Jakarta,                  2026\nYang membuat pernyataan,\n\n\n\n\n")
    make_run_pure_black(r_hdr, "Times New Roman", Pt(12))
    r_nm = p_r.add_run("Arthur Reezan\n")
    make_run_pure_black(r_nm, "Times New Roman", Pt(12), bold=True)
    r_nim = p_r.add_run("NIM: 312023002")
    make_run_pure_black(r_nim, "Times New Roman", Pt(12))

    # 2. Halaman Persetujuan Tugas Akhir (hal. iii)
    add_frontmatter_heading(doc, "HALAMAN PERSETUJUAN TUGAS AKHIR", page_break=True)

    add_body_paragraph(doc, "Tugas Akhir ini diajukan oleh:", indent=False)

    tbl_per = doc.add_table(rows=4, cols=3)
    tbl_per.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_col_widths_fixed(tbl_per, col_id_widths)
    remove_table_borders(tbl_per)

    for row_idx, (col1, col2, col3) in enumerate(id_data):
        row = tbl_per.rows[row_idx]
        for c_idx, val in enumerate([col1, col2, col3]):
            cell = row.cells[c_idx]
            set_cell_margins(cell, top=20, bottom=20, left=0 if c_idx == 0 else 40, right=40)
            p_cell = cell.paragraphs[0]
            p_cell.paragraph_format.space_before = Pt(0)
            p_cell.paragraph_format.space_after = Pt(0)
            p_cell.paragraph_format.line_spacing = 1.15
            p_cell.paragraph_format.first_line_indent = Cm(0)
            p_cell.alignment = WD_ALIGN_PARAGRAPH.CENTER if c_idx == 1 else WD_ALIGN_PARAGRAPH.LEFT
            rc = p_cell.add_run(val)
            make_run_pure_black(rc, "Times New Roman", Pt(12), bold=(c_idx == 2))

    p_j2 = doc.add_paragraph()
    p_j2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_j2.paragraph_format.space_before = Pt(12)
    p_j2.paragraph_format.space_after = Pt(12)
    p_j2.paragraph_format.line_spacing = 1.15
    p_j2.paragraph_format.first_line_indent = Cm(0)
    rj2 = p_j2.add_run("“PENGARUH HEDONIC MOTIVATION, DESIRE FOR COMPLETENESS, DAN SPECULATIVE MOTIVE TERHADAP IMPULSIVE BUYING BOOSTER PACK KARTU POKÉMON TCG DENGAN SELF-CONTROL SEBAGAI VARIABEL MODERASI (STUDI PADA KONSUMEN DI JAKARTA BARAT)”")
    make_run_pure_black(rj2, "Times New Roman", Pt(11), bold=True)

    add_body_paragraph(doc, "Telah disetujui untuk diajukan dalam Sidang Tugas Akhir Program Studi S1 Manajemen Fakultas Ekonomi dan Bisnis Universitas Kristen Krida Wacana.", indent=False)

    # 3-Row Layout for Approval Signatures: Guaranteed Horizontal Baseline Parity & Border-Free
    tbl_apv = doc.add_table(rows=3, cols=2)
    tbl_apv.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_col_widths_fixed(tbl_apv, [Cm(7.0), Cm(7.0)])
    remove_table_borders(tbl_apv)

    # Row 0: Titles
    ca0_left = tbl_apv.rows[0].cells[0]
    set_cell_margins(ca0_left, top=0, bottom=0, left=20, right=20)
    p0_l = ca0_left.paragraphs[0]
    p0_l.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p0_l.paragraph_format.space_before = Pt(12)
    p0_l.paragraph_format.space_after = Pt(0)
    p0_l.paragraph_format.line_spacing = 1.15
    p0_l.paragraph_format.first_line_indent = Cm(0)
    r0_l = p0_l.add_run("Menyetujui,\nDosen Pembimbing")
    make_run_pure_black(r0_l, "Times New Roman", Pt(12))

    ca0_right = tbl_apv.rows[0].cells[1]
    set_cell_margins(ca0_right, top=0, bottom=0, left=20, right=20)
    p0_r = ca0_right.paragraphs[0]
    p0_r.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p0_r.paragraph_format.space_before = Pt(12)
    p0_r.paragraph_format.space_after = Pt(0)
    p0_r.paragraph_format.line_spacing = 1.15
    p0_r.paragraph_format.first_line_indent = Cm(0)
    r0_r = p0_r.add_run("Mengetahui,\nKetua Program Studi S1 Manajemen")
    make_run_pure_black(r0_r, "Times New Roman", Pt(12))

    # Row 1: Signature Space (fixed height ~55pt)
    ca1_left = tbl_apv.rows[1].cells[0]
    set_cell_margins(ca1_left, top=0, bottom=0, left=20, right=20)
    p1_l = ca1_left.paragraphs[0]
    p1_l.paragraph_format.space_before = Pt(55)
    p1_l.paragraph_format.space_after = Pt(0)
    p1_l.paragraph_format.line_spacing = 1.0

    ca1_right = tbl_apv.rows[1].cells[1]
    set_cell_margins(ca1_right, top=0, bottom=0, left=20, right=20)
    p1_r = ca1_right.paragraphs[0]
    p1_r.paragraph_format.space_before = Pt(55)
    p1_r.paragraph_format.space_after = Pt(0)
    p1_r.paragraph_format.line_spacing = 1.0

    # Row 2: Names & NIDN (Locked at exact same horizontal baseline)
    ca2_left = tbl_apv.rows[2].cells[0]
    set_cell_margins(ca2_left, top=0, bottom=0, left=20, right=20)
    p2_l = ca2_left.paragraphs[0]
    p2_l.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p2_l.paragraph_format.space_before = Pt(0)
    p2_l.paragraph_format.space_after = Pt(0)
    p2_l.paragraph_format.line_spacing = 1.15
    p2_l.paragraph_format.first_line_indent = Cm(0)
    r2_l_name = p2_l.add_run("Dr. Fredella Colline, S.E., M.M., CFP®, PFM, CHCP-A\n")
    make_run_pure_black(r2_l_name, "Times New Roman", Pt(12), bold=True)
    r2_l_nidn = p2_l.add_run("NIDN: _________________")
    make_run_pure_black(r2_l_nidn, "Times New Roman", Pt(12))

    ca2_right = tbl_apv.rows[2].cells[1]
    set_cell_margins(ca2_right, top=0, bottom=0, left=20, right=20)
    p2_r = ca2_right.paragraphs[0]
    p2_r.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p2_r.paragraph_format.space_before = Pt(0)
    p2_r.paragraph_format.space_after = Pt(0)
    p2_r.paragraph_format.line_spacing = 1.15
    p2_r.paragraph_format.first_line_indent = Cm(0)
    r2_r_name = p2_r.add_run("Rita Amelinda, S.E., M.M.\n")
    make_run_pure_black(r2_r_name, "Times New Roman", Pt(12), bold=True)
    r2_r_nidn = p2_r.add_run("NIDN: _________________")
    make_run_pure_black(r2_r_nidn, "Times New Roman", Pt(12))

    # 3. Halaman Pengesahan Tim Penguji (hal. iv)
    add_frontmatter_heading(doc, "HALAMAN PENGESAHAN TIM PENGUJI TUGAS AKHIR", page_break=True)

    add_body_paragraph(doc, "Tugas Akhir yang berjudul:", indent=False)
    p_j3 = doc.add_paragraph()
    p_j3.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_j3.paragraph_format.space_before = Pt(6)
    p_j3.paragraph_format.space_after = Pt(6)
    p_j3.paragraph_format.line_spacing = 1.15
    p_j3.paragraph_format.first_line_indent = Cm(0)
    rj3 = p_j3.add_run("“PENGARUH HEDONIC MOTIVATION, DESIRE FOR COMPLETENESS, DAN SPECULATIVE MOTIVE TERHADAP IMPULSIVE BUYING BOOSTER PACK KARTU POKÉMON TCG DENGAN SELF-CONTROL SEBAGAI VARIABEL MODERASI (STUDI PADA KONSUMEN DI JAKARTA BARAT)”")
    make_run_pure_black(rj3, "Times New Roman", Pt(11), bold=True)

    add_body_paragraph(doc, "Telah dipertahankan di hadapan Tim Penguji Tugas Akhir Program Studi S1 Manajemen Fakultas Ekonomi dan Bisnis Universitas Kristen Krida Wacana pada:", indent=False)

    p_tgl = doc.add_paragraph()
    p_tgl.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p_tgl.paragraph_format.space_before = Pt(4)
    p_tgl.paragraph_format.space_after = Pt(8)
    p_tgl.paragraph_format.first_line_indent = Cm(0)
    make_run_pure_black(p_tgl.add_run("Hari / Tanggal Sidang: _________________, _________________ 2026"), "Times New Roman", Pt(12), bold=True)

    # Susunan Penguji sesuai Pedoman FEB UKRIDA 2023 §2.1.e & §4.2.1
    tbl_penguji = doc.add_table(rows=3, cols=3)
    tbl_penguji.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_col_widths_fixed(tbl_penguji, [Cm(4.8), Cm(5.7), Cm(3.5)])
    remove_table_borders(tbl_penguji)

    examiner_rows = [
        ("1. Ketua Penguji", "_________________________\nNIDN: _________________", "( _________________ )"),
        ("2. Penguji I (Dosen Pembimbing)", "Dr. Fredella Colline, S.E., M.M., CFP®, PFM, CHCP-A\nNIDN: _________________", "( _________________ )"),
        ("3. Penguji II", "_________________________\nNIDN: _________________", "( _________________ )"),
    ]
    for r_idx, (role_txt, name_txt, sig_txt) in enumerate(examiner_rows):
        for c_idx, val in enumerate([role_txt, name_txt, sig_txt]):
            cell = tbl_penguji.rows[r_idx].cells[c_idx]
            set_cell_margins(cell, top=180, bottom=180, left=40, right=40)
            p_ex = cell.paragraphs[0]
            p_ex.alignment = WD_ALIGN_PARAGRAPH.RIGHT if c_idx == 2 else WD_ALIGN_PARAGRAPH.LEFT
            p_ex.paragraph_format.line_spacing = 1.15
            p_ex.paragraph_format.first_line_indent = Cm(0)
            make_run_pure_black(p_ex.add_run(val), "Times New Roman", Pt(11.5), bold=(c_idx == 0))

    # 4. Pernyataan Persetujuan Publikasi Karya Tugas Akhir (Lampiran 7 Pedoman 2023, hal. v)
    add_frontmatter_heading(doc, "PERNYATAAN PERSETUJUAN PUBLIKASI KARYA TUGAS AKHIR", page_break=True)

    add_body_paragraph(doc, "Saya mahasiswa Universitas Kristen Krida Wacana yang bertanda tangan di bawah ini:", indent=False)

    tbl_pub_id = doc.add_table(rows=2, cols=3)
    tbl_pub_id.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_col_widths_fixed(tbl_pub_id, [Cm(2.4), Cm(0.4), Cm(11.2)])
    remove_table_borders(tbl_pub_id)
    for row_idx, (c1, c2, c3) in enumerate([("Nama", ":", "Arthur Reezan"), ("NIM", ":", "312023002")]):
        for c_idx, val in enumerate([c1, c2, c3]):
            cell = tbl_pub_id.rows[row_idx].cells[c_idx]
            set_cell_margins(cell, top=20, bottom=20, left=0 if c_idx == 0 else 40, right=40)
            p_cell = cell.paragraphs[0]
            p_cell.paragraph_format.space_before = Pt(0)
            p_cell.paragraph_format.space_after = Pt(0)
            p_cell.paragraph_format.first_line_indent = Cm(0)
            make_run_pure_black(p_cell.add_run(val), "Times New Roman", Pt(12), bold=(c_idx == 2))

    add_body_paragraph(doc, "demi pengembangan ilmu pengetahuan, menyetujui untuk memberikan kepada Universitas Kristen Krida Wacana **Hak Bebas Royalti Non-Eksklusif (*Non-exclusive Royalty-Free Right*)** atas karya tugas akhir saya yang berjudul:", indent=False)

    p_jpub = doc.add_paragraph()
    p_jpub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_jpub.paragraph_format.space_before = Pt(6)
    p_jpub.paragraph_format.space_after = Pt(6)
    p_jpub.paragraph_format.line_spacing = 1.15
    p_jpub.paragraph_format.first_line_indent = Cm(0)
    make_run_pure_black(p_jpub.add_run("“PENGARUH HEDONIC MOTIVATION, DESIRE FOR COMPLETENESS, DAN SPECULATIVE MOTIVE TERHADAP IMPULSIVE BUYING BOOSTER PACK KARTU POKÉMON TCG DENGAN SELF-CONTROL SEBAGAI VARIABEL MODERASI (STUDI PADA KONSUMEN DI JAKARTA BARAT)”"), "Times New Roman", Pt(11), bold=True)

    add_body_paragraph(doc, "beserta perangkat yang diperlukan (bila ada). Dengan Hak Bebas Royalti Non-Eksklusif ini, Universitas Kristen Krida Wacana berhak menyimpan, mengalihmedia/formatkan, mengelolanya dalam bentuk pangkalan data (*database*), mendistribusikannya, dan menampilkan/mempublikasikannya di internet atau media lain untuk kepentingan akademis tanpa perlu meminta izin dari saya selama tetap mencantumkan nama saya sebagai penulis/pencipta.", indent=False)
    add_body_paragraph(doc, "Saya bersedia untuk menanggung secara pribadi, tanpa melibatkan pihak Universitas Kristen Krida Wacana, segala bentuk tuntutan hukum yang timbul atas pelanggaran Hak Cipta dalam karya ilmiah saya ini.", indent=False)
    add_body_paragraph(doc, "Demikian surat pernyataan ini yang saya buat dengan sebenarnya.", indent=False)

    p_pub_sig = doc.add_paragraph()
    p_pub_sig.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    p_pub_sig.paragraph_format.space_before = Pt(18)
    p_pub_sig.paragraph_format.line_spacing = 1.15
    p_pub_sig.paragraph_format.first_line_indent = Cm(0)
    make_run_pure_black(p_pub_sig.add_run("Dibuat di : Jakarta\nTanggal   : ______________ 2026\nYang membuat pernyataan,\n\n\n\n\n"), "Times New Roman", Pt(12))
    make_run_pure_black(p_pub_sig.add_run("(Arthur Reezan)\n"), "Times New Roman", Pt(12), bold=True)
    make_run_pure_black(p_pub_sig.add_run("NIM: 312023002"), "Times New Roman", Pt(12))


def build_full_proposal(skip_chapter3: bool = False, skip_frontmatter: bool = False):
    """Build the full thesis proposal DOCX.

    Args:
        skip_chapter3: If True, omit Bab 3 (review/bimbingan mode).
        skip_frontmatter: If True, omit the 6 formal frontmatter pages
            (Pernyataan Keaslian, Persetujuan, Pengesahan, Kata Pengantar,
            Abstrak, Abstract). Document runs Cover -> TOC -> Bab 1.
            Page numbering: Cover = i, Daftar Isi = ii, Bab 1 = 1.
    """
    # Resolve base_dir relative to this script's location
    script_dir = Path(__file__).resolve().parent
    base_dir = script_dir.parent / "01_Naskah_Utama"
    if not base_dir.exists():
        # Fallback: original hardcoded path
        base_dir = Path(r"z:\SKRIPSII\SKRIPSI-arthur\01_Naskah_Utama")

    # Modular 23 Sep 2026: 6 lembar formal hidup mandiri di
    # 01_Lembar_Persetujuan_Proposal/ — file utama SELALU tanpa frontmatter
    # (Cover -> TOC -> Bab 1), kecuali --with-frontmatter eksplisit.
    if skip_chapter3:
        output_docx = base_dir / "Proposal_Arthur_NoBab3.docx"
    else:
        output_docx = base_dir / "Proposal_Arthur_PokemonTCG.docx"
    img_rerangka = base_dir / "images" / "gambar_rerangka_penelitian.png"
    img_alur = base_dir / "images" / "diagram_alur_penelitian.png"
    img_fig11 = base_dir / "images" / "gambar1_1_media_franchise_ranking.png"
    img_fig12 = base_dir / "images" / "gambar1_2_pokemon_tcg_production_growth.png"
    img_fig13 = base_dir / "images" / "gambar1_3_psa_grading_price_disparity.png"
    img_fig41 = base_dir / "images" / "gambar4_1_simple_slopes.png"

    print(f"[*] Starting Publication-Grade Word Proposal Generation...")
    doc = Document()

    # Configure document base styles to match FEB UKRIDA 2023
    try:
        style_normal = doc.styles['Normal']
        style_normal.font.name = 'Times New Roman'
        style_normal.font.size = Pt(12)
        style_normal.font.color.rgb = RGBColor(0, 0, 0)
    except Exception as e:
        print(f"[WARN] Could not customize Normal style: {e}")

    try:
        style_footer = doc.styles['Footer']
        style_footer.font.name = 'Times New Roman'
        style_footer.font.size = Pt(10)
        style_footer.font.bold = True
        style_footer.font.color.rgb = RGBColor(0, 0, 0)
        style_footer.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    except Exception as e:
        print(f"[WARN] Could not customize Footer style: {e}")

    # Configure Heading styles with explicit OpenXML pure black (no themeColor)
    for level, style_name in [(1, 'Heading 1'), (2, 'Heading 2'), (3, 'Heading 3')]:
        try:
            h_style = doc.styles[style_name]
            h_style.font.name = 'Times New Roman'
            h_style.font.size = Pt(12)
            h_style.font.bold = True
            h_style.font.color.rgb = RGBColor(0, 0, 0)
            h_style.paragraph_format.line_spacing = 1.5
            h_style.paragraph_format.keep_with_next = True
            h_style.paragraph_format.first_line_indent = Cm(0)
            if level == 1:
                h_style.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
                h_style.paragraph_format.space_before = Pt(0)
                h_style.paragraph_format.space_after = Pt(12)
            elif level == 2:
                h_style.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.LEFT
                h_style.paragraph_format.space_before = Pt(12)
                h_style.paragraph_format.space_after = Pt(6)
            elif level == 3:
                h_style.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.LEFT
                h_style.paragraph_format.space_before = Pt(6)
                h_style.paragraph_format.space_after = Pt(3)

            rPr = h_style.element.get_or_add_rPr()
            for c in rPr.findall(qn('w:color')):
                rPr.remove(c)
            rPr.append(parse_xml(f'<w:color {nsdecls("w")} w:val="000000"/>'))
            for rf in rPr.findall(qn('w:rFonts')):
                rPr.remove(rf)
            rPr.append(parse_xml(f'<w:rFonts {nsdecls("w")} w:ascii="Times New Roman" w:hAnsi="Times New Roman" w:cs="Times New Roman"/>'))
        except Exception as e:
            print(f"[WARN] Could not customize style {style_name}: {e}")

    # Register and configure official TOC styles (TOC 1, TOC 2, TOC 3) with right tab stops & dot leaders
    toc_styles_data = [
        ('TOC 1', Pt(11), True, Cm(0)),
        ('TOC 2', Pt(11), False, Cm(0.6)),
        ('TOC 3', Pt(10.5), False, Cm(1.2))
    ]
    for toc_name, fsize, fbold, findent in toc_styles_data:
        try:
            try:
                toc_style = doc.styles.add_style(toc_name, docx.enum.style.WD_STYLE_TYPE.PARAGRAPH)
            except Exception:
                toc_style = doc.styles[toc_name]
            toc_style.font.name = 'Times New Roman'
            toc_style.font.size = fsize
            toc_style.font.bold = fbold
            toc_style.font.color.rgb = RGBColor(0, 0, 0)
            toc_style.paragraph_format.line_spacing = 1.15
            toc_style.paragraph_format.space_before = Pt(0)
            toc_style.paragraph_format.space_after = Pt(2)
            toc_style.paragraph_format.left_indent = findent
            toc_style.paragraph_format.first_line_indent = Cm(0)
            toc_style.paragraph_format.right_indent = Cm(0)

            pPr = toc_style.element.get_or_add_pPr()
            for tb in pPr.findall(qn('w:tabs')):
                pPr.remove(tb)
            tabs_elm = parse_xml(f'<w:tabs {nsdecls("w")}><w:tab w:val="right" w:leader="dot" w:pos="7938"/></w:tabs>')
            pPr.append(tabs_elm)

            rPr = toc_style.element.get_or_add_rPr()
            for c in rPr.findall(qn('w:color')):
                rPr.remove(c)
            rPr.append(parse_xml(f'<w:color {nsdecls("w")} w:val="000000"/>'))
        except Exception as e:
            print(f"[WARN] Could not setup {toc_name}: {e}")

    # ------------------------------------------------------------------------
    # SECTION 1: HALAMAN SAMPUL / COVER (hal. i - unnumbered)
    # ------------------------------------------------------------------------
    sec_cover = doc.sections[0]
    sec_cover.page_width = Cm(21.0)
    sec_cover.page_height = Cm(29.7)
    sec_cover.top_margin = Cm(3.0)
    sec_cover.bottom_margin = Cm(3.0)
    sec_cover.left_margin = Cm(4.0)
    sec_cover.right_margin = Cm(3.0)

    # Empty unlinked footer for cover
    sec_cover.different_first_page_header_footer = True
    footer_cover = sec_cover.first_page_footer
    p_fc = footer_cover.paragraphs[0]
    p_fc.text = ""

    # Cover Logo (Pedoman §3.3: 5x5 cm emas)
    img_pentagram_gold = base_dir / "images" / "ukrida_pentagram_gold.png"
    img_pentagram = base_dir / "images" / "ukrida_pentagram.png"
    cov_logo = img_pentagram_gold if img_pentagram_gold.exists() else img_pentagram
    if cov_logo.exists():
        p_logo = doc.add_paragraph()
        p_logo.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_logo.paragraph_format.space_before = Pt(0)
        p_logo.paragraph_format.space_after = Pt(14)
        p_logo.paragraph_format.first_line_indent = Cm(0)
        p_logo.add_run().add_picture(str(cov_logo), width=Cm(5.0), height=Cm(5.0))

    # Cover Content (Hardcover Gold #B8860B, 1.5 spasi)
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(4)
    p.paragraph_format.space_after = Pt(14)
    p.paragraph_format.line_spacing = 1.5
    p.paragraph_format.first_line_indent = Cm(0)
    r = p.add_run("TUGAS AKHIR")
    make_run_cover_gold(r, "Times New Roman", Pt(14), bold=True)

    # Title
    p_title = doc.add_paragraph()
    p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_title.paragraph_format.space_before = Pt(8)
    p_title.paragraph_format.space_after = Pt(18)
    p_title.paragraph_format.line_spacing = 1.5
    p_title.paragraph_format.first_line_indent = Cm(0)

    title_parts = [
        ("PENGARUH ", False),
        ("HEDONIC MOTIVATION", True),
        (", ", False),
        ("DESIRE FOR COMPLETENESS", True),
        (", DAN ", False),
        ("SPECULATIVE MOTIVE", True),
        (" TERHADAP ", False),
        ("IMPULSIVE BUYING", True),
        (" ", False),
        ("BOOSTER PACK", True),
        (" KARTU POKÉMON TCG DENGAN ", False),
        ("SELF-CONTROL", True),
        (" SEBAGAI VARIABEL MODERASI (STUDI PADA KONSUMEN DI JAKARTA BARAT)", False)
    ]
    for text_val, is_italic in title_parts:
        run = p_title.add_run(text_val)
        make_run_cover_gold(run, "Times New Roman", Pt(14), bold=True, italic=is_italic)

    # Subtitle
    p_sub = doc.add_paragraph()
    p_sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_sub.paragraph_format.space_before = Pt(12)
    p_sub.paragraph_format.space_after = Pt(18)
    p_sub.paragraph_format.line_spacing = 1.5
    p_sub.paragraph_format.first_line_indent = Cm(0)
    r = p_sub.add_run("Diajukan Kepada Program Studi S1 Manajemen\nUntuk Memenuhi Salah Satu Syarat Memperoleh Gelar Sarjana Manajemen (S.M.)")
    make_run_cover_gold(r, "Times New Roman", Pt(12))

    # Author
    p_auth = doc.add_paragraph()
    p_auth.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_auth.paragraph_format.space_before = Pt(16)
    p_auth.paragraph_format.space_after = Pt(24)
    p_auth.paragraph_format.line_spacing = 1.5
    p_auth.paragraph_format.first_line_indent = Cm(0)
    r1 = p_auth.add_run("Diajukan Oleh:\n")
    make_run_cover_gold(r1, "Times New Roman", Pt(12))
    r2 = p_auth.add_run("Arthur Reezan\n(312023002)")
    make_run_cover_gold(r2, "Times New Roman", Pt(12), bold=True)

    # Institution Footer
    p_inst = doc.add_paragraph()
    p_inst.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_inst.paragraph_format.space_before = Pt(24)
    p_inst.paragraph_format.space_after = Pt(0)
    p_inst.paragraph_format.line_spacing = 1.5
    p_inst.paragraph_format.first_line_indent = Cm(0)
    r_inst = p_inst.add_run(
        "PROGRAM STUDI S1 MANAJEMEN\n"
        "FAKULTAS EKONOMI DAN BISNIS\n"
        "UNIVERSITAS KRISTEN KRIDA WACANA\n"
        "JAKARTA 2026"
    )
    make_run_cover_gold(r_inst, "Times New Roman", Pt(12), bold=True)

    # ------------------------------------------------------------------------
    # SECTION 2: FRONTMATTER (Halaman Judul i tak tercetak + ii.. Roman tengah bawah)
    # ------------------------------------------------------------------------
    sec_front = doc.add_section(WD_SECTION.NEW_PAGE)
    sec_front.page_width = Cm(21.0)
    sec_front.page_height = Cm(29.7)
    sec_front.top_margin = Cm(3.0)
    sec_front.bottom_margin = Cm(3.0)
    sec_front.left_margin = Cm(4.0)
    sec_front.right_margin = Cm(3.0)
    sec_front.header.is_linked_to_previous = False
    sec_front.footer.is_linked_to_previous = False

    if skip_frontmatter:
        sec_front.different_first_page_header_footer = False
        add_page_number_to_footer(sec_front, is_roman=True, start_num=1)
    else:
        # Halaman Judul (hal. i pertama di Section 2): dihitung i tapi nomor tidak ditulis (§3.2.a.3)
        sec_front.different_first_page_header_footer = True
        sec_front.first_page_footer.is_linked_to_previous = False
        sec_front.first_page_footer.paragraphs[0].text = ""
        add_page_number_to_footer(sec_front, is_roman=True, start_num=1)

        if img_pentagram.exists():
            pj_logo = doc.add_paragraph()
            pj_logo.alignment = WD_ALIGN_PARAGRAPH.CENTER
            pj_logo.paragraph_format.space_before = Pt(0)
            pj_logo.paragraph_format.space_after = Pt(14)
            pj_logo.paragraph_format.first_line_indent = Cm(0)
            pj_logo.add_run().add_picture(str(img_pentagram), width=Cm(5.0), height=Cm(5.0))

        pj_type = doc.add_paragraph()
        pj_type.alignment = WD_ALIGN_PARAGRAPH.CENTER
        pj_type.paragraph_format.space_before = Pt(4)
        pj_type.paragraph_format.space_after = Pt(14)
        pj_type.paragraph_format.line_spacing = 1.5
        pj_type.paragraph_format.first_line_indent = Cm(0)
        make_run_pure_black(pj_type.add_run("TUGAS AKHIR"), "Times New Roman", Pt(14), bold=True)

        pj_title = doc.add_paragraph()
        pj_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
        pj_title.paragraph_format.space_before = Pt(8)
        pj_title.paragraph_format.space_after = Pt(18)
        pj_title.paragraph_format.line_spacing = 1.5
        pj_title.paragraph_format.first_line_indent = Cm(0)
        for text_val, is_italic in title_parts:
            make_run_pure_black(pj_title.add_run(text_val), "Times New Roman", Pt(14), bold=True, italic=is_italic)

        pj_sub = doc.add_paragraph()
        pj_sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
        pj_sub.paragraph_format.space_before = Pt(12)
        pj_sub.paragraph_format.space_after = Pt(18)
        pj_sub.paragraph_format.line_spacing = 1.5
        pj_sub.paragraph_format.first_line_indent = Cm(0)
        make_run_pure_black(pj_sub.add_run("Diajukan Kepada Program Studi S1 Manajemen\nUntuk Memenuhi Salah Satu Syarat Memperoleh Gelar Sarjana Manajemen (S.M.)"), "Times New Roman", Pt(12))

        pj_auth = doc.add_paragraph()
        pj_auth.alignment = WD_ALIGN_PARAGRAPH.CENTER
        pj_auth.paragraph_format.space_before = Pt(16)
        pj_auth.paragraph_format.space_after = Pt(24)
        pj_auth.paragraph_format.line_spacing = 1.5
        pj_auth.paragraph_format.first_line_indent = Cm(0)
        make_run_pure_black(pj_auth.add_run("Diajukan Oleh:\n"), "Times New Roman", Pt(12))
        make_run_pure_black(pj_auth.add_run("Arthur Reezan\n(312023002)"), "Times New Roman", Pt(12), bold=True)

        pj_inst = doc.add_paragraph()
        pj_inst.alignment = WD_ALIGN_PARAGRAPH.CENTER
        pj_inst.paragraph_format.space_before = Pt(24)
        pj_inst.paragraph_format.space_after = Pt(0)
        pj_inst.paragraph_format.line_spacing = 1.5
        pj_inst.paragraph_format.first_line_indent = Cm(0)
        make_run_pure_black(pj_inst.add_run(
            "PROGRAM STUDI S1 MANAJEMEN\n"
            "FAKULTAS EKONOMI DAN BISNIS\n"
            "UNIVERSITAS KRISTEN KRIDA WACANA\n"
            "JAKARTA 2026"
        ), "Times New Roman", Pt(12), bold=True)

    # ------------------------------------------------------------------------
    # SECTION 2: FRONTMATTER
    # ------------------------------------------------------------------------
    id_data = [
        ("Nama Mahasiswa", ":", "Arthur Reezan"),
        ("NIM", ":", "312023002"),
        ("Program Studi", ":", "Program Studi S1 Manajemen"),
        ("Konsentrasi", ":", "Manajemen Keuangan")
    ]

    if not skip_frontmatter:
        if not skip_chapter3:
            # Full proposal requires formal approval sheets
            build_formal_approval_sheets(doc, id_data)
            add_frontmatter_heading(doc, "KATA PENGANTAR", page_break=True)
        else:
            # NoBab3 proposal (review/bimbingan mode) starts directly with Kata Pengantar
            add_frontmatter_heading(doc, "KATA PENGANTAR", page_break=False)

    if not skip_frontmatter:
        add_body_paragraph(doc, "Puji dan syukur penulis panjatkan ke hadirat Tuhan Yang Maha Esa atas limpahan kasih, rahmat, dan karunia-Nya, sehingga tugas akhir berjudul **“PENGARUH HEDONIC MOTIVATION, DESIRE FOR COMPLETENESS, DAN SPECULATIVE MOTIVE TERHADAP IMPULSIVE BUYING BOOSTER PACK KARTU POKÉMON TCG DENGAN SELF-CONTROL SEBAGAI VARIABEL MODERASI (STUDI PADA KONSUMEN DI JAKARTA BARAT)”** ini dapat diselesaikan dengan baik sebagai salah satu syarat memperoleh gelar Sarjana Manajemen pada Program Studi S1 Manajemen, Konsentrasi Manajemen Keuangan, Fakultas Ekonomi dan Bisnis, Universitas Kristen Krida Wacana (UKRIDA).")
        add_body_paragraph(doc, "Dalam proses penyusunan tugas akhir ini, penulis menerima bimbingan, arahan akademis, dan dorongan moral yang sangat berharga. Rasa hormat dan terima kasih mendalam penulis sampaikan kepada:")

        kp_points = [
            "Dr. Fredella Colline, S.E., M.M., CFP®, PFM, CHCP-A, selaku Dosen Pembimbing Tugas Akhir, atas ketelitian, kesabaran, bimbingan kritis, dan dedikasi luar biasa dalam membimbing penyusunan tugas akhir ini hingga selesai.",
            "Rita Amelinda, S.E., M.M., selaku Ketua Program Studi S1 Manajemen FEB UKRIDA, atas arahan administratif dan bimbingan akademik yang senantiasa memudahkan studi penulis.",
            "Bapak dan Ibu Tim Penguji Tugas Akhir, atas kesediaan menguji serta masukan kritis yang konstruktif demi penyempurnaan naskah penelitian ini.",
            "Seluruh Dosen dan Staf Pengajar FEB UKRIDA, atas ilmu pengetahuan analisis keuangan dan integritas etika profesional yang telah dibagikan selama masa perkuliahan.",
            "Kedua Orang Tua dan Keluarga Tercinta, atas doa tiada henti, kasih sayang, dan pengorbanan tulus yang menjadi sumber kekuatan utama bagi penulis.",
            "Rekan-rekan Mahasiswa Manajemen FEB UKRIDA Angkatan 2023, atas diskusi ilmiah, motivasi, dan persahabatan erat selama masa studi.",
            "Komunitas Kolektor dan Pemain Pokémon TCG di Jakarta Barat dan Indonesia, atas partisipasi dan dinamika empiris pasar kartu hobi di lapangan."
        ]
        for idx, kpt in enumerate(kp_points):
            p_kp = doc.add_paragraph()
            p_kp.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            p_kp.paragraph_format.left_indent = Cm(1.25)
            p_kp.paragraph_format.first_line_indent = Cm(-0.63)
            p_kp.paragraph_format.space_before = Pt(0)
            p_kp.paragraph_format.space_after = Pt(3)
            p_kp.paragraph_format.line_spacing = 1.15
            r_idx = p_kp.add_run(f"{idx+1}.  ")
            make_run_pure_black(r_idx, "Times New Roman", Pt(12), bold=True)
            r_kpt = p_kp.add_run(kpt)
            make_run_pure_black(r_kpt, "Times New Roman", Pt(12))

        add_body_paragraph(doc, "Penulis menyadari bahwa tugas akhir ini masih memiliki keterbatasan. Segala kritik dan saran membangun sangat diharapkan demi penyempurnaan karya ilmiah selanjutnya.")

        p_tutup = doc.add_paragraph()
        p_tutup.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        p_tutup.paragraph_format.space_before = Pt(18)
        p_tutup.paragraph_format.line_spacing = 1.15
        make_run_pure_black(p_tutup.add_run("Jakarta,                  2026\nPenulis,\n\n\n\n"), "Times New Roman", Pt(12))
        make_run_pure_black(p_tutup.add_run("Arthur Reezan\n"), "Times New Roman", Pt(12), bold=True)
        make_run_pure_black(p_tutup.add_run("NIM: 312023002"), "Times New Roman", Pt(12))

        # 5. Abstrak Bahasa Indonesia
        h_abs = add_frontmatter_heading(doc, "ABSTRAK", page_break=True)
        h_abs.paragraph_format.space_after = Pt(0)
        h_abs.paragraph_format.line_spacing = 1.0

        p_j4 = doc.add_paragraph()
        p_j4.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_j4.paragraph_format.space_before = Pt(0)
        p_j4.paragraph_format.space_after = Pt(0)
        p_j4.paragraph_format.line_spacing = 1.0
        rj4 = p_j4.add_run("PENGARUH HEDONIC MOTIVATION, DESIRE FOR COMPLETENESS, DAN SPECULATIVE MOTIVE TERHADAP IMPULSIVE BUYING BOOSTER PACK KARTU POKÉMON TCG DENGAN SELF-CONTROL SEBAGAI VARIABEL MODERASI (STUDI PADA KONSUMEN DI JAKARTA BARAT)\nArthur Reezan (312023002)\nProgram Studi S1 Manajemen, Fakultas Ekonomi dan Bisnis, Universitas Kristen Krida Wacana\nDosen Pembimbing: Dr. Fredella Colline, S.E., M.M., CFP®, PFM, CHCP-A")
        make_run_pure_black(rj4, "Times New Roman", Pt(12), bold=True)

        for p_abs_text in [
            "Penelitian ini menguji keterkaitan asosiatif *hedonic motivation*, *desire for completeness*, dan *speculative motive* terhadap *impulsive buying* *booster pack* kartu Pokémon *Trading Card Game* (TCG) fisik resmi berbahasa Indonesia di Jakarta Barat serta peran moderasi *self-control*.",
            "Penelitian survei *cross-sectional* kuantitatif asosiatif (*purposive sampling*) ini menyasar WNI berusia minimal 17 tahun di Jakarta Barat yang membeli *booster pack* resmi dalam 12 bulan terakhir. Dari 341 respons mentah (8–23 Desember 2026), 8 tidak lolos penyaringan sehingga diperoleh sampel utama *N* = 333 (melampaui ambang 111 menurut Green, 1991) dan sub-sampel sensitivitas *N* = 303 tanpa 30 kontradiksi S4–P4, yang dianalisis via *Moderated Regression Analysis* (MRA) dua tahap *mean-centered* (Aiken & West, 1991; Hayes, 2018) dengan galat baku robust HC3 dan uji ketahanan *Weighted Least Squares* (WLS).",
            "Seluruh 27 butir menunjukkan korelasi skor butir-total signifikan (*p* < 0,001) serta konsistensi internal memadai pada sampel utama (α ≥ 0,899), bebas multikolinearitas (VIF ≤ 1,092), tidak melanggar asumsi normalitas (Shapiro-Wilk *p* = 0,113) maupun homoskedastisitas (Breusch-Pagan *p* = 0,656; Glejser *p* = 0,716), meskipun validitas diskriminan tidak terkonfirmasi (analisis paralel menyarankan 4 faktor; butir *X*3 dan *X*2 belum melalui validasi pengembangan skala formal CVI). Meskipun blok kuadratik tidak signifikan (*p* = 0,236), Ramsey RESET signifikan (*p* < 0,001) mengindikasikan potensi salah spesifikasi bentuk fungsional yang belum teratasi blok kuadratik, HC3, maupun WLS, sehingga model linear ditafsirkan sebagai aproksimasi orde pertama. Model 1 mencapai *R*² = 0,5539; penambahan blok interaksi pada Model 2 menaikkan *R*² menjadi 0,6589 (*Adjusted R*² = 0,6515; Δ*R*² = 0,1049; *F*(3, 325) = 33,323; *p* < 0,001). Secara parsial, *hedonic motivation* (*b* = 0,467; *p* < 0,001) dan *speculative motive* (*b* = 0,315; *p* < 0,001) berasosiasi positif signifikan dengan *impulsive buying*, sedangkan *desire for completeness* tidak signifikan (*b* = −0,013; *p* = 0,708). *Self-control* melemahkan kaitan *hedonic motivation* (*b* = −0,159; *p* OLS = 0,0001; *p* HC3 < 0,001) dan *speculative motive* (*b* = −0,342; *p* < 0,001), hingga tidak lagi signifikan pada kendali diri tinggi (+1 SD), namun belum memoderasi jalur *desire for completeness* (*b* = −0,032; *p* OLS = 0,463; *p* HC3 = 0,406)."
        ]:
            p_abs = doc.add_paragraph()
            p_abs.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            p_abs.paragraph_format.line_spacing = 1.0
            p_abs.paragraph_format.space_before = Pt(0)
            p_abs.paragraph_format.space_after = Pt(0)
            p_abs.paragraph_format.first_line_indent = Cm(1.25)
            parse_markdown_runs(p_abs, p_abs_text, base_size=Pt(12))

        p_kw = doc.add_paragraph()
        p_kw.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p_kw.paragraph_format.line_spacing = 1.0
        p_kw.paragraph_format.space_before = Pt(2)
        p_kw.paragraph_format.space_after = Pt(0)
        p_kw.paragraph_format.first_line_indent = Cm(0)
        r_kw_pre = p_kw.add_run("Kata Kunci: ")
        make_run_pure_black(r_kw_pre, "Times New Roman", Pt(12), bold=True)
        parse_markdown_runs(
            p_kw,
            "*Impulsive Buying*, *Hedonic Motivation*, *Desire for Completeness*, *Speculative Motive*, *Self-Control*, *Moderated Regression Analysis*, Pokémon TCG, Jakarta Barat, Keuangan Perilaku (*Behavioral Finance*).",
            base_size=Pt(12)
        )

        # 6. Abstract English
        h_abs_en = add_frontmatter_heading(doc, "ABSTRACT", page_break=True)
        h_abs_en.paragraph_format.space_after = Pt(0)
        h_abs_en.paragraph_format.line_spacing = 1.0

        p_j5 = doc.add_paragraph()
        p_j5.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_j5.paragraph_format.space_before = Pt(0)
        p_j5.paragraph_format.space_after = Pt(0)
        p_j5.paragraph_format.line_spacing = 1.0
        rj5 = p_j5.add_run(
            "THE EFFECT OF HEDONIC MOTIVATION, DESIRE FOR COMPLETENESS, AND SPECULATIVE MOTIVE "
            "ON IMPULSIVE BUYING OF POKÉMON TCG BOOSTER PACKS WITH SELF-CONTROL AS A MODERATING VARIABLE "
            "(A STUDY ON CONSUMERS IN WEST JAKARTA)\n"
            "Arthur Reezan (312023002)\n"
            "Undergraduate Program in Management, Faculty of Economics and Business, UKRIDA\n"
            "Thesis Advisor: Dr. Fredella Colline, S.E., M.M., CFP®, PFM, CHCP-A"
        )
        make_run_pure_black(rj5, "Times New Roman", Pt(12), bold=True)

        for p_abs_en_text in [
            "This study examines the associations of hedonic motivation, desire for completeness, and speculative motive with impulsive buying of official Indonesian physical Pokémon Trading Card Game (Pokémon TCG) booster packs in West Jakarta, and evaluates the moderating role of self-control.",
            "Using an associative quantitative cross-sectional survey (purposive sampling), primary data were collected from Indonesian citizens aged 17+ residing or transacting in West Jakarta who bought official booster packs within 12 months. From 341 raw entries (Dec 8–23, 2026), screening removed 8 non-eligible rows, leaving N = 333 primary respondents (exceeding the minimum 111-respondent threshold; Green, 1991) plus an N = 303 sensitivity subsample excluding 30 S4–P4 contradictions, analyzed via two-stage mean-centered Moderated Regression Analysis (MRA) with HC3 robust standard errors and WLS.",
            "All 27 items demonstrated significant item-total correlations (p < 0.001) and adequate internal consistency in the primary sample (α ≥ 0.899), with no multicollinearity (VIF ≤ 1.092) and no violation of residual normality (Shapiro-Wilk p = 0.113) or homoscedasticity (Breusch-Pagan p = 0.656; Glejser p = 0.716), though discriminant validity remains unconfirmed (parallel analysis suggested 4 factors, and X3 and X2 lacked formal CVI scale validation); although quadratic blocks were non-significant (p = 0.236), Ramsey RESET (p < 0.001) indicates potential functional-form misspecification in the linear model not resolved by quadratic terms, HC3, or WLS, so the linear MRA is interpreted as a first-order approximation. Model 1 achieved R² = 0.5539, and adding the interaction block in Model 2 raised R² to 0.6589 (Adjusted R² = 0.6515; ΔR² = 0.1049; F(3, 325) = 33.323; p < 0.001). Hedonic motivation (b = 0.467; p < 0.001) and speculative motive (b = 0.315; p < 0.001) were positively associated with impulsive buying, whereas desire for completeness showed no significant direct association (b = −0.013; p = 0.708). Self-control statistically attenuated both hedonic motivation (b = −0.159, p OLS = 0.0001, p HC3 < 0.001) and speculative motive (b = −0.342, p < 0.001), while no moderation evidence was found for desire for completeness (b = −0.032, p OLS = 0.463, p HC3 = 0.406). Overall, stronger self-control dampens hedonic impulses and statistically attenuates speculative tendencies to non-significance at high levels (+1 SD)."
        ]:
            p_abs_en = doc.add_paragraph()
            p_abs_en.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            p_abs_en.paragraph_format.line_spacing = 1.0
            p_abs_en.paragraph_format.space_before = Pt(0)
            p_abs_en.paragraph_format.space_after = Pt(0)
            p_abs_en.paragraph_format.first_line_indent = Cm(1.25)
            r_abs_en = p_abs_en.add_run(p_abs_en_text)
            make_run_pure_black(r_abs_en, "Times New Roman", Pt(12), italic=True)

        p_kw_en = doc.add_paragraph()
        p_kw_en.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p_kw_en.paragraph_format.line_spacing = 1.0
        p_kw_en.paragraph_format.space_before = Pt(2)
        p_kw_en.paragraph_format.space_after = Pt(0)
        p_kw_en.paragraph_format.first_line_indent = Cm(0)
        r_kw_en_pre = p_kw_en.add_run("Keywords: ")
        make_run_pure_black(r_kw_en_pre, "Times New Roman", Pt(12), bold=True, italic=True)
        r_kw_en_body = p_kw_en.add_run("Impulsive Buying, Hedonic Motivation, Desire for Completeness, Speculative Motive, Self-Control, Moderated Regression Analysis, Pokémon TCG, West Jakarta, Behavioral Finance.")
        make_run_pure_black(r_kw_en_body, "Times New Roman", Pt(12), italic=True)

        # UKRIDA §2.1.i Wet-Signature Block on ABSTRACT
        tbl_abs_sig = doc.add_table(rows=1, cols=2)
        tbl_abs_sig.alignment = WD_TABLE_ALIGNMENT.CENTER
        set_col_widths_fixed(tbl_abs_sig, [Cm(3.4), Cm(10.6)])
        remove_table_borders(tbl_abs_sig)
        for c_idx, (role_lbl, name_lbl, id_lbl) in enumerate([
            ("Mahasiswa", "(Arthur Reezan)", "NIM: 312023002"),
            ("Dosen Pembimbing", "(Dr. Fredella Colline, S.E., M.M., CFP®, PFM, CHCP-A)", "NIDN: _________________"),
        ]):
            cell = tbl_abs_sig.rows[0].cells[c_idx]
            set_cell_margins(cell, top=0, bottom=0, left=0, right=0)
            p_s = cell.paragraphs[0]
            p_s.alignment = WD_ALIGN_PARAGRAPH.LEFT
            p_s.paragraph_format.space_before = Pt(2)
            p_s.paragraph_format.space_after = Pt(0)
            p_s.paragraph_format.line_spacing = 1.0
            p_s.paragraph_format.first_line_indent = Cm(0)
            make_run_pure_black(p_s.add_run(f"{role_lbl}\n\n"), "Times New Roman", Pt(12))
            make_run_pure_black(p_s.add_run(f"{name_lbl}\n"), "Times New Roman", Pt(12), bold=True)
            make_run_pure_black(p_s.add_run(id_lbl), "Times New Roman", Pt(12))

    # 7. Daftar Isi
    add_daftar_isi_heading(doc, page_break=True)

    toc_items_nobab3 = [
        ("DAFTAR TABEL", "ix"),
        ("DAFTAR GAMBAR", "x"),
        ("BAB I PENDAHULUAN", "1"),
        ("  1.1 Latar Belakang Penelitian", "1"),
        ("  1.2 Perumusan Masalah", "16"),
        ("  1.3 Tujuan Penelitian", "17"),
        ("  1.4 Manfaat Penelitian", "17"),
        ("      1.4.1 Manfaat Teoretis", "17"),
        ("      1.4.2 Manfaat Praktis", "18"),
        ("BAB II KAJIAN PUSTAKA DAN PENGEMBANGAN HIPOTESIS", "19"),
        ("  2.1 Landasan Teori", "19"),
        ("      2.1.1 Landasan Teoretis: Pendekatan Keuangan Perilaku (Behavioral Finance)", "19"),
        ("      2.1.2 Pendekatan Stimulus-Organism-Response (S-O-R)", "19"),
        ("      2.1.3 Psikologi Kolektor dan Collection-Goal Tipping Point Effect", "20"),
        ("      2.1.4 Teori Regulasi Diri (Self-Regulation Theory)", "20"),
        ("  2.2 Kajian Variabel Penelitian", "20"),
        ("      2.2.1 Variabel Dependen (Y): Impulsive Buying (Pembelian Impulsif)", "20"),
        ("      2.2.2 Variabel Independen (X1): Hedonic Motivation (Motivasi Hedonis)", "21"),
        ("      2.2.3 Variabel Independen (X2): Desire for Completeness (Hasrat Kelengkapan Koleksi)", "21"),
        ("      2.2.4 Variabel Independen (X3): Speculative Motive (Motif Spekulasi Finansial)", "21"),
        ("      2.2.5 Variabel Moderasi (M): Self-Control (Kontrol Diri)", "22"),
        ("  2.3 Penelitian Sebelumnya", "22"),
        ("  2.4 Pengembangan Hipotesis", "25"),
        ("      2.4.1 Pengaruh Hedonic Motivation terhadap Impulsive Buying", "25"),
        ("      2.4.2 Pengaruh Desire for Completeness terhadap Impulsive Buying", "25"),
        ("      2.4.3 Pengaruh Speculative Motive terhadap Impulsive Buying", "26"),
        ("      2.4.4 Pengaruh Moderasi Self-Control terhadap Hubungan Hedonic Motivation dan Impulsive Buying", "26"),
        ("      2.4.5 Pengaruh Moderasi Self-Control terhadap Hubungan Desire for Completeness dan Impulsive Buying", "27"),
        ("      2.4.6 Pengaruh Moderasi Self-Control terhadap Hubungan Speculative Motive dan Impulsive Buying", "28"),
        ("  2.5 Rerangka Penelitian", "28"),
        ("DAFTAR PUSTAKA", "30")
    ]

    # C-LOT-1: angka = halaman cetak PDF 57 hlm settled (XeLaTeX .toc hasil phantomsection-build;
    # frontmatter: Cover i + Pernyataan ii + Persetujuan iii + Pengesahan iv + Kata Pengantar v +
    # Abstrak vi + Abstract vii + LOT x + LOF xi; Bab I-III arab 1-40 + DP 42).
    toc_items_full = [
        ("PERNYATAAN KEASLIAN KARYA TUGAS AKHIR", "ii"),
        ("HALAMAN PERSETUJUAN TUGAS AKHIR", "iii"),
        ("HALAMAN PENGESAHAN TIM PENGUJI TUGAS AKHIR", "iv"),
        ("PERNYATAAN PERSETUJUAN PUBLIKASI KARYA TUGAS AKHIR", "v"),
        ("KATA PENGANTAR", "vi"),
        ("ABSTRAK", "viii"),
        ("ABSTRACT", "ix"),
        ("DAFTAR TABEL", "xiii"),
        ("DAFTAR GAMBAR", "xiv"),
        ("DAFTAR PERSAMAAN", "xv"),
        ("BAB I PENDAHULUAN", "1"),
        ("  1.1 Latar Belakang Penelitian", "1"),
        ("  1.2 Perumusan Masalah", "12"),
        ("  1.3 Tujuan Penelitian", "12"),
        ("  1.4 Manfaat Penelitian", "13"),
        ("      1.4.1 Manfaat Teoretis", "13"),
        ("      1.4.2 Manfaat Praktis", "14"),
        ("BAB II KAJIAN PUSTAKA DAN PENGEMBANGAN HIPOTESIS", "15"),
        ("  2.1 Landasan Teori", "15"),
        ("      2.1.1 Landasan Teoretis: Pendekatan Keuangan Perilaku (Behavioral Finance)", "15"),
        ("      2.1.2 Pendekatan Stimulus-Organism-Response (S-O-R) sebagai Lensa Konseptual", "16"),
        ("      2.1.3 Psikologi Kolektor, Goal Adoption, dan Pseudo-Set Framing", "16"),
        ("      2.1.4 Teori Regulasi Diri (Self-Regulation Theory)", "17"),
        ("  2.2 Kajian Variabel Penelitian", "17"),
        ("      2.2.1 Variabel Dependen (Y): Pembelian Impulsif (Impulsive Buying)", "17"),
        ("      2.2.2 Variabel Independen (X1): Motivasi Hedonis (Hedonic Motivation)", "18"),
        ("      2.2.3 Variabel Independen (X2): Hasrat Kelengkapan Koleksi (Desire for Completeness)", "18"),
        ("      2.2.4 Variabel Independen (X3): Motif Spekulasi Finansial (Speculative Motive)", "19"),
        ("      2.2.5 Variabel Moderasi (M): Kontrol Diri (Self-Control)", "19"),
        ("  2.3 Penelitian Sebelumnya", "20"),
        ("  2.4 Pengembangan Hipotesis", "22"),
        ("      2.4.1 Pengaruh Hedonic Motivation terhadap Impulsive Buying", "22"),
        ("      2.4.2 Pengaruh Desire for Completeness terhadap Impulsive Buying", "23"),
        ("      2.4.3 Pengaruh Speculative Motive terhadap Impulsive Buying", "24"),
        ("      2.4.4 Pengaruh Moderasi Self-Control terhadap Hubungan Hedonic Motivation dan Impulsive Buying", "25"),
        ("      2.4.5 Pengaruh Moderasi Self-Control terhadap Hubungan Desire for Completeness dan Impulsive Buying", "25"),
        ("      2.4.6 Pengaruh Moderasi Self-Control terhadap Hubungan Speculative Motive dan Impulsive Buying", "26"),
        ("  2.5 Rerangka Penelitian", "27"),
        ("BAB III METODE PENELITIAN", "28"),
        ("  3.1 Jenis dan Sumber Data", "28"),
        ("      3.1.1 Batasan Penelitian dan Ruang Lingkup Operasional", "29"),
        ("  3.2 Populasi dan Sampel", "29"),
        ("      3.2.1 Populasi dan Identifikasi Sumber Komunitas", "29"),
        ("      3.2.2 Sampel dan Justifikasi Kriteria Inklusi", "30"),
        ("      3.2.3 Prosedur Distribusi Kuesioner: Pendekatan Gabungan Dua Jalur (Daring dan Luring)", "32"),
        ("      3.2.4 Penentuan Ukuran Sampel", "33"),
        ("      3.2.5 Justifikasi Komparatif Pemilihan Teknik Sampling", "34"),
        ("  3.3 Model Penelitian", "35"),
        ("  3.4 Operasionalisasi Variabel", "37"),
        ("  3.5 Metode Analisis Data", "40"),
        ("      3.5.1 Justifikasi Komparatif Pemilihan Metode Analisis", "40"),
        ("  3.6 Diagram Alur Penelitian", "44"),
        ("  3.7 Jadwal Pelaksanaan Penelitian", "45"),
        ("BAB IV HASIL PENELITIAN DAN PEMBAHASAN", "47"),
        ("  4.1 Gambaran Umum Responden dan Statistik Deskriptif", "47"),
        ("      4.1.1 Alur Penyaringan Sampel", "47"),
        ("      4.1.2 Profil Demografi dan Karakteristik Transaksi Responden", "49"),
        ("      4.1.3 Statistik Deskriptif Butir Pernyataan dan Skor Komposit Variabel", "50"),
        ("  4.2 Hasil Uji Validitas Instrumen", "52"),
        ("      4.2.1 Uji Coba Terbatas (Pilot Test)", "52"),
        ("      4.2.2 Uji Validitas Sampel Penelitian Utama", "54"),
        ("  4.3 Hasil Uji Reliabilitas Instrumen", "55"),
        ("      4.3.1 Pemeriksaan Eksploratif Struktur Pengukuran, Tumpang-Tindih Butir, dan Common Method Bias", "55"),
        ("  4.4 Hasil Uji Asumsi Klasik", "58"),
        ("      4.4.1 Uji Normalitas Residual", "58"),
        ("      4.4.2 Uji Multikolinearitas", "58"),
        ("      4.4.3 Uji Heteroskedastisitas dan Linearitas", "59"),
        ("  4.5 Hasil Pengujian Hipotesis", "61"),
        ("      4.5.1 Estimasi Regresi Hirarkis MRA Dua Tahap", "61"),
        ("      4.5.2 Uji Kelayakan Model (Uji Statistik F) dan Koefisien Determinasi (R²)", "62"),
        ("      4.5.3 Uji Parsial (Uji Statistik t) dan Rekapitulasi Putusan Hipotesis", "62"),
        ("      4.5.4 Analisis Kemiringan Bersyarat (Simple Slopes)", "64"),
        ("      4.5.5 Uji Ketahanan Empiris (Robustness Check)", "66"),
        ("      4.5.6 Uji Sensitivitas Variabel Kontrol Terukur dan Diagnostik Ramsey RESET", "69"),
        ("  4.6 Pembahasan Hasil Penelitian", "70"),
        ("      4.6.1 Pengaruh Hedonic Motivation terhadap Impulsive Buying", "70"),
        ("      4.6.2 Pengaruh Desire for Completeness terhadap Impulsive Buying", "71"),
        ("      4.6.3 Pengaruh Speculative Motive terhadap Impulsive Buying", "72"),
        ("      4.6.4 Peran Moderasi Self-Control pada Hubungan Hedonic Motivation dan Impulsive Buying", "73"),
        ("      4.6.5 Peran Moderasi Self-Control pada Hubungan Desire for Completeness dan Impulsive Buying", "73"),
        ("      4.6.6 Peran Moderasi Self-Control pada Hubungan Speculative Motive dan Impulsive Buying", "74"),
        ("      4.6.7 Keterbatasan Metodologis Pengolahan Data", "75"),
        ("BAB V PENUTUP", "77"),
        ("  5.1 Kesimpulan", "77"),
        ("  5.2 Implikasi Penelitian", "78"),
        ("      5.2.1 Implikasi Teoretis", "78"),
        ("      5.2.2 Implikasi Manajerial dan Praktis", "79"),
        ("  5.3 Keterbatasan Penelitian", "79"),
        ("  5.4 Saran", "81"),
        ("DAFTAR PUSTAKA", "83"),
        ("LAMPIRAN", "89"),
        ("DAFTAR RIWAYAT HIDUP PENULIS", "100")
    ]

    toc_items = toc_items_nobab3 if skip_chapter3 else toc_items_full
    target_right = Cm(14.0)  # exact right margin (21.0 - 4.0 - 3.0 = 14.0 cm = 7938 dxa)

    for title_toc, page_toc in toc_items:
        if title_toc.startswith("      "):
            style_name = 'TOC 3'
            left_indent = Cm(1.2)
            f_size = Pt(10.5)
            f_bold = False
        elif title_toc.startswith("  "):
            style_name = 'TOC 2'
            left_indent = Cm(0.6)
            f_size = Pt(11)
            f_bold = False
        else:
            style_name = 'TOC 1'
            left_indent = Cm(0)
            f_size = Pt(11)
            f_bold = True

        p_toc = doc.add_paragraph(style=style_name)
        p_toc.paragraph_format.line_spacing = 1.15
        p_toc.paragraph_format.space_before = Pt(0)
        p_toc.paragraph_format.space_after = Pt(2)
        p_toc.paragraph_format.left_indent = left_indent
        p_toc.paragraph_format.first_line_indent = Cm(0)
        p_toc.paragraph_format.right_indent = Cm(0)
        _clear_latent_tab_stops(p_toc)
        _add_dot_tab_7938(p_toc)

        clean_title = title_toc.strip()
        r_t = p_toc.add_run(clean_title)
        make_run_pure_black(r_t, "Times New Roman", f_size, bold=f_bold)

        r_p = p_toc.add_run(f"\t{page_toc}")
        make_run_pure_black(r_p, "Times New Roman", f_size, bold=f_bold)

    # 8. Daftar Tabel
    add_frontmatter_heading(doc, "DAFTAR TABEL", page_break=True)

    lot_items_nobab3 = [
        ("Tabel 2.1", "Ringkasan Penelitian Sebelumnya", "16")
    ]
    lot_items_full = [
        ("Tabel 2.1", "Ringkasan Penelitian Sebelumnya", "20"),
        ("Tabel 3.1", "Skala Pengukuran Likert 5 Poin", "28"),
        ("Tabel 3.2", "Operasionalisasi Variabel Penelitian", "37"),
        ("Tabel 3.3", "Jadwal Pelaksanaan Kegiatan Penelitian (Juli–Desember 2026)", "45"),
        ("Tabel 4.1", "Rekapitulasi Alur Penyaringan dan Kecukupan Sampel Penelitian", "48"),
        ("Tabel 4.2", "Profil Demografi dan Karakteristik Transaksi Responden (N = 333)", "49"),
        ("Tabel 4.3", "Statistik Deskriptif Sebaran Jawaban per Butir Pernyataan (N = 333)", "51"),
        ("Tabel 4.4", "Statistik Deskriptif Variabel Penelitian (Skor Komposit, N = 333)", "52"),
        ("Tabel 4.5", "Hasil Uji Validitas Butir Uji Coba Terbatas (Pilot Test, N = 30)", "53"),
        ("Tabel 4.6", "Hasil Uji Validitas Butir Sampel Penelitian Utama (N = 333)", "54"),
        ("Tabel 4.7", "Hasil Uji Reliabilitas Konsistensi Internal (Cronbach's Alpha)", "55"),
        ("Tabel 4.8", "Korelasi Antar-Konstruk dan Rasio HTMT-like Eksploratif (N = 333)", "57"),
        ("Tabel 4.9", "Hasil Uji Normalitas Residual Model 2 (N = 333)", "58"),
        ("Tabel 4.10", "Hasil Uji Multikolinearitas (Tolerance dan VIF) Model 1 dan Model 2", "58"),
        ("Tabel 4.11", "Hasil Uji Heteroskedastisitas dan Uji Linearitas Model (N = 333)", "61"),
        ("Tabel 4.12", "Ringkasan Uji Kelayakan Model (Uji Statistik F) dan Koefisien Determinasi (N = 333)", "62"),
        ("Tabel 4.13", "Hasil Estimasi Koefisien MRA Dua Tahap dan Uji Parsial (OLS dan Robust HC3, N = 333)", "63"),
        ("Tabel 4.14", "Rekapitulasi Pengujian Hipotesis Penelitian (H1–H6, N = 333)", "64"),
        ("Tabel 4.15", "Analisis Kemiringan Bersyarat (Simple Slopes) pada Tiga Taraf Self-Control (N = 333)", "65"),
        ("Tabel 4.16", "Perbandingan Uji Ketahanan Empiris (Robustness Check) Empat Spesifikasi", "67"),
        ("Tabel 4.17", "Uji Ketahanan Model Kuadratik Beserta Interaksi Moderasi (HC3, N = 333 dan N = 303)", "67"),
        ("Tabel 4.18", "Uji Sensitivitas Sub-Sampel Konsisten S4–P4 (N = 303) vs. Sampel Utama (N = 333)", "68"),
        ("Tabel 4.19", "Uji Sensitivitas Model 2 MRA dengan Variabel Kontrol Terukur (N = 333, Robust HC3)", "70")
    ]
    lot_items = lot_items_nobab3 if skip_chapter3 else lot_items_full
    for tab_num, tab_title, tab_page in lot_items:
        p_lot = doc.add_paragraph(style='TOC 1')
        p_lot.paragraph_format.line_spacing = 1.15
        p_lot.paragraph_format.space_before = Pt(0)
        p_lot.paragraph_format.space_after = Pt(4)
        p_lot.paragraph_format.left_indent = Cm(0)
        p_lot.paragraph_format.first_line_indent = Cm(0)
        p_lot.paragraph_format.right_indent = Cm(0)
        _clear_latent_tab_stops(p_lot)
        _add_dot_tab_7938(p_lot)

        r_num = p_lot.add_run(f"{tab_num}.  ")
        make_run_pure_black(r_num, "Times New Roman", Pt(10.5), bold=True)

        r_title = p_lot.add_run(tab_title)
        make_run_pure_black(r_title, "Times New Roman", Pt(10.5), bold=False)

        r_page = p_lot.add_run(f"\t{tab_page}")
        make_run_pure_black(r_page, "Times New Roman", Pt(10.5), bold=False)

    # 9. Daftar Gambar
    add_frontmatter_heading(doc, "DAFTAR GAMBAR", page_break=True)

    lof_items_nobab3 = [
        ("Gambar 1.1", "Peringkat 10 Waralaba Media Berpendapatan Tertinggi di Dunia Sepanjang Masa", "2"),
        ("Gambar 1.2", "Pertumbuhan Kumulatif Produksi Kartu Pokémon TCG Global Tahun 2019–2024", "3"),
        ("Gambar 1.3", "Disparitas Harga Pasar Sekunder Kartu Pokémon Mentah (Ungraded) vs. Bersertifikasi PSA 10 Gem Mint Seri Shining Fates", "5"),
        ("Gambar 2.1", "Model Rerangka Konseptual Penelitian", "23")
    ]
    lof_items_full = [
        ("Gambar 1.1", "Peringkat 10 Waralaba Media dengan Estimasi Total Penjualan Tertinggi di Dunia Sepanjang Masa", "2"),
        ("Gambar 1.2", "Pertumbuhan Kumulatif Produksi Kartu Pokémon TCG Global Tahun 2019–2024", "3"),
        ("Gambar 1.3", "Disparitas Harga Pasar Sekunder Kartu Pokémon Mentah (Ungraded) vs. Bersertifikasi PSA 10 Gem Mint Seri Shining Fates", "5"),
        ("Gambar 2.1", "Model Rerangka Konseptual Penelitian", "27"),
        ("Gambar 3.1", "Diagram Alur Pelaksanaan Penelitian", "44"),
        ("Gambar 4.1", "Analisis Kemiringan Bersyarat (Simple Slopes) Moderasi Self-Control (N = 333)", "65")
    ]
    lof_items = lof_items_nobab3 if skip_chapter3 else lof_items_full
    for fig_num, fig_title, fig_page in lof_items:
        p_lof = doc.add_paragraph(style='TOC 1')
        p_lof.paragraph_format.line_spacing = 1.15
        p_lof.paragraph_format.space_before = Pt(0)
        p_lof.paragraph_format.space_after = Pt(4)
        p_lof.paragraph_format.left_indent = Cm(0)
        p_lof.paragraph_format.first_line_indent = Cm(0)
        p_lof.paragraph_format.right_indent = Cm(0)
        _clear_latent_tab_stops(p_lof)
        _add_dot_tab_7938(p_lof)

        r_num = p_lof.add_run(f"{fig_num}.  ")
        make_run_pure_black(r_num, "Times New Roman", Pt(10.5), bold=True)

        r_title = p_lof.add_run(fig_title)
        make_run_pure_black(r_title, "Times New Roman", Pt(10.5), bold=False)

        r_page = p_lof.add_run(f"\t{fig_page}")
        make_run_pure_black(r_page, "Times New Roman", Pt(10.5), bold=False)

    # 10. Daftar Persamaan (Pedoman FEB UKRIDA 2023 §2.1.m)
    add_frontmatter_heading(doc, "DAFTAR PERSAMAAN", page_break=True)
    loe_items = [
        ("Persamaan (3.1)", "Ambang ukuran sampel keseluruhan menurut Green (1991)", "33"),
        ("Persamaan (3.2)", "Ambang ukuran sampel prediktor individual menurut Green (1991)", "33"),
        ("Persamaan (3.3)", "Model 1 aditif baseline terpusat (mean-centered)", "36"),
        ("Persamaan (3.4)", "Model 2 interaksi penuh MRA terpusat (mean-centered)", "36"),
        ("Persamaan (4.1)", "Estimasi empiris Model 1 aditif (N = 333)", "61"),
        ("Persamaan (4.2)", "Estimasi empiris Model 2 interaksi penuh MRA (N = 333)", "61"),
    ]
    for eq_num_lbl, eq_title, eq_page in loe_items:
        p_loe = doc.add_paragraph(style='TOC 1')
        p_loe.paragraph_format.line_spacing = 1.15
        p_loe.paragraph_format.space_before = Pt(0)
        p_loe.paragraph_format.space_after = Pt(4)
        p_loe.paragraph_format.left_indent = Cm(0)
        p_loe.paragraph_format.first_line_indent = Cm(0)
        p_loe.paragraph_format.right_indent = Cm(0)
        _clear_latent_tab_stops(p_loe)
        _add_dot_tab_7938(p_loe)
        make_run_pure_black(p_loe.add_run(f"{eq_num_lbl}.  "), "Times New Roman", Pt(10.5), bold=True)
        make_run_pure_black(p_loe.add_run(eq_title), "Times New Roman", Pt(10.5), bold=False)
        make_run_pure_black(p_loe.add_run(f"\t{eq_page}"), "Times New Roman", Pt(10.5), bold=False)

    # ------------------------------------------------------------------------
    # SECTION 3: BAGIAN INTI / MAIN TEXT (BAB 1 s.d. BAB 3 & DAFTAR PUSTAKA)
    # Arabic Numerals (1, 2, 3...)
    # ------------------------------------------------------------------------
    sec_main = doc.add_section(WD_SECTION.NEW_PAGE)
    sec_main.different_first_page_header_footer = False
    sec_main.page_width = Cm(21.0)
    sec_main.page_height = Cm(29.7)
    sec_main.top_margin = Cm(3.0)
    sec_main.bottom_margin = Cm(3.0)
    sec_main.left_margin = Cm(4.0)
    sec_main.right_margin = Cm(3.0)
    sec_main.header.is_linked_to_previous = False
    sec_main.footer.is_linked_to_previous = False
    add_page_number_to_footer(sec_main, is_roman=False, start_num=1)

    print("[*] Ingesting body text from validated Markdown reference...")
    md_file = base_dir / "PROPOSAL_SKRIPSI_POKEMON_TCG.md"
    with open(md_file, "r", encoding="utf-8") as f:
        md_text = f.read()

    # Split markdown into BAB I/1..V/5, DAFTAR PUSTAKA, LAMPIRAN, and DAFTAR RIWAYAT HIDUP PENULIS
    parts = re.split(r'\n#+\s+(BAB\s+(?:\d+|[IVXLCDM]+).*?|DAFTAR PUSTAKA.*?|LAMPIRAN.*?|DAFTAR RIWAYAT HIDUP.*?)\n', md_text)
    
    has_inserted_fig11 = False
    has_inserted_fig12 = False
    has_inserted_fig13 = False
    has_inserted_fig21 = False
    has_inserted_fig31 = False
    has_inserted_fig41 = False

    # Process each section
    ref_bookmarks = {}
    for idx in range(1, len(parts), 2):
        sec_header = parts[idx].strip()
        sec_content = parts[idx+1] if idx+1 < len(parts) else ""

        # Skip Bab 3 entirely when requested
        if skip_chapter3 and sec_header.startswith("BAB") and any(x in ("3", "III") for x in sec_header.split()[1:2]):
            print(f"    -> SKIPPING (no-chapter3 mode): {sec_header}")
            continue

        print(f"    -> Building: {sec_header}")
        if sec_header.startswith("BAB"):
            add_heading_1(doc, sec_header, page_break=False if idx == 1 else True)
        elif "LAMPIRAN" in sec_header:
            add_heading_1(doc, "LAMPIRAN", page_break=True)
        elif "DAFTAR RIWAYAT HIDUP" in sec_header:
            add_heading_1(doc, "DAFTAR RIWAYAT HIDUP PENULIS", page_break=True)
        elif "DAFTAR PUSTAKA" in sec_header:
            add_heading_1(doc, "DAFTAR PUSTAKA", page_break=True)
            dp_paras = build_daftar_pustaka(doc, sec_content) or []
            bbl_keys = _parse_bbl_keys(base_dir / "Proposal_Arthur_PokemonTCG.bbl")
            if bbl_keys and len(dp_paras) == len(bbl_keys):
                for _p, _k in zip(dp_paras, bbl_keys):
                    _CITE_BM_SEQ[0] += 1
                    _add_bookmark(_p, 'Ref_' + re.sub(r'\W', '_', _k), _CITE_BM_SEQ[0])
                print('[*] DP bookmark: %d entri.' % len(dp_paras))
            else:
                print('[WARN] DP %d vs bbl %d — bookmark dilewati (anti salah-taut).'
                      % (len(dp_paras), len(bbl_keys)))
            ref_bookmarks = {k: 'Ref_' + re.sub(r'\W', '_', k) for k in bbl_keys} \
                if bbl_keys and len(dp_paras) == len(bbl_keys) else {}
            continue

        # Parse subsections, paragraphs, lists, tables, and images
        lines = sec_content.split('\n')
        line_idx = 0
        while line_idx < len(lines):
            line = lines[line_idx].rstrip()
            line_str = line.strip()

            if not line_str:
                line_idx += 1
                continue

            # Skip markdown dividers (---)
            if line_str == '---' or line_str == '***':
                line_idx += 1
                continue

            # Skip code blocks (``` ... ```)
            if line_str.startswith('```'):
                line_idx += 1
                while line_idx < len(lines) and not lines[line_idx].strip().startswith('```'):
                    line_idx += 1
                if line_idx < len(lines):
                    line_idx += 1 # skip closing ```
                continue

            # Heading 2 (## 1.1 ...)
            if line_str.startswith('## '):
                title_h2 = line_str[3:].strip()
                add_heading_2(doc, title_h2)
                line_idx += 1
                continue

            # Heading 3 (### 1.2.1 ...)
            if line_str.startswith('### '):
                title_h3 = line_str[4:].strip()
                add_heading_3(doc, title_h3)
                line_idx += 1
                continue

            # LaTeX Figure block handling (Gambar 1.1, 1.2, 1.3, 2.1, 3.1)
            if r'\begin{figure}' in line_str:
                fig_lines = [lines[line_idx]]
                while line_idx + 1 < len(lines) and r'\end{figure}' not in lines[line_idx]:
                    line_idx += 1
                    fig_lines.append(lines[line_idx])
                if line_idx < len(lines) and r'\end{figure}' in lines[line_idx]:
                    line_idx += 1
                fig_text = '\n'.join(fig_lines)

                # 1. Gambar 1.1 (Media Franchise Ranking)
                if ("gambar1_1" in fig_text or "media_franchise" in fig_text) and not has_inserted_fig11:
                    has_inserted_fig11 = True
                    if img_fig11.exists():
                        p_img = doc.add_paragraph()
                        p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
                        p_img.paragraph_format.space_before = Pt(12)
                        p_img.paragraph_format.space_after = Pt(4)
                        p_img.paragraph_format.first_line_indent = Cm(0)
                        p_img.paragraph_format.keep_with_next = True
                        p_img.paragraph_format.keep_together = True
                        p_img.add_run().add_picture(str(img_fig11), width=Cm(12.5))

                        p_cap = doc.add_paragraph()
                        p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
                        p_cap.paragraph_format.space_before = Pt(2)
                        p_cap.paragraph_format.space_after = Pt(2)
                        p_cap.paragraph_format.first_line_indent = Cm(0)
                        p_cap.paragraph_format.keep_with_next = True
                        p_cap.paragraph_format.keep_together = True
                        p_cap.add_run("Gambar 1.1. Peringkat 10 Waralaba Media dengan Estimasi Total Penjualan Tertinggi di Dunia Sepanjang Masa").font.bold = True

                        p_src = doc.add_paragraph()
                        p_src.alignment = WD_ALIGN_PARAGRAPH.CENTER
                        p_src.paragraph_format.space_before = Pt(0)
                        p_src.paragraph_format.space_after = Pt(12)
                        p_src.paragraph_format.first_line_indent = Cm(0)
                        r_s = p_src.add_run("Sumber: Buchholz / Statista Chart 24277 (terbit 24 Februari 2021; diakses 18 September 2026) dan estimasi total penjualan sepanjang masa korporat.")
                        r_s.font.size = Pt(10)
                        r_s.font.italic = True

                # 2. Gambar 1.2 (Pokemon Card Production Growth)
                elif ("gambar1_2" in fig_text or "pokemon_card_growth" in fig_text or "production_growth" in fig_text) and not has_inserted_fig12:
                    has_inserted_fig12 = True
                    if img_fig12.exists():
                        p_img = doc.add_paragraph()
                        p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
                        p_img.paragraph_format.space_before = Pt(12)
                        p_img.paragraph_format.space_after = Pt(4)
                        p_img.paragraph_format.first_line_indent = Cm(0)
                        p_img.paragraph_format.keep_with_next = True
                        p_img.paragraph_format.keep_together = True
                        p_img.add_run().add_picture(str(img_fig12), width=Cm(12.5))

                        p_cap = doc.add_paragraph()
                        p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
                        p_cap.paragraph_format.space_before = Pt(2)
                        p_cap.paragraph_format.space_after = Pt(2)
                        p_cap.paragraph_format.first_line_indent = Cm(0)
                        p_cap.paragraph_format.keep_with_next = True
                        p_cap.paragraph_format.keep_together = True
                        p_cap.add_run("Gambar 1.2. Pertumbuhan Kumulatif Produksi Kartu Pokémon TCG Global Tahun 2019–2024").font.bold = True

                        p_src = doc.add_paragraph()
                        p_src.alignment = WD_ALIGN_PARAGRAPH.CENTER
                        p_src.paragraph_format.space_before = Pt(0)
                        p_src.paragraph_format.space_after = Pt(12)
                        p_src.paragraph_format.first_line_indent = Cm(0)
                        r_s = p_src.add_run("Sumber: The Pokémon Company Corporate Business Data (2024).")
                        r_s.font.size = Pt(10)
                        r_s.font.italic = True

                # 3. Gambar 1.3 (PriceCharting PSA Grading Price Disparity)
                elif ("gambar1_3" in fig_text or "psa_grading_disparity" in fig_text or "pricecharting_disparity" in fig_text or "pricecharting" in fig_text or "psa_grading" in fig_text) and not has_inserted_fig13:
                    has_inserted_fig13 = True
                    if img_fig13.exists():
                        p_img = doc.add_paragraph()
                        p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
                        p_img.paragraph_format.space_before = Pt(12)
                        p_img.paragraph_format.space_after = Pt(4)
                        p_img.paragraph_format.first_line_indent = Cm(0)
                        p_img.paragraph_format.keep_with_next = True
                        p_img.paragraph_format.keep_together = True
                        p_img.add_run().add_picture(str(img_fig13), width=Cm(12.5))

                        p_cap = doc.add_paragraph()
                        p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
                        p_cap.paragraph_format.space_before = Pt(2)
                        p_cap.paragraph_format.space_after = Pt(2)
                        p_cap.paragraph_format.first_line_indent = Cm(0)
                        p_cap.paragraph_format.keep_with_next = True
                        p_cap.paragraph_format.keep_together = True
                        parse_markdown_runs(
                            p_cap,
                            "Gambar 1.3. Disparitas Harga Pasar Sekunder Kartu Pokémon Mentah (*Ungraded*) vs. Bersertifikasi *PSA 10 Gem Mint* Seri *Shining Fates*",
                            base_size=Pt(12),
                            base_bold=True,
                        )

                        p_src = doc.add_paragraph()
                        p_src.alignment = WD_ALIGN_PARAGRAPH.CENTER
                        p_src.paragraph_format.space_before = Pt(0)
                        p_src.paragraph_format.space_after = Pt(12)
                        p_src.paragraph_format.first_line_indent = Cm(0)
                        p_src.paragraph_format.keep_with_next = False
                        r_s = p_src.add_run("Sumber: PriceCharting (2026; snapshot edisi Inggris per 18 September 2026 dalam US$, N = 5 kartu contoh). Ungraded = kartu mentah; PSA 10 = bersertifikasi Gem Mint menurut skala PSA; data bersifat ilustratif dan volatil.")
                        make_run_pure_black(r_s, "Times New Roman", Pt(10), italic=True)

                # 4. Gambar 2.1 (Kerangka Pemikiran)
                elif ("rerangka" in fig_text or "Model Rerangka" in fig_text) and not has_inserted_fig21:
                    has_inserted_fig21 = True
                    if img_rerangka.exists():
                        p_img = doc.add_paragraph()
                        p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
                        p_img.paragraph_format.space_before = Pt(12)
                        p_img.paragraph_format.space_after = Pt(4)
                        p_img.paragraph_format.first_line_indent = Cm(0)
                        p_img.paragraph_format.keep_with_next = True
                        p_img.paragraph_format.keep_together = True
                        p_img.add_run().add_picture(str(img_rerangka), width=Cm(13.0))

                        p_cap = doc.add_paragraph()
                        p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
                        p_cap.paragraph_format.space_before = Pt(2)
                        p_cap.paragraph_format.space_after = Pt(2)
                        p_cap.paragraph_format.first_line_indent = Cm(0)
                        p_cap.paragraph_format.keep_with_next = True
                        p_cap.paragraph_format.keep_together = True
                        p_cap.add_run("Gambar 2.1. Model Rerangka Konseptual Penelitian").font.bold = True

                        p_src = doc.add_paragraph()
                        p_src.alignment = WD_ALIGN_PARAGRAPH.CENTER
                        p_src.paragraph_format.space_before = Pt(0)
                        p_src.paragraph_format.space_after = Pt(12)
                        p_src.paragraph_format.first_line_indent = Cm(0)
                        r_s = p_src.add_run("Keterangan: Garis lurus menunjukkan keterkaitan langsung yang dihipotesiskan (H1, H2, H3); garis putus-putus menunjukkan peran moderasi kontrol diri yang diuji dua sisi (H4, H5, H6).")
                        r_s.font.size = Pt(10)
                        r_s.font.italic = True

                # 5. Gambar 3.1 (Diagram Alur Pelaksanaan Penelitian)
                elif ("alur_penelitian" in fig_text or "Diagram Alur" in fig_text or "tikzpicture" in fig_text) and not has_inserted_fig31:
                    has_inserted_fig31 = True
                    if img_alur.exists():
                        p_img = doc.add_paragraph()
                        p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
                        p_img.paragraph_format.space_before = Pt(12)
                        p_img.paragraph_format.space_after = Pt(4)
                        p_img.paragraph_format.first_line_indent = Cm(0)
                        p_img.paragraph_format.keep_with_next = True
                        p_img.paragraph_format.keep_together = True
                        p_img.add_run().add_picture(str(img_alur), width=Cm(11.5))

                        p_cap = doc.add_paragraph()
                        p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
                        p_cap.paragraph_format.space_before = Pt(2)
                        p_cap.paragraph_format.space_after = Pt(2)
                        p_cap.paragraph_format.first_line_indent = Cm(0)
                        p_cap.paragraph_format.keep_with_next = True
                        p_cap.paragraph_format.keep_together = True
                        p_cap.add_run("Gambar 3.1. Diagram Alur Pelaksanaan Penelitian").font.bold = True

                        p_src = doc.add_paragraph()
                        p_src.alignment = WD_ALIGN_PARAGRAPH.CENTER
                        p_src.paragraph_format.space_before = Pt(0)
                        p_src.paragraph_format.space_after = Pt(12)
                        p_src.paragraph_format.first_line_indent = Cm(0)
                        p_src.paragraph_format.keep_with_next = False
                        r_s = p_src.add_run("Sumber: Dikembangkan oleh penulis untuk tahapan operasional penelitian, 2026.")
                        make_run_pure_black(r_s, "Times New Roman", Pt(10), italic=True)

                # 6. Gambar 4.1 (Simple Slopes Moderasi Self-Control)
                elif ("gambar4_1" in fig_text or "simple_slopes" in fig_text) and not has_inserted_fig41:
                    has_inserted_fig41 = True
                    if img_fig41.exists():
                        p_img = doc.add_paragraph()
                        p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
                        p_img.paragraph_format.space_before = Pt(12)
                        p_img.paragraph_format.space_after = Pt(4)
                        p_img.paragraph_format.first_line_indent = Cm(0)
                        p_img.paragraph_format.keep_with_next = True
                        p_img.paragraph_format.keep_together = True
                        p_img.add_run().add_picture(str(img_fig41), width=Cm(13.5))

                        p_cap = doc.add_paragraph()
                        p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
                        p_cap.paragraph_format.space_before = Pt(2)
                        p_cap.paragraph_format.space_after = Pt(2)
                        p_cap.paragraph_format.first_line_indent = Cm(0)
                        p_cap.paragraph_format.keep_with_next = True
                        p_cap.paragraph_format.keep_together = True
                        parse_markdown_runs(
                            p_cap,
                            "Gambar 4.1. Analisis Kemiringan Bersyarat (*Simple Slopes*) Moderasi *Self-Control* (*N* = 333)",
                            base_size=Pt(12),
                            base_bold=True,
                        )

                        p_src = doc.add_paragraph()
                        p_src.alignment = WD_ALIGN_PARAGRAPH.CENTER
                        p_src.paragraph_format.space_before = Pt(0)
                        p_src.paragraph_format.space_after = Pt(12)
                        p_src.paragraph_format.first_line_indent = Cm(0)
                        p_src.paragraph_format.keep_with_next = False
                        r_s = p_src.add_run("Sumber: Data primer diolah peneliti (2026).")
                        make_run_pure_black(r_s, "Times New Roman", Pt(10), italic=True)
                continue

            # LaTeX Table block handling ONLY for deprecated Tabel 1.1 (narrowed so Bab IV longtables are never dropped)
            if (r'\begin{longtable}' in line_str or (line_str.startswith(r'\begingroup') and line_idx + 4 < len(lines) and any(r'\begin{longtable}' in lines[j] for j in range(line_idx, min(line_idx+5, len(lines)))))) and any(
                ('tab:research_gap' in lines[j] or 'Matriks Kesenjangan' in lines[j])
                for j in range(line_idx, min(line_idx + 12, len(lines)))
            ):
                while line_idx < len(lines):
                    curr = lines[line_idx].strip()
                    line_idx += 1
                    if r'\endgroup' in curr:
                        break
                    if r'\end{longtable}' in curr:
                        if line_idx < len(lines) and (r'\begin{flushleft}' in lines[line_idx] or r'\footnotesize' in lines[line_idx]):
                            while line_idx < len(lines) and r'\endgroup' not in lines[line_idx]:
                                line_idx += 1
                            if line_idx < len(lines):
                                line_idx += 1
                        break
                # Omitted: Tabel 1.1 is deprecated
                continue

            # LaTeX Table block handling ONLY for Tabel 3.3 (Jadwal Kegiatan)
            if r'\begin{table}' in line_str and any(
                ('tab:jadwal_penelitian' in lines[j] or 'Jadwal Pelaksanaan Kegiatan Penelitian' in lines[j])
                for j in range(line_idx, min(line_idx + 10, len(lines)))
            ):
                while line_idx < len(lines) and r'\end{table}' not in lines[line_idx]:
                    line_idx += 1
                if line_idx < len(lines):
                    line_idx += 1

                # Insert Tabel 3.3
                build_tabel_jadwal(doc)
                continue

            # Image detection for Gambar 1.1 (Media Franchise Ranking)
            if (line_str.startswith('**Gambar 1.1') or line_str.startswith('Gambar 1.1') or 'gambar1_1_media_franchise_ranking' in line_str) and not has_inserted_fig11:
                has_inserted_fig11 = True
                if img_fig11.exists():
                    p_img = doc.add_paragraph()
                    p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
                    p_img.paragraph_format.space_before = Pt(12)
                    p_img.paragraph_format.space_after = Pt(4)
                    p_img.paragraph_format.first_line_indent = Cm(0)
                    p_img.paragraph_format.keep_with_next = True
                    p_img.paragraph_format.keep_together = True
                    p_img.add_run().add_picture(str(img_fig11), width=Cm(12.5))

                    p_cap = doc.add_paragraph()
                    p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
                    p_cap.paragraph_format.space_before = Pt(2)
                    p_cap.paragraph_format.space_after = Pt(2)
                    p_cap.paragraph_format.first_line_indent = Cm(0)
                    p_cap.paragraph_format.keep_with_next = True
                    p_cap.paragraph_format.keep_together = True
                    p_cap.add_run("Gambar 1.1. Peringkat 10 Waralaba Media dengan Estimasi Total Penjualan Tertinggi di Dunia Sepanjang Masa").font.bold = True

                    p_src = doc.add_paragraph()
                    p_src.alignment = WD_ALIGN_PARAGRAPH.CENTER
                    p_src.paragraph_format.space_before = Pt(0)
                    p_src.paragraph_format.space_after = Pt(12)
                    p_src.paragraph_format.first_line_indent = Cm(0)
                    r_s = p_src.add_run("Sumber: Buchholz / Statista Chart 24277 (terbit 24 Februari 2021; diakses 18 September 2026) dan estimasi total penjualan sepanjang masa korporat.")
                    r_s.font.size = Pt(10)
                    r_s.font.italic = True
                line_idx += 1
                while line_idx < len(lines):
                    nxt = lines[line_idx].strip()
                    if nxt.startswith('*Sumber') or nxt.startswith('Sumber') or nxt.startswith('**Gambar 1.1') or not nxt or nxt.startswith('</div>') or nxt.startswith('<div'):
                        line_idx += 1
                    else:
                        break
                continue

            # Image detection for Gambar 1.2 (Pokemon Card Production Growth)
            if (line_str.startswith('**Gambar 1.2') or line_str.startswith('Gambar 1.2') or 'gambar1_2_pokemon_tcg_production_growth' in line_str) and not has_inserted_fig12:
                has_inserted_fig12 = True
                if img_fig12.exists():
                    p_img = doc.add_paragraph()
                    p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
                    p_img.paragraph_format.space_before = Pt(12)
                    p_img.paragraph_format.space_after = Pt(4)
                    p_img.paragraph_format.first_line_indent = Cm(0)
                    p_img.paragraph_format.keep_with_next = True
                    p_img.paragraph_format.keep_together = True
                    p_img.add_run().add_picture(str(img_fig12), width=Cm(12.5))

                    p_cap = doc.add_paragraph()
                    p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
                    p_cap.paragraph_format.space_before = Pt(2)
                    p_cap.paragraph_format.space_after = Pt(2)
                    p_cap.paragraph_format.first_line_indent = Cm(0)
                    p_cap.paragraph_format.keep_with_next = True
                    p_cap.paragraph_format.keep_together = True
                    p_cap.add_run("Gambar 1.2. Pertumbuhan Kumulatif Produksi Kartu Pokémon TCG Global Tahun 2019–2024").font.bold = True

                    p_src = doc.add_paragraph()
                    p_src.alignment = WD_ALIGN_PARAGRAPH.CENTER
                    p_src.paragraph_format.space_before = Pt(0)
                    p_src.paragraph_format.space_after = Pt(12)
                    p_src.paragraph_format.first_line_indent = Cm(0)
                    r_s = p_src.add_run("Sumber: The Pokémon Company Corporate Business Data, 2024.")
                    r_s.font.size = Pt(10)
                    r_s.font.italic = True
                line_idx += 1
                while line_idx < len(lines):
                    nxt = lines[line_idx].strip()
                    if nxt.startswith('*Sumber') or nxt.startswith('Sumber') or nxt.startswith('**Gambar 1.2') or not nxt or nxt.startswith('</div>') or nxt.startswith('<div'):
                        line_idx += 1
                    else:
                        break
                continue

            # Image detection for Gambar 1.3 (PriceCharting PSA Grading Price Disparity)
            if (line_str.startswith('![Gambar 1.3') or line_str.startswith('**Gambar 1.3') or line_str.startswith('Gambar 1.3') or 'gambar1_3_psa_grading_price_disparity' in line_str) and not has_inserted_fig13:
                has_inserted_fig13 = True
                if img_fig13.exists():
                    p_img = doc.add_paragraph()
                    p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
                    p_img.paragraph_format.space_before = Pt(12)
                    p_img.paragraph_format.space_after = Pt(4)
                    p_img.paragraph_format.first_line_indent = Cm(0)
                    p_img.paragraph_format.keep_with_next = True
                    p_img.paragraph_format.keep_together = True
                    p_img.add_run().add_picture(str(img_fig13), width=Cm(12.5))

                    p_cap = doc.add_paragraph()
                    p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
                    p_cap.paragraph_format.space_before = Pt(2)
                    p_cap.paragraph_format.space_after = Pt(2)
                    p_cap.paragraph_format.first_line_indent = Cm(0)
                    p_cap.paragraph_format.keep_with_next = True
                    p_cap.paragraph_format.keep_together = True
                    parse_markdown_runs(
                        p_cap,
                        "Gambar 1.3. Disparitas Harga Pasar Sekunder Kartu Pokémon Mentah (*Ungraded*) vs. Bersertifikasi *PSA 10 Gem Mint* Seri *Shining Fates*",
                        base_size=Pt(12),
                        base_bold=True,
                    )

                    p_src = doc.add_paragraph()
                    p_src.alignment = WD_ALIGN_PARAGRAPH.CENTER
                    p_src.paragraph_format.space_before = Pt(0)
                    p_src.paragraph_format.space_after = Pt(12)
                    p_src.paragraph_format.first_line_indent = Cm(0)
                    p_src.paragraph_format.keep_with_next = False
                    r_s = p_src.add_run("Sumber: PriceCharting (2026; snapshot edisi Inggris per 18 September 2026 dalam US$, N = 5 kartu contoh). Ungraded = kartu mentah; PSA 10 = bersertifikasi Gem Mint menurut skala PSA; data bersifat ilustratif dan volatil.")
                    make_run_pure_black(r_s, "Times New Roman", Pt(10), italic=True)
                line_idx += 1
                while line_idx < len(lines):
                    nxt = lines[line_idx].strip()
                    if nxt.startswith('*Sumber') or nxt.startswith('Sumber') or nxt.startswith('**Gambar 1.3') or not nxt or nxt.startswith('</div>') or nxt.startswith('<div'):
                        line_idx += 1
                    else:
                        break
                continue

            # Image detection for Gambar 2.1 (Kerangka Pemikiran)
            if ("Model Rerangka Konseptual" in line_str or line_str.startswith("**Gambar 2.1") or line_str.startswith("Gambar 2.1")) and not has_inserted_fig21:
                has_inserted_fig21 = True
                if img_rerangka.exists():
                    p_img = doc.add_paragraph()
                    p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
                    p_img.paragraph_format.space_before = Pt(12)
                    p_img.paragraph_format.space_after = Pt(4)
                    p_img.paragraph_format.first_line_indent = Cm(0)
                    p_img.paragraph_format.keep_with_next = True
                    p_img.paragraph_format.keep_together = True
                    p_img.add_run().add_picture(str(img_rerangka), width=Cm(13.0))

                    p_cap = doc.add_paragraph()
                    p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
                    p_cap.paragraph_format.space_before = Pt(2)
                    p_cap.paragraph_format.space_after = Pt(2)
                    p_cap.paragraph_format.first_line_indent = Cm(0)
                    p_cap.paragraph_format.keep_with_next = True
                    p_cap.paragraph_format.keep_together = True
                    p_cap.add_run("Gambar 2.1. Model Rerangka Konseptual Penelitian").font.bold = True

                    p_src = doc.add_paragraph()
                    p_src.alignment = WD_ALIGN_PARAGRAPH.CENTER
                    p_src.paragraph_format.space_before = Pt(0)
                    p_src.paragraph_format.space_after = Pt(12)
                    p_src.paragraph_format.first_line_indent = Cm(0)
                    r_s = p_src.add_run("Keterangan: Garis lurus menunjukkan keterkaitan langsung yang dihipotesiskan (H1, H2, H3); garis putus-putus menunjukkan peran moderasi kontrol diri yang diuji dua sisi (H4, H5, H6).")
                    r_s.font.size = Pt(10)
                    r_s.font.italic = True

                # Skip any redundant caption or notes following in markdown
                line_idx += 1
                while line_idx < len(lines):
                    nxt = lines[line_idx].strip()
                    if nxt.startswith('*Keterangan') or nxt.startswith('Keterangan') or nxt.startswith('**Gambar 2.1') or nxt.startswith('Gambar 2.1') or nxt.startswith('---') or not nxt:
                        line_idx += 1
                    else:
                        break
                continue

            # Image detection for Gambar 3.1 (Diagram Alur Pelaksanaan Penelitian)
            if (line_str.startswith('![Gambar 3.1') or line_str.startswith('**Gambar 3.1') or line_str.startswith('Gambar 3.1') or 'diagram_alur_penelitian' in line_str) and not has_inserted_fig31:
                has_inserted_fig31 = True
                if img_alur.exists():
                    p_img = doc.add_paragraph()
                    p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
                    p_img.paragraph_format.space_before = Pt(12)
                    p_img.paragraph_format.space_after = Pt(4)
                    p_img.paragraph_format.first_line_indent = Cm(0)
                    p_img.paragraph_format.keep_with_next = True
                    p_img.paragraph_format.keep_together = True
                    p_img.add_run().add_picture(str(img_alur), width=Cm(11.5))

                    p_cap = doc.add_paragraph()
                    p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
                    p_cap.paragraph_format.space_before = Pt(2)
                    p_cap.paragraph_format.space_after = Pt(2)
                    p_cap.paragraph_format.first_line_indent = Cm(0)
                    p_cap.paragraph_format.keep_with_next = True
                    p_cap.paragraph_format.keep_together = True
                    r_c31 = p_cap.add_run("Gambar 3.1. Diagram Alur Pelaksanaan Penelitian")
                    make_run_pure_black(r_c31, "Times New Roman", Pt(12), bold=True)

                    p_src = doc.add_paragraph()
                    p_src.alignment = WD_ALIGN_PARAGRAPH.CENTER
                    p_src.paragraph_format.space_before = Pt(0)
                    p_src.paragraph_format.space_after = Pt(12)
                    p_src.paragraph_format.first_line_indent = Cm(0)
                    p_src.paragraph_format.keep_with_next = False
                    r_s = p_src.add_run("Sumber: Dikembangkan oleh penulis untuk tahapan operasional penelitian, 2026.")
                    make_run_pure_black(r_s, "Times New Roman", Pt(10), italic=True)

                line_idx += 1
                while line_idx < len(lines):
                    nxt = lines[line_idx].strip()
                    if nxt.startswith('*Sumber') or nxt.startswith('Sumber') or nxt.startswith('**Gambar 3.1') or nxt.startswith('Gambar 3.1') or not nxt:
                        line_idx += 1
                    else:
                        break
                continue

            # Image detection for Gambar 4.1 (Simple Slopes Moderasi Self-Control)
            if (line_str.startswith('![Gambar 4.1') or line_str.startswith('**Gambar 4.1') or line_str.startswith('Gambar 4.1') or 'gambar4_1_simple_slopes' in line_str) and not has_inserted_fig41:
                has_inserted_fig41 = True
                if img_fig41.exists():
                    p_img = doc.add_paragraph()
                    p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
                    p_img.paragraph_format.space_before = Pt(12)
                    p_img.paragraph_format.space_after = Pt(4)
                    p_img.paragraph_format.first_line_indent = Cm(0)
                    p_img.paragraph_format.keep_with_next = True
                    p_img.paragraph_format.keep_together = True
                    p_img.add_run().add_picture(str(img_fig41), width=Cm(13.5))

                    p_cap = doc.add_paragraph()
                    p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
                    p_cap.paragraph_format.space_before = Pt(2)
                    p_cap.paragraph_format.space_after = Pt(2)
                    p_cap.paragraph_format.first_line_indent = Cm(0)
                    p_cap.paragraph_format.keep_with_next = True
                    p_cap.paragraph_format.keep_together = True
                    parse_markdown_runs(
                        p_cap,
                        "Gambar 4.1. Analisis Kemiringan Bersyarat (*Simple Slopes*) Moderasi *Self-Control* (*N* = 333)",
                        base_size=Pt(12),
                        base_bold=True,
                    )

                    p_src = doc.add_paragraph()
                    p_src.alignment = WD_ALIGN_PARAGRAPH.CENTER
                    p_src.paragraph_format.space_before = Pt(0)
                    p_src.paragraph_format.space_after = Pt(12)
                    p_src.paragraph_format.first_line_indent = Cm(0)
                    p_src.paragraph_format.keep_with_next = False
                    r_s = p_src.add_run("Sumber: Data primer diolah peneliti (2026).")
                    make_run_pure_black(r_s, "Times New Roman", Pt(10), italic=True)

                line_idx += 1
                while line_idx < len(lines):
                    nxt = lines[line_idx].strip()
                    if nxt.startswith('*Sumber') or nxt.startswith('Sumber') or nxt.startswith('**Gambar 4.1') or nxt.startswith('Gambar 4.1') or not nxt:
                        line_idx += 1
                    else:
                        break
                continue

            # Table Detection in Markdown (| col1 | col2 |)
            if line_str.startswith('|') and '|' in line_str[1:]:
                # Gather full table lines
                table_lines = []
                while line_idx < len(lines) and lines[line_idx].strip().startswith('|'):
                    table_lines.append(lines[line_idx].strip())
                    line_idx += 1
                peek = line_idx
                while peek < len(lines) and not lines[peek].strip():
                    peek += 1
                has_src = peek < len(lines) and (lines[peek].strip().startswith('*Sumber') or lines[peek].strip().startswith('Sumber') or lines[peek].strip().startswith('*Keterangan') or lines[peek].strip().startswith('*Catatan') or lines[peek].strip().startswith('Catatan:'))
                build_apa7_table(doc, table_lines, has_source_following=has_src)
                continue

            # Table / Figure Source Note Detection (*Sumber: ...*, *Keterangan: ...*, *Catatan: ...*)
            if line_str.startswith('*Sumber:') or line_str.startswith('Sumber:') or line_str.startswith('*Keterangan:') or line_str.startswith('*Catatan:') or line_str.startswith('Catatan:'):
                p_src = doc.add_paragraph()
                p_src.alignment = WD_ALIGN_PARAGRAPH.LEFT
                p_src.paragraph_format.space_before = Pt(2)
                p_src.paragraph_format.space_after = Pt(12)
                p_src.paragraph_format.line_spacing = 1.15
                p_src.paragraph_format.first_line_indent = Cm(0)
                p_src.paragraph_format.keep_with_next = False
                src_raw = line_str
                src_italic = False
                if src_raw.startswith('*') and src_raw.endswith('*') and not src_raw.startswith('**'):
                    src_raw = src_raw[1:-1]
                    src_italic = True
                clean_src = clean_academic_text(src_raw)
                parse_markdown_runs(p_src, clean_src, base_size=Pt(10), base_italic=src_italic)
                line_idx += 1
                continue

            # Equations ($$...$$ or multi-line $$)
            if line_str.startswith('$$'):
                if line_str.endswith('$$') and len(line_str) > 2:
                    eq_formula = line_str[2:-2].strip()
                    line_idx += 1
                else:
                    eq_lines = [line_str[2:].strip()]
                    line_idx += 1
                    while line_idx < len(lines):
                        nxt = lines[line_idx].strip()
                        if nxt.endswith('$$'):
                            eq_lines.append(nxt[:-2].strip())
                            line_idx += 1
                            break
                        else:
                            eq_lines.append(nxt)
                            line_idx += 1
                    eq_formula = " ".join(eq_lines).strip()
                m_tag = re.search(r'\\tag\{([^}]+)\}', eq_formula)
                eq_num = m_tag.group(1).strip() if m_tag else None
                if m_tag:
                    eq_formula = re.sub(r'\s*\\tag\{[^}]+\}\s*', ' ', eq_formula).strip()
                add_equation_paragraph(doc, eq_formula, eq_num=eq_num)
                continue
            elif line_str.startswith('$') and line_str.endswith('$') and len(line_str) > 10:
                eq_formula = line_str.strip('$').strip()
                m_tag = re.search(r'\\tag\{([^}]+)\}', eq_formula)
                eq_num = m_tag.group(1).strip() if m_tag else None
                if m_tag:
                    eq_formula = re.sub(r'\s*\\tag\{[^}]+\}\s*', ' ', eq_formula).strip()
                add_equation_paragraph(doc, eq_formula, eq_num=eq_num)
                line_idx += 1
                continue

            # Numbered lists (1. 2. 3.)
            m_num = re.match(r'^(\d+[\.\)]|[a-zA-Z][\.\)])\s+(.*)', line_str)
            if m_num:
                prefix = m_num.group(1)
                body = m_num.group(2)
                p_li = doc.add_paragraph()
                p_li.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
                p_li.paragraph_format.left_indent = Cm(1.25)
                p_li.paragraph_format.first_line_indent = Cm(-0.63)
                p_li.paragraph_format.space_before = Pt(0)
                p_li.paragraph_format.space_after = Pt(2)
                p_li.paragraph_format.line_spacing = 1.5
                r_num = p_li.add_run(f"{prefix}  ")
                r_num.font.bold = True
                clean_body = clean_academic_text(body)
                parse_markdown_runs(p_li, clean_body)
                line_idx += 1
                continue

            # Bullet points (- or *)
            if line_str.startswith('- ') or line_str.startswith('* '):
                body = line_str[2:].strip()
                p_li = doc.add_paragraph()
                p_li.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
                p_li.paragraph_format.left_indent = Cm(1.25)
                p_li.paragraph_format.first_line_indent = Cm(-0.4)
                p_li.paragraph_format.space_before = Pt(0)
                p_li.paragraph_format.space_after = Pt(2)
                p_li.paragraph_format.line_spacing = 1.5
                r_b = p_li.add_run("•  ")
                r_b.font.bold = True
                clean_body = clean_academic_text(body)
                parse_markdown_runs(p_li, clean_body)
                line_idx += 1
                continue

            # Blockquote (> ...)
            if line_str.startswith('>'):
                body = line_str.lstrip('>').strip()
                p_bq = doc.add_paragraph()
                p_bq.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
                p_bq.paragraph_format.left_indent = Cm(1.5)
                p_bq.paragraph_format.right_indent = Cm(0.5)
                p_bq.paragraph_format.space_before = Pt(2)
                p_bq.paragraph_format.space_after = Pt(2)
                p_bq.paragraph_format.line_spacing = 1.15
                clean_body = clean_academic_text(body)
                parse_markdown_runs(p_bq, clean_body)
                line_idx += 1
                continue

            # Raw LaTeX \caption{...} (mis. longtable Tabel 1.1) -> caption tubuh
            # via peta judul LOT (anti-bocor sintaks LaTeX mentah ke DOCX)
            m_cap = re.match(r'^\\caption\{(.*)\}\s*(\\label\{[^}]*\})?\s*(\\\\)?\s*$', line_str)
            if m_cap:
                cap_title = m_cap.group(1).strip()
                cap_num = None
                for _tn, _tt, _tp in lot_items:
                    if cap_title[:30].lower() in _tt.lower() or _tt[:30].lower() in cap_title.lower():
                        cap_num = _tn
                        break
                p_tcap = doc.add_paragraph()
                p_tcap.alignment = WD_ALIGN_PARAGRAPH.LEFT
                p_tcap.paragraph_format.space_before = Pt(12)
                p_tcap.paragraph_format.space_after = Pt(4)
                p_tcap.paragraph_format.keep_with_next = True
                if cap_num:
                    r_cn = p_tcap.add_run(f"{cap_num}: ")
                    make_run_pure_black(r_cn, "Times New Roman", Pt(12), bold=True)
                parse_markdown_runs(p_tcap, cap_title)
                line_idx += 1
                continue

            # Intercept Tabel 1.1 markdown table if already synchronized into markdown table
            if re.match(r'^\*{0,2}Tabel\s+1\.1\b', line_str):
                # Check if followed by markdown table (| ... |)
                temp_idx = line_idx + 1
                while temp_idx < len(lines) and not lines[temp_idx].strip():
                    temp_idx += 1
                if temp_idx < len(lines) and lines[temp_idx].strip().startswith('|'):
                    # Advance past the whole table and any source note
                    line_idx = temp_idx
                    while line_idx < len(lines) and (lines[line_idx].strip().startswith('|') or not lines[line_idx].strip() or lines[line_idx].strip().startswith('*Sumber') or lines[line_idx].strip().startswith('Sumber')):
                        line_idx += 1
                    build_tabel_research_gap(doc)
                    continue

            # Intercept Tabel 3.3 markdown table to preserve merged-header DOCX layout
            if re.match(r'^\*{0,2}Tabel\s+3\.3\b', line_str):
                temp_idx = line_idx + 1
                while temp_idx < len(lines) and not lines[temp_idx].strip():
                    temp_idx += 1
                if temp_idx < len(lines) and lines[temp_idx].strip().startswith('|'):
                    line_idx = temp_idx
                    while line_idx < len(lines) and (
                        lines[line_idx].strip().startswith('|')
                        or not lines[line_idx].strip()
                        or lines[line_idx].strip().startswith('*Sumber')
                        or lines[line_idx].strip().startswith('Sumber')
                        or lines[line_idx].strip().startswith('*Keterangan')
                        or lines[line_idx].strip().startswith('Keterangan')
                    ):
                        line_idx += 1
                    build_tabel_jadwal(doc)
                    continue

            # Table / Appendix Caption Detection in Markdown (**Tabel X.Y ...** or **Lampiran 1A ...**)
            if re.match(r'^\*{0,2}(?:Tabel\s+\d+\.\d+|Lampiran\s+\d+[A-Za-z]?)', line_str):
                cap_norm = re.sub(r'^(\*{0,2}(?:Tabel\s+\d+\.\d+|Lampiran\s+\d+[A-Za-z]?))(?!\.)\s+', r'\1. ', line_str)
                p_tcap = add_body_paragraph(doc, cap_norm, indent=False)
                p_tcap.alignment = WD_ALIGN_PARAGRAPH.LEFT
                p_tcap.paragraph_format.space_before = Pt(12)
                p_tcap.paragraph_format.space_after = Pt(4)
                p_tcap.paragraph_format.keep_with_next = True
                line_idx += 1
                continue

            # Skip rogue LaTeX tokens / unparsed environment artifacts from leaking into body paragraphs
            if any(line_str.startswith(tk) for tk in [
                r'\begingroup', r'\endgroup', r'\small', r'\footnotesize',
                r'\toprule', r'\midrule', r'\bottomrule', r'\endhead', r'\endfoot', r'\endlastfoot',
                r'\begin{flushleft}', r'\end{flushleft}', r'\begin{longtable}', r'\end{longtable}',
                r'\multicolumn', r'\addlinespace', r'\phantomsection', r'\noindent', r'\label',
                r'\centering', r'\raggedright', r'\clearpage', r'\newpage', r'\addcontentsline'
            ]) or r'\begin{longtable}' in line_str or r'\end{longtable}' in line_str or line_str.strip() == r'\phantomsection':
                line_idx += 1
                continue

            # Standard paragraph
            add_body_paragraph(doc, line_str)
            line_idx += 1

    # Close any active Word processes that might lock the target file (Windows only)
    if shutil.which("powershell"):
        try:
            subprocess.run(["powershell", "-Command", "Stop-Process -Name WINWORD -Force -ErrorAction SilentlyContinue"], check=False)
        except Exception:
            pass

    print("[*] Performing Document-Wide Pure Black & Typography Enforcement Pass...")
    link_lot_lof_entries(doc)
    aux_map = _parse_aux_cites(base_dir / "Proposal_Arthur_PokemonTCG.aux")
    if ref_bookmarks and aux_map:
        link_citations_to_dp(doc, aux_map, ref_bookmarks)
    else:
        print('[WARN] sitasi hyperlink dilewati (bookmark/aux tak lengkap).')
    link_static_toc_entries(doc)
    tugas_hits = [i for i, _pp in enumerate(doc.paragraphs) if _pp.text.strip() == "TUGAS AKHIR"]
    cover_end_idx = tugas_hits[1] if len(tugas_hits) >= 2 else None
    for p_idx, p in enumerate(doc.paragraphs):
        in_cover = cover_end_idx is not None and p_idx < cover_end_idx
        for r in p.runs:
            if not r.text:
                continue
            if not in_cover:
                r.font.color.rgb = RGBColor(0, 0, 0)
                rPr = r._r.get_or_add_rPr()
                for c in rPr.findall(qn('w:color')):
                    rPr.remove(c)
                rPr.append(parse_xml(f'<w:color {nsdecls("w")} w:val="000000"/>'))
            if r.font.name != "Cambria Math":
                rPr = r._r.get_or_add_rPr()
                for rf in rPr.findall(qn('w:rFonts')):
                    rPr.remove(rf)
                rPr.append(parse_xml(f'<w:rFonts {nsdecls("w")} w:ascii="Times New Roman" w:hAnsi="Times New Roman" w:cs="Times New Roman"/>'))
    for tbl in doc.tables:
        for row in tbl.rows:
            for cell in row.cells:
                for p in cell.paragraphs:
                    for r in p.runs:
                        r.font.color.rgb = RGBColor(0, 0, 0)
                        rPr = r._r.get_or_add_rPr()
                        for c in rPr.findall(qn('w:color')):
                            rPr.remove(c)
                        rPr.append(parse_xml(f'<w:color {nsdecls("w")} w:val="000000"/>'))

    # Save document
    doc.save(str(output_docx))
    print(f"\n[SUCCESS] Document saved cleanly to: {output_docx}")

    # Inject and update native Word TableOfContents component
    inject_native_word_toc(output_docx)

    return output_docx


def inject_native_word_toc(docx_path):
    """Inserts native Microsoft Word TableOfContents component via Word COM.
    Ensures full compatibility with Google Docs Table of Contents widget and dot leaders."""
    if shutil.which("powershell"):
        win_path = str(docx_path).replace('/', '\\')
        ps_script = f"""
$docxPath = "{win_path}"
$word = New-Object -ComObject Word.Application
$word.Visible = $false
try {{
    $doc = $word.Documents.Open($docxPath)
    
    # Configure TOC styles (toc 1, toc 2, toc 3) for Times New Roman 12pt, Pure Black
    $stylesToFormat = @(
        @("toc 1", 12, $true, 0),
        @("toc 2", 12, $false, 18),
        @("toc 3", 11, $false, 36)
    )
    foreach ($item in $stylesToFormat) {{
        $sName = $item[0]
        $fSize = $item[1]
        $fBold = $item[2]
        $indent = $item[3]
        try {{
            $st = $doc.Styles.Item($sName)
            $st.Font.Name = "Times New Roman"
            $st.Font.Size = $fSize
            $st.Font.Bold = $fBold
            $st.Font.ColorIndex = 1
            $st.ParagraphFormat.LineSpacingRule = 0
            $st.ParagraphFormat.SpaceBefore = 0
            $st.ParagraphFormat.SpaceAfter = 2
            $st.ParagraphFormat.LeftIndent = $indent
        }} catch {{}}
    }}
    
    # Locate DAFTAR ISI paragraph
    for ($i = 1; $i -le $doc.Paragraphs.Count; $i++) {{
        $pText = $doc.Paragraphs.Item($i).Range.Text.Trim()
        if ($pText -eq "DAFTAR ISI") {{
            $pStart = $i + 1
            $pEnd = $pStart
            for ($j = $pStart; $j -le $doc.Paragraphs.Count; $j++) {{
                $nextText = $doc.Paragraphs.Item($j).Range.Text.Trim()
                if ($nextText -eq "DAFTAR TABEL") {{
                    $pEnd = $j - 1
                    break
                }}
            }}
            # Delete static TOC paragraphs between DAFTAR ISI and DAFTAR TABEL
            if ($pEnd -ge $pStart) {{
                $rangeToDelete = $doc.Range($doc.Paragraphs.Item($pStart).Range.Start, $doc.Paragraphs.Item($pEnd).Range.End)
                $rangeToDelete.Delete()
            }}
            
            # Insert TWO paragraphs after DAFTAR ISI:
            # 1 for TOC field container, 1 buffer before DAFTAR TABEL to prevent merging
            $insertRange = $doc.Paragraphs.Item($i).Range
            $insertRange.Collapse(0)
            $insertRange.InsertParagraphAfter()
            $insertRange.InsertParagraphAfter()
            $tocRange = $doc.Paragraphs.Item($i + 1).Range
            
            $toc = $doc.TablesOfContents.Add($tocRange, $true, 1, 3, $false, "", $true, $true, "", $true, $true)
            $toc.Update()
            
            # Unlink TOC field: converts dynamic TOC into clean static text,
            # eliminating Word's grey field shading while preserving exact page numbers and dot leaders
            $toc.Range.Fields.Unlink()
            break
        }}
    }}
    
    # Enforce absolute page break before DAFTAR TABEL and DAFTAR GAMBAR and clean empty buffer paragraphs
    for ($k = 1; $k -le $doc.Paragraphs.Count; $k++) {{
        $txt = $doc.Paragraphs.Item($k).Range.Text.Trim()
        if ($txt -eq "DAFTAR TABEL" -or $txt -eq "DAFTAR GAMBAR") {{
            if ($k -gt 1) {{
                $prevText = $doc.Paragraphs.Item($k - 1).Range.Text.Trim()
                if ($prevText -eq "") {{
                    $doc.Paragraphs.Item($k - 1).Range.Delete()
                    $k--
                }}
            }}
            $doc.Paragraphs.Item($k).Format.PageBreakBefore = $true
        }}
    }}
    
    $doc.Save()
    $doc.Close()
}} catch {{
    Write-Error $_
}} finally {{
    $word.Quit()
}}
"""
        temp_ps = Path(tempfile.gettempdir()) / f"inject_toc_{os.getpid()}.ps1"
        temp_ps.write_text(ps_script, encoding="utf-8")
        try:
            subprocess.run(["powershell", "-ExecutionPolicy", "Bypass", "-File", str(temp_ps)], check=True, capture_output=True, text=True)
            print(f"[SUCCESS] Native Word Table of Contents injected & updated cleanly for: {docx_path.name}")
        except Exception as e:
            print(f"[WARN] Could not run Word COM TOC injection: {e}")
        finally:
            if temp_ps.exists():
                try:
                    temp_ps.unlink()
                except Exception:
                    pass

    # Re-enforce direct <w:outlineLvl> tags and run font properties on headings
    try:
        doc_post = Document(str(docx_path))
        for p in doc_post.paragraphs:
            style_name = p.style.name if p.style else ""
            if "Heading 1" in style_name:
                set_paragraph_outline_level(p, 0)
            elif "Heading 2" in style_name:
                set_paragraph_outline_level(p, 1)
            elif "Heading 3" in style_name:
                set_paragraph_outline_level(p, 2)
            if any(h in style_name for h in ["Heading 1", "Heading 2", "Heading 3"]):
                for r in p.runs:
                    r.font.name = "Times New Roman"
                    r.font.size = Pt(12)
                    r.font.bold = True
                    r.font.color.rgb = RGBColor(0, 0, 0)
        # Sanitasi residu Word-COM pada entri TOC: bookmark yatim tak-tertutup
        # + webHidden (disembunyikan Google Docs) membuat entri lenyap saat
        # konversi Docs. noProof dipertahankan (anti garis merah ejaan).
        try:
            _plist = list(doc_post.paragraphs)
            _isi = next((i for i, _pp in enumerate(_plist) if _pp.text.strip() == 'DAFTAR ISI' and '\t' not in _pp.text), None)
            _dtb = None
            if _isi is not None:
                for _j in range(_isi + 1, len(_plist)):
                    _pp = _plist[_j]
                    try:
                        _sn = _pp.style.name
                    except Exception:
                        _sn = ''
                    if _pp.text.strip() == 'DAFTAR TABEL' and _sn.startswith('Heading'):
                        _dtb = _j
                        break
            _n_san = 0
            if _isi is not None and _dtb is not None:
                for _pp in _plist[_isi + 1:_dtb]:
                    if '\t' not in (_pp.text or ''):
                        continue
                    for _el in list(_pp._p.iter()):
                        if _el.tag in (qn('w:bookmarkStart'), qn('w:bookmarkEnd')):
                            _el.getparent().remove(_el)
                            _n_san += 1
                        elif _el.tag == qn('w:webHidden'):
                            _el.getparent().remove(_el)
                            _n_san += 1
            print(f"[*] TOC sanitasi: {_n_san} residu COM dibersihkan (bookmark yatim/webHidden).")
        except Exception as e:
            print(f"[WARN] Sanitasi TOC gagal: {e}")
        # Sanitasi global bookmark tak-berpasangan (temuan Sesi 46: satu
        # w:bookmarkEnd id=0 yatim tanpa bookmarkStart — OOXML tidak valid;
        # Word menoleransi, LibreOffice dapat salah navigasi bookmark).
        # Hanya menghapus elemen yang id-nya TIDAK punya pasangan; pasangan
        # utuh (Ref_/TOC_/Cap_/_GoBack berpasangan) tidak disentuh.
        try:
            _bstarts = {}
            _bends = {}
            for _el in doc_post.element.iter():
                if _el.tag == qn('w:bookmarkStart'):
                    _bid = _el.get(qn('w:id'))
                    if _bid:
                        _bstarts.setdefault(_bid, []).append(_el)
                elif _el.tag == qn('w:bookmarkEnd'):
                    _bid = _el.get(qn('w:id'))
                    if _bid:
                        _bends.setdefault(_bid, []).append(_el)
            _n_bm = 0
            for _bid, _els in list(_bstarts.items()):
                if _bid not in _bends:
                    for _el in _els:
                        _el.getparent().remove(_el)
                        _n_bm += 1
            for _bid, _els in list(_bends.items()):
                if _bid not in _bstarts:
                    for _el in _els:
                        _el.getparent().remove(_el)
                        _n_bm += 1
            print(f"[*] Sanitasi bookmark global: {_n_bm} bookmark tak-berpasangan dibersihkan.")
        except Exception as e:
            print(f"[WARN] Sanitasi bookmark global gagal: {e}")
        # Pasca-COM: tautkan ulang entri TOC statis hasil Word (Unlink menghapus
        # hyperlink bawaan). Gaya 'toc 1/2/3' cocok case-insensitive; bookmark
        # TOC_* heading dipakai ulang (idempoten); teks dijamin identik.
        try:
            n_toc_post = link_static_toc_entries(doc_post)
            print(f"[*] TOC pasca-COM: {n_toc_post} entri terhubung ulang (statis ber-hyperlink).")
        except Exception as e:
            print(f"[WARN] TOC pasca-COM gagal: {e}")
        # Pedoman FEB 2023 "huruf berwarna hitam pekat dan seragam": netralkan
        # rStyle Hyperlink (biru + garis bawah) bawaan Word pada hyperlink TOC.
        # Lingkup HANYA DAFTAR ISI (hyperlink URL biru di DP dipertahankan).
        # Preseden kakak tingkat: TOC statis hitam tanpa warna tema.
        try:
            _plist = list(doc_post.paragraphs)
            _isi = next((i for i, _pp in enumerate(_plist) if _pp.text.strip() == 'DAFTAR ISI' and '\t' not in _pp.text), None)
            _dtb = None
            if _isi is not None:
                for _j in range(_isi + 1, len(_plist)):
                    _pp = _plist[_j]
                    try:
                        _sn = _pp.style.name
                    except Exception:
                        _sn = ''
                    if _pp.text.strip() == 'DAFTAR TABEL' and _sn.startswith('Heading'):
                        _dtb = _j
                        break
            _n_blk = 0
            if _isi is not None and _dtb is not None:
                for _pp in _plist[_isi + 1:_dtb]:
                    if '\t' not in (_pp.text or ''):
                        continue
                    for _h in list(_pp._p.iter()):
                        if _h.tag != qn('w:hyperlink'):
                            continue
                        for _r in list(_h):
                            if _r.tag != qn('w:r'):
                                continue
                            _rPr = _r.find(qn('w:rPr'))
                            if _rPr is None:
                                _rPr = OxmlElement('w:rPr')
                                _r.insert(0, _rPr)
                            for _rs in list(_rPr.findall(qn('w:rStyle'))):
                                if (_rs.get(qn('w:val')) or '').lower() == 'hyperlink':
                                    _rPr.remove(_rs)
                            for _uu in list(_rPr.findall(qn('w:u'))):
                                _rPr.remove(_uu)
                            _cc = _rPr.find(qn('w:color'))
                            if _cc is None:
                                _cc = OxmlElement('w:color')
                                _rPr.append(_cc)
                            _cc.set(qn('w:val'), '000000')
                            _n_blk += 1
            print(f"[*] TOC hitam pekat: {_n_blk} run hyperlink dinetralkan (tanpa biru/underline).")
        except Exception as e:
            print(f"[WARN] Penetrasi hitam TOC gagal: {e}")
        doc_post.save(str(docx_path))
    except Exception as e:
        print(f"[WARN] Could not re-enforce outline levels: {e}")




def _get_table_col_widths_and_align(data_rows, num_cols):
    """Return (col_widths_cm_list, col_alignments_list) summing strictly to 14.0 cm."""
    headers_norm = [re.sub(r'[*_`$]', '', h).strip().lower() for h in data_rows[0]]
    h0 = headers_norm[0] if headers_norm else ''
    h1 = headers_norm[1] if len(headers_norm) > 1 else ''
    h2 = headers_norm[2] if len(headers_norm) > 2 else ''
    h3 = headers_norm[3] if len(headers_norm) > 3 else ''

    # 1. Explicit width profiles summing strictly to 14.0 cm
    if num_cols == 3:
        widths_cm = [2.0, 9.5, 2.5]
        aligns = [WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.CENTER]
        return widths_cm, aligns
    elif num_cols == 4:
        if 'definisi operasional' in h1:
            # Tabel 3.2
            widths_cm = [2.5, 4.0, 6.0, 1.5]
            aligns = [WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.CENTER]
            return widths_cm, aligns
        elif 'tahap penyaringan' in h0:
            # Tabel 4.1
            widths_cm = [7.4, 2.2, 2.2, 2.2]
            aligns = [WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.CENTER]
            return widths_cm, aligns
        elif 'karakteristik' in h0:
            # Tabel 4.2
            widths_cm = [3.8, 5.8, 2.2, 2.2]
            aligns = [WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.CENTER]
            return widths_cm, aligns
        elif h0 == 'kode' and 'aspek' in h1:
            # Lampiran 1A
            widths_cm = [1.3, 3.0, 6.2, 3.5]
            aligns = [WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.LEFT]
            return widths_cm, aligns
        elif h0 == 'kode' and 'variabel' in h1 and 'aturan' in h2:
            # Lampiran 2A
            widths_cm = [2.3, 2.7, 5.8, 3.2]
            aligns = [WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.LEFT]
            return widths_cm, aligns
        elif h0 == 'kode' and 'variabel' in h1:
            # Lampiran 1B
            widths_cm = [1.3, 2.5, 6.5, 3.7]
            aligns = [WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.LEFT]
            return widths_cm, aligns
        elif 'kategori audit' in h0:
            # Lampiran 2B
            widths_cm = [2.9, 6.0, 1.7, 3.4]
            aligns = [WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.LEFT]
            return widths_cm, aligns
        elif 'peringkat' in h0:
            # Lampiran 3C (Analisis Paralel)
            widths_cm = [2.2, 4.2, 4.2, 3.4]
            aligns = [WD_ALIGN_PARAGRAPH.CENTER] * 4
            return widths_cm, aligns
        else:
            widths_cm = [2.5, 4.0, 6.0, 1.5]
            aligns = [WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.CENTER]
            return widths_cm, aligns
    elif num_cols == 5:
        if h0 == 'no':
            # Tabel 2.1
            widths_cm = [1.0, 3.2, 3.3, 3.2, 3.3]
            aligns = [WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.LEFT]
            return widths_cm, aligns
        elif 'metode pengujian' in h0:
            # Tabel 4.9
            widths_cm = [3.6, 2.2, 1.2, 2.2, 4.8]
            aligns = [WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.LEFT]
            return widths_cm, aligns
        elif 'spesifikasi model' in h0:
            # Tabel 4.10
            widths_cm = [3.2, 4.6, 2.1, 1.9, 2.2]
            aligns = [WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.CENTER]
            return widths_cm, aligns
        elif 'jenis pengujian' in h0:
            # Tabel 4.11
            widths_cm = [2.8, 3.6, 2.7, 1.7, 3.2]
            aligns = [WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.LEFT]
            return widths_cm, aligns
        elif 'prediktor / kovariat' in h0:
            # Tabel 4.19
            widths_cm = [5.6, 1.9, 2.1, 2.2, 2.2]
            aligns = [WD_ALIGN_PARAGRAPH.LEFT] + [WD_ALIGN_PARAGRAPH.CENTER] * 4
            return widths_cm, aligns
    elif num_cols == 6:
        if ('konstruk' in h0 and 'ave' in h0) or (h0 == 'konstruk' and h1 == 'y'):
            # Tabel 4.8
            widths_cm = [4.5, 1.9, 1.9, 1.9, 1.9, 1.9]
            aligns = [WD_ALIGN_PARAGRAPH.LEFT] + [WD_ALIGN_PARAGRAPH.CENTER] * 5
            return widths_cm, aligns
        elif h0 == 'konstruk':
            # Tabel 4.5, 4.6
            widths_cm = [1.7, 1.7, 2.3, 3.3, 2.2, 2.8]
            aligns = [WD_ALIGN_PARAGRAPH.CENTER] * 6
            return widths_cm, aligns
        elif 'variabel penelitian' in h0:
            # Tabel 4.7
            widths_cm = [3.9, 1.3, 2.2, 2.3, 1.9, 2.4]
            aligns = [WD_ALIGN_PARAGRAPH.LEFT] + [WD_ALIGN_PARAGRAPH.CENTER] * 5
            return widths_cm, aligns
        elif h0 == 'hipotesis':
            # Tabel 4.16
            widths_cm = [2.0, 2.2, 2.2, 3.3, 2.2, 2.1]
            aligns = [WD_ALIGN_PARAGRAPH.LEFT] + [WD_ALIGN_PARAGRAPH.CENTER] * 5
            return widths_cm, aligns
        elif 'indikator' in h0:
            # Tabel 4.18
            widths_cm = [2.4, 2.6, 1.6, 2.6, 1.6, 3.2]
            aligns = [WD_ALIGN_PARAGRAPH.LEFT] + [WD_ALIGN_PARAGRAPH.CENTER] * 4 + [WD_ALIGN_PARAGRAPH.LEFT]
            return widths_cm, aligns
        elif h0 == 'model' and '95% ci' in h3:
            # Lampiran 3B
            widths_cm = [1.5, 2.0, 1.3, 3.3, 3.3, 2.6]
            aligns = [WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.LEFT] + [WD_ALIGN_PARAGRAPH.CENTER] * 4
            return widths_cm, aligns
        elif h0 == 'prediktor' and 'wls' in h2:
            # Lampiran 3D (WLS N=333)
            widths_cm = [3.5, 1.8, 1.8, 2.0, 1.9, 3.0]
            aligns = [WD_ALIGN_PARAGRAPH.LEFT] + [WD_ALIGN_PARAGRAPH.CENTER] * 5
            return widths_cm, aligns
    elif num_cols == 7:
        if 'bagian' in h0:
            # Lampiran 3E (N=303)
            widths_cm = [1.45, 2.10, 2.10, 1.90, 2.40, 1.60, 2.45]
            aligns = [WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.LEFT] + [WD_ALIGN_PARAGRAPH.CENTER] * 5
            return widths_cm, aligns
        elif h0 == 'konstruk':
            # Tabel 4.3
            widths_cm = [1.8, 1.8, 1.4, 1.4, 1.4, 2.8, 3.4]
            aligns = [WD_ALIGN_PARAGRAPH.CENTER] * 7
            return widths_cm, aligns
        elif 'variabel penelitian' in h0:
            # Tabel 4.4
            widths_cm = [4.2, 1.2, 1.2, 1.4, 1.4, 2.1, 2.5]
            aligns = [WD_ALIGN_PARAGRAPH.LEFT] + [WD_ALIGN_PARAGRAPH.CENTER] * 6
            return widths_cm, aligns
        elif h0 == 'model':
            # Tabel 4.12
            widths_cm = [4.1, 1.5, 2.0, 1.5, 1.8, 1.4, 1.7]
            aligns = [WD_ALIGN_PARAGRAPH.LEFT] + [WD_ALIGN_PARAGRAPH.CENTER] * 6
            return widths_cm, aligns
        elif h0 == 'h':
            # Tabel 4.14
            widths_cm = [0.8, 4.3, 1.3, 2.3, 1.8, 1.8, 1.7]
            aligns = [WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.LEFT] + [WD_ALIGN_PARAGRAPH.CENTER] * 5
            return widths_cm, aligns
        elif h0 == 'prediktor':
            # Tabel 4.17
            widths_cm = [2.6, 1.8, 2.0, 2.0, 1.8, 1.9, 1.9]
            aligns = [WD_ALIGN_PARAGRAPH.LEFT] + [WD_ALIGN_PARAGRAPH.CENTER] * 6
            return widths_cm, aligns
        elif h0 == 'butir':
            # Lampiran 3G (PAF-Promax 4 Faktor)
            widths_cm = [1.5, 1.95, 1.75, 1.75, 1.75, 1.95, 3.35]
            aligns = [WD_ALIGN_PARAGRAPH.CENTER] * 7
            return widths_cm, aligns
    elif num_cols == 8:
        if h0 == 'butir':
            # Lampiran 3B (PAF-Promax 27 Butir)
            widths_cm = [1.5, 1.65, 1.65, 1.65, 1.65, 1.65, 1.85, 2.40]
            aligns = [WD_ALIGN_PARAGRAPH.CENTER] * 8
            return widths_cm, aligns
    elif num_cols == 9:
        if h0 == 'butir':
            # Lampiran 3A (EFA 27 Butir)
            widths_cm = [1.3, 1.5, 1.3, 1.4, 1.4, 1.4, 1.4, 1.4, 2.9]
            aligns = [WD_ALIGN_PARAGRAPH.CENTER] * 9
            return widths_cm, aligns
        elif h0 == 'model':
            # Tabel 4.13
            widths_cm = [1.45, 2.15, 1.45, 1.45, 1.55, 1.50, 1.45, 1.55, 1.45]
            aligns = [WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.LEFT] + [WD_ALIGN_PARAGRAPH.CENTER] * 7
            return widths_cm, aligns
        elif h0 == 'jalur':
            # Tabel 4.15
            widths_cm = [1.55, 2.25, 1.45, 1.40, 1.50, 1.45, 1.40, 1.50, 1.50]
            aligns = [WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.LEFT] + [WD_ALIGN_PARAGRAPH.CENTER] * 7
            return widths_cm, aligns

    # Generic fallback for any other column count (2, 8, 10+) summing to 14.0 cm
    col_w_cm = round(14.0 / num_cols, 4)
    widths_cm = [col_w_cm] * (num_cols - 1) + [round(14.0 - col_w_cm * (num_cols - 1), 4)]
    aligns = []
    for c_idx in range(num_cols):
        col_vals = [re.sub(r'[*_`]', '', r[c_idx]).strip() for r in data_rows[1:] if c_idx < len(r) and r[c_idx].strip()]
        is_num_col = col_vals and all(
            re.match(r'^[\d,\.\-\+<>≤≥/;\(\)\s–—%]+$', v) or len(v) <= 12
            for v in col_vals
        )
        aligns.append(WD_ALIGN_PARAGRAPH.CENTER if is_num_col else WD_ALIGN_PARAGRAPH.LEFT)
    return widths_cm, aligns


def build_apa7_table(doc, table_lines, has_source_following=False):
    """Parses markdown table lines and converts into an APA 7th style docx table."""
    data_rows = []
    for line in table_lines:
        if re.match(r'^\|[\s\-:|]+\|$', line):
            continue
        cells = [c.strip() for c in line.split('|')[1:-1]]
        if cells:
            data_rows.append(cells)

    if not data_rows:
        return

    num_cols = len(data_rows[0])
    tbl = doc.add_table(rows=len(data_rows), cols=num_cols)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER

    widths_cm, col_aligns = _get_table_col_widths_and_align(data_rows, num_cols)
    col_widths = [Cm(w) for w in widths_cm]
    set_col_widths_fixed(tbl, col_widths)

    if num_cols >= 8:
        hdr_size, body_size = Pt(8.5), Pt(8.0)
        pad_lr = 40
    elif num_cols >= 6:
        hdr_size, body_size = Pt(9.0), Pt(8.5)
        pad_lr = 60
    else:
        hdr_size, body_size = Pt(9.5), Pt(9.0)
        pad_lr = 100

    last_row_idx = len(data_rows) - 1
    for r_idx, row in enumerate(data_rows):
        tbl_row = tbl.rows[r_idx]
        trPr = tbl_row._tr.get_or_add_trPr()
        if trPr.find(qn('w:cantSplit')) is None:
            trPr.append(OxmlElement('w:cantSplit'))
        is_header = (r_idx == 0)
        if is_header and trPr.find(qn('w:tblHeader')) is None:
            trPr.append(OxmlElement('w:tblHeader'))
        for c_idx, cell_text in enumerate(row[:num_cols]):
            cell = tbl_row.cells[c_idx]
            set_cell_margins(cell, top=70 if num_cols >= 6 else 80, bottom=70 if num_cols >= 6 else 80, left=pad_lr, right=pad_lr)
            if is_header:
                set_cell_shading(cell, "F2F2F2")

            p = cell.paragraphs[0]
            if is_header:
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            else:
                p.alignment = col_aligns[c_idx] if c_idx < len(col_aligns) else WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(0)
            p.paragraph_format.line_spacing = 1.15
            p.paragraph_format.first_line_indent = Cm(0)
            if is_header or (r_idx == last_row_idx and has_source_following):
                p.paragraph_format.keep_with_next = True

            # Parse bold / italics with complete markdown tokenizer & pure black enforcement
            clean_cell = clean_academic_text(cell_text)
            clean_cell = re.sub(r'<\s+0,001', '<\u00A00,001', clean_cell)
            if is_header and clean_cell.startswith('**') and clean_cell.endswith('**') and '**' not in clean_cell[2:-2]:
                clean_cell = clean_cell[2:-2]
            parse_markdown_runs(p, clean_cell, base_size=hdr_size if is_header else body_size, base_bold=is_header)

    apply_apa7_table_borders(tbl)
    if not has_source_following:
        p_sp = doc.add_paragraph()
        p_sp.paragraph_format.space_before = Pt(4)
        p_sp.paragraph_format.space_after = Pt(6)


def build_tabel_jadwal(doc):
    """Builds Tabel 3.3: Jadwal Pelaksanaan Kegiatan Penelitian (Juli–Desember 2026)."""
    p_cap = doc.add_paragraph()
    p_cap.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p_cap.paragraph_format.space_before = Pt(12)
    p_cap.paragraph_format.space_after = Pt(4)
    p_cap.paragraph_format.first_line_indent = Cm(0)
    p_cap.paragraph_format.keep_with_next = True
    make_run_pure_black(p_cap.add_run("Tabel 3.3. Jadwal Pelaksanaan Kegiatan Penelitian (Juli–Desember 2026)"), "Times New Roman", Pt(12), bold=True)

    headers = ["No", "Tahapan Kegiatan Penelitian", "Jul", "Agu", "Sep", "Okt", "Nov", "Des"]
    data = [
        ("1", "Identifikasi fenomena pasar dan perumusan topik", "•", "", "", "", "", ""),
        ("2", "Studi kepustakaan dan telaah jurnal ilmiah", "•", "•", "", "", "", ""),
        ("3", "Penyusunan naskah proposal penelitian (Bab I–III)", "", "•", "•", "", "", ""),
        ("4", "Bimbingan intensif dan revisi naskah penelitian", "", "•", "•", "•", "•", "•"),
        ("5", "Pelaksanaan Seminar Proposal Skripsi", "", "", "", "•", "", ""),
        ("6", "Uji coba instrumen kuesioner (pilot test N = 30)", "", "", "", "", "", "•"),
        ("7", "Pengumpulan data lapangan survei utama (N = 333)", "", "", "", "", "", "•"),
        ("8", "Tabulasi data dan pengolahan statistik (OLS, HC3, WLS)", "", "", "", "", "", "•"),
        ("9", "Penyusunan laporan Bab IV (Analisis) dan Bab V (Penutup)", "", "", "", "", "", "•"),
        ("10", "Ujian Sidang Tugas Akhir dan Komprehensif (akhir Desember 2026 / pasca-revisi)", "", "", "", "", "", "•")
    ]

    tbl = doc.add_table(rows=1+len(data), cols=8)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER

    col_widths = [Cm(1.0), Cm(7.0), Cm(1.0), Cm(1.0), Cm(1.0), Cm(1.0), Cm(1.0), Cm(1.0)]
    set_col_widths_fixed(tbl, col_widths)

    # Header
    for c_idx, h_text in enumerate(headers):
        cell = tbl.rows[0].cells[c_idx]
        set_cell_margins(cell, top=80, bottom=80, left=60, right=60)
        set_cell_shading(cell, "F2F2F2")
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(0)
        p.paragraph_format.line_spacing = 1.15
        p.paragraph_format.first_line_indent = Cm(0)
        make_run_pure_black(p.add_run(h_text), "Times New Roman", Pt(10), bold=True)

    # Data Rows
    for r_idx, row_vals in enumerate(data):
        row = tbl.rows[r_idx + 1]
        for c_idx, val in enumerate(row_vals):
            cell = row.cells[c_idx]
            set_cell_margins(cell, top=60, bottom=60, left=60, right=60)
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT if c_idx == 1 else WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(0)
            p.paragraph_format.line_spacing = 1.15
            p.paragraph_format.first_line_indent = Cm(0)
            make_run_pure_black(p.add_run(val), "Times New Roman", Pt(9.5), bold=(val == "•"))

    apply_apa7_table_borders(tbl)

    p_src = doc.add_paragraph()
    p_src.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p_src.paragraph_format.space_before = Pt(2)
    p_src.paragraph_format.space_after = Pt(12)
    p_src.paragraph_format.first_line_indent = Cm(0)
    p_src.paragraph_format.keep_with_next = False
    r_s = p_src.add_run("Keterangan: Kolom Jul–Des merujuk pada bulan kalender Juli sampai Desember 2026; pengumpulan data survei (pilot N = 30 dan sampel utama N = 333) berlangsung pada 8–23 Desember 2026.")
    make_run_pure_black(r_s, "Times New Roman", Pt(9.5), italic=True)


def build_tabel_research_gap(doc):
    """Builds Tabel 1.1: Matriks Kesenjangan Penelitian Empiris (Research Gap) pada 7 Subjek Hubungan Model Penelitian."""
    p_cap = doc.add_paragraph()
    p_cap.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p_cap.paragraph_format.space_before = Pt(12)
    p_cap.paragraph_format.space_after = Pt(4)
    p_cap.paragraph_format.first_line_indent = Cm(0)
    p_cap.paragraph_format.keep_with_next = True
    p_cap.paragraph_format.keep_together = True
    parse_markdown_runs(p_cap, "Tabel 1.1: Matriks Kesenjangan Penelitian Empiris (*Research Gap*) pada 7 Subjek Hubungan Model Penelitian", base_size=Pt(11), base_bold=True)

    headers = [
        "No",
        "Subjek Hubungan",
        "Kelompok Temuan Positif / Meredam",
        "Kelompok Temuan Negatif / Lemah",
        "Inti Kesenjangan Kausal (*The Why*)"
    ]
    data = [
        (
            "1",
            "Motivasi Hedonis terhadap Pembelian Impulsif",
            "Arnold dan Reynolds (2003); Gültekin dan Özer (2012); Pranggabayu dan Andjarwati (2022); Gong *et al.* (2024); Tirtayasa *et al.* (2020); Zheng *et al.* (2019) (positif signifikan).",
            "Batas Thaler (1985); Thaler dan Shefrin (1981) (tertahan anggaran; bukan temuan tidak signifikan pada kolektibel).",
            "Elastisitas anggaran dan orientasi utiliter vs afektif."
        ),
        (
            "2",
            "Hasrat Kelengkapan terhadap Pembelian Impulsif",
            "Gao *et al.* (2014); Barasz *et al.* (2017); Dewi *et al.* (2026) (positif signifikan).",
            "Zhang *et al.* (2022); Chan *et al.* (2017) (evaluasi nilai dan orientasi tujuan; bukan temuan tidak signifikan).",
            "Kematangan kolektor dan kalkulasi probabilitas."
        ),
        (
            "3",
            "Motif Spekulasi terhadap Pembelian Impulsif",
            "Baur *et al.* (2018); Aryadi dan Lingga (2024) (analogi partisipasi TCG); Colline (2024) (*herding*; kualitatif); Shiller (2000) sebagai landasan teoretis utama.",
            "Barber dan Odean (2008); Fama (1970) (analogi saham; bukan temuan tidak signifikan pada kolektibel).",
            "Asimetri informasi dan ilusi kendali vs evaluasi risiko."
        ),
        (
            "4",
            "Kontrol Diri terhadap Pembelian Impulsif",
            "Baumeister (2002); Tangney *et al.* (2004); Vohs dan Faber (2007); Sultan *et al.* (2012) (negatif signifikan).",
            "Hirschman (1982); Stern (1962) (*cognitive bypass*; bukan regresi).",
            "*Ego depletion* saat stimulus intens."
        ),
        (
            "5",
            "Moderasi Kontrol Diri pada Motivasi Hedonis",
            "Lienardy dan Panasea (2026) (MRA H4 diterima).",
            "Tidak ditemukan moderasi signifikan: Apidana dan Kholifah (2022) (p=0,597) dan Artadita dan Firmialy (2024) (β=0,092; p=0,113; moderasi ditolak; kontrol kognitif langsung b=-0,347 pada p<0,10).",
            "Ambang intensitas hedonis vs kapasitas pengendalian diri."
        ),
        (
            "6",
            "Moderasi Kontrol Diri pada Hasrat Kelengkapan",
            "Dukungan tidak langsung/parsial kontrol diri dan regulasi anggaran: Katauke *et al.* (2023) (negatif pada diskonto hiperbolik); Apidana dan Kholifah (2022).",
            "Teori Belk (1995); Barasz *et al.* (2017) + Artadita dan Firmialy (2024) moderasi keseluruhan ditolak.",
            "Keterikatan koleksi: kasual vs fanatik."
        ),
        (
            "7",
            "Moderasi Kontrol Diri pada Motif Spekulasi",
            "Analogi regulasi rasional: Katauke *et al.* (2023) (literasi finansial menekan diskonto hiperbolik) + Teori Regulasi Diri Baumeister (2002).",
            "Teoretis/analogi pasar: Shiller (2000); Aryadi dan Lingga (2024); Colline (2024) (belum menguji interaksi MRA).",
            "*Herding* dan FOMO saat euforia."
        )
    ]

    tbl = doc.add_table(rows=1+len(data), cols=5)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    col_widths = [Cm(0.8), Cm(3.0), Cm(3.5), Cm(3.7), Cm(3.0)]
    set_col_widths_fixed(tbl, col_widths)

    # Header
    for c_idx, h_text in enumerate(headers):
        cell = tbl.rows[0].cells[c_idx]
        set_cell_margins(cell, top=60, bottom=60, left=50, right=50)
        set_cell_shading(cell, "F2F2F2")
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(0)
        p.paragraph_format.line_spacing = 1.15
        clean_h = clean_academic_text(h_text)
        parse_markdown_runs(p, clean_h, base_size=Pt(9.5), base_bold=True)

    # Data Rows
    for r_idx, row_vals in enumerate(data):
        row = tbl.rows[r_idx + 1]
        for c_idx, val in enumerate(row_vals):
            cell = row.cells[c_idx]
            set_cell_margins(cell, top=50, bottom=50, left=50, right=50)
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER if c_idx == 0 else WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(0)
            p.paragraph_format.line_spacing = 1.15
            p.paragraph_format.first_line_indent = Cm(0)
            clean_val = clean_academic_text(val)
            parse_markdown_runs(p, clean_val, base_size=Pt(9.0), base_bold=False)

    apply_apa7_table_borders(tbl)

    p_src = doc.add_paragraph()
    p_src.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p_src.paragraph_format.space_before = Pt(2)
    p_src.paragraph_format.space_after = Pt(12)
    p_src.paragraph_format.first_line_indent = Cm(0)
    parse_markdown_runs(p_src, "*Sumber: Data diolah dari sintesis kajian literatur empiris terdahulu (2026).*")


def _clear_latent_tab_stops(paragraph):
    """Hapus tab-stop bawaan latent style (penyebab dot-leader hilang di Word)."""
    pPr = paragraph._p.get_or_add_pPr()
    tabs = pPr.find(qn('w:tabs'))
    if tabs is not None:
        pPr.remove(tabs)


def _add_dot_tab_7938(paragraph):
    """Satu tab-stop kanan 14.0cm (7938 dxa) + dot leader — spek inviolable."""
    pPr = paragraph._p.get_or_add_pPr()
    tabs = OxmlElement('w:tabs')
    tab = OxmlElement('w:tab')
    tab.set(qn('w:val'), 'right')
    tab.set(qn('w:leader'), 'dot')
    tab.set(qn('w:pos'), '7938')
    tabs.append(tab)
    pPr.append(tabs)


_LOTLOF_BM_SEQ = [1000]
_CITE_BM_SEQ = [2000]


def _add_bookmark(paragraph, name, bid):
    # LibreOffice-strict: <w:pPr> wajib anak pertama <w:p>, jadi bookmark
    # disisipkan SESUDAH pPr (Word toleran, LibreOffice mengabaikan bookmark
    # yang sebelum pPr sehingga hyperlink Ref_/Cap_ mati di LibreOffice).
    bs = OxmlElement('w:bookmarkStart')
    bs.set(qn('w:id'), str(bid))
    bs.set(qn('w:name'), name)
    be = OxmlElement('w:bookmarkEnd')
    be.set(qn('w:id'), str(bid))
    pPr = paragraph._p.find(qn('w:pPr'))
    if pPr is not None:
        idx = list(paragraph._p).index(pPr) + 1
        paragraph._p.insert(idx, bs)
    else:
        paragraph._p.insert(0, bs)
    paragraph._p.append(be)


def link_lot_lof_entries(doc):
    """Post-pass: bookmark caption tubuh + hyperlink entri LOT/LOF (tetap hitam)."""
    cap_re = re.compile(r'^(Tabel|Gambar)\s+(\d+)\.(\d+)\b')
    WNS = {'w': 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}

    def _para_text(p):
        return ''.join((n.text or '') for n in p._p.iterfind('.//w:t', namespaces=WNS))

    targets = {}
    for p in doc.paragraphs:
        try:
            st_name = p.style.name
        except Exception:
            st_name = ''
        if st_name.lower().startswith('toc'):
            continue
        t = _para_text(p).strip()
        m = cap_re.match(t)
        if not m:
            continue
        if '<w:hyperlink' in p._p.xml or 'w:fldChar' in p._p.xml:
            continue
        key = '%s %s.%s' % (m.group(1), m.group(2), m.group(3))
        if key in targets:
            continue
        _LOTLOF_BM_SEQ[0] += 1
        bid = _LOTLOF_BM_SEQ[0]
        name = 'Cap_%s_%s_%s' % (m.group(1), m.group(2), m.group(3))
        _add_bookmark(p, name, bid)
        targets[key] = name

    n_linked = 0
    for p in doc.paragraphs:
        try:
            st_name = p.style.name
        except Exception:
            st_name = ''
        if not st_name.lower().startswith('toc'):
            continue
        if '<w:hyperlink' in p._p.xml or 'w:fldChar' in p._p.xml:
            continue
        t = _para_text(p).strip()
        m = cap_re.match(t)
        if not m:
            continue
        key = '%s %s.%s' % (m.group(1), m.group(2), m.group(3))
        if key not in targets:
            continue
        h = OxmlElement('w:hyperlink')
        h.set(qn('w:anchor'), targets[key])
        h.set(qn('w:history'), '1')
        for r in list(p._p.findall(qn('w:r'))):
            h.append(r)
        p._p.append(h)
        n_linked += 1
    print('[*] LOT/LOF hyperlink: %d caption ditandai, %d entri terhubung.' % (len(targets), n_linked))
    return n_linked


_TOC_BM_SEQ = [5000]


def _norm_toc_title(s: str) -> str:
    sub_map = str.maketrans({
        '₁': '1', '₂': '2', '₃': '3', '₄': '4', '₅': '5',
        '₆': '6', '₇': '7', '₈': '8', '₉': '9', '₀': '0',
        '¹': '1', '²': '2', '³': '3', 'ᵢ': 'i',
        '−': '-', '–': '-', '—': '-',
    })
    s = s.translate(sub_map)
    s = re.sub(r'\s+', ' ', s.strip()).upper().replace('R²', 'R2')
    return s


def link_static_toc_entries(doc):
    """Post-pass LibreOffice: bookmark Heading + hyperlink entri Daftar Isi statis.

    Word COM TOC injection sering gagal di mesin tanpa MS Word sehingga Daftar Isi
    tertinggal sebagai teks statis tanpa hyperlink (Ctrl+Klik mati di LibreOffice),
    sedangkan Daftar Tabel/Gambar tetap bisa diklik (Cap_*). Fungsi ini membuat TOC
    statis tetap klikabel: tiap Heading 1/2/3 diberi bookmark TOC_*, lalu tiap entri
    TOC di antara DAFTAR ISI s.d. DAFTAR TABEL dibungkus <w:hyperlink>. Teks 100%
    identik, format hitam tetap, idempoten.
    """
    existing = set()
    max_id = 0
    for p in list(doc.paragraphs):
        for el in p._p.iter():
            if el.tag == qn('w:bookmarkStart'):
                existing.add(el.get(qn('w:name')))
            if el.tag in (qn('w:bookmarkStart'), qn('w:bookmarkEnd')):
                try:
                    max_id = max(max_id, int(el.get(qn('w:id'))))
                except (TypeError, ValueError):
                    pass
    _TOC_BM_SEQ[0] = max(_TOC_BM_SEQ[0], max_id + 1)
    hmap = {}
    for p in doc.paragraphs:
        try:
            st = p.style.name
        except Exception:
            st = ''
        if not st.startswith('Heading'):
            continue
        title = p.text.strip()
        if not title:
            continue
        own = [el.get(qn('w:name')) for el in p._p.iter() if el.tag == qn('w:bookmarkStart')]
        if own:
            hmap[_norm_toc_title(title)] = own[0]
            continue
        slug = re.sub(r'\W+', '_', title.strip(), flags=re.UNICODE)
        slug = re.sub(r'_+', '_', slug).strip('_')[:60] or 'SEC'
        name = f"TOC_{slug.upper()}"
        suffix = 1
        base = name
        while name in existing:
            suffix += 1
            name = f"{base}_{suffix}"
        existing.add(name)
        _add_bookmark(p, name, _TOC_BM_SEQ[0])
        _TOC_BM_SEQ[0] += 1
        hmap[_norm_toc_title(title)] = name
    paras = list(doc.paragraphs)
    isi_idx = next((i for i, p in enumerate(paras) if p.text.strip() == 'DAFTAR ISI'), None)
    if isi_idx is None:
        return 0
    tabel_idx = next((i for i in range(isi_idx + 1, len(paras))
                      if paras[i].text.strip() == 'DAFTAR TABEL'
                      and getattr(paras[i].style, 'name', '').startswith('Heading')), len(paras))
    n = 0
    for p in paras[isi_idx + 1:tabel_idx]:
        try:
            st = p.style.name
        except Exception:
            st = ''
        if not st.lower().startswith('toc'):
            continue
        if '<w:hyperlink' in p._p.xml or 'w:fldChar' in p._p.xml:
            continue
        before = p.text
        if not before.strip():
            continue
        title_part = before.rsplit('\t', 1)[0].strip() if '\t' in before else before.strip()
        target = hmap.get(_norm_toc_title(title_part))
        if target is None:
            continue
        runs = [r for r in list(p._p) if r.tag == qn('w:r')]
        if not runs:
            continue
        h = OxmlElement('w:hyperlink')
        h.set(qn('w:anchor'), target)
        h.set(qn('w:history'), '1')
        idx0 = list(p._p).index(runs[0])
        for r in runs:
            h.append(r)
        p._p.insert(idx0, h)
        assert p.text == before, 'TOC text changed!'
        n += 1
    print('[*] TOC statis hyperlink: %d entri Daftar Isi terhubung (LibreOffice-safe).' % n)
    return n


def _parse_aux_cites(aux_path):
    """{key: (author_raw, year)} dari .aux \\bibcite (bentuk display natbib)."""
    from pathlib import Path as _P
    try:
        aux = _P(aux_path).read_text(encoding='utf-8')
    except OSError:
        return {}
    out = {}
    for key, year, author in re.findall(r'\\bibcite\{([^}]+)\}\{\{\d+\}\{(\d{4})\}\{(.*?)\}\}', aux):
        a = author.strip('{}').replace('~', ' ')
        a = (a.replace(r'{\"u}', 'ü').replace(r'{\"O}', 'Ö')
              .replace(r"{\'e}", 'é').replace(r"\'e", 'é')
              .replace('{', '').replace('}', ''))
        out[key.strip()] = (a.strip(), year)
    return out


def _parse_bbl_keys(bbl_path):
    from pathlib import Path as _P
    try:
        bbl = _P(bbl_path).read_text(encoding='utf-8')
    except OSError:
        return []
    return [k.strip() for k in re.findall(r'\\bibitem\[[^\]]*\]\{([^}]+)\}', bbl)]


def _add_bookmark(paragraph, name, bid):
    # LibreOffice-strict: <w:pPr> wajib anak pertama <w:p>, jadi bookmark
    # disisipkan SESUDAH pPr (Word toleran, LibreOffice mengabaikan bookmark
    # yang sebelum pPr sehingga hyperlink Ref_/Cap_ mati di LibreOffice).
    bs = OxmlElement('w:bookmarkStart')
    bs.set(qn('w:id'), str(bid))
    bs.set(qn('w:name'), name)
    be = OxmlElement('w:bookmarkEnd')
    be.set(qn('w:id'), str(bid))
    pPr = paragraph._p.find(qn('w:pPr'))
    if pPr is not None:
        idx = list(paragraph._p).index(pPr) + 1
        paragraph._p.insert(idx, bs)
    else:
        paragraph._p.insert(0, bs)
    paragraph._p.append(be)


_CITE_BM_SEQ = [3000]


def _author_regex(author_raw):
    """Regex fragmen display penulis: 'A and B'->dan/and/&; 'X et al.'; korporat."""
    a = author_raw.replace('~', ' ').strip()
    a = re.sub(r'\s+', ' ', a)
    if 'et al' in a.lower():
        base = re.split(r'\bet\s*al\b', a, flags=re.I)[0].strip(' .')
        return re.escape(base) + r'\s+et al\.+'
    parts = re.split(r'\s+and\s+', a, flags=re.I)
    if len(parts) == 2:
        return re.escape(parts[0].strip()) + r'\s+(?:dan|and|&)\s+' + re.escape(parts[1].strip())
    return re.escape(a)


def link_citations_to_dp(doc, aux_map, ref_bookmarks):
    """Post-pass: hyperlink setiap sitasi tubuh ke bookmark entri DP (tetap hitam).

    Pola: (Penulis, Tahun) multi, Penulis (Tahun), dan bare multi-kata.
    Melewati: heading/TOC, field Word, rentang hyperlink eksisting, seksi DP.
    """
    import copy as _copy
    W = 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'
    NS = {'w': W}

    # Batas seksi DP: hyperlink hanya SEBELUM heading DAFTAR PUSTAKA
    dp_idx = None
    paras = list(doc.paragraphs)
    for i, p in enumerate(paras):
        try:
            st = p.style.name
        except Exception:
            st = ''
        if st.startswith('Heading') and p.text.strip() == 'DAFTAR PUSTAKA':
            dp_idx = i
            break

    WR = qn('w:r')
    WT = qn('w:t')
    WTAB = qn('w:tab')
    WBR = qn('w:br')

    def _para_map(p):
        """(full, seq) dgn full == p.text persis; seq = (teks, run|None, tnode|None).

        Hanya w:t di bawah w:r LANGSUNG yg splittable. Segala teks lain
        (oMath, instr, del) = atomik. None bila tak konsisten -> lewati.
        """
        seq = []
        for node in p._p.iter():
            par = node.getparent()
            if node.tag == WT and par is not None and par.tag == WR \
                    and par.getparent() is p._p:
                seq.append((node.text or '', par, node))
            elif node.tag in (WTAB, WBR) and par is not None and par.tag == WR \
                    and par.getparent() is p._p:
                seq.append(('\t' if node.tag == WTAB else '\n', None, None))
            elif node.tag.endswith('}t') and (node.text or ''):
                # teks non-direct (hyperlink bersarang, oMath, instr): atomik
                seq.append((node.text, None, None))
        full = ''.join(t for t, _, _ in seq)
        if full != p.text:
            return None, None
        return full, seq

    def _split_seq(p, seq, off):
        """Belah run pada offset global off (dlm koordinat seq)."""
        import copy as _c
        WTloc = qn('w:t')
        RPRloc = qn('w:rPr')
        XS = '{http://www.w3.org/XML/1998/namespace}space'
        pos = 0
        for (t, r, nd) in seq:
            if r is None or nd is None:
                pos += len(t)
                continue
            if pos < off < pos + len(t):
                k = off - pos
                try:
                    at = list(r).index(nd)
                except ValueError:
                    return False
                new_run = _c.deepcopy(r)
                # FIX Sesi 39: pertahankan rPr (sz/warna/font) pada belahan kanan.
                # Bug lama menghapus semua sibling sebelum 'at' termasuk rPr,
                # sehingga run sitasi hyperlink di sel tabel kehilangan sz=18
                # (9pt) dan fallback ke 12pt (mis. Colline, 2024 di Tabel 3.2).
                for sib in list(new_run)[:at]:
                    if sib.tag == RPRloc:
                        continue
                    new_run.remove(sib)
                first = None
                for child in list(new_run):
                    if child.tag == WTloc:
                        first = child
                        break
                if first is None or first.tag != WTloc:
                    return False
                first.text = t[k:]
                first.set(XS, 'preserve')
                nd.text = t[:k]
                nd.set(XS, 'preserve')
                for sib in list(r)[at + 1:]:
                    r.remove(sib)
                idx = list(p._p).index(r)
                p._p.insert(idx + 1, new_run)
                return True
            pos += len(t)
        return True

    def _wrap_span(p, s, e, anchor):
        """Bungkus rentang [s,e) p.text dalam hyperlink internal.

        Invarian keras: teks paragraf tak boleh berubah; bila berubah,
        paragraf dipulihkan dari snapshot dan False dikembalikan.
        """
        import copy as _c
        before_text = p.text
        before_xml = _c.deepcopy(p._p)
        try:
            # 1. peta seq; tolak bila span menyentuh unit atomik
            mapped = _para_map(p)
            if mapped[0] is None or mapped[0] != before_text:
                return False
            _, seq = mapped
            pos = 0
            for (t, r, _nd) in seq:
                if pos < e and pos + len(t) > s and r is None:
                    return False
                pos += len(t)
            # 2. belah di e lalu s (kanan dulu agar offset kiri valid)
            _split_seq(p, seq, e)
            mapped2 = _para_map(p)
            if mapped2[0] is None:
                raise RuntimeError('map-e')
            _, seq = mapped2
            _split_seq(p, seq, s)
            mapped3 = _para_map(p)
            if mapped3[0] is None:
                raise RuntimeError('map-s')
            _, seq = mapped3
            # 3. kumpulkan run langsung yg sepenuhnya di dalam [s,e)
            pos = 0
            inside = []
            for (t, r, _nd) in seq:
                if r is not None and s <= pos and pos + len(t) <= e and len(t) > 0:
                    if not inside or inside[-1] is not r:
                        inside.append(r)
                pos += len(t)
            if not inside:
                return False
            # verifikasi cakupan persis
            covered = before_text[s:e]
            got = ''
            for r in inside:
                for n in r.iterfind('.//w:t', namespaces={'w': W}):
                    got += n.text or ''
                got += '\t' * len(r.findall(qn('w:tab')))
            if got != covered:
                return False
            h = OxmlElement('w:hyperlink')
            h.set(qn('w:anchor'), anchor)
            h.set(qn('w:history'), '1')
            idx = list(p._p).index(inside[0])
            for r in inside:
                h.append(r)
            p._p.insert(idx, h)
            if p.text != before_text:
                p._p.getparent().replace(p._p, before_xml)
                return False
            return True
        except Exception:
            try:
                p._p.getparent().replace(p._p, before_xml)
            except Exception:
                pass
            return False

    # Susun pola per kunci (terpanjang dulu agar multi-cite menang)
    matchers = []
    seg_matchers = []
    for key, (author_raw, year) in aux_map.items():
        if key not in ref_bookmarks:
            continue
        au = _author_regex(author_raw)
        multiword = (' ' in author_raw.replace('~', ' ').strip()) or ('et al' in author_raw.lower())
        matchers.append((key, re.compile(r'\(\s*' + au + r'\s*,\s*' + year + r'\s*\)'), 'paren'))
        matchers.append((key, re.compile(au + r'\s*\(\s*' + year + r'\s*\)'), 'narr'))
        if multiword:
            matchers.append((key, re.compile(au + r'\s*,\s*' + year), 'bare'))
        # segmen di dalam grup multi-sitasi "(A, 2000; B, 2010)": semua kunci
        seg_matchers.append((key, re.compile(au + r'\s*,\s*' + year)))
    matchers.sort(key=lambda m: -len(m[1].pattern))
    seg_matchers.sort(key=lambda m: -len(m[1].pattern))
    paren_group_rx = re.compile(r'\([^()]{2,300}\)')

    all_paras = list(doc.paragraphs)
    for tbl in doc.tables:
        for row in tbl.rows:
            for cell in row.cells:
                all_paras.extend(cell.paragraphs)

    n_linked = 0
    for idx, p in enumerate(all_paras):
        if dp_idx is not None and idx < len(paras) and idx >= dp_idx and p in paras:
            continue
        try:
            st = p.style.name
        except Exception:
            st = ''
        if st.startswith(('TOC', 'Heading')):
            continue
        if 'w:fldChar' in p._p.xml:
            continue
        # Anti-self-link: lewati entri DP (sudah ber-bookmark Ref_*) agar pola
        # naratif korporat ("PriceCharting (2024)") di awal entri tidak menaut
        # ke bookmark dirinya sendiri — Word COM menghapus bookmark yang
        # menaungi hyperlink internal ke dirinya (orphan Ref_*).
        _has_dp_bm = False
        for _el in p._p.iter():
            if _el.tag == qn('w:bookmarkStart') and (_el.get(qn('w:name')) or '').startswith('Ref_'):
                _has_dp_bm = True
                break
        if _has_dp_bm:
            continue
        text = p.text
        if not text or '(' not in text and 'et al' not in text:
            # tetap izinkan bare multiword tanpa paren
            if not re.search(r'et al\.| dan \d{4}| and \d{4}', text):
                continue
        spans = []
        used = [False] * len(text)
        for key, rx, _kind in matchers:
            for m in rx.finditer(text):
                s, e = m.span()
                if any(used[s:e]):
                    continue
                for i in range(s, e):
                    used[i] = True
                spans.append((s, e, key))
        # segmen multi-sitasi: pecah grup "(...)" per ';' lalu cocokkan per kunci
        for g in paren_group_rx.finditer(text):
            gs, ge = g.span()
            if all(used[gs:ge]):
                continue
            for seg in g.group(0)[1:-1].split(';'):
                seg = seg.strip()
                if not seg:
                    continue
                for key, rx in seg_matchers:
                    m = rx.search(seg)
                    if not m:
                        continue
                    # offset absolut eksak dalam teks paragraf
                    base = gs + 1
                    rel = g.group(0)[1:-1].find(seg)
                    s = base + rel + seg.find(m.group(0))
                    e = s + len(m.group(0))
                    if e > len(text) or any(used[s:e]):
                        continue
                    if text[s:e] != m.group(0):
                        continue
                    for i in range(s, e):
                        used[i] = True
                    spans.append((s, e, key))
                    break
        if not spans:
            continue
        for s, e, key in sorted(spans, reverse=True):
            if _wrap_span(p, s, e, ref_bookmarks[key]):
                n_linked += 1
    print('[*] Sitasi hyperlink: %d tautan ke Daftar Pustaka.' % n_linked)
    return n_linked


def add_hyperlink(paragraph, url, text, color="0563C1", underline=True):
    """Adds an active, clickable hyperlink to a paragraph in python-docx using OpenXML."""
    try:
        import docx.opc.constants
        part = paragraph.part
        r_id = part.relate_to(url, docx.opc.constants.RELATIONSHIP_TYPE.HYPERLINK, is_external=True)

        hyperlink = parse_xml(f'<w:hyperlink xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" r:id="{r_id}" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"/>')
        new_run = parse_xml(f'<w:r xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"/>')
        rPr = parse_xml(f'<w:rPr xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"/>')

        if color:
            c = parse_xml(f'<w:color xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" w:val="{color}"/>')
            rPr.append(c)
        if underline:
            u = parse_xml(f'<w:u xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" w:val="single"/>')
            rPr.append(u)

        rFonts = parse_xml(f'<w:rFonts xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" w:ascii="Times New Roman" w:hAnsi="Times New Roman"/>')
        rPr.append(rFonts)
        sz = parse_xml(f'<w:sz xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" w:val="24"/>')
        rPr.append(sz)

        new_run.append(rPr)
        text_node = parse_xml(f'<w:t xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">{text}</w:t>')
        new_run.append(text_node)
        hyperlink.append(new_run)
        paragraph._p.append(hyperlink)
        return hyperlink
    except Exception as e:
        # Fallback to standard styled run if XML fails
        r = paragraph.add_run(text)
        r.font.name = "Times New Roman"
        r.font.size = Pt(12)
        r.font.underline = True
        return r


def build_daftar_pustaka(doc, content):
    """Builds FEB UKRIDA 2023 compliant bibliography with 1.25cm hanging indent without numbering.

    Mengembalikan daftar paragraf entri (urutan = urutan .bbl) untuk bookmark.
    """
    built = []
    lines = content.split('\n')
    for line in lines:
        line_str = line.strip()
        if not line_str or line_str.startswith('#') or line_str in ('---', '***'):
            continue

        # Strip any leading numbers or bullets (e.g. "1. ", "12. ", "- ", "• ")
        line_str = re.sub(r'^\d+[\.\)]\s*', '', line_str)
        line_str = re.sub(r'^[\*\-•]\s*', '', line_str)
        line_str = line_str.strip()

        if not line_str:
            continue

        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p.paragraph_format.line_spacing = 1.15
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(6)
        p.paragraph_format.left_indent = Cm(1.25)
        p.paragraph_format.first_line_indent = Cm(-1.25)

        clean_bib = clean_academic_text(line_str)

        # Detect URL in the bibliography entry (e.g. https://...)
        url_match = re.search(r'(https?://[^\s<>"]+)', clean_bib)
        if url_match:
            url = url_match.group(1).rstrip('.')
            prefix = clean_bib[:url_match.start()].rstrip()
            parse_markdown_runs(p, prefix)
            p.add_run(" ")
            add_hyperlink(p, url, url, color="0563C1", underline=True)
            suffix = clean_bib[url_match.end():].strip()
            if suffix:
                parse_markdown_runs(p, " " + suffix)
        else:
            parse_markdown_runs(p, clean_bib)
        built.append(p)
    return built


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description="Build FEB UKRIDA Proposal DOCX")
    parser.add_argument(
        "--no-chapter3",
        action="store_true",
        help="Skip Bab 3 (Metode Penelitian) — output: Proposal_Arthur_NoBab3.docx"
    )
    parser.add_argument(
        "--without-frontmatter",
        action="store_true",
        help=(
            "Lewati 6 halaman formal frontmatter (Pernyataan, Persetujuan, "
            "Pengesahan, Kata Pengantar, Abstrak, Abstract). "
            "Default: DENGAN frontmatter (terintegrasi penuh sesuai naskah master)."
        )
    )
    args = parser.parse_args()
    build_full_proposal(skip_chapter3=args.no_chapter3,
                        skip_frontmatter=args.without_frontmatter)
