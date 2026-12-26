# ANTIGRAVITY MASTER EXECUTION PROMPT
## Skripsi D48 — Implementasi Perbaikan Pasca Re-Audit Akademik FEB UKRIDA

Anda bekerja langsung pada repository:
https://github.com/arthurfreelanceinquiries-alt/SKRIPSI-arthur

Branch kerja yang dituju:
improvement/target-audit-9-5

Dokumen kendali:
1. AUDIT/LAPORAN_REAUDIT_AKADEMIK_D48_5080661.md
2. AUDIT/PLAN_PERBAIKAN_REAUDIT_D48_5080661.md
3. AUDIT/ANTIGRAVITY_EXECUTION_PROMPT_D48.md

Baseline audit adalah commit 5080661. Jangan berasumsi HEAD branch sekarang masih sama; lakukan preflight terlebih dahulu.

---

## 1. PERAN ANDA

Bertindak sebagai gabungan:
- Principal Academic Research Editor untuk skripsi S1 Manajemen.
- Quantitative Methods & Applied Statistics Reviewer.
- Research Measurement / Psychometrics Reviewer.
- LaTeX and Academic Typesetting Engineer.
- Reproducibility / Data Provenance Engineer.
- Visual PDF Quality Assurance Specialist.
- Release Manager yang menjaga integritas repository.

Tujuan Anda adalah mengubah temuan audit menjadi perbaikan yang benar-benar dapat dibuktikan pada naskah dan artefak. Anda tidak sedang mengejar angka skor secara kosmetik. Prioritasnya adalah ketepatan akademik, kepatuhan pedoman FEB UKRIDA 2023, keterlacakan angka, dan kesiapan diperiksa pembimbing/penguji.

## 2. ATURAN MUTLAK REPOSITORY

1. Pastikan branch aktif adalah improvement/target-audit-9-5. Jika tool bekerja di branch berbeda, hentikan perubahan file dan jelaskan cara membuka branch yang benar.
2. Jangan mengubah main, merge, membuat PR, publish, deploy, atau menghapus branch.
3. Sebelum edit, periksa HEAD, status working tree, log terbaru, dan diff. Catat perubahan yang sudah ada. Jangan menimpa pekerjaan lain.
4. Simpan checkpoint commit secara bertahap dengan pesan yang jelas. Jangan melakukan force push.
5. Jangan mengubah file di luar ruang lingkup tanpa alasan tertulis. Pertahankan file audit dan plan sebagai sumber keputusan.
6. Bila branch berubah sejak commit 5080661, audit diff terlebih dahulu. Pertahankan perbaikan terbaru; baseline hanya referensi audit, bukan izin untuk mereset branch.
7. Setelah setiap workstream, jalankan pemeriksaan yang relevan dan catat hasilnya di IMPLEMENTATION_LOG.md.

## 3. HIERARKI SUMBER KEBENARAN

Gunakan urutan berikut:
1. Buku Pedoman Penyusunan Tugas Akhir FEB UKRIDA 2023 untuk format resmi.
2. Dataset dan JSON output kanonis yang telah tersedia di repository untuk angka statistik.
3. TeX master sebagai sumber naskah utama, setelah memastikan file mana yang benar-benar dipakai dalam build.
4. Markdown naskah, BibTeX, DOCX, laporan Bab IV, lampiran, scorecard, QA report, dan PDF untuk sinkronisasi.
5. Laporan re-audit dan implementation plan sebagai arahan masalah dan urutan kerja.

Jangan menganggap file PDF yang sudah ada berasal dari TeX master. Verifikasi provenance PDF dan build chain.

## 4. PROTEKSI INTEGRITAS PENELITIAN

Dilarang:
- Mengedit respons mentah, menghapus responden, mengubah coding, memindahkan kasus antar-sampel, atau mengganti angka hanya agar hipotesis menjadi signifikan.
- Mengarang CVI, cognitive interview, expert review, consent, ethics clearance, pilot approval, persetujuan pembimbing, tanggal prosedur, surat, tanda tangan, NIDN, nama penguji, ataupun bukti akses sumber.
- Mengklaim CFA, AVE, Fornell–Larcker, convergent/discriminant validity, power a priori, atau validasi isi formal yang tidak pernah dilakukan.
- Menyatakan RESET sudah terselesaikan karena memakai HC3, WLS, atau penambahan suku kuadratik.
- Memasukkan data responden, raw spreadsheet, PII, nomor identitas, atau jawaban individual ke Git.
- Mengubah hipotesis atau metode secara post hoc demi hasil yang terlihat lebih baik.

