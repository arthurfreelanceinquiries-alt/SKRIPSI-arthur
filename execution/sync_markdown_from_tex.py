"""
Script to synchronize PROPOSAL_SKRIPSI_POKEMON_TCG.md from the validated Proposal_Arthur_PokemonTCG.tex.
Ensures publication-grade Markdown formatting matching FEB UKRIDA 2023 standards (Lampiran 10 Model B).
"""
import os
import re

def clean_latex_accents(text):
    if not text:
        return text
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
    text = re.sub(r'\\\"\{a\}|\\\"\s*a', 'ä', text)
    text = text.replace(r'{\"a}', 'ä').replace(r'\"a', 'ä')
    text = re.sub(r'\\`\{a\}|\\`\s*a', 'à', text)
    text = re.sub(r'\\`\{e\}|\\`\s*e', 'è', text)
    return text

def main():
    script_dir = os.path.dirname(os.path.abspath(__file__))
    repo_root = os.path.dirname(script_dir)
    naskah_dir = os.path.join(repo_root, "01_Naskah_Utama")

    tex_path = os.path.join(naskah_dir, "Proposal_Arthur_PokemonTCG.tex")
    bbl_path = os.path.join(naskah_dir, "Proposal_Arthur_PokemonTCG.bbl")
    md_path = os.path.join(naskah_dir, "PROPOSAL_SKRIPSI_POKEMON_TCG.md")
    aux_path = os.path.join(naskah_dir, "Proposal_Arthur_PokemonTCG.aux")

    with open(tex_path, 'r', encoding='utf-8') as f:
        tex = f.read()

    cite_dict = {}
    if os.path.exists(aux_path):
        with open(aux_path, 'r', encoding='utf-8') as f:
            aux_content = f.read()
            matches = re.findall(r'\\bibcite\{([^}]+)\}\{\{\d+\}\{(\d{4})\}\{(.*?)\}\}', aux_content)
            for key, year, author in matches:
                author = author.strip('{}')
                author = clean_latex_accents(author)
                author = author.replace('~', ' ')
                author = author.replace('et~al.', 'et al.')
                cite_dict[key] = (author, year)
    # Self-anneal 18 Sep 2026 (R3 humanisasi): aux basi (mis. sebelum xelatex+bibtex)
    # tidak memuat \bibcite sehingga sitasi bocor sebagai kunci mentah di MD/DOCX.
    # Gagal lantang di sini, jangan tulis MD rusak. Urutan wajib: xelatex -> bibtex
    # -> xelatex x2 -> sync ini -> build word.
    cited_keys = set(k.strip() for grp in re.findall(r'\\cite[ptalp]*\{([^}]+)\}', tex) for k in grp.split(','))
    if cited_keys and not cite_dict:
        raise SystemExit('FATAL: 0 \\bibcite terparse dari .aux — jalankan xelatex+bibtex+2x xelatex dulu sebelum sync.')
    missing = sorted(cited_keys - set(cite_dict))
    if missing:
        raise SystemExit('FATAL: %d kunci sitasi tanpa pemetaan author-year: %s' % (len(missing), ', '.join(missing[:8])))

    # Read bbl if available
    bbl_entries = []
    if os.path.exists(bbl_path):
        with open(bbl_path, 'r', encoding='utf-8') as f:
            bbl = f.read()
            items = re.findall(r'\\bibitem\[(.*?)\]\{(.*?)\}\s*(.*?)(?=\\bibitem|\\end\{thebibliography\}|$)', bbl, re.DOTALL)
            for label, key, content in items:
                clean_entry = re.sub(r'\\newblock\s*', ' ', content)
                clean_entry = re.sub(r'\{\\em\s+([^}]+)\}', r'*\1*', clean_entry)
                clean_entry = re.sub(r'\\emph\{([^}]+)\}', r'*\1*', clean_entry)
                clean_entry = re.sub(r'\\textbf\{([^}]+)\}', r'**\1**', clean_entry)
                clean_entry = re.sub(r'\\textit\{([^}]+)\}', r'*\1*', clean_entry)
                clean_entry = re.sub(r'\\url\{([^}]+)\}', r'\1', clean_entry)
                clean_entry = re.sub(r'\\url(https?://\S+)', r'\1', clean_entry)
                clean_entry = clean_entry.replace('~', ' ')
                clean_entry = clean_entry.replace(r'.\ ', '. ')
                clean_entry = clean_entry.replace(r'\%', '%').replace(r'\_', '_').replace(r'\&', '&')
                clean_entry = clean_entry.replace('---', '—')
                clean_entry = clean_entry.replace('--', '–')
                clean_entry = clean_latex_accents(clean_entry)
                clean_entry = clean_entry.replace('{', '').replace('}', '')
                clean_entry = re.sub(r'\s+', ' ', clean_entry).strip()
                bbl_entries.append(clean_entry)

    md_lines = []
    md_lines.append("# TUGAS AKHIR LENGKAP — UNIVERSITAS KRISTEN KRIDA WACANA")
    md_lines.append("**Fakultas Ekonomi dan Bisnis | Program Studi S1 Manajemen**  ")
    md_lines.append("**Konsentrasi:** Manajemen Keuangan  ")
    md_lines.append("**Penulis:** Arthur Reezan (NIM: 312023002)  ")
    md_lines.append("**Dosen Pembimbing:** Dr. Fredella Colline, S.E., M.M., CFP®, PFM, CHCP-A  ")
    md_lines.append("")
    md_lines.append("> **Judul Tugas Akhir:**  ")
    md_lines.append("> **PENGARUH *HEDONIC MOTIVATION*, *DESIRE FOR COMPLETENESS*, DAN *SPECULATIVE MOTIVE* TERHADAP *IMPULSIVE BUYING* BOOSTER PACK KARTU POKÉMON TCG DENGAN *SELF-CONTROL* SEBAGAI VARIABEL MODERASI (STUDI PADA KONSUMEN DI JAKARTA BARAT)**  ")
    md_lines.append(">  ")
    md_lines.append("> *Format Dokumen: Teks Lengkap Tugas Akhir BAB I–V Sesuai Buku Pedoman Penyusunan Tugas Akhir FEB UKRIDA 2023 (Lampiran 10 Model B)*")
    md_lines.append("")
    md_lines.append("---")
    md_lines.append("")
    md_lines.append("## DAFTAR ISI NASKAH TUGAS AKHIR")
    md_lines.append("")
    md_lines.append("- [HALAMAN SAMPUL / JUDUL TUGAS AKHIR](#halaman-sampul--judul-tugas-akhir)")
    md_lines.append("- [BAB I PENDAHULUAN](#bab-i-pendahuluan)")
    md_lines.append("  - [1.1 Latar Belakang Penelitian](#11-latar-belakang-penelitian)")
    md_lines.append("  - [1.2 Perumusan Masalah](#12-perumusan-masalah)")
    md_lines.append("  - [1.3 Tujuan Penelitian](#13-tujuan-penelitian)")
    md_lines.append("  - [1.4 Manfaat Penelitian](#14-manfaat-penelitian)")
    md_lines.append("    - [1.4.1 Manfaat Teoretis](#141-manfaat-teoretis)")
    md_lines.append("    - [1.4.2 Manfaat Praktis](#142-manfaat-praktis)")
    md_lines.append("- [BAB II KAJIAN PUSTAKA DAN PENGEMBANGAN HIPOTESIS](#bab-ii-kajian-pustaka-dan-pengembangan-hipotesis)")
    md_lines.append("  - [2.1 Landasan Teori](#21-landasan-teori)")
    md_lines.append("    - [2.1.1 Landasan Teoretis: Pendekatan Keuangan Perilaku (Behavioral Finance)](#211-landasan-teoretis-pendekatan-keuangan-perilaku-behavioral-finance)")
    md_lines.append("    - [2.1.2 Pendekatan Stimulus-Organism-Response (S-O-R) sebagai Lensa Konseptual](#212-pendekatan-stimulus-organism-response-s-o-r-sebagai-lensa-konseptual)")
    md_lines.append("    - [2.1.3 Psikologi Kolektor, Goal Adoption, dan Pseudo-Set Framing](#213-psikologi-kolektor-goal-adoption-dan-pseudo-set-framing)")
    md_lines.append("    - [2.1.4 Teori Regulasi Diri (Self-Regulation Theory)](#214-teori-regulasi-diri-self-regulation-theory)")
    md_lines.append("  - [2.2 Kajian Variabel Penelitian](#22-kajian-variabel-penelitian)")
    md_lines.append("    - [2.2.1 Variabel Dependen (Y): Pembelian Impulsif (Impulsive Buying)](#221-variabel-dependen-y-pembelian-impulsif-impulsive-buying)")
    md_lines.append("    - [2.2.2 Variabel Independen (X1): Motivasi Hedonis (Hedonic Motivation)](#222-variabel-independen-x1-motivasi-hedonis-hedonic-motivation)")
    md_lines.append("    - [2.2.3 Variabel Independen (X2): Hasrat Kelengkapan Koleksi (Desire for Completeness)](#223-variabel-independen-x2-hasrat-kelengkapan-koleksi-desire-for-completeness)")
    md_lines.append("    - [2.2.4 Variabel Independen (X3): Motif Spekulasi Finansial (Speculative Motive)](#224-variabel-independen-x3-motif-spekulasi-finansial-speculative-motive)")
    md_lines.append("    - [2.2.5 Variabel Moderasi (M): Kontrol Diri (Self-Control)](#225-variabel-moderasi-m-kontrol-diri-self-control)")
    md_lines.append("  - [2.3 Penelitian Sebelumnya](#23-penelitian-sebelumnya)")
    md_lines.append("  - [2.4 Pengembangan Hipotesis](#24-pengembangan-hipotesis)")
    md_lines.append("    - [2.4.1 Pengaruh Hedonic Motivation terhadap Impulsive Buying](#241-pengaruh-hedonic-motivation-terhadap-impulsive-buying)")
    md_lines.append("    - [2.4.2 Pengaruh Desire for Completeness terhadap Impulsive Buying](#242-pengaruh-desire-for-completeness-terhadap-impulsive-buying)")
    md_lines.append("    - [2.4.3 Pengaruh Speculative Motive terhadap Impulsive Buying](#243-pengaruh-speculative-motive-terhadap-impulsive-buying)")
    md_lines.append("    - [2.4.4 Pengaruh Moderasi Self-Control terhadap Hubungan Hedonic Motivation dan Impulsive Buying](#244-pengaruh-moderasi-self-control-terhadap-hubungan-hedonic-motivation-dan-impulsive-buying)")
    md_lines.append("    - [2.4.5 Pengaruh Moderasi Self-Control terhadap Hubungan Desire for Completeness dan Impulsive Buying](#245-pengaruh-moderasi-self-control-terhadap-hubungan-desire-for-completeness-dan-impulsive-buying)")
    md_lines.append("    - [2.4.6 Pengaruh Moderasi Self-Control terhadap Hubungan Speculative Motive dan Impulsive Buying](#246-pengaruh-moderasi-self-control-terhadap-hubungan-speculative-motive-dan-impulsive-buying)")
    md_lines.append("  - [2.5 Rerangka Penelitian](#25-rerangka-penelitian)")
    md_lines.append("- [BAB III METODE PENELITIAN](#bab-iii-metode-penelitian)")
    md_lines.append("  - [3.1 Jenis dan Sumber Data](#31-jenis-dan-sumber-data)")
    md_lines.append("    - [3.1.1 Batasan Penelitian dan Ruang Lingkup Operasional](#311-batasan-penelitian-dan-ruang-lingkup-operasional)")
    md_lines.append("  - [3.2 Populasi dan Sampel](#32-populasi-dan-sampel)")
    md_lines.append("    - [3.2.1 Populasi dan Identifikasi Sumber Komunitas](#321-populasi-dan-identifikasi-sumber-komunitas)")
    md_lines.append("    - [3.2.2 Sampel dan Justifikasi Kriteria Inklusi](#322-sampel-dan-justifikasi-kriteria-inklusi)")
    md_lines.append("    - [3.2.3 Prosedur Distribusi Kuesioner: Pendekatan Gabungan Dua Jalur (Daring dan Luring)](#323-prosedur-distribusi-kuesioner-pendekatan-gabungan-dua-jalur-daring-dan-luring)")
    md_lines.append("    - [3.2.4 Penentuan Ukuran Sampel](#324-penentuan-ukuran-sampel)")
    md_lines.append("    - [3.2.5 Justifikasi Komparatif Pemilihan Teknik Sampling](#325-justifikasi-komparatif-pemilihan-teknik-sampling)")
    md_lines.append("  - [3.3 Model Penelitian](#33-model-penelitian)")
    md_lines.append("  - [3.4 Operasionalisasi Variabel](#34-operasionalisasi-variabel)")
    md_lines.append("  - [3.5 Metode Analisis Data](#35-metode-analisis-data)")
    md_lines.append("    - [3.5.1 Justifikasi Komparatif Pemilihan Metode Analisis](#351-justifikasi-komparatif-pemilihan-metode-analisis)")
    md_lines.append("  - [3.6 Diagram Alur Penelitian](#36-diagram-alur-penelitian)")
    md_lines.append("  - [3.7 Jadwal Pelaksanaan Penelitian](#37-jadwal-pelaksanaan-penelitian)")
    md_lines.append("- [BAB IV HASIL PENELITIAN DAN PEMBAHASAN](#bab-iv-hasil-penelitian-dan-pembahasan)")
    md_lines.append("  - [4.1 Gambaran Umum Responden dan Statistik Deskriptif](#41-gambaran-umum-responden-dan-statistik-deskriptif)")
    md_lines.append("    - [4.1.1 Alur Penyaringan Sampel](#411-alur-penyaringan-sampel)")
    md_lines.append("    - [4.1.2 Profil Demografi dan Karakteristik Transaksi Responden](#412-profil-demografi-dan-karakteristik-transaksi-responden)")
    md_lines.append("    - [4.1.3 Statistik Deskriptif Butir Pernyataan dan Skor Komposit Variabel](#413-statistik-deskriptif-butir-pernyataan-dan-skor-komposit-variabel)")
    md_lines.append("  - [4.2 Hasil Uji Validitas Instrumen](#42-hasil-uji-validitas-instrumen)")
    md_lines.append("    - [4.2.1 Uji Coba Terbatas (Pilot Test)](#421-uji-coba-terbatas-pilot-test)")
    md_lines.append("    - [4.2.2 Uji Validitas Sampel Penelitian Utama](#422-uji-validitas-sampel-penelitian-utama)")
    md_lines.append("  - [4.3 Hasil Uji Reliabilitas Instrumen](#43-hasil-uji-reliabilitas-instrumen)")
    md_lines.append("    - [4.3.1 Pemeriksaan Eksploratif Struktur Pengukuran, Tumpang-Tindih Butir, dan Common Method Bias](#431-pemeriksaan-eksploratif-struktur-pengukuran-tumpang-tindih-butir-dan-common-method-bias)")
    md_lines.append("  - [4.4 Hasil Uji Asumsi Klasik](#44-hasil-uji-asumsi-klasik)")
    md_lines.append("    - [4.4.1 Uji Normalitas Residual](#441-uji-normalitas-residual)")
    md_lines.append("    - [4.4.2 Uji Multikolinearitas](#442-uji-multikolinearitas)")
    md_lines.append("    - [4.4.3 Uji Heteroskedastisitas dan Linearitas](#443-uji-heteroskedastisitas-dan-linearitas)")
    md_lines.append("  - [4.5 Hasil Pengujian Hipotesis](#45-hasil-pengujian-hipotesis)")
    md_lines.append("    - [4.5.1 Estimasi Regresi Hirarkis MRA Dua Tahap](#451-estimasi-regresi-hirarkis-mra-dua-tahap)")
    md_lines.append("    - [4.5.2 Uji Kelayakan Model (Uji Statistik F) dan Koefisien Determinasi (R²)](#452-uji-kelayakan-model-uji-statistik-f-dan-koefisien-determinasi-r2)")
    md_lines.append("    - [4.5.3 Uji Parsial (Uji Statistik t) dan Rekapitulasi Putusan Hipotesis](#453-uji-parsial-uji-statistik-t-dan-rekapitulasi-putusan-hipotesis)")
    md_lines.append("    - [4.5.4 Analisis Kemiringan Bersyarat (Simple Slopes)](#454-analisis-kemiringan-bersyarat-simple-slopes)")
    md_lines.append("    - [4.5.5 Uji Ketahanan Empiris (Robustness Check)](#455-uji-ketahanan-empiris-robustness-check)")
    md_lines.append("    - [4.5.6 Uji Sensitivitas Variabel Kontrol Terukur dan Diagnostik Ramsey RESET](#456-uji-sensitivitas-variabel-kontrol-terukur-dan-diagnostik-ramsey-reset)")
    md_lines.append("  - [4.6 Pembahasan Hasil Penelitian](#46-pembahasan-hasil-penelitian)")
    md_lines.append("    - [4.6.1 Pengaruh Hedonic Motivation terhadap Impulsive Buying](#461-pengaruh-hedonic-motivation-terhadap-impulsive-buying)")
    md_lines.append("    - [4.6.2 Pengaruh Desire for Completeness terhadap Impulsive Buying](#462-pengaruh-desire-for-completeness-terhadap-impulsive-buying)")
    md_lines.append("    - [4.6.3 Pengaruh Speculative Motive terhadap Impulsive Buying](#463-pengaruh-speculative-motive-terhadap-impulsive-buying)")
    md_lines.append("    - [4.6.4 Peran Moderasi Self-Control pada Hubungan Hedonic Motivation dan Impulsive Buying](#464-peran-moderasi-self-control-pada-hubungan-hedonic-motivation-dan-impulsive-buying)")
    md_lines.append("    - [4.6.5 Peran Moderasi Self-Control pada Hubungan Desire for Completeness dan Impulsive Buying](#465-peran-moderasi-self-control-pada-hubungan-desire-for-completeness-dan-impulsive-buying)")
    md_lines.append("    - [4.6.6 Peran Moderasi Self-Control pada Hubungan Speculative Motive dan Impulsive Buying](#466-peran-moderasi-self-control-pada-hubungan-speculative-motive-dan-impulsive-buying)")
    md_lines.append("    - [4.6.7 Keterbatasan Metodologis Pengolahan Data](#467-keterbatasan-metodologis-pengolahan-data)")
    md_lines.append("- [BAB V PENUTUP](#bab-v-penutup)")
    md_lines.append("  - [5.1 Kesimpulan](#51-kesimpulan)")
    md_lines.append("  - [5.2 Implikasi Penelitian](#52-implikasi-penelitian)")
    md_lines.append("    - [5.2.1 Implikasi Teoretis](#521-implikasi-teoretis)")
    md_lines.append("    - [5.2.2 Implikasi Manajerial dan Praktis](#522-implikasi-manajerial-dan-praktis)")
    md_lines.append("  - [5.3 Keterbatasan Penelitian](#53-keterbatasan-penelitian)")
    md_lines.append("  - [5.4 Saran](#54-saran)")
    md_lines.append("- [DAFTAR PUSTAKA](#daftar-pustaka)")
    md_lines.append("- [LAMPIRAN](#lampiran)")
    md_lines.append("  - [Lampiran 1. Kuesioner Penelitian Lengkap dan Keterangan Asal-Usul Butir](#lampiran-1-kuesioner-penelitian-lengkap-dan-keterangan-asal-usul-butir)")
    md_lines.append("  - [Lampiran 2. Buku Kode, Aturan Penyaringan, dan Ringkasan Audit Data Anonim](#lampiran-2-buku-kode-aturan-penyaringan-dan-ringkasan-audit-data-anonim)")
    md_lines.append("  - [Lampiran 3. Spesifikasi Reproduksibilitas Analisis, Matriks PCA Eksploratif dan PAF-Promax, Interval Kepercayaan 95%, dan Keluaran Sensitivitas N = 303](#lampiran-3-spesifikasi-reproduksibilitas-analisis-matriks-pca-eksploratif-dan-paf-promax-interval-kepercayaan-95-dan-keluaran-sensitivitas-n--303)")
    md_lines.append("- [DAFTAR RIWAYAT HIDUP PENULIS](#daftar-riwayat-hidup-penulis)")
    md_lines.append("")
    md_lines.append("---")
    md_lines.append("")
    md_lines.append("### HALAMAN SAMPUL / JUDUL TUGAS AKHIR")
    md_lines.append("")
    md_lines.append("<div align=\"center\">")
    md_lines.append("")
    md_lines.append("# TUGAS AKHIR")
    md_lines.append("")
    md_lines.append("## PENGARUH *HEDONIC MOTIVATION*, *DESIRE FOR COMPLETENESS*, DAN *SPECULATIVE MOTIVE* TERHADAP *IMPULSIVE BUYING* BOOSTER PACK KARTU POKÉMON TCG DENGAN *SELF-CONTROL* SEBAGAI VARIABEL MODERASI (STUDI PADA KONSUMEN DI JAKARTA BARAT)")
    md_lines.append("")
    md_lines.append("Diajukan Kepada Program Studi S1 Manajemen  ")
    md_lines.append("Untuk Memenuhi Salah Satu Syarat Memperoleh Gelar Sarjana Manajemen (S.M.)  ")
    md_lines.append("")
    md_lines.append("Diajukan Oleh:  ")
    md_lines.append("**Arthur Reezan**  ")
    md_lines.append("**NIM: 312023002**  ")
    md_lines.append("")
    md_lines.append("### FAKULTAS EKONOMI DAN BISNIS  ")
    md_lines.append("### UNIVERSITAS KRISTEN KRIDA WACANA  ")
    md_lines.append("### JAKARTA  ")
    md_lines.append("### 2026")
    md_lines.append("")
    md_lines.append("</div>")
    md_lines.append("")
    md_lines.append("---")
    md_lines.append("")
    # Modular 23 Sep 2026: Pernyataan/Persetujuan/Pengesahan/Kata Pengantar/
    # Abstrak/Abstract hidup mandiri di 01_Lembar_Persetujuan_Proposal/ dan
    # SUDAH dihapus dari TeX master — tidak lagi disinkron ke MD.

    # Extract Chapters from TeX
    # BAB I
    bab1_match = re.search(r'\\section\*\{BAB\s+(?:1|I).*?PENDAHULUAN\}(.*?)(?=\\section\*\{BAB\s+(?:2|II)|\Z)', tex, re.DOTALL)
    if bab1_match:
        bab1_text = bab1_match.group(1)
        md_lines.append("# BAB I PENDAHULUAN")
        md_lines.append("")
        md_lines.append(convert_tex_section(bab1_text, 1, cite_dict))
        md_lines.append("")
        md_lines.append("---")
        md_lines.append("")

    # BAB II
    bab2_match = re.search(r'\\section\*\{BAB\s+(?:2|II).*?\}(.*?)(?=\\section\*\{BAB\s+(?:3|III)|\Z)', tex, re.DOTALL)
    if bab2_match:
        bab2_text = bab2_match.group(1)
        md_lines.append("# BAB II KAJIAN PUSTAKA DAN PENGEMBANGAN HIPOTESIS")
        md_lines.append("")
        md_lines.append(convert_tex_section(bab2_text, 2, cite_dict))
        md_lines.append("")
        md_lines.append("---")
        md_lines.append("")

    # BAB III
    bab3_match = re.search(r'\\section\*\{BAB\s+(?:3|III).*?METODE PENELITIAN\}(.*?)(?=\\section\*\{BAB\s+(?:4|IV)|\\renewcommand\{\\refname\}|\\bibliography|\Z)', tex, re.DOTALL)
    if bab3_match:
        bab3_text = bab3_match.group(1)
        md_lines.append("# BAB III METODE PENELITIAN")
        md_lines.append("")
        md_lines.append(convert_tex_section(bab3_text, 3, cite_dict))
        md_lines.append("")
        md_lines.append("---")
        md_lines.append("")

    # BAB IV
    bab4_match = re.search(r'\\section\*\{BAB\s+(?:4|IV).*?HASIL PENELITIAN DAN PEMBAHASAN\}(.*?)(?=\\section\*\{BAB\s+(?:5|V)|\\renewcommand\{\\refname\}|\\bibliography|\Z)', tex, re.DOTALL)
    if bab4_match:
        bab4_text = bab4_match.group(1)
        md_lines.append("# BAB IV HASIL PENELITIAN DAN PEMBAHASAN")
        md_lines.append("")
        md_lines.append(convert_tex_section(bab4_text, 4, cite_dict))
        md_lines.append("")
        md_lines.append("---")
        md_lines.append("")

    # BAB V
    bab5_match = re.search(r'\\section\*\{BAB\s+(?:5|V).*?PENUTUP\}(.*?)(?=\\renewcommand\{\\refname\}|\\bibliography|\Z)', tex, re.DOTALL)
    if bab5_match:
        bab5_text = bab5_match.group(1)
        md_lines.append("# BAB V PENUTUP")
        md_lines.append("")
        md_lines.append(convert_tex_section(bab5_text, 5, cite_dict))
        md_lines.append("")
        md_lines.append("---")
        md_lines.append("")

    # DAFTAR PUSTAKA (prefer full .bbl entries; otherwise format APA 7th from references.bib in .bbl order)
    md_lines.append("# DAFTAR PUSTAKA")
    md_lines.append("")
    bib_path = os.path.join(naskah_dir, "references.bib")
    bbl_keys = []
    if os.path.exists(bbl_path):
        with open(bbl_path, 'r', encoding='utf-8') as f:
            bbl_keys = re.findall(r'\\bibitem\[[^\]]*\]\{([^}]+)\}', f.read())

    has_valid_bbl = any(e.strip() for e in bbl_entries)
    if has_valid_bbl:
        for i, entry in enumerate(bbl_entries, 1):
            if entry.strip():
                md_lines.append(f"{i}. {entry}")
                md_lines.append("")
    elif os.path.exists(bib_path) and bbl_keys:
        bib_entries = _parse_bibtex_file(bib_path)
        for i, k in enumerate(bbl_keys, 1):
            if k in bib_entries:
                md_lines.append(f"{i}. {_format_apa7_bib_entry(bib_entries[k])}")
                md_lines.append("")
            elif k in cite_dict:
                md_lines.append(f"{i}. {cite_dict[k][0]} ({cite_dict[k][1]}).")
                md_lines.append("")
    else:
        md_lines.append("*Lihat file `references.bib` untuk data bibliografi lengkap.*")
        md_lines.append("")

    # LAMPIRAN
    lamp_match = re.search(r'\\section\*\{LAMPIRAN\}(.*?)(?=\\section\*\{DAFTAR RIWAYAT HIDUP PENULIS\}|\\end\{document\}|\Z)', tex, re.DOTALL)
    if lamp_match:
        lamp_text = lamp_match.group(1)
        md_lines.append("---")
        md_lines.append("")
        md_lines.append("# LAMPIRAN")
        md_lines.append("")
        md_lines.append(convert_tex_section(lamp_text, 6, cite_dict))
        md_lines.append("")

    # DAFTAR RIWAYAT HIDUP PENULIS
    drh_match = re.search(r'\\section\*\{DAFTAR RIWAYAT HIDUP PENULIS\}(.*?)(?=\\end\{document\}|\Z)', tex, re.DOTALL)
    if drh_match:
        md_lines.append("---")
        md_lines.append("")
        md_lines.append("# DAFTAR RIWAYAT HIDUP PENULIS")
        md_lines.append("")
        md_lines.append("**Catatan Kelengkapan Administratif:** Kolom bertanda garis bawah merupakan data pribadi atau administratif yang wajib dilengkapi langsung oleh penulis sebelum pencetakan berkas final; tidak ada data biografis yang dibuat secara otomatis tanpa bukti.")
        md_lines.append("")
        md_lines.append("| **Keterangan** | **:** | **Data Penulis** |")
        md_lines.append("|:---|:---:|:---|")
        md_lines.append("| Nama Lengkap | : | Arthur Reezan |")
        md_lines.append("| Nomor Induk Mahasiswa (NIM) | : | 312023002 |")
        md_lines.append("| Tempat / Tanggal Lahir | : | _________________________ (belum diisi) |")
        md_lines.append("| Alamat Domisili | : | _________________________ (belum diisi) |")
        md_lines.append("| Surel Institusi | : | arthur.312023002@civitas.ukrida.ac.id |")
        md_lines.append("| Program Studi / Konsentrasi | : | Program Studi S1 Manajemen / Manajemen Keuangan |")
        md_lines.append("| Fakultas / Perguruan Tinggi | : | Fakultas Ekonomi dan Bisnis, Universitas Kristen Krida Wacana |")
        md_lines.append("| Tahun Masuk / Angkatan | : | 2023 |")
        md_lines.append("| Riwayat Pendidikan Pra-Kuliah | : | _________________________ (belum diisi) |")
        md_lines.append("| Pengalaman Organisasi / Kerja | : | _________________________ (belum diisi) |")
        md_lines.append("")

    output_text = "\n".join(md_lines)
    with open(md_path, 'w', encoding='utf-8') as f:
        f.write(output_text)

    print(f"Successfully generated {md_path} ({len(output_text.splitlines())} lines)")


