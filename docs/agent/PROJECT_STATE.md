# Project State — Skripsi Arthur


## CURRENT CANONICAL STATE — D48 (26 Desember 2026)

**Ekspor final yang menjadi basis revisi:** file Excel Google Forms yang diunggah penulis pada 26 Desember 2026 (SHA-256 `3967c4fa9f03f537b96c16666ea980f97c2bab02e582db29435a658ed0331204`). File memiliki 341 respons dan 39 kolom; file mentah tidak disalin ke GitHub.

- **341 respons mentah → 333 respons lengkap dan eligible.** Delapan respons gagal screening/berhenti sebelum 27 item Likert (7 gagal S4; 1 gagal S3). Tidak ada imputasi.
- **Analisis utama sementara N=333**, termasuk 30 respons pertama yang disebut pilot; **sensitivitas N=303** mengeluarkan 30 respons dengan S4 “Dalam 6 bulan terakhir” tetapi P4 “0 kali”. Pooling pilot memerlukan sign-off pembimbing.
- 108 pasangan S4 “6–12 bulan terakhir” dan P4>0 dicatat sebagai ambiguitas cakupan pertanyaan, bukan kontradiksi otomatis atau dasar eksklusi.
- Ekspor final tidak mereproduksi blok batch 100 timestamp pada snapshot lama. Jangan gunakan filter `--exclude-batch` untuk ekspor final ini tanpa bukti lineage.
- Urutan kolom tidak stabil; P3a berada di kolom mentah ke-10 pada ekspor final. Selalu map berdasarkan teks header.
- MRA N=333 direproduksi: Model 1 R²=0,5539; Model 2 R²=0,6589; ΔR²=0,1049. H1/H3/H4/H6 didukung; H2/H5 tidak didukung.
- Ramsey RESET tetap signifikan (OLS power 2/3; uji Wald HC3 fitted²+fitted³ p<0,001); empat suku kuadratik X1/X2/X3/M tidak signifikan bersama. Bentuk fungsi belum terselesaikan.
- Skrip `execution/analyze_bab4.py` default `--split-by none` agar pilot dipool sesuai spesifikasi naskah; gunakan `--split-by head` hanya jika pembimbing secara eksplisit memutuskan pilot dikeluarkan. Tidak gunakan `--exclude-batch` pada ekspor final.
- Pemeriksaan pengukuran: prosedur yang sebelumnya diberi label EFA adalah PCA 5 komponen Varimax; angka PC1 bukan AVE. Klaim AVE/Fornell–Larcker telah ditarik. Analisis paralel 2.000 permutasi menyarankan 4 faktor; PAF-Promax 5 faktor dipaksakan membentuk pola lima grup yang bersih, tetapi solusi 4 faktor menempatkan Y dan X1 pada faktor dominan yang sama dengan pemisahan item Y yang lebih lemah. Validitas diskriminan belum terkonfirmasi.
- PAF-Promax dan analisis paralel kini direkam pada Lampiran 3; diagnostik visual residual/fitted telah dijalankan.
- **Etika:** catatan repositori menyebut pembimbing telah memberikan persetujuan lisan terkait usia minimal 17 tahun dan informed consent mandiri. Catatan lisan ini bukan dokumen persetujuan komite etik/IRB; naskah hanya boleh menyatakan hal yang benar-benar dapat dibuktikan.
- PR peningkatan mutu #1 tetap draft pada branch `improvement/target-audit-9-5`; `main` tidak diubah dan tidak ada merge.

**Dokumen audit saat ini:** `docs/improvement/AUDIT_DATASET_FINAL_341_REKONSILIASI.md`, `REPRODUKSI_ANALISIS_DATASET_FINAL_341.md`, `AUDIT_STRUKTUR_PENGUKURAN_FINAL_341.md`, serta `EXECUTION_PLAN_TARGET_9_5.md`.

