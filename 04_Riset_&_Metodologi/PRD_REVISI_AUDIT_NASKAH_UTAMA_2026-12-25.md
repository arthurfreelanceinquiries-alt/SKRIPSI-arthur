# PRODUCT REQUIREMENTS DOCUMENT (PRD)
## Remediasi Audit Naskah Utama Tugas Akhir ($N = 320$, Pedoman FEB UKRIDA 2023 & Kesiapan Sidang)

> [!SUMMARY] Tujuan & Solusi Catatan Ini
> - **Untuk Apa:** Menetapkan spesifikasi kebutuhan produk (*PRD*) yang terukur dan bebas inkonsistensi untuk menindaklanjuti 26 temuan audit eksternal (`F001`–`F026`) terhadap naskah utama [[01_Naskah_Utama/Proposal_Arthur_PokemonTCG.pdf]] (`TUGAS AKHIR`, D46 $N = 320$).
> - **Masalah yang Diselesaikan:** (1) salah atribusi sitasi & catatan kerja internal di `references.bib`/Daftar Pustaka; (2) artefak gambar/skema usang (`Gambar 2.1`, `Gambar 3.1`, caption `N = 188` pada `Gambar 4.1`); (3) celah ketahanan model kuadratik terhadap **H6** (`F008`) serta transparansi kronologi/asal-usul data 328 baris (`F007`, `F014`); (4) *overclaim* bahasa kausal & klaim tanpa bukti pada Abstrak, Pembahasan, dan Bab V; serta (5) residu LaTeX, placeholder NIDN/materai, Lampiran kuesioner, dan format APA 7.
> - **Keputusan/Output:** Dokumen kebutuhan kanonis berpasangan dengan [[04_Riset_&_Metodologi/EXECUTION_PLAN_REVISI_AUDIT_N320]] yang menjadi kontrak eksekusi sebelum satu pun baris master LaTeX disunting.

---

## 1. Konteks & Akar Masalah (Root Cause Analysis)

Setelah sinkronisasi **D46 ($N = 320$ primer + $N = 301$ sensitivitas + $N = 30$ pilot)** selesai dan lulus 12/12 gerbang teknis internal (`commit 827e62f`), audit independen terhadap PDF 89 halaman menghasilkan **26 temuan** (`F001`–`F007` Kritis, `F008`–`F016` & `F019` Mayor, `F020`–`F021` Minor wajib, `F017`–`F018` & `F022`–`F023` Editorial wajib, serta `F024`–`F026` Penguatan opsional). Pemeriksaan silang terhadap berkas repositori mengonfirmasi akar masalah berikut:

1. **Disparitas Skrip Builder vs Master `.tex` (`F004`, `F018`, `F023`):**
   - `execution/build_proposal_word.py` baris `2443` (cabang pencocokan gambar markdown `![Gambar 4.1`) masih menyisipkan string keras `"Gambar 4.1 ... (*N* = 188)"` meskipun `.tex` dan LOT telah `N = 320`.
   - `build_proposal_word.py` / `sync_markdown_from_tex.py` masih meloloskan instruksi penulisan tabel Bab III (*format terbuka / open table*), catatan kaki Gambar 1.3 di luar blok gambar, `Pok'emon`, residu kurung kurawal `.}` pada catatan `Tabel 4.13`, dan pemecahan catatan tabel ke halaman berikutnya (`h.73`).
2. **Kontaminasi Catatan Kurator di `references.bib` & Format APA 7 (`F003`, `F020`, `F021`, `F022`):**
   - `01_Naskah_Utama/references.bib` masih memuat field `note = {... pengganti spero2004approach / chen1998financial / peck2006if / long2000consuming}` pada `chan2017state` (b.157), `iyer2020impulse` (b.292), `qu2023impulse` (b.406), dan `zhang2022uncertainty` (b.548), serta belum menyamakan format penghubung `&`, DOI, tahun `Statista` (`2021` vs `2024`), dan tanggal akses `PriceCharting` (`Januari 2025` vs `18 September 2026`).
   - `PROPOSAL_SKRIPSI_POKEMON_TCG.md` memelihara blok Daftar Pustaka lama (`[DP preserved from existing file]`), sehingga pembaruan `.bib` wajib disertai regenerasi blok Daftar Pustaka dengan tetap menjaga paritas 6-arah **D21**.