def _parse_bibtex_file(bib_path: str) -> dict:
    """Parse references.bib with balanced braces into {key: {'type': ..., ...}}."""
    with open(bib_path, 'r', encoding='utf-8') as f:
        raw = f.read()
    entries = {}
    i, n = 0, len(raw)
    while i < n:
        m = re.search(r'@(\w+)\s*\{', raw[i:])
        if not m:
            break
        etype = m.group(1).lower()
        pos = i + m.end()
        depth = 1
        j = pos
        while j < n and depth > 0:
            if raw[j] == '{':
                depth += 1
            elif raw[j] == '}':
                depth -= 1
            j += 1
        body = raw[pos:j - 1] if depth == 0 else raw[pos:]
        i = j
        comma_idx = body.find(',')
        if comma_idx == -1:
            continue
        key = body[:comma_idx].strip()
        fstr = body[comma_idx + 1:]
        fields = {'type': etype, 'key': key}
        p, mlen = 0, len(fstr)
        while p < mlen:
            fm = re.search(r'(\w+)\s*=\s*', fstr[p:])
            if not fm:
                break
            fname = fm.group(1).lower()
            vp = p + fm.end()
            while vp < mlen and fstr[vp].isspace():
                vp += 1
            if vp >= mlen:
                break
            if fstr[vp] == '{':
                fd = 1
                q = vp + 1
                while q < mlen and fd > 0:
                    if fstr[q] == '{':
                        fd += 1
                    elif fstr[q] == '}':
                        fd -= 1
                    q += 1
                raw_val = fstr[vp + 1:q - 1]
                p = q
            elif fstr[vp] == '"':
                q = vp + 1
                while q < mlen and not (fstr[q] == '"' and fstr[q - 1] != '\\'):
                    q += 1
                raw_val = fstr[vp + 1:q]
                p = q + 1
            else:
                q = vp
                while q < mlen and fstr[q] not in ',\n':
                    q += 1
                raw_val = fstr[vp:q].strip()
                p = q
            fields[fname] = raw_val.strip()
        entries[key] = fields
    return entries


