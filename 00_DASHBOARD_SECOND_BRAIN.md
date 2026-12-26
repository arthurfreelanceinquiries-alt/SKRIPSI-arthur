# 🧠 DASHBOARD SECOND BRAIN — SKRIPSI POKÉMON TCG
### *S1 Manajemen Keuangan — Fakultas Ekonomi dan Bisnis — Universitas Kristen Krida Wacana (UKRIDA)*

> [!SUMMARY] Tujuan & Solusi Catatan Ini
> - **Untuk Apa:** Kokpit utama (*Master Dashboard / Map of Content*) untuk mengelola seluruh ekosistem riset skripsi, catatan teori, data empiris, dan persiapan sidang di Obsidian.
> - **Masalah yang Diselesaikan:** Menghilangkan fragmentasi catatan; menghubungkan seluruh naskah LaTeX, draf markdown, jurnal referensi, dan panduan belajar ke dalam satu pusat navigasi interaktif.
> - **Keputusan/Output:** Digunakan oleh Antigravity dan pengguna pada setiap awal sesi kerja untuk sinkronisasi konteks instan bersama Graphify.

---

## 📌 1. Identitas & Parameter Kunci Riset

* **Topik Skripsi:**  
  *Pengaruh Hedonic Motivation ($X_1$), Desire for Completeness ($X_2$), dan Speculative Motive ($X_3$) terhadap Impulsive Buying ($Y$) Booster Pack Kartu Pokémon TCG dengan Self-Control ($M$) sebagai Variabel Moderasi (Studi pada Konsumen di Jakarta Barat).*
