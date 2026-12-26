# Keputusan Dataset Final — 341 Respons

- **Tanggal keputusan penulis:** 26 Desember 2026
- **Tanggal verifikasi file:** 26 Desember 2026
- **Keputusan penulis:** dataset final penelitian adalah dataset 341 baris respons.
- **Status verifikasi:** file final sudah diunggah dalam percakapan, dibaca, dihitung ulang, dan direkonsiliasi dengan naskah.
- **SHA-256 input:** `3967c4fa9f03f537b96c16666ea980f97c2bab02e582db29435a658ed0331204`
- **Privasi:** file mentah tidak dimasukkan ke repository; repository hanya menyimpan ringkasan agregat dan temuan audit.

## 1. Keputusan yang sudah ditetapkan

Untuk pekerjaan lanjutan, dataset 341 baris yang diunggah penulis diperlakukan sebagai ekspor final yang menjadi dasar analisis. Snapshot 296 dan 328 tidak boleh menggantikan ekspor ini. Setiap analisis lama yang berbeda harus dilabeli sebagai snapshot historis.

## 2. Bukti file final

Workbook `Survei Perilaku Pembelian Booster Pack Kartu Pokémon TCG — Konsumen Jakarta Barat  (Responses).xlsx`, sheet `Form Responses 1`, memiliki 342 baris termasuk header dan 39 kolom: 341 respons dan satu baris header.

Rekonsiliasi file menghasilkan:
- 341 respons mentah;
- seluruh 341 menyatakan persetujuan, WNI, dan berusia minimal 17 tahun;
- 340 memenuhi kriteria keterkaitan Jakarta Barat; satu memilih tidak;
- 7 respons menyatakan terakhir membeli lebih dari 12 bulan lalu atau belum pernah;
- 8 respons gagal screening/berhenti sebelum profil dan 27 butir Likert;
- **333 respons lengkap dan memenuhi kriteria**;
- 30 respons pada N=333 memiliki pasangan S4 “Dalam 6 bulan terakhir” dan P4 “0 kali”;
- mengeluarkan 30 respons tersebut menghasilkan **N=303** sebagai sub-sampel sensitivitas.

Rincian dan pembatasan interpretasi tercatat dalam:
- `AUDIT_DATASET_FINAL_341_REKONSILIASI.md`
- `REPRODUKSI_ANALISIS_DATASET_FINAL_341.md`

## 3. Aturan S4/P4

S4 secara spesifik menanyakan pembelian booster pack fisik resmi Pokémon TCG berbahasa Indonesia. P4 menanyakan frekuensi pembelian booster pack dalam enam bulan terakhir tanpa mengulang seluruh batasan produk tersebut.

Karena itu:
- 30 kasus S4 “Dalam 6 bulan terakhir” + P4 “0 kali” diperlakukan sebagai ketidaksesuaian jawaban yang layak diuji sensitivitas;
- 108 kasus S4 “6–12 bulan terakhir” + P4 lebih dari nol diperlakukan sebagai ambiguitas cakupan pertanyaan, bukan kontradiksi tambahan dan bukan alasan eksklusi otomatis.

Sampel utama N=333 tetap mengikuti aturan screening S4 dalam 12 bulan; N=303 tetap dilaporkan sebagai sensitivitas yang mengecualikan 30 ketidaksesuaian tegas. Sign-off akhir atas interpretasi pertanyaan tetap diminta dari penulis/pembimbing.

## 4. Batch lama dan snapshot terdahulu

Artefak lama `bab4/log_batch100.csv` berisi 100 timestamp rapat pada 23 Desember 2026. Dalam file final yang diunggah sekarang hanya satu timestamp berada di jendela waktu lama tersebut dan tidak ada blok 100 respons rapat. Filter batch lama tidak diterapkan pada ekspor final baru tanpa bukti lineage yang menghubungkan baris-baris tersebut.

Snapshot N=296/N=188 dan N=328/N=320 dipertahankan sebagai riwayat analisis, bukan sumber untuk mengubah hasil file final 341.

## 5. Reproduksi statistik

Dari ekspor final, model MRA utama N=333 menghasilkan R² Model 1=0,5539, R² Model 2=0,6589, ΔR²=0,1049. Koefisien dan alpha konstruk pada abstrak/naskah cocok pada tingkat pembulatan. Sensitivitas N=303 menghasilkan R² Model 2=0,6644 dengan pola keputusan hipotesis yang sama secara umum.

Ramsey RESET tetap signifikan pada power 2 dan 3 (p<0,001). Ini merupakan batasan bentuk fungsional yang belum ditangani; HC3 dan WLS tidak boleh dijelaskan seolah menyelesaikan masalah tersebut.

Lihat laporan reproduksi statistik untuk angka lengkap dan interpretasi per hipotesis.

## 6. Keputusan dan pekerjaan yang masih terbuka

1. Penulis/pembimbing mengonfirmasi bahwa 30 respons lengkap pertama adalah internal pilot dan boleh dipool ke sampel utama karena instrumen/prosedur tidak berubah.
2. Penulis/pembimbing mengesahkan N=333 sebagai analisis utama dan N=303 sebagai sensitivitas.
3. Penulis/pembimbing menyetujui interpretasi 108 pasangan sebagai ambiguitas cakupan pertanyaan, bukan eksklusi.
4. Telusuri provenance batch 100 pada snapshot lama, bila masih relevan.
5. Verifikasi prosedur etika UKRIDA terhadap partisipan berusia 17 tahun.
6. Selesaikan diagnostik bentuk fungsional, influential cases, dan audit formal naskah.

**Kesimpulan:** ekspor final 341 baris kini tersedia dan hasil N=333/N=303 dapat direproduksi. Blocker teknis karena file final tidak tersedia telah ditutup; sign-off metodologis, etika, dan diagnostik lanjutan tetap terbuka.
