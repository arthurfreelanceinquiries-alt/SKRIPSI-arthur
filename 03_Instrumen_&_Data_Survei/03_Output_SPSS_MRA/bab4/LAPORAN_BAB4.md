# HASIL ANALISIS OTOMATIS BAB IV
> **STATUS: SNAPSHOT HISTORIS — JANGAN DIGUNAKAN SEBAGAI HASIL FINAL.** Laporan ini dihitung dari 296 baris dan alur eksklusi batch 100 (N utama=188; sensitivitas=169). Pada 26 Desember 2026 penulis menyerahkan ekspor final 341 respons; hasil verifikasi dan reproduksi terbaru ada di `docs/improvement/AUDIT_DATASET_FINAL_341_REKONSILIASI.md` dan `docs/improvement/REPRODUKSI_ANALISIS_DATASET_FINAL_341.md`. Simpan laporan ini sebagai arsip historis; jangan mencampur angka, sampel, atau log batch-nya dengan ekspor final 341.


> Dihasilkan deterministik oleh `execution/analyze_bab4.py` dari irisan beku 296 baris pertama `.tmp/sheet_responses.csv`. Tanpa data sintetis, mengikuti kaidah desain cross-sectional (D38) dan tata istilah MRA kanonis (D43).

## 1. Alur Penyaringan dan Kecukupan Sampel

| Tahap Penyaringan | Jumlah Awal | Eksklusi | Sisa Layak |
|---|---:|---:|---:|
| Baris mentah beku (cut-off 296) | 296 | 0 | 296 |
| Eksklusi gelombang acara komunitas (14:44-15:51 WIB) | 296 | 100 | 196 |
| Eksklusi penolakan C0 & gagal screening S1-S4 | 196 | 8 | 188 |
| Sampel penelitian utama (inklusi pilot N=30) | 188 | 0 | 188 |
| Sampel uji sensitivitas (minus kontradiksi S4-P4) | 188 | 19 | 169 |

- Pilot (N = 30): 6 baris pra-batch + 24 baris pasca-batch.
- Batch acara (N = 100): 2026-12-23 14:44:07 s.d. 2026-12-23 15:51:56 (jeda inti 33 dtk: rerata 33,25 dtk, SD 0,58 dtk).
- Minimum sampel utama (D41): 111 -> Memenuhi (188 >= 111).

## 2. Kualitas Data

- Sampel utama N = 188; Likert lengkap 27 butir: 188; duplikat: 0; straight-lining: 0 (0,00%).

## 3. Demografi Responden (N = 188)

| Karakteristik | Kategori | n | % |
|---|---|---:|---:|
| Jenis kelamin (P1) | Laki-laki | 96 | 51,06 |
| Jenis kelamin (P1) | Perempuan | 92 | 48,94 |
| Kelompok usia (P2) | 17–20 tahun | 51 | 27,13 |
| Kelompok usia (P2) | 21–25 tahun | 58 | 30,85 |
| Kelompok usia (P2) | 26–30 tahun | 43 | 22,87 |
| Kelompok usia (P2) | Lebih dari 30 tahun | 36 | 19,15 |
| Kecamatan aktivitas utama (P3) | Cengkareng | 24 | 12,77 |
| Kecamatan aktivitas utama (P3) | Grogol Petamburan | 16 | 8,51 |
| Kecamatan aktivitas utama (P3) | Kalideres | 23 | 12,23 |
| Kecamatan aktivitas utama (P3) | Kebon Jeruk | 30 | 15,96 |
| Kecamatan aktivitas utama (P3) | Kembangan | 25 | 13,30 |
| Kecamatan aktivitas utama (P3) | Palmerah | 24 | 12,77 |
| Kecamatan aktivitas utama (P3) | Taman Sari | 24 | 12,77 |
| Kecamatan aktivitas utama (P3) | Tambora | 22 | 11,70 |
| Bentuk keterkaitan Jakarta Barat (P3a) | Domisili / tempat tinggal / kost | 81 | 43,09 |
| Bentuk keterkaitan Jakarta Barat (P3a) | Tempat kuliah di Jakarta Barat | 51 | 27,13 |
| Bentuk keterkaitan Jakarta Barat (P3a) | Tempat bekerja / berkantor | 14 | 7,45 |
| Bentuk keterkaitan Jakarta Barat (P3a) | Lokasi bermain / belanja (LGS / Mall) | 22 | 11,70 |
| Bentuk keterkaitan Jakarta Barat (P3a) | Beberapa sekaligus (komuter) | 19 | 10,11 |
| Bentuk keterkaitan Jakarta Barat (P3a) | Tidak menjawab / kosong (opsional D45) | 1 | 0,53 |
| Frekuensi pembelian 6 bulan (P4) | 1 kali | 27 | 14,36 |
| Frekuensi pembelian 6 bulan (P4) | 2–3 kali | 25 | 13,30 |
| Frekuensi pembelian 6 bulan (P4) | 4–6 kali | 37 | 19,68 |
| Frekuensi pembelian 6 bulan (P4) | Lebih dari 6 kali | 67 | 35,64 |
| Frekuensi pembelian 6 bulan (P4) | 0 kali | 32 | 17,02 |
| Kanal pembelian utama (P5) | Marketplace daring / E-commerce | 44 | 23,40 |
| Kanal pembelian utama (P5) | Local Game Store (LGS) resmi | 33 | 17,55 |
| Kanal pembelian utama (P5) | Minimarket / toko buku | 34 | 18,09 |
| Kanal pembelian utama (P5) | Transaksi langsung / COD komunitas | 37 | 19,68 |
| Kanal pembelian utama (P5) | Lainnya | 40 | 21,28 |

