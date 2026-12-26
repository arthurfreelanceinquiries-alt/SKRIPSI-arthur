# LAPORAN RE-AUDIT AKADEMIK INDEPENDEN
## Skripsi D48 — Program Studi Manajemen FEB UKRIDA

**Repository:** arthurfreelanceinquiries-alt/SKRIPSI-arthur  
**Branch audit:** improvement/target-audit-9-5  
**Commit baseline:** 5080661  
**Tanggal audit:** 26 Desember 2026  
**Objek:** TeX master, Markdown naskah, BibTeX, Buku Pedoman FEB UKRIDA 2023, JSON analisis, laporan Bab IV, scorecard, QA report, dan memo kesiapan sidang.

> Dokumen ini adalah ringkasan operasional hasil re-audit. Berkas audit terperinci yang dibagikan terpisah tetap menjadi catatan kerja lengkap. Skor di bawah adalah penilaian auditor atas bukti pada commit acuan, bukan nilai resmi kampus atau persetujuan pembimbing.

---

## 1. Putusan dan skor

**Skor re-audit independen: 8,0/10**, meningkat dari 5,5/10 pada audit sebelumnya (+2,5). Klaim 9,33/10 belum terbukti secara independen. Naskah layak dibawa ke bimbingan akhir, tetapi belum layak dinyatakan final untuk cetak/pendaftaran sidang.

| Aspek | Bobot | Skor | Kontribusi |
|---|---:|---:|---:|
| Rumusan masalah dan kontribusi | 10% | 8,5 | 0,85 |
| Teori dan literatur | 15% | 8,5 | 1,275 |
| Metodologi, etika, sampling, pengukuran | 20% | 7,2 | 1,44 |
| Data, statistik, reproduktibilitas | 20% | 8,5 | 1,70 |
| Pembahasan dan implikasi | 15% | 8,5 | 1,275 |
| Penulisan dan referensi | 10% | 7,8 | 0,78 |
| Format dan kesiapan sidang | 10% | 6,8 | 0,68 |
| **Total** | **100%** |  | **8,0/10** |

Peningkatan utamanya: alur sampel 341 → 333 → 303 dijelaskan lebih transparan; Gao et al. dan Barasz et al. dibedakan; X3 diakui sebagai instrumen yang dikembangkan peneliti tanpa CVI/cognitive interview; klaim AVE/Fornell–Larcker ditarik; dan hasil RESET dilaporkan sebagai keterbatasan yang belum terselesaikan.

## 2. Status temuan kritis

| ID | Status | Kesimpulan |
|---|---|---|
| KR-01 — Gao/Barasz dan asal X2_5 | TUNTAS | Gao dipakai untuk collection-goal adoption/tipping point; Barasz untuk pseudo-set framing; X2_5 diakui sebagai butir buatan peneliti. Jangan menyebut Gao sebagai bukti kenaikan dorongan membeli yang monoton. |
| KR-02 — Overlap Y, X1, dan M | SEBAGIAN | Penghapusan klaim AVE/Fornell–Larcker dan pengakuan overlap sudah tepat. Parallel Analysis menyarankan empat faktor; PAF empat faktor menempatkan Y dan X1 pada faktor yang sama. Validitas diskriminan belum terkonfirmasi. |
| KR-03 — Instrumen X3 | SEBAGIAN | Asal-usul dan batas validasi dijelaskan. Konsultasi WhatsApp bukan CVI, cognitive interview, atau validasi formal. Alpha tidak membuktikan validitas konstruk. |
| KR-04 — Ramsey RESET | TUNTAS untuk kejujuran pelaporan | RESET tetap signifikan. HC3, WLS, atau blok kuadratik tidak menghapus masalah spesifikasi fungsi. Inferensi harus dibatasi. |
| KR-05 — 341 → 333 → 303 dan S4–P4 | SEBAGIAN | Alur data dan 30 kasus S4/P4 telah diungkap. Pemilihan N=333 sebagai sampel utama dan perlakuan 30 kasus tetap memerlukan keputusan tertulis pembimbing. |

