r"""
extract_frontmatter_pages.py
Mengekstrak 6 halaman frontmatter dari naskah utama menjadi file DOCX individual
di folder 01_Lembar_Persetujuan_Proposal/.

Output:
  01_Pernyataan_Keaslian.docx
  02_Halaman_Persetujuan.docx
  03_Halaman_Pengesahan_Penguji.docx
  04_Kata_Pengantar.docx
  05_Abstrak_Indonesia.docx
  06_Abstract_English.docx
"""

import sys
import os
from pathlib import Path
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import parse_xml, OxmlElement
from docx.oxml.ns import nsdecls, qn

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8', errors='replace')

# ---------------------------------------------------------------------------
# Import helpers dari build_proposal_word.py (re-use, hindari duplikasi)
# ---------------------------------------------------------------------------
script_dir = Path(__file__).resolve().parent
sys.path.insert(0, str(script_dir))

from build_proposal_word import (
    make_run_pure_black,
    add_body_paragraph,
    add_frontmatter_heading,
    parse_markdown_runs,
    set_col_widths_fixed,
    remove_table_borders,
    set_cell_margins,
    build_formal_approval_sheets,
    _setup_doc_base_styles,
)


# ---------------------------------------------------------------------------
# Path resolution
# ---------------------------------------------------------------------------
BASE_DIR = script_dir.parent / "01_Naskah_Utama"
OUT_DIR = BASE_DIR / "01_Lembar_Persetujuan_Proposal"
OUT_DIR.mkdir(exist_ok=True)


# ---------------------------------------------------------------------------
# Helper: buat dokumen baru dengan layout FEB UKRIDA 2023
# ---------------------------------------------------------------------------
def _new_doc():
    doc = Document()
    _setup_doc_base_styles(doc)
    sec = doc.sections[0]
    sec.page_width = Cm(21.0)
    sec.page_height = Cm(29.7)
    sec.top_margin = Cm(3.0)
    sec.bottom_margin = Cm(3.0)
    sec.left_margin = Cm(4.0)
    sec.right_margin = Cm(3.0)
    return doc


# Data identitas mahasiswa (re-used across pages)
ID_DATA = [
    ("Nama Mahasiswa", ":", "Arthur Reezan"),
    ("NIM",            ":", "312023002"),
    ("Program Studi",  ":", "Program Studi S1 Manajemen"),
    ("Konsentrasi",    ":", "Manajemen Keuangan"),
]
COL_ID_WIDTHS = [Cm(3.8), Cm(0.4), Cm(9.8)]

JUDUL = (
    "\u201cPENGARUH HEDONIC MOTIVATION, DESIRE FOR COMPLETENESS, "
    "DAN SPECULATIVE MOTIVE TERHADAP IMPULSIVE BUYING BOOSTER PACK "
    "KARTU POK\u00c9MON TCG DENGAN SELF-CONTROL SEBAGAI VARIABEL MODERASI "
    "(STUDI PADA KONSUMEN DI JAKARTA BARAT)\u201d"
)


