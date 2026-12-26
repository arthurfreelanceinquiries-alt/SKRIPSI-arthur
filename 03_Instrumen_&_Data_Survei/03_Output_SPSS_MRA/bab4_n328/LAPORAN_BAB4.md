# HASIL ANALISIS OTOMATIS BAB IV
> **STATUS: SNAPSHOT HISTORIS — JANGAN DIGUNAKAN SEBAGAI HASIL FINAL.** Laporan ini dihitung dari ekspor 328 baris (N utama=320; sensitivitas=301) dengan pengaturan batch yang berbeda. Pada 26 Desember 2026 penulis menyerahkan ekspor final 341 respons; hasil verifikasi dan reproduksi terbaru ada di `docs/improvement/AUDIT_DATASET_FINAL_341_REKONSILIASI.md` dan `docs/improvement/REPRODUKSI_ANALISIS_DATASET_FINAL_341.md`. Simpan laporan ini sebagai arsip historis; jangan mencampur angka atau sampel dengan ekspor final 341.


> Dihasilkan deterministik oleh `execution/analyze_bab4.py` dari 328 baris `.tmp/sheet_responses.csv` (N utama = 320, N sensitivitas = 301). Tanpa data sintetis, mengikuti kaidah desain cross-sectional (D38) dan tata istilah MRA kanonis (D43).

## 1. Alur Penyaringan dan Kecukupan Sampel

| Tahap Penyaringan | Jumlah Awal | Eksklusi | Sisa Layak |
|---|---:|---:|---:|
| Total baris mentah survei (N = 328) | 328 | 0 | 328 |
| Eksklusi gelombang acara komunitas (14:44-15:51 WIB) | 328 | 0 | 328 |
| Eksklusi penolakan C0 & gagal screening S1-S4 | 328 | 8 | 320 |
| Sampel penelitian utama (inklusi pilot N=30) | 320 | 0 | 320 |
| Sampel uji sensitivitas (minus kontradiksi S4-P4) | 320 | 19 | 301 |

- Pilot (N = 30): 6 baris pra-batch + 24 baris dalam blok batch acara komunitas.
- Pengaturan batch acara: mode --split-by none (seluruh 328 baris diproses ke alur penyaringan S1–S4 tanpa eksklusi blok 14:44–15:51 WIB; sensitivitas N = 220 tetap dilaporkan pada diagnostik subkelompok).
- Minimum sampel utama (D41): 111 -> Memenuhi (320 >= 111).

## 2. Kualitas Data

- Sampel utama N = 320; Likert lengkap 27 butir: 320; duplikat: 0; straight-lining: 0 (0,00%).

## 3. Demografi Responden (N = 320)

| Karakteristik | Kategori | n | % |
|---|---|---:|---:|
| Jenis kelamin (P1) | Laki-laki | 198 | 61,88 |
| Jenis kelamin (P1) | Perempuan | 122 | 38,12 |
| Kelompok usia (P2) | 17–20 tahun | 85 | 26,56 |
| Kelompok usia (P2) | 21–25 tahun | 107 | 33,44 |
| Kelompok usia (P2) | 26–30 tahun | 73 | 22,81 |
| Kelompok usia (P2) | Lebih dari 30 tahun | 55 | 17,19 |
| Kecamatan aktivitas utama (P3) | Cengkareng | 39 | 12,19 |
| Kecamatan aktivitas utama (P3) | Grogol Petamburan | 41 | 12,81 |
| Kecamatan aktivitas utama (P3) | Kalideres | 32 | 10,00 |
| Kecamatan aktivitas utama (P3) | Kebon Jeruk | 54 | 16,88 |
| Kecamatan aktivitas utama (P3) | Kembangan | 48 | 15,00 |
| Kecamatan aktivitas utama (P3) | Palmerah | 40 | 12,50 |
| Kecamatan aktivitas utama (P3) | Taman Sari | 33 | 10,31 |
| Kecamatan aktivitas utama (P3) | Tambora | 33 | 10,31 |
| Bentuk keterkaitan Jakarta Barat (P3a) | Domisili / tempat tinggal / kost | 112 | 35,00 |
| Bentuk keterkaitan Jakarta Barat (P3a) | Tempat kuliah di Jakarta Barat | 90 | 28,12 |
| Bentuk keterkaitan Jakarta Barat (P3a) | Tempat bekerja / berkantor | 35 | 10,94 |
| Bentuk keterkaitan Jakarta Barat (P3a) | Lokasi bermain / belanja (LGS / Mall) | 46 | 14,38 |
| Bentuk keterkaitan Jakarta Barat (P3a) | Beberapa sekaligus (komuter) | 36 | 11,25 |
| Bentuk keterkaitan Jakarta Barat (P3a) | Tidak menjawab / kosong (opsional D45) | 1 | 0,31 |
| Frekuensi pembelian 6 bulan (P4) | 1 kali | 50 | 15,62 |
| Frekuensi pembelian 6 bulan (P4) | 2–3 kali | 61 | 19,06 |
| Frekuensi pembelian 6 bulan (P4) | 4–6 kali | 67 | 20,94 |
| Frekuensi pembelian 6 bulan (P4) | Lebih dari 6 kali | 89 | 27,81 |
| Frekuensi pembelian 6 bulan (P4) | 0 kali | 53 | 16,56 |
| Kanal pembelian utama (P5) | Marketplace daring / E-commerce | 87 | 27,19 |
| Kanal pembelian utama (P5) | Local Game Store (LGS) resmi | 73 | 22,81 |
| Kanal pembelian utama (P5) | Minimarket / toko buku | 57 | 17,81 |
| Kanal pembelian utama (P5) | Transaksi langsung / COD komunitas | 55 | 17,19 |
| Kanal pembelian utama (P5) | Lainnya | 48 | 15,00 |

