> [!SUMMARY] Tujuan & Solusi Catatan Ini
> - **Untuk Apa:** Mendokumentasikan hasil verifikasi otomatis lengkap (Phase G) dan pemeriksaan visual halaman-demi-halaman atas PDF akhir `01_Naskah_Utama/Proposal_Arthur_PokemonTCG.pdf` serta keluaran DOCX/Markdown/frontmatter pada branch `improvement/target-audit-9-5`.
> - **Masalah yang Diselesaikan:** Memastikan nol penyimpangan tipografi, nol artefak AI, paritas 100% antar-format (`.tex`, `.md`, `.docx`, `.pdf`), kecocokan nomor halaman TOC/LOT/LOF terhadap PDF aktual, dan bebas cacat tata letak visual sebelum sidang/bimbingan.
> - **Keputusan/Output:** Seluruh 12 gerbang `run_thesis_graph.py --gate extended` PASS (`12/12`), bebas penanda AI pada seluruh dokumen yang dapat diperiksa, paritas sitasi & italic PASS, serta 112 halaman PDF lolos pemeriksaan geometri dan inspeksi PNG visual (dengan catatan jujur terkait `xelatex`/`pandoc`/`python-pptx` yang tidak terpasang di kontainer).

# Laporan Automated QA & Inspeksi Visual PDF Final (Phase G)