# ---------------------------------------------------------------------------
# 1. Pernyataan Keaslian Karya Tugas Akhir
# ---------------------------------------------------------------------------
def build_01_pernyataan():
    doc = _new_doc()
    add_frontmatter_heading(doc, "PERNYATAAN KEASLIAN KARYA TUGAS AKHIR", page_break=False)
    add_body_paragraph(doc, "Saya mahasiswa Universitas Kristen Krida Wacana:", indent=False)

    tbl_id = doc.add_table(rows=4, cols=3)
    tbl_id.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_col_widths_fixed(tbl_id, COL_ID_WIDTHS)
    remove_table_borders(tbl_id)
    for row_idx, (c1, c2, c3) in enumerate(ID_DATA):
        row = tbl_id.rows[row_idx]
        for c_idx, val in enumerate([c1, c2, c3]):
            cell = row.cells[c_idx]
            set_cell_margins(cell, top=20, bottom=20, left=0 if c_idx == 0 else 40, right=40)
            p = cell.paragraphs[0]
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(0)
            p.paragraph_format.line_spacing = 1.15
            p.paragraph_format.first_line_indent = Cm(0)
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER if c_idx == 1 else WD_ALIGN_PARAGRAPH.LEFT
            make_run_pure_black(p.add_run(val), "Times New Roman", Pt(12), bold=(c_idx == 2))

    add_body_paragraph(doc, "Dengan ini menyatakan dengan sesungguhnya bahwa Tugas Akhir yang berjudul:", indent=False)

    p_j = doc.add_paragraph()
    p_j.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_j.paragraph_format.space_before = Pt(6)
    p_j.paragraph_format.space_after = Pt(6)
    p_j.paragraph_format.line_spacing = 1.15
    p_j.paragraph_format.first_line_indent = Cm(0)
    make_run_pure_black(p_j.add_run(JUDUL), "Times New Roman", Pt(11), bold=True)

    add_body_paragraph(doc, "adalah:", indent=False)

    points = [
        "Benar-benar hasil karya saya sendiri, bukan merupakan jiplakan, plagiarisme, fabrikasi, atau tiruan dari karya tulis ilmiah orang lain yang pernah diajukan untuk memperoleh gelar akademik di perguruan tinggi manapun.",
        "Seluruh kutipan, data, dan rujukan ilmiah yang digunakan dalam naskah ini telah dicantumkan sumbernya secara jelas dan lengkap sesuai dengan kaidah penulisan ilmiah yang berlaku di Universitas Kristen Krida Wacana.",
        "Apabila di kemudian hari terbukti bahwa pernyataan ini tidak benar atau ditemukan indikasi plagiarisme, saya bersedia menerima sanksi akademik yang berlaku sesuai dengan peraturan perundang-undangan dan ketentuan di lingkungan Universitas Kristen Krida Wacana.",
    ]
    for idx, pt_text in enumerate(points):
        p_pt = doc.add_paragraph()
        p_pt.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p_pt.paragraph_format.left_indent = Cm(1.25)
        p_pt.paragraph_format.first_line_indent = Cm(-0.63)
        p_pt.paragraph_format.space_before = Pt(0)
        p_pt.paragraph_format.space_after = Pt(4)
        p_pt.paragraph_format.line_spacing = 1.15
        make_run_pure_black(p_pt.add_run(f"{idx+1}.  "), "Times New Roman", Pt(12), bold=True)
        make_run_pure_black(p_pt.add_run(pt_text), "Times New Roman", Pt(12))

    tbl_sig = doc.add_table(rows=1, cols=2)
    tbl_sig.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_col_widths_fixed(tbl_sig, [Cm(7.0), Cm(7.0)])
    remove_table_borders(tbl_sig)

    p_l = tbl_sig.rows[0].cells[0].paragraphs[0]
    p_l.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_l.paragraph_format.space_before = Pt(24)
    p_l.paragraph_format.first_line_indent = Cm(0)
    make_run_pure_black(p_l.add_run("\n\n[ Materai Rp10.000 ]\n\n"), "Times New Roman", Pt(10), italic=True)

    p_r = tbl_sig.rows[0].cells[1].paragraphs[0]
    p_r.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_r.paragraph_format.space_before = Pt(12)
    p_r.paragraph_format.line_spacing = 1.15
    p_r.paragraph_format.first_line_indent = Cm(0)
    make_run_pure_black(p_r.add_run("Jakarta,                  2026\nYang membuat pernyataan,\n\n\n\n\n"), "Times New Roman", Pt(12))
    make_run_pure_black(p_r.add_run("Arthur Reezan\n"), "Times New Roman", Pt(12), bold=True)
    make_run_pure_black(p_r.add_run("NIM: 312023002"), "Times New Roman", Pt(12))

    out = OUT_DIR / "01_Pernyataan_Keaslian.docx"
    doc.save(str(out))
    print(f"[OK] {out.name}")
    return out


