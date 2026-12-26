# FINAL QA REPORT — RE-AUDIT D48 (`improvement/target-audit-9-5`)

> [!IMPORTANT]
> Laporan ini merangkum hasil pengujian terverifikasi **setelah suntingan terakhir** pada branch `improvement/target-audit-9-5`. Target skor audit internal (`9,5/10`) **tidak diklaim telah tercapai** sebelum dilakukan audit ulang independen dan seluruh *Human Gates* (`HG-01`–`HG-06`) diselesaikan oleh otoritas akademik terkait.

---

## 1. Ringkasan Eksekusi FASE 0 – FASE 5

- **Branch Aktif:** `improvement/target-audit-9-5` (`main` tidak disentuh dan tetap di `5080661`; PR tidak di-merge).
- **Workstream Terlaksana:** `WS-01` hingga `WS-16` telah diimplementasikan seluruhnya pada cakupan yang dapat dieksekusi agen.
- **Sumber Data & Angka:** Terkunci pada keluaran deterministik D48 (`341` baris mentah -> `8` gagal skrining -> `N = 333` sampel utama -> `N = 303` sub-sampel sensitivitas; `hasil_analisis.json`, `measurement_structure_results.json`, `regression_diagnostics_333.json`). Berkas mentah `.xlsx` (SHA-256 `3967c4...1204`) tetap berada di luar Git (`raw_input_committed: false`).

---

## 2. Hasil Pengujian Otomatis Pasca-Suntingan Terakhir

| Skrip Pengujian / Validator | Hasil Terakhir | Rincian & Batasan Teramati |
|---|---|---|
| `execution/run_thesis_graph.py --gate extended` | **12/12 PASS** | `G1–G9`, `X1`, `X3`, `X4` seluruhnya PASS (`0 FAIL`, `0 SKIP`) |
| `execution/verify_docx_typography.py` | **PASS** | `690` paragraf, `42` tabel, `127` entri TOC/LOT/LOF (`14,0 cm` dot-leader, `0 right_indent`); teks hitam `#000000` kecuali Cover emas (`#B8860B`) |
| `execution/verify_pdf_docx_parity.py` | **PASS** | PDF `118` halaman; `PERNYATAAN KEASLIAN`, `PERSETUJUAN`, `PENGESAHAN`, `BAB III`, `3.1.1` sinkron 100% |
| `execution/verify_json_table_parity.py` *(baru, WS-11)* | **PASS** | `431` asersi numerik terverifikasi 100% antara D48 JSONs dan tabel/narasi `.tex` & `.md` |
| `execution/verify_no_ai_markers.py` | **PASS** *(parsial)* | `0` temuan pada DOCX utama (`210.746` chars), PDF skripsi (`278.534` chars), PDF panduan, dan `8` DOCX modular; **PPTX `[SKIP]`** karena modul `pptx` tidak tersedia di `.venv` |
| `execution/verify_intext_citations.py` | **PASS** | `212` `\cite` di `.tex`, `68` `et al.`, `100%` kata hubung `dan` pada sitasi naratif dua penulis |
| `execution/verify_italic_typography.py` | **PASS** | `100%` istilah kunci asing tercetak miring di `.tex` |
| `execution/verify_evidence_ledger.py` | **PASS** | `15/15` entri ledger terpetakan ke halaman PDF terarsip + `3` snapshot web (`18 Sep 2026`) |
| `execution/verify_mendeley_integrity.py` | **PASS (8/8)** | Paritas 5-arah tepat `56/56` entri (`.tex`, `.md`, `.docx`, `.ris`, `.bib`); `3/3` tautan industri aktif |
| `execution/verify_word_outline.py` | **PASS** | `95` judul terstruktur bersih (`L0=18`, `L1=29`, `L2=48`) |
| `execution/verify_ukrida_compliance.py` | **PASS** | Margin `4.0–3.0–3.0–3.0 cm` tepat di seluruh section; `56` entri Daftar Pustaka tanpa nomor urut |
| `execution/verify_anti_regression.py` | **PASS** | `0` frasa terlarang `R01–R07`; seluruh unsur wajib `M01–M02` terpelihara |
| `execution/verify_all_citation_links.py` *(pra-suntingan akhir `.bbl`/`.bib`)* | **Keluar 1 (`HG-06`)** | `32` hidup / `22` terhalang bot (`403`/`468`) / `10` timeout publisher (`doi.org` valid); `2` entri Springer (`gachter2022individual`, `giarlotta2024simon`) `503` pada URL langsung meski `doi.org` 302 valid (`HG-06 OPEN`) |

---

## 3. Verifikasi Halaman PDF, Kalibrasi Daftar Isi, & Inspeksi Visual (`pdftoppm`)

