# PRD — Peningkatan Mutu Skripsi ke Target Audit 9,5/10

- **Repository:** `SKRIPSI-arthur`
- **Baseline:** `main` commit `6f4ceac6bbf6582f9a3532a757ecf0029fbbbdc3`
- **Branch kerja:** `improvement/target-audit-9-5`
- **Status:** Draft spesifikasi; bukan klaim bahwa skor 9,5 telah tercapai.
- **Pemilik keputusan akademik:** Penulis bersama dosen pembimbing/penguji.

## 1. Tujuan produk

Meningkatkan kualitas akademik, metodologis, empiris, argumentatif, etis, dan kepatuhan format naskah sehingga audit independen berikutnya dapat menilai skripsi pada target **9,5/10**. Angka tersebut adalah target mutu internal, bukan prediksi atau jaminan nilai dosen.

Keberhasilan bukan ditentukan oleh semua hipotesis signifikan, melainkan oleh transparansi data, kecocokan metode dengan pertanyaan penelitian, validitas klaim, keterlacakan sumber, dan kemampuan mempertahankan keputusan penelitian.

## 2. Prinsip non-negotiable

1. **No fabricated evidence:** dilarang mengarang persetujuan etik, proses validasi, sumber, hasil statistik, atau karakteristik responden.
2. **Raw data immutable:** data mentah, instrumen asli, dan output analisis awal disimpan tanpa ditimpa; setiap cleaning/recode harus punya skrip, log, dan alasan.
3. **No significance chasing:** jangan mengubah spesifikasi semata-mata untuk memperoleh p-value signifikan.
4. **Reproducibility:** setiap angka tabel, abstrak, dan pembahasan harus dapat ditelusuri ke satu sumber analisis kanonis.
5. **Decision traceability:** keputusan yang memengaruhi populasi, sampel, konstruk, atau hipotesis dicatat dan disetujui penulis/pembimbing.
6. **Version parity:** TeX, DOCX, PDF, Markdown, tabel, daftar pustaka, dan dashboard proyek harus konsisten.
7. **Academic honesty:** keterbatasan yang tidak dapat diperbaiki secara retrospektif dinyatakan eksplisit.

## 3. Baseline audit

Audit awal memberi indikasi **6,5/10**. Isu utama:
- 30 respons memiliki konflik jawaban S4–P4; sampel utama N=333 dan analisis sensitivitas N=303.
- Uji Ramsey RESET signifikan pada beberapa spesifikasi; robust SE/WLS tidak otomatis menyelesaikan salah spesifikasi bentuk fungsi.
- Prosedur validitas konstruk dan common-method assessment di Bab III belum sejelas analisis yang dilaporkan di Bab IV/lampiran.
- X3 adalah skala yang dikembangkan sendiri dan tidak memiliki bukti CVI/cognitive interview formal.
- Ada potensi tumpang tindih semantik antara impulsive buying (Y) dan self-control (M).
- Prosedur etik bagi responden berusia 17 tahun harus dikonfirmasi sesuai ketentuan institusi.
- Sejumlah klaim latar lokal TCG perlu sumber primer.
- Perlu perapian kelengkapan dan konsistensi pedoman UKRIDA.

Angka baseline harus diverifikasi ulang terhadap file analisis terbaru sebelum revisi substantif.

## 4. Ruang lingkup

### In scope
- Audit data, cleaning log, dan keputusan sampel.
- Replikasi statistik dari data/skrip kanonis.
- Pemeriksaan asumsi, spesifikasi model, robust inference, dan analisis sensitivitas.
- Penguatan Bab III terkait prosedur pengukuran dan analisis.
- Penajaman validitas konstruk, batas interpretasi X3, dan diskriminasi Y–M.
- Revisi Bab I, II, IV, V untuk konsistensi teori–metode–hasil–kesimpulan.
- Pemeriksaan sumber primer dan bibliografi.
- Kepatuhan format pedoman UKRIDA.
- Paket persiapan sidang dan audit akhir independen.

### Out of scope / dilarang
- Menghapus responden hanya untuk memperbaiki signifikansi.
- Mengubah jawaban responden atau merekayasa data.
- Menambahkan validasi instrumen yang tidak pernah dilakukan.
- Mengklaim hubungan kausal dari survei cross-sectional.
- Mengklaim kartu koleksi sebagai investasi efektif berdasarkan outcome impulsive buying.
- Mengubah hipotesis atau arah teori secara post-hoc tanpa justifikasi dan pelaporan transparan.

## 5. Workstreams dan acceptance criteria

### WS-01 — Data integrity dan keputusan sampel (P0)
**Deliverables:** data dictionary, flow responden, rulebook inklusi-eksklusi, cleaning log, tabel perbandingan N=333 vs N=303.

**Acceptance:**
- Jumlah raw, excluded, retained, dan alasan eksklusi dapat direkonsiliasi 100%.
- Konflik S4–P4 ditampilkan sebagai kategori eksplisit; tidak ada asumsi hadiah/produk gratis tanpa bukti.
- Keputusan sampel utama dibuat berdasarkan definisi operasional, aturan yang konsisten, dan/atau arahan pembimbing.
- Semua model utama direplikasi untuk sampel terpilih dan sensitivitas.
- Seluruh perubahan sampel tercermin pada abstrak, tabel, pembahasan, kesimpulan, dan lampiran.