# ---------------------------------------------------------------------------
# 2. Halaman Persetujuan Tugas Akhir
# ---------------------------------------------------------------------------
def build_02_persetujuan():
    doc = _new_doc()
    add_frontmatter_heading(doc, "HALAMAN PERSETUJUAN TUGAS AKHIR", page_break=False)
    add_body_paragraph(doc, "Tugas Akhir ini diajukan oleh:", indent=False)

    tbl_per = doc.add_table(rows=4, cols=3)
    tbl_per.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_col_widths_fixed(tbl_per, COL_ID_WIDTHS)
    remove_table_borders(tbl_per)
    for row_idx, (c1, c2, c3) in enumerate(ID_DATA):
        row = tbl_per.rows[row_idx]
        for c_idx, val in enumerate([c1, c2, c3]):
            cell = row.cells[c_idx]
            set_cell_margins(cell, top=20, bottom=20, left=0 if c_idx == 0 else 40, right=40)
            p = cell.paragraphs[0]
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(0)
            p.paragraph_format.line_spacing = 1.15
            p.paragraph_format.first_line_indent = Cm(0)
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER if c_idx == 1 else WD_ALIGN_PARAGRAPH.LEFT
            make_run_pure_black(p.add_run(val), "Times New Roman", Pt(12), bold=(c_idx == 2))

    p_j2 = doc.add_paragraph()
    p_j2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_j2.paragraph_format.space_before = Pt(12)
    p_j2.paragraph_format.space_after = Pt(12)
    p_j2.paragraph_format.line_spacing = 1.15
    p_j2.paragraph_format.first_line_indent = Cm(0)
    make_run_pure_black(p_j2.add_run(JUDUL), "Times New Roman", Pt(11), bold=True)

    add_body_paragraph(doc, "Telah disetujui untuk diajukan dalam Sidang Tugas Akhir Program Studi S1 Manajemen Fakultas Ekonomi dan Bisnis Universitas Kristen Krida Wacana.", indent=False)

    tbl_apv = doc.add_table(rows=3, cols=2)
    tbl_apv.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_col_widths_fixed(tbl_apv, [Cm(7.0), Cm(7.0)])
    remove_table_borders(tbl_apv)

    for cell, title in [
        (tbl_apv.rows[0].cells[0], "Menyetujui,\nDosen Pembimbing"),
        (tbl_apv.rows[0].cells[1], "Mengetahui,\nKetua Program Studi S1 Manajemen"),
    ]:
        set_cell_margins(cell, top=0, bottom=0, left=20, right=20)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(12)
        p.paragraph_format.space_after = Pt(0)
        p.paragraph_format.line_spacing = 1.15
        p.paragraph_format.first_line_indent = Cm(0)
        make_run_pure_black(p.add_run(title), "Times New Roman", Pt(12))

    for cell in [tbl_apv.rows[1].cells[0], tbl_apv.rows[1].cells[1]]:
        set_cell_margins(cell, top=0, bottom=0, left=20, right=20)
        p = cell.paragraphs[0]
        p.paragraph_format.space_before = Pt(55)
        p.paragraph_format.space_after = Pt(0)
        p.paragraph_format.line_spacing = 1.0

    for cell, name, nidn in [
        (tbl_apv.rows[2].cells[0], "Dr. Fredella Colline, S.E., M.M., CFP\u00ae, PFM, CHCP-A\n", "NIDN: [NIDN_DOSEN]"),
        (tbl_apv.rows[2].cells[1], "Rita Amelinda, S.E., M.M.\n", "NIDN: [NIDN_KAPRODI]"),
    ]:
        set_cell_margins(cell, top=0, bottom=0, left=20, right=20)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(0)
        p.paragraph_format.line_spacing = 1.15
        p.paragraph_format.first_line_indent = Cm(0)
        make_run_pure_black(p.add_run(name), "Times New Roman", Pt(12), bold=True)
        make_run_pure_black(p.add_run(nidn), "Times New Roman", Pt(12))

    out = OUT_DIR / "02_Halaman_Persetujuan.docx"
    doc.save(str(out))
    print(f"[OK] {out.name}")
    return out