## 3. Status temuan mayor

| ID | Status | Sisa tindakan |
|---|---|---|
| MJ-01 Populasi tidak diketahui | TUNTAS | Pertahankan istilah unknown population size. |
| MJ-02 Purposive sampling | TUNTAS | Jangan mengklaim distribusi sampel proporsional secara statistik. |
| MJ-03 Green dan power | SEBAGIAN | Pisahkan rule-of-thumb Green dari power analysis. Klaim power ≥.80, alpha .05, f²=.15 tidak boleh diturunkan hanya dari rumus Green. Jangan jadikan post-hoc power sebagai bukti utama. |
| MJ-04 Pooling pilot | SEBAGIAN | Butuh persetujuan tertulis pembimbing atas pooling pilot N=30. |
| MJ-05 Responden usia 17 | SEBAGIAN | Minta konfirmasi Prodi/komite etik; status administratif/KTP tidak otomatis menyelesaikan etik partisipan. |
| MJ-06 S-O-R | SEBAGIAN | Jelaskan sebagai lensa interpretatif, bukan model S-O-R penuh yang seluruh komponennya diuji. |
| MJ-07 Klaim kausal cross-sectional | TUNTAS | Pertahankan bahasa asosiatif dan batas inferensi kausal. |
| MJ-08 Kontrol terukur | SEBAGIAN | Nyatakan kontrol tidak menghilangkan omitted-variable bias. |
| MJ-09 Status collector/single card | SEBAGIAN | Pertahankan sebagai keterbatasan karena tidak diukur. |
| MJ-10 Kontribusi Manajemen Keuangan | SEBAGIAN | Jangan mengklaim pengukuran spending/return jika variabel itu tidak diukur. |
| MJ-11 Penjelasan alternatif H2/H5 | TUNTAS | Pertahankan pembahasan alternatif. |
| MJ-12 Klaim lokal LGS/Gym Battle | SEBAGIAN | Tambahkan sumber lokal primer bertanggal atau batasi klaim. |
| MJ-13 PriceCharting vs grading | TUNTAS | Pertahankan pembedaan entitas/jenis data. |
| MJ-14 Pemetaan asal item Y/X1 | SEBAGIAN | Tegaskan butir yang benar-benar diadaptasi versus adaptasi konseptual. |
| MJ-15 Generalisasi | TUNTAS | Pertahankan batas generalisasi purposive sample. |
| MJ-16 Kesesuaian seluruh referensi | SEBAGIAN | Audit satu per satu seluruh 56 referensi; dua URL Springer pernah gagal diakses HTTP 503, bukan bukti DOI salah. |
| MJ-17 Novelty | SEBAGIAN | Nyatakan kontribusi kontekstual; hindari klaim pertama/terbaru tanpa systematic search. |

## 4. Status temuan minor dan teknis

| ID | Status | Catatan |
|---|---|---|
| MN-01 APA 7 | SEBAGIAN | Jalur TeX memakai natbib + apalike, sementara pipeline DOCX/MD mengklaim APA 7. Tentukan satu gaya akhir dan konsistenkan. |
| MN-02 Metadata Statista | TUNTAS | Pertahankan metadata yang sudah diperbaiki. |
| MN-03 Snapshot PriceCharting | TUNTAS | Pertahankan tanggal snapshot. |
| MN-04 Penomoran set Pokémon | TUNTAS | Pertahankan pembedaan nomor set. |
| MN-05 ΔR² | SEBAGIAN | Tambahkan catatan bahwa ΔR² berasal dari presisi penuh sebelum pembulatan; selisih angka tampilan dapat tampak .1050 sementara JSON dibulatkan .1049. |
| MN-06 Kalender bulan | TUNTAS | Pertahankan konsistensi periode. |
| MN-07 Wording GAGAL memoderasi | TUNTAS | Tidak ditemukan pada teks yang diperiksa. |
| MN-08 Wording menetralkan | TUNTAS | Tidak ditemukan; +1 SD yang tidak signifikan bukan bukti penetralan universal. |
| MN-09 revisionId | TUNTAS | Tidak ditemukan pada TeX/MD yang diperiksa. |
| MN-10 Konsistensi judul | TUNTAS | Judul konsisten, tetapi halaman judul formal masih perlu dibuat. |
| MN-11 NIDN/tanda tangan | GERBANG MANUAL | Tunggu data administrasi resmi. |
| MN-12 Lampiran reproduktibilitas | SEBAGIAN | JSON lebih lengkap daripada LAPORAN_BAB4.md; data mentah tidak berada di Git. |