- **Komposisi Halaman Total:** `118` halaman PDF (`Cover` [hal. `1`], frontmatter `i–xv` [hal. `2–16`], isi Arab `1–102` [hal. `17–118`]).
- **Halaman Kosong (< 20 karakter):** `0` (`[]`).
- **Kalibrasi TOC / LOT / LOF / LOE:** `0` ketidakcocokan untuk seluruh daftar frontmatter (`DAFTAR TABEL xiii`, `DAFTAR GAMBAR xiv`, `DAFTAR PERSAMAAN xv`), `23` tabel (`Tabel 2.1` s.d. `Tabel 4.19`), `6` gambar (`Gambar 1.1` s.d. `Gambar 4.1`), dan `6` persamaan (`Persamaan (3.1)` s.d. `Persamaan (4.2)`).
- **Halaman Kunci yang Diperiksa Visual via PNG Render (`pdftoppm -r 110`):**
  - `hal. 1` (Cover): Logo pentagram UKRIDA emas `5×5 cm` + teks Cover emas (`#B8860B`), tanpa nomor halaman — **bersih**.
  - `hal. 2` (*Halaman Judul* `i`): Teks hitam pekat `#000000`, tanpa nomor halaman tercetak (terhitung `i`) — **bersih**.
  - `hal. 5` (*Halaman Pengesahan* `iv` — dirender ulang pasca-perbaikan lebar kolom): Susunan `1. Ketua Penguji`, `2. Penguji I (Dosen Pembimbing)`, `3. Penguji II` sesuai Pedoman 2023 §2.1.e, tanda tangan `( ___________ )` rapi satu baris — **bersih**.
  - `hal. 6` (*Persetujuan Publikasi* `v`): Format non-eksklusif sesuai Lampiran 7 Pedoman 2023 — **bersih**.
  - `hal. 9–10` (*ABSTRAK* `viii` & *ABSTRACT* `ix`): Masing-masing **tepat 1 halaman**, termasuk blok tanda tangan `Mahasiswa` dan `Dosen Pembimbing` di `ABSTRACT` — **bersih**.
  - `hal. 11` (*DAFTAR ISI* `x`) & `hal. 16` (*DAFTAR PERSAMAAN* `xv`): Dot leader hingga `14,0 cm` rata kanan, hitam pekat — **bersih**.
  - `hal. 44` (*Gambar 2.1*), `hal. 65` (*Tabel 4.1*), `hal. 83` (*Gambar 4.1* & Subbab 4.5.5), `hal. 100` (*DAFTAR PUSTAKA*), `hal. 117` (*Lampiran 3G* PAF 4-Faktor) — **bersih**, tanpa pemotongan tabel/gambar.
  - `hal. 118` (*DAFTAR RIWAYAT HIDUP PENULIS* — dirender ulang pasca-perbaikan proporsi kolom `[4.8, 0.6, 8.6]` cm): Kolom `Keterangan`, `:`, dan `Data Penulis` (termasuk surel institusi) kini tampil rapi pada satu baris tanpa pemenggalan paksa — **bersih**.

---

## 4. Blocker Kontainer / Toolchain & Human Gates Terbuka

1. **Kompilasi Native LaTeX (`xelatex` / `bibtex`):** Tidak terpasang di kontainer ini (`pandoc`, `latexmk`, `biber`, `openpyxl`, `python-pptx`, dan TTF proprietary `Times New Roman` juga tidak terpasang). PDF utama (`Proposal_Arthur_PokemonTCG.pdf`) diproduksi secara deterministik dari pipeline resmi `Proposal_Arthur_PokemonTCG.docx` via LibreOffice Writer (`Liberation Serif`). Jika kampus mewajibkan kompilasi `.tex -> .pdf` murni XeLaTeX, jalankan `xelatex` + `bibtex` secara lokal pada mesin yang terinstal TeX Live.
2. **Human Gates Terbuka (Lihat [`MEMO_KEPUTUSAN_PEMBIMBING_D48.md`](docs/improvement/MEMO_KEPUTUSAN_PEMBIMBING_D48.md)):**
   - `HG-01` (**PENDING SUPERVISOR APPROVAL**): Pengesahan tertulis pembimbing atas *internal pilot pooling* `N=30` ke sampel utama `N=333`.
   - `HG-02` (**PENDING SUPERVISOR APPROVAL**): Pengesahan tertulis pembimbing atas basis utama `N=333` vs sensitivitas `N=303` (`30` kontradiksi S4–P4 + `108` pasangan ambiguitas cakupan).
   - `HG-03` (**NEEDS PROGRAM/ETHICS CONFIRMATION**): Konfirmasi tertulis Program Studi / komite etik mengenai kecukupan *informed consent* mandiri responden usia 17 tahun tanpa clearance IRB tertulis.
   - `HG-04` (**OPEN**): Pengisian NIDN pembimbing & Kaprodi, nama Ketua Penguji & Penguji II, tanggal sidang, Meterai Rp10.000, tanda tangan basah, serta biodata personal pada `DAFTAR RIWAYAT HIDUP PENULIS`.
   - `HG-05` (**OPEN**): Penyerahan privat file Excel mentah (SHA-256 `3967c4...1204`) ke pembimbing/penguji tanpa unggah publik ke GitHub.
   - `HG-06` (**OPEN**): Konfirmasi buka peramban manusia atas 2 DOI Springer (`gachter2022individual`, `giarlotta2024simon`) yang terkena HTTP 503 di mesin uji.