3. **Aset Diagram Bab II & III Belum Mengikuti Evolusi D41–D46 (`F005`, `F006`):**
   - `01_Naskah_Utama/images/gambar_rerangka_penelitian.png` masih berupa tangkapan satu halaman lama berfooter `"| 23"`, keterangan ganda, dan label `(-)` / `"yang memperlemah"` (bertentangan dengan moderasi netral `D45`).
   - `01_Naskah_Utama/images/diagram_alur_penelitian.png` masih bertuliskan `"Target: 120-150"`, `"daring"`, `"F_change"`, `"SPSS"`, `"Glejser"`, `"moderasi pelemah"`, dan label terpotong `"Ya (r_hitung > r_tabel; Alpha/"`.
4. **Salah Atribusi Sitasi & Celah Provenance (`F001`, `F002`, `F012`, `F016`):**
   - Di dalam `.tex` sendiri ditemukan kontradiksi nyata: `katauke2023financial` di `Tabel 2.1` (b.764) bervariabel `X: Literasi finansial; Y: Impulsivity`, tetapi pada b.597 dan b.1866 dikutip seolah membuktikan moderasi *Self-Control* atas *Hedonic Motivation*. `artadita2024how` (b.762: `X: shopping enjoyment`) pada b.597 diekstrapolasi ke kelengkapan koleksi dan spekulasi.
   - `baur2018bitcoin`, `lubis2022evaluation`, `dewi2026understanding`, `gong2024unveiling`, `chan2017state`, `zhang2022uncertainty`, `rafael2023intellectual`, `jain2023selfcontrol`, `alfina2023fomo`, `gachter2022individual`, `aquino2024expecting`, dan `qu2023impulse` memerlukan audit isi PDF asli di [[06_Referensi_Jurnal_PDF]] agar tidak ada salah atribusi variabel maupun klaim empiris palsu.
   - Bab II b.682 menyebut model S-O-R *"dikembangkan Huo et al. (2023)"*, padahal sumber primer [[06_Referensi_Jurnal_PDF/03_Buku_Referensi_PDF/1974_Mehrabian_Russell_An_Approach_to_Environmental_Psychology.pdf|Mehrabian & Russell (1974)]] sudah tersedia di repositori.
5. **Celah Metodologis, Klaim Overclaim, & Ketiadaan Bukti Kuadratik H6 (`F007`–`F015`, `F024`–`F026`):**
   - Kelengkungan kuadratik (`X3c^2`, `Mc^2`) dan `RESET` (`p <= 0,004`) signifikan pada Model 1–2, namun interaksi `H4–H6` belum diuji ulang dalam spesifikasi kuadratik + `HC3` (`F008`).
   - Diksi naskah memuat klaim tanpa instrumen (*"literasi anggaran"*, *"penipisan ego"*, *"mampu menilai secara sadar"*, *"prediktor langsung terkuat"* pada `X2` padahal `Model 1` dan `WLS` menunjukkan `X1 > X2`, *"observasi langsung"*, serta *"kuesioner kertas"* / *"verifikasi identitas"*).

---

## 2. Ruang Lingkup & Pagar Non-Negosiabel

- **Dalam Lingkup:** Naskah utama (`Proposal_Arthur_PokemonTCG.tex`, `.md`, `.docx`, `.pdf`, 6 DOCX frontmatter modular), bibliografi (`references.bib`, `RIS`/Mendeley jika entri bertambah atas izin), gambar `Gambar 2.1`, `3.1`, `4.1`, serta skrip analisis/build (`execution/analyze_bab4.py`, `build_proposal_word.py`, `sync_markdown_from_tex.py`, `extract_frontmatter_pages.py`) dan output `bab4_n328/`.
- **Di Luar Lingkup:** Tidak mengubah Google Form live (`1W23UT6NnR1xchMGuQK_cIVctXGI3xPfPAUwsUJ7Z0Ws`, `revisionId 00000030`), tidak mengarang data responden atau kutipan, tidak mengirim pesan eksternal/ke pembimbing, dan tidak melakukan `git commit`/`push` sebelum hasil verifikasi selesai dan disetujui.
- **Kepatuhan Kontrak Repo (`[[04_Riset_&_Metodologi/SOURCE_OF_TRUTH]]`):**
  - Pertahankan **D21** (paritas 6-arah TeX == Word == MD == RIS == Bib == Mendeley UI), **D38** (tanpa uji autokorelasi), **D41** (`minimal 111 responden`), **D42** (`Tabel 3.2` tetap 4 kolom tanpa kolom Dimensi — perincian butir ditempatkan di **Lampiran** tanpa merusak struktur D42), **D43** (`Uji Kelayakan Model (Uji F)` sebelum `Uji Parsial (Uji t)`, dilarang `Uji Simultan` & `F_change`), **D44** (`keep_with_next`), dan **D45** (arah H4–H6 netral *"memoderasi"* di Bab I–III & bagan).