Total responden pada spesifikasi ini: N = 320.

## 3b. Demografi Sampel Sensitivitas (N = 301)

| Karakteristik | Kategori | n | % |
|---|---|---:|---:|
| Jenis kelamin (P1) | Laki-laki | 188 | 62,46 |
| Jenis kelamin (P1) | Perempuan | 113 | 37,54 |
| Kelompok usia (P2) | 17–20 tahun | 79 | 26,25 |
| Kelompok usia (P2) | 21–25 tahun | 104 | 34,55 |
| Kelompok usia (P2) | 26–30 tahun | 66 | 21,93 |
| Kelompok usia (P2) | Lebih dari 30 tahun | 52 | 17,28 |
| Kecamatan aktivitas utama (P3) | Cengkareng | 38 | 12,62 |
| Kecamatan aktivitas utama (P3) | Grogol Petamburan | 37 | 12,29 |
| Kecamatan aktivitas utama (P3) | Kalideres | 29 | 9,63 |
| Kecamatan aktivitas utama (P3) | Kebon Jeruk | 52 | 17,28 |
| Kecamatan aktivitas utama (P3) | Kembangan | 45 | 14,95 |
| Kecamatan aktivitas utama (P3) | Palmerah | 37 | 12,29 |
| Kecamatan aktivitas utama (P3) | Taman Sari | 32 | 10,63 |
| Kecamatan aktivitas utama (P3) | Tambora | 31 | 10,30 |
| Bentuk keterkaitan Jakarta Barat (P3a) | Domisili / tempat tinggal / kost | 107 | 35,55 |
| Bentuk keterkaitan Jakarta Barat (P3a) | Tempat kuliah di Jakarta Barat | 88 | 29,24 |
| Bentuk keterkaitan Jakarta Barat (P3a) | Tempat bekerja / berkantor | 32 | 10,63 |
| Bentuk keterkaitan Jakarta Barat (P3a) | Lokasi bermain / belanja (LGS / Mall) | 43 | 14,29 |
| Bentuk keterkaitan Jakarta Barat (P3a) | Beberapa sekaligus (komuter) | 30 | 9,97 |
| Bentuk keterkaitan Jakarta Barat (P3a) | Tidak menjawab / kosong (opsional D45) | 1 | 0,33 |
| Frekuensi pembelian 6 bulan (P4) | 1 kali | 50 | 16,61 |
| Frekuensi pembelian 6 bulan (P4) | 2–3 kali | 61 | 20,27 |
| Frekuensi pembelian 6 bulan (P4) | 4–6 kali | 67 | 22,26 |
| Frekuensi pembelian 6 bulan (P4) | Lebih dari 6 kali | 89 | 29,57 |
| Frekuensi pembelian 6 bulan (P4) | 0 kali | 34 | 11,30 |
| Kanal pembelian utama (P5) | Marketplace daring / E-commerce | 85 | 28,24 |
| Kanal pembelian utama (P5) | Local Game Store (LGS) resmi | 70 | 23,26 |
| Kanal pembelian utama (P5) | Minimarket / toko buku | 51 | 16,94 |
| Kanal pembelian utama (P5) | Transaksi langsung / COD komunitas | 50 | 16,61 |
| Kanal pembelian utama (P5) | Lainnya | 45 | 14,95 |

Total responden pada spesifikasi ini: N = 301.

## 4. Statistik Deskriptif Konstruk dan 27 Butir (N = 320)

