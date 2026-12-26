# IMPLEMENTATION PLAN PERBAIKAN PASCA RE-AUDIT
## Skripsi D48 — Target: perbaikan terukur, layak bimbingan akhir, dan siap diverifikasi

**Repository:** arthurfreelanceinquiries-alt/SKRIPSI-arthur  
**Branch target:** improvement/target-audit-9-5  
**Baseline audit:** 5080661  
**Dokumen dasar:** AUDIT/LAPORAN_REAUDIT_AKADEMIK_D48_5080661.md

---

## 1. Tujuan dan Definition of Done

Target kerja bukan memaksa skor menjadi 9,5, melainkan menutup kekurangan yang bisa diperbaiki dan menyediakan bukti untuk yang membutuhkan keputusan manusia. Pekerjaan selesai jika:

1. Semua koreksi P0/P1 yang dapat dilakukan agen sudah masuk ke sumber naskah utama.
2. Angka tabel dan narasi yang diubah cocok dengan JSON kanonis; tidak ada angka direkayasa atau dibulatkan ulang secara tidak konsisten.
3. TeX, Markdown, DOCX (jika menjadi keluaran resmi), daftar pustaka, lampiran, dan PDF saling sinkron.
4. Klaim validitas, power, diagnostik, kausalitas, dan kontribusi tidak lebih kuat daripada desain serta analisis yang benar-benar dilakukan.
5. Semua keputusan pembimbing/Prodi yang belum ada tetap ditandai OPEN / NEEDS HUMAN APPROVAL.
6. Build dan QA PDF dilakukan dari commit yang sama, atau kegagalan toolchain dinyatakan secara eksplisit.
7. Tersedia audit trail: daftar file diubah, hasil pemeriksaan, keputusan yang menunggu, dan hash sumber yang dipakai.

## 2. Aturan kerja dan perlindungan integritas

- Kerjakan di branch improvement/target-audit-9-5. Jangan pindah ke main, merge, deploy, atau membuat PR kecuali diminta secara terpisah.
- Sebelum menyunting, periksa branch, HEAD, working tree, dan perubahan terbaru. Jangan mengasumsikan HEAD masih 5080661; itu adalah baseline audit.
- Baca sumber primer repo dan pedoman 2023. Laporan audit adalah arahan, bukan pengganti pemeriksaan file aktual.
- Jangan mengubah data mentah, menghapus respons, mengganti coding, memindahkan kasus, atau mengubah metode hanya agar hasil tampak lebih baik.
- Jangan menciptakan CVI, cognitive interview, pilot approval, consent, ethics clearance, supervisor sign-off, nama/NIDN/tanda tangan, DOI access, atau prosedur yang tidak pernah dilakukan.
- Jangan mengklaim CFA, convergent/discriminant validity, AVE/Fornell–Larcker, power a priori, atau model bebas misspecification bila buktinya tidak ada.
- Tidak boleh memasukkan data responden atau PII ke Git. Gunakan agregat dan checksum/provenance nonidentifying.
- Pertahankan snapshot data dan output JSON asli sebagai sumber kanonis kecuali ada kesalahan yang dapat dibuktikan. Setiap koreksi angka harus disertai provenance dan rerun yang terdokumentasi.
- Jika informasi kurang, tulis TODO / NEEDS SUPERVISOR DECISION; jangan mengarang dan jangan menghentikan seluruh pekerjaan yang tidak bergantung pada keputusan itu.

## 3. Workstreams

### P0 — Formalitas pedoman

**WS-01 — Lengkapi frontmatter dan backmatter wajib**
- Periksa pedoman FEB UKRIDA 2023 terhadap struktur halaman awal dan akhir.
- Tambahkan halaman judul terpisah, pernyataan izin publikasi, daftar persamaan bila sesuai, dan biodata penulis menggunakan placeholder yang jelas untuk data yang belum tersedia.
- Jangan mengarang identitas atau persetujuan.
- Acceptance: checklist pedoman dipetakan ke halaman/anchor aktual; tidak ada halaman wajib yang tertinggal tanpa alasan tertulis.