---

## 3. Matriks Kebutuhan Fungsional (Functional Requirements)

| ID Req | Temuan Audit Terkait | Spesifikasi Kebutuhan | Kriteria Terima (Acceptance Criteria) |
|---|---|---|---|
| **FR-1** | `F001`, `F002`, `F016`, `F020`, `F021`, `F022` | **Audit & Penyelarasan Sitasi Berbasis PDF Asli + APA 7:** Audit seluruh PDF di [[06_Referensi_Jurnal_PDF]] untuk 14+ rujukan yang disorot; perbaiki atribusi S-O-R ke Mehrabian & Russell (1974); samakan sitasi `Baumeister et al., 2024`, `The Pokémon Company, 2024`, `Statista` (2021 vs 2024), `PriceCharting` (Januari 2025 vs 18 Sep 2026), dan entri `UU No. 24 Tahun 2013` (bila disetujui ubah D21). Gunakan `&` dan DOI lengkap di Daftar Pustaka. | Tidak ada klaim di Bab I–V yang bertentangan dengan variabel/temuan di `Tabel 2.1` maupun PDF sumber asli; `G1`, `G2`, `G7`, `G8` PASS. |
| **FR-2** | `F003`, `F004`, `F017`, `F018`, `F019`, `F023` | **Sanitasi Artefak Build, Catatan Internal, & Administratif:** Hapus field `note` internal di `references.bib` & blok DP Markdown; perbaiki baris `2443` `build_proposal_word.py` (`N = 320`); bersihkan residu LaTeX (`open table`, `Catatan kaki Gambar 1.3`, `Pok'emon`, `.}` di `Tabel 4.13`, butir jalur `bab4_n328/`); kunci tata letak `Tabel 4.13` & `Gambar 1.3`; isi `[NIDN_DOSEN]`/`[NIDN_KAPRODI]` bila sudah diberikan Arthur. | 0 kemunculan `"188"` (di luar `-0,1880`/DOI), `"pengganti"`, `"open table"`, `".}"`, `"Pok'emon"`, atau jalur direktori lokal pada `.pdf` dan `.docx`; `verify_docx_typography.py`, `verify_pdf_docx_parity.py`, `verify_no_ai_markers.py` PASS. |
| **FR-3** | `F005`, `F006` | **Regenerasi Diagram `Gambar 2.1` & `Gambar 3.1`:** Render ulang `gambar_rerangka_penelitian.png` (diagram murni tanpa teks/footer halaman, arah H4–H6 netral) dan `diagram_alur_penelitian.png` (jalur daring+luring, `N = 320`, `Uji Kelayakan Model (Uji F)`, `HC3 & WLS`, moderasi netral, label diamond tidak terpotong). | Kedua PNG beresolusi tinggi (`>= 2000 px` lebar), diperiksa visual via `read_file`, bebas caption ganda dan bebas frasa terlarang `D41`/`D43`/`D45`. |
| **FR-4** | `F007`, `F014`, `F015`, `F025` | **Kejujuran Prosedur Lapangan, Kronologi Data, & Eliminasi Klaim Kosong:** Sinkronkan prosedur pengumpulan data Bab III & 4.1.1 (periode `5–23 Des 2026`, klarifikasi mekanisme bantuan sesi komunitas & penjelasan kronologi urutan ekspor `146 -> 147`, tanpa kontradiksi "kuesioner kertas/verifikasi KTP" bila murni Google Forms `DO_NOT_COLLECT`, serta penyesuaian opsi sensitivitas bila D46 direvisi); hapus/jelaskan *"observasi langsung"* sesuai fakta; jelaskan perubahan Alpha pilot → utama secara objektif. | Tidak ada kontradiksi prosedur antar-Bab I, III, dan IV (anonimitas vs "verifikasi identitas", observasi kosong, alur 328 baris). |
| **FR-5** | `F008`, `F024`, `F026` | **Pengujian Statistik Tambahan di `.venv-analisis`:** Tambahkan pada `analyze_bab4.py` (mode deterministik, data `.tmp/sheet_responses.csv` asli tanpa fabrikasi): (a) model kuadratik + interaksi `H4–H6` dengan SE `HC3` (`F008`); dan bila disetujui Arthur (b) matriks korelasi antarvariabel / EFA (`Y` vs `M`), pemeriksaan konsistensi pola antar-rentang (`F025`), serta narasi efek langsung `M*` (`b = -0,1429`) sebagai kontrol (`F026`). | Tabel & angka baru tertuang di `bab4_n328/hasil_analisis.json`, `LAPORAN_BAB4.md`, dan Bab IV–V dengan 100% presisi angka; `F008` menjawab eksplisit apakah **H6** tetap signifikan atau melemah dalam model kuadratik. |
| **FR-6** | `F009`, `F010`, `F011`, `F013` | **Pengetatan Disiplin Klaim & Benang Merah:** Ubah `"Kelima hingga Ketujuh"` → `"Keempat hingga Keenam"` (`F013`); ubah klaim `"terkuat"` pada `X2` menjadi `"koefisien paling besar pada Model 2 OLS"` (`F009`); hapus *"literasi anggaran"* & redaksi kausal dari Abstrak ID/EN + tambahkan indikasi non-linear (`F010`); normalkan seluruh kalimat interpretatif Bab IV–V agar tetap asosiatif dan menandai mekanisme psikologis sebagai dugaan teoretis, serta merumuskan kekuatan **H6** seimbang antara OLS (`p=0,001`), HC3 (`p=0,017`), N=301 (`p=0,036`), dan WLS (`b=-0,108; p=0,046`) + hasil kuadratik `F008` (`F011`). | Naskah bebas kalimat kausal, bebas klaim variabel tidak terukur, dan konsisten antara rumusan masalah (1–6), gap (1–6), hasil, Abstrak, dan Bab V. |
| **FR-7** | `F012` | **Lampiran Instrumen Kuesioner 27 Butir & Pemetaan Provenance:** Tambahkan bagian `LAMPIRAN` (setelah `DAFTAR PUSTAKA`, sesuai Pedoman UKRIDA) berisi naskah lengkap kuesioner (C0, S1–S4, P1–P5, 27 butir Likert) disertai keterangan status per butir (*diadaptasi* vs *disusun peneliti dengan dukungan konseptual*) sambil mempertahankan `Tabel 3.2` 4 kolom sesuai `D42`. | Penguji dapat memeriksa bunyi seluruh 27 butir dan asal adaptasinya langsung dari naskah PDF/DOCX tanpa melanggar `D42`. |