Total responden pada spesifikasi ini: N = 188.

## 3b. Demografi Sampel Sensitivitas (N = 169)

| Karakteristik | Kategori | n | % |
|---|---|---:|---:|
| Jenis kelamin (P1) | Laki-laki | 86 | 50,89 |
| Jenis kelamin (P1) | Perempuan | 83 | 49,11 |
| Kelompok usia (P2) | 17–20 tahun | 45 | 26,63 |
| Kelompok usia (P2) | 21–25 tahun | 55 | 32,54 |
| Kelompok usia (P2) | 26–30 tahun | 36 | 21,30 |
| Kelompok usia (P2) | Lebih dari 30 tahun | 33 | 19,53 |
| Kecamatan aktivitas utama (P3) | Cengkareng | 23 | 13,61 |
| Kecamatan aktivitas utama (P3) | Grogol Petamburan | 12 | 7,10 |
| Kecamatan aktivitas utama (P3) | Kalideres | 20 | 11,83 |
| Kecamatan aktivitas utama (P3) | Kebon Jeruk | 28 | 16,57 |
| Kecamatan aktivitas utama (P3) | Kembangan | 22 | 13,02 |
| Kecamatan aktivitas utama (P3) | Palmerah | 21 | 12,43 |
| Kecamatan aktivitas utama (P3) | Taman Sari | 23 | 13,61 |
| Kecamatan aktivitas utama (P3) | Tambora | 20 | 11,83 |
| Bentuk keterkaitan Jakarta Barat (P3a) | Domisili / tempat tinggal / kost | 76 | 44,97 |
| Bentuk keterkaitan Jakarta Barat (P3a) | Tempat kuliah di Jakarta Barat | 49 | 28,99 |
| Bentuk keterkaitan Jakarta Barat (P3a) | Tempat bekerja / berkantor | 11 | 6,51 |
| Bentuk keterkaitan Jakarta Barat (P3a) | Lokasi bermain / belanja (LGS / Mall) | 19 | 11,24 |
| Bentuk keterkaitan Jakarta Barat (P3a) | Beberapa sekaligus (komuter) | 13 | 7,69 |
| Bentuk keterkaitan Jakarta Barat (P3a) | Tidak menjawab / kosong (opsional D45) | 1 | 0,59 |
| Frekuensi pembelian 6 bulan (P4) | 1 kali | 27 | 15,98 |
| Frekuensi pembelian 6 bulan (P4) | 2–3 kali | 25 | 14,79 |
| Frekuensi pembelian 6 bulan (P4) | 4–6 kali | 37 | 21,89 |
| Frekuensi pembelian 6 bulan (P4) | Lebih dari 6 kali | 67 | 39,64 |
| Frekuensi pembelian 6 bulan (P4) | 0 kali | 13 | 7,69 |
| Kanal pembelian utama (P5) | Marketplace daring / E-commerce | 42 | 24,85 |
| Kanal pembelian utama (P5) | Local Game Store (LGS) resmi | 30 | 17,75 |
| Kanal pembelian utama (P5) | Minimarket / toko buku | 28 | 16,57 |
| Kanal pembelian utama (P5) | Transaksi langsung / COD komunitas | 32 | 18,93 |
| Kanal pembelian utama (P5) | Lainnya | 37 | 21,89 |