### 4.1 Skor Komposit Konstruk

| Konstruk | Jumlah butir | N | Min | Maks | Mean | SD |
|---|---:|---:|---:|---:|---:|---:|
| Impulsive Buying (Y) | 6 | 320 | 1,000 | 5,000 | 3,682 | 1,021 |
| Hedonic Motivation (X1) | 5 | 320 | 1,000 | 5,000 | 3,481 | 0,904 |
| Desire for Completeness (X2) | 5 | 320 | 1,000 | 5,000 | 3,384 | 0,978 |
| Speculative Motive (X3) | 5 | 320 | 1,000 | 5,000 | 3,464 | 0,899 |
| Self-Control (M) | 6 | 320 | 1,000 | 5,000 | 3,265 | 0,948 |

### 4.2 Sebaran Skor 27 Butir Pernyataan

| Konstruk | Butir | N | Min | Maks | Mean | SD |
|---|---|---:|---:|---:|---:|---:|
| Y | Y1 | 320 | 1 | 5 | 3,628 | 1,154 |
| Y | Y2 | 320 | 1 | 5 | 3,669 | 1,118 |
| Y | Y3 | 320 | 1 | 5 | 3,663 | 1,136 |
| Y | Y4 | 320 | 1 | 5 | 3,716 | 1,119 |
| Y | Y5 | 320 | 1 | 5 | 3,744 | 1,110 |
| Y | Y6 | 320 | 1 | 5 | 3,675 | 1,137 |
| X1 | X1_1 | 320 | 1 | 5 | 3,450 | 1,034 |
| X1 | X1_2 | 320 | 1 | 5 | 3,500 | 1,032 |
| X1 | X1_3 | 320 | 1 | 5 | 3,484 | 0,998 |
| X1 | X1_4 | 320 | 1 | 5 | 3,462 | 1,047 |
| X1 | X1_5 | 320 | 1 | 5 | 3,509 | 1,032 |
| X2 | X2_1 | 320 | 1 | 5 | 3,350 | 1,154 |
| X2 | X2_2 | 320 | 1 | 5 | 3,400 | 1,061 |
| X2 | X2_3 | 320 | 1 | 5 | 3,356 | 1,163 |
| X2 | X2_4 | 320 | 1 | 5 | 3,431 | 1,057 |
| X2 | X2_5 | 320 | 1 | 5 | 3,384 | 1,094 |
| X3 | X3_1 | 320 | 1 | 5 | 3,516 | 1,020 |
| X3 | X3_2 | 320 | 1 | 5 | 3,469 | 1,032 |
| X3 | X3_3 | 320 | 1 | 5 | 3,428 | 1,015 |
| X3 | X3_4 | 320 | 1 | 5 | 3,478 | 1,038 |
| X3 | X3_5 | 320 | 1 | 5 | 3,428 | 0,986 |
| M | M1 | 320 | 1 | 5 | 3,269 | 1,078 |
| M | M2 | 320 | 1 | 5 | 3,297 | 1,072 |
| M | M3 | 320 | 1 | 5 | 3,247 | 1,096 |
| M | M4 | 320 | 1 | 5 | 3,259 | 1,091 |
| M | M5 | 320 | 1 | 5 | 3,237 | 1,047 |
| M | M6 | 320 | 1 | 5 | 3,281 | 1,092 |

## 5. Uji Validitas Instrumen

### 5.1 Pilot Test (N = 30)

Uji Coba Terbatas (Pilot) (N = 30; df = 28; r-tabel = 0,361; alfa = 5%, dua sisi)

