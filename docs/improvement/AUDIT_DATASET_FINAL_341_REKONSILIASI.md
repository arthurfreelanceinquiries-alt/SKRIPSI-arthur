# Audit Dataset Final 341 Respons — Rekonsiliasi dan Integritas

- **Tanggal pemeriksaan:** 26 Desember 2026
- **Sumber:** file Excel yang diunggah penulis dalam percakapan ini; sheet `Form Responses 1`
- **Nama file sumber:** `Survei Perilaku Pembelian Booster Pack Kartu Pokémon TCG — Konsumen Jakarta Barat  (Responses).xlsx`
- **SHA-256 file sumber:** `3967c4fa9f03f537b96c16666ea980f97c2bab02e582db29435a658ed0331204`
- **Ukuran file:** 63.846 byte
- **Struktur:** 342 baris termasuk header × 39 kolom; 341 baris respons.
- **Status:** direkonsiliasi secara independen terhadap aturan screening pada codebook dan naskah. File mentah tidak disalin ke repository agar data tingkat responden tidak tersebar.

## 1. Kesimpulan eksekutif

Ekspor yang diunggah benar berisi **341 baris respons**. Setelah menerapkan kriteria inklusi yang tertulis pada naskah dan codebook—persetujuan, WNI, usia minimal 17 tahun, keterkaitan Jakarta Barat, pembelian booster pack resmi fisik berbahasa Indonesia dalam 12 bulan terakhir, serta kelengkapan 27 butir Likert—terdapat **333 respons lengkap dan memenuhi kriteria**. Delapan respons lainnya merupakan respons keluar/parsial yang tidak memiliki data profil dan butir penelitian lengkap.

Hasil MRA untuk N=333 dan sensitivitas N=303 dapat direproduksi dari file unggahan. Nilai utama yang ditampilkan dalam abstrak/naskah cocok pada tingkat pembulatan. Dengan demikian, blocker empiris sebelumnya—ketiadaan ekspor final 341 baris—**tertutup untuk file yang diunggah ini**.

Namun, penutupan blocker data tidak berarti seluruh skripsi sudah siap memperoleh skor 9,5/10. Masih ada keputusan akademik yang perlu disahkan penulis/pembimbing, terutama status 30 respons pilot, batas cakupan P4, bukti batch lama, isu etika responden usia 17 tahun, dan sinyal Ramsey RESET.

## 2. Struktur dan pemetaan kolom

Workbook memiliki 39 kolom: Timestamp, C0, S1–S4, profil P1–P5 dan P3a, serta 27 butir Likert. Dalam file ini P3a berada di kolom ke-10, sebelum P4 dan P5. Codebook lama menyebut P3a berada di ujung kanan karena perubahan/penambahan pertanyaan pada Google Sheets.

**Implikasi:** impor wajib dilakukan berdasarkan teks header pertanyaan, bukan nomor atau posisi kolom. Pemeriksaan ini menemukan pemetaan 27 butir Likert sesuai susunan konstruk Y (6), X1 (5), X2 (5), X3 (5), dan M (6). Nilai butir yang terisi berada pada rentang 1–5.

## 3. Rekonsiliasi 341 → 333

| Tahap | Jumlah | Perlakuan |
|---|---:|---|
| Seluruh baris respons | 341 | Dataset mentah |
| Persetujuan C0 = Ya | 341 | Seluruhnya memberi persetujuan |
| S1 = WNI | 341 | Seluruhnya Ya |
| S2 = usia ≥17 tahun | 341 | Seluruhnya Ya |
| S3 = terkait Jakarta Barat | 340 Ya; 1 Tidak | Satu respons berhenti pada screening |
| S4 = pembelian dalam 12 bulan | 333 memenuhi; 7 tidak memenuhi; 1 kosong pada respons yang gagal S3 | 7 keluar karena >12 bulan/tidak pernah |
| Respons lengkap 27 butir Likert | 333 | Layak dianalisis |
| **Sampel utama** | **N=333** | Konsisten dengan naskah |

