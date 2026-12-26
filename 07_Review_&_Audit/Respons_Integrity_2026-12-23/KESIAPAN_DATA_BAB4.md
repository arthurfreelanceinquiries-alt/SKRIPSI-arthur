# Kesiapan Data untuk Bab IV dan Bab V
> **STATUS: AUDIT HISTORIS BERDASARKAN SNAPSHOT 296 RESPONS.** Laporan ini mencerminkan pemeriksaan 24 Desember 2026 terhadap snapshot sebelum ekspor final 341 respons diverifikasi. Angka pilot M2=.313, alpha M=.750, batch 100, dan N=188 tidak boleh dipindahkan ke hasil final 341 tanpa rekonsiliasi. Hasil terbaru ada di `docs/improvement/AUDIT_DATASET_FINAL_341_REKONSILIASI.md` dan `docs/improvement/REPRODUKSI_ANALISIS_DATASET_FINAL_341.md`. Dokumen ini dipertahankan untuk jejak audit historis.


Tanggal pemeriksaan: 24 Desember 2026, 00.23 WIB
Sumber: Google Sheets `15Qr6064kOsp6x2ALlQr3QwZvba7JVDhQRVPhxk-SjhQ`, tab `Form Responses 1`
Form: `1W23UT6NnR1xchMGuQK_cIVctXGI3xPfPAUwsUJ7Z0Ws`, revisionId `00000030`, masih menerima respons.

## 1. Kecukupan sampel

| Pos | Jumlah |
|---|---:|
| Total baris respons | 296 |
| Respons dalam batch jeda 33 detik (14:44–15:51 WIB) | 100 |
| Respons di luar batch | 196 |
| Lolos screening (C0, S1, S2, S3, S4 = 6 bln/6–12 bln) | 188 |
| Lengkap 27 butir Likert | 188 |
| **Sampel bersih untuk analisis** | **188** |
| Ambang minimum (D41; Green 1991, 104 + k = 111) | 111 |
| Surplus | +77 |

Sampel bersih 188 memenuhi ambang minimum 111. Respons terakhir 23 Desember 2026 23:59:44 WIB.

## 2. Uji coba terbatas (pilot) N = 30

r-tabel df = 28, alpha 0,05 = 0,361.

| Konstruk | Alpha | Butir valid | r terendah | Catatan |
|---|---:|---:|---:|---|
| Y | 0,805 | 6/6 | 0,434 | lulus |
| X1 | 0,856 | 5/5 | 0,617 | lulus |
| X2 | 0,880 | 5/5 | 0,621 | lulus |
| X3 | 0,897 | 5/5 | 0,666 | lulus |
| M | 0,750 | 5/6 | 0,313 (M2) | M2 di bawah 0,361 |

Pada N = 188 seluruh butir lulus: M1 .69, M2 .67, M3 .72, M4 .70, M5 .67, M6 .73. Alpha: Y .954, X1 .880, X2 .865, X3 .876, M .886.

## 3. Asumsi klasik (N = 188, model moderasi)

- Normalitas: Shapiro-Wilk p = 0,532; Kolmogorov-Smirnov p = 0,858 -> terpenuhi.
- Multikolinearitas: VIF seluruh prediktor dan term interaksi < 2 -> terpenuhi.
- Heteroskedastisitas: uji Glejser F = 2,512; p = 0,017 -> TIDAK terpenuhi, sumber pada M_c (p = 0,0077), prediktor lain > 0,19.
- Linearitas: komponen kuadratik X1 p = 0,018; M p = 0,0008; X2 p = 0,406; X3 p = 0,822 -> indikasi kelengkungan pada X1 dan M.

## 4. Hasil awal MRA 2 tahap (mean-centered, N = 188)

Model 1: R2 = 0,4629. Model 2: R2 = 0,5476; adj R2 = 0,5300; F(7,180) = 31,13; p < 0,001.
Perubahan R2 = 0,0847; F-change(3,180) = 11,23; p < 0,001.