| Konstruk | Butir | r hitung | r corrected item-total | r tabel | Keputusan |
|---|---|---:|---:|---:|---|
| Y | Y1 | 0,8581 | 0,7535 | 0,3610 | Valid |
| Y | Y2 | 0,8136 | 0,6893 | 0,3610 | Valid |
| Y | Y3 | 0,8098 | 0,7021 | 0,3610 | Valid |
| Y | Y4 | 0,7922 | 0,6788 | 0,3610 | Valid |
| Y | Y5 | 0,4905 | 0,3631 | 0,3610 | Valid |
| Y | Y6 | 0,5459 | 0,3718 | 0,3610 | Valid |
| X1 | X1_1 | 0,6780 | 0,4380 | 0,3610 | Valid |
| X1 | X1_2 | 0,7838 | 0,6299 | 0,3610 | Valid |
| X1 | X1_3 | 0,7777 | 0,6216 | 0,3610 | Valid |
| X1 | X1_4 | 0,5486 | 0,3465 | 0,3610 | Valid |
| X1 | X1_5 | 0,7974 | 0,6582 | 0,3610 | Valid |
| X2 | X2_1 | 0,7844 | 0,6491 | 0,3610 | Valid |
| X2 | X2_2 | 0,8957 | 0,7991 | 0,3610 | Valid |
| X2 | X2_3 | 0,8696 | 0,7772 | 0,3610 | Valid |
| X2 | X2_4 | 0,5845 | 0,4461 | 0,3610 | Valid |
| X2 | X2_5 | 0,7568 | 0,6059 | 0,3610 | Valid |
| X3 | X3_1 | 0,8754 | 0,8053 | 0,3610 | Valid |
| X3 | X3_2 | 0,9059 | 0,8505 | 0,3610 | Valid |
| X3 | X3_3 | 0,8367 | 0,7408 | 0,3610 | Valid |
| X3 | X3_4 | 0,8613 | 0,7589 | 0,3610 | Valid |
| X3 | X3_5 | 0,8289 | 0,7369 | 0,3610 | Valid |
| M | M1 | 0,7073 | 0,5825 | 0,3610 | Valid |
| M | M2 | 0,4178 | 0,2637 | 0,3610 | Valid |
| M | M3 | 0,8883 | 0,8176 | 0,3610 | Valid |
| M | M4 | 0,8542 | 0,7844 | 0,3610 | Valid |
| M | M5 | 0,8388 | 0,7323 | 0,3610 | Valid |
| M | M6 | 0,8714 | 0,7961 | 0,3610 | Valid |

### 5.2 Sampel Utama (N = 320)

Sampel Penelitian Utama (N = 320; df = 318; r-tabel = 0,110; alfa = 5%, dua sisi)

| Konstruk | Butir | r hitung | r corrected item-total | r tabel | Keputusan |
|---|---|---:|---:|---:|---|
| Y | Y1 | 0,9165 | 0,8764 | 0,1097 | Valid |
| Y | Y2 | 0,9003 | 0,8551 | 0,1097 | Valid |
| Y | Y3 | 0,9108 | 0,8691 | 0,1097 | Valid |
| Y | Y4 | 0,8921 | 0,8435 | 0,1097 | Valid |
| Y | Y5 | 0,9065 | 0,8643 | 0,1097 | Valid |
| Y | Y6 | 0,9014 | 0,8556 | 0,1097 | Valid |
| X1 | X1_1 | 0,8718 | 0,7955 | 0,1097 | Valid |
| X1 | X1_2 | 0,8878 | 0,8200 | 0,1097 | Valid |
| X1 | X1_3 | 0,8779 | 0,8080 | 0,1097 | Valid |
| X1 | X1_4 | 0,8868 | 0,8171 | 0,1097 | Valid |
| X1 | X1_5 | 0,8669 | 0,7882 | 0,1097 | Valid |
| X2 | X2_1 | 0,8833 | 0,8099 | 0,1097 | Valid |
| X2 | X2_2 | 0,8893 | 0,8269 | 0,1097 | Valid |
| X2 | X2_3 | 0,9031 | 0,8402 | 0,1097 | Valid |
| X2 | X2_4 | 0,8763 | 0,8078 | 0,1097 | Valid |
| X2 | X2_5 | 0,8684 | 0,7927 | 0,1097 | Valid |
| X3 | X3_1 | 0,8654 | 0,7867 | 0,1097 | Valid |
| X3 | X3_2 | 0,9006 | 0,8393 | 0,1097 | Valid |
| X3 | X3_3 | 0,8859 | 0,8182 | 0,1097 | Valid |
| X3 | X3_4 | 0,8878 | 0,8189 | 0,1097 | Valid |
| X3 | X3_5 | 0,8766 | 0,8068 | 0,1097 | Valid |
| M | M1 | 0,8737 | 0,8150 | 0,1097 | Valid |
| M | M2 | 0,8686 | 0,8083 | 0,1097 | Valid |
| M | M3 | 0,8788 | 0,8210 | 0,1097 | Valid |
| M | M4 | 0,8884 | 0,8350 | 0,1097 | Valid |
| M | M5 | 0,8783 | 0,8237 | 0,1097 | Valid |
| M | M6 | 0,8833 | 0,8277 | 0,1097 | Valid |

## 6. Uji Reliabilitas Konsistensi Internal

### 6.1 Pilot Test (N = 30)

Uji Coba Terbatas (Pilot) (N = 30)

