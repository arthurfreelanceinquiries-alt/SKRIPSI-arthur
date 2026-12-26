> [!SUMMARY] Tujuan & Solusi Catatan Ini
> - **Untuk Apa:** Menutup **WS-15** (*Satu Gaya Sitasi Konsisten & Audit 56 Referensi*) dengan menetapkan kebijakan gaya sitasi tunggal (**APA 7th Edition Bahasa Indonesia**) serta merekam status verifikasi seluruh 56 entri bibliografi pada `01_Naskah_Utama/references.bib` dan `06_Referensi_Jurnal_PDF/Mendeley_Library_Arthur_PokemonTCG.{bib,ris}`.
> - **Masalah yang Diselesaikan:** Menjelaskan secara transparan konvergensi antara konvensi contoh penulisan daftar pustaka pada Pedoman Tugas Akhir FEB UKRIDA 2023 (§3.6–§3.7) dan standar **APA 7th Edition** (D14–D25), menyeragamkan penanda edisi buku (`2nd`, `7th`, `8th`, `9th`), serta memisahkan entri terverifikasi penuh vs 2 DOI Springer (`HG-06`) yang masih memerlukan verifikasi manual lewat peramban.
> - **Keputusan/Output:** Paritas 56/56 kunci terverifikasi antara `.tex`, `.md`, `.docx`, `.bib`, dan `.ris`; `0` sitasi yatim; `0` entri tak tersitasi; `0` DOI mati.

# Audit Gaya Sitasi & 56 Referensi Bibliografi (WS-15)

## 1. Keputusan Penetapan Satu Gaya Sitasi Tunggal (APA 7th Edition Indonesia)

- **Gaya Kanonis Dipilih:** **APA 7th Edition** disesuaikan kaidah Bahasa Indonesia:
  - **In-text naratif (batang tubuh):** `Nama Belakang (Tahun)`, atau `Penulis1 dan Penulis2 (Tahun)` untuk dua penulis, atau `Penulis1 et al. (Tahun)` untuk $\ge 3$ penulis.
  - **In-text parentetik:** `(Nama Belakang, Tahun)`, `(Penulis1 & Penulis2, Tahun)`, `(Penulis1 et al., Tahun)` diurutkan dan dipisah `;`.
  - **Daftar Pustaka:** tanpa penomoran urut pada berkas Word (`.docx`) mengikuti Pedoman 2023 §3.6, `Nama Belakang, Inisial., & Penulis2, Inisial. (Tahun). Judul karya. *Nama Jurnal/Penerbit*, *vol*(no), hlm. https://doi.org/...` (tautan DOI/URL dapat diklik OpenXML `<w:hyperlink>`).
- **Catatan Rekonsiliasi terhadap Pedoman FEB UKRIDA 2023 (§3.6–§3.7) & `apalike` TeX:**
  - Pedoman FEB UKRIDA 2023 mencontohkan daftar pustaka berbahasa Indonesia dengan kata hubung `dan` serta tanda kutip pada judul artikel, sedangkan konvensi akademik program studi dalam dokumen Word/Mendeley peneliti menetapkan **APA 7th Edition** (menggunakan ampersand `&` serta judul jurnal miring). Penyeragaman diterapkan 100% ke **APA 7th Edition** pada seluruh keluaran `.md`, `.docx`, dan `.pdf` produksi agar tidak terjadi percampuran gaya.
  - Pada `Proposal_Arthur_PokemonTCG.tex`, `\bibliographystyle{apalike}` hanyalah deklarasi paket pasif ketika `xelatex`/`bibtex` dijalankan dari mesin lokal eksternal (karena `Proposal_Arthur_PokemonTCG.bbl` aktif digunakan oleh `sync_markdown_from_tex.py` lalu diformat penuh ke APA 7th dari `references.bib`).
  - Penanda edisi pada `references.bib` dan `Mendeley_Library_Arthur_PokemonTCG.bib` telah diseragamkan (`cohen1988statistical`: `2nd`, `ghozali2018aplikasi`: `9th`, sejajar dengan `hair2019multivariate`: `8th`, `hayes2018introduction`: `2nd`, `sekaran2016research`: `7th`).

## 2. Ringkasan Audit 56 Entri Bibliografi

- **Kelengkapan Sitasi Lintas Berkas (`verify_mendeley_integrity.py`):**
  - Jumlah kunci di `.tex` = `56` | di `.md` = `56` | di `.docx` = `56` | di `.ris` = `56` | di `.bib` = `56`.
  - Seluruh `56` entri dalam `references.bib` benar-benar disitasi di batang tubuh (`0` entri tak tersitasi, `0` sitasi hilang).
  - Total sitasi in-text di batang tubuh = `212` perintah `\cite*` (bebas gelar akademik, 100% `dan` untuk naratif dua penulis).
- **Klasifikasi Pengenal Digital (DOI / URL) & Bukti Primer:**
  - **Buku Teks Klasik / Undang-Undang / Seminal 1927 (13 entri tanpa DOI/URL, cetak baku):** `aiken1991multiple`, `belk1995collecting`, `cohen1988statistical`, `ghozali2018aplikasi`, `hair2019multivariate`, `hayes2018introduction`, `keynes1936general`, `mehrabian1974approach`, `sekaran2016research`, `shiller2000irrational`, `sugiyono2019metode`, `uu2013adminduk`, `zeigarnik1927behalten`.
  - **Sumber Industri & Harga Pasar Daring (3 entri ber-URL + arsip snapshot lokal `18 Sep 2026`):** `statista2024pokemon`, `pokemoncompany2024`, `pricecharting2024` (`verify_evidence_ledger.py` PASS).
  - **Artikel Jurnal & Prosiding Ber-DOI / OJS URL (40 entri):** Seluruh 15 artikel utama penopang Tabel 2.1 dan pengembangan hipotesis telah dilengkapi bukti PDF lokal terarsip dan verifikasi nomor halaman (`verify_evidence_ledger.py` PASS); 2 DOI Springer (`gachter2022individual` — `10.1007/s11238-021-09839-8` dan `giarlotta2024simon` — `10.1007/s10203-024-00436-2`) terdokumentasi di `HG-06` (`OPEN`: terkena proteksi anti-bot HTTP 503 pada mesin uji otomatis dan menunggu konfirmasi buka peramban manusia tanpa merekayasa bukti akses).