**Decision gate:** jangan memilih N=303 atau N=333 secara otomatis. Minta konfirmasi pembimbing dan dokumentasikan alasan. Jika tidak ada dasar kuat untuk memilih salah satu, sajikan analisis utama dan sensitivitas dengan label yang jujur.

### WS-02 — Etika penelitian (P0)
**Deliverables:** ethics disclosure, bukti/konfirmasi prosedur institusi, revisi bagian metode.

**Acceptance:**
- Status persetujuan etik/izin institusi diverifikasi, bukan diasumsikan.
- Perlakuan terhadap responden usia 17 tahun dikonfirmasi kepada pembimbing/otoritas etik UKRIDA, termasuk apakah assent dan izin wali diperlukan untuk penelitian ini.
- Naskah menyebut prosedur yang benar-benar dilakukan, tanggal/otoritas jika tersedia, dan keterbatasan jika tidak ada review formal.
- Tidak ada klaim “telah disetujui etik” tanpa bukti.

**Decision gate:** tunggu jawaban penulis/pembimbing terkait status etik aktual.

### WS-03 — Model specification dan robustness (P0)
**Deliverables:** reproducible analysis script, residual diagnostics, specification memo, model comparison appendix.

**Acceptance:**
- Semua angka MRA, simple slopes, HC3, WLS, RESET, dan sensitivitas dapat direproduksi dari data analisis.
- RESET signifikan dibahas sebagai indikasi kemungkinan salah spesifikasi; tidak diklaim terselesaikan oleh HC3 atau WLS.
- Pemeriksaan visual residual-vs-fitted, partial/residual plots, influential observations, leverage/Cook's distance, dan pola non-linear dilakukan.
- Alternatif bentuk fungsi hanya diuji jika masuk akal secara teori; jumlah uji dan alasan pelaporan transparan.
- Pelaporan mencakup koefisien, CI, ukuran efek, p-value, dan batas interpretasi.
- Tidak ada pemilihan model berdasarkan p-value saja.
- MRA cross-sectional dinyatakan sebagai asosiasi moderasi, bukan kausalitas.

### WS-04 — Measurement model dan instrumen (P1)
**Deliverables:** tabel pemetaan konstruk–dimensi–indikator–sumber, protokol validitas, evaluasi item, revisi batas klaim.

**Acceptance:**
- Bab III memuat prosedur yang benar-benar dilakukan untuk reliabilitas, validitas konvergen/diskriminan, dan analisis faktor.
- Bedakan PCA dari common-factor EFA; nama metode, ekstraksi, rotasi, kriteria retensi, dan tujuan harus akurat.
- KMO/Bartlett, loading, cross-loading, AVE, Fornell–Larcker, HTMT, dan Harman hanya dilaporkan jika memang dihitung dan dijelaskan keterbatasannya.
- X3 disebut instrumen eksploratif/self-developed; alpha dan loading tidak dipakai sebagai bukti tunggal validitas isi.
- Tidak ada CVI/cognitive interview retrospektif yang direkayasa.
- Overlap semantik Y–M ditelaah per item; hasil diskriminan dan keterbatasan criterion contamination dibahas.
- Jika instrumen sudah terlanjur dikumpulkan, revisi item tidak boleh dilakukan seolah-olah responden menjawab versi baru.

### WS-05 — Teori, novelty, dan kontribusi Manajemen Keuangan (P1)
**Deliverables:** theory-to-hypothesis matrix, literature gap matrix, contribution statement.

**Acceptance:**
- Setiap hipotesis memiliki rantai teori → mekanisme → bukti empiris → arah hipotesis.
- S-O-R diposisikan sebagai kerangka konseptual jika tidak diestimasi sebagai mediasi.
- Kontribusi ke Manajemen Keuangan dijelaskan melalui perilaku konsumen/keuangan, pengendalian anggaran, keputusan pembelian, dan risiko perilaku; tidak melebih-lebihkan outcome.
- Studi TCG, perilaku konsumen, dan behavioral finance dibedakan menurut konteks, variabel, dan outcome.
- Novelty dinyatakan spesifik dan proporsional, bukan klaim “penelitian pertama” tanpa penelusuran sistematis.

### WS-06 — Pembahasan dan implikasi (P1)
**Deliverables:** discussion matrix per hipotesis, revised Chapter IV–V.

**Acceptance:**
- Setiap hasil signifikan maupun tidak signifikan dibandingkan dengan teori dan penelitian terdahulu.
- Hasil H2/H5 yang tidak signifikan tidak dipaksakan menjadi dukungan.
- Interaksi self-control dijelaskan pada nilai moderator yang relevan dengan CI/simple slopes.
- Jika slope X3 pada +1 SD tidak signifikan, naskah tidak menyatakan efek telah sepenuhnya dinetralkan kecuali didukung uji yang tepat.
- Implikasi praktis tidak melampaui populasi, desain, dan variabel yang diukur.
- Limitasi dan agenda riset lanjutan spesifik.