Total responden pada spesifikasi ini: N = 169.

## 4. Statistik Deskriptif Konstruk dan 27 Butir (N = 188)

### 4.1 Skor Komposit Konstruk

| Konstruk | Jumlah butir | N | Min | Maks | Mean | SD |
|---|---:|---:|---:|---:|---:|---:|
| Impulsive Buying (Y) | 6 | 188 | 1,000 | 5,000 | 3,441 | 1,084 |
| Hedonic Motivation (X1) | 5 | 188 | 1,000 | 5,000 | 3,210 | 0,833 |
| Desire for Completeness (X2) | 5 | 188 | 1,000 | 5,000 | 3,034 | 0,943 |
| Speculative Motive (X3) | 5 | 188 | 1,000 | 5,000 | 3,211 | 0,879 |
| Self-Control (M) | 6 | 188 | 1,000 | 4,667 | 2,908 | 0,821 |

### 4.2 Sebaran Skor 27 Butir Pernyataan

| Konstruk | Butir | N | Min | Maks | Mean | SD |
|---|---|---:|---:|---:|---:|---:|
| Y | Y1 | 188 | 1 | 5 | 3,362 | 1,214 |
| Y | Y2 | 188 | 1 | 5 | 3,426 | 1,184 |
| Y | Y3 | 188 | 1 | 5 | 3,410 | 1,222 |
| Y | Y4 | 188 | 1 | 5 | 3,479 | 1,212 |
| Y | Y5 | 188 | 1 | 5 | 3,527 | 1,199 |
| Y | Y6 | 188 | 1 | 5 | 3,441 | 1,207 |
| X1 | X1_1 | 188 | 1 | 5 | 3,170 | 0,993 |
| X1 | X1_2 | 188 | 1 | 5 | 3,271 | 1,047 |
| X1 | X1_3 | 188 | 1 | 5 | 3,197 | 0,913 |
| X1 | X1_4 | 188 | 1 | 5 | 3,197 | 0,997 |
| X1 | X1_5 | 188 | 1 | 5 | 3,213 | 0,991 |
| X2 | X2_1 | 188 | 1 | 5 | 3,011 | 1,147 |
| X2 | X2_2 | 188 | 1 | 5 | 3,059 | 1,066 |
| X2 | X2_3 | 188 | 1 | 5 | 3,005 | 1,181 |
| X2 | X2_4 | 188 | 1 | 5 | 3,090 | 1,048 |
| X2 | X2_5 | 188 | 1 | 5 | 3,005 | 1,072 |
| X3 | X3_1 | 188 | 1 | 5 | 3,298 | 1,017 |
| X3 | X3_2 | 188 | 1 | 5 | 3,202 | 1,019 |
| X3 | X3_3 | 188 | 1 | 5 | 3,138 | 1,030 |
| X3 | X3_4 | 188 | 1 | 5 | 3,239 | 1,030 |
| X3 | X3_5 | 188 | 1 | 5 | 3,176 | 0,990 |
| M | M1 | 188 | 1 | 5 | 2,920 | 1,013 |
| M | M2 | 188 | 1 | 5 | 2,915 | 0,977 |
| M | M3 | 188 | 1 | 5 | 2,899 | 1,027 |
| M | M4 | 188 | 1 | 5 | 2,904 | 1,025 |
| M | M5 | 188 | 1 | 5 | 2,899 | 0,973 |
| M | M6 | 188 | 1 | 5 | 2,910 | 1,001 |