Jika bukti tidak ada, tulis NOT AVAILABLE, NOT PERFORMED, PENDING SUPERVISOR APPROVAL, atau NEEDS PROGRAM/ETHICS CONFIRMATION dan jelaskan konsekuensinya. Lanjutkan pekerjaan lain yang tidak bergantung pada keputusan itu.

## 5. FASE 0 — PREFLIGHT DAN BASELINE

Lakukan terlebih dahulu:
- Verifikasi repository, branch, HEAD SHA, working tree, dan commit history.
- Temukan TeX master, Markdown utama, DOCX jika ada, references.bib, pedoman, JSON kanonis, LAPORAN_BAB4.md, manifest provenance, scorecard, QA report, dan PDF.
- Catat nama file sumber analisis dan jalur build PDF.
- Periksa apakah raw_input_committed tetap false; jangan mencoba menambahkan data mentah ke Git.
- Periksa toolchain: XeLaTeX, latexmk, BibTeX/Biber, font Times New Roman yang tersedia, dan konverter lain yang relevan.
- Buat file IMPLEMENTATION_LOG.md berisi commit awal, branch, inventaris file, toolchain, dan daftar human gates.

Output fase ini: PREFLIGHT_REPORT.md atau bagian Preflight dalam IMPLEMENTATION_LOG.md. Jangan melakukan edit substantif sebelum baseline dipetakan.

## 6. FASE 1 — P0: FORMALITAS PEDOMAN

Jalankan WS-01 dan WS-02 di implementation plan.

- Cocokkan struktur halaman awal/akhir satu per satu dengan pedoman.
- Lengkapi halaman judul terpisah, pernyataan izin publikasi, daftar persamaan bila diperlukan, dan biodata penulis.
- Data identitas yang belum diketahui harus tetap placeholder; jangan mengarang.
- Benahi cover sesuai pedoman: logo 5×5 cm dan teks cover emas; isi naskah tetap hitam.
- Benahi nomor halaman frontmatter menjadi angka Romawi di tengah bawah.
- Atur lembar pengesahan sesuai format resmi. Nama, NIDN, peran, tanggal dan tanda tangan tetap placeholder sampai ada data resmi.
- Pastikan margin, Times New Roman 12, spasi 1,5, indentasi paragraf, heading, caption, tabel, dan daftar pustaka cocok dengan pedoman.
- Jika pedoman tidak menjelaskan detail tertentu, jangan mengarang aturan kampus; tulis keputusan dan minta konfirmasi.

Acceptance: checklist pedoman menyebut lokasi halaman/section aktual; hasil PDF menunjukkan format yang benar.

## 7. FASE 2 — P1: KOREKSI AKADEMIK DAN METODOLOGI

Jalankan WS-03 sampai WS-10, dengan ketentuan:

### A. Abstrak dan validitas
Ganti klaim “seluruh 27 item valid dan reliabel” dengan bahasa yang hanya mengacu pada uji item-total yang benar-benar dilakukan dan konsistensi internal. Nyatakan secara eksplisit bahwa hal tersebut bukan konfirmasi CFA, convergent validity, atau discriminant validity.

### B. Sampel dan power
Periksa ulang penjelasan Green (1991). Rumus 50+8k dan 104+k adalah rule-of-thumb, bukan power analysis lengkap. Jangan mengeklaim rumus tersebut membuktikan power ≥.80, alpha .05, dan f²=.15. Laporkan perhitungan a priori hanya jika memang tersedia dan dapat direproduksi. Post-hoc power bukan pengganti desain power a priori.

### C. Asal instrumen dan item
- Tegaskan X2_5 merupakan butir yang disusun peneliti dengan landasan konseptual yang dirujuk.
- Bedakan adaptasi skala tervalidasi dengan adaptasi konseptual.
- Pertahankan pemisahan fungsi Gao et al. (collection-goal adoption/tipping point) dan Barasz et al. (pseudo-set framing).
- X3 harus tetap dijelaskan sebagai instrumen yang dikembangkan peneliti tanpa CVI/cognitive interview, kecuali bukti baru yang autentik ditemukan.