### WS-07 — Sumber dan factual grounding (P1)
**Deliverables:** source register, claim-to-source matrix, bibliography audit.

**Acceptance:**
- Klaim harga, isi booster, distribusi/launch, toko, dan kegiatan komunitas Indonesia memakai sumber primer/otoritatif jika tersedia.
- Sumber sekunder diberi label yang sesuai; contoh harga pasar luar negeri tidak diperlakukan sebagai harga Indonesia.
- DOI, metadata, tahun, penulis, jurnal, indeksasi, dan tautan diverifikasi.
- Tidak ada referensi yang tidak pernah dikutip atau sitasi yang tidak ada di daftar pustaka.
- Klaim indeksasi SINTA/internasional diverifikasi per artikel dan tahun relevan.

### WS-08 — Formal compliance UKRIDA (P1)
**Deliverables:** compliance checklist, synchronized final DOCX/PDF/TeX.

**Acceptance:**
- Semua bagian awal/akhir yang diwajibkan pedoman 2023 diperiksa, termasuk pernyataan publikasi, daftar rumus jika diperlukan, dan CV penulis.
- Posisi nomor halaman Romawi, ukuran logo, margin, font, spasi, indentasi, judul tabel/gambar, daftar pustaka, dan lampiran sesuai pedoman.
- Semua tautan/warna teks daftar pustaka mengikuti pedoman.
- Identitas pejabat akademik, NIDN, dan tanggal dikonfirmasi dari sumber resmi; tidak menebak nama/jabatan.
- PDF final diekspor ulang dari dokumen sumber yang disepakati dan diperiksa visual halaman demi halaman.

### WS-09 — Viva readiness (P2)
**Deliverables:** defense brief, question bank, response evidence map.

**Acceptance:**
- Penulis mampu menjelaskan pemilihan sampel, konflik data, instrumen X3, RESET, HC3/WLS, interaksi, dan batas kausalitas.
- Setiap jawaban kritis ditautkan ke halaman/tabel/output yang relevan.
- Tidak menghafal klaim yang tidak didukung bukti.

## 6. Target scorecard audit internal

| Dimensi | Bobot |
|---|---:|
| Problem formulation, relevance, and contribution | 10% |
| Theory, literature synthesis, and hypotheses | 15% |
| Methodology, ethics, sampling, and measurement | 20% |
| Data integrity, statistics, and reproducibility | 20% |
| Discussion, interpretation, and implications | 15% |
| Academic writing, sources, and citation quality | 10% |
| UKRIDA formal compliance and defense readiness | 10% |
| **Total** | **100%** |

**Target 9,5/10:** weighted score ≥95/100, no unresolved critical issue, all P0 gates passed, no unsupported claim, and all critical findings independently reproducible. Nilai hanya boleh diberikan setelah audit ulang; jangan mengisi skor berdasarkan asumsi.

## 7. Release gates

- **Gate A — Evidence freeze:** data mentah, instrumen, output, pedoman, dan commit baseline terarsip.
- **Gate B — Method sign-off:** sampel dan etika dikonfirmasi; model direplikasi; RESET ditangani secara jujur.
- **Gate C — Manuscript consistency:** Bab I–V, abstrak, tabel, lampiran, dan daftar pustaka konsisten.
- **Gate D — Formal compliance:** DOCX/PDF lolos checklist dan inspeksi visual.
- **Gate E — Independent re-audit:** auditor yang tidak menulis revisi memeriksa ulang seluruh klaim kritis.

## 8. Definition of Done

Pekerjaan selesai hanya jika:
- semua P0/P1 selesai atau secara eksplisit ditandai sebagai keterbatasan yang disetujui pembimbing;
- semua perubahan dapat ditelusuri ke bukti;
- angka di seluruh dokumen identik dengan output analisis kanonis;
- tidak ada manipulasi data atau signifikansi;
- seluruh checklist pedoman UKRIDA terpenuhi;
- PDF final telah diperiksa visual;
- re-audit independen mencapai ambang target 95/100 tanpa critical blocker.

## 9. Open decisions from author

1. Apakah ada persetujuan/izin etik tertulis atau arahan resmi UKRIDA? Jika ada, sebutkan bentuk dan tanggalnya.
2. Apakah responden usia 17 tahun ikut serta, dan apakah prosedur assent/izin wali pernah dilakukan?
3. Apakah pembimbing telah menyetujui N=333 sebagai sampel utama dengan N=303 sebagai sensitivitas, atau sebaliknya?
4. Apakah file data mentah, codebook, instrumen Google Form, dan skrip analisis yang menghasilkan angka final sudah ada di repository?
5. Apakah pembimbing memberikan arahan khusus yang belum tercermin dalam naskah?

---
Dokumen ini adalah spesifikasi kerja. Ia tidak menggantikan keputusan akademik penulis dan dosen pembimbing.