# ---------------------------------------------------------------------------
# 3. Halaman Pengesahan Tim Penguji Tugas Akhir
# ---------------------------------------------------------------------------
def build_03_pengesahan():
    doc = _new_doc()
    add_frontmatter_heading(doc, "HALAMAN PENGESAHAN TIM PENGUJI TUGAS AKHIR", page_break=False)
    add_body_paragraph(doc, "Tugas Akhir yang berjudul:", indent=False)

    p_j3 = doc.add_paragraph()
    p_j3.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_j3.paragraph_format.space_before = Pt(6)
    p_j3.paragraph_format.space_after = Pt(6)
    p_j3.paragraph_format.line_spacing = 1.15
    p_j3.paragraph_format.first_line_indent = Cm(0)
    make_run_pure_black(p_j3.add_run(JUDUL), "Times New Roman", Pt(11), bold=True)

    add_body_paragraph(doc, "Telah dipertahankan di hadapan Tim Penguji Tugas Akhir Program Studi S1 Manajemen Fakultas Ekonomi dan Bisnis Universitas Kristen Krida Wacana pada tanggal yang ditetapkan dan dinyatakan telah memenuhi syarat kelayakan.", indent=False)

    tbl_penguji = doc.add_table(rows=2, cols=2)
    tbl_penguji.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_col_widths_fixed(tbl_penguji, [Cm(7.0), Cm(7.0)])
    remove_table_borders(tbl_penguji)

    entries = [
        (tbl_penguji.rows[0].cells[0], "Ketua Tim Penguji\n\n\n\n\n_________________________\n", "NIDN: _________________"),
        (tbl_penguji.rows[0].cells[1], "Anggota Penguji 1\n\n\n\n\n_________________________\n", "NIDN: _________________"),
        (tbl_penguji.rows[1].cells[0], "Anggota Penguji 2 / Pembimbing\n\n\n\n\nDr. Fredella Colline, S.E., M.M.\n", "NIDN: [NIDN_DOSEN]"),
        (tbl_penguji.rows[1].cells[1], "Mengetahui,\nKetua Program Studi S1 Manajemen\n\n\n\n\nRita Amelinda, S.E., M.M.\n", "NIDN: [NIDN_KAPRODI]"),
    ]
    for cell, title_text, nidn_text in entries:
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.line_spacing = 1.15
        p.paragraph_format.first_line_indent = Cm(0)
        p.paragraph_format.space_before = Pt(6) if "Ketua Tim" in title_text or "Anggota Penguji 1" in title_text else Pt(12)
        make_run_pure_black(p.add_run(title_text), "Times New Roman", Pt(12), bold=True)
        make_run_pure_black(p.add_run(nidn_text), "Times New Roman", Pt(12))

    out = OUT_DIR / "03_Halaman_Pengesahan_Penguji.docx"
    doc.save(str(out))
    print(f"[OK] {out.name}")
    return out


