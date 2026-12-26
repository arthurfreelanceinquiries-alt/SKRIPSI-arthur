# Reproduksi Statistik — Dataset Final 341 / Sampel Analisis N=333

- **Tanggal:** 26 Desember 2026
- **Input:** file unggahan penulis; SHA-256 `3967c4fa9f03f537b96c16666ea980f97c2bab02e582db29435a658ed0331204`
- **Populasi analisis:** 333 respons lengkap yang memenuhi kriteria screening
- **Sensitivitas:** N=303 setelah mengeluarkan 30 pasangan S4 “Dalam 6 bulan terakhir” + P4 “0 kali”
- **Status:** reproduksi independen atas ringkasan agregat dan model yang ditampilkan dalam naskah. Tidak mengubah data mentah.

## 1. Pembentukan skor

Skor konstruk dihitung sebagai rerata butir:
- Y = mean(Y1–Y6)
- X1 = mean(X1_1–X1_5)
- X2 = mean(X2_1–X2_5)
- X3 = mean(X3_1–X3_5)
- M = mean(M1–M6)

Prediktor X1, X2, X3, dan moderator M dipusatkan pada rerata sampel; interaksi X1×M, X2×M, dan X3×M dibentuk dari skor terpusat. Model 1 memuat efek utama; Model 2 menambahkan ketiga interaksi. Galat baku HC3 digunakan sebagai pendamping inferensi OLS.

## 2. Statistik deskriptif dan reliabilitas N=333

| Konstruk | Mean | SD | Cronbach's Alpha |
|---|---:|---:|---:|
| Impulsive Buying (Y) | 3,3879 | 0,8984 | 0,9329 |
| Hedonic Motivation (X1) | 3,2048 | 0,8714 | 0,9161 |
| Desire for Completeness (X2) | 3,2252 | 0,8632 | 0,9129 |
| Speculative Motive (X3) | 3,1988 | 0,8312 | 0,8994 |
| Self-Control (M) | 2,6542 | 0,8522 | 0,9220 |

Semua corrected item-total correlation pada sampel N=333 lebih besar dari 0,70. Ini mendukung konsistensi internal pada sampel ini, tetapi tidak dengan sendirinya membuktikan validitas isi, validitas konstruk, atau tidak adanya tumpang tindih semantik antarkonstruk.

## 3. Hasil MRA utama N=333

| Statistik | Model 1 (efek utama) | Model 2 (efek + interaksi) |
|---|---:|---:|
| N | 333 | 333 |
| R² | 0,5539 | 0,6589 |
| Adjusted R² | — | 0,6515 |
| F model | 101,8243 | 89,6681 |
| Perubahan R² Model 2 | — | 0,1049 |

Penambahan blok tiga interaksi menghasilkan F-change(3, 325) = 33,3227; p < 0,001.

### Koefisien Model 2

| Prediktor | b | p OLS | p HC3 | Interpretasi |
|---|---:|---:|---:|---|
| X1 (Hedonic Motivation) | 0,4665 | <0,001 | <0,001 | Asosiasi positif signifikan |
| X2 (Desire for Completeness) | -0,0132 | 0,708 | 0,690 | Tidak signifikan |
| X3 (Speculative Motive) | 0,3145 | <0,001 | <0,001 | Asosiasi positif signifikan |
| M (Self-Control) | -0,4372 | <0,001 | <0,001 | Asosiasi negatif signifikan |
| X1×M | -0,1589 | 0,0001 | <0,001 | Moderasi negatif signifikan |
| X2×M | -0,0318 | 0,463 | 0,407 | Tidak signifikan |
| X3×M | -0,3424 | <0,001 | <0,001 | Moderasi negatif signifikan |

**Ringkasan hipotesis:** H1 dan H3 didukung; H2 tidak didukung; H4 didukung; H5 tidak didukung; H6 didukung. Istilah “didukung” di sini merujuk pada hasil uji statistik sesuai spesifikasi, bukan bukti kausalitas.

Pada simple slope X3 untuk self-control +1 SD, naskah melaporkan b=0,0228 dengan p OLS=0,624 dan p HC3=0,617. Karena kemiringan ini tidak signifikan, rumusan yang aman adalah asosiasi X3–Y melemah dan tidak terdeteksi signifikan pada titik moderator tinggi dalam spesifikasi tersebut; jangan menyatakan bahwa self-control secara mutlak meniadakan motif spekulatif.

## 4. Analisis sensitivitas N=303

Mengeluarkan 30 respons yang menunjukkan S4 “Dalam 6 bulan terakhir” tetapi P4 “0 kali” menghasilkan:

- Model 1 R² = 0,5705.
- Model 2 R² = 0,6644.
- ΔR² = 0,0939.
- H1, H3, H4, dan H6 tetap signifikan; H2 dan H5 tetap tidak signifikan dalam hasil OLS/HC3 yang direproduksi.

Pola hipotesis utama dengan demikian stabil terhadap pengeluaran 30 ketidaksesuaian S4/P4. Ini tidak membuktikan bahwa salah satu sampel pasti benar; N=303 adalah uji ketahanan dengan aturan yang transparan.

## 5. Diagnostik model

| Diagnostik | Statistik | p | Catatan |
|---|---:|---:|---|
| Shapiro–Wilk residual Model 2 | W=0,99285 | 0,1126 | Tidak menolak normalitas residual |
| Breusch–Pagan | LM=5,0316 | 0,6561 | Tidak ada bukti heteroskedastisitas pada uji ini |
| Glejser penuh (7 prediktor) | F=0,6477 | 0,7163 | Tidak ada bukti heteroskedastisitas pada uji ini |
| VIF Model 2 | sekitar 1,0456–1,0921 | — | Tidak menunjukkan multikolinearitas tinggi |
| Ramsey RESET (power=2) | F=25,4687 | <0,001 | Sinyal kemungkinan salah spesifikasi |
| Ramsey RESET (power=3) | F=13,4450 | <0,001 | Sinyal kemungkinan salah spesifikasi |
| Blok kuadratik (4 suku kuadrat) | ΔR²=0,00582; F=1,3935 | 0,2359 | Blok kuadratik kolektif tidak signifikan |

**Interpretasi kritis:** hasil Shapiro–Wilk, Breusch–Pagan, Glejser, dan VIF tidak menunjukkan pelanggaran pada diagnostik yang digunakan. Namun, Ramsey RESET signifikan untuk power 2 dan 3. Blok empat suku kuadrat yang tidak signifikan tidak meniadakan temuan RESET. HC3 mengoreksi estimasi galat baku terhadap heteroskedastisitas; HC3 bukan koreksi bentuk fungsi. WLS pun bukan penyelesaian otomatis untuk salah spesifikasi. Karena itu, model linear perlu dipresentasikan sebagai aproksimasi dan diikuti inspeksi residual-vs-fitted, partial-residual/component-plus-residual, leverage, Cook's distance, dan alternatif bentuk fungsi yang dibenarkan teori.

## 6. Kecocokan dengan naskah

Pemeriksaan atas abstrak dan keluaran Bab IV menemukan kecocokan pada nilai utama berikut:
- N utama 333 dan sensitivitas 303;
- Alpha konstruk Y=.9329, X1=.9161, X2=.9129, X3=.8994, M=.9220;
- R² Model 1=.5539, R² Model 2=.6589, ΔR²=.1049;
- Koefisien X1=.4665, X2=-.0132, X3=.3145, X1×M=-.1589, X2×M=-.0318, X3×M=-.3424;
- RESET tetap signifikan.

Angka-angka ini dapat dipakai sebagai basis revisi karena sudah direproduksi dari file final yang diunggah. Seluruh tabel, abstrak, pembahasan, dan kesimpulan tetap harus disinkronkan dari satu output kanonis setelah sign-off aturan sampel.

## 7. Batas reproduksi

Reproduksi ini memverifikasi ringkasan deskriptif, alpha, MRA, HC3, sensitivitas, dan diagnostik di atas. Audit visual grafik residual, investigasi observasi berpengaruh satu per satu, validitas isi skala X3, validitas diskriminan, prosedur etika, dan kepatuhan format UKRIDA bukan bagian dari angka yang disahkan oleh reproduksi ini dan tetap merupakan pekerjaan terpisah.


## 8. Diagnostik observasi berpengaruh (N=333)

Pemeriksaan pengaruh dilakukan pada Model 2 menggunakan leverage, residual studentized eksternal, Cook's distance, DFFITS, dan DFBETAs. Ambang berikut dipakai sebagai **penanda pemeriksaan**, bukan aturan penghapusan otomatis.

| Ukuran | Ambang pemeriksaan | Temuan |
|---|---:|---:|
| Leverage | 2p/n = 0,0480 | 37 observasi di atas ambang |
| Leverage | 3p/n = 0,0721 | 11 observasi di atas ambang |
| Cook's distance | 4/n = 0,0120 | 22 observasi di atas ambang |
| Cook's distance | 1,00 | Tidak ada observasi di atas 1; maksimum 0,0452 |
| Residual studentized eksternal | | r | > 2 | 13 observasi |
| Residual studentized eksternal | | r | > 3 | 1 observasi |
| DFFITS | 2√(p/n) = 0,3100 | 22 observasi di atas ambang |
| DFBETAs | 2/√n = 0,1096 | 68 observasi memiliki setidaknya satu koefisien di atas ambang |