Last verified: 2026-12-25 (WIB, sesi Antigravity — remediasi audit F001–F026 & verifikasi 12/12 PASS)
Status: **D46 kanonis + D47 remediasi audit (`F001–F026`) terverifikasi (25 Des 2026):** seluruh 26 temuan audit eksternal selesai dituntaskan pada `01_Naskah_Utama/Proposal_Arthur_PokemonTCG.tex`, `references.bib`/`.aux`/`.bbl` (**56/56 paritas** + `mehrabian1974approach` & `uu2013adminduk`, tanpa anotasi `pengganti`), skrip pembangun (`sync_markdown_from_tex.py` dengan generator DP APA 7th, `build_proposal_word.py` dengan `<w:cantSplit/>`/`<w:tblHeader/>`, `extract_frontmatter_pages.py`, `verify_italic_parity.py`), 5 diagram bersih `01_Naskah_Utama/images/*.png`, `PROPOSAL_SKRIPSI_POKEMON_TCG.md` (`1300` baris, DP APA 7th + `Lampiran 1A/1B`), `Proposal_Arthur_PokemonTCG.docx` (`619` paragraf, `30` tabel, `56` bookmark DP, `327` sitasi aktif, `28` LOT/LOF, `88` TOC), `Proposal_Arthur_PokemonTCG.pdf` (**99 halaman**; `ABSTRAK` `vii` dan `ABSTRACT` `viii` pas 1 halaman), serta 6 DOCX frontmatter modular. Verifikasi final pasca-edit terakhir: `verify_docx_typography.py` PASS, `verify_pdf_docx_parity.py` PASS, `verify_no_ai_markers.py` PASS (`0` temuan DOCX/PDF/Panduan/modular; PPTX SKIP karena `python-pptx` tidak tersedia), dan `run_thesis_graph.py --gate extended` **12/12 PASS**. Menunggu konfirmasi manusia untuk pengisian `[NIDN_*]`/nama Kaprodi aktif, penyampaian `Q36` ke pembimbing, dan persetujuan commit/push Git.

## Canonical project

- Repository root: `/home/arthurreezan/Documents/Kuliah/Skripsi/SKRIPSI-arthur`.
- Model: Hedonic Motivation ($X_1$), Desire for Completeness ($X_2$), Speculative Motive ($X_3$) → Impulsive Buying ($Y$); Self-Control ($M$) neutral moderation (`memoderasi`, H4–H6); [[decisions/two-stage-mean-centered-mra]].
- Sample wording: minimum 111 responden *usable* (D41; Green 1991, $N \ge 50 + 8k = 111$), termasuk pilot $N = 30$ dalam sampel utama (`--split-by none`).
- Instrument: 27 first-order items (`Y=6, X1=5, X2=5, X3=5, M=6`), consent `C0`, 4 screening (`S1–S4`), 6 profil (`P1, P2, P3, P3a, P4, P5`).

## Verified instrument state

- Live Form ID: `1W23UT6NnR1xchMGuQK_cIVctXGI3xPfPAUwsUJ7Z0Ws` (sheet `15Qr6064kOsp6x2ALlQr3QwZvba7JVDhQRVPhxk-SjhQ`), `revisionId 00000030`, `isAcceptingResponses=true`.
- Structure: 50 items, 12 pageBreak (13 halaman), 38 pertanyaan (33 required), `emailCollectionType=DO_NOT_COLLECT`, kontak `arthur.312023002@civitas.ukrida.ac.id`.
- S1–S4 tetap 4 halaman terpisah (menggabungkan merusak routing Google Forms); P3a kolom ke-39 di Sheets.
- `PATCH_D45_S3_P5_P3a.gs` **SUPERSEDED**; jangan jalankan `.gs` patch lama terhadap form live.

## Data respons & integritas (D46 historis; disupersesi oleh D48, 26 Des 2026)