def _clean_bib_val(val: str) -> str:
    """Clean LaTeX escapes and outer braces from a BibTeX field value."""
    if not val:
        return ''
    s = re.sub(r'\\url\{([^}]+)\}', r'\1', val)
    s = s.replace(r'.\ ', '. ').replace(r'\&', '&').replace(r'\%', '%').replace(r'\_', '_')
    s = clean_latex_accents(s)
    s = s.replace('---', '—').replace('--', '–')
    s = s.replace('{', '').replace('}', '')
    return re.sub(r'\s+', ' ', s).strip()


def _format_apa7_authors(raw_author: str) -> str:
    """Format BibTeX author field into APA 7th style using '&'."""
    if not raw_author:
        return ''
    stripped = raw_author.strip()
    if stripped.startswith('{') and stripped.endswith('}') and ' and ' not in stripped:
        corp = _clean_bib_val(stripped)
        return corp if corp.endswith('.') else f"{corp}."
    parts = [p.strip() for p in re.split(r'\s+and\s+', stripped) if p.strip()]
    formatted = []
    for p in parts:
        p_clean = _clean_bib_val(p)
        if ',' in p_clean:
            last, first = [x.strip() for x in p_clean.split(',', 1)]
            inits = ' '.join(f"{tok[0]}." for tok in re.split(r'[\s\-]+', first) if tok)
            formatted.append(f"{last}, {inits}" if inits else last)
        else:
            toks = p_clean.split()
            if len(toks) == 1:
                formatted.append(toks[0] if toks[0].endswith('.') else f"{toks[0]}.")
            else:
                last = toks[-1]
                inits = ' '.join(f"{t[0]}." for t in toks[:-1] if t)
                formatted.append(f"{last}, {inits}")
    if len(formatted) == 1:
        return formatted[0]
    if len(formatted) == 2:
        return f"{formatted[0]}, & {formatted[1]}"
    if len(formatted) <= 20:
        return f"{', '.join(formatted[:-1])}, & {formatted[-1]}"
    return f"{', '.join(formatted[:19])}, ... {formatted[-1]}"