# ---------------------------------------------------------------------------
# 4. Kata Pengantar
# ---------------------------------------------------------------------------
def build_04_kata_pengantar():
    doc = _new_doc()
    add_frontmatter_heading(doc, "KATA PENGANTAR", page_break=False)

    add_body_paragraph(doc, "Puji dan syukur penulis panjatkan ke hadirat Tuhan Yang Maha Esa atas limpahan kasih, rahmat, dan karunia-Nya, sehingga tugas akhir berjudul **\u201cPENGARUH HEDONIC MOTIVATION, DESIRE FOR COMPLETENESS, DAN SPECULATIVE MOTIVE TERHADAP IMPULSIVE BUYING BOOSTER PACK KARTU POK\u00c9MON TCG DENGAN SELF-CONTROL SEBAGAI VARIABEL MODERASI (STUDI PADA KONSUMEN DI JAKARTA BARAT)\u201d** ini dapat diselesaikan dengan baik sebagai salah satu syarat memperoleh gelar Sarjana Manajemen pada Program Studi S1 Manajemen, Konsentrasi Manajemen Keuangan, Fakultas Ekonomi dan Bisnis, Universitas Kristen Krida Wacana (UKRIDA).")
    add_body_paragraph(doc, "Dalam proses penyusunan tugas akhir ini, penulis menerima bimbingan, arahan akademis, dan dorongan moral yang sangat berharga. Rasa hormat dan terima kasih mendalam penulis sampaikan kepada:")

    kp_points = [
        "Dr. Fredella Colline, S.E., M.M., CFP\u00ae, PFM, CHCP-A, selaku Dosen Pembimbing Tugas Akhir, atas ketelitian, kesabaran, bimbingan kritis, dan dedikasi luar biasa dalam membimbing penyusunan tugas akhir ini hingga selesai.",
        "Rita Amelinda, S.E., M.M., selaku Ketua Program Studi S1 Manajemen FEB UKRIDA, atas arahan administratif dan bimbingan akademik yang senantiasa memudahkan studi penulis.",
        "Bapak dan Ibu Tim Penguji Tugas Akhir, atas kesediaan menguji serta masukan kritis yang konstruktif demi penyempurnaan naskah penelitian ini.",
        "Seluruh Dosen dan Staf Pengajar FEB UKRIDA, atas ilmu pengetahuan analisis keuangan dan integritas etika profesional yang telah dibagikan selama masa perkuliahan.",
        "Kedua Orang Tua dan Keluarga Tercinta, atas doa tiada henti, kasih sayang, dan pengorbanan tulus yang menjadi sumber kekuatan utama bagi penulis.",
        "Rekan-rekan Mahasiswa Manajemen FEB UKRIDA Angkatan 2023, atas diskusi ilmiah, motivasi, dan persahabatan erat selama masa studi.",
        "Komunitas Kolektor dan Pemain Pok\u00e9mon TCG di Jakarta Barat dan Indonesia, atas partisipasi dan dinamika empiris pasar kartu hobi di lapangan.",
    ]
    for idx, kpt in enumerate(kp_points):
        p_kp = doc.add_paragraph()
        p_kp.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p_kp.paragraph_format.left_indent = Cm(1.25)
        p_kp.paragraph_format.first_line_indent = Cm(-0.63)
        p_kp.paragraph_format.space_before = Pt(0)
        p_kp.paragraph_format.space_after = Pt(3)
        p_kp.paragraph_format.line_spacing = 1.15
        make_run_pure_black(p_kp.add_run(f"{idx+1}.  "), "Times New Roman", Pt(12), bold=True)
        make_run_pure_black(p_kp.add_run(kpt), "Times New Roman", Pt(12))

    add_body_paragraph(doc, "Penulis menyadari bahwa tugas akhir ini masih memiliki keterbatasan. Segala kritik dan saran membangun sangat diharapkan demi penyempurnaan karya ilmiah selanjutnya.")

    p_tutup = doc.add_paragraph()
    p_tutup.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    p_tutup.paragraph_format.space_before = Pt(18)
    p_tutup.paragraph_format.line_spacing = 1.15
    make_run_pure_black(p_tutup.add_run("Jakarta,                  2026\nPenulis,\n\n\n\n\n"), "Times New Roman", Pt(12))
    make_run_pure_black(p_tutup.add_run("Arthur Reezan\n"), "Times New Roman", Pt(12), bold=True)
    make_run_pure_black(p_tutup.add_run("NIM: 312023002"), "Times New Roman", Pt(12))

    out = OUT_DIR / "04_Kata_Pengantar.docx"
    doc.save(str(out))
    print(f"[OK] {out.name}")
    return out