- Sumber otoritatif D46: `.tmp/sheet_responses.csv` irisan data beku **328 baris respons** (tanpa `--exclude-batch`, tanpa `--max-rows`, `--split-by none`) dengan arsip keluaran deterministik di `03_Instrumen_&_Data_Survei/03_Output_SPSS_MRA/bab4_n328/` (`hasil_analisis.json` sebagai sumber angka kanonis; `LAPORAN_BAB4.md` header telah diselaraskan; `log_kontradiksi_s4_p4.csv`). Atas temuan audit `F007`/`F014` dan transparansi prosedur, Subbab 3.2.3 & 4.1.1 kini menjelaskan kronologi pengumpulan `5–23 Des 2026`, penyertaan sesi komunitas 100 baris dengan pendampingan pengisian dari jawaban lisan (`23 Des 2026`), loncatan urutan waktu baris `146 -> 147`, serta **uji sensitivitas non-sesi komunitas $N = 220$ (`Tabel 4.18`)** yang membuktikan heteroskedastisitas menghilang (BP $p = 0{,}305$) dan moderasi H4–H6 tampil lebih kuat pada $N = 220$ (sehingga estimasi utama $N = 320$ konservatif).
- **328 total baris beku** → **8 baris** gagal screening (`C0, S1–S4`) → **320 sampel utama bersih** (termasuk pilot $N = 30$; **+209** atas ambang D41 = 111), lengkap 27 butir Likert, 0 duplikat, 0% straight-lining, tanpa imputasi, dan mencakup 100% delapan kecamatan Jakarta Barat pada `P3`.
- Mutu & audit data: validitas diskriminan & konvergen (**Tabel 4.8**, AVE `0,7714–0,8184`, $\sqrt{\text{AVE}} \ge 0{,}8783$, $\text{HTMT}_{\text{maks}} = 0{,}5878$, Harman CMB PCA = `38,14%`, EFA 5 faktor Varimax = `78,94%`); **19/320 kontradiksi S4 "6 bulan terakhir" vs P4 "0 kali"** diarsipkan ke `bab4_n328/log_kontradiksi_s4_p4.csv` dan diuji pada **sub-sampel sensitivitas $N = 301$**; `P3a` kosong 1 baris (opsional D45); serta **Tabel 4.17** menguji model kuadratik + interaksi HC3 membuktikan moderasi H6 bertahan kokoh ($b = -0{,}1918$; $p_{\text{HC3}} = 0{,}001$).

## Pilot, asumsi & MRA ($N = 320$ Primer + $N = 301$ Sensitivitas)

- Pilot $N = 30$ (`r`-tabel df=28 = 0,361): Cronbach's Alpha `Y = 0,8891`, `X1 = 0,7640`, `X2 = 0,9035`, `X3 = 0,9108`, `M = 0,8316`; butir **M2** memiliki $r_{\text{corrected}} = 0{,}2637 < 0{,}30$ ($r_{\text{hitung}} = 0{,}4178$), dan `X1_4` $r_{\text{corrected}} = 0{,}3465$ ($r_{\text{hitung}} = 0{,}5655$) dipertahankan atas dasar domain konseptual. Pada sampel utama **$N = 320$** ($df = 318$, $r_{\text{tabel}} = 0{,}1097$), **seluruh 27 butir valid** ($r_{\text{hitung}} = 0{,}8654$--$0{,}9165$; $r_{\text{corrected}} = 0{,}7867$--$0{,}8764$; `M2` $0{,}8686$ / $0{,}8083$) dengan Cronbach's Alpha tinggi (`Y = 0,9556`, `X1 = 0,9258`, `X2 = 0,9385`, `X3 = 0,9293`, `M = 0,9533`; sensitivitas $N = 301$: `0,9272`--`0,9544`).
- Asumsi klasik ($N = 320$, Model 2): normalitas residual terpenuhi (Shapiro-Wilk $W = 0{,}9924$, $p = 0{,}101$; KS $D = 0{,}0335$, $p = 0{,}594$); multikolinearitas aman (VIF Model 1 `1,0396`--`1,4079`; VIF Model 2 `1,0813`--`1,4713`); **Breusch-Pagan $LM = 14{,}9959$, $p = 0{,}036$ mendeteksi heteroskedastisitas** (walau Glejser 4-pred $p = 0{,}094$ & 7-pred $p = 0{,}179$) sehingga SE robust HC3 dan WLS wajib menjadi pengaman inferensi; **blok kuadratik signifikan** pada Model 1 ($F(4,311) = 8{,}3063, p < 0{,}001$) dan Model 2 ($F(4,308) = 10{,}5621, p < 0{,}001$) terutama dari $X_{3c}^2$ dan $M_c^2$, serta Ramsey RESET signifikan ($p \le 0{,}004$); tanpa uji autokorelasi (*cross-sectional*, D38).
- MRA 2 tahap mean-centered ($N = 320$): Model 1 $R^2 = 0{,}4885$ (adj $R^2 = 0{,}4820$, $F(4,315) = 75{,}2048$, $p < 0{,}001$); Model 2 $R^2 = 0{,}5361$ (adj $R^2 = 0{,}5256$, $F(7,312) = 51{,}4981$, $p < 0{,}001$); $\Delta R^2 = 0{,}0476$ ($F(3,312) = 10{,}6620$, $p < 0{,}001$).
- Keputusan H1--H6 & robustness (`320 OLS`, `320 HC3`, `301 OLS/HC3`, `WLS 320`): **H1** ($b = +0{,}3976$), **H2** ($b = +0{,}4105$), **H3** ($b = +0{,}2766$), dan **H6** ($b = -0{,}1847$; $p_{\text{OLS}} = 0{,}001$; $p_{\text{HC3}} = 0{,}017$; $N=301$ $p_{\text{HC3}} = 0{,}036$; WLS $p = 0{,}046$) **didukung konsisten**. **H4** ($b = -0{,}1165$; $p_{\text{OLS}} = 0{,}030$; $p_{\text{HC3}} = 0{,}062$) bersifat **batas (*borderline*)** dan tidak signifikan pada $N = 301$/WLS. **H5** ($b = -0{,}0616$; $p_{\text{OLS}} = 0{,}239$; $p_{\text{HC3}} = 0{,}271$) **tidak didukung** (*belum ada bukti moderasi pada sampel ini*). Simple slopes: $X_1 \rightarrow Y$ tetap signifikan pada $+1\,\text{SD}$ ($b = 0{,}2871$; $p_{\text{OLS}} = 0{,}0003$; $p_{\text{HC3}} = 0{,}001$), $X_2 \rightarrow Y$ signifikan di semua taraf ($0{,}4689 \rightarrow 0{,}3521$; $p < 0{,}001$), sedangkan $X_3 \rightarrow Y$ melemah hingga tidak signifikan pada $+1\,\text{SD}$ ($b = 0{,}1013$; $p_{\text{OLS}} = 0{,}191$; $p_{\text{HC3}} = 0{,}354$).