## 5. Uji Validitas Instrumen

### 5.1 Pilot Test (N = 30)

Uji Coba Terbatas (Pilot) (N = 30; df = 28; r-tabel = 0,361; alfa = 5%, dua sisi)

| Konstruk | Butir | r hitung | r corrected item-total | r tabel | Keputusan |
|---|---|---:|---:|---:|---|
| Y | Y1 | 0,7933 | 0,6720 | 0,3610 | Valid |
| Y | Y2 | 0,6792 | 0,5270 | 0,3610 | Valid |
| Y | Y3 | 0,7108 | 0,5585 | 0,3610 | Valid |
| Y | Y4 | 0,6837 | 0,5309 | 0,3610 | Valid |
| Y | Y5 | 0,7843 | 0,6580 | 0,3610 | Valid |
| Y | Y6 | 0,6137 | 0,4337 | 0,3610 | Valid |
| X1 | X1_1 | 0,8053 | 0,6559 | 0,3610 | Valid |
| X1 | X1_2 | 0,8596 | 0,7552 | 0,3610 | Valid |
| X1 | X1_3 | 0,7188 | 0,6191 | 0,3610 | Valid |
| X1 | X1_4 | 0,8650 | 0,7616 | 0,3610 | Valid |
| X1 | X1_5 | 0,7494 | 0,6167 | 0,3610 | Valid |
| X2 | X2_1 | 0,7716 | 0,6205 | 0,3610 | Valid |
| X2 | X2_2 | 0,8410 | 0,7386 | 0,3610 | Valid |
| X2 | X2_3 | 0,8902 | 0,8068 | 0,3610 | Valid |
| X2 | X2_4 | 0,7817 | 0,6782 | 0,3610 | Valid |
| X2 | X2_5 | 0,8398 | 0,7524 | 0,3610 | Valid |
| X3 | X3_1 | 0,8559 | 0,7652 | 0,3610 | Valid |
| X3 | X3_2 | 0,8534 | 0,7780 | 0,3610 | Valid |
| X3 | X3_3 | 0,8647 | 0,7756 | 0,3610 | Valid |
| X3 | X3_4 | 0,8010 | 0,6659 | 0,3610 | Valid |
| X3 | X3_5 | 0,8553 | 0,7747 | 0,3610 | Valid |
| M | M1 | 0,5704 | 0,3856 | 0,3610 | Valid |
| M | M2 | 0,5261 | 0,3125 | 0,3610 | Valid |
| M | M3 | 0,7899 | 0,6417 | 0,3610 | Valid |
| M | M4 | 0,7569 | 0,5917 | 0,3610 | Valid |
| M | M5 | 0,6559 | 0,4753 | 0,3610 | Valid |
| M | M6 | 0,6864 | 0,5417 | 0,3610 | Valid |

### 5.2 Sampel Utama (N = 188)

Sampel Penelitian Utama (N = 188; df = 186; r-tabel = 0,143; alfa = 5%, dua sisi)

