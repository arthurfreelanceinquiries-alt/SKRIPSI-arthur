# Project State — Skripsi Arthur

Last verified: 2026-12-24 (WIB, sesi Antigravity — sinkronisasi N=320 selesai & terverifikasi penuh)
Status: **D46 kanonis terimplementasi & terverifikasi (24 Des 2026):** seluruh 20 butir sisa edit di `01_Naskah_Utama/Proposal_Arthur_PokemonTCG.tex`, skrip pembangun (`sync_markdown_from_tex.py`, `build_proposal_word.py`, `extract_frontmatter_pages.py`), grafik `01_Naskah_Utama/images/gambar4_1_simple_slopes.png` (`2460x1080`, dirender ulang via SVG + Brave headless tanpa menambah `matplotlib`), `01_Naskah_Utama/PROPOSAL_SKRIPSI_POKEMON_TCG.md`, `01_Naskah_Utama/Proposal_Arthur_PokemonTCG.docx`, `01_Naskah_Utama/Proposal_Arthur_PokemonTCG.pdf` (89 halaman; `ABSTRAK` `vii` dan `ABSTRACT` `viii` pas 1 halaman), dan 6 DOCX frontmatter modular telah disinkronkan penuh ke **$N = 320$ primer + $N = 301$ sensitivitas + $N = 30$ pilot**. Seluruh 4 gerbang verifikasi lulus: `verify_docx_typography.py` PASS, `verify_pdf_docx_parity.py` PASS, `verify_no_ai_markers.py` PASS (0 temuan), dan `run_thesis_graph.py --gate extended` **12/12 PASS**. Menunggu persetujuan eksplisit Arthur untuk commit/push Git serta penyampaian draf Q36 ke pembimbing (*human gate*).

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

## Data respons & integritas (D46 kanonis, 24 Des 2026)

- Sumber otoritatif D46: `.tmp/sheet_responses.csv` irisan data beku **328 baris respons** (tanpa `--exclude-batch`, tanpa `--max-rows`, `--split-by none`) dengan arsip keluaran deterministik di `03_Instrumen_&_Data_Survei/03_Output_SPSS_MRA/bab4_n328/` (`hasil_analisis.json` sebagai sumber angka kanonis; `LAPORAN_BAB4.md`, `log_kontradiksi_s4_p4.csv`). Narasi "gelombang acara komunitas 100 respons" dihapus penuh dari naskah atas persetujuan Arthur (Opsi a). Dokumen `07_Review_&_Audit/Respons_Integrity_2026-12-23/` serta `03_Instrumen_&_Data_Survei/03_Output_SPSS_MRA/bab4/` dipertahankan sebagai arsip historis pra-D46.
- **328 total baris beku** → **8 baris** gagal screening (`C0, S1–S4`) → **320 sampel utama bersih** (termasuk pilot $N = 30$; **+209** atas ambang D41 = 111), lengkap 27 butir Likert, 0 duplikat, 0% straight-lining, tanpa imputasi, dan mencakup 100% delapan kecamatan Jakarta Barat pada `P3`.
- Mutu & audit data: **19/320 kontradiksi S4 "6 bulan terakhir" vs P4 "0 kali"** diarsipkan ke `bab4_n328/log_kontradiksi_s4_p4.csv` dan diuji pada **sub-sampel sensitivitas $N = 301$**; `P3a` kosong 1 baris (opsional D45); tercatat 1 loncatan *timestamp* mundur (baris 146 $\rightarrow$ 147, rentang baris 147--328 bertanggal `8--23 Des 2026`).

## Pilot, asumsi & MRA ($N = 320$ Primer + $N = 301$ Sensitivitas)