def _format_apa7_bib_entry(e: dict) -> str:
    """Render a parsed BibTeX entry in clean APA 7th Markdown."""
    etype = e.get('type', 'misc')
    auth = _format_apa7_authors(e.get('author', ''))
    year = _clean_bib_val(e.get('year', 'n.d.'))
    title = _clean_bib_val(e.get('title', '')).rstrip('.')
    title_dot = title if title.endswith(('?', '!')) else f"{title}."
    doi = _clean_bib_val(e.get('doi', ''))
    url = _clean_bib_val(e.get('url', ''))

    if etype == 'book':
        ed = _clean_bib_val(e.get('edition', ''))
        pub = _clean_bib_val(e.get('publisher', ''))
        ed_str = f" ({ed} ed.)" if ed else ''
        out = f"{auth} ({year}). *{title}*{ed_str}. {pub}."
    elif etype == 'inproceedings':
        bk = _clean_bib_val(e.get('booktitle', ''))
        pages = _clean_bib_val(e.get('pages', ''))
        pub = _clean_bib_val(e.get('publisher', ''))
        pg_str = f" (hlm. {pages})" if pages else ''
        out = f"{auth} ({year}). {title_dot} Dalam *{bk}*{pg_str}. {pub}."
    elif etype == 'article':
        jrn = _clean_bib_val(e.get('journal', ''))
        vol = _clean_bib_val(e.get('volume', ''))
        num = _clean_bib_val(e.get('number', ''))
        pages = _clean_bib_val(e.get('pages', ''))
        loc = f"*{jrn}*"
        if vol:
            loc += f", *{vol}*"
            if num:
                loc += f"({num})"
        if pages:
            loc += f", {pages}"
        out = f"{auth} ({year}). {title_dot} {loc}."
    else:
        how = _clean_bib_val(e.get('howpublished', ''))
        pub = _clean_bib_val(e.get('publisher', ''))
        note = _clean_bib_val(e.get('note', ''))
        acc = ''
        m_acc = re.search(r'\((Diakses[^)]+)\)', note)
        if m_acc:
            acc = f" ({m_acc.group(1)})"
        src_part = f" {how or pub}." if (how or pub) else ''
        out = f"{auth} ({year}). *{title}*.{src_part}{acc}"

    if doi:
        out += f" https://doi.org/{doi}"
    elif url:
        out += f" {url}"
    return re.sub(r'\.\s*\.', '.', out).strip()


_TAB_LABEL_NUM = {
    'tab:penelitian_terdahulu': 'Tabel 2.1',
    'tab:ringkasan_penelitian': 'Tabel 2.1',
    'tab:skala_likert': 'Tabel 3.1',
    'tab:operasionalisasi': 'Tabel 3.2',
    'tab:jadwal_penelitian': 'Tabel 3.3',
    'tab:penyaringan_sampel': 'Tabel 4.1',
    'tab:demografi_responden': 'Tabel 4.2',
    'tab:deskriptif_butir': 'Tabel 4.3',
    'tab:deskriptif_konstruk': 'Tabel 4.4',
    'tab:validitas_pilot': 'Tabel 4.5',
    'tab:validitas_utama': 'Tabel 4.6',
    'tab:reliabilitas': 'Tabel 4.7',
    'tab:validitas_diskriminan': 'Tabel 4.8',
    'tab:asumsi_normalitas': 'Tabel 4.9',
    'tab:asumsi_multikolinearitas': 'Tabel 4.10',
    'tab:asumsi_hetero_linear': 'Tabel 4.11',
    'tab:mra_kelayakan': 'Tabel 4.12',
    'tab:mra_koefisien': 'Tabel 4.13',
    'tab:putusan_hipotesis': 'Tabel 4.14',
    'tab:simple_slopes': 'Tabel 4.15',
    'tab:robustness_4spek': 'Tabel 4.16',
    'tab:robustness_kuadratik': 'Tabel 4.17',
    'tab:sensitivitas_n220': 'Tabel 4.18',
    'tab:sensitivitas_n303': 'Tabel 4.18',
    'tab:sensitivitas_kontrol': 'Tabel 4.19',
    'tab:lampiran1_skrining': 'Lampiran 1A',
    'tab:lampiran1_likert': 'Lampiran 1B',
    'tab:lampiran2_kodebook': 'Lampiran 2A',
    'tab:lampiran2_audit': 'Lampiran 2B',
    'tab:lampiran3_pca': 'Lampiran 3A',
    'tab:lampiran3_paf_promax': 'Lampiran 3B',
    'tab:lampiran3_parallel': 'Lampiran 3C',
    'tab:lampiran3_ci': 'Lampiran 3D',
    'tab:lampiran3_n303': 'Lampiran 3E',
    'tab:lampiran3_wls': 'Lampiran 3F',
    'tab:lampiran3_paf4': 'Lampiran 3G',
}


def _replace_cmd_balanced(text: str, cmds: tuple, prefix: str, suffix: str) -> str:
    """Replace \\cmd{...} with prefix+inner+suffix using balanced-brace extraction."""
    pat = re.compile(r'\\(?:' + '|'.join(cmds) + r')\{')
    out = []
    pos = 0
    while pos < len(text):
        m = pat.search(text, pos)
        if not m:
            out.append(text[pos:])
            break
        out.append(text[pos:m.start()])
        inner, end_idx = _extract_balanced_arg(text, m.end() - 1)
        out.append(prefix + inner + suffix)
        pos = end_idx
    return ''.join(out)


def _strip_tex_braces_and_inline(text: str) -> str:
    """Convert inline formatting inside captions/cells/titles with arbitrary nested brace support."""
    text = _replace_cmd_balanced(text, ('texttt',), '', '')
    for _ in range(4):
        new_text = _replace_cmd_balanced(text, ('emph', 'textit'), '*', '*')
        new_text = _replace_cmd_balanced(new_text, ('textbf',), '**', '**')
        if new_text == text:
            break
        text = new_text
    text = re.sub(r'\\textsuperscript\{([^}]+)\}', r'^\1^', text)
    return text


def _parse_col_alignments(colspec: str) -> list:
    """Parse LaTeX tabular/longtable column spec into markdown alignment markers."""
    aligns = []
    i = 0
    while i < len(colspec):
        ch = colspec[i]
        if ch in ('l', 'c', 'r'):
            if ch == 'c':
                aligns.append(':---:')
            elif ch == 'r':
                aligns.append('---:')
            else:
                aligns.append(':---')
            i += 1
        elif ch == 'p':
            aligns.append(':---')
            # skip {...}
            brace = colspec.find('{', i)
            if brace != -1:
                depth = 0
                j = brace
                while j < len(colspec):
                    if colspec[j] == '{':
                        depth += 1
                    elif colspec[j] == '}':
                        depth -= 1
                        if depth == 0:
                            i = j + 1
                            break
                    j += 1
                else:
                    i += 1
            else:
                i += 1
        elif ch == '>':
            # skip >{...}
            brace = colspec.find('{', i)
            if brace != -1:
                depth = 0
                j = brace
                while j < len(colspec):
                    if colspec[j] == '{':
                        depth += 1
                    elif colspec[j] == '}':
                        depth -= 1
                        if depth == 0:
                            i = j + 1
                            break
                    j += 1
                else:
                    i += 1
            else:
                i += 1
        else:
            i += 1
    return aligns