## 5. Hasil statistik yang dicocokkan

Nilai utama yang diperiksa konsisten dengan JSON kanonis untuk angka yang diuji; bukan audit ulang penuh dari data mentah.

- Reliabilitas main N=333: Y .9329; X1 .9161; X2 .9129; X3 .8994; M .9220.
- Sensitivitas N=303: Y .9335; X1 .9124; X2 .9135; X3 .9013; M .9194.
- MRA Model 2 N=333: R² .6589; adjusted R² .6515; ΔR² .1049; F 89.6681. Koefisien: X1 .4665; X2 -.0132; X3 .3145; M -.4372; X1×M -.1589; X2×M -.0318; X3×M -.3424.
- N=303 Model 2: R² .6644; adjusted R² .6564; ΔR² .0939; F 83.4251.
- Measurement: KMO .9273; Bartlett χ² 6403.61, df=351, p<.001. Parallel Analysis 2.000 permutasi menyarankan empat faktor; eigenvalue faktor kelima 1.2097 di bawah P95 acak 1.3525.
- PAF empat faktor menempatkan Y dan X1 pada faktor pertama yang sama. Ini menandakan masalah pemisahan konstruk yang serius, bukan bukti otomatis bahwa keduanya identik.
- RESET power 2: F(1,324)=25.4687, p=7.51e-7; power 3: F(2,323)=13.4450, p=2.46e-6. Wald HC3 fitted²/fitted³ juga signifikan.
- Blok kuadratik terpilih tidak signifikan (OLS p=.2359; HC3 Wald p=.2727), tetapi hasil ini tidak membuktikan tidak ada kelengkungan lain dan tidak membatalkan RESET.
- Cook’s D maksimum .0452; tidak ada observasi Cook’s D >1; terdapat 22 kasus di atas 4/n. Lakukan penilaian pengaruh secara transparan, bukan menghapus kasus otomatis.

## 6. Temuan baru yang harus diperbaiki