# ---------------------------------------------------------------------------
# 5. Abstrak (Bahasa Indonesia)
# ---------------------------------------------------------------------------
def build_05_abstrak():
    doc = _new_doc()
    h_abs = add_frontmatter_heading(doc, "ABSTRAK", page_break=False)
    h_abs.paragraph_format.space_after = Pt(4)

    p_j4 = doc.add_paragraph()
    p_j4.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_j4.paragraph_format.space_before = Pt(0)
    p_j4.paragraph_format.space_after = Pt(2)
    p_j4.paragraph_format.line_spacing = 1.0
    rj4 = p_j4.add_run(
        "PENGARUH HEDONIC MOTIVATION, DESIRE FOR COMPLETENESS, DAN SPECULATIVE MOTIVE "
        "TERHADAP IMPULSIVE BUYING BOOSTER PACK KARTU POK\u00c9MON TCG DENGAN SELF-CONTROL "
        "SEBAGAI VARIABEL MODERASI (STUDI PADA KONSUMEN DI JAKARTA BARAT)\n"
        "Arthur Reezan (312023002)\n"
        "Program Studi S1 Manajemen, Fakultas Ekonomi dan Bisnis, Universitas Kristen Krida Wacana\n"
        "Dosen Pembimbing: Dr. Fredella Colline, S.E., M.M., CFP\u00ae, PFM, CHCP-A"
    )
    make_run_pure_black(rj4, "Times New Roman", Pt(12), bold=True)

    for p_abs_text in [
        "Penelitian ini menguji secara empiris pengaruh *hedonic motivation*, *desire for completeness*, dan *speculative motive* terhadap *impulsive buying* *booster pack* kartu Pok\u00e9mon *Trading Card Game* (Pok\u00e9mon TCG) fisik resmi berbahasa Indonesia pada konsumen di Jakarta Barat, serta mengevaluasi peran *self-control* dalam memoderasi ketiga hubungan tersebut.",
        "Penelitian menggunakan pendekatan kuantitatif asosiatif dengan desain survei *cross-sectional* dan teknik *purposive sampling* terhadap WNI berusia minimal 17 tahun yang berdomisili atau beraktivitas di Jakarta Barat serta pernah membeli *booster pack* resmi dalam 12 bulan terakhir. Dari 328 baris respons mentah yang terkumpul, 8 respons tidak lolos penyaringan standar sehingga diperoleh sampel utama bersih sebanyak *N* = 320 responden (melampaui ambang desain minimal 111 responden menurut Green, 1991 dan Cohen, 1988), disertai sub-sampel uji sensitivitas *N* = 301 responden. Data dianalisis menggunakan *Moderated Regression Analysis* (MRA) dua tahap berbasis *mean-centering* (Aiken & West, 1991; Hayes, 2018) dengan pendamping *standard error* robust HC3 serta uji ketahanan *Weighted Least Squares* (WLS).",
        "Hasil estimasi menunjukkan seluruh butir valid dan reliabel pada sampel utama (α ≥ 0,926), bebas multikolinearitas, serta berdistribusi residual normal; uji Breusch-Pagan mengindikasikan heteroskedastisitas sehingga *standard error* robust HC3 dan estimasi WLS digunakan sebagai pelindung inferensi. Pada Model 1 aditif, *R*² = 0,4885; penambahan blok interaksi pada Model 2 meningkatkan *R*² menjadi 0,5361 (*Adjusted R*² = 0,5256; Δ*R*² = 0,0476; *F*(3, 312) = 10,662; *p* < 0,001). Secara parsial, *hedonic motivation* (*b* = 0,398), *desire for completeness* (*b* = 0,411), dan *speculative motive* (*b* = 0,277) berhubungan positif signifikan dengan *impulsive buying* (*p* < 0,001). Dari tiga jalur moderasi, *self-control* didukung sebagai moderator yang efektif melemahkan pengaruh *speculative motive* (*b* = −0,185; *p* OLS = 0,001; *p* HC3 = 0,017); moderasi pada jalur *hedonic motivation* bersifat borderline (*b* = −0,117; *p* OLS = 0,030; *p* HC3 = 0,062), sedangkan pada jalur *desire for completeness* belum terdapat bukti moderasi pada sampel ini (*b* = −0,062; *p* OLS = 0,239; *p* HC3 = 0,271). Temuan ini menegaskan bahwa penguatan kendali diri dan literasi anggaran berperan menahan dorongan spekulatif dan hedonis, sementara dorongan menutup celah koleksi bekerja konsisten lintas tingkat kontrol diri.",
    ]:
        p_abs = doc.add_paragraph()
        p_abs.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p_abs.paragraph_format.line_spacing = 1.0
        p_abs.paragraph_format.space_before = Pt(0)
        p_abs.paragraph_format.space_after = Pt(1)
        p_abs.paragraph_format.first_line_indent = Cm(1.25)
        parse_markdown_runs(p_abs, p_abs_text, base_size=Pt(12))

    p_kw = doc.add_paragraph()
    p_kw.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p_kw.paragraph_format.line_spacing = 1.0
    p_kw.paragraph_format.space_before = Pt(2)
    p_kw.paragraph_format.first_line_indent = Cm(0)
    make_run_pure_black(p_kw.add_run("Kata Kunci: "), "Times New Roman", Pt(12), bold=True)
    parse_markdown_runs(
        p_kw,
        "*Impulsive Buying*, *Hedonic Motivation*, *Desire for Completeness*, *Speculative Motive*, *Self-Control*, *Moderated Regression Analysis*, Pok\u00e9mon TCG, Jakarta Barat, Keuangan Perilaku (*Behavioral Finance*).",
        base_size=Pt(12),
    )

    out = OUT_DIR / "05_Abstrak_Indonesia.docx"
    doc.save(str(out))
    print(f"[OK] {out.name}")
    return out