| Konstruk | Jumlah butir | Cronbach's Alpha | Keputusan |
|---|---:|---:|---|
| Impulsive Buying (Y) | 6 | 0,8244 | Reliabel |
| Hedonic Motivation (X1) | 5 | 0,7640 | Reliabel |
| Desire for Completeness (X2) | 5 | 0,8440 | Reliabel |
| Speculative Motive (X3) | 5 | 0,9108 | Reliabel |
| Self-Control (M) | 6 | 0,8656 | Reliabel |

### 6.2 Sampel Utama (N = 320)

Sampel Penelitian Utama (N = 320)

| Konstruk | Jumlah butir | Cronbach's Alpha | Keputusan |
|---|---:|---:|---|
| Impulsive Buying (Y) | 6 | 0,9556 | Reliabel |
| Hedonic Motivation (X1) | 5 | 0,9258 | Reliabel |
| Desire for Completeness (X2) | 5 | 0,9298 | Reliabel |
| Speculative Motive (X3) | 5 | 0,9295 | Reliabel |
| Self-Control (M) | 6 | 0,9408 | Reliabel |

## 7. Uji Asumsi Klasik (N = 320, Model 2)

**Normalitas residual Model 2**
- Shapiro-Wilk: W = 0,9924, df = 320, p = 0,101 -> Normal (p > 0,05)
- Kolmogorov-Smirnov (Lilliefors): D = 0,0335, df = 320, p = 0,594 -> Normal (p > 0,05)

**Multikolinearitas (Model 1 terpusat & Model 2 interaksi)**

| Spesifikasi | Prediktor | Tolerance | VIF | Keputusan |
|---|---|---:|---:|---|
| Model 1 (terpusat) | X1* | 0,7103 | 1,4079 | Lolos |
| Model 1 (terpusat) | X2* | 0,7841 | 1,2754 | Lolos |
| Model 1 (terpusat) | X3* | 0,7326 | 1,3649 | Lolos |
| Model 1 (terpusat) | M* | 0,9619 | 1,0396 | Lolos |
| Model 2 (interaksi) | X1* | 0,6797 | 1,4713 | Lolos |
| Model 2 (interaksi) | X2* | 0,7236 | 1,3821 | Lolos |
| Model 2 (interaksi) | X3* | 0,6983 | 1,4320 | Lolos |
| Model 2 (interaksi) | M* | 0,9248 | 1,0813 | Lolos |
| Model 2 (interaksi) | X1* x M* | 0,7122 | 1,4042 | Lolos |
| Model 2 (interaksi) | X2* x M* | 0,7406 | 1,3503 | Lolos |
| Model 2 (interaksi) | X3* x M* | 0,7575 | 1,3202 | Lolos |

**Heteroskedastisitas (residual Model 2)**
- Uji Glejser blok efek utama (4 prediktor): F(4, 315) = 1,9991, p = 0,094
- Uji Glejser Model 2 penuh (7 prediktor): F(7, 312) = 1,4654, p = 0,179
- Uji Breusch-Pagan: LM = 14,9959, df = 7, p = 0,036

| Basis Glejser | Prediktor | b | t | p | Keputusan |
|---|---|---:|---:|---|---|
| Model 2 (7 prediktor) | X1* | -0,0322 | -0,9784 | 0,329 | Bebas heteroskedastisitas |
| Model 2 (7 prediktor) | X2* | -0,0023 | -0,0764 | 0,939 | Bebas heteroskedastisitas |
| Model 2 (7 prediktor) | X3* | -0,0366 | -1,1217 | 0,263 | Bebas heteroskedastisitas |
| Model 2 (7 prediktor) | M* | -0,0095 | -0,3552 | 0,723 | Bebas heteroskedastisitas |
| Model 2 (7 prediktor) | X1* x M* | -0,0228 | -0,6872 | 0,492 | Bebas heteroskedastisitas |
| Model 2 (7 prediktor) | X2* x M* | -0,0121 | -0,3737 | 0,709 | Bebas heteroskedastisitas |
| Model 2 (7 prediktor) | X3* x M* | -0,0256 | -0,7377 | 0,461 | Bebas heteroskedastisitas |

**Linearitas dan Uji Kelengkungan Kuadratik**
- Ramsey RESET Model 1: F(1, 314) = 11,5248, p = < 0,001
- Ramsey RESET Model 2: F(1, 311) = 8,5349, p = 0,004
- Uji blok kuadratik pada Model 1: F(4, 311) = 8,3063, p = < 0,001
- Uji blok kuadratik pada Model 2: F(4, 308) = 10,5621, p = < 0,001