def _extract_balanced_arg(s: str, start_idx: int):
    """Extract {...} starting at start_idx (which must point to '{'). Returns (inner, end_idx)."""
    if start_idx >= len(s) or s[start_idx] != '{':
        return '', start_idx
    depth = 0
    i = start_idx
    while i < len(s):
        if s[i] == '{':
            depth += 1
        elif s[i] == '}':
            depth -= 1
            if depth == 0:
                return s[start_idx + 1:i], i + 1
        i += 1
    return s[start_idx + 1:], len(s)


def _convert_latex_table_block(block: str, auto_counter: list) -> str:
    """Convert a LaTeX table/longtable block into a clean Markdown pipe table."""
    # Extract caption & label
    cap_text = ''
    m_cap = re.search(r'\\caption\{', block)
    if m_cap:
        cap_text, _ = _extract_balanced_arg(block, m_cap.end() - 1)
        cap_text = _strip_tex_braces_and_inline(cap_text).strip()

    lbl = ''
    m_lbl = re.search(r'\\label\{([^}]+)\}', block)
    if m_lbl:
        lbl = m_lbl.group(1).strip()

    tab_num = _TAB_LABEL_NUM.get(lbl)
    if not tab_num:
        auto_counter[0] += 1
        tab_num = f'Tabel 4.{auto_counter[0]}'

    # Extract source note from flushleft if present
    src_text = ''
    m_fl = re.search(r'\\begin\{flushleft\}(.*?)\\end\{flushleft\}', block, re.DOTALL)
    if m_fl:
        fl_inner = m_fl.group(1).strip()
        fl_inner = re.sub(r'\\(?:footnotesize|small|singlespacing)\b\s*', '', fl_inner)
        fl_inner = _strip_tex_braces_and_inline(fl_inner).strip()
        # Clean stray wrapping
        fl_inner = re.sub(r'\s+', ' ', fl_inner)
        src_text = fl_inner

    # Extract tabular or longtable content
    is_long = r'\begin{longtable}' in block
    if is_long:
        m_env = re.search(r'\\begin\{longtable\}(.*?)\\end\{longtable\}', block, re.DOTALL)
    else:
        m_env = re.search(r'\\begin\{tabularx?\}(.*?)\\end\{tabularx?\}', block, re.DOTALL)
    if not m_env:
        return block

    inner = m_env.group(1)
    # Strip optional width arg for tabularx {width}
    if not is_long and r'\begin{tabularx}' in block:
        inner = inner.lstrip()
        if inner.startswith('{'):
            _, end_w = _extract_balanced_arg(inner, 0)
            inner = inner[end_w:]

    # Extract colspec {...}
    inner = inner.lstrip()
    colspec = ''
    if inner.startswith('{'):
        colspec, end_cs = _extract_balanced_arg(inner, 0)
        inner = inner[end_cs:]

    # For longtable: keep header before \endfirsthead and data after \endlastfoot
    if is_long:
        if r'\endfirsthead' in inner and r'\endlastfoot' in inner:
            head_part = inner.split(r'\endfirsthead', 1)[0]
            body_part = inner.split(r'\endlastfoot', 1)[1]
            inner = head_part + '\n' + body_part
        elif r'\endhead' in inner:
            parts_lt = inner.split(r'\endhead', 1)
            inner = parts_lt[0] + '\n' + parts_lt[1]
        # Remove \caption{...} \label{...} \\ from inside longtable head
        m_ic = re.search(r'\\caption\{', inner)
        if m_ic:
            _, end_ic = _extract_balanced_arg(inner, m_ic.end() - 1)
            inner = inner[:m_ic.start()] + inner[end_ic:]
        inner = re.sub(r'\\label\{[^}]+\}\s*(\\\\)?', '', inner)

    # Strip rules and formatting commands inside table body
    inner = re.sub(r'\\(?:toprule|midrule|bottomrule)\b', '', inner)
    inner = re.sub(r'\\cmidrule(?:\([^)]*\))?\{[^}]*\}', '', inner)
    inner = re.sub(r'\\addlinespace(?:\[[^\]]*\])?', '', inner)
    inner = re.sub(r'\\(?:small|footnotesize|singlespacing|begingroup|endgroup)\b', '', inner)
    inner = re.sub(r'\\setlength\{[^}]*\}\{[^}]*\}', '', inner)

    # Split rows on \\ (with optional [len])
    raw_rows = re.split(r'\\\\(?:\[[^\]]*\])?', inner)
    parsed_rows = []
    for rr in raw_rows:
        rr = rr.strip()
        if not rr:
            continue
        # Split cells on unescaped &
        raw_cells = re.split(r'(?<!\\)&', rr)
        row_cells = []
        for c in raw_cells:
            c = c.strip()
            # Handle \multicolumn{n}{align}{text}
            m_mc = re.match(r'^\\multicolumn\{(\d+)\}\{[^}]*\}\{(.*)\}$', c, re.DOTALL)
            if m_mc:
                span = int(m_mc.group(1))
                c_txt = m_mc.group(2).strip()
                c_txt = c_txt.replace(r'\newline', '; ')
                c_txt = _strip_tex_braces_and_inline(c_txt)
                c_txt = re.sub(r'\s+', ' ', c_txt).strip()
                row_cells.append(c_txt)
                for _ in range(span - 1):
                    row_cells.append('')
            else:
                c = c.replace(r'\newline', '; ')
                c = _strip_tex_braces_and_inline(c)
                c = re.sub(r'\s+', ' ', c).strip()
                row_cells.append(c)
        if any(cell != '' for cell in row_cells):
            parsed_rows.append(row_cells)

    if not parsed_rows:
        return block

    num_cols = max(len(r) for r in parsed_rows)
    for r in parsed_rows:
        while len(r) < num_cols:
            r.append('')

    aligns = _parse_col_alignments(colspec)
    while len(aligns) < num_cols:
        aligns.append(':---')
    aligns = aligns[:num_cols]

    md_out = []
    if cap_text:
        md_out.append(f"**{tab_num} {cap_text}**")
        md_out.append("")
    md_out.append("| " + " | ".join(parsed_rows[0]) + " |")
    md_out.append("|" + "|".join(aligns) + "|")
    for row in parsed_rows[1:]:
        md_out.append("| " + " | ".join(row) + " |")
    if src_text:
        md_out.append("")
        md_out.append(src_text)

    return "\n".join(md_out)