Delapan respons yang tidak masuk sampel terdiri atas tujuh jawaban S4 “Lebih dari 12 bulan lalu atau belum pernah” dan satu jawaban S3 “Tidak memiliki keterkaitan dengan Jakarta Barat”. Respons tersebut tidak mengisi profil maupun 27 butir Likert. Tidak diperlukan imputasi maupun penghapusan baris lengkap.

## 4. Audit kualitas data

Pada 333 respons lengkap:

- Tidak ditemukan duplikasi vektor jawaban lengkap pada 27 butir Likert.
- Tidak ditemukan responden yang memberi satu nilai identik pada seluruh 27 butir (straight-lining seluruh vektor).
- Tidak ditemukan timestamp duplikat.
- Urutan timestamp dalam ekspor monotonik dan mencakup periode 8–23 Desember 2026.
- Terdapat 10 jeda antarrespons di bawah 60 detik; jeda terpendek 47 detik. Tidak ada jeda di bawah 40 detik.

Temuan tersebut tidak membuktikan bahwa setiap respons benar atau bebas bias, tetapi tidak menunjukkan alasan otomatis untuk mengeksklusi respons lengkap berdasarkan duplikasi atau straight-lining.

## 5. Batch 100 respons pada artefak lama

Artefak historis `bab4/log_batch100.csv` berisi 100 timestamp berurutan pada 23 Desember 2026 dalam jendela sekitar 14:44–15:52 WIB, dengan jeda inti sekitar 33 detik. Pemeriksaan file 341 respons yang diunggah sekarang menunjukkan **hanya satu** timestamp berada pada jendela waktu tersebut dan tidak mereproduksi blok 100 respons berurutan itu.

Karena itu, aturan pengeluaran batch 100 dari snapshot lama **tidak boleh diterapkan** pada ekspor 341 ini. Perbedaan tersebut harus dicatat sebagai perbedaan lineage/snapshot, bukan dianggap bukti bahwa respons pada ekspor sekarang tidak valid. Pola waktu yang teratur pada file historis tetap merupakan sinyal untuk meminta keterangan tentang konteks pengumpulan, bukan bukti fabrikasi dengan sendirinya.

## 6. Audit S4–P4: bedakan konflik tegas dan ambiguitas cakupan

S4 menanyakan kapan responden terakhir membeli **booster pack fisik resmi Pokémon TCG berbahasa Indonesia**. P4 menanyakan frekuensi pembelian **booster pack dalam enam bulan terakhir**, tanpa mengulang seluruh batasan produk S4.

### 6.1 Konflik logis yang tegas: 30 respons

Sebanyak **30** responden menyatakan pembelian terakhir produk yang memenuhi definisi S4 terjadi dalam enam bulan terakhir, tetapi menjawab P4 “0 kali” untuk frekuensi pembelian booster pack selama enam bulan terakhir. Dengan pembacaan kedua pertanyaan sebagai perilaku dan cakupan produk yang sama, pasangan ini tidak konsisten.

Naskah menggunakan N=333 sebagai sampel utama dengan mempertahankan 30 respons berdasarkan jawaban screening S4, lalu menjalankan sensitivitas N=303 dengan mengeluarkan 30 respons tersebut. Reproduksi dari file terbaru mendukung kedua ukuran sampel itu. Jangan menyebut 30 respons ini palsu; gunakan istilah **ketidaksesuaian jawaban**.

### 6.2 Pasangan yang tidak boleh otomatis disebut konflik: 108 respons

Terdapat 108 responden yang menjawab S4 “6–12 bulan terakhir” dan P4 lebih dari nol kali. Pasangan ini tidak otomatis mustahil: S4 secara spesifik membatasi produk pada booster fisik resmi berbahasa Indonesia, sedangkan P4 tidak secara eksplisit membatasi bahasa, status resmi, atau bentuk fisik produk dengan redaksi yang sama. P4 juga dapat dimaknai lebih luas.