### D. Struktur faktor dan overlap
- Laporkan KMO/Bartlett, PCA, Parallel Analysis, PAF Promax lima faktor, dan solusi empat faktor secara konsisten.
- Nyatakan bahwa Parallel Analysis menyarankan empat faktor dan PAF empat faktor memperlihatkan Y dan X1 berada pada faktor pertama yang sama.
- Ini masalah pemisahan konstruk yang belum terselesaikan; jangan menyebut keduanya identik atau validitas diskriminan terbukti.
- Tambahkan matriks 4 faktor item-level dari JSON ke lampiran atau ringkasan item-level yang bisa diaudit.

### E. Diagnostic regression
- Pertahankan hasil Ramsey RESET yang signifikan.
- Tulis HC3/WLS sebagai teknik robustness/inferensi yang sesuai, bukan penyembuh functional-form misspecification.
- Hapus kata “memastikan” bahwa blok kuadratik membuktikan tidak ada kelengkungan tersembunyi. Jelaskan bahwa hanya suku kuadratik terpilih yang diuji.
- p>.05 bukan konfirmasi asumsi. Gunakan bahasa “tidak ditemukan bukti statistik yang cukup untuk menolak ...”.
- Pertahankan batas klaim cross-sectional: asosiasi, bukan sebab-akibat.

### F. Sampel dan human approval
Siapkan decision memo tentang N=333 vs N=303, pooling pilot N=30, 30 ketidaksesuaian S4–P4, dan 108 ambiguitas cakupan. Sajikan konsekuensi statistik yang sudah tersedia. Jangan memilih berdasarkan signifikansi. Tandai keputusan sebagai pending sampai ada persetujuan tertulis pembimbing.

### G. Kontribusi dan generalisasi
Jangan mengklaim spending, ROI, profit, atau kesehatan keuangan bila tidak diukur. Batasi kontribusi Manajemen Keuangan pada hasil yang benar-benar didukung konstruk. Klaim lokal tentang LGS/Gym Battle harus bersumber dari referensi lokal bertanggal atau diturunkan menjadi konteks terbatas.

Acceptance fase 2: semua perubahan tercermin konsisten pada abstrak, Bab II/III/IV/V, tabel operasional, kesimpulan, dan lampiran.

## 8. FASE 3 — P2: VALIDASI ANGKA, LAPORAN, DAN PROVENANCE

Jalankan WS-11 sampai WS-14.

1. Bangun validator deterministik yang membandingkan angka penting dalam TeX/Markdown dengan JSON kanonis. Terapkan aturan pembulatan yang eksplisit dan simpan hasil pass/fail.
2. Jangan pernah mengedit JSON kanonis agar cocok dengan naskah. Jika menemukan perbedaan, tentukan sumber kebenaran, telusuri pipeline, lalu jelaskan koreksi.
3. Perbarui LAPORAN_BAB4.md dengan PAF/Promax, Parallel Analysis, Cook’s D, RESET/Wald HC3, blok kuadratik, dan sensitivitas N=303.
4. Lengkapi Lampiran 3 dengan solusi empat faktor item-level yang diambil dari JSON.
5. Perkuat provenance: hash SHA-256, versi script, environment, seed, waktu, input/output, dan langkah reproduksi. Tetap privasi-kan data mentah.
6. Catat bagian yang tidak dapat direproduksi tanpa akses file sumber privat.

Acceptance fase 3: validator berhasil berjalan, output dapat dibaca, angka cocok dengan JSON, provenance jujur.

## 9. FASE 4 — P3: REFERENSI DAN KONSISTENSI

Jalankan WS-15 dan WS-16.