**WS-02 — Benahi cover, pagination, dan pengesahan**
- Sesuaikan logo cover menjadi ukuran sesuai pedoman (5×5 cm) dan teks cover emas; body text tetap hitam.
- Ubah nomor halaman frontmatter menjadi angka Romawi di tengah bawah sesuai pedoman.
- Sesuaikan susunan jabatan penguji dengan pedoman: Ketua Penguji, Penguji 1 (mantan pembimbing), Penguji 2; gunakan placeholder sampai penetapan resmi.
- Pertahankan margin 4 cm kiri dan 3 cm sisi lain, Times New Roman 12, spasi 1,5, indent 1,25 cm bila itu yang diwajibkan pedoman.
- Acceptance: source style terverifikasi dan hasil PDF diperiksa visual; halaman tanda tangan tidak diisi tanpa data resmi.

### P1 — Koreksi akademik/metodologis

**WS-03 — Batasi klaim validitas abstrak**
- Ganti “semua 27 item valid dan reliabel” dengan pernyataan terbatas pada kriteria item-total yang betul-betul dilakukan dan konsistensi internal konstruk.
- Tegaskan bahwa ini bukan bukti CFA, convergent validity, atau discriminant validity.
- Acceptance: abstrak ID/EN, Bab III/IV/V, dan kesimpulan memakai istilah konsisten.

**WS-04 — Perbaiki justifikasi ukuran sampel dan power**
- Pisahkan rumus rule-of-thumb Green (50+8k; 104+k) dari power analysis.
- Jangan menyatakan power ≥.80, alpha .05, atau f²=.15 telah dibuktikan oleh rumus Green jika tidak ada perhitungan a priori yang sah.
- Tempatkan post-hoc power hanya sebagai informasi tambahan bila dipertahankan, bukan pembenaran utama desain.
- Acceptance: setiap klaim power menyebut metode, effect size, alpha, jumlah prediktor/parameter, dan asumsi yang benar-benar digunakan; jika tidak ada, klaim dihapus/diturunkan.

**WS-05 — Perjelas asal dan status item X2/Y/X1**
- Bedakan skala yang benar-benar diadaptasi dari konstruk yang hanya diadaptasi secara konseptual.
- Nyatakan X2_5 sebagai item yang disusun peneliti dengan landasan konseptual yang disebut.
- Pastikan Gao et al. tidak dipakai untuk klaim monoton tentang dorongan membeli ketika koleksi hampir selesai; pertahankan pembedaan Gao/Barasz.
- Acceptance: tabel operasional variabel, narasi Bab II/III, dan lampiran pemetaan item konsisten.

**WS-06 — Laporkan overlap Y–X1–M tanpa klaim diskriminan**
- Sinkronkan narasi KMO/Bartlett, PCA, Parallel Analysis, PAF Promax 5 faktor, dan solusi 4 faktor.
- Jelaskan bahwa Parallel Analysis menyarankan 4 faktor dan pada PAF 4 faktor Y serta X1 bertemu pada faktor pertama.
- Jangan menyatakan konstruk identik; jangan juga mengklaim pemisahan konstruk terbukti.
- Acceptance: pembahasan, keterbatasan, abstrak (bila disebut), dan lampiran menampilkan batas bukti yang sama.

**WS-07 — Tegaskan validitas isi X3**
- Laporkan X3 sebagai instrumen yang dikembangkan peneliti; lima item, sumber konseptual, konsultasi WhatsApp 17 Nov 2026, serta tidak adanya CVI/cognitive interview.
- Jangan mengubah konsultasi menjadi klaim validasi formal.
- Jika pembimbing meminta validasi lanjutan, lakukan prosedur baru secara prospektif dan laporkan tanggal/prosedurnya; jangan mengklaim dilakukan sebelum survei.
- Acceptance: seluruh penyebutan X3 akurat dan alpha disebut hanya sebagai konsistensi internal.

**WS-08 — Haluskan interpretasi diagnostik**
- RESET signifikan tetap ditampilkan sebagai indikasi potensi misspecification.
- Ubah klaim “memastikan tidak ada kelengkungan tersembunyi” menjadi pemeriksaan sensitivitas atas suku kuadratik terpilih.
- p>.05 ditulis sebagai tidak cukup bukti untuk menolak hipotesis nol, bukan bukti bahwa asumsi pasti terpenuhi.
- HC3/WLS diposisikan sebagai perlakuan inferensi/robustness tertentu, bukan obat untuk salah spesifikasi.
- Acceptance: seluruh bahasa uji normalitas, heteroskedastisitas, RESET, kuadratik, HC3 dan WLS lolos grep/semantic review.

