# EXECUTION PLAN
## Pengerjaan Remediasi Audit Naskah Utama (`F001`–`F026`, Baseline D46 $N = 320$)

> [!SUMMARY] Tujuan & Solusi Catatan Ini
> - **Untuk Apa:** Menetapkan urutan kerja deterministik, pembagian tugas per fase, perintah uji verifikasi, serta aturan penghentian (*circuit breaker*) untuk mengeksekusi [[04_Riset_&_Metodologi/PRD_REVISI_AUDIT_NASKAH_UTAMA_2026-12-25]].
> - **Masalah yang Diselesaikan:** Mencegah regresi lintas file (`TeX == MD == DOCX == PDF == Bib/RIS`) dan menghindari penyuntingan bab diskusi/kesimpulan sebelum hasil audit sumber pustaka (`F001`–`F002`) dan uji kuadratik `HC3` (`F008`) diketahui.
> - **Keputusan/Output:** Peta kerja 6 fase (`Fase 0` s.d. `Fase 5`) dengan verifikasi bertingkat hingga verifikasi ulang naskah utama pasca-perbaikan.

---

## Fase 0 — Gerbang Keputusan Arthur (Sebelum Menyunting Master `.tex`/`.bib`)

Eksekusi Fase 1–5 **menunggu jawaban Anda** pada 6 butir berikut:

