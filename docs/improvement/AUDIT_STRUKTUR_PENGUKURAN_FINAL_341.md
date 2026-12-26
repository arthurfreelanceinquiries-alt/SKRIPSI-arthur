# Audit Struktur Pengukuran — Ekspor Final 341 / N=333

- **Tanggal:** 26 Desember 2026
- **Input SHA-256:** `3967c4fa9f03f537b96c16666ea980f97c2bab02e582db29435a658ed0331204`
- **Sampel:** 333 respons lengkap, 27 butir Likert
- **Status:** pemeriksaan eksploratif; bukan CFA dan bukan konfirmasi validitas konstruk.

## 1. Koreksi metodologis yang diperlukan

Audit skrip lama `execution/analyze_bab4.py` menemukan bahwa prosedur yang sebelumnya disebut “EFA lima faktor” sebenarnya mengekstrak lima principal components dari matriks korelasi dan memutar komponen dengan Varimax. Itu adalah **PCA**, bukan common-factor EFA.

Audit juga menemukan bahwa angka yang sebelumnya diberi label AVE dihitung sebagai rata-rata kuadrat loading komponen utama pertama per konstruk. Prosedur ini bukan perhitungan AVE dari CFA/PLS measurement model. Karena itu:
- label “EFA 5 faktor (PCA + Varimax)” dikoreksi menjadi “PCA 5 komponen + Varimax”;
- klaim AVE dan Fornell–Larcker dihapus dari naskah;
- angka loading PC1 per konstruk tidak lagi ditafsirkan sebagai bukti validitas konvergen;
- rasio antarbutir yang sebelumnya disebut HTMT kini disebut **rasio HTMT-like berbasis korelasi absolut** dan hanya digunakan sebagai ringkasan eksploratif, bukan bukti validitas diskriminan.

## 2. PCA, KMO, dan Bartlett

Pada N=333 dan 27 butir:
- KMO = 0,9273.
- Bartlett `χ²(351) = 6403,61; p < 0,001`.
- PCA menghasilkan lima eigenvalue pertama: 8,7064; 3,5898; 3,3253; 3,1078; 1,2097.
- Lima komponen PCA dengan Varimax menjelaskan 73,85% varians total; loading komponen utama yang ditampilkan dalam matriks lama berkisar 0,7376–0,8658 dan cross-loading absolut maksimum 0,3017.

PCA ini tetap dapat dilaporkan sebagai reduksi komponen eksploratif. KMO/Bartlett menunjukkan matriks layak untuk pemeriksaan faktor lebih lanjut, tetapi tidak membuktikan validitas konstruk.

## 3. Analisis paralel

Analisis paralel dilakukan dengan 2.000 permutasi independen pada setiap butir, mempertahankan distribusi marginal empiris setiap item. Retensi dibandingkan dengan persentil ke-95 eigenvalue dari matriks acak.

| Peringkat | Eigenvalue observasi | Persentil 95 acak | Retensi |
|---:|---:|---:|---|
| 1 | 8,7064 | 1,6476 | Ya |
| 2 | 3,5898 | 1,5376 | Ya |
| 3 | 3,3253 | 1,4671 | Ya |
| 4 | 3,1078 | 1,4060 | Ya |
| 5 | 1,2097 | 1,3525 | Tidak |
| 6 | 0,4958 | 1,3053 | Tidak |

Analisis paralel menyarankan **empat faktor**, bukan lima. Ini merupakan bukti bahwa pemilihan lima faktor tidak robust jika hanya didasarkan pada aturan Kaiser (eigenvalue >1). Analisis paralel adalah alat bantu retensi, bukan keputusan otomatis; teori tetap perlu dipertimbangkan. Namun, perbedaan ini wajib dilaporkan.

## 4. PAF lima faktor dengan rotasi oblique Promax

PAF menggunakan communalities awal SMC dan iterasi sampai konvergen (15 iterasi; delta maksimum 4,73×10⁻⁸), kemudian rotasi Promax (power=4). Lima faktor dipaksakan agar dapat dibandingkan dengan model konstruk teoritis yang dirancang peneliti.

| Konstruk | Loading primer | Cross-loading absolut maksimum |
|---|---:|---:|
| Y — Impulsive Buying | 0,7500–0,8583 | 0,0688 |
| X1 — Hedonic Motivation | 0,7775–0,8639 | 0,0776 |
| X2 — Desire for Completeness | 0,7948–0,8454 | 0,1038 |
| X3 — Speculative Motive | 0,7927–0,8125 | 0,0917 |
| M — Self-Control | 0,7641–0,8456 | 0,1090 |

Rerata komunalitas solusi lima faktor adalah 0,6790 (rentang 0,5966–0,7282). Solusi lima faktor yang dipaksakan memperlihatkan pola loading utama yang kuat dan cross-loading rendah. Akan tetapi, korelasi antarfaktor oblique menunjukkan:
- Y–X1 = 0,5775
- Y–X2 = 0,1415
- Y–X3 = 0,3626
- Y–M = −0,5639