| Konstruk | Butir | r hitung | r corrected item-total | r tabel | Keputusan |
|---|---|---:|---:|---:|---|
| Y | Y1 | 0,9137 | 0,8730 | 0,1432 | Valid |
| Y | Y2 | 0,8975 | 0,8513 | 0,1432 | Valid |
| Y | Y3 | 0,9126 | 0,8709 | 0,1432 | Valid |
| Y | Y4 | 0,8805 | 0,8258 | 0,1432 | Valid |
| Y | Y5 | 0,8960 | 0,8484 | 0,1432 | Valid |
| Y | Y6 | 0,8891 | 0,8382 | 0,1432 | Valid |
| X1 | X1_1 | 0,8339 | 0,7334 | 0,1432 | Valid |
| X1 | X1_2 | 0,8768 | 0,7927 | 0,1432 | Valid |
| X1 | X1_3 | 0,8217 | 0,7266 | 0,1432 | Valid |
| X1 | X1_4 | 0,8670 | 0,7833 | 0,1432 | Valid |
| X1 | X1_5 | 0,8138 | 0,7039 | 0,1432 | Valid |
| X2 | X2_1 | 0,8656 | 0,7792 | 0,1432 | Valid |
| X2 | X2_2 | 0,8544 | 0,7707 | 0,1432 | Valid |
| X2 | X2_3 | 0,8913 | 0,8164 | 0,1432 | Valid |
| X2 | X2_4 | 0,8394 | 0,7505 | 0,1432 | Valid |
| X2 | X2_5 | 0,8214 | 0,7213 | 0,1432 | Valid |
| X3 | X3_1 | 0,8462 | 0,7556 | 0,1432 | Valid |
| X3 | X3_2 | 0,8905 | 0,8227 | 0,1432 | Valid |
| X3 | X3_3 | 0,8690 | 0,7887 | 0,1432 | Valid |
| X3 | X3_4 | 0,8647 | 0,7821 | 0,1432 | Valid |
| X3 | X3_5 | 0,8498 | 0,7642 | 0,1432 | Valid |
| M | M1 | 0,8273 | 0,7420 | 0,1432 | Valid |
| M | M2 | 0,7889 | 0,6928 | 0,1432 | Valid |
| M | M3 | 0,8286 | 0,7423 | 0,1432 | Valid |
| M | M4 | 0,8457 | 0,7669 | 0,1432 | Valid |
| M | M5 | 0,8106 | 0,7230 | 0,1432 | Valid |
| M | M6 | 0,8096 | 0,7185 | 0,1432 | Valid |

## 6. Uji Reliabilitas Konsistensi Internal

### 6.1 Pilot Test (N = 30)

Uji Coba Terbatas (Pilot) (N = 30)

| Konstruk | Jumlah butir | Cronbach's Alpha | Keputusan |
|---|---:|---:|---|
| Impulsive Buying (Y) | 6 | 0,8052 | Reliabel |
| Hedonic Motivation (X1) | 5 | 0,8555 | Reliabel |
| Desire for Completeness (X2) | 5 | 0,8798 | Reliabel |
| Speculative Motive (X3) | 5 | 0,8971 | Reliabel |
| Self-Control (M) | 6 | 0,7502 | Reliabel |

### 6.2 Sampel Utama (N = 188)

Sampel Penelitian Utama (N = 188)

| Konstruk | Jumlah butir | Cronbach's Alpha | Keputusan |
|---|---:|---:|---|
| Impulsive Buying (Y) | 6 | 0,9521 | Reliabel |
| Hedonic Motivation (X1) | 5 | 0,8978 | Reliabel |
| Desire for Completeness (X2) | 5 | 0,9076 | Reliabel |
| Speculative Motive (X3) | 5 | 0,9151 | Reliabel |
| Self-Control (M) | 6 | 0,9015 | Reliabel |

## 7. Uji Asumsi Klasik (N = 188, Model 2)

**Normalitas residual Model 2**
- Shapiro-Wilk: W = 0,9925, df = 188, p = 0,451 -> Normal (p > 0,05)
- Kolmogorov-Smirnov (Lilliefors): D = 0,0426, df = 188, p = 0,589 -> Normal (p > 0,05)

**Multikolinearitas (Model 1 terpusat & Model 2 interaksi)**

| Spesifikasi | Prediktor | Tolerance | VIF | Keputusan |
|---|---|---:|---:|---|
| Model 1 (terpusat) | X1* | 0,8754 | 1,1423 | Lolos |
| Model 1 (terpusat) | X2* | 0,9072 | 1,1023 | Lolos |
| Model 1 (terpusat) | X3* | 0,8936 | 1,1190 | Lolos |
| Model 1 (terpusat) | M* | 0,8828 | 1,1327 | Lolos |
| Model 2 (interaksi) | X1* | 0,8730 | 1,1455 | Lolos |
| Model 2 (interaksi) | X2* | 0,8911 | 1,1221 | Lolos |
| Model 2 (interaksi) | X3* | 0,8825 | 1,1331 | Lolos |
| Model 2 (interaksi) | M* | 0,8474 | 1,1800 | Lolos |
| Model 2 (interaksi) | X1* x M* | 0,8295 | 1,2056 | Lolos |
| Model 2 (interaksi) | X2* x M* | 0,9115 | 1,0971 | Lolos |
| Model 2 (interaksi) | X3* x M* | 0,8568 | 1,1671 | Lolos |