Dokumentasikan 108 pasangan ini sebagai **ambiguitas cakupan definisi S4–P4**, bukan sebagai 108 kontradiksi tambahan dan bukan sebagai alasan untuk mengeluarkan responden secara retrospektif. Untuk penelitian berikutnya, samakan cakupan produk pada kedua pertanyaan atau gunakan pertanyaan frekuensi yang secara eksplisit menyebut definisi produk S4.

## 7. Pilot dan penggabungan ke sampel utama

Naskah menyatakan 30 respons lengkap pertama merupakan internal pilot dan digabungkan ke N=333 karena tidak ada perubahan redaksi butir, skala, urutan pertanyaan, aturan screening, maupun moda administrasi. File unggahan tidak memiliki kolom eksplisit `PilotFlag`; urutan timestamp memungkinkan rekonstruksi 30 respons lengkap pertama, tetapi keputusan pooling tetap merupakan keputusan metodologis penulis/pembimbing.

Perhitungan atas 30 respons lengkap pertama menghasilkan Cronbach's Alpha:
- Y = 0,9129
- X1 = 0,9213
- X2 = 0,9232
- X3 = 0,9255
- M = 0,9306

Seluruh 27 corrected item-total correlation pada pilot lebih besar daripada 0,361. Temuan ini berbeda dari laporan kesiapan data berbasis snapshot 296 respons yang mencatat M2 = 0,313 dan alpha M = 0,750. Perbedaan itu harus ditulis sebagai **hasil dari snapshot historis yang berbeda**, bukan dicampur dengan hasil pilot dari ekspor final ini. Sebelum menutup isu sepenuhnya, pastikan dengan pembimbing bahwa 30 respons pertama pada ekspor ini memang kelompok pilot dan bahwa tidak ada revisi instrumen sebelum/sesudahnya.

## 8. Keputusan dan tindakan yang masih terbuka

1. Penulis/pembimbing mengesahkan bahwa 30 respons lengkap pertama adalah pilot dan pooling ke sampel utama dapat dipertahankan sesuai bukti kesamaan instrumen.
2. Penulis/pembimbing menyetujui pelaporan N=333 sebagai analisis utama dan N=303 sebagai sensitivitas; keduanya kini dapat direproduksi.
3. P4 dijelaskan sebagai ukuran frekuensi enam bulan yang cakupannya lebih luas/tidak sepenuhnya identik dengan S4; 108 pasangan S4 6–12 bulan dan P4>0 tidak dieksklusi.
4. Konteks batch 100 pada snapshot historis ditelusuri dari sumber rekrutmen/ekspor sebelumnya. Jangan gunakan filter batch lama pada file final ini tanpa bukti bahwa baris yang sama memang ada.
5. Etika penelitian, khususnya keikutsertaan responden usia 17 tahun, tetap harus dikonfirmasi kepada dosen pembimbing/otoritas UKRIDA.
6. Output final perlu menyimpan hash input, versi skrip, paket analisis, aturan inklusi, dan hasil analisis turunan. File mentah tetap disimpan oleh penulis pada lokasi yang aksesnya terbatas.

## 9. Status

- [x] File final 341 baris diterima dan dibaca.
- [x] Pemetaan header/kolom diperiksa.
- [x] Flow 341 → 333 direkonsiliasi.
- [x] Konflik S4/P4 30 baris dan sensitivitas N=303 direproduksi.
- [x] Snapshot historis 296/328 dan batch lama dibedakan dari ekspor saat ini.
- [ ] Sign-off penulis/pembimbing atas pilot dan batas operasional S4–P4.
- [ ] Pemeriksaan etika UKRIDA.
- [ ] Audit visual dan kepatuhan format naskah final.

**Catatan privasi:** file mentah tingkat responden tidak dimasukkan ke repository. Dokumen ini hanya menyimpan metadata dan temuan agregat.