### Uji sensitivitas pengaruh (diagnostik saja)

- Model lengkap N=333 menghasilkan pola: X1 positif signifikan, X2 tidak signifikan, X3 positif signifikan; X1×M dan X3×M negatif signifikan; X2×M tidak signifikan.
- Mengeluarkan sementara 22 observasi dengan Cook's distance >4/n menghasilkan N=311 dan pola inferensial yang sama: X1 b=0,467 (p<0,001), X2 b=-0,018 (p=0,533), X3 b=0,362 (p<0,001), X1×M b=-0,163 (p<0,001), X2×M b=0,016 (p=0,607), X3×M b=-0,355 (p<0,001).
- Mengeluarkan sementara satu observasi dengan Cook's distance tertinggi menghasilkan pola yang sama: X1 b=0,463 (p<0,001), X2 b=-0,013 (p=0,692), X3 b=0,325 (p<0,001), X1×M b=-0,153 (p<0,001), X2×M b=-0,034 (p=0,380), X3×M b=-0,359 (p<0,001).

Analisis pengaruh ini **tidak menjadi dasar eksklusi sampel**. N=333 tetap menjadi sampel utama dan setiap observasi tetap dipertahankan. Proporsi penanda leverage/DFBETAs yang melewati ambang perlu diulas bersama grafik diagnostik dan konteks substantif sebelum model dinyatakan memadai.


## 9. Pemeriksaan silang profil demografi terhadap naskah

Frekuensi dan persentase pada file final cocok dengan uraian demografi Bab IV. Ringkasan ini berguna untuk menegaskan bahwa struktur kolom profil telah dibaca berdasarkan header:

| Variabel | Kategori terbesar | n | % |
|---|---|---:|---:|
| Jenis kelamin | Laki-laki | 212 | 63,66 |
| Usia | 21–25 tahun | 116 | 34,83 |
| Kecamatan | Kembangan | 57 | 17,12 |
| Keterkaitan Jakbar | Tempat kuliah di Jakarta Barat | 99 | 29,73 |
| Frekuensi pembelian 6 bulan | Lebih dari 6 kali | 123 | 36,94 |
| Kanal utama | Marketplace daring/e-commerce | 93 | 27,93 |

Seluruh distribusi ini dihitung dengan denominator N=333 dan sesuai dengan frekuensi/persentase narasi demografi naskah yang diperiksa.

## 10. Simple slopes X3 pada N=303

Untuk sampel sensitivitas N=303, simple slope X3 pada self-control +1 SD adalah b=0,0505; p OLS=0,2777 dan p HC3=0,2942. Dengan demikian, slope pada titik moderator tinggi juga tidak signifikan pada sampel sensitivitas. Hasil ini konsisten dengan kehati-hatian interpretasi: interaksi X3×M signifikan negatif, tetapi slope X3 pada +1 SD tidak berbeda signifikan dari nol dalam simple-slope test yang dilaporkan.


## 11. Audit struktur pengukuran: PCA, analisis paralel, dan PAF-Promax

Audit metode mengidentifikasi bahwa prosedur yang sebelumnya disebut EFA lima faktor adalah PCA lima komponen dengan Varimax. Angka yang sebelumnya disebut AVE dihitung dari PC1 per konstruk dan bukan AVE dari model pengukuran CFA/PLS. Oleh karena itu, naskah tidak lagi mengklaim AVE atau Fornell–Larcker.

### Analisis paralel

Dijalankan dengan 2.000 permutasi independen per butir (seed 20261226), mempertahankan distribusi marginal empiris setiap item. Observed eigenvalue lima = 1,2097, sedangkan benchmark acak persentil ke-95 untuk rank kelima = 1,3525. Empat eigenvalue pertama melampaui benchmark acak; analisis paralel menyarankan empat faktor.

### PAF-Promax lima faktor

Dengan 5 faktor dipaksakan, PAF (SMC initial communalities, 15 iterasi sampai delta 4,73×10⁻⁸) dan rotasi Promax power=4 menghasilkan:

| Konstruk | Loading primer min–maks | Cross-loading absolut maksimum |
|---|---:|---:|
| Y | 0,7500–0,8583 | 0,0688 |
| X1 | 0,7775–0,8639 | 0,0776 |
| X2 | 0,7948–0,8454 | 0,1038 |
| X3 | 0,7927–0,8125 | 0,0917 |
| M | 0,7641–0,8456 | 0,1090 |

