# Project State — Skripsi Arthur

Last verified: 2026-12-24 (WIB)
Status: keputusan A1–A5 dikunci (`2026-12-23T21:30:28Z`), analisis penuh Bab IV selesai ($N = 188$ primer + $N = 169$ sensitivitas dari irisan beku 296 baris `.tmp/sheet_responses.csv`), Bab III (batch 100) + Bab IV–V selesai ditulis, dan naskah disinkronkan sebagai `TUGAS AKHIR` (PDF 90 halaman via ekspor LibreOffice dari `.docx`). Menunggu verifikasi gerbang akhir, persetujuan eksplisit commit Git, penyampaian draf Q36 ke pembimbing, dan kompilasi ulang XeLaTeX eksternal bila diperlukan.

## Canonical project

- Repository root: `/home/arthurreezan/Documents/Kuliah/Skripsi/SKRIPSI-arthur`.
- Model: Hedonic Motivation ($X_1$), Desire for Completeness ($X_2$), Speculative Motive ($X_3$) → Impulsive Buying ($Y$); Self-Control ($M`) neutral moderation (`memoderasi`, H4–H6); [[decisions/two-stage-mean-centered-mra]].
- Sample wording: minimum 111 responden *usable* (D41; Green 1991, $N \ge 50 + 8k = 111$), di luar pilot N=30.
- Instrument: 27 first-order items (`Y=6, X1=5, X2=5, X3=5, M=6`), consent `C0`, 4 screening (`S1–S4`), 6 profil (`P1, P2, P3, P3a, P4, P5`).

## Verified instrument state

- Live Form ID: `1W23UT6NnR1xchMGuQK_cIVctXGI3xPfPAUwsUJ7Z0Ws` (sheet `15Qr6064kOsp6x2ALlQr3QwZvba7JVDhQRVPhxk-SjhQ`), `revisionId 00000030`, `isAcceptingResponses=true`.
- Structure: 50 items, 12 pageBreak (13 halaman), 38 pertanyaan (33 required), `emailCollectionType=DO_NOT_COLLECT`, kontak `arthur.312023002@civitas.ukrida.ac.id`.
- S1–S4 tetap 4 halaman terpisah (menggabungkan merusak routing Google Forms); P3a kolom ke-39 di Sheets.
- `PATCH_D45_S3_P5_P3a.gs` **SUPERSEDED**; jangan jalankan `.gs` patch lama terhadap form live.

## Data respons & integritas (23–24 Des 2026)

- Sumber otoritatif pasca-A1: `.tmp/sheet_responses.csv` irisan beku **296 baris pertama** (`--max-rows 296 --exclude-batch --split-by none`) dengan arsip keluaran deterministik di `03_Instrumen_&_Data_Survei/03_Output_SPSS_MRA/bab4/` (`LAPORAN_BAB4.md`, `hasil_analisis.json`, `log_kontradiksi_s4_p4.csv`). Dokumen `07_Review_&_Audit/Respons_Integrity_2026-12-23/` (`LAPORAN_INTEGRITAS_RESPONS.md`, `KESIAPAN_DATA_BAB4.md`, `RESPONSE_TIMING_EVIDENCE.json`, `VALIDASI_RESPONS_BARU.md`) menjadi **rekaman konteks audit historis pra-A1**.
- **296 total baris beku**; **100 baris** batch acara komunitas (baris 14–113, `2026-12-23 14:44:07` s.d. `15:51:56`, jeda inti 33 dtk: rerata 33,25 dtk, SD 0,58 dtk) → **dikecualikan dari analisis**, disimpan sebagai arsip bukti (tidak dihapus). Redaksi Bab III ditulis jujur sebagai pengisian didampingi peneliti / jawaban lisan.
- **196 baris di luar batch** → **8 baris** ditolak/gagal screening (`C0, S1–S4`) → **188 sampel utama** (inklusi pilot $N = 30$: 6 pra-batch + 24 pasca-batch; **+77** atas ambang D41 = 111), lengkap 27 butir Likert, 0 duplikat, 0% straight-lining, dan mencakup 100% delapan kecamatan Jakarta Barat pada `P3`.
- Mutu & audit data: **19/188 (10,1%) kontradiksi S4 "6 bulan terakhir" vs P4 "0 kali"** diarsipkan ke `log_kontradiksi_s4_p4.csv` dan diuji pada **sampel sensitivitas $N = 169$**; `P3a` kosong 1 baris (opsional D45); tercatat 1 loncatan *timestamp* mundur (baris 146 $\rightarrow$ 147, rentang `2026-12-08 07:35:45` s.d. `2026-12-21 06:11:27`).

## Pilot, asumsi & MRA ($N = 188$ Primer + $N = 169$ Sensitivitas)

- Pilot $N = 30$ (`r`-tabel df=28 = 0,361): Cronbach's Alpha `Y = 0,8052`, `X1 = 0,8555`, `X2 = 0,8798`, `X3 = 0,8971`, `M = 0,7502`; butir **M2** memiliki $r_{\text{corrected}} = 0{,}3125 < 0{,}361$ ($r_{\text{hitung}} = 0{,}5261$). Pada sampel utama **$N = 188$** ($r_{\text{tabel}} = 0{,}1432$), **seluruh 27 butir valid** dengan `M2` $r_{\text{corrected}} = 0{,}6928$ dan Cronbach's Alpha tinggi (`Y = 0,9521`, `X1 = 0,8978`, `X2 = 0,9076`, `X3 = 0,9151`, `M = 0,9015`).
- Asumsi klasik ($N = 188$, Model 2): normalitas residual terpenuhi (Shapiro-Wilk $W = 0{,}9925$, $p = 0{,}451$; KS $D = 0{,}0426$, $p = 0{,}589$); multikolinearitas aman (Max VIF Model 2 = $1{,}2056$); bebas heteroskedastisitas (Glejser 4 prediktor $p = 0{,}654$, Glejser 7 prediktor $p = 0{,}886$, Breusch-Pagan $p = 0{,}673$); uji blok kuadratik tidak signifikan pada Model 1 maupun Model 2 ($p \ge 0{,}237$); Ramsey RESET $p < 0{,}001$ dicatat sebagai keterbatasan bentuk fungsional; tidak ada uji autokorelasi dengan *disclaimer* desain *cross-sectional* (D38). *(Catatan: angka historis `KESIAPAN_DATA_BAB4.md` pra-A1 seperti $N=169$ utama, $R^2=0{,}5476$, Glejser $p=0{,}017$, dan H4 n.s. telah digantikan oleh luaran A1–A5 ini.)*
- MRA 2 tahap mean-centered ($N = 188$): Model 1 $R^2 = 0{,}4662$ (adj $R^2 = 0{,}4546$, $F(4,183) = 39{,}9625$, $p < 0{,}001$); Model 2 $R^2 = 0{,}5911$ (adj $R^2 = 0{,}5752$, $F(7,180) = 37{,}1751$, $p < 0{,}001$); $\Delta R^2 = 0{,}1249$ ($F(3,180) = 18{,}3250$, $p < 0{,}001$).
- Robustness 4 spesifikasi (`188 OLS`, `188 HC3`, `169 OLS`/`HC3`, dan `WLS 188`): **H1–H6 seluruhnya didukung ($p < 0{,}05$)** secara konsisten di semua spesifikasi. Koefisien utama Model 2 ($N = 188$): $X_1^*$ $b = +0{,}3604$, $X_2^*$ $b = +0{,}3846$, $X_3^*$ $b = +0{,}3385$, $X_1^* \times M^*$ $b = -0{,}2688$ (H4), $X_2^* \times M^*$ $b = -0{,}1959$ (H5), $X_3^* \times M^*$ $b = -0{,}2722$ (H6). Simple slopes mengonfirmasi pola pelemahan efek positif $X_1, X_2, X_3$ seiring meningkatnya *Self-Control* ($M^*$).

## Gate & keputusan terbuka

- Manuskrip `TUGAS AKHIR` (Model B Pedoman UKRIDA 2023): Bab III (batch 100), Bab IV–V, serta arsip tabel `03_Instrumen_&_Data_Survei/03_Output_SPSS_MRA/bab4/` selesai disusun; PDF 90 halaman diekspor melalui LibreOffice dari `.docx` (karena `xelatex`/`pdflatex`/`bibtex`/`pandoc` tidak tersedia di mesin lokal).
- Provenance X3 (`F001–F002`): draf jawaban Q36 di `02_Persiapan_Sidang/PANDUAN_BELAJAR_PROPOSAL.md` sudah dikoreksi 2026-12-24 (**belum disampaikan ke Dr. Fredella Colline — human gate terbuka**).
- **Konfirmasi kebijakan usia ≥17 FEB UKRIDA (24 Des 2026):** Arthur menyatakan Dr. Fredella Colline telah membaca naskah berkali-kali dan menyetujui kebijakan usia ≥17 tahun serta *informed consent* mandiri secara **lisan** selama bimbingan (tanpa berkas/screenshot terpisah); tercatat di `04_Riset_&_Metodologi/LOG_SESI_SECOND_BRAIN.md` (Sesi 42).
- **Keputusan A1–A5 Plan-First Gate dikunci (`2026-12-23T21:30:28Z`):** (A1) `.tmp/sheet_responses.csv` irisan beku 296 baris (`--max-rows 296 --exclude-batch --split-by none`), sampel utama **$N = 188$** (termasuk pilot $N = 30$) + uji sensitivitas **$N = 169$** (minus 19 kontradiksi S4/P4); (A2) label `PROPOSAL SKRIPSI` $\rightarrow$ `TUGAS AKHIR`; (A3) struktur Model B Pedoman UKRIDA 2023; (A4) cakupan 100% 8 kecamatan Jakarta Barat (`P3`); (A5) arsip statistik eksternal di `03_Instrumen_&_Data_Survei/03_Output_SPSS_MRA/bab4/`.

## Berikutnya

- [ ] Jalankan verifikasi final gerbang kualitas (12/12 + typography/parity/no-ai-markers) terhadap naskah `TUGAS AKHIR`.
- [ ] Rapikan working tree & commit Git **hanya dengan persetujuan eksplisit Arthur**.
- [ ] Sampaikan draf Q36 ke Dr. Fredella Colline saat bimbingan (*human gate*); jangan ubah form produksi tanpa izin eksplisit.
- [ ] Kompilasi ulang PDF dari `.tex` melalui `xelatex` di lingkungan eksternal yang memiliki toolchain TeX (jika diperlukan untuk penyelarasan tipografi LaTeX final).