**WS-09 — Tutup keputusan sampel dengan gerbang pembimbing**
- Buat decision memo satu halaman mengenai N=333 utama, N=303 sensitivitas, 30 kasus S4–P4, dan 108 ambiguitas cakupan.
- Sajikan konsekuensi masing-masing pilihan dari output yang telah ada; jangan memilih sampel berdasarkan p-value.
- Buat status PENDING SUPERVISOR APPROVAL untuk pooling pilot dan pemilihan sampel sampai ada bukti tertulis.
- Acceptance: keputusan final ditautkan ke bukti persetujuan; sebelum itu, narasi mengungkapkan bahwa keputusan belum dikonfirmasi.

**WS-10 — Batasi klaim kontribusi keuangan dan klaim lokal**
- Jangan menyebut pengeluaran, return, profitabilitas, atau kesehatan keuangan jika tidak diukur.
- Framing kontribusi keuangan harus sebatas relevansi perilaku konsumsi/pengumpulan bagi keputusan manajerial yang bisa ditopang konstruk.
- Klaim LGS, Gym Battle, komunitas, dan dinamika lokal harus memakai sumber primer/bertanggal atau dibatasi.
- Acceptance: setiap klaim lokal punya sumber; setiap klaim finance cocok dengan operasionalisasi variabel.

### P2 — Sinkronisasi statistik dan artefak

**WS-11 — Bangun validator tabel dari JSON**
- Identifikasi JSON kanonis dan semua tabel/angka dalam TeX serta Markdown.
- Buat skrip validator yang membandingkan nilai utama dari JSON ke tabel target setelah aturan pembulatan eksplisit.
- Jangan mengubah JSON hanya agar cocok dengan naskah.
- Acceptance: skrip berjalan deterministik, output memuat pass/fail per nilai, dan tidak menyimpan data mentah/PII.

**WS-12 — Perbarui LAPORAN_BAB4.md**
- Sinkronkan dengan analisis terbaru: PAF/Promax, Parallel Analysis, Cook’s D, RESET dan Wald HC3, hasil kuadratik, sensitivitas N=303, serta ringkasan diagnostik yang sudah ada di JSON.
- Jika file memang hanya dimaksudkan sebagai dokumen parsial/historis, ubah judul dan metadata agar jelas.
- Acceptance: tidak ada klaim “laporan lengkap” jika bagian penting tidak tersedia; semua angka cocok dengan JSON.

**WS-13 — Lengkapi Lampiran 3 empat faktor**
- Tambahkan matriks PAF 4 faktor item-level dari JSON atau tabel ringkas yang memungkinkan pembaca mengevaluasi loading/cross-loading.
- Jaga format terbaca; jelaskan rotasi dan metode ekstraksi yang benar-benar digunakan.
- Acceptance: setiap angka pada lampiran dapat ditelusuri ke JSON dan solusi faktor yang tepat.

**WS-14 — Perkuat provenance**
- Pertahankan raw_input_committed=false bila data mentah tetap privat.
- Catat nama file sumber secara aman, SHA-256, ukuran, versi analisis, script, environment, seed, dan waktu eksekusi.
- Tulis instruksi reproduksi bagi pembimbing dengan mekanisme akses privat; jangan commit data responden.
- Acceptance: manifest menjelaskan apa yang dapat dan tidak dapat direproduksi dari Git snapshot.

### P3 — Referensi dan konsistensi naskah

**WS-15 — Tetapkan satu gaya sitasi**
- Verifikasi apakah format resmi yang diminta prodi adalah APA 7 atau author-date style khusus pedoman.
- Audit semua 56 referensi: metadata, DOI/URL, tahun, penulis, kecocokan sitasi dengan isi sumber.
- Samakan TeX, BibTeX, Markdown, DOCX, dan PDF. Jangan mengklaim verifikasi jika endpoint tidak dapat diakses; catat statusnya.
- Acceptance: satu gaya final terdokumentasi dan semua jalur menghasilkan format konsisten.

**WS-16 — Final wording review**
- Review abstrak Indonesia/Inggris, rumusan masalah, hipotesis, hasil, pembahasan, keterbatasan, implikasi, dan kesimpulan.
- Pastikan tidak ada bahasa kausal, validitas diskriminan, power, atau generalisasi yang melampaui bukti.
- Pastikan ΔR² disebut berasal dari presisi penuh sebelum pembulatan bila tampak berbeda dari angka tampilan.
- Acceptance: checklist pencarian istilah overclaim selesai dan seluruh perubahan disertai alasan.