## Gate & keputusan terbuka

- Manuskrip `TUGAS AKHIR` (Model B Pedoman UKRIDA 2023): Bab I--V, `LAMPIRAN` (`Lampiran 1A/1B`), `PROPOSAL_SKRIPSI_POKEMON_TCG.md`, `Proposal_Arthur_PokemonTCG.docx`, `Proposal_Arthur_PokemonTCG.pdf` (**99 halaman** via LibreOffice), `Gambar 1.1–4.1`, serta 6 file frontmatter modular tersinkron penuh ke `D46 + D47 (F001–F026)`.
- Provenance X3 (`F001–F002`): naskah utama, `Lampiran 1B`, dan draf jawaban Q36 di `02_Persiapan_Sidang/PANDUAN_BELAJAR_PROPOSAL.md` sudah selaras (**belum disampaikan ke Dr. Fredella Colline — human gate terbuka**).
- **Konfirmasi administratif (`G-6` / `F019`):** Template `[NIDN_DOSEN]`, `[NIDN_KAPRODI]`, dan `[ Materai Rp10.000 ]` telah diganti dengan blanko resmi `NIDN: _________________` dan `Meterai Rp10.000`; masih membutuhkan konfirmasi/pengisian manual **NIDN Dr. Fredella Colline**, konfirmasi nama **Kaprodi S1 Manajemen aktif** (`Rita Amelinda, S.E., M.M.` vs `Dr. Daniel Widjaja` pada skrip persetujuan), serta **NIDN Kaprodi**.
- **Konfirmasi kebijakan usia ≥17 FEB UKRIDA (24 Des 2026):** Arthur menyatakan Dr. Fredella Colline telah membaca naskah berkali-kali dan menyetujui kebijakan usia ≥17 tahun serta *informed consent* mandiri secara **lisan** selama bimbingan (tanpa berkas/screenshot terpisah); tercatat di `04_Riset_&_Metodologi/LOG_SESI_SECOND_BRAIN.md`.

## Berikutnya

- [ ] **Konfirmasi manual (`G-6`):** lengkapi NIDN pembimbing & Kaprodi serta pastikan nama Kaprodi S1 Manajemen aktif sebelum pencetakan/penandatanganan lembar formal.
- [ ] Review working tree & commit/push Git **hanya dengan persetujuan eksplisit Arthur** (pertahankan file untracked arsip & PSPP/`bab4_n328`).
- [ ] Sampaikan draf Q36 ke Dr. Fredella Colline saat bimbingan (*human gate*); jangan ubah form produksi (`revisionId 00000030`) tanpa izin eksplisit.
- [ ] Kompilasi ulang PDF dari `.tex` melalui `xelatex` + `bibtex` di lingkungan eksternal yang memiliki toolchain TeX (opsional; LibreOffice PDF 99 halaman saat ini terverifikasi 100%).