def convert_tex_section(tex_str, chapter_num, cite_dict=None):
    s = tex_str
    if cite_dict is None:
        cite_dict = {}

    # Strip LaTeX comments and page breaks early
    # Lindungi \% \& \_ dulu agar tidak dimakan penghapus komentar (self-anneal Sylvia 23 Sep 2026)
    s = s.replace(r'\%', '___PCT___').replace(r'\&', '___AMP___').replace(r'\_', '___US___')
    s = re.sub(r'%.*?\n', '\n', s)
    s = re.sub(r'\\newpage', '', s)
    s = re.sub(r'\\pagebreak', '', s)
    s = re.sub(r'\\clearpage', '', s)
    s = re.sub(r'\\begin\{quote\}\s*', '', s)
    s = re.sub(r'\\end\{quote\}\s*', '', s)
    s = re.sub(r'\\addlinespace(\[[^\]]*\])?', '', s)
    s = re.sub(r'\\centering', '', s)
    s = re.sub(r'\\raggedright', '', s)

    # Normalize Pokémon
    s = s.replace(r"Pok\'emon", "Pokémon")
    s = s.replace(r"Pokemon", "Pokémon")

    # Clean LaTeX macros & counters
    s = re.sub(r'\\phantomsection\s*', '', s)
    s = re.sub(r'\\noindent\s*', '', s)
    s = re.sub(r'\\vspace\*?\{[^}]*\}', '', s)
    s = re.sub(r'\\hspace\*?\{[^}]*\}', '', s)
    s = re.sub(r'\\addcontentsline\{toc\}.*?\n', '', s)
    s = re.sub(r'\\addcontentsline\{[^}]+\}\{[^}]+\}\{[^}]+\}', '', s)
    s = re.sub(r'\\setcounter\{[^}]+\}\{[^}]+\}', '', s)
    s = re.sub(r'\\texorpdfstring\{([^}]+)\}\{[^}]+\}', r'\1', s)
    s = s.replace(r'\judulskripsi', 'PENGARUH *HEDONIC MOTIVATION*, *DESIRE FOR COMPLETENESS*, DAN *SPECULATIVE MOTIVE* TERHADAP *IMPULSIVE BUYING* BOOSTER PACK KARTU POKÉMON TCG DENGAN *SELF-CONTROL* SEBAGAI VARIABEL MODERASI (STUDI PADA KONSUMEN DI JAKARTA BARAT)')
    s = s.replace("``", "“").replace("''", "”")

    # Convert Table 2.1
    if r"\caption{Ringkasan Penelitian Sebelumnya}" in s:
        tab21_pattern = re.compile(r'\\begingroup.*?\\caption\{Ringkasan Penelitian Sebelumnya\}.*?\\endgroup', re.DOTALL)
        tab21_md = """**Tabel 2.1 Ringkasan Penelitian Sebelumnya**

| No | Peneliti (Tahun) | Judul Penelitian | Variabel & Metode | Hasil Utama Penelitian |
|:---:|:---|:---|:---|:---|
| 1 | Pranggabayu dan Andjarwati (2022) | Pengaruh *Hedonic Shopping Motivation* dan *Store Atmosphere* terhadap *Impulsive Buying* | X1: *Hedonic shopping motivation*, X2: *Store atmosphere*; Y: *Impulsive buying*; Regresi linear berganda (200 responden) | Motivasi belanja hedonis terbukti mendorong *impulsive buying*; kesenangan berbelanja menurunkan deliberasi rasional konsumen. |
| 2 | Apidana dan Kholifah (2022) | Peran *Self-Control* dalam Memoderasi Pengaruh *Hedonic Motives* dan *Shopping Lifestyle* terhadap *Impulse Buying* | X1: *Hedonic motives*, X2: *Shopping lifestyle*; Y: *Impulse buying*; Mod: *Self-control*; MRA | Motif hedonis positif signifikan; kontrol diri memoderasi *shopping lifestyle* (H4 diterima, $\\beta<0$) tetapi tidak ditemukan bukti moderasi yang signifikan pada *hedonic motives* (H3 tidak terdukung, $p=0,597$). |
| 3 | Lienardy dan Panasea (2026) | *The Role of Self-Control in Moderating the Influence of Shopping Lifestyle and Hedonistic Behavior on Impulsive Buying* | X1: *Shopping lifestyle*, X2: *Hedonistic behavior*; Y: *Impulsive buying*; Mod: *Self-control*; MRA (160 responden) | Perilaku hedonis menunjukkan hubungan positif yang signifikan dengan pembelian impulsif; kontrol diri terbukti memoderasi dan memperlemah pengaruh perilaku hedonis terhadap *impulsive buying*. |
| 4 | Gong et al. (2024) | *Unveiling the Enigma of Blind Box Impulse Buying Curiosity: The Moderating Role of Price Consciousness* | X: Lingkungan toko, kejutan, kebaruan kemasan *blind box*; Med: Rasa ingin tahu; Mod: Kesadaran harga; Y: *Impulse buying*; S-O-R, PLS-SEM (306 responden) | Kebaruan dan kejutan produk *blind box* serta suasana toko memicu rasa ingin tahu afektif yang mendorong *impulse buying*; kesadaran harga memoderasi negatif hubungan tersebut. |
| 5 | Azizah dan Fauzi (2025) | Pengaruh *Hedonic Motivation*, *Shopping Lifestyle*, dan *Positive Emotions* terhadap *Impulse Buying* | X1: *Hedonic motivation*, X2: *Shopping lifestyle*; Med: *Positive emotions*; Y: *Impulse buying*; PLS-SEM, survei e-commerce fashion Indonesia (n=140 purposive) | Motivasi hedonis tercatat berpengaruh positif dan signifikan terhadap pembelian impulsif; emosi positif memediasi parsial dan menjadi jalur terkuat. Bukti domestik terkini untuk H1. |
| 6 | Dewi et al. (2026) | *Understanding Impulse Buying Behavior: The Case of Blind Box Purchases in Indonesia* | X1: *Perceived scarcity*, X2: *Perceived uncertainty*; Med: FOMO; Y: *Impulse buying*; PLS-SEM (211 Gen Z Indonesia) | Persepsi kelangkaan item dan ketidakpastian kemasan acak memicu FOMO dan berhubungan positif signifikan dengan *impulse buying* pada Generasi Z di Indonesia (konteks produk *blind box*). |
| 7 | Aryadi dan Lingga (2024) | *Personal Traits and Motivation Impact on Collectibles as an Alternative Investment: A Case Study of Trading Card Game Community in Greater Jakarta* | X: Motivasi kolektor & ciri kepribadian; Y: Keputusan investasi TCG; Regresi logistik biner (158 anggota komunitas TCG) | Motivasi kolektor berasosiasi positif signifikan dengan peluang memandang kartu TCG sebagai aset investasi alternatif di Jabodetabek (analogi objek untuk X3). |
| 8 | Colline (2024) | *Biases in Indonesian Stock Investor Behavior* | Bias perilaku investor (*herding*, *loss aversion*, *disposition effect*); Kualitatif wawancara mendalam (n=5 investor Indonesia) | Mendokumentasikan perilaku *herding*, *loss aversion*, dan bias ekspektasi pada investor Indonesia, dipakai sebagai analogi konteks *Behavioral Finance* untuk X3. |
| 9 | Artadita dan Firmialy (2024) | *How Does Self-Control Moderate Shopping Enjoyment and Impulse Buying Among Generation Z Online Gamers?* | X: Kenikmatan belanja (*shopping enjoyment*); Y: *Impulse buying*; Mod: *Self-control*; PLS-SEM + regresi dimensional (220 Gen Z Gamers) | Kenikmatan belanja berpengaruh positif kuat ($\\beta=0,581$); interaksi moderasi *self-control* ditolak ($\\beta=0,092$; $p=0,113$), sementara regresi dimensional menunjukkan pengaruh langsung kontrol kognitif pada taraf 10% ($b=-0,347$; $p=0,098$). |
| 10 | Katauke et al. (2023) | *Financial Literacy and Impulsivity: Evidence from Japan* | X: Literasi finansial; Y: *Impulsivity (hyperbolic discounting)*; Probit + *instrumental variables* | Literasi finansial berhubungan negatif dengan diskonto hiperbolik (proksi impulsivitas) di Jepang; rujukan analogi regulasi rasional, bukan uji moderasi *self-control*. |

*Sumber: Data diolah dari publikasi jurnal ilmiah 2021–2026 (2026). Catatan: Studi pada konteks e-dagang, gim daring, dan aset kripto berfungsi sebagai rujukan analogi mekanisme perilaku lintas domain, bukan bukti empiris langsung pasar Pokémon TCG.*"""
        s = tab21_pattern.sub(lambda m: tab21_md, s)

    # Convert Bab I figures (Gambar 1.1, 1.2, 1.3)
    for fig_lbl, fig_num, img_file in [
        ('fig:media_franchise_ranking', 'Gambar 1.1', 'images/gambar1_1_media_franchise_ranking.png'),
        ('fig:pokemon_card_growth', 'Gambar 1.2', 'images/gambar1_2_pokemon_tcg_production_growth.png'),
        ('fig:pricecharting_disparity', 'Gambar 1.3', 'images/gambar1_3_psa_grading_price_disparity.png'),
    ]:
        if rf'\label{{{fig_lbl}}}' in s:
            fig_pat = re.compile(
                rf'\\begin\{{figure\}}(?:\[[^\]]*\])?(?:(?!\\end\{{figure\}}).)*?\\label\{{{re.escape(fig_lbl)}\}}.*?\\end\{{figure\}}',
                re.DOTALL,
            )
            def _conv_bab1_fig(m, _fn=fig_num, _im=img_file):
                blk = m.group(0)
                cap_raw = ''
                m_c = re.search(r'\\caption\{', blk)
                if m_c:
                    cap_raw, _ = _extract_balanced_arg(blk, m_c.end() - 1)
                cap_md = _strip_tex_braces_and_inline(cap_raw).replace('--', '–').strip()
                cap_alt = cap_md.replace('*', '')
                src_md = ''
                m_it = re.search(r'\\textit\{', blk)
                if m_it:
                    src_raw, _ = _extract_balanced_arg(blk, m_it.end() - 1)
                    src_inner = _strip_tex_braces_and_inline(src_raw).replace('--', '–').strip()
                    src_md = f"*{src_inner}*"
                out_parts = [f"![{_fn} {cap_alt}]({_im})", "", f"**{_fn} {cap_md}**"]
                if src_md:
                    out_parts.extend(["", src_md])
                return "\n".join(out_parts)
            s = fig_pat.sub(_conv_bab1_fig, s)

    # Convert Figure 2.1
    if r"\caption{Model Rerangka Konseptual Penelitian}" in s:
        fig21_pattern = re.compile(r'\\begin\{figure\}\[H\].*?\\caption\{Model Rerangka Konseptual Penelitian\}.*?\\end\{figure\}', re.DOTALL)
        fig21_md = """![Gambar 2.1 Model Rerangka Konseptual Penelitian](images/gambar_rerangka_penelitian.png)

**Gambar 2.1 Model Rerangka Konseptual Penelitian**

*Keterangan: Garis lurus menunjukkan keterkaitan langsung yang dihipotesiskan (H1, H2, H3); garis putus-putus menunjukkan peran moderasi kontrol diri yang diuji dua sisi (H4, H5, H6).*"""
        s = fig21_pattern.sub(fig21_md, s)

    # Convert Table 3.1
    if r"\caption{Skala Pengukuran Likert 5 Poin}" in s:
        tab31_pattern = re.compile(r'\\begin\{table\}\[H\].*?\\caption\{Skala Pengukuran Likert 5 Poin\}.*?\\end\{table\}', re.DOTALL)
        tab31_md = """**Tabel 3.1 Skala Pengukuran Likert 5 Poin**

| Skor | Pernyataan Sikap | Singkatan |
|:---:|:---|:---:|
| 1 | Sangat Tidak Setuju | STS |
| 2 | Tidak Setuju | TS |
| 3 | Netral / Ragu-ragu | N |
| 4 | Setuju | S |
| 5 | Sangat Setuju | SS |

*Sumber: Dikembangkan untuk instrumen kuesioner penelitian, 2026.*"""
        s = tab31_pattern.sub(tab31_md, s)

    # Convert Table 3.2
    # Revisi 03 Nov 2026: Tabel 3.2 di TeX master kini 4 kolom (Variabel, Definisi
    # Operasional, Indikator Teoretis, Skala) — kolom "Dimensi" dihapus. Sitasi
    # Definisi Operasional & Sumber Indikator memakai perintah \citep/\citet agar
    # diresolusi dari .aux (Mendeley APA 7), bukan string hardcoded yang bisa desync.
    if r"\caption{Operasionalisasi Variabel Penelitian}" in s:
        # Tempered dot: \begingroup harus milik tabel ini, bukan \begingroup sebelumnya.
        tab32_pattern = re.compile(
            r'\\begingroup(?:(?!\\endgroup).)*?\\caption\{Operasionalisasi Variabel Penelitian\}.*?\\endgroup',
            re.DOTALL)
        tab32_md = """**Tabel 3.2 Operasionalisasi Variabel Penelitian**

| Variabel | Definisi Operasional | Indikator Teoretis | Skala |
|:---|:---|:---|:---:|
| **Impulsive Buying ($Y$)** | Kecenderungan konsumen melakukan pembelian secara spontan, mendadak, dan tanpa perencanaan awal yang didorong emosi sesaat \\citep{rook1987buying, verplanken2001individual}. | 1. Ketiadaan perencanaan belanja sebelumnya. | Interval |
| | | 2. Pengabaian pertimbangan konsekuensi finansial. | Interval |
| | | 3. Pembelian dalam jumlah melebihi niat awal. | Interval |
| | | 4. Dorongan belanja spontan saat melihat produk di etalase toko. | Interval |
| | | 5. Perasaan gembira dan antusias saat memutuskan membeli seketika. | Interval |
| | | 6. Kesulitan menahan hasrat berbelanja saat rilis produk baru. | Interval |
| | | *Sumber Indikator: \\citet{verplanken2001individual} dan \\citet{rook1987buying}.* | |
| **Hedonic Motivation ($X_1$)** | Dorongan berbelanja yang dipandu oleh pencarian kesenangan emosional, hiburan, dan sensasi petualangan \\citep{arnold2003hedonic, babin1994work}. | 1. Rasa senang dan penasaran saat membuka kemasan (*adventure shopping*). | Interval |
| | | 2. Pelepasan stres dan hiburan diri (*gratification shopping*). | Interval |
| | | 3. Interaksi dan kebersamaan dengan rekan sehobi (*social shopping*). | Interval |
| | | 4. Kesenangan berbelanja untuk dihadiahkan atau dinikmati bersama (*role shopping*). | Interval |
| | | 5. Antusiasme mengikuti tren rilis dan pembaruan desain produk (*idea shopping*). | Interval |
| | | *Sumber Indikator: \\citet{arnold2003hedonic}.* | |
| **Desire for Completeness ($X_2$)** | Dorongan motivasional yang dirasakan untuk melengkapi elemen suatu seri koleksi berbatas tanpa membedakan jalur *single card* \\citep{belk1995collecting, gao2014completing, barasz2017pseudo}. | 1. Perasaan tidak nyaman melihat adanya celah kosong pada rangkaian koleksi. | Interval |
| | | 2. Ketidaktenangan pikiran saat mengetahui ada unit yang belum dimiliki dalam himpunan. | Interval |
| | | 3. Dorongan kuat untuk terus menambah unit demi melengkapi rangkaian koleksi. | Interval |
| | | 4. Kepuasan batin saat berhasil menuntaskan satu set lengkap. | Interval |
| | | 5. Peningkatan desakan berbelanja saat jumlah unit yang tersisa semakin sedikit. | Interval |
| | | *Sumber Indikator: Disusun peneliti dalam format Likert dari kerangka konseptual dan eksperimental \\citealp{barasz2017pseudo, gao2014completing, zeigarnik1927behalten, belk1995collecting}; bukan adaptasi skala Likert baku.* | |
| **Speculative Motive ($X_3$)** | Ekspektasi subjektif memperoleh keuntungan finansial di masa depan melalui apresiasi harga atau arbitrase *grading* di pasar sekunder \\citep{keynes1936general, shiller2000irrational, baur2018bitcoin, colline2024biases, aryadi2024personal}. | 1. Ekspektasi memperoleh kartu langka bernilai jual tinggi di masa depan. | Interval |
| | | 2. Penilaian kelayakan harga *pack* dibanding potensi keuntungan sekunder. | Interval |
| | | 3. Pandangan terhadap kartu sebagai aset alternatif yang dapat terapresiasi. | Interval |
| | | 4. Persepsi likuiditas dan kemudahan jual kembali di pasar sekunder. | Interval |
| | | 5. Ketertarikan pada kartu bergradasi (*PSA 10*) untuk premi harga. | Interval |
| | | *Sumber Indikator: Disusun peneliti tanpa skala baku terdahulu berbasis \\citealp{keynes1936general, shiller2000irrational, baur2018bitcoin, colline2024biases, aryadi2024personal}; lihat Lampiran 1B.* | |
| **Self-Control ($M$)** | Kapasitas pengendalian diri individu untuk menolak godaan belanja impulsif, menunda kepuasan sesaat, dan menaati batas rencana anggaran \\citep{tangney2004high, baumeister2002yield, apidana2022peran, lienardy2026role}. | 1. Kemampuan menolak godaan berbelanja di luar rencana anggaran belanja. | Interval |
| | | 2. Kebiasaan mempertimbangkan konsekuensi keuangan sebelum bertransaksi. | Interval |
| | | 3. Disiplin diri untuk menahan dorongan belanja spontan saat melihat barang menarik. | Interval |
| | | 4. Kemampuan menunda kesenangan belanja saat ini demi tujuan jangka panjang. | Interval |
| | | 5. Kemampuan menahan diri agar tidak mudah terpengaruh oleh suasana di toko. | Interval |
| | | 6. Konsistensi dalam mematuhi batasan anggaran pengeluaran yang telah ditetapkan. | Interval |
| | | *Sumber Indikator: Diadaptasi dari \\citealp{tangney2004high}.* | |"""
        # Lambda replacement wajib: template memuat \citep/\citet, dan re.sub
        # menafsirkan escape pada string replacement (bad escape \c).
        s = tab32_pattern.sub(lambda m: tab32_md, s)

    # Convert Gambar 3.1 (tikzpicture)
    if r'\label{fig:alur_penelitian}' in s:
        fig31_pat = re.compile(
            r'\\begin\{figure\}(?:\[[^\]]*\])?(?:(?!\\end\{figure\}).)*?\\label\{fig:alur_penelitian\}.*?\\end\{figure\}',
            re.DOTALL,
        )
        fig31_md = (
            "![Gambar 3.1 Diagram Alur Pelaksanaan Penelitian](images/diagram_alur_penelitian.png)\n\n"
            "**Gambar 3.1 Diagram Alur Pelaksanaan Penelitian**\n\n"
            "*Sumber: Dikembangkan oleh penulis untuk tahapan operasional penelitian, 2026.*"
        )
        s = fig31_pat.sub(lambda m: fig31_md, s)

    # Convert Table 3.3 (Jadwal Pelaksanaan Kegiatan Penelitian)
    if r'\label{tab:jadwal_penelitian}' in s:
        tab33_pat = re.compile(
            r'\\begin\{table\}(?:\[[^\]]*\])?(?:(?!\\end\{table\}).)*?\\label\{tab:jadwal_penelitian\}.*?\\end\{table\}',
            re.DOTALL,
        )
        tab33_md = """**Tabel 3.3 Jadwal Pelaksanaan Kegiatan Penelitian (Juli–Desember 2026)**

| No | Tahapan Kegiatan Penelitian | Jul | Agu | Sep | Okt | Nov | Des |
|:---:|:---|:---:|:---:|:---:|:---:|:---:|:---:|
| 1 | Identifikasi fenomena pasar dan perumusan topik | • | | | | | |
| 2 | Studi kepustakaan dan telaah jurnal ilmiah | • | • | | | | |
| 3 | Penyusunan naskah proposal penelitian (Bab I–III) | | • | • | | | |
| 4 | Bimbingan intensif dan revisi naskah penelitian | | • | • | • | • | • |
| 5 | Pelaksanaan Seminar Proposal Skripsi | | | | • | | |
| 6 | Uji coba instrumen kuesioner (*pilot test* $N = 30$) | | | | | | • |
| 7 | Pengumpulan data lapangan survei utama ($N = 333$) | | | | | | • |
| 8 | Tabulasi data dan pengolahan statistik (OLS, HC3, WLS) | | | | | | • |
| 9 | Penyusunan laporan Bab IV (Analisis) dan Bab V (Penutup) | | | | | | • |
| 10 | Ujian Sidang Tugas Akhir dan Komprehensif (akhir Desember 2026 / pasca-revisi) | | | | | | • |

*Keterangan: Kolom Jul–Des merujuk pada bulan kalender Juli sampai Desember 2026; pengumpulan data survei (pilot N = 30 dan sampel utama N = 333) berlangsung pada 8–23 Desember 2026.*"""
        s = tab33_pat.sub(lambda m: tab33_md, s)

    # Convert ALL Bab IV tables (both \begingroup...\begin{longtable}...\endgroup and \begin{table}...\end{table})
    if chapter_num >= 4:
        auto_tab_counter = [0]
        lt_pattern = re.compile(r'\\begingroup(?:(?!\\endgroup).)*?\\begin\{longtable\}.*?\\end\{longtable\}.*?\\endgroup', re.DOTALL)
        s = lt_pattern.sub(lambda m: _convert_latex_table_block(m.group(0), auto_tab_counter), s)
        tbl_pattern = re.compile(r'\\begin\{table\}(?:\[[^\]]*\])?.*?\\end\{table\}', re.DOTALL)
        s = tbl_pattern.sub(lambda m: _convert_latex_table_block(m.group(0), auto_tab_counter), s)

        # Convert Gambar 4.1 figure block to clean Markdown
        if r'\label{fig:simple_slopes}' in s:
            fig41_pattern = re.compile(r'\\begin\{figure\}(?:\[[^\]]*\])?(?:(?!\\end\{figure\}).)*?\\label\{fig:simple_slopes\}.*?\\end\{figure\}', re.DOTALL)
            def _conv_fig41(m):
                blk = m.group(0)
                m_c = re.search(r'\\caption\{', blk)
                cap_t = 'Analisis Kemiringan Bersyarat (*Simple Slopes*) Moderasi *Self-Control* ($N = 333$)'
                if m_c:
                    cap_t, _ = _extract_balanced_arg(blk, m_c.end() - 1)
                    cap_t = _strip_tex_braces_and_inline(cap_t).strip()
                src_t = '*Sumber: Data primer diolah peneliti (2026).*'
                m_fl = re.search(r'\\begin\{flushleft\}(.*?)\\end\{flushleft\}', blk, re.DOTALL)
                if m_fl:
                    fl_i = re.sub(r'\\(?:footnotesize|small)\b\s*', '', m_fl.group(1)).strip()
                    src_t = _strip_tex_braces_and_inline(fl_i).strip()
                return (
                    f"![Gambar 4.1 {cap_t}](images/gambar4_1_simple_slopes.png)\n\n"
                    f"**Gambar 4.1 {cap_t}**\n\n"
                    f"{src_t}"
                )
            s = fig41_pattern.sub(_conv_fig41, s)

    # Hierarchical section and subsection numbering via split
    parts = re.split(r'\\subsection\*?\{(.+)\}', s)
    new_text = parts[0]
    subsec_idx = 1
    for i in range(1, len(parts), 2):
        sub_title = parts[i].strip()
        sub_title = _strip_tex_braces_and_inline(sub_title)
        
        sub_body = parts[i + 1]
        subsubsec_idx = 1
        
        def replace_subsub(m):
            nonlocal subsubsec_idx
            sstitle = m.group(1).strip()
            sstitle = _strip_tex_braces_and_inline(sstitle)
            res = f"\n### {chapter_num}.{subsec_idx}.{subsubsec_idx} {sstitle}\n"
            subsubsec_idx += 1
            return res
        
        sub_body = re.sub(r'\\subsubsection\{(.+)\}', replace_subsub, sub_body)
        if chapter_num >= 6:
            new_text += f"\n## {sub_title}\n" + sub_body
        else:
            new_text += f"\n## {chapter_num}.{subsec_idx} {sub_title}\n" + sub_body
            subsec_idx += 1
    
    s = new_text
    s = re.sub(r'\\paragraph\{([^}]+)\}', r'\n**\1**\n', s)

    # Convert citations using bibcite mapping (APA 7th two-way: 'dan' narrative, '&' parenthetical)
    def _clean_author(auth, conj='dan'):
        return auth.replace(' and ', f' {conj} ')

    def resolve_citep(match):
        keys = [k.strip() for k in match.group(1).split(',')]
        res = []
        for k in keys:
            if k in cite_dict:
                res.append(f"{_clean_author(cite_dict[k][0], '&')}, {cite_dict[k][1]}")
            else:
                res.append(k)
        return f"({'; '.join(res)})"

    def resolve_citet(match):
        keys = [k.strip() for k in match.group(1).split(',')]
        res = []
        for k in keys:
            if k in cite_dict:
                res.append(f"{_clean_author(cite_dict[k][0], 'dan')} ({cite_dict[k][1]})")
            else:
                res.append(k)
        return "; ".join(res)

    def resolve_citealp(match):
        keys = [k.strip() for k in match.group(1).split(',')]
        res = []
        for k in keys:
            if k in cite_dict:
                res.append(f"{_clean_author(cite_dict[k][0], '&')}, {cite_dict[k][1]}")
            else:
                res.append(k)
        return '; '.join(res)

    s = re.sub(r'\\citealp\{([^}]+)\}', resolve_citealp, s)
    s = re.sub(r'\\citep\{([^}]+)\}', resolve_citep, s)
    s = re.sub(r'\\citet\{([^}]+)\}', resolve_citet, s)
    s = re.sub(r'\\cite\{([^}]+)\}', resolve_citep, s)

    # Convert math equations with preserved equation numbers \tag{X.Y}
    eq_num_map = {
        'eq:sampel_overall': '3.1',
        'eq:sampel_individual': '3.2',
        'eq:model1_regresi': '3.3',
        'eq:model2_mra': '3.4',
        'eq:empiris_m1': '4.1',
        'eq:empiris_m2': '4.2',
    }

    def _conv_equation_block(match):
        inner = match.group(1).strip()
        m_lbl = re.search(r'\\label\{([^}]+)\}', inner)
        lbl = m_lbl.group(1).strip() if m_lbl else ''
        inner_clean = re.sub(r'\\label\{[^}]+\}', '', inner).strip()
        eq_num = eq_num_map.get(lbl)
        if eq_num:
            return f'\n$${inner_clean} \\tag{{{eq_num}}}$$\n'
        return f'\n$${inner_clean}$$\n'

    s = re.sub(r'\\begin\{equation\}(.*?)\\end\{equation\}', _conv_equation_block, s, flags=re.DOTALL)
    s = re.sub(r'\\\[\s*(.*?)\s*\\\]', r'\n$$\1$$\n', s, flags=re.DOTALL)

    # Convert formatting (supports nested braces like \textbf{$r_{\text{hitung}}$} and \textbf{\emph{Adjusted} $R^2$})
    s = _strip_tex_braces_and_inline(s)
    s = s.replace(r'\%', '%')
    s = s.replace(r'\_', '_')
    s = s.replace(r'\&', '&')
    s = s.replace('___PCT___', '%').replace('___AMP___', '&').replace('___US___', '_')
    s = s.replace(r'---', '—')
    s = s.replace(r'--', '–')
    s = clean_latex_accents(s)
    # Restore table markdown separator dashes if affected.
    # Self-anneal 03 Nov 2026: '---' -> '—' (em dash) juga merusak baris separator
    # tabel; tanpa normalisasi ini em dash bocor jadi baris palsu di DOCX.
    cleaned_lines = []
    for l in s.splitlines():
        if l.strip().startswith('|') and any(d in l for d in ('--', '–', '—')) and not any(c.isalnum() for c in l):
            l = l.replace('–', '---').replace('—', '---')
        cleaned_lines.append(l)
    s = '\n'.join(cleaned_lines)
    s = s.replace(r'\noindent', '')
    # Self-anneal 18 Sep 2026 (Simple Slopes DOCX): '\par' hanya sebagai perintah
    # mandiri — replace naif merusak '\partial' (turunan parsial), '\parindent',
    # '\parskip' sehingga rumus \frac bocor sebagai teks mentah di MD/DOCX.
    s = re.sub(r'\\par(?![A-Za-z])', '\n', s)
    s = re.sub(r'\\vspace\{[^}]+\}', '', s)
    s = re.sub(r'\\hspace\{[^}]+\}', '', s)

    # Clean lists & optional parameters (e.g., [noitemsep,topsep=2pt])
    s = re.sub(r'\\begin\{(enumerate|itemize)\}(\[[^\]]*\])?', '', s)
    s = re.sub(r'\\end\{(enumerate|itemize)\}', '', s)
    s = re.sub(r'\\item\s*', '\n- ', s)
    s = re.sub(r'\n\s*\n\s*-\s*', '\n- ', s)
    # Pedoman/kakak tingkat 23 Sep 2026: Rumusan Masalah (1.2) & Tujuan (1.3)
    # wajib penomoran angka 1-6 (bukan bullet) — selaras enumerate PDF.
    s = _number_rumusan_tujuan(s)

    # Clean table refs and figure refs (Bab I-V)
    ref_map = {
        'tab:penelitian_terdahulu': 'Tabel 2.1',
        'tab:ringkasan_penelitian': 'Tabel 2.1',
        'tab:skala_likert': 'Tabel 3.1',
        'tab:operasionalisasi': 'Tabel 3.2',
        'tab:jadwal_penelitian': 'Tabel 3.3',
        'tab:penyaringan_sampel': 'Tabel 4.1',
        'tab:demografi_responden': 'Tabel 4.2',
        'tab:deskriptif_butir': 'Tabel 4.3',
        'tab:deskriptif_konstruk': 'Tabel 4.4',
        'tab:validitas_pilot': 'Tabel 4.5',
        'tab:validitas_utama': 'Tabel 4.6',
        'tab:reliabilitas': 'Tabel 4.7',
        'tab:validitas_diskriminan': 'Tabel 4.8',
        'tab:asumsi_normalitas': 'Tabel 4.9',
        'tab:asumsi_multikolinearitas': 'Tabel 4.10',
        'tab:asumsi_hetero_linear': 'Tabel 4.11',
        'tab:mra_kelayakan': 'Tabel 4.12',
        'tab:mra_koefisien': 'Tabel 4.13',
        'tab:putusan_hipotesis': 'Tabel 4.14',
        'tab:simple_slopes': 'Tabel 4.15',
        'tab:robustness_4spek': 'Tabel 4.16',
        'tab:robustness_kuadratik': 'Tabel 4.17',
        'tab:sensitivitas_n220': 'Tabel 4.18',
    'tab:sensitivitas_n303': 'Tabel 4.18',
        'tab:sensitivitas_kontrol': 'Tabel 4.19',
        'tab:lampiran1_skrining': 'Lampiran 1A',
        'tab:lampiran1_likert': 'Lampiran 1B',
        'tab:lampiran2_kodebook': 'Lampiran 2A',
        'tab:lampiran2_audit': 'Lampiran 2B',
        'tab:lampiran3_pca': 'Lampiran 3A',
        'tab:lampiran3_paf_promax': 'Lampiran 3B',
        'tab:lampiran3_parallel': 'Lampiran 3C',
        'tab:lampiran3_ci': 'Lampiran 3D',
        'tab:lampiran3_n303': 'Lampiran 3E',
        'tab:lampiran3_wls': 'Lampiran 3F',
        'tab:lampiran3_paf4': 'Lampiran 3G',
        'fig:media_franchise_ranking': 'Gambar 1.1',
        'fig:pokemon_card_growth': 'Gambar 1.2',
        'fig:pricecharting_disparity': 'Gambar 1.3',
        'fig:rerangka_penelitian': 'Gambar 2.1',
        'fig:rerangka': 'Gambar 2.1',
        'fig:alur_penelitian': 'Gambar 3.1',
        'fig:simple_slopes': 'Gambar 4.1',
        'eq:sampel_overall': 'Persamaan (3.1)',
        'eq:sampel_individual': 'Persamaan (3.2)',
        'eq:model1_regresi': 'Persamaan (3.3)',
        'eq:model2_mra': 'Persamaan (3.4)',
        'eq:f_change': 'Persamaan (3.5)',
        'eq:empiris_m1': 'Persamaan (4.1)',
        'eq:empiris_m2': 'Persamaan (4.2)',
    }
    s = re.sub(r'Tabel~\\ref\{([^}]+)\}', lambda m: ref_map.get(m.group(1), 'Tabel'), s)
    s = re.sub(r'Gambar~\\ref\{([^}]+)\}', lambda m: ref_map.get(m.group(1), 'Gambar'), s)
    s = re.sub(r'Persamaan~\\ref\{([^}]+)\}', lambda m: ref_map.get(m.group(1), 'Persamaan'), s)
    s = re.sub(r'~?\\ref\{([^}]+)\}', lambda m: ref_map.get(m.group(1), ''), s)

    # Clean residual LaTeX non-breaking space (~) and control-space (.\ )
    s = s.replace('~', ' ')
    s = s.replace(r'.\ ', '. ')

    # Clean extra blank lines
    s = re.sub(r'\n{3,}', '\n\n', s)

    return s.strip()


def _number_rumusan_tujuan(s: str) -> str:
    """Renumber `- ` items to `1.`-`6.` inside 1.2 & 1.3 sections only."""
    lines = s.splitlines()
    out = []
    in_target = False
    counter = 0
    for ln in lines:
        stripped = ln.strip()
        if stripped.startswith('## '):
            in_target = stripped in ('## 1.2 Perumusan Masalah',
                                     '## 1.3 Tujuan Penelitian')
            counter = 0
            out.append(ln)
            continue
        if in_target and stripped.startswith('- '):
            counter += 1
            out.append('%d. %s' % (counter, stripped[2:].lstrip()))
            continue
        out.append(ln)
    return '\n'.join(out)

if __name__ == '__main__':
    main()