# ---------------------------------------------------------------------------
# 6. Abstract (English)
# ---------------------------------------------------------------------------
def build_06_abstract():
    doc = _new_doc()
    h_abs_en = add_frontmatter_heading(doc, "ABSTRACT", page_break=False)
    h_abs_en.paragraph_format.space_after = Pt(0)
    h_abs_en.paragraph_format.line_spacing = 1.0

    p_j5 = doc.add_paragraph()
    p_j5.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_j5.paragraph_format.space_before = Pt(0)
    p_j5.paragraph_format.space_after = Pt(1)
    p_j5.paragraph_format.line_spacing = 1.0
    rj5 = p_j5.add_run(
        "THE EFFECT OF HEDONIC MOTIVATION, DESIRE FOR COMPLETENESS, AND SPECULATIVE MOTIVE "
        "ON IMPULSIVE BUYING OF POK\u00c9MON TCG BOOSTER PACKS WITH SELF-CONTROL AS A MODERATING VARIABLE "
        "(A STUDY ON CONSUMERS IN WEST JAKARTA)\n"
        "Arthur Reezan (312023002)\n"
        "Undergraduate Program in Management, Faculty of Economics and Business, UKRIDA\n"
        "Thesis Advisor: Dr. Fredella Colline, S.E., M.M., CFP\u00ae, PFM, CHCP-A"
    )
    make_run_pure_black(rj5, "Times New Roman", Pt(12), bold=True)

    for p_abs_en_text in [
        "This study empirically examines the associations of hedonic motivation, desire for completeness, and speculative motive with impulsive buying of official Indonesian physical Pok\u00e9mon Trading Card Game (Pok\u00e9mon TCG) booster packs among consumers in West Jakarta, and evaluates the moderating role of self-control.",
        "Using an associative quantitative cross-sectional survey with purposive sampling, primary data were gathered from Indonesian citizens aged 17 and above residing or transacting in West Jakarta who purchased official booster packs within the past 12 months. From 328 frozen raw entries, 8 entries failed the standard screening, yielding a clean primary sample of N = 320 respondents (exceeding the minimum design threshold of 111 respondents per Green, 1991 and Cohen, 1988) alongside an N = 301 sensitivity subsample. Data were analyzed via two-stage mean-centered Moderated Regression Analysis (MRA) (Aiken & West, 1991; Hayes, 2018) with HC3 robust standard errors and Weighted Least Squares (WLS) checks.",
        "All 27 items met validity and reliability criteria in the primary sample (α ≥ 0.926), with normal residuals and no multicollinearity; the Breusch-Pagan test indicated heteroscedasticity, so HC3 robust standard errors and WLS estimates served as the inferential safeguards. Model 1 achieved R² = 0.4885, and adding the interaction block in Model 2 raised R² to 0.5361 (Adjusted R² = 0.5256; ΔR² = 0.0476; F(3, 312) = 10.662; p < 0.001). Hedonic motivation (b = 0.398), desire for completeness (b = 0.411), and speculative motive (b = 0.277) were positively associated with impulsive buying (p < 0.001). Among the three moderation paths, self-control was supported as an effective moderator weakening the speculative-motive path (b = −0.185, p OLS = 0.001, p HC3 = 0.017); moderation on the hedonic-motivation path was borderline (b = −0.117, p OLS = 0.030, p HC3 = 0.062), while no moderation evidence was found for the desire-for-completeness path in this sample (b = −0.062, p OLS = 0.239, p HC3 = 0.271). These results highlight the role of personal budgeting discipline in curbing speculative and hedonic impulses, while the drive to close collection gaps operates consistently across self-control levels.",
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
    p_kw_en.paragraph_format.space_before = Pt(0)
    p_kw_en.paragraph_format.space_after = Pt(0)
    p_kw_en.paragraph_format.first_line_indent = Cm(0)
    make_run_pure_black(p_kw_en.add_run("Keywords: "), "Times New Roman", Pt(12), bold=True, italic=True)
    r_kw_en = p_kw_en.add_run("Impulsive Buying, Hedonic Motivation, Desire for Completeness, Speculative Motive, Self-Control, Moderated Regression Analysis, Pok\u00e9mon TCG, West Jakarta, Behavioral Finance.")
    make_run_pure_black(r_kw_en, "Times New Roman", Pt(12), italic=True)

    tbl_abs_sig = doc.add_table(rows=1, cols=2)
    tbl_abs_sig.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_col_widths_fixed(tbl_abs_sig, [Cm(3.2), Cm(10.8)])
    remove_table_borders(tbl_abs_sig)
    for c_idx, (role_lbl, name_lbl, id_lbl) in enumerate([
        ("Mahasiswa", "(Arthur Reezan)", "NIM: 312023002"),
        ("Dosen Pembimbing", "(Dr. Fredella Colline, S.E., M.M., CFP\u00ae, PFM, CHCP-A)", "NIDN: [NIDN_DOSEN]"),
    ]):
        cell = tbl_abs_sig.rows[0].cells[c_idx]
        set_cell_margins(cell, top=0, bottom=0, left=0, right=0)
        p_s = cell.paragraphs[0]
        p_s.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p_s.paragraph_format.space_before = Pt(0)
        p_s.paragraph_format.space_after = Pt(0)
        p_s.paragraph_format.line_spacing = 1.0
        p_s.paragraph_format.first_line_indent = Cm(0)
        make_run_pure_black(p_s.add_run(f"{role_lbl}\n\n"), "Times New Roman", Pt(12))
        make_run_pure_black(p_s.add_run(f"{name_lbl}\n"), "Times New Roman", Pt(12), bold=True)
        make_run_pure_black(p_s.add_run(id_lbl), "Times New Roman", Pt(12))

    out = OUT_DIR / "06_Abstract_English.docx"
    doc.save(str(out))
    print(f"[OK] {out.name}")
    return out


# ---------------------------------------------------------------------------
# Entry point
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    print("[*] Mengekstrak 6 halaman frontmatter ke file DOCX individual...")
    print(f"    Output dir: {OUT_DIR}\n")

    build_01_pernyataan()
    build_02_persetujuan()
    build_03_pengesahan()
    build_04_kata_pengantar()
    build_05_abstrak()
    build_06_abstract()

    print(f"\n[DONE] 6 file frontmatter berhasil dibuat di:\n  {OUT_DIR}")