**Heteroskedastisitas (residual Model 2)**
- Uji Glejser blok efek utama (4 prediktor): F(4, 183) = 0,6132, p = 0,654
- Uji Glejser Model 2 penuh (7 prediktor): F(7, 180) = 0,4243, p = 0,886
- Uji Breusch-Pagan: LM = 4,8948, df = 7, p = 0,673

| Basis Glejser | Prediktor | b | t | p | Keputusan |
|---|---|---:|---:|---|---|
| Model 2 (7 prediktor) | X1* | 0,0182 | 0,4632 | 0,644 | Bebas heteroskedastisitas |
| Model 2 (7 prediktor) | X2* | 0,0288 | 0,8411 | 0,401 | Bebas heteroskedastisitas |
| Model 2 (7 prediktor) | X3* | 0,0260 | 0,7036 | 0,483 | Bebas heteroskedastisitas |
| Model 2 (7 prediktor) | M* | -0,0063 | -0,1569 | 0,876 | Bebas heteroskedastisitas |
| Model 2 (7 prediktor) | X1* x M* | -0,0168 | -0,3821 | 0,703 | Bebas heteroskedastisitas |
| Model 2 (7 prediktor) | X2* x M* | 0,0253 | 0,6048 | 0,546 | Bebas heteroskedastisitas |
| Model 2 (7 prediktor) | X3* x M* | -0,0117 | -0,2560 | 0,798 | Bebas heteroskedastisitas |

**Linearitas dan Uji Kelengkungan Kuadratik**
- Ramsey RESET Model 1: F(1, 182) = 16,5331, p = < 0,001
- Ramsey RESET Model 2: F(1, 179) = 46,3040, p = < 0,001
- Uji blok kuadratik pada Model 1: F(4, 179) = 1,3957, p = 0,237
- Uji blok kuadratik pada Model 2: F(4, 176) = 0,3407, p = 0,850

| Model dasar | Suku kuadratik | b | t | p | Linear (p > 0,05) |
|---|---|---:|---:|---|---|
| Model 1 | (X1*)^2 | 0,0171 | 0,2472 | 0,805 | Ya |
| Model 1 | (X2*)^2 | 0,0411 | 0,7061 | 0,481 | Ya |
| Model 1 | (X3*)^2 | 0,0936 | 1,5068 | 0,134 | Ya |
| Model 1 | (M*)^2 | 0,1124 | 1,5291 | 0,128 | Ya |
| Model 2 | (X1*)^2 | -0,0520 | -0,8145 | 0,416 | Ya |
| Model 2 | (X2*)^2 | 0,0173 | 0,3174 | 0,751 | Ya |
| Model 2 | (X3*)^2 | 0,0469 | 0,7835 | 0,434 | Ya |
| Model 2 | (M*)^2 | 0,0004 | 0,0059 | 0,995 | Ya |

## 8. Hasil MRA Dua Tahap dan Simple Slopes (N = 188)

N analisis = 188

### Uji Kelayakan Model (Uji Statistik F) dan Koefisien Determinasi

| Model | R2 | Adjusted R2 | Delta R2 | F | df | p (F) |
|---|---:|---:|---:|---:|---|---|
| Model 1 (aditif baseline) | 0,4662 | 0,4546 | - | 39,9625 | 4; 183 | < 0,001 |
| Model 2 (interaksi penuh) | 0,5911 | 0,5752 | 0,1249 | 37,1751 | 7; 180 | < 0,001 |

Uji F blok interaksi (Model 1 terhadap Model 2): Delta R2 = 0,1249; F(3, 180) = 18,3250; p = < 0,001 -> blok moderasi signifikan.

### Estimasi Koefisien Model 1 (Aditif Baseline — OLS & HC3)