1. Abstrak menyebut “semua 27 item valid dan reliabel” secara terlalu luas. Ubah menjadi klaim terbatas bahwa butir memenuhi kriteria uji item-total yang digunakan dan konstruk menunjukkan konsistensi internal; jangan menyimpulkan validitas konstruk/discriminant validity.
2. Green (1991) tidak membuktikan power ≥.80 atau f²=.15 hanya melalui dua rumus rule-of-thumb. Artikel tersebut membedakan aturan praktis dari power analysis dan mengaitkan kecukupan sampel dengan effect size. DOI: https://doi.org/10.1207/s15327906mbr2603_7.
3. Klaim uji kuadratik “memastikan” hasil tidak terpengaruh kelengkungan tersembunyi terlalu kuat. Ubah menjadi pemeriksaan sensitivitas atas empat suku kuadratik yang dipilih.
4. p>.05 tidak mengonfirmasi normalitas/homoskedastisitas. Gunakan “tidak ditemukan bukti statistik yang cukup untuk menolak ...”.
5. LAPORAN_BAB4.md belum sinkron dengan PAF/Promax, Parallel Analysis, Cook’s D dan RESET Wald HC3 yang tersedia di JSON/TeX.
6. Lampiran 3 perlu menampilkan matriks 4-faktor item-level atau ringkasan yang memadai, bukan hanya matriks 5-faktor dan rentang.
7. Halaman formal yang belum tampak: halaman judul terpisah, pernyataan izin publikasi, daftar persamaan (karena persamaan dipakai), dan biodata penulis.
8. Pedoman meminta nomor Romawi di tengah bawah; TeX memakai footer kanan. Cover perlu logo 5×5 cm dan teks emas sesuai pedoman; isi tetap hitam. Peran penguji perlu disesuaikan dengan penetapan resmi.
9. PDF 112 halaman yang tersedia dibuat dari ekspor LibreOffice/DOCX, bukan build langsung XeLaTeX. Build TeX final dan inspeksi PDF belum terverifikasi.
10. provenance_manifest.json menyatakan raw_input_committed=false. Oleh sebab itu reproduksi pipeline dari file Excel mentah tidak dapat disahkan dari Git snapshot.

## 7. Gerbang manusia/kampus

Agen tidak boleh mengarang atau menutup hal berikut:
- Persetujuan tertulis pembimbing atas pooling 30 pilot, pilihan N=333 vs N=303, dan penanganan 30 kasus S4–P4/108 kasus ambigu.
- Konfirmasi Prodi/komite etik tentang partisipan usia 17 tahun dan persyaratan persetujuan wali/peninjauan etik.
- Nama, NIDN, komposisi penguji, tanggal sidang, tanda tangan, dan stempel resmi.
- Akses data mentah yang aman untuk pembimbing/auditor tanpa memasukkan PII ke Git.
- Bukti akses/metadata resmi untuk dua DOI Springer yang sebelumnya tidak terjangkau.

## 8. Batas audit dan rekomendasi

Audit menggunakan commit acuan 5080661. Data mentah tidak tersedia dalam branch; angka utama yang diperiksa dicocokkan dengan JSON, bukan dihasilkan ulang dari 341 respons mentah. PDF final juga belum terbukti berasal dari TeX master yang sama. Jangan menyebut hasil sebagai reproduksi independen 100%.

**Rekomendasi:** lanjutkan bimbingan akhir. Tuntaskan P0 formal, koreksi P1 wording/metodologi, sinkronisasi JSON–TeX–Markdown, build XeLaTeX dan QA PDF, serta semua human gate sebelum menyatakan naskah final siap cetak/sidang.

### Sumber kerja
- Branch: https://github.com/arthurfreelanceinquiries-alt/SKRIPSI-arthur/tree/improvement/target-audit-9-5
- TeX master: https://github.com/arthurfreelanceinquiries-alt/SKRIPSI-arthur/blob/improvement/target-audit-9-5/01_Naskah_Utama/Proposal_Arthur_PokemonTCG.tex
- Markdown naskah: https://github.com/arthurfreelanceinquiries-alt/SKRIPSI-arthur/blob/improvement/target-audit-9-5/01_Naskah_Utama/PROPOSAL_SKRIPSI_POKEMON_TCG.md
- Pedoman FEB UKRIDA 2023: https://github.com/arthurfreelanceinquiries-alt/SKRIPSI-arthur/blob/improvement/target-audit-9-5/05_Pedoman_%26_Referensi/Buku%20Pedoman%20Penyusunan%20Tugas%20Akhir%202023.md
- JSON analisis: https://github.com/arthurfreelanceinquiries-alt/SKRIPSI-arthur/tree/improvement/target-audit-9-5/03_Instrumen_%26_Data_Survei/03_Output_SPSS_MRA/final_341
- QA dan readiness: https://github.com/arthurfreelanceinquiries-alt/SKRIPSI-arthur/tree/improvement/target-audit-9-5/docs/improvement