| Model dasar | Suku kuadratik | b | t | p | Linear (p > 0,05) |
|---|---|---:|---:|---|---|
| Model 1 | (X1*)^2 | -0,0128 | -0,3084 | 0,758 | Ya |
| Model 1 | (X2*)^2 | 0,0079 | 0,2005 | 0,841 | Ya |
| Model 1 | (X3*)^2 | 0,1303 | 3,1673 | 0,002 | Tidak |
| Model 1 | (M*)^2 | 0,1953 | 4,8084 | < 0,001 | Tidak |
| Model 2 | (X1*)^2 | 0,0136 | 0,3384 | 0,735 | Ya |
| Model 2 | (X2*)^2 | 0,0169 | 0,4556 | 0,649 | Ya |
| Model 2 | (X3*)^2 | 0,1032 | 2,6273 | 0,009 | Tidak |
| Model 2 | (M*)^2 | 0,2245 | 5,8107 | < 0,001 | Tidak |

## 8. Hasil MRA Dua Tahap dan Simple Slopes (N = 320)

N analisis = 320

### Uji Kelayakan Model (Uji Statistik F) dan Koefisien Determinasi

| Model | R2 | Adjusted R2 | Delta R2 | F | df | p (F) |
|---|---:|---:|---:|---:|---|---|
| Model 1 (aditif baseline) | 0,4885 | 0,4820 | - | 75,2048 | 4; 315 | < 0,001 |
| Model 2 (interaksi penuh) | 0,5361 | 0,5256 | 0,0476 | 51,4981 | 7; 312 | < 0,001 |

Uji F blok interaksi (Model 1 terhadap Model 2): Delta R2 = 0,0476; F(3, 312) = 10,6620; p = < 0,001 -> blok moderasi signifikan.

### Estimasi Koefisien Model 1 (Aditif Baseline — OLS & HC3)

| Prediktor | b | SE OLS | t OLS | p OLS | SE HC3 | t HC3 | p HC3 |
|---|---:|---:|---:|---|---:|---:|---|
| (Konstanta) | 3,6823 | 0,0411 | 89,6177 | < 0,001 | 0,0416 | 88,5977 | < 0,001 |
| X1* | 0,3804 | 0,0540 | 7,0394 | < 0,001 | 0,0617 | 6,1652 | < 0,001 |
| X2* | 0,3624 | 0,0475 | 7,6243 | < 0,001 | 0,0446 | 8,1341 | < 0,001 |
| X3* | 0,2490 | 0,0535 | 4,6578 | < 0,001 | 0,0648 | 3,8420 | < 0,001 |
| M* | -0,1880 | 0,0442 | -4,2489 | < 0,001 | 0,0532 | -3,5300 | < 0,001 |

### Estimasi Koefisien Model 2 (Interaksi Penuh — OLS & HC3)

| Prediktor | b | SE OLS | t OLS | p OLS | SE HC3 | t HC3 | p HC3 |
|---|---:|---:|---:|---|---:|---:|---|
| (Konstanta) | 3,7310 | 0,0403 | 92,6580 | < 0,001 | 0,0442 | 84,3593 | < 0,001 |
| X1* | 0,3976 | 0,0529 | 7,5206 | < 0,001 | 0,0560 | 7,1033 | < 0,001 |
| X2* | 0,4105 | 0,0473 | 8,6694 | < 0,001 | 0,0431 | 9,5193 | < 0,001 |
| X3* | 0,2766 | 0,0524 | 5,2783 | < 0,001 | 0,0581 | 4,7609 | < 0,001 |
| M* | -0,1429 | 0,0432 | -3,3107 | 0,001 | 0,0560 | -2,5539 | 0,011 |
| X1* x M* | -0,1165 | 0,0534 | -2,1790 | 0,030 | 0,0624 | -1,8667 | 0,062 |
| X2* x M* | -0,0616 | 0,0522 | -1,1800 | 0,239 | 0,0559 | -1,1019 | 0,271 |
| X3* x M* | -0,1847 | 0,0557 | -3,3180 | 0,001 | 0,0774 | -2,3864 | 0,017 |

### Simple Slopes Self-Control (± 1 SD)

SD M* = 0,9485