Dengan demikian, struktur lima faktor tidak dapat disimpulkan terpisah sempurna; faktor Y berhubungan cukup erat dengan X1 dan M.

## 5. Sensitivitas PAF empat faktor

Pada solusi PAF empat faktor dengan Promax, asosiasi absolut rata-rata konstruk dengan faktor hasil rotasi adalah:

| Konstruk teoritis | F1 | F2 | F3 | F4 | Faktor terkuat |
|---|---:|---:|---:|---:|---:|
| Y | 0,4907 | 0,0743 | 0,1639 | 0,3212 | F1 |
| X1 | 0,8870 | 0,0577 | 0,1188 | 0,1615 | F1 |
| X2 | 0,0468 | 0,8043 | 0,0394 | 0,0473 | F2 |
| X3 | 0,0817 | 0,0328 | 0,8399 | 0,0861 | F3 |
| M | 0,1030 | 0,0453 | 0,0821 | 0,8701 | F4 |

Dengan aturan pengaitan konstruk ke faktor berdasarkan rerata muatan absolut tertinggi, Y dan X1 sama-sama paling kuat berasosiasi dengan faktor pertama pada solusi empat faktor. Namun, item Y memiliki muatan utama pada faktor tersebut sebesar 0,4736–0,5098 dan cross-loading maksimum hingga 0,3525; item X1 memiliki muatan utama 0,8202–0,9264. Jadi, hasil ini **tidak membuktikan Y dan X1 identik**, tetapi menunjukkan bahwa pemisahan item Y kurang bersih pada alternatif retensi empat faktor. Implikasinya, hasil hubungan X1 terhadap Y (H1) harus ditafsirkan dengan kehati-hatian pengukuran yang lebih besar.

## 6. Rasio antarbutir HTMT-like dan korelasi konstruk

Matriks yang dipertahankan pada Tabel 4.8 menunjukkan korelasi Pearson antarskor konstruk pada segitiga bawah dan rasio HTMT-like berbasis korelasi absolut antarbutir pada segitiga atas. Rasio maksimum 0,5995 terjadi pada pasangan Y–X1; Y–M sebesar 0,5844.

Karena perhitungan lama memakai nilai absolut dan tidak dibangun sebagai bagian dari model pengukuran konfirmatori, rasio ini tidak boleh dijadikan dasar klaim “validitas diskriminan terpenuhi” atau disamakan dengan hasil CFA. Naskah menyatakannya sebagai diagnostik deskriptif eksploratif saja.

## 7. Implikasi terhadap penulisan dan interpretasi

1. Klaim AVE dan Fornell–Larcker dihentikan karena prosedur sebelumnya tidak mengestimasi keduanya secara sah.
2. Istilah EFA pada hasil lama diganti menjadi PCA jika merujuk pada ekstraksi komponen utama.
3. Hasil PAF-Promax lima faktor dan analisis paralel dilaporkan berdampingan, termasuk hasil empat faktor yang menggabungkan Y dengan X1.
4. Hindari menyatakan instrumen telah tervalidasi penuh. Reliabilitas alpha tinggi menunjukkan konsistensi internal, bukan validitas isi/konstruk.
5. Bahas potensi tumpang tindih konseptual Y–X1 dan Y–M, terutama karena semua konstruk diukur dalam satu kuesioner laporan diri.
6. Pertimbangkan CFA dengan spesifikasi teori yang dipra-registrasi atau pada sampel independen/baru; jangan memilih jumlah faktor atau menghapus butir hanya untuk memperbaiki signifikansi.
7. Tidak ada perubahan data mentah, skor komposit utama, jumlah sampel, ataupun hasil MRA akibat audit ini.

## 8. Status

- [x] Identifikasi salah label PCA sebagai EFA.
- [x] Identifikasi AVE PC1 sebagai prosedur yang tidak sah untuk klaim AVE.
- [x] Analisis paralel 2.000 permutasi.
- [x] PAF-Promax lima faktor.
- [x] Sensitivitas PAF-Promax empat faktor.
- [x] Revisi naskah untuk menarik klaim AVE/Fornell–Larcker dan memperjelas batas interpretasi.
- [ ] Sign-off dosen pembimbing atas interpretasi jumlah faktor.
- [ ] Jika memungkinkan, pengujian CFA pada data/sampel independen.
- [ ] Re-audit format akhir setelah seluruh isi Bab IV/V dan lampiran tersinkronisasi.

**Kesimpulan audit:** reliabilitas internal dan pola PAF lima faktor cukup kuat, tetapi analisis paralel menyarankan empat faktor dan solusi empat faktor menggabungkan Y dengan X1. Maka validitas diskriminan antar konstruk belum dapat dinyatakan terkonfirmasi. Ini adalah keterbatasan substantif yang harus diakui, bukan disembunyikan.