| Prediktor | b | SE OLS | t OLS | p OLS | SE HC3 | t HC3 | p HC3 |
|---|---:|---:|---:|---|---:|---:|---|
| (Konstanta) | 3,4406 | 0,0584 | 58,9471 | < 0,001 | 0,0595 | 57,8481 | < 0,001 |
| X1* | 0,3593 | 0,0751 | 4,7875 | < 0,001 | 0,0979 | 3,6690 | < 0,001 |
| X2* | 0,3454 | 0,0651 | 5,3033 | < 0,001 | 0,0593 | 5,8252 | < 0,001 |
| X3* | 0,3057 | 0,0704 | 4,3394 | < 0,001 | 0,0698 | 4,3794 | < 0,001 |
| M* | -0,3104 | 0,0759 | -4,0907 | < 0,001 | 0,0939 | -3,3060 | < 0,001 |

### Estimasi Koefisien Model 2 (Interaksi Penuh — OLS & HC3)

| Prediktor | b | SE OLS | t OLS | p OLS | SE HC3 | t HC3 | p HC3 |
|---|---:|---:|---:|---|---:|---:|---|
| (Konstanta) | 3,3205 | 0,0544 | 61,0843 | < 0,001 | 0,0576 | 57,6895 | < 0,001 |
| X1* | 0,3604 | 0,0663 | 5,4327 | < 0,001 | 0,0809 | 4,4519 | < 0,001 |
| X2* | 0,3846 | 0,0580 | 6,6324 | < 0,001 | 0,0541 | 7,1036 | < 0,001 |
| X3* | 0,3385 | 0,0626 | 5,4112 | < 0,001 | 0,0589 | 5,7488 | < 0,001 |
| M* | -0,2517 | 0,0683 | -3,6834 | < 0,001 | 0,0836 | -3,0113 | 0,003 |
| X1* x M* | -0,2688 | 0,0746 | -3,6055 | < 0,001 | 0,1082 | -2,4846 | 0,013 |
| X2* x M* | -0,1959 | 0,0707 | -2,7718 | 0,006 | 0,0749 | -2,6169 | 0,009 |
| X3* x M* | -0,2722 | 0,0773 | -3,5207 | < 0,001 | 0,0808 | -3,3683 | < 0,001 |

### Simple Slopes Self-Control (± 1 SD)

SD M* = 0,8209

| Jalur | Taraf M* | Slope (b) | SE OLS | t OLS | p OLS | SE HC3 | t HC3 | p HC3 |
|---|---|---:|---:|---:|---|---:|---:|---|
| X1 -> Y | -1 SD | 0,5810 | 0,0883 | 6,5810 | < 0,001 | 0,1244 | 4,6705 | < 0,001 |
| X1 -> Y | 0 SD | 0,3604 | 0,0663 | 5,4327 | < 0,001 | 0,0809 | 4,4519 | < 0,001 |
| X1 -> Y | +1 SD | 0,1397 | 0,0922 | 1,5155 | 0,131 | 0,1158 | 1,2066 | 0,229 |
| X2 -> Y | -1 SD | 0,5454 | 0,0818 | 6,6681 | < 0,001 | 0,0802 | 6,8046 | < 0,001 |
| X2 -> Y | 0 SD | 0,3846 | 0,0580 | 6,6324 | < 0,001 | 0,0541 | 7,1036 | < 0,001 |
| X2 -> Y | +1 SD | 0,2238 | 0,0823 | 2,7211 | 0,007 | 0,0836 | 2,6773 | 0,008 |
| X3 -> Y | -1 SD | 0,5620 | 0,0916 | 6,1376 | < 0,001 | 0,0889 | 6,3192 | < 0,001 |
| X3 -> Y | 0 SD | 0,3385 | 0,0626 | 5,4112 | < 0,001 | 0,0589 | 5,7488 | < 0,001 |
| X3 -> Y | +1 SD | 0,1150 | 0,0866 | 1,3279 | 0,186 | 0,0885 | 1,2997 | 0,195 |

## 9. Rekapitulasi Putusan Hipotesis (N = 188, OLS & HC3)