| Jalur | Taraf M* | Slope (b) | SE OLS | t OLS | p OLS | SE HC3 | t HC3 | p HC3 |
|---|---|---:|---:|---:|---|---:|---:|---|
| X1 -> Y | -1 SD | 0,5080 | 0,0675 | 7,5239 | < 0,001 | 0,0757 | 6,7153 | < 0,001 |
| X1 -> Y | 0 SD | 0,3976 | 0,0529 | 7,5206 | < 0,001 | 0,0560 | 7,1033 | < 0,001 |
| X1 -> Y | +1 SD | 0,2871 | 0,0785 | 3,6553 | < 0,001 | 0,0869 | 3,3054 | 0,001 |
| X2 -> Y | -1 SD | 0,4689 | 0,0624 | 7,5103 | < 0,001 | 0,0634 | 7,3994 | < 0,001 |
| X2 -> Y | 0 SD | 0,4105 | 0,0473 | 8,6694 | < 0,001 | 0,0431 | 9,5193 | < 0,001 |
| X2 -> Y | +1 SD | 0,3521 | 0,0741 | 4,7520 | < 0,001 | 0,0730 | 4,8240 | < 0,001 |
| X3 -> Y | -1 SD | 0,4518 | 0,0713 | 6,3351 | < 0,001 | 0,0749 | 6,0344 | < 0,001 |
| X3 -> Y | 0 SD | 0,2766 | 0,0524 | 5,2783 | < 0,001 | 0,0581 | 4,7609 | < 0,001 |
| X3 -> Y | +1 SD | 0,1013 | 0,0773 | 1,3100 | 0,191 | 0,1092 | 0,9278 | 0,354 |

## 9. Rekapitulasi Putusan Hipotesis (N = 320, OLS & HC3)

| H | Pernyataan | b | SE OLS | t OLS | p OLS | SE HC3 | t HC3 | p HC3 | Arah Empiris | Keputusan |
|---|---|---:|---:|---:|---|---:|---:|---|---|---|
| H1 | Hedonic Motivation berhubungan positif dengan Impulsive Buying | 0,3976 | 0,0529 | 7,5206 | < 0,001 | 0,0560 | 7,1033 | < 0,001 | Positif (+) | Didukung |
| H2 | Desire for Completeness berhubungan positif dengan Impulsive Buying | 0,4105 | 0,0473 | 8,6694 | < 0,001 | 0,0431 | 9,5193 | < 0,001 | Positif (+) | Didukung |
| H3 | Speculative Motive berhubungan positif dengan Impulsive Buying | 0,2766 | 0,0524 | 5,2783 | < 0,001 | 0,0581 | 4,7609 | < 0,001 | Positif (+) | Didukung |
| H4 | Self-Control memoderasi hubungan Hedonic Motivation dengan Impulsive Buying | -0,1165 | 0,0534 | -2,1790 | 0,030 | 0,0624 | -1,8667 | 0,062 | Melemahkan (-) | Tidak konsisten |
| H5 | Self-Control memoderasi hubungan Desire for Completeness dengan Impulsive Buying | -0,0616 | 0,0522 | -1,1800 | 0,239 | 0,0559 | -1,1019 | 0,271 | Melemahkan (-) | Tidak konsisten |
| H6 | Self-Control memoderasi hubungan Speculative Motive dengan Impulsive Buying | -0,1847 | 0,0557 | -3,3180 | 0,001 | 0,0774 | -2,3864 | 0,017 | Melemahkan (-) | Didukung |

## 10. Uji Ketahanan Empiris (Robustness Check Spesifikasi Linear & WLS)

Rumus bobot WLS: w_i = 1 / max(fitted(|e_M2|)_i, 1e-4)^2 dari regresi bantu Glejser 7-prediktor Model 2

| Spesifikasi | N | R2 | Adjusted R2 | Delta R2 | F Model 2 | F blok interaksi |
|---|---:|---:|---:|---:|---:|---:|
| 320 OLS / HC3 | 320 | 0,5361 | 0,5256 | 0,0476 | 51,4981 | 10,6620 |
| 301 OLS / HC3 | 301 | 0,5139 | 0,5023 | 0,0434 | 44,2498 | 8,7244 |
| WLS 320 | 320 | 0,5569 | 0,5469 | 0,0158 | 56,0118 | 3,7109 |

| H | 320 OLS b (p) | 320 HC3 b (p) | 301 OLS b (p) | 301 HC3 b (p) | WLS 320 b (p) | Konsisten |
|---|---|---|---|---|---|---|
| H1 | 0,3976 (< 0,001) | 0,3976 (< 0,001) | 0,3767 (< 0,001) | 0,3767 (< 0,001) | 0,4185 (< 0,001) | Ya |
| H2 | 0,4105 (< 0,001) | 0,4105 (< 0,001) | 0,3987 (< 0,001) | 0,3987 (< 0,001) | 0,3921 (< 0,001) | Ya |
| H3 | 0,2766 (< 0,001) | 0,2766 (< 0,001) | 0,2666 (< 0,001) | 0,2666 (< 0,001) | 0,2978 (< 0,001) | Ya |
| H4 | -0,1165 (0,030) | -0,1165 (0,062) | -0,0995 (0,078) | -0,0995 (0,141) | -0,0723 (0,151) | Tidak |
| H5 | -0,0616 (0,239) | -0,0616 (0,271) | -0,0799 (0,137) | -0,0799 (0,160) | -0,0304 (0,534) | Tidak |
| H6 | -0,1847 (0,001) | -0,1847 (0,017) | -0,1671 (0,004) | -0,1671 (0,036) | -0,1080 (0,046) | Ya |

