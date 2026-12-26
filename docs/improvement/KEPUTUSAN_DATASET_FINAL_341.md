# Keputusan Dataset Final — 341 Respons

- **Tanggal keputusan:** 26 Desember 2026
- **Pernyataan pemilik penelitian:** dataset final penelitian adalah dataset dengan 341 baris respons.
- **Status:** keputusan otoritatif dari penulis telah dicatat; verifikasi file mentah dan lineage masih tertunda.
- **Tidak ada data yang diubah melalui dokumen ini.**

## 1. Keputusan yang sudah ditetapkan

Untuk pekerjaan lanjutan, angka **341 respons** diperlakukan sebagai jumlah baris dataset final yang dinyatakan penulis. Snapshot 296 dan 328 tidak boleh menggantikan dataset 341 tanpa keputusan baru dari penulis dan bukti asal-usulnya.

## 2. Pemeriksaan repository

Pada baseline main `6f4ceac6bbf6582f9a3532a757ecf0029fbbbdc3`, folder `03_Instrumen_&_Data_Survei/02_Data_Mentah_Survei_Excel/` hanya memuat `.gitkeep` dan `KODEBOOK_DAN_TEMPLATE_TABULASI.md`. Tidak ditemukan file CSV/XLSX/SAV berisi 341 respons di folder data mentah.

File analisis yang ada menunjukkan beberapa snapshot berbeda: `bab4/data_frozen_296.csv`, `bab4/hasil_analisis.json`, dan `bab4_n328/hasil_analisis.json`.

Dengan demikian, pernyataan penulis bahwa dataset final adalah 341 sudah diterima sebagai keputusan, tetapi dataset 341 itu sendiri belum dapat direproduksi dari artefak yang saat ini terlacak di repository.

## 3. Konsekuensi metodologis

Sebelum Bab IV, abstrak, tabel, atau kesimpulan diubah, harus tersedia:
1. Ekspor mentah final 341 baris (CSV/XLSX) dari sumber pengumpulan data.
2. Waktu ekspor dan tanggal penutupan pengumpulan data.
3. Identitas/revisi Google Form yang menghasilkan ekspor.
4. Data dictionary/codebook yang cocok dengan nama kolom aktual.
5. Penanda/metadata batch 100 respons dan status inklusinya.
6. Penanda responden pilot serta versi instrumen yang mereka isi.
7. Aturan screening dan eksklusi yang dapat dijalankan ulang.

## 4. Perlakuan sementara terhadap analisis lama

- N=333 dan N=303 dalam naskah saat ini diperlakukan sebagai hasil yang diklaim berasal dari dataset 341, belum sebagai hasil yang sudah direplikasi secara independen.
- N=320/N=301 dan N=188/N=169 diperlakukan sebagai analisis snapshot historis terpisah.
- Jangan menggabungkan angka, tabel, atau kesimpulan antar-snapshot.
- Jangan menyimpulkan 100 respons tidak valid hanya karena jeda waktu teratur.
- Jangan menghapus 30 konflik S4/P4 secara otomatis; evaluasi dengan redaksi pertanyaan, aturan screening, dan bukti sumber.
- Jangan memasukkan atau mengeluarkan pilot secara otomatis; pastikan instrumen dan protokolnya sama.
- Jangan menimpa data mentah; semua transformasi dibuat sebagai skrip reproducible dan output turunan baru.

## 5. Next action yang diperlukan

Penulis perlu menambahkan atau mengunggah ekspor final 341 baris ke folder data mentah (atau menyediakan file di percakapan ini). Setelah file tersedia, lakukan pemeriksaan jumlah baris/kolom, duplikasi, missingness, timestamp, eligibility, konsistensi S4/P4, rekonstruksi flow 341 → 333 → 303, pemeriksaan batch dan pilot, re-run statistik, serta pembandingan dengan naskah.

**Kesimpulan:** dataset final secara keputusan adalah 341 baris, tetapi file 341 baris belum tersedia dalam repository yang diperiksa. Ini blocker teknis untuk rekonsiliasi empiris, bukan penolakan atas keputusan penulis.