- Pilot $N = 30$ (`r`-tabel df=28 = 0,361): Cronbach's Alpha `Y = 0,8891`, `X1 = 0,7640`, `X2 = 0,9035`, `X3 = 0,9108`, `M = 0,8316`; butir **M2** memiliki $r_{\text{corrected}} = 0{,}2637 < 0{,}30$ ($r_{\text{hitung}} = 0{,}4178$), dan `X1_4` $r_{\text{corrected}} = 0{,}3465$ ($r_{\text{hitung}} = 0{,}5655$) dipertahankan atas dasar domain konseptual. Pada sampel utama **$N = 320$** ($df = 318$, $r_{\text{tabel}} = 0{,}1097$), **seluruh 27 butir valid** ($r_{\text{hitung}} = 0{,}8654$--$0{,}9165$; $r_{\text{corrected}} = 0{,}7867$--$0{,}8764$; `M2` $0{,}8686$ / $0{,}8083$) dengan Cronbach's Alpha tinggi (`Y = 0,9556`, `X1 = 0,9258`, `X2 = 0,9385`, `X3 = 0,9293`, `M = 0,9533`; sensitivitas $N = 301$: `0,9272`--`0,9544`).
- Asumsi klasik ($N = 320$, Model 2): normalitas residual terpenuhi (Shapiro-Wilk $W = 0{,}9924$, $p = 0{,}101$; KS $D = 0{,}0335$, $p = 0{,}594$); multikolinearitas aman (VIF Model 1 `1,0396`--`1,4079`; VIF Model 2 `1,0813`--`1,4713`); **Breusch-Pagan $LM = 14{,}9959$, $p = 0{,}036$ mendeteksi heteroskedastisitas** (walau Glejser 4-pred $p = 0{,}094$ & 7-pred $p = 0{,}179$) sehingga SE robust HC3 dan WLS wajib menjadi pengaman inferensi; **blok kuadratik signifikan** pada Model 1 ($F(4,311) = 8{,}3063, p < 0{,}001$) dan Model 2 ($F(4,308) = 10{,}5621, p < 0{,}001$) terutama dari $X_{3c}^2$ dan $M_c^2$, serta Ramsey RESET signifikan ($p \le 0{,}004$); tanpa uji autokorelasi (*cross-sectional*, D38).
- MRA 2 tahap mean-centered ($N = 320$): Model 1 $R^2 = 0{,}4885$ (adj $R^2 = 0{,}4820$, $F(4,315) = 75{,}2048$, $p < 0{,}001$); Model 2 $R^2 = 0{,}5361$ (adj $R^2 = 0{,}5256$, $F(7,312) = 51{,}4981$, $p < 0{,}001$); $\Delta R^2 = 0{,}0476$ ($F(3,312) = 10{,}6620$, $p < 0{,}001$).
- Keputusan H1--H6 & robustness (`320 OLS`, `320 HC3`, `301 OLS/HC3`, `WLS 320`): **H1** ($b = +0{,}3976$), **H2** ($b = +0{,}4105$), **H3** ($b = +0{,}2766$), dan **H6** ($b = -0{,}1847$; $p_{\text{OLS}} = 0{,}001$; $p_{\text{HC3}} = 0{,}017$; $N=301$ $p_{\text{HC3}} = 0{,}036$; WLS $p = 0{,}046$) **didukung konsisten**. **H4** ($b = -0{,}1165$; $p_{\text{OLS}} = 0{,}030$; $p_{\text{HC3}} = 0{,}062$) bersifat **batas (*borderline*)** dan tidak signifikan pada $N = 301$/WLS. **H5** ($b = -0{,}0616$; $p_{\text{OLS}} = 0{,}239$; $p_{\text{HC3}} = 0{,}271$) **tidak didukung** (*belum ada bukti moderasi pada sampel ini*). Simple slopes: $X_1 \rightarrow Y$ tetap signifikan pada $+1\,\text{SD}$ ($b = 0{,}2871$; $p_{\text{OLS}} = 0{,}0003$; $p_{\text{HC3}} = 0{,}001$), $X_2 \rightarrow Y$ signifikan di semua taraf ($0{,}4689 \rightarrow 0{,}3521$; $p < 0{,}001$), sedangkan $X_3 \rightarrow Y$ melemah hingga tidak signifikan pada $+1\,\text{SD}$ ($b = 0{,}1013$; $p_{\text{OLS}} = 0{,}191$; $p_{\text{HC3}} = 0{,}354$).

## Gate & keputusan terbuka

- Manuskrip `TUGAS AKHIR` (Model B Pedoman UKRIDA 2023): Bab I--V, `.md`, `.docx`, `.pdf` (89 halaman via LibreOffice), `Gambar 4.1` (`N = 320`), serta 6 file frontmatter modular tersinkron penuh ke `D46 (N = 320)`.
- Provenance X3 (`F001–F002`): draf jawaban Q36 di `02_Persiapan_Sidang/PANDUAN_BELAJAR_PROPOSAL.md` sudah dikoreksi 2026-12-24 (**belum disampaikan ke Dr. Fredella Colline — human gate terbuka**).
- **Konfirmasi kebijakan usia ≥17 FEB UKRIDA (24 Des 2026):** Arthur menyatakan Dr. Fredella Colline telah membaca naskah berkali-kali dan menyetujui kebijakan usia ≥17 tahun serta *informed consent* mandiri secara **lisan** selama bimbingan (tanpa berkas/screenshot terpisah); tercatat di `04_Riset_&_Metodologi/LOG_SESI_SECOND_BRAIN.md`.

## Berikutnya

- [ ] Review working tree & commit/push Git **hanya dengan persetujuan eksplisit Arthur** (pertahankan file untracked arsip & PSPP/bab4_n328).
- [ ] Sampaikan draf Q36 ke Dr. Fredella Colline saat bimbingan (*human gate*); jangan ubah form produksi (`revisionId 00000030`) tanpa izin eksplisit.
- [ ] Konfirmasi apakah Arthur tetap ingin menginstal `matplotlib` di venv terpisah atau grafik `Gambar 4.1` hasil SVG + Brave headless (`2460x1080`) sudah final.
- [ ] Kompilasi ulang PDF dari `.tex` melalui `xelatex` di lingkungan eksternal yang memiliki toolchain TeX (opsional untuk kesetaraan tipografi LaTeX natif).