## 10b. Ketahanan Non-Linear Penuh: Model 2 + Kuadratik (N = 320 dan N = 301)

- N = 320: R2 = 0,5920, Adjusted R2 = 0,5774, F(11, 308) = 40,6298, p = < 0,001; Delta R2 blok kuadratik = 0,0560, F_OLS(4, 308) = 10,5621 (p = < 0,001), Wald HC3 F = 8,0590 (p = < 0,001).
- N = 301: R2 = 0,5747, Adjusted R2 = 0,5585, F(11, 289) = 35,5008, p = < 0,001; Delta R2 blok kuadratik = 0,0608, F_OLS(4, 289) = 10,3283 (p = < 0,001), Wald HC3 F = 7,0264 (p = < 0,001).

| Prediktor | b (N=320) | SE HC3 (320) | t HC3 (320) | p OLS (320) | p HC3 (320) | b (N=301) | p HC3 (301) |
|---|---:|---:|---:|---|---|---:|---|
| (Konstanta) | 3,4239 | 0,0850 | 40,3017 | < 0,001 | < 0,001 | 3,4500 | < 0,001 |
| X1* | 0,3868 | 0,0560 | 6,9086 | < 0,001 | < 0,001 | 0,3723 | < 0,001 |
| X2* | 0,3859 | 0,0373 | 10,3408 | < 0,001 | < 0,001 | 0,3701 | < 0,001 |
| X3* | 0,2808 | 0,0492 | 5,7115 | < 0,001 | < 0,001 | 0,2857 | < 0,001 |
| M* | -0,1290 | 0,0500 | -2,5816 | 0,002 | 0,010 | -0,1344 | 0,009 |
| X1* x M* | -0,1269 | 0,0739 | -1,7184 | 0,015 | 0,086 | -0,1001 | 0,208 |
| X2* x M* | -0,0791 | 0,0483 | -1,6359 | 0,111 | 0,102 | -0,0934 | 0,070 |
| X3* x M* | -0,1918 | 0,0581 | -3,3015 | < 0,001 | < 0,001 | -0,1944 | 0,002 |
| (X1*)^2 | 0,0136 | 0,0528 | 0,2572 | 0,735 | 0,797 | 0,0309 | 0,589 |
| (X2*)^2 | 0,0169 | 0,0354 | 0,4775 | 0,649 | 0,633 | 0,0098 | 0,790 |
| (X3*)^2 | 0,1032 | 0,0432 | 2,3903 | 0,009 | 0,017 | 0,0999 | 0,026 |
| (M*)^2 | 0,2245 | 0,0436 | 5,1523 | < 0,001 | < 0,001 | 0,2327 | < 0,001 |

## 10c. Validitas Diskriminan, CMB Harman, EFA 5-Faktor, AVE & HTMT (N = 320)

- Harman 1-faktor: PCA = 38,14%, PAF = 36,16% (< 50%).
- EFA 5-faktor PCA + Varimax: total varians = 78,94%, muatan primer = 0,7682 s.d. 0,8907, muatan silang maksimum = 0,3041.
- Fornell-Larcker: sqrt(AVE) min = 0,8783 > |r| antar-konstruk maks = 0,5531; HTMT maksimum = 0,5878 (Y-X1) < 0,85.

## 10d. Sensitivitas Sub-Sampel Komunitas (N = 220) dan Restriksi Rentang Pilot

- Komposisi Pilot N = 30: 6 pra-batch + 24 dalam batch acara komunitas.
- Di luar Batch-100 (N = 220): Model 2 R2 = 0,5924, Delta R2 = 0,1672, Breusch-Pagan p = 0,305, Blok Kuadratik HC3 F = 0,7074 (p = 0,588).

## 11. Catatan Audit dan Integritas Data

- Terdapat 1 loncatan timestamp mundur (baris 147-328 muncul setelah baris 146 dengan rentang 2026-12-08 07:35:45 s.d. 2026-12-23 19:25:32).
- Terdapat 19 baris pada sampel utama (N=320) yang menyatakan S4 'Dalam 6 bulan terakhir' namun P4 '0 kali'; diarsipkan ke log_kontradiksi_s4_p4.csv dan diuji pada sampel sensitivitas N=301.