| H | Pernyataan | b | SE OLS | t OLS | p OLS | SE HC3 | t HC3 | p HC3 | Arah Empiris | Keputusan |
|---|---|---:|---:|---:|---|---:|---:|---|---|---|
| H1 | Hedonic Motivation berhubungan positif dengan Impulsive Buying | 0,3604 | 0,0663 | 5,4327 | < 0,001 | 0,0809 | 4,4519 | < 0,001 | Positif (+) | Didukung |
| H2 | Desire for Completeness berhubungan positif dengan Impulsive Buying | 0,3846 | 0,0580 | 6,6324 | < 0,001 | 0,0541 | 7,1036 | < 0,001 | Positif (+) | Didukung |
| H3 | Speculative Motive berhubungan positif dengan Impulsive Buying | 0,3385 | 0,0626 | 5,4112 | < 0,001 | 0,0589 | 5,7488 | < 0,001 | Positif (+) | Didukung |
| H4 | Self-Control memoderasi hubungan Hedonic Motivation dengan Impulsive Buying | -0,2688 | 0,0746 | -3,6055 | < 0,001 | 0,1082 | -2,4846 | 0,013 | Melemahkan (-) | Didukung |
| H5 | Self-Control memoderasi hubungan Desire for Completeness dengan Impulsive Buying | -0,1959 | 0,0707 | -2,7718 | 0,006 | 0,0749 | -2,6169 | 0,009 | Melemahkan (-) | Didukung |
| H6 | Self-Control memoderasi hubungan Speculative Motive dengan Impulsive Buying | -0,2722 | 0,0773 | -3,5207 | < 0,001 | 0,0808 | -3,3683 | < 0,001 | Melemahkan (-) | Didukung |

## 10. Uji Ketahanan Empiris (Robustness Check 4 Spesifikasi)

Rumus bobot WLS: w_i = 1 / max(fitted(|e_M2|)_i, 1e-4)^2 dari regresi bantu Glejser 7-prediktor Model 2

| Spesifikasi | N | R2 | Adjusted R2 | Delta R2 | F Model 2 | F blok interaksi |
|---|---:|---:|---:|---:|---:|---:|
| 188 OLS / HC3 | 188 | 0,5911 | 0,5752 | 0,1249 | 37,1751 | 18,3250 |
| 169 OLS / HC3 | 169 | 0,5748 | 0,5563 | 0,1283 | 31,0960 | 16,1962 |
| WLS 188 | 188 | 0,6003 | 0,5847 | 0,1683 | 38,6154 | 25,2634 |

| H | 188 OLS b (p) | 188 HC3 b (p) | 169 OLS b (p) | 169 HC3 b (p) | WLS 188 b (p) | Konsisten |
|---|---|---|---|---|---|---|
| H1 | 0,3604 (< 0,001) | 0,3604 (< 0,001) | 0,3272 (< 0,001) | 0,3272 (< 0,001) | 0,3900 (< 0,001) | Ya |
| H2 | 0,3846 (< 0,001) | 0,3846 (< 0,001) | 0,3688 (< 0,001) | 0,3688 (< 0,001) | 0,4004 (< 0,001) | Ya |
| H3 | 0,3385 (< 0,001) | 0,3385 (< 0,001) | 0,3400 (< 0,001) | 0,3400 (< 0,001) | 0,3497 (< 0,001) | Ya |
| H4 | -0,2688 (< 0,001) | -0,2688 (0,013) | -0,2422 (0,003) | -0,2422 (0,046) | -0,3389 (< 0,001) | Ya |
| H5 | -0,1959 (0,006) | -0,1959 (0,009) | -0,2260 (0,002) | -0,2260 (0,004) | -0,2368 (< 0,001) | Ya |
| H6 | -0,2722 (< 0,001) | -0,2722 (< 0,001) | -0,2660 (0,002) | -0,2660 (0,002) | -0,2971 (< 0,001) | Ya |

## 11. Catatan Audit dan Integritas Data

- Terdapat 1 loncatan timestamp mundur (baris 147-296 muncul setelah baris 146 dengan rentang 2026-12-08 07:35:45 s.d. 2026-12-21 06:11:27).
- Terdapat 19 baris pada sampel utama (N=188) yang menyatakan S4 'Dalam 6 bulan terakhir' namun P4 '0 kali'; diarsipkan ke log_kontradiksi_s4_p4.csv dan diuji pada sampel sensitivitas N=169.