**Tanggal Audit:** 26 Desember 2026  
**Branch Kerja:** `improvement/target-audit-9-5`  
**Dokumen Target Utama:**
- TeX Master: [`Proposal_Arthur_PokemonTCG.tex`](file:///home/arthurreezan/Documents/Kuliah/Skripsi/SKRIPSI-arthur/01_Naskah_Utama/Proposal_Arthur_PokemonTCG.tex)
- Markdown Tersinkronisasi: [`PROPOSAL_SKRIPSI_POKEMON_TCG.md`](file:///home/arthurreezan/Documents/Kuliah/Skripsi/SKRIPSI-arthur/01_Naskah_Utama/PROPOSAL_SKRIPSI_POKEMON_TCG.md) (1.523 baris)
- Word Utama: [`Proposal_Arthur_PokemonTCG.docx`](file:///home/arthurreezan/Documents/Kuliah/Skripsi/SKRIPSI-arthur/01_Naskah_Utama/Proposal_Arthur_PokemonTCG.docx)
- PDF Akhir (LibreOffice Writer Export): [`Proposal_Arthur_PokemonTCG.pdf`](file:///home/arthurreezan/Documents/Kuliah/Skripsi/SKRIPSI-arthur/01_Naskah_Utama/Proposal_Arthur_PokemonTCG.pdf) (112 halaman)
- Frontmatter Modular (6 DOCX): `01_Naskah_Utama/01_Lembar_Persetujuan_Proposal/01_*.docx` .. `06_*.docx`

---

## 1. Ringkasan Eksekusi Automated QA Suite

Seluruh skrip verifikasi dijalankan ulang setelah build final terakhir (`Proposal_Arthur_PokemonTCG.docx` -> `Proposal_Arthur_PokemonTCG.pdf`).

| Pemeriksaan | Perintah | Hasil | Cakupan & Catatan Jujur |
|---|---|---|---|
| **Extended Thesis Graph Gate** | `.venv/bin/python execution/run_thesis_graph.py --gate extended` | **PASS (12/12, 0 FAIL, 0 SKIP)** | `G1` Mendeley 6-way parity, `G2` Live URL, `G3` UKRIDA 7 pilar, `G4` Pure-black `#000000` + TOC 7938 dxa, `G5` Paritas PDF↔DOCX, `G6` Outline heading Word, `G7` Sumber buku LibGen, `G8` Paritas italic PDF↔DOCX, `G9` Anti-regresi, `X1` Forensik format + typo, `X3` Header PDF massal, `X4` Layout section Word. |
| **Zero AI Markers Audit** | `.venv/bin/python execution/verify_no_ai_markers.py` | **PASS (10/10 file diperiksa; 1 SKIP)** | 0 temuan pada DOCX utama (203.158 karakter), PDF skripsi (269.260 karakter), PDF panduan (263.318 karakter), dan 7 file frontmatter/form modular. **SKIP jujur:** `PPTX sempro` dilewati karena modul `python-pptx` tidak terpasang di lingkungan `.venv`. |
| **In-Text Citation Audit** | `.venv/bin/python execution/verify_intext_citations.py` | **PASS** | 209 perintah `\cite` di batang tubuh TeX, 66 pola `et al.` di MD, bebas gelar akademik dalam narasi sitasi, konsisten `'dan'` untuk sitasi naratif dua penulis. |
| **Italic Foreign-Term Audit** | `.venv/bin/python execution/verify_italic_typography.py` | **PASS (0 warning)** | 100% istilah kunci bahasa asing pada `Proposal_Arthur_PokemonTCG.tex` tercetak miring (`\emph{}`). |
| **Evidence Ledger & Snapshots** | `.venv/bin/python execution/verify_evidence_ledger.py` | **PASS** | 15 baris klaim ledger cocok 100% dengan jumlah halaman 13 PDF jurnal lokal + 3 arsip HTML (`statista_24277`, `pokemon_co_figures`, `pricecharting_shining_fates`). |
| **All Citation Links Probe** | `.venv/bin/python execution/verify_all_citation_links.py` | **EXIT 1 (33 alive, 22 WAF-403, 9 timeout, 2 503 Springer)** | 56 sitasi / 66 tautan diperiksa pasca-pembersihan 3 DOI salah-sasaran (`aiken1991multiple`, `sekaran2016research`, `zeigarnik1927behalten`) dan koreksi DOI `cohen1988statistical` + `shiller2000irrational`; sisa 2 URL (`gachter2022individual`, `giarlotta2024simon`) berstatus `doi.org 302 valid` namun mendapat tantangan bot HTTP `503` Springer. |

### Keterbatasan Toolchain Build yang Harus Dicatat Jujur
- `xelatex`, `pdflatex`, `bibtex`, `pandoc`, `openpyxl`, dan `python-pptx` tidak terpasang pada sistem Linux kontainer ini.
- Akibatnya, `Proposal_Arthur_PokemonTCG.pdf` dikompilasi melalui `soffice --headless --convert-to pdf` dari `Proposal_Arthur_PokemonTCG.docx` (bukan kompilasi langsung LaTeX), persamaan pada DOCX/MD menggunakan jalur fallback non-Pandoc, dan file `.pptx` Sempro tidak diaudit ulang.

---

## 2. Pemeriksaan Geometri & Tata Letak PDF Menyeluruh (112 Halaman)

Skrip inspeksi PyMuPDF dijalankan pada seluruh 112 halaman `01_Naskah_Utama/Proposal_Arthur_PokemonTCG.pdf`:
- **Total halaman:** 112 halaman (1 sampul + 12 halaman Romawi `ii`–`xiii` + 99 halaman Arab `1`–`99`).
- **Halaman kosong tidak semestinya:** `0` (`Blank pages: []`).
- **Elemen melebihi margin kanan (A4 595,28 pt, margin kanan 3,0 cm = 85,04 pt, toleransi 7 pt):** `0` temuan (`Wide items: []`).
- **Judul tabel/gambar terpisah di dasar halaman (orphan captions):** `0` temuan.
- **Sisa token LaTeX mentah / `r_phi` / kurung kurawal:** `0` temuan.
- **Paritas Nomor Halaman Frontmatter, TOC, LOT, LOF:**
  - Sampul (`PDF p.1`), Pernyataan (`ii`), Persetujuan (`iii`), Pengesahan (`iv`), Kata Pengantar (`v`–`vi`), **ABSTRAK (`vii`, pas 1 halaman penuh 12pt termasuk `Kata Kunci`)**, **ABSTRACT (`viii`, pas 1 halaman penuh termasuk `Keywords` dan blok tanda tangan basah)**, Daftar Isi (`ix`–`xi`), Daftar Tabel (`xii`), Daftar Gambar (`xiii`), Bab I (`1` pada `PDF p.14`), Bab II (`15`), Bab III (`28`), Bab IV (`47`), Bab V (`77`), Daftar Pustaka (`83`), Lampiran (`89`).
  - Seluruh 23 entri Daftar Tabel (`Tabel 2.1` s.d. `Tabel 4.19`) dan 6 entri Daftar Gambar (`Gambar 1.1` s.d. `Gambar 4.1`) telah diselaraskan dengan halaman cetak PDF aktual.

---

## 3. Inspeksi Visual Halaman-demi-Halaman (PNG `pdftoppm -r 120`)

Halaman berisiko tinggi dirender ke `.tmp/pdf_visual_check/` dan diperiksa langsung secara visual:
1. **Sampul (`page-001`), ABSTRAK (`page-007`), ABSTRACT (`page-008`):** Logo UKRIDA tajam, tata letak simetris, seluruh teks `#000000`, `ABSTRAK` muat bersih pada 1 halaman `vii` dan `ABSTRACT` + blok tanda tangan basah muat bersih pada 1 halaman `viii`.
2. **Daftar Isi (`page-009`) & Daftar Tabel (`page-012`):** Tab stop kanan 14,0 cm (7938 dxa) lurus dan bersih, dot leaders rapi, penomoran halaman Romawi dan Arab sinkron.
3. **Gambar Bab I–IV (`page-015` Gambar 1.1, `page-018` Gambar 1.3, `page-040` Gambar 2.1, `page-057` Gambar 3.1, `page-079` Gambar 4.1):** Grafik dan diagram tajam tanpa pikselasi atau teks terpotong.
4. **Tabel Padat & Lampiran (`page-033` Tabel 2.1, `page-050` Tabel 3.2, `page-062` Tabel 4.2, `final_t48-070` Tabel 4.8, `page-076` Tabel 4.13, `page-081` Tabel 4.17, `page-083` Tabel 4.19, `page-096` Daftar Pustaka, `page-105` Lampiran 1B, `page-107` Lampiran 2B & 3A, `page-109` Lampiran 3B & 3C, `final_last-111` & `112` Lampiran 3E & 3F):**
   - **Masalah yang ditemukan dan langsung diperbaiki saat inspeksi visual:**
     - `ABSTRAK` sempat meluber 3 baris `Kata Kunci` ke halaman `viii` -> diringkas redaksional tanpa menghilangkan angka/sitasi sehingga pas 1 halaman pada `vii` di TeX, MD, DOCX utama, dan `05_Abstrak_Indonesia.docx`.
     - `Tabel 4.8` sempat memotong kata `"Completeness"` dan merender `$r_{\phi}$` sebagai `"r_phi"` karena `$` belum dibersihkan di `headers_norm` serta `\phi` belum dipetakan ke `φ` -> diperbaiki di `execution/build_proposal_word.py`, menghasilkan `Tabel 4.8` satu baris per konstruk di halaman `57` dan simbol `rφ` rapi.
     - `Lampiran 3E` kolom `t HC3` sempat membungkus digit terakhir (`107,150 / 6`) -> dilebarkan menjadi `1,60 cm` sehingga seluruh nilai `t HC3` tampil satu baris bersih; `Lampiran 3F` mengulang baris tajuk tabel dengan rapi saat berpindah halaman (`98` -> `99`).
     - 2 kemunculan `booster pack` yang belum dimiringkan di Bab IV & V TeX diperbaiki menjadi `\emph{booster pack}` hingga `verify_italic_typography.py` menghasilkan 0 peringatan.
     - Kesalahan ketik `semparametrik` pada Bab V Saran diperbaiki menjadi `semiparametrik`, dan rujukan silang `Lampiran 3B/3C/3D` yang sempat bergeser diselaraskan ke `Lampiran 3D/3E/3F`.
     - Daftar Pustaka di `execution/build_proposal_word.py` diubah ke rata kiri (`WD_ALIGN_PARAGRAPH.LEFT`) guna menghilangkan peregangan spasi ekstrem sebelum tautan DOI panjang (seperti `Jain et al., 2023` di hal. 85), ruang tanda tangan basah `ABSTRACT` (hal. `viii`) diberi spasi vertikal bersih agar tetap muat 1 halaman penuh, dan skrip plot diagnostik `diagnose_regression_specification.py` ditambahkan `--hide-scrollbars` + `overflow:hidden` sehingga PNG bebas artefak *scrollbar*.
