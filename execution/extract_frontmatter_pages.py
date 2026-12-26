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
    make_run_pure_black(p_l.add_run("\n\nMeterai\nRp10.000\n\n"), "Times New Roman", Pt(10), italic=True)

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
        (tbl_apv.rows[2].cells[0], "Dr. Fredella Colline, S.E., M.M., CFP\u00ae, PFM, CHCP-A\n", "NIDN: _________________"),
        (tbl_apv.rows[2].cells[1], "Rita Amelinda, S.E., M.M.\n", "NIDN: _________________"),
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

    add_body_paragraph(doc, "Telah dipertahankan di hadapan Tim Penguji Tugas Akhir Program Studi S1 Manajemen Fakultas Ekonomi dan Bisnis Universitas Kristen Krida Wacana pada:", indent=False)

    p_tgl = doc.add_paragraph()
    p_tgl.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p_tgl.paragraph_format.space_before = Pt(4)
    p_tgl.paragraph_format.space_after = Pt(8)
    p_tgl.paragraph_format.first_line_indent = Cm(0)
    make_run_pure_black(p_tgl.add_run("Hari / Tanggal Sidang: _________________, _________________ 2026"), "Times New Roman", Pt(12), bold=True)

    tbl_penguji = doc.add_table(rows=3, cols=3)
    tbl_penguji.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_col_widths_fixed(tbl_penguji, [Cm(4.8), Cm(5.7), Cm(3.5)])
    remove_table_borders(tbl_penguji)

    examiner_rows = [
        ("1. Ketua Penguji", "_________________________\nNIDN: _________________", "( _________________ )"),
        ("2. Penguji I (Dosen Pembimbing)", "Dr. Fredella Colline, S.E., M.M., CFP\u00ae, PFM, CHCP-A\nNIDN: _________________", "( _________________ )"),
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

    out = OUT_DIR / "03_Halaman_Pengesahan_Penguji.docx"
    doc.save(str(out))
    print(f"[OK] {out.name}")
    return out


def build_03b_publikasi():
    doc = _new_doc()
    add_frontmatter_heading(doc, "PERNYATAAN PERSETUJUAN PUBLIKASI KARYA TUGAS AKHIR", page_break=False)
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
    make_run_pure_black(p_jpub.add_run(JUDUL), "Times New Roman", Pt(11), bold=True)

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

    out = OUT_DIR / "03b_Pernyataan_Persetujuan_Publikasi.docx"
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
    h_abs.paragraph_format.space_after = Pt(0)
    h_abs.paragraph_format.line_spacing = 1.0

    p_j4 = doc.add_paragraph()
    p_j4.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_j4.paragraph_format.space_before = Pt(0)
    p_j4.paragraph_format.space_after = Pt(0)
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
        "Penelitian ini menguji keterkaitan asosiatif *hedonic motivation*, *desire for completeness*, dan *speculative motive* terhadap *impulsive buying* *booster pack* kartu Pok\u00e9mon *Trading Card Game* (TCG) fisik resmi berbahasa Indonesia di Jakarta Barat serta peran moderasi *self-control*.",
        "Penelitian survei *cross-sectional* kuantitatif asosiatif (*purposive sampling*) ini menyasar WNI berusia minimal 17 tahun di Jakarta Barat yang membeli *booster pack* resmi dalam 12 bulan terakhir. Dari 341 respons mentah (8–23 Desember 2026), 8 tidak lolos penyaringan sehingga diperoleh sampel utama *N* = 333 (melampaui ambang 111 menurut Green, 1991) dan sub-sampel sensitivitas *N* = 303 tanpa 30 kontradiksi S4–P4, yang dianalisis via *Moderated Regression Analysis* (MRA) dua tahap *mean-centered* (Aiken & West, 1991; Hayes, 2018) dengan galat baku robust HC3 dan uji ketahanan *Weighted Least Squares* (WLS).",
        "Seluruh 27 butir menunjukkan korelasi skor butir-total signifikan (*p* < 0,001) serta konsistensi internal memadai pada sampel utama (α ≥ 0,899), bebas multikolinearitas (VIF ≤ 1,092), tidak melanggar asumsi normalitas (Shapiro-Wilk *p* = 0,113) maupun homoskedastisitas (Breusch-Pagan *p* = 0,656; Glejser *p* = 0,716), meskipun validitas diskriminan tidak terkonfirmasi (analisis paralel menyarankan 4 faktor; butir *X*3 dan *X*2 belum melalui validasi pengembangan skala formal CVI). Meskipun blok kuadratik tidak signifikan (*p* = 0,236), Ramsey RESET signifikan (*p* < 0,001) mengindikasikan potensi salah spesifikasi bentuk fungsional yang belum teratasi blok kuadratik, HC3, maupun WLS, sehingga model linear ditafsirkan sebagai aproksimasi orde pertama. Model 1 mencapai *R*² = 0,5539; penambahan blok interaksi pada Model 2 menaikkan *R*² menjadi 0,6589 (*Adjusted R*² = 0,6515; Δ*R*² = 0,1049; *F*(3, 325) = 33,323; *p* < 0,001). Secara parsial, *hedonic motivation* (*b* = 0,467; *p* < 0,001) dan *speculative motive* (*b* = 0,315; *p* < 0,001) berasosiasi positif signifikan dengan *impulsive buying*, sedangkan *desire for completeness* tidak signifikan (*b* = −0,013; *p* = 0,708). *Self-control* melemahkan kaitan *hedonic motivation* (*b* = −0,159; *p* OLS = 0,0001; *p* HC3 < 0,001) dan *speculative motive* (*b* = −0,342; *p* < 0,001), hingga tidak lagi signifikan pada kendali diri tinggi (+1 SD), namun belum memoderasi jalur *desire for completeness* (*b* = −0,032; *p* OLS = 0,463; *p* HC3 = 0,406).",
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
        "This study examines the associations of hedonic motivation, desire for completeness, and speculative motive with impulsive buying of official Indonesian physical Pok\u00e9mon Trading Card Game (Pok\u00e9mon TCG) booster packs in West Jakarta, and evaluates the moderating role of self-control.",
        "Using an associative quantitative cross-sectional survey (purposive sampling), primary data were collected from Indonesian citizens aged 17+ residing or transacting in West Jakarta who bought official booster packs within 12 months. From 341 raw entries (Dec 8–23, 2026), screening removed 8 non-eligible rows, leaving N = 333 primary respondents (exceeding the minimum 111-respondent threshold; Green, 1991) plus an N = 303 sensitivity subsample excluding 30 S4–P4 contradictions, analyzed via two-stage mean-centered Moderated Regression Analysis (MRA) with HC3 robust standard errors and WLS.",
        "All 27 items demonstrated significant item-total correlations (p < 0.001) and adequate internal consistency in the primary sample (α ≥ 0.899), with no multicollinearity (VIF ≤ 1.092) and no violation of residual normality (Shapiro-Wilk p = 0.113) or homoscedasticity (Breusch-Pagan p = 0.656; Glejser p = 0.716), though discriminant validity remains unconfirmed (parallel analysis suggested 4 factors, and X3 and X2 lacked formal CVI scale validation); although quadratic blocks were non-significant (p = 0.236), Ramsey RESET (p < 0.001) indicates potential functional-form misspecification in the linear model not resolved by quadratic terms, HC3, or WLS, so the linear MRA is interpreted as a first-order approximation. Model 1 achieved R² = 0.5539, and adding the interaction block in Model 2 raised R² to 0.6589 (Adjusted R² = 0.6515; ΔR² = 0.1049; F(3, 325) = 33.323; p < 0.001). Hedonic motivation (b = 0.467; p < 0.001) and speculative motive (b = 0.315; p < 0.001) were positively associated with impulsive buying, whereas desire for completeness showed no significant direct association (b = −0.013; p = 0.708). Self-control statistically attenuated both hedonic motivation (b = −0.159, p OLS = 0.0001, p HC3 < 0.001) and speculative motive (b = −0.342, p < 0.001), while no moderation evidence was found for desire for completeness (b = −0.032, p OLS = 0.463, p HC3 = 0.406). Overall, stronger self-control dampens hedonic impulses and statistically attenuates speculative tendencies to non-significance at high levels (+1 SD).",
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
        ("Dosen Pembimbing", "(Dr. Fredella Colline, S.E., M.M., CFP\u00ae, PFM, CHCP-A)", "NIDN: _________________"),
    ]):
        cell = tbl_abs_sig.rows[0].cells[c_idx]
        set_cell_margins(cell, top=0, bottom=0, left=0, right=0)
        p_s = cell.paragraphs[0]
        p_s.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p_s.paragraph_format.space_before = Pt(4)
        p_s.paragraph_format.space_after = Pt(0)
        p_s.paragraph_format.line_spacing = 1.0
        p_s.paragraph_format.first_line_indent = Cm(0)
        make_run_pure_black(p_s.add_run(f"{role_lbl}\n"), "Times New Roman", Pt(12))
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
    build_03b_publikasi()
    build_04_kata_pengantar()
    build_05_abstrak()
    build_06_abstract()

    print(f"\n[DONE] 7 file frontmatter berhasil dibuat di:\n  {OUT_DIR}")