Korelasi antarfaktor oblique (diurutkan Y, X1, X2, X3, M):
| | Y | X1 | X2 | X3 | M |
|---|---:|---:|---:|---:|---:|
| Y | 1,0000 | 0,5775 | 0,1415 | 0,3626 | -0,5639 |
| X1 | 0,5775 | 1,0000 | 0,1986 | 0,0932 | -0,2238 |
| X2 | 0,1415 | 0,1986 | 1,0000 | 0,1669 | -0,1738 |
| X3 | 0,3626 | 0,0932 | 0,1669 | 1,0000 | -0,1683 |
| M | -0,5639 | -0,2238 | -0,1738 | -0,1683 | 1,0000 |

### Sensitivitas PAF empat faktor

Y dan X1 sama-sama paling kuat berasosiasi dengan faktor 1 menurut rerata muatan absolut (Y=0,4907; X1=0,8870). Namun, item Y hanya memiliki muatan utama 0,4736–0,5098 pada faktor tersebut dan cross-loading maksimum 0,3525, sedangkan item X1 memiliki muatan utama 0,8202–0,9264. Ini bukan bukti bahwa dua konstruk identik, tetapi mengindikasikan pemisahan item Y kurang bersih pada alternatif retensi empat faktor. Hasil ini perlu menjadi batas interpretasi H1, meskipun koefisien regresi dan pola hipotesis dapat direproduksi.

Rincian 27 item, matriks faktor, dan benchmark eigenvalue tersedia di `docs/improvement/AUDIT_STRUKTUR_PENGUKURAN_FINAL_341.md`. Tidak ada butir atau respons yang dihapus/dimodifikasi berdasarkan hasil faktor ini.


## 12. Pemeriksaan visual residual dan robust RESET

Residual-versus-fitted diperiksa dengan scatterplot dan kurva LOWESS (frac=0,45). Kurva pemulus menunjukkan pola melengkung: residual cenderung lebih rendah pada fitted terendah, meningkat pada rentang tengah, lalu menurun pada fitted tertinggi. Pada kelompok desil fitted, rerata residual paling tinggi sekitar 0,178 pada desil ke-7 dan kembali negatif sekitar -0,163 pada desil tertinggi. Pola ini konsisten dengan sinyal bahwa bentuk linear Model 2 belum sepenuhnya menangkap pola data.

Component-plus-residual plots (deskriptif) menunjukkan kecenderungan positif untuk X1 dan X3, negatif untuk M, dan relatif datar untuk X2. Karena Model 2 juga memuat interaksi, grafik per komponen utama tidak boleh dibaca sebagai pengganti interpretasi simple slopes atau sebagai bukti fungsi parsial yang sepenuhnya linear.

### Uji bentuk fungsi dan ketahanan HC3

| Pemeriksaan | Statistik | p | Kesimpulan terbatas |
|---|---:|---:|---|
| Ramsey RESET OLS, power 2 | F=25,4687 | 7,51×10⁻⁷ | Sinyal misspecification |
| Ramsey RESET OLS, power 3 | F=13,4450 | 2,46×10⁻⁶ | Sinyal misspecification |
| Wald HC3 bersama untuk tambahan fitted² dan fitted³ | F(2,323)=25,6108 | 4,74×10⁻¹¹ | Sinyal tetap kuat dengan kovarians robust |
| Empat suku kuadratik yang ditentukan sebelumnya (OLS) | F(4,321)=1,3935 | 0,2359 | Tidak signifikan bersama |
| Empat suku kuadratik yang ditentukan sebelumnya (Wald HC3) | F(4,321)=1,2927 | 0,2727 | Tidak signifikan bersama |

Hasil ini berarti:
1. RESET memberi sinyal kemungkinan salah spesifikasi bentuk fungsi atau variabel yang tidak tercakup.
2. Empat suku kuadratik sederhana untuk X1, X2, X3, dan M tidak memperoleh dukungan bersama dari uji OLS maupun HC3.
3. Ketidaksignifikanan blok kuadratik tidak membatalkan RESET, karena kedua prosedur menguji bentuk alternatif yang berbeda.
4. HC3 membantu inferensi yang lebih tahan terhadap heteroskedastisitas, tetapi tidak memperbaiki bentuk fungsi yang salah.
5. Tidak ada bentuk fungsi baru yang dipilih dari pencarian spesifikasi demi signifikansi. Model utama dipertahankan untuk transparansi, dan sinyal RESET harus dijelaskan sebagai keterbatasan sampai ada spesifikasi alternatif yang dibenarkan teori dan disetujui pembimbing.

Grafik kerja untuk penelaahan:
- `/mnt/data/residual_vs_fitted_model2.png`
- `/mnt/data/partial_residuals_model2.png`

Kedua gambar merupakan diagnostik agregat N=333 dan tidak menampilkan identitas atau baris data responden.