* **Dosen Pembimbing:** [[07_Review_&_Audit/Revisi_Dosen/|Dr. Fredella Colline, S.E., M.M., CFP®, PFM, CHCP-A]]
* **Metodologi Analisis:** Kuantitatif Asosiatif, Survei Kros-Seksional, *Moderated Regression Analysis (MRA)* dengan *Mean-Centering*.
* **Status Naskah & Survei Terkini (26 Des 2026 — D48 Final Dataset `341 -> 333 / 303` & QA 12/12 PASS):**
  - Naskah Utama LaTeX (`TUGAS AKHIR`): [[01_Naskah_Utama/Proposal_Arthur_PokemonTCG.tex|Proposal_Arthur_PokemonTCG.tex]] dan PDF final [[01_Naskah_Utama/Proposal_Arthur_PokemonTCG.pdf|Proposal_Arthur_PokemonTCG.pdf]] (**112 halaman** ekspor LibreOffice, `ABSTRAK` `vii` & `ABSTRACT` `viii` pas 1 halaman, lengkap dengan `Tabel 4.8` korelasi/HTMT-like eksploratif, `Tabel 4.17` kuadratik+interaksi HC3, `Tabel 4.18` sensitivitas $N=303$, `Tabel 4.19` kovariat kontrol, serta `LAMPIRAN` 1A–3F meliputi PCA Varimax, PAF-Promax, paralel 2.000 permutasi, CI 95%, $N=303$, dan WLS) — **tersinkron penuh ke D48 ($N = 333$ / $N = 303$)** beserta grafik [[01_Naskah_Utama/images/gambar4_1_simple_slopes.png|Gambar 4.1]] dan 6 berkas frontmatter modular; gerbang terverifikasi (`run_thesis_graph.py --gate extended` **12/12 PASS**, `verify_no_ai_markers.py` PASS [PPTX SKIP tanpa `python-pptx`], `verify_intext_citations.py` PASS, `verify_italic_typography.py` PASS, `verify_evidence_ledger.py` PASS).
  - Dokumen Word Hybrid (Native TOC Word/Docs): [[01_Naskah_Utama/Proposal_Arthur_PokemonTCG.docx|Proposal_Arthur_PokemonTCG.docx]] (6 lembar frontmatter formal, 56 bookmark DP, 340 tautan sitasi aktif, 89 entri TOC statis + 29 entri LOT/LOF [`Tabel 2.1–4.19` + `Gambar 1.1–4.1`], `keep_with_next` + `<w:cantSplit/>` + `<w:tblHeader/>`, tipografi pure-black `#000000`) — **tersinkron penuh ke D48**.
  - Status Data & Analisis Bab IV (**D48 Kanonis**): ekspor final Google Forms **341 respons mentah** (SHA-256 `3967c4fa9f03f537b96c16666ea980f97c2bab02e582db29435a658ed0331204`) → penyaringan standar → **$N = 333$ sampel utama** (+222 atas ambang D41 = 111; 8 baris gagal screening S3/S4) + **$N = 303$ sensitivitas** (tanpa 30 kontradiksi S4 "6 bulan terakhir" + P4 "0 kali") + 108 pasangan ambiguitas cakupan S4–P4 dipertahankan transparan. MRA 2 tahap N=333 (`--split-by none`): Model 1 $R^2 = 0{,}5539$; Model 2 $R^2 = 0{,}6589$ (Adjusted $R^2 = 0{,}6515$; $\Delta R^2 = 0{,}1049$; $F(3,325) = 33{,}323$; $p < 0{,}001$). Putusan: **H1, H3, H4, H6 didukung**; **H2 & H5 tidak didukung**; `Ramsey RESET` signifikan ($p < 0{,}001$; aproksimasi linear orde pertama); klaim AVE/Fornell–Larcker ditarik, digantikan PAF-Promax & analisis paralel 2.000 permutasi; diagnostik pengaruh (*Cook's D* maks `0,0452`) & plot residual di [[03_Instrumen_&_Data_Survei/03_Output_SPSS_MRA/final_341/hasil_analisis.json|hasil_analisis.json]] dan `regression_diagnostics_333.json`. Memo siap-sidang & bank soal D48: [[docs/improvement/MEMO_KESIAPAN_SIDANG_FINAL_341.md]]. Scorecard audit independen: [[docs/improvement/AUDIT_SCORECARD_FINAL_TARGET_9_5.md|9,33 / 10 (93,30 / 100)]] (menunggu penutupan *human gates* pembimbing & etik).
  - Status Google Forms Live (`1W23UT6NnR1xchMGuQK_cIVctXGI3xPfPAUwsUJ7Z0Ws`): **`revisionId 00000030`** (B4 consent retensi/akses + email `arthur.312023002@civitas.ukrida.ac.id` + S3 inklusif + P3a + P5 marketplace; `DO_NOT_COLLECT`, 50 item, 13 halaman). Lihat [[03_Instrumen_&_Data_Survei/01_Kuesioner_Google_Forms/REKAP_PERBAIKAN_FORM_D45.md|Rekap Perbaikan Form D45]] & [[07_Review_&_Audit/Form_Readiness_2026-12-04/README.md|Arsip Audit 4–5 Des]].
  - Integrasi Antigravity & Google Forms API: terpasang di plugin `arthur-hq` (`skripsi-specialist`, `thesis-orchestration`, `paper-audit`, `google-workspace`) dan skrip lokal [[execution/google_forms_api.py]] (jalur scope `drive`).
  - Penjelasan Menyeluruh & Study Guide: [[PENJELASAN_SKRIPSI.md]] · [[02_Persiapan_Sidang/PANDUAN_BELAJAR_PROPOSAL.md]] (memuat Q36–Q38 masukan pembimbing).
  - Revisi Terkini Dosen: [[07_Review_&_Audit/Revisi_Dosen/2026-11-17_Revisi_Fredella_Colline_Validasi_Kuesioner_dan_Kanal_Belanja.md|Revisi Validasi Kuesioner (17 Nov 2026: Colline 2024, P5 Marketplace, S3 Jakarta Barat - D45)]] · [[07_Review_&_Audit/Revisi_Dosen/2026-10-27_Revisi_Fredella_Colline_Bimbingan_Pasca_Sempro.md|Revisi Pasca-Sempro (27 Okt 2026: H4–H6 Netral, N>=111, Uji F - D40–D44)]] · [[07_Review_&_Audit/Revisi_Dosen/2026-09-29_Revisi_Fredella_Colline_Populasi_Jakarta_Barat_dan_Judul.md|Revisi Dosen Pembimbing (29 Sep 2026: Populasi Jakarta Barat, Penyesuaian Judul & 4 Pilar Justifikasi - D31)]]
* **Kickoff AI Sesi:** 🌐 [[PROMPT_KICKOFF.html|Buka Aplikasi Web Kickoff 1-Klik]] | 📋 [[00_PROMPT_MULAI_SESI_TINGGAL_COPY_PASTE.md|Versi Dokumen Markdown]]
* **Status Mendeley Live:** 56 entri RIS/Bib (56 entri sinkron 6-media; meliputi penambahan `mehrabian1974approach` & `uu2013adminduk`); RIS siap impor [[06_Referensi_Jurnal_PDF/Mendeley_Library_Arthur_PokemonTCG.ris|Berkas RIS (56 Ref)]] | [[06_Referensi_Jurnal_PDF/Mendeley_Library_Arthur_PokemonTCG.bib|Berkas BibTeX (56 Ref)]]
* **Framework Universal (pakai-ulang):** [[04_Riset_&_Metodologi/PRD_UNIVERSAL_SKRIPSI_FRAMEWORK_GRAPH_OF_AGENTS.md|Graph of Agents A0–A11]] · SOP [[directives/universal_thesis_graph_of_agents.md|F1–F11]] · Orchestrator `.venv/bin/python execution/run_thesis_graph.py --gate extended` (**12/12 PASS**) · [[04_Riset_&_Metodologi/PRD_DISTRIBUSI_RULES_DAN_SKILLS_MULTI_AGENT_SKRIPSI.md|Tata Kelola Multi-Agent]]
* **Status Graphify Knowledge Graph:** 🌐 [[graphify-out/graph.html|Peta Pengetahuan Interaktif]] (2.942 Nodes, 3.813 Edges, 231 Komunitas — refresh 24 Des 2026: AST update 217 file kode, sinkronisasi pasca Bab IV–V)


---

## 🗺️ 2. Map of Content (MOC) Peta Navigasi Vault

```
                             [ 00_DASHBOARD_SECOND_BRAIN ]
                                          │
       ┌──────────────────┬───────────────┴───────────────┬──────────────────┐
       ▼                  ▼                               ▼                  ▼
[ 01_Naskah_Utama ] [ 02_Persiapan_Sidang ] [ 04_Riset_&_Metodologi ] [ 06_Referensi_Jurnal ]
  - Naskah TeX/PDF    - Master Study Guide     - Source of Truth         - 10 Jurnal Empiris
  - Format Word       - Bank Soal Sulit        - PRD & Log Sesi          - Katalog Metadata
  - Asset Vektor      - Presentasi Web         - Matriks Literatur       - Paper Barasz (2017)
```

### 📁 A. Naskah & Dokumen Induk
* **Naskah Utama LaTeX:** [[01_Naskah_Utama/Proposal_Arthur_PokemonTCG.tex]] (satu-satunya master; varian NoBab3 dihapus 23 Sep 2026)
* **Draft Markdown Terpisah:**
  - Bab I Pendahuluan: [[03_Draft_Per_Bab/BAB_I_PENDAHULUAN.md]]
  - Bab II Tinjauan Pustaka: [[03_Draft_Per_Bab/BAB_II_TINJAUAN_PUSTAKA.md]]
  - Bab III Metode Penelitian: [[03_Draft_Per_Bab/BAB_III_METODE_PENELITIAN.md]]
  - Daftar Pustaka: [[03_Draft_Per_Bab/DAFTAR_PUSTAKA_TENTATIF.md]]

### 📁 B. Persiapan Sidang & Bimbingan
* **Master Study Guide v4.0 (Tri-Format MD, PDF, HTML):** [[02_Persiapan_Sidang/PANDUAN_BELAJAR_PROPOSAL.md]] | [[02_Persiapan_Sidang/PANDUAN_BELAJAR_PROPOSAL.pdf|PDF Panduan Belajar]] | [[02_Persiapan_Sidang/PANDUAN_BELAJAR_PROPOSAL.html|HTML Panduan Belajar]] *(Edisi Terlengkap: 34 Q&A + Q20B anti-cecaran + §17 bedah Bab 3 + §18 anatomi rumus + §19 anatomi Bab 1–2 + §21 suplemen kritis + §22 ENSIKLOPEDIA 54 SITASI LENGKAP: audit berkas fisik, konfirmasi bebas error 2 lembar, peran dalam skripsi & tameng sidang 1 kalimat)*
* **Alur Presentasi 7 Slide (naskah bicara + durasi):** [[02_Persiapan_Sidang/02_Rencana_PPT_Sempro_7_Slide/ALUR_PRESENTASI_7_SLIDE_DETAIL.md]] | **Prompt siap-tempel Claude:** [[02_Persiapan_Sidang/02_Rencana_PPT_Sempro_7_Slide/PROMPT_CLAUDE_7SLIDE_SIAP_TEMPEL.md]] *(spesifikasi terkoreksi: 6H, N 120–150, tanpa klaim paylater)*
* **Blueprint PPT Sempro Ringkas 7 Slide:** [[07_Review_&_Audit/Revisi_Dosen/2026-09-22_Arahan_Dosen_Struktur_PPT_Sempro_7_Slide.md|Cetak Biru 7 Slide & Talking Points (Arahan Ci Colline 22 Sep 2026)]]
* **Paket Handoff AI Lain (PRD & Plan PPT 7 Slide):** [[02_Persiapan_Sidang/02_Rencana_PPT_Sempro_7_Slide/README.md|Folder 02_Rencana_PPT_Sempro_7_Slide/]] · [[02_Persiapan_Sidang/02_Rencana_PPT_Sempro_7_Slide/PRD_PPT_SEMPRO_7_SLIDE.md|PRD]] · [[02_Persiapan_Sidang/02_Rencana_PPT_Sempro_7_Slide/IMPLEMENTATION_PLAN_PPT_SEMPRO_7_SLIDE.md|Implementation Plan]] · [[02_Persiapan_Sidang/02_Rencana_PPT_Sempro_7_Slide/PROMPT_UNTUK_AI_LAIN.md|Prompt Siap Copy-Paste]]
* **Slide Deck Seminar Proposal (PPTX):** [[02_Persiapan_Sidang/ppt_seminar_proposal/Proposal_Arthur_Sempro_PokemonTCG.pptx]] *(15 slide FinTech Dark Mode, 5,17 MB, editable)* | [[02_Persiapan_Sidang/ppt_seminar_proposal/slides/|Folder Slide HTML]]
* **Simulasi Sidang & Soal Sulit:** [[02_Persiapan_Sidang/01_Bank_Soal_&_Flashcard/03_PERTANYAAN_SIDANG_SULIT.md]] *(Termasuk SULIT 11: Cara menjawab asal usul referensi)*
* **Flashcard & Kamus Istilah:** [[02_Persiapan_Sidang/01_Bank_Soal_&_Flashcard/02_FLASHCARD_ISTILAH.md]]
* **Aplikasi Presentasi Interaktif:** [[02_Persiapan_Sidang/presentasi_interaktif/index.html]]

### 📁 C. Riset, Metodologi, & Riwayat Sesi (Living Core)
* **Framework Universal (Arsitektur Utama):** [[04_Riset_&_Metodologi/PRD_UNIVERSAL_SKRIPSI_FRAMEWORK_GRAPH_OF_AGENTS.md]] *(SOP Graph of Agents A0–A11)*
* **Source of Truth (Parameter Kanonis):** [[04_Riset_&_Metodologi/SOURCE_OF_TRUTH.md]] *(Ketetapan definitif D01–D48)*
* **Matriks 56 Referensi Q1/SSCI:** [[04_Riset_&_Metodologi/LITERATURE_MATRIX.md]] *(Matriks pustaka terverifikasi)*
* **Catatan Log Sesi Otomatis:** [[04_Riset_&_Metodologi/LOG_SESI_SECOND_BRAIN.md]] *(Catatan progres dan keputusan tiap sesi)*
* **Ledger Bukti Halaman (D26):** [[04_Riset_&_Metodologi/EVIDENCE_LEDGER_HALAMAN.md]] *(15 klaim → halaman PDF; SOP [[directives/evidence_page_ledger.md]]; uji `verify_evidence_ledger.py`)*
* **Ground Truth Data Empiris Terverifikasi:** [[04_Riset_&_Metodologi/VERIFIED_EMPIRICAL_DATA.md]] *(Catatan audit fisik Statista, Pokémon Company, PriceCharting)*
* **SOP Audit Ilmiah Naskah:** [[directives/run_paper_audit.md]] *(SOP pelaksanaan audit pra-bimbingan & pra-sidang)*
* **Laporan Audit Ilmiah Formal:** [[07_Review_&_Audit/Paper_Audits/]] *(terbaru: [[07_Review_&_Audit/Paper_Audits/review-2026-09-29-011500.md|audit pasca-sempro 29 Sep 2026]] — F026–F031 resolved, 0 temuan terbuka)*
* 📦 **Katalog Arsip PRD Sprint (Completed):** [[04_Riset_&_Metodologi/00_Arsip_PRD_Selesai/README.md|Folder 00_Arsip_PRD_Selesai/]] *(Koleksi 20 PRD & rencana implementasi tugas masa lalu yang telah 100% selesai dan lulus uji 10 gerbang)*
* **Riwayat Revisi & Audit:** [[07_Review_&_Audit/Revisi_Dosen/2026-09-29_Revisi_Fredella_Colline_Populasi_Jakarta_Barat_dan_Judul.md|Revisi Dosen (29 Sep 2026: Populasi Jakarta Barat & Judul D31)]] | [[07_Review_&_Audit/Revisi_Dosen/2026-09-24_Catatan_Revisi_Seminar_Proposal_Sempro.md|Catatan Revisi Sempro 24 Sep 2026]] | [[07_Review_&_Audit/Revisi_Dosen/2026-09-22_Arahan_Dosen_Struktur_PPT_Sempro_7_Slide.md|Revisi Dosen (22 Sep 2026: Tips & Trik PPT Sempro Ringkas 7 Slide)]] | [[07_Review_&_Audit/Revisi_Dosen/2026-09-16_Revisi_Dosen_Sumber_Pokemon_Mendeley_Daftar_Pustaka.md|Revisi Dosen (16 Sep 2026: Sumber Pokemon, Mendeley, DP A-Z)]] | [[07_Review_&_Audit/Revisi_Dosen/2026-09-14_Review_Teknis_Prism_AI_dan_Matriks_Resolusi.md]] | [[07_Review_&_Audit/Revisi_Dosen/2026-09-09_Revisi_Dosen_dan_Opsi_Moderasi.md]]



### 📁 D. Referensi & Jurnal Ilmiah
* **Paket Library Mendeley (Universal RIS):** [[06_Referensi_Jurnal_PDF/Mendeley_Library_Arthur_PokemonTCG.ris|Berkas RIS Siap Impor (54 Ref)]] | [[06_Referensi_Jurnal_PDF/Mendeley_Library_Arthur_PokemonTCG.bib|Berkas BibTeX (54 Ref)]]
* **Panduan 1-Menit Impor Mendeley:** [[06_Referensi_Jurnal_PDF/PANDUAN_IMPORT_MENDELEY_1_MENIT.md]] *(Panduan tangkapan layar 55 referensi untuk dosen)*
* **Katalog Lengkap:** [[06_Referensi_Jurnal_PDF/KATALOG_REFERENSI_JURNAL.md]]
* **10 Jurnal Empiris Mutakhir (2021–2026):** [[06_Referensi_Jurnal_PDF/01_Empiris_Utama_2021-2025/]]
* **Paper Seminal Kelengkapan:** [[06_Referensi_Jurnal_PDF/02_Jurnal_Teori_&_Metodologi/2017_Barasz_et_al_Pseudo_Set_Framing.pdf]]

---

## 🔬 3. Matriks Teori & Variabel Penelitian

| Simbol | Variabel Penelitian | Landasan Teori Utama | Skala Baku / Indikator | Jurnal Rujukan Mutakhir |
|---|---|---|---|---|
| **$Y$** | *Impulsive Buying* | Teori Impulsif Rook (1987) | Skala IBTS (Verplanken & Herabadi, 2001) | Dewi et al. (2026), Gong et al. (2024) |
| **$X_1$** | *Hedonic Motivation* | *Hedonic Value* Babin et al. (1994) | 6 dimensi sumber, 5 diadaptasi (tanpa *Value Shopping*; Bab 2 §2.2.1) | Pranggabayu (2022), Apidana (2022) |
| **$X_2$** | *Desire for Completeness* | *Completing the Set* Gao (2014) & Zeigarnik (1927) | *Pseudo-Set Framing* (Barasz et al., 2017) | Dewi et al. (2026) |
| **$X_3$** | *Speculative Motive* | *Behavioral Finance* Shiller (2000) & Keynes (1936) | Arbitrase Grading PSA 10 & Secondary Market | Aryadi & Lingga (2024), Colline (2024) |
| **$M$** | *Self-Control* (Moderator) | *Self-Regulation Theory* Baumeister (2002) | *Brief Self-Control Scale* / BSCS (Tangney, 2004) | Artadita & Firmialy (2024), Lienardy & Panasea (2026) |

---

## 🌐 4. Integrasi Jaringan Pengetahuan (Graphify)

* Laporan Graf Pengetahuan: [[graphify-out/GRAPH_REPORT.md]]
* Peta Graf Interaktif: `graphify-out/graph.html`
* Manifest Entitas: `graphify-out/manifest.json`
* Saat membuka sesi baru, Antigravity memverifikasi integritas arsitektur melalui Graphify sebelum memulai eksekusi.

---

## ⚖️ 5. Pedoman Mutlak Sinkronisasi Naskah & Tipografi LaTeX (Zero Desync)

Setiap perubahan pada naskah, bab, tabel, gambar, atau skrip generator **wajib** mematuhi pedoman baku:
* 📜 **PRD Sinkronisasi & Audit File:** [[04_Riset_&_Metodologi/00_Arsip_PRD_Selesai/PRD_SINKRONISASI_DOCX_DAN_AUDIT_FILE.md]]
* 📜 **PRD Kualitas Tipografi DOCX:** [[04_Riset_&_Metodologi/00_Arsip_PRD_Selesai/PRD_REVISI_DOCX_KUALITAS_LATEX.md]]
* 📜 **Aturan Permanen Workspace:** [[.agents/rules/mandatory_thesis_sync_and_quality.md]]
* 📜 **SOP Generator Word:** [[directives/generate_thesis_word_document.md]]

**Prinsip yang Tidak Boleh Dilanggar:**
1. **Source of Truth:** Master utama adalah LaTeX (`Proposal_Arthur_PokemonTCG.pdf`). Dokumen Word (`Proposal_Arthur_PokemonTCG.docx`) wajib 100% selaras (*zero desync*).
2. **Pure Black (#000000):** Dilarang keras menggunakan *theme accent colors*. Semua judul, tabel, dan nomor halaman wajib warna hitam pekat `#000000`.
3. **Kompatibilitas Penuh Daftar Isi di Google Docs & Word:** Tab stop kanan wajib `14.0 cm` (7938 dxa) dengan `w:leader="dot"` dan **tanpa `right_indent`** agar titik-titik dan nomor halaman tidak hilang atau rusak saat dibuka di Google Docs / Word Online.
4. **Verifikasi Wajib Sebelum Selesai:** Wajib menjalankan `python execution/verify_docx_typography.py` dan `python execution/verify_pdf_docx_parity.py`.

---
*Dashboard ini dimutakhirkan secara otomatis oleh Antigravity Obsidian Second Brain Protocol.* 🚀