| Hipotesis | Koefisien | t | p (OLS) | p (HC3) | Putusan awal |
|---|---:|---:|---:|---:|---|
| H1 X1 -> Y | +0,327 | 4,12 | < 0,001 | < 0,001 | didukung |
| H2 X2 -> Y | +0,320 | 3,84 | < 0,001 | < 0,001 | didukung |
| H3 X3 -> Y | +0,297 | 3,57 | < 0,001 | < 0,001 | didukung |
| H4 X1 x M | -0,145 | -1,56 | 0,120 | 0,263 | tidak didukung |
| H5 X2 x M | -0,279 | -2,69 | 0,008 | 0,025 | didukung |
| H6 X3 x M | -0,182 | -2,05 | 0,042 | 0,206 | marginal |

Simple slopes mendukung pola pelemahan: slope X2 turun dari +0,551 (M rendah) ke +0,089 (M tinggi); X3 dari +0,447 ke +0,146; X1 dari +0,446 ke +0,207.

## 5. Catatan mutu data

- Kontradiksi S4 "dalam 6 bulan terakhir" dengan P4 "0 kali": 19 dari 188 (10,1%).
- P3a kosong: 1 baris. P1, P2, P3, P4, P5 lengkap seluruhnya.
- Duplikasi vektor jawaban: 0. Long-string median 6, maksimum 13 (9 baris >= 10).
- Sebaran kecamatan P3: 29 Menteng, 23 Kelapa Gading, 22 Palmerah, 22 Tambora, 21 Cengkareng, 19 Kebayoran Baru, 18 Grogol Petamburan, 17 Cilandak, 15 Kalideres, 2 lainnya/pilih sendiri.

## 6. Yang perlu diputuskan sebelum Bab IV ditulis

1. Apakah data dibekukan pada 296 baris (188 bersih), atau form tetap dibuka sampai target 250.
2. Butir M2 pada pilot N = 30 (r = 0,313) dipertahankan dengan catatan, atau diuji ulang pada 188.
3. Penanganan heteroskedastisitas: laporkan SE robust HC3 sebagai pendamping OLS, atau lakukan koreksi lain.
4. Perlakuan 19 baris kontradiksi S4/P4: tetap dipakai (P4 dicatat sebagai data demografi) atau dikeluarkan (N menjadi 169).

## 7. Uji ketahanan (robustness) — 24 Des 2026

Empat spesifikasi dijalankan untuk melihat hipotesis mana yang bertahan.

| Hipotesis | 188 OLS | 188 HC3 | 169 OLS (tanpa 19 kontradiksi) | WLS 188 |
|---|---:|---:|---:|---:|
| H1 X1 -> Y | 0,0001 | 0,0003 | 0,001 | 0,0002 |
| H2 X2 -> Y | 0,0002 | 0,0002 | 0,001 | 0,0006 |
| H3 X3 -> Y | 0,0005 | 0,0016 | 0,000 | 0,0004 |
| H4 X1 x M | 0,120 | 0,263 | 0,050 | 0,162 |
| H5 X2 x M | 0,0078 | 0,0250 | 0,006 | 0,0108 |
| H6 X3 x M | 0,0420 | 0,2059 | 0,250 | 0,0952 |

Kesimpulan: H1, H2, H3, dan H5 bertahan di semua spesifikasi. H4 tidak pernah signifikan. H6 hanya signifikan pada OLS tanpa koreksi, sehingga tidak dapat diklaim sebagai temuan yang kokoh.

Sumber heteroskedastisitas: simpangan baku residual naik seiring tingkat self-control (Q1 = 0,536; Q2 = 0,773; Q3 = 0,756; Q4 = 1,138), dengan uji Glejser pada M_c p = 0,004. Penambahan suku kuadratik M tidak menghilangkan gejalanya (p = 0,006).