| ID | Keputusan yang Dibutuhkan | Dampak ke Fase Eksekusi |
|---|---|---|
| **G-1** | **`F007` & D46 (Sesi 23 Des + Urutan Ekspor):** Tetap pakai **D46 Opsi (a)** (hanya tambah penjelasan periode `5–23 Des`, bentuk bantuan pencatatan, dan alasan urutan ekspor `146 -> 147`) **ATAU** tambah angka/uji sensitivitas tanpa sesi komunitas? | Menentukan skrip `--exclude-batch` & narasi `3.1`/`4.1.1`/`4.6.7`/`5.3`. |
| **G-2** | **`F008` + `F024`–`F026` (Uji Statistik Tambahan):** Setujui penambahan model kuadratik + interaksi `H4–H6` (`HC3`) (`F008`) sebagai wajib? Dan apakah uji opsional korelasi/EFA diskriminan (`F024`), analisis pola Alpha (`F025`), serta narasi kontrol `M*` (`F026`) disertakan? | Menentukan modifikasi `execution/analyze_bab4.py` dan jumlah tabel baru di Bab IV. |
| **G-3** | **`F014` & `F015` (Fakta Lapangan Luring & Observasi):** Apakah jalur luring memakai kertas (berapa buah & bagaimana input ke Forms) atau seluruhnya QR/perangkat Forms? Apakah ada verifikasi KTP/identitas? Apakah *"observasi langsung"* dihapus atau dilampirkan protokolnya? | Menentukan penyelarasan `1.1`/`3.2.2`/`3.2.3`/`4.1.1`. |
| **G-4** | **`F012` (Lampiran Kuesioner vs D42):** Setujui penambahan **Lampiran Kuesioner 27 butir lengkap + status adopsi/adaptasi per butir** sambil mempertahankan `Tabel 3.2` tetap 4 kolom (`D42`)? | Menentukan penambahan blok `LAMPIRAN` di `.tex` & builder DOCX. |
| **G-5** | **`F016` & `F021` (Penambahan Bibliografi `D21`):** Setujui menambah **Mehrabian & Russell (1974)** (asal S-O-R) dan **UU RI No. 24 Tahun 2013** sehingga paritas `D21` berubah dari `54` → `56` entri? | Menentukan pembaruan `references.bib`, `RIS`, Mendeley manifest, dan `G1`. |
| **G-6** | **`F019` (NIDN Pembimbing & Kaprodi):** Berikan **NIDN Dr. Fredella Colline** dan **NIDN Kaprodi (Rita Amelinda, S.E., M.M.)** serta tanggal persetujuan bila ingin mengganti placeholder di frontmatter sekarang. | Menentukan edit [build_proposal_word.py](file:///home/arthurreezan/Documents/Kuliah/Skripsi/SKRIPSI-arthur/execution/build_proposal_word.py) & [extract_frontmatter_pages.py](file:///home/arthurreezan/Documents/Kuliah/Skripsi/SKRIPSI-arthur/execution/extract_frontmatter_pages.py). |

---

## Fase 1 — Audit Verifikasi Sumber Asli (`F001`, `F002`, `F016`, `F021`)

**Tujuan:** Menghilangkan 100% salah atribusi sebelum menulis ulang kalimat di Bab I, II, III, IV, V.
- **Input:** Seluruh PDF lokal di [[06_Referensi_Jurnal_PDF]] dan [[01_Naskah_Utama/references.bib]].
- **Langkah:**
  1. Inspeksi metadata, abstrak, tabel variabel, dan hasil utama pada PDF terkait:
     - Prioritas kritis (`F001`–`F002`): `2023_Katauke...pdf`, `2024_Artadita...pdf`, `2022_Lubis...pdf`, `2024_Dewi...pdf`, `2026_Dewi...pdf`, `2024_Gong...pdf`, `baur2018bitcoin`, `chan2017state`, `2022_Zhang...pdf` (`zhang2022uncertainty`).
     - Pemeriksaan lanjutan (`F002`): `2023_Rafael_Lopes...pdf`, `2023_Jain...pdf`, `2023_Alfina...pdf`, `2022_Gachter...pdf`, `2024_Aquino...pdf`, `qu2023impulse`, plus `1974_Mehrabian_Russell...pdf` (`F016`), `baumeister2024selfcontrol`, `statista2024pokemon`, `pricecharting2024`, `pokemoncompany2024` (`F020`–`F021`).
  2. Susun matriks pemetaan singkat (**Kode Bib → Konstruk/Variabel Nyata → Klaim Sah vs Klaim Dilarang**) dan simpan sebagai bagian dari laporan kerja sebelum mengedit `.tex`.
- **Gate Fase 1:** Tidak boleh ada klaim di `Proposal_Arthur_PokemonTCG.tex` dan `Tabel 2.1` yang melampaui temuan PDF sumber; `katauke2023financial` tidak lagi diklaim sebagai moderator hedonis, `artadita2024how` tidak lagi diklaim menguji kelengkapan/spekulasi.

---

## Fase 2 — Komputasi Statistik Tambahan (`F008`, `F007`/`G-1`, `F024`–`F026`)

**Tujuan:** Menghasilkan angka empiris deterministik dari `.tmp/sheet_responses.csv` sebelum menyunting Bab IV–V.
- **Lingkungan:** `.venv-analisis/bin/python execution/analyze_bab4.py` (memakai `statsmodels`, `scipy`, `pandas`, `numpy`).
- **Langkah:**
  1. Perbarui `execution/analyze_bab4.py`:
     - Tambah model kuadratik + interaksi penuh (`Y ~ X1* + X2* + X3* + M* + (X1*·M*) + (X2*·M*) + (X3*·M*) + X1*^2 + X2*^2 + X3*^2 + M*^2`) beserta OLS & **SE robust HC3**, uji Wald/F blok, untuk menjawab **`F008`** apakah **H6** tetap signifikan atau berubah saat kelengkungan dikontrol.
     - Jika **G-2(b)** disetujui: tambah matriks korelasi 5 konstruk, EFA (PCA/PAF dengan rotasi atau komponen untuk memeriksa pemisahan `Y` vs `M` dan uji faktor tunggal Harman untuk indikasi *common method bias*), serta pembandingan Alpha/pola jawaban pilot (`n=30`) vs pasca-pilot (`n=290`) / rentang pengisian (`F025`).
     - Jika **G-1 Opsi 2** dipilih: tambahkan sensitivitas tanpa baris sesi komunitas 23 Des sebagai komparasi tambahan.
  2. Jalankan run kanonis ke `03_Instrumen_&_Data_Survei/03_Output_SPSS_MRA/bab4_n328/` dan verifikasi langsung isi `hasil_analisis.json`.
  3. Perbaiki pula pelabelan header di skrip `analyze_bab4.py` agar `bab4_n328/LAPORAN_BAB4.md` tidak lagi mencetak sisa label `N = 188`/`169` di judul seksi.
- **Gate Fase 2:** Output `hasil_analisis.json` terverifikasi lengkap (OLS, HC3, N=301, WLS, dan spesifikasi kuadratik `F008` + opsi EFA), tanpa menyentuh atau memodifikasi data mentah `.tmp/sheet_responses.csv`.

---

## Fase 3 — Regenerasi Aset Diagram & Perbaikan Caption (`F004`, `F005`, `F006`)

**Tujuan:** Memastikan seluruh gambar (`Gambar 2.1`, `3.1`, `4.1`) 100% selaras D41–D46 dan beresolusi publikasi.
- **Langkah:**
  1. **`F005` (`Gambar 2.1` — [gambar_rerangka_penelitian.png](file:///home/arthurreezan/Documents/Kuliah/Skripsi/SKRIPSI-arthur/01_Naskah_Utama/images/gambar_rerangka_penelitian.png)):** Buat HTML/SVG bersih berisi diagram saja (elips/kotak rapi: `X1`, `X2`, `X3`, `M`, `Y`; garis solid `H1`–`H3`; garis putus-putus `H4`–`H6` netral tanpa `(-)` dan tanpa membingungkan persimpangan garis; tanpa caption/sumber/footer halaman `| 23` di dalam gambar) lalu render via `brave-browser --headless`.
  2. **`F006` (`Gambar 3.1` — [diagram_alur_penelitian.png](file:///home/arthurreezan/Documents/Kuliah/Skripsi/SKRIPSI-arthur/01_Naskah_Utama/images/diagram_alur_penelitian.png)):** Gambar ulang diagram alur 8 tahap: `H4–H6` netral (`efek moderasi Self-Control`); Tahap 6 mencantumkan distribusi dua jalur (daring & luring) + ambang minimal 111 + realisasi bersih `N = 320` (dan pilot `N = 30` termasuk sebagai evaluasi awal); Tahap 7 mencantumkan Shapiro-Wilk/KS, VIF, Breusch-Pagan & linearitas, MRA 2 tahap (`Uji Kelayakan Model (Uji F)`, `ΔR²`, `Uji Parsial (t)`, `Simple Slopes`, `HC3`, `WLS`, serta uji ketahanan kuadratik bila `F008` aktif); perbaiki posisi teks `"Ya (r_hitung > r_tabel; α >= 0,70)"` agar tidak terpotong di tepi kanan.
  3. **`F004` (`Gambar 4.1` caption):** Ubah baris `2443` `execution/build_proposal_word.py` dari `(*N* = 188)` → `(*N* = 320)`.
- **Gate Fase 3:** Inspeksi visual ketiga PNG (`read_file` resolusi tinggi) menunjukkan 0 teks terpotong, 0 caption ganda, 0 istilah terlarang `D41`–`D46`.

---

## Fase 4 — Penyuntingan Master `.tex`, `.bib`/Mendeley, Builder, & Lampiran

Dilakukan berurutan per blok logis dengan memverifikasi tidak ada perubahan tak disengaja:

1. **Bibliografi & Paritas 6-Arah (`F003`, `F016`, `F021`, `F022`):**
   - Hapus `note = {... pengganti ...}` di `01_Naskah_Utama/references.bib`.
   - Tambahkan `mehrabian1974approach` (dan `uu2013adminduk` bila **G-5** disetujui); samakan `statista2024pokemon` / `pricecharting2024` / `pokemoncompany2024`; lengkapi DOI yang valid pada entri artikel; selaraskan generator/format Daftar Pustaka APA 7 (`&`, tanpa angka, DOI tampil).
   - Sinkronkan berkas RIS/Mendeley/Katalog (`python3 execution/run_thesis_graph.py --gate parity` untuk menguji `G1` & `G2`).
2. **Frontmatter, Bab I, & Bab II (`F001`, `F002`, `F009`–`F016`, `F018`–`F021`):**
   - Abstrak ID/EN (`F010`): hapus klaim *"literasi anggaran"*, perbaiki redaksi ke bahasa asosiatif, tambahkan hasil non-linearitas/kuadratik (`F008`), jaga muat 1 halaman (`vii`, `viii`).
   - Bab I (`F001`, `F002`, `F013`, `F015`, `F018`, `F021`): perbaiki `Pok'emon`, pindahkan `"Catatan kaki Gambar 1.3: ..."` ke caption/sumber di bawah Gambar 1.3, perbaiki penomoran gap `"Keempat hingga Keenam"`, perbaiki sitasi gap `Katauke`/`Artadita`/`Baur`/`Lubis`/dll. sesuai Fase 1, hapus/klarifikasi klaim `"observasi langsung"` sesuai **G-3**, selaraskan rujukan UU 24/2013.
   - Bab II (`F001`, `F002`, `F016`, `F020`): perbaiki asal S-O-R ke Mehrabian & Russell (1974) + Huo et al. (2023) sebagai penerapan; selaraskan `Tabel 2.1` dan narasi pengembangan hipotesis H1–H6 terhadap temuan Fase 1; perbaiki `Baumeister et al., 2024` dan `The Pokémon Company, 2024`.
3. **Bab III & Lampiran (`F012`, `F014`, `F015`, `F018`, `F025`):**
   - Hapus instruksi `"Tabel disusun menggunakan format terbuka (open table)..."` (b.1071); perbaiki narasi kuesioner kertas / "verifikasi identitas" / "tanpa penyaringan manual" sesuai **G-1** & **G-3**; jelaskan status pilot `N = 30` masuk sampel utama secara eksplisit (menyelaraskan teks dengan `Gambar 3.1` & `Tabel 3.3`).
   - Pertahankan `Tabel 3.2` 4 kolom (`D42`), dan tambahkan bagian **`LAMPIRAN`** (setelah Daftar Pustaka, atau bagian terstruktur yang didukung parser `sync_markdown_from_tex.py` & `build_proposal_word.py`) berisi seluruh naskah kuesioner + tag provenance per butir (**G-4**).
4. **Bab IV & Bab V (`F007`–`F011`, `F017`, `F018`, `F023`, `F024`–`F026`):**
   - Tambahkan subbagian/tabel spesifikasi kuadratik + `HC3` (`F008`), pembaruan kronologi pengumpulan data & urutan ekspor (`F007`), serta matriks korelasi/EFA/kontrol `M*` sesuai **G-2(b)**.
   - Revisi seluruh frasa peringkat (`"prediktor langsung terkuat"` → `"koefisien terbesar pada Model 2 OLS"`), hapus `bab4_n328/` dari 4.6.7, lunakkan diksi overclaim di 4.6 & Bab V menjadi asosiatif, serta sesuaikan kesimpulan **H6** dengan hasil empiris `F008` dan WLS (`p = 0,046`).
5. **Skrip Builder & Frontmatter (`F003`, `F004`, `F018`, `F019`, `F022`, `F023`):**
   - Perbarui `execution/build_proposal_word.py` (line `2443` `N = 320`, strip penutup `}` di flushleft/catatan tabel `F018`, `keep_with_next` penuh pada caption + tabel + sumber `Tabel 4.13` agar tidak terlempar ke halaman terpisah `F023`, formatter Daftar Pustaka APA 7 dari `.bib` atau sinkronisasi blok DP, dukungan Lampiran Kuesioner, serta NIDN sesuai **G-6**).
   - Sinkronkan `execution/sync_markdown_from_tex.py` (hapus `[DP preserved from existing file]` lama atau sinkronkan langsung dari `references.bib`, konversi `Pok\'emon` -> `Pokémon`, konversi unicode subskrip/superskrip bersih pada bobot WLS `\hat{\sigma}_i`) dan `execution/extract_frontmatter_pages.py` (Abstrak ID/EN revisi + NIDN).

---

## Fase 5 — Rebuild Rantai Penuh, 4 Gerbang Verifikasi, & Re-Audit Akhir

1. **Jalankan rantai build lengkap:**
   - `.venv/bin/python execution/sync_markdown_from_tex.py`
   - `.venv/bin/python execution/build_proposal_word.py`
   - `.venv/bin/python execution/extract_frontmatter_pages.py`
   - `soffice --headless --convert-to pdf --outdir 01_Naskah_Utama 01_Naskah_Utama/Proposal_Arthur_PokemonTCG.docx`
2. **Periksa paginasi & nomor halaman TOC/LOT/LOF aktual di PDF:** Pastikan `ABSTRAK` (`vii`) & `ABSTRACT` (`viii`) tetap 1 halaman, Daftar Isi/Tabel/Gambar/Lampiran cocok dengan halaman PDF. Jika bergeser, perbarui nomor halaman di `build_proposal_word.py`, rebuild ulang, dan ulangi pemeriksaan.
3. **Jalankan seluruh 4 gerbang kanonis:**
   - `.venv/bin/python execution/verify_docx_typography.py`
   - `.venv/bin/python execution/verify_pdf_docx_parity.py`
   - `.venv/bin/python execution/verify_no_ai_markers.py`
   - `.venv/bin/python execution/run_thesis_graph.py --gate extended` (**12/12 PASS**)
4. **Verifikasi langsung temuan audit `F001`–`F026`:**
   - Pemindaian teks PDF untuk memastikan 0 hit residual (`N = 188`, `pengganti`, `spero`, `open table`, `.}`, `Kelima hingga Ketujuh`, `F_change`, `120–150`, `Catatan kaki Gambar 1.3`, `Pok'emon`, jalur `bab4_n328/`) dan inspeksi visual `PDF` halaman `Gambar 2.1`, `3.1`, `4.1`, `Tabel 4.13`, `ABSTRAK`, `ABSTRACT`, `DAFTAR PUSTAKA`, dan `LAMPIRAN`.
   - Opsional: lakukan 1 putaran re-audit via subagen `independent-auditor` / prompt audit naskah utama dengan batasan maksimal 3 iterasi (*circuit breaker*).
5. **Sinkronisasi dokumentasi & Git (hanya atas persetujuan akhir):**
   - Perbarui `00_DASHBOARD_SECOND_BRAIN.md`, `04_Riset_&_Metodologi/SOURCE_OF_TRUTH.md` (catat keputusan baru seperti `D47` bila ada revisi metode/lampiran), `LOG_SESI_SECOND_BRAIN.md`, `docs/agent/PROJECT_STATE.md`, dan `OPEN_TASKS.md`.
   - Tunggu persetujuan eksplisit Arthur sebelum `git commit` & `git push`.