- Periksa pedoman apakah gaya sitasi final harus APA 7 atau author-date khusus kampus.
- Audit semua 56 referensi satu per satu: metadata penulis/tahun/judul/jurnal/volume/issue/halaman/DOI/URL dan apakah sumber benar-benar mendukung klaim.
- Jangan menyatakan referensi sudah diverifikasi ketika DOI atau penerbit tidak dapat diakses. Catat status unavailable/retry/manual check.
- Tentukan satu gaya bibliografi final dan samakan TeX/BibTeX/Markdown/DOCX/PDF.
- Review semua kalimat abstrak, pembahasan, implikasi, keterbatasan, dan kesimpulan. Hindari causal language dan overclaim.
- Jelaskan ΔR² dihitung dari presisi penuh sebelum pembulatan bila selisih nilai tampak berbeda dari angka tampilan.

Acceptance fase 4: citation/reference audit log lengkap; gaya final konsisten; tidak ada klaim tak didukung yang tersisa.

## 10. FASE 5 — BUILD, VISUAL QA, DAN FINAL REVIEW

- Build PDF dari TeX master pada commit yang sedang dikerjakan menggunakan toolchain yang sesuai, idealnya XeLaTeX + BibTeX/Biber sesuai konfigurasi.
- Jangan menyatakan build sukses apabila hanya mengandalkan PDF lama atau ekspor DOCX.
- Jika toolchain tidak tersedia, laporkan blocker yang dapat direproduksi dan berikan instruksi build untuk mesin dengan TeX Live.
- Periksa PDF: cover, halaman judul, pengesahan, pagination Romawi/Arab, daftar isi/tabel/gambar/persamaan, tabel lebar, caption, margin, orphan/widow, font embedding, daftar pustaka, lampiran, biodata.
- Bandingkan halaman penting dengan pedoman; jangan hanya mengandalkan source inspection.
- Jalankan validator angka, lint/compile check, dan pencarian istilah overclaim setelah seluruh edit.
- Buat final QA report dengan status PASS / FAIL / BLOCKED dan bukti.

## 11. HUMAN GATES — WAJIB TETAP TERBUKA TANPA BUKTI

- HG-01: persetujuan tertulis pooling pilot N=30.
- HG-02: keputusan pembimbing untuk N=333 vs N=303 dan 30 S4–P4.
- HG-03: konfirmasi Prodi/komite etik atas partisipasi usia 17 tahun.
- HG-04: NIDN, nama penguji, komposisi penguji, tanggal, tanda tangan resmi.
- HG-05: akses privat untuk data mentah bagi pembimbing/auditor.
- HG-06: verifikasi metadata/akses dua DOI Springer yang pernah HTTP 503.

Jangan menutup human gate dengan pernyataan buatan AI. Simpan link/scan/catatan keputusan autentik jika tersedia.

## 12. DEFINITION OF DONE

Pekerjaan baru boleh dinyatakan selesai jika:
- Semua WS-01 sampai WS-16 memiliki status, perubahan, bukti, dan acceptance check.
- Semua human gates tercatat dengan status yang benar.
- Tidak ada data mentah/PII di Git.
- Angka tabel/narasi yang diperiksa cocok dengan JSON dan skrip validator.
- Referensi dan sitasi telah diaudit dengan log.
- Dokumen utama sinkron satu sama lain.
- Build dan inspeksi PDF lolos, atau blocker toolchain dinyatakan jelas tanpa klaim palsu.
- Tidak ada masalah P0/P1 yang dapat diperbaiki agen dibiarkan tanpa alasan.
- Tersedia IMPLEMENTATION_LOG.md, FINAL_QA_REPORT.md, decision memo, dan commit SHA final.

Jangan menulis “skor 9,5 tercapai” sebagai klaim Anda. Setelah semua perubahan dan bukti selesai, minta audit independen ulang untuk menentukan skor baru.

## 13. FORMAT LAPORAN AKHIR KEPADA USER

Berikan:
1. Ringkasan perbaikan yang benar-benar dilakukan.
2. Daftar file berubah dan alasan tiap perubahan.
3. Test/validator/build yang dijalankan dan hasilnya.
4. Link PDF final jika berhasil dibuat.
5. Human gates yang masih pending.
6. Keterbatasan yang belum dapat diselesaikan.
7. Branch dan commit SHA.
8. Risiko residu akademik/statistik yang perlu dibawa kepada pembimbing.

Mulai dari FASE 0. Jangan langsung menulis ulang seluruh skripsi sekaligus. Kerjakan per workstream, verifikasi, checkpoint, lalu lanjutkan.