## 4. Human gates (tidak dapat ditutup oleh agen)

| Gate | Kebutuhan bukti | Status awal |
|---|---|---|
| HG-01 | Persetujuan tertulis pooling pilot N=30 | OPEN |
| HG-02 | Keputusan pembimbing N=333 vs N=303 dan 30 S4–P4 | OPEN |
| HG-03 | Konfirmasi Prodi/komite etik untuk responden usia 17 | OPEN |
| HG-04 | NIDN, nama, komposisi penguji, tanggal, tanda tangan resmi | OPEN |
| HG-05 | Akses privat data mentah bagi pembimbing/auditor | OPEN |
| HG-06 | Bukti akses/metadata untuk dua DOI Springer | OPEN |

Jangan menutup gate tanpa artefak bukti nyata. Jika pembimbing memutuskan tidak memerlukan suatu prosedur, simpan keputusan tersebut sebagai catatan resmi dan sesuaikan penjelasan naskah.

## 5. Urutan eksekusi yang disarankan

1. **Preflight:** verifikasi branch/HEAD/working tree, baca semua sumber, inventarisasi file output dan toolchain.
2. **P0:** WS-01 dan WS-02 karena menyangkut struktur formal.
3. **P1:** WS-03 sampai WS-10. Kerjakan wording yang tidak membutuhkan keputusan pembimbing; tandai keputusan yang menunggu.
4. **P2:** WS-11 sampai WS-14; jadikan JSON sumber angka, sinkronkan artefak dan provenance.
5. **P3:** WS-15 dan WS-16; lakukan audit referensi dan konsistensi final.
6. **QA:** build TeX, inspeksi PDF halaman demi halaman untuk halaman formal/tabel/figure/overflow, rerun validator, dan buat laporan.
7. **Handoff:** ringkas file yang berubah, keputusan terbuka, hasil test/build, dan commit SHA.

Urutan dapat disesuaikan bila dependensi teknis mengharuskan, tetapi perubahan harus dicatat.

## 6. Checklist penerimaan akhir

- [ ] Branch benar; tidak ada perubahan tak terkait yang tertimpa.
- [ ] Semua halaman wajib sesuai pedoman; placeholder administratif jelas.
- [ ] Margin, font, spasi, indent, cover, dan pagination sudah dicek pada PDF.
- [ ] Abstrak tidak mengklaim semua item “valid” tanpa kualifikasi.
- [ ] Green rule-of-thumb tidak disamakan dengan power analysis.
- [ ] Overlap Y/X1/M dan X3 disclosure ditulis proporsional dengan bukti.
- [ ] RESET tetap dilaporkan dan tidak dinyatakan terselesaikan oleh HC3/WLS/kuadratik.
- [ ] N=333/N=303 dan pooling pilot tetap menunggu otorisasi tertulis bila belum ada.
- [ ] Angka tabel diverifikasi terhadap JSON kanonis.
- [ ] LAPORAN_BAB4.md dan Lampiran 3 konsisten dengan analisis terkini.
- [ ] Daftar pustaka dan sitasi konsisten dengan satu gaya.
- [ ] Tidak ada data mentah/PII di Git.
- [ ] Build PDF berasal dari sumber yang sama dan lolos inspeksi.
- [ ] Human gates, tool limitations, dan residual risks dilaporkan jujur.

## 7. Deliverables yang harus dihasilkan Antigravity

1. TeX/Markdown dan file pendukung yang telah direvisi.
2. Skrip validator JSON ↔ tabel beserta output QA.
3. Lampiran pengukuran empat faktor dan LAPORAN_BAB4.md yang sinkron.
4. Decision memo untuk dosen tentang N=333/N=303, pooling pilot, dan S4–P4.
5. Checklist pedoman serta human-gate tracker.
6. Build PDF final jika toolchain memungkinkan; jika tidak, laporan blocker yang bisa direproduksi.
7. IMPLEMENTATION_LOG.md berisi commit awal/akhir, file berubah, tindakan, test, hasil build, dan hal yang menunggu keputusan.

**Batas akhir:** tidak ada klaim “target 9,5 tercapai” sampai audit independen baru memeriksa bukti final. Angka target adalah sasaran kualitas, bukan hasil yang boleh ditulis sebelumnya.