---

## 4. Kebutuhan Non-Fungsional & Gerbang Mutu (Quality Gates)

1. **Zero Regression:** Semua gerbang kanonis yang sudah PASS sebelumnya wajib tetap PASS (`run_thesis_graph.py --gate extended` = **12/12 PASS**, `verify_docx_typography.py`, `verify_pdf_docx_parity.py`, `verify_no_ai_markers.py`), dengan `ABSTRAK` (`vii`) dan `ABSTRACT` (`viii`) masing-masing tetap 1 halaman.
2. **Satu Perubahan Logis per Iterasi:** Setiap perubahan pada statistik (`analyze_bab4.py`), bibliografi (`references.bib` / RIS), diagram, atau bab `.tex` diverifikasi langsung dengan keluaran asli (aturan *written ≠ tested locally ≠ verified*).
3. **Verifikasi Ulang Adversarial (`paper-audit` / `independent-auditor`):** Setelah rebuild final `.pdf` / `.docx`, lakukan 1 kali audit ulang penuh hanya pada naskah utama untuk mengonfirmasi seluruh `F001`–`F026` berstatus `Resolved` sebelum diserahkan ke bimbingan/sidang.

---

## 5. Risiko & Ketergantungan Terbuka

- **Mengubah `D21` (54 → 56 entri bibliografi):** Menambah `Mehrabian & Russell (1974)` dan `UU No. 24 Tahun 2013` memengaruhi cek paritas 6-arah (`G1`). Mitigasi: perbarui `.bib`, `RIS`, `CATALOG`, `SOURCE_OF_TRUTH`, dan generator sekaligus lalu verifikasi `G1 PASS`.
- **Risiko hasil statistik `F008` memengaruhi narasi `H6`:** Jika pada model kuadratik + `HC3`, interaksi `X3*·M*` tetap signifikan (`p < 0,05`), pembelaan `H6` menguat drastis; jika menjadi tidak signifikan, kesimpulan `H6` wajib diturunkan secara jujur (tidak boleh disembunyikan).
- **Ketergantungan input Arthur (Fase 0):** NIDN pembimbing/kaprodi, kepastian fakta jalur kertas vs Google Forms & observasi, serta pilihan cakupan sensitivitas `F007` dan uji opsional `F024`–`F026`.
