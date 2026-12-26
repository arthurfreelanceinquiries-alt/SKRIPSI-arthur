# LAPORAN AUDIT AKADEMIK SKRIPSI

**Objek audit:** Naskah skripsi pada repositori `SKRIPSI-arthur`  
**Repositori:** https://github.com/arthurfreelanceinquiries-alt/SKRIPSI-arthur  
**Versi yang diperiksa:** commit `6ce6ff04119e33cf2da67c61a544403e6bd9eaf3`  
**Peran penelaah:** Penguji/auditor akademik skripsi S1 Manajemen, FEB UKRIDA  
**Status dokumen:** Audit akademik dan metodologis; bukan penyuntingan repositori dan bukan pengesahan kelayakan oleh institusi.

---

## 1. Putusan umum

### Nilai audit: **5,5/10**

Naskah sudah memiliki struktur penelitian yang relatif lengkap, topik yang aktual, data empiris, pengujian moderasi, pembahasan hasil, keterbatasan, dan lampiran instrumen. Secara komputasional, angka-angka utama yang diberikan sebagai angka kanonis konsisten dengan hasil yang dilaporkan dalam naskah.

Namun, naskah **belum aman untuk langsung diajukan ke sidang akhir tanpa revisi substantif**. Masalah terbesarnya bukan sekadar tata bahasa atau format, melainkan ketepatan landasan teori untuk variabel *set-completion desire*, validitas konseptual instrumen, penanganan respons yang kontradiktif, interpretasi hasil yang terlalu jauh, dan peringatan spesifikasi model yang belum dituntaskan.

Kesimpulan audit: naskah dapat menjadi dasar skripsi yang layak setelah revisi intensif, tetapi beberapa klaim teoretis dan metodologis perlu diperbaiki sebelum hasilnya dipertahankan di hadapan penguji.

### Ringkasan kekuatan

1. Alur Bab I–V dan lampiran telah tersedia.
2. Hipotesis, model moderasi, koefisien regresi, uji *simple slopes*, serta keputusan hipotesis disajikan.
3. Penulis telah membedakan sampel utama `N=333` dan analisis sensitivitas `N=303`.
4. Penulis melaporkan reliabilitas, normalitas, multikolinearitas, heteroskedastisitas, dan beberapa pemeriksaan spesifikasi.
5. Daftar pustaka memiliki kecocokan yang baik dengan sitasi dalam teks.

### Ringkasan risiko utama

1. Gao et al. (2014) digunakan untuk menopang gagasan bahwa keinginan melengkapi koleksi meningkat ketika koleksi hampir selesai, padahal temuan yang dirujuk lebih berfokus pada kapan seseorang mulai mengadopsi tujuan koleksi setelah memiliki sejumlah barang.
2. Beberapa item variabel *impulsive buying* (Y) dan *self-control* (M) memiliki isi yang sangat berdekatan atau berlawanan secara langsung. Ini berisiko menghasilkan korelasi negatif dan interaksi yang sebagian berasal dari kemiripan redaksi.
3. Variabel *speculative motive* (X3) disusun sendiri, tetapi bukti pengembangan dan validitas isi instrumennya belum dijelaskan memadai.
4. Uji Ramsey RESET signifikan pada model yang dilaporkan. Ini merupakan sinyal kemungkinan salah spesifikasi atau bentuk fungsi yang belum tertangkap; belum cukup dijawab dengan HC3, WLS, atau uji blok kuadratik yang tidak signifikan.
5. Tiga puluh respons dengan kontradiksi S4–P4 dimasukkan ke sampel utama `N=333`, meskipun analisis sensitivitas `N=303` juga dilakukan. Keputusan mempertahankan 30 respons tersebut harus dibela secara lebih kuat.

---

## 2. Ruang lingkup dan batas audit

Audit dilakukan terhadap naskah LaTeX dan berkas bibliografi yang berada pada commit di atas. Pemeriksaan mencakup struktur naskah dari bagian awal, Bab I sampai Bab V, tabel dan uraian hasil, lampiran instrumen, konsistensi sitasi, serta kesesuaian sejumlah landasan teori dengan abstrak atau sumber rujukan yang berhasil diperiksa.

Pemeriksaan bibliografi menemukan 56 kunci sitasi unik di dalam naskah dan 56 entri bibliografi. Tidak ditemukan kunci sitasi yang tidak memiliki entri, entri yang tidak pernah disitasi, atau kunci duplikat.

**Batas penting audit:**

- Angka-angka utama yang disebut sebagai angka kanonis oleh penulis dipakai sebagai basis verifikasi konsistensi. Audit ini tidak mengklaim telah mengakses ulang seluruh data mentah dan menjalankan ulang seluruh model statistik dari awal.
- Statistik yang tidak termasuk dalam angka kanonis—misalnya hasil rinci analisis sensitivitas `N=303`, item-level validity pilot, atau beberapa diagnostik tambahan—tidak dapat dinyatakan telah diverifikasi secara independen hanya berdasarkan ringkasan angka yang tersedia.
- Seluruh 56 entri bibliografi telah diperiksa dari sisi kecocokan kunci dengan sitasi, tetapi tidak seluruh artikel sumber dibaca lengkap. Pemeriksaan kesesuaian isi dilakukan pada sumber yang relevan dengan persoalan utama dan sumber yang berhasil ditelusuri.
- Audit ini menilai naskah dan argumentasi akademik. Audit tidak mengesahkan keaslian data, proses pengumpulan data, izin etik, ataupun kepatuhan institusional yang memerlukan dokumen pendukung.

---

## 3. Angka kanonis dan konsistensi hasil utama

Angka berikut adalah angka kanonis yang diberikan penulis dan dipakai sebagai acuan untuk memeriksa apakah angka hasil dalam naskah konsisten.

### 3.1 Alur sampel

| Tahapan | Jumlah | Catatan |
|---|---:|---|
| Respons mentah | 341 | Data awal yang terkumpul |
| Dikeluarkan pada tahap screening | 8 | Dikeluarkan sebelum sampel utama |
| Sampel utama | **333** | Termasuk 30 respons dengan kontradiksi S4–P4 |
| Sampel sensitivitas | **303** | Sampel utama setelah 30 respons kontradiktif dikeluarkan |
| Pilot | 30 | Nilai pilot dilaporkan terpisah untuk reliabilitas, tetapi respons pilot juga masuk ke `N=333` menurut rancangan naskah |

### 3.2 Reliabilitas Cronbach's Alpha

| Konstruk | Alpha pilot (N=30) | Alpha sampel utama (N=333) |
|---|---:|---:|
| Y – Impulsive Buying | 0,9129 | 0,9329 |
| X1 – Hedonic Shopping Motivation | 0,9213 | 0,9161 |
| X2 – Set-Completion Desire | 0,9232 | 0,9129 |
| X3 – Speculative Motive | 0,9255 | 0,8994 |
| M – Self-Control | 0,9306 | 0,9220 |

Seluruh nilai alpha berada pada tingkat yang lazim dianggap tinggi. Akan tetapi, **reliabilitas bukan bukti validitas konstruk**. Alpha yang tinggi tidak otomatis membuktikan bahwa item benar-benar mengukur konstruk yang dimaksud, apalagi bila terdapat item yang terlalu mirip atau berulang secara semantik.

### 3.3 Diagnostik dan pemeriksaan model

| Pemeriksaan | Hasil kanonis | Pembacaan audit |
|---|---:|---|
| Shapiro–Wilk | W=0,9928; p=0,1126 | Tidak ada bukti kuat menolak normalitas berdasarkan uji ini |
| Kolmogorov–Smirnov Lilliefors | D=0,0268; p=0,8650 | Tidak ada bukti kuat menolak normalitas berdasarkan uji ini |
| VIF M1 | 1,0442–1,0789 | Tidak menunjukkan masalah multikolinearitas yang berarti |
| VIF M2 | 1,0456–1,0921 | Tidak menunjukkan masalah multikolinearitas yang berarti |
| Glejser M1 | F(4,328)=0,8358; p=0,5032 | Tidak ada bukti heteroskedastisitas berdasarkan uji tersebut |
| Blok kuadratik | ΔR²=0,0058; F OLS=1,3935; p=0,2359 | Blok kuadratik tidak signifikan berdasarkan pengujian ini |
| Blok kuadratik, HC3 | F=1,2927; p=0,2727 | Kesimpulan tetap tidak signifikan dengan koreksi HC3 |

### 3.4 Hasil Moderated Regression Analysis

| Statistik | Model 1 | Model 2 |
|---|---:|---:|
| R² | 0,5539 | 0,6589 |
| Adjusted R² | 0,5485 | 0,6515 |
| F model | F(4,328)=101,8243; p<0,001 | F(7,325)=89,6681; p<0,001 |
| Penambahan interaksi | – | ΔR²=0,1049; F(3,325)=33,3227; p<0,001 |

Catatan: selisih R² yang tampil setelah pembulatan adalah `0,6589 - 0,5539 = 0,1050`, sedangkan ΔR² kanonis adalah `0,1049`. Hal ini dapat terjadi karena perhitungan ΔR² menggunakan nilai R² yang belum dibulatkan. Pastikan angka yang dipakai berasal dari presisi penuh dan pembulatan tabel konsisten.

### 3.5 Koefisien dan keputusan hipotesis

| Hipotesis | Koefisien | t OLS | p OLS | t HC3 | p HC3 | Keputusan |
|---|---:|---:|---:|---:|---:|---|
| H1: X1 → Y | 0,4665 | 13,4226 | <0,001 | 12,0964 | <0,001 | Didukung |
| H2: X2 → Y | -0,0132 | -0,3747 | 0,7081 | -0,3991 | 0,6898 | Tidak didukung |
| H3: X3 → Y | 0,3145 | 8,6515 | <0,001 | 7,8249 | <0,001 | Didukung |
| H4: X1×M → Y | -0,1589 | -3,9122 | 0,000111 | -4,2771 | 0,000019 | Didukung; hubungan melemah ketika M meningkat |
| H5: X2×M → Y | -0,0318 | -0,7341 | 0,4634 | -0,8302 | 0,4064 | Tidak didukung |
| H6: X3×M → Y | -0,3424 | -8,4429 | <0,001 | -7,9440 | <0,001 | Didukung; hubungan melemah ketika M meningkat |

### 3.6 Simple slopes

| Prediktor | Level M | Slope | p | Kesimpulan |
|---|---|---:|---:|---|
| X1 | Rendah (-1 SD) | 0,6020 | <0,001 | Signifikan |
| X1 | Rata-rata | 0,4665 | <0,001 | Signifikan |
| X1 | Tinggi (+1 SD) | 0,3311 | <0,001 | Signifikan |
| X2 | Rendah (-1 SD) | 0,0139 | 0,7888 | Tidak signifikan |
| X2 | Rata-rata | -0,0132 | 0,7081 | Tidak signifikan |
| X2 | Tinggi (+1 SD) | -0,0403 | 0,4233 | Tidak signifikan |
| X3 | Rendah (-1 SD) | 0,6063 | <0,001 | Signifikan |
| X3 | Rata-rata | 0,3145 | <0,001 | Signifikan |
| X3 | Tinggi (+1 SD) | 0,0228 | 0,6239 OLS; 0,6174 HC3 | Tidak signifikan |

**Interpretasi yang tepat:** pada tingkat self-control tinggi, kemiringan hubungan X3–Y tidak lagi signifikan secara statistik pada titik +1 SD. Hal tersebut bukan bukti bahwa self-control secara pasti menghilangkan atau menetralkan motif spekulatif, dan bukan bukti bahwa efek populasi tepat sama dengan nol.

---

## 4. Statistik yang belum dapat diverifikasi secara independen

Angka berikut muncul atau dibahas dalam naskah, tetapi tidak termasuk dalam kumpulan angka kanonis yang diberikan untuk audit. Angka tersebut tidak otomatis salah; statusnya adalah **belum diverifikasi secara independen dalam audit ini**.

| Angka/analisis | Status audit | Hal yang perlu disediakan atau diperiksa |
|---|---|---|
| Koefisien, p-value, dan ukuran efek lengkap untuk sensitivitas N=303 | Belum diverifikasi | Tabel output lengkap dan skrip analisis untuk N=303 |
| Rentang alpha pada N=303 yang disebut dalam naskah | Belum diverifikasi | Perhitungan ulang dari data bersih N=303 |
| Uji validitas item pilot | Belum diverifikasi | Korelasi item-total, corrected item-total correlation, kriteria keputusan, dan tabel per item |
| AVE dan Fornell–Larcker | Belum diverifikasi | Definisi model pengukuran, formula, loading, dan perhitungan per konstruk |
| HTMT | Belum diverifikasi | Matriks HTMT lengkap, batas yang digunakan, dan dasar penetapan batas |
| EFA lima faktor, Varimax, total variance 73,85% | Belum diverifikasi | KMO, Bartlett, metode ekstraksi, eigenvalue, dasar retensi faktor, dan matriks loading lengkap |
| Harman single-factor test | Belum diverifikasi | Prosedur rinci, jumlah faktor, jenis ekstraksi, serta keterbatasan interpretasinya |
| Breusch–Pagan p=0,656 dan Glejser 7-prediktor p=0,716 | Belum diverifikasi dengan angka kanonis | Tegaskan persamaan yang diuji, jumlah prediktor, residual, dan model mana yang dimaksud |
| Ramsey RESET untuk kedua model | Nilai di naskah perlu dipertahankan sebagai temuan diagnostik; belum termasuk angka kanonis | Lampirkan output/skrip dan jelaskan konsekuensi signifikansinya |
| WLS dan hasil robust lainnya | Belum diverifikasi | Rumus bobot, estimasi varians, prosedur pemilihan bobot, standard error, dan output lengkap |

Perlu dibedakan antara “belum diverifikasi” dan “salah”. Jangan mengubah angka hanya karena belum terverifikasi; sediakan jejak analisis agar pembaca dan penguji dapat mereproduksinya.

---

# 5. Temuan kritis (KR)

Temuan dalam bagian ini berpotensi memengaruhi validitas argumen inti, pengukuran, atau kesimpulan penelitian. Prioritas revisinya paling tinggi.

## KR-01 — Landasan Gao et al. (2014) tidak sepenuhnya mendukung klaim *set-completion desire*

**Masalah:** Naskah menggunakan Gao et al. (2014) untuk mendukung argumen bahwa keinginan membeli meningkat ketika koleksi semakin mendekati lengkap. Namun, abstrak sumber yang ditelusuri lebih berfokus pada jumlah kepemilikan awal atau titik ketika seseorang mulai mengadopsi tujuan untuk mengoleksi setelah memiliki sejumlah item. Itu tidak sama dengan bukti bahwa dorongan membeli meningkat secara monoton saat seseorang hampir menyelesaikan satu set.

**Mengapa penting:** X2 merupakan variabel utama dalam model dan menjadi dasar H2 serta H5. Bila teori inti tidak benar-benar menopang definisi konstruk dan hipotesis, hasil statistik yang baik tidak dapat memperbaiki ketidaktepatan landasan konseptual.

**Perbaikan yang disarankan:**

1. Periksa ulang teori tentang *goal-gradient effect*, *collection completion*, *endowed progress*, dan *goal proximity*.
2. Bedakan tiga hal: mulai mengadopsi tujuan koleksi, semakin termotivasi ketika mendekati tujuan, dan membeli untuk melengkapi set tertentu. Ketiganya berkaitan, tetapi tidak identik.
3. Definisikan set secara operasional: apakah satu ekspansi resmi, satu subset kartu, satu binder, satu karakter/rarity, atau tujuan koleksi personal?
4. Jelaskan mengapa responden yang membeli booster pack dianggap memiliki tujuan koleksi. Pembelian booster saja tidak membuktikan bahwa pembeli sedang mengejar set completion.
5. Bila teori yang paling cocok tidak ditemukan, turunkan klaim dan nyatakan X2 sebagai persepsi/keinginan melengkapi koleksi sesuai definisi item yang benar-benar diukur.

**Risiko saat sidang:** Penguji dapat meminta penulis menjelaskan bagian spesifik dari Gao yang menunjukkan bahwa dorongan membeli meningkat ketika set hampir lengkap. Penulis harus mampu membedakan isi temuan sumber dengan interpretasi penulis sendiri.

## KR-02 — Tumpang tindih semantik antara item Y (*impulsive buying*) dan M (*self-control*)

**Masalah:** Ada beberapa item yang secara isi sangat berdekatan atau berlawanan secara langsung.

Contoh yang diperiksa:

- Y2: “Saya tidak mempertimbangkan dampak keuangan saat membeli ...” berdekatan secara konseptual dengan M2: “Saya terbiasa mempertimbangkan konsekuensi keuangan sebelum bertransaksi.”
- Y6: “Saya sulit menahan keinginan membeli ...” berlawanan langsung dengan M3: “Saya mampu menahan dorongan untuk membeli secara spontan.”
- Y5 tentang kegembiraan/emosi pembelian berpotensi tumpang tindih dengan item X1_1 mengenai sensasi atau kegembiraan *unboxing*.

**Mengapa penting:** Interaksi negatif M terhadap hubungan X1–Y dan X3–Y dapat sebagian dipengaruhi oleh kedekatan semantik antara ukuran self-control dan ukuran impulsive buying. Korelasi negatif Y–M yang kuat tidak otomatis membuktikan hubungan dua konstruk yang terpisah apabila itemnya hampir mengukur perilaku yang sama dalam arah berlawanan.

**Perbaikan yang disarankan:**

1. Buat tabel *item-to-construct mapping* berisi konstruk, definisi, sumber, item, dimensi, dan alasan item dipertahankan.
2. Jelaskan secara eksplisit mengapa Y2/Y6 dan M2/M3 bukan pengukuran yang redundan.
3. Pertimbangkan pengujian validitas diskriminan di tingkat item dan konstruk, tetapi jangan menganggap HTMT saja dapat menyelesaikan masalah semantik.
4. Untuk penelitian lanjutan, revisi item agar self-control lebih menekankan kapasitas pengaturan diri secara umum, sedangkan impulsive buying menekankan karakter keputusan pembelian aktual/spontan.
5. Hindari membuat klaim bahwa model membuktikan peran moderator yang sepenuhnya independen sebelum isu tumpang tindih ini dijawab.

**Catatan:** Jika data sudah dikumpulkan, jangan mengubah redaksi instrumen secara retrospektif atau menghapus item semata-mata untuk mendapatkan hasil yang lebih baik. Laporkan persoalan ini sebagai keterbatasan dan berikan analisis tambahan yang transparan bila memang layak.

## KR-03 — Validitas isi dan pengembangan instrumen X3 belum cukup dibuktikan

**Masalah:** Lima item X3 (*speculative motive*) merupakan item yang dikembangkan sendiri. Naskah menyebutkan bahwa item disusun penulis, tetapi prosedur untuk memastikan kelayakan isi dan pemahaman responden belum dijelaskan memadai.

**Mengapa penting:** X3 tampak mencakup beberapa gagasan: motif mencari keuntungan, sikap terhadap kartu sebagai aset, likuiditas atau kemudahan menjual kembali, grading, dan ekspektasi kenaikan nilai. Gagasan tersebut mungkin berhubungan, tetapi belum tentu membentuk satu konstruk reflektif yang seragam.

**Perbaikan yang disarankan:**

1. Tambahkan definisi konseptual dan definisi operasional yang membedakan motif spekulatif dari investasi rasional, minat koleksi, dan persepsi nilai.
2. Jelaskan proses pembuatan item: literatur awal, telaah ahli, uji keterbacaan, *cognitive interview*, atau prosedur lain yang benar-benar dilakukan.
3. Tampilkan pemetaan setiap item ke dimensi yang hendak diukur.
4. Jelaskan apakah seluruh item diasumsikan sebagai indikator satu konstruk reflektif. Bila item mencakup aspek yang berbeda, berikan justifikasi teoritis terhadap agregasinya.
5. Nyatakan keterbatasan bahwa alpha 0,8994 hanya menunjukkan konsistensi internal, bukan membuktikan validitas konstruk.
6. Jangan mengklaim validitas isi telah dilakukan bila tidak ada dokumentasi prosesnya.

## KR-04 — Ramsey RESET signifikan: spesifikasi model masih perlu diselidiki

**Masalah:** Naskah melaporkan Ramsey RESET signifikan pada model yang diuji, dengan nilai yang disebut dalam naskah sekitar F(1,327)=31,3602; p<0,001 untuk Model 1 dan F(1,324)=25,4687; p<0,001 untuk Model 2.

**Mengapa penting:** Signifikansi RESET memberi sinyal bahwa bentuk fungsi atau spesifikasi model mungkin belum memadai. Kemungkinan penyebabnya meliputi bentuk hubungan nonlinier, variabel penting yang terlewat, interaksi yang belum dimodelkan dengan tepat, atau masalah spesifikasi lain. Uji ini bukan bukti pasti bahwa model salah, tetapi tidak boleh diabaikan.

Uji blok kuadratik yang tidak signifikan tidak otomatis membatalkan sinyal RESET. Kedua uji menilai hal yang berbeda, bergantung pada bentuk fungsi dan komponen yang ditambahkan. Demikian pula:

- HC3 menyesuaikan estimasi kovarians/standard error terhadap heteroskedastisitas; HC3 tidak memperbaiki variabel yang dihilangkan atau bentuk fungsi yang salah.
- WLS dapat membantu bila struktur varians dan bobotnya ditentukan dengan tepat; WLS bukan obat umum untuk salah spesifikasi.
- Uji kuadratik yang tidak signifikan hanya menunjukkan bahwa blok kuadratik tertentu tidak menambah daya jelas secara signifikan menurut spesifikasi dan sampel yang diuji.

**Perbaikan yang disarankan:**

1. Jelaskan arti RESET dan hasilnya secara eksplisit pada Bab IV, bukan sekadar melaporkannya di tabel.
2. Tampilkan spesifikasi yang diuji, variabel dependen, prediktor, bentuk fitted values/power yang digunakan, dan derajat bebas.
3. Evaluasi kemungkinan nonlinieritas yang relevan secara teori, termasuk pemeriksaan grafik residual dan hubungan prediktor–hasil.
4. Pertimbangkan variabel kontrol yang masuk akal secara teoritis, misalnya frekuensi pembelian, lama menjadi kolektor, atau intensitas pengeluaran, hanya bila variabel tersebut memang diukur dan penggunaannya dapat dibenarkan.
5. Jangan menambah variabel atau bentuk fungsi hanya untuk mengejar p-value. Setiap perubahan model harus memiliki alasan substantif dan dilaporkan transparan.
6. Revisi kesimpulan agar mengakui bahwa hasil regresi tetap memiliki keterbatasan spesifikasi.

## KR-05 — Tiga puluh respons S4–P4 kontradiktif dimasukkan ke sampel utama

**Masalah:** Sampel utama `N=333` tetap mencakup 30 respons yang memiliki kontradiksi S4–P4. Penulis membuat analisis sensitivitas dengan mengeluarkan respons tersebut sehingga `N=303`.

**Kekuatan pendekatan:** Melaporkan hasil utama dan sensitivitas adalah langkah transparan yang lebih baik daripada menyembunyikan persoalan kualitas data.

**Masalah yang belum selesai:** Alasan substantif mengapa 30 respons tetap dipertahankan dalam model utama perlu lebih kuat. Bila dua jawaban saling bertentangan secara logis, penulis perlu menerangkan mengapa respons tersebut masih dapat dianggap layak untuk analisis utama.

**Perbaikan yang disarankan:**

1. Definisikan secara operasional apa yang disebut kontradiksi S4–P4.
2. Tampilkan aturan screening sebelum hasil dilihat, bila aturan tersebut memang telah ditentukan sebelumnya.
3. Terangkan apakah kontradiksi menunjukkan jawaban tidak valid, perubahan konteks, perbedaan interpretasi item, atau hal lain.
4. Tampilkan hasil N=333 dan N=303 berdampingan untuk koefisien, standard error, confidence interval, R², keputusan hipotesis, dan ukuran efek yang relevan.
5. Tunjukkan apakah arah, besar, dan signifikansi koefisien utama stabil.
6. Bila alasan mempertahankan 30 respons tidak kuat, pertimbangkan menjadikan N=303 sebagai sampel utama dan N=333 sebagai sensitivitas—tetapi keputusan harus didasarkan pada aturan kualitas data yang dapat dipertanggungjawabkan, bukan pada hasil mana yang lebih menguntungkan.

---

# 6. Temuan mayor (MJ)

## MJ-01 — Populasi “infinite/unknown” perlu dirumuskan dengan tepat

Naskah menyebut populasi sebagai tidak terbatas/tidak diketahui. Bila yang dimaksud adalah jumlah konsumen yang memenuhi kriteria tidak tersedia atau tidak dapat ditentukan, gunakan istilah **ukuran populasi tidak diketahui**. Populasi tidak otomatis tak terhingga secara matematis.

## MJ-02 — Klaim “distribusi secara proporsional” tidak cocok dengan purposive sampling

Naskah menggunakan purposive sampling, tetapi juga menyebut distribusi responden secara proporsional. Klaim proporsional memerlukan dasar strata, kuota, kerangka populasi, dan target distribusi yang jelas. Jika prosedur itu tidak ada, ubah menjadi uraian penyebaran kuesioner pada kelompok atau kanal yang dijangkau, tanpa menyebut proporsional.

## MJ-03 — Rumus ukuran sampel dan klaim power perlu dipisahkan

Naskah membahas aturan Green/Cohen dan menyatakan ukuran minimum 111 serta power 0,80 dengan ukuran efek menengah `f²=0,15`. Aturan praktis ukuran sampel tidak sama dengan *a priori power analysis* yang benar-benar dihitung untuk model dan hipotesis spesifik.

Dengan tujuh prediktor dalam model akhir, kebutuhan sampel sebaiknya dihitung berdasarkan pengujian yang paling penting, terutama tiga interaksi moderasi. Jelaskan asumsi ukuran efek, alpha, power, jumlah prediktor, dan perangkat/perhitungan yang dipakai. Jangan menyatakan power 0,80 telah dijamin hanya karena ukuran sampel melewati aturan praktis.

## MJ-04 — Penggabungan pilot N=30 ke sampel utama harus dibenarkan

Pilot berjumlah 30 dan respons pilot turut masuk ke N=333. Ini dapat diterima dalam kondisi tertentu, misalnya kuesioner tidak berubah setelah pilot, prosedur dan kriteria inklusi sama, serta penggabungan tersebut direncanakan dan dapat dipertanggungjawabkan. Jika ada revisi redaksi, urutan, atau prosedur sesudah pilot, respons pilot mungkin tidak sebanding dengan respons utama.

Naskah harus menjelaskan:

- apakah ada perubahan item setelah pilot;
- apakah instrumen dan alur pengisian identik;
- apakah responden pilot memenuhi kriteria sampel utama;
- apakah pilot dilakukan sebelum atau selama pengumpulan utama;
- apa dasar metodologis menggabungkan respons tersebut.

## MJ-05 — Kriteria responden usia 17 tahun dan penggunaan KTP membutuhkan penjelasan etik

Kelayakan usia 17 tahun dan kepemilikan KTP tidak otomatis menjawab seluruh persoalan persetujuan partisipasi. Naskah perlu menjelaskan informasi yang diberikan kepada responden, persetujuan partisipasi, kerahasiaan data, hak untuk berhenti, dan ketentuan institusi terkait responden yang belum dewasa menurut aturan yang berlaku.

Jangan menyatakan telah mengikuti prosedur etik tertentu jika tidak ada persetujuan atau dokumen yang mendukungnya. Jika tidak ada penelaahan etik formal, jelaskan secara jujur prosedur yang benar-benar diterapkan.

## MJ-06 — Model S-O-R digunakan sebagian, bukan diuji secara utuh

Kerangka S-O-R dapat membantu menjelaskan bagaimana stimulus atau kondisi internal terkait dengan respons pembelian. Namun, variabel penelitian yang diukur tampaknya berfokus pada motif/motivasi dan self-control dalam kaitannya dengan impulsive buying; komponen stimulus dan organism dalam model klasik tidak seluruhnya dioperasionalkan secara terpisah.

Oleh karena itu, sebut S-O-R sebagai **kerangka interpretatif** atau lensa konseptual bila memang demikian. Hindari mengklaim bahwa keseluruhan mekanisme S-O-R telah diuji jika komponen teorinya tidak diukur.

## MJ-07 — Klaim “pengaruh” perlu dibatasi oleh desain cross-sectional

Desain survei cross-sectional observasional tidak cukup untuk membuktikan sebab-akibat. Variabel dapat berhubungan secara statistik, tetapi urutan waktu, kausalitas, dan pengaruh variabel perancu tidak dapat dipastikan hanya dari regresi satu waktu.

Judul, rumusan masalah, tujuan, hipotesis, dan kesimpulan boleh mengikuti konvensi akademik “pengaruh”, tetapi naskah wajib menjelaskan bahwa istilah tersebut merujuk pada hubungan/prediksi statistik dalam desain observasional, bukan bukti kausal yang definitif.

## MJ-08 — Tidak ada variabel kontrol yang memadai untuk perbedaan profil pembeli

Profil responden menunjukkan variasi kanal pembelian. Kanal marketplace menjadi kanal terbesar (27,93%), diikuti LGS (20,12%), kategori lainnya (20,12%), minimarket/toko buku (17,12%), dan COD (14,71%). Namun, kanal pembelian tidak tampak masuk ke model MRA sebagai variabel kontrol.

Ketiadaan kontrol bukan otomatis kesalahan; variabel kontrol harus ditentukan berdasarkan teori dan ketersediaan pengukuran. Tetapi perbedaan kanal, pengalaman koleksi, dan intensitas pembelian dapat relevan bagi perilaku impulsif. Naskah perlu menjelaskan mengapa kontrol tertentu tidak dimasukkan dan mengakui potensi variabel yang terlewat.

Jangan menambahkan kontrol yang tidak diukur dalam data.

## MJ-09 — Tidak ada ukuran status kolektor atau tujuan set yang cukup jelas

Sampel terdiri atas pembeli booster pack, tetapi tidak terlihat ukuran yang memadai untuk membedakan kolektor aktif dari pembeli kasual. Tidak semua pembeli booster mempunyai target binder, target melengkapi set, atau koleksi jangka panjang.

Hal ini dapat menjadi salah satu kemungkinan penjelasan mengapa X2 dan interaksi X2×M tidak signifikan, tetapi **tidak boleh ditulis sebagai temuan empiris** bila status kolektor dan target koleksi tidak diukur.

Perbaiki dengan menyatakannya sebagai keterbatasan pengukuran dan rekomendasi penelitian berikutnya.

## MJ-10 — SOR dan kontribusi Manajemen Keuangan perlu diperkuat

Topik penelitian memuat motif hedonis, dorongan melengkapi koleksi, motif spekulatif, self-control, dan impulsive buying. Topik ini relevan dengan perilaku konsumen, tetapi sebagai skripsi S1 Manajemen—khususnya konteks Manajemen Keuangan—naskah perlu lebih jelas menunjukkan kontribusi ke keputusan finansial.

Perkuat pembahasan tentang:

- konsekuensi pembelian impulsif terhadap anggaran pribadi;
- kemampuan mengendalikan pengeluaran diskresioner;
- risiko menganggap kartu koleksi sebagai aset tanpa mempertimbangkan likuiditas dan volatilitas harga;
- perbedaan antara konsumsi koleksi dan keputusan investasi;
- implikasi literasi keuangan dan pengendalian pengeluaran.

Jangan mengklaim bahwa kartu Pokémon TCG merupakan instrumen investasi yang setara dengan aset keuangan formal.

## MJ-11 — Penjelasan alternatif untuk H2/H5 tidak boleh disajikan sebagai hasil penelitian

Naskah menyebut kemungkinan bahwa responden lebih memilih membeli kartu single daripada booster pack untuk melengkapi koleksi. Ini merupakan penjelasan yang masuk akal, tetapi jika preferensi membeli single card tidak diukur, penjelasan itu harus diperkenalkan sebagai hipotesis penjelas atau kemungkinan, bukan sebagai kesimpulan dari data.

## MJ-12 — Klaim lokal tentang komunitas dan pasar Pokémon TCG membutuhkan sumber langsung

Beberapa klaim tentang aktivitas komunitas lokal, Gym Battle mingguan, jumlah pemain aktif, distribusi ke banyak toko, dan kondisi pasar di Jakarta Barat membutuhkan sumber yang jelas dan bertanggal.

Sumber umum atau statistik global tidak cukup untuk membuktikan kondisi pasar lokal. Tambahkan bukti yang relevan, misalnya informasi resmi distributor, daftar toko/komunitas, pengumuman event, atau data lokal yang benar-benar mendukung setiap klaim. Jangan menyimpulkan jumlah pemain aktif dari jumlah toko atau event yang tersedia.

## MJ-13 — Penggunaan PriceCharting untuk menerangkan standar grading kurang tepat

PriceCharting merupakan panduan harga pasar yang mengumpulkan data harga/penjualan, bukan lembaga penetap standar grading kartu. Jika naskah menjelaskan standar PSA atau Beckett, gunakan dokumentasi resmi lembaga grading tersebut.

PriceCharting dapat digunakan sebagai sumber indikatif untuk harga pasar, dengan penjelasan metodologi dan tanggal pengambilan data. Ia tidak seharusnya menjadi sumber utama untuk mendefinisikan kriteria kondisi atau standar penilaian grading.

## MJ-14 — Pembahasan Sumber dan Instrumen skala perlu lebih teliti

Beberapa skala yang dirujuk merupakan skala yang dikembangkan untuk konteks dan definisi tertentu:

- Verplanken & Herabadi (2001) mengembangkan ukuran kecenderungan impulsive buying dengan aspek kognitif dan afektif. Jika penelitian menggunakan enam item adaptasi, jelaskan item yang dipilih, aspek yang diwakili, proses adaptasi, dan alasan tidak menggunakan keseluruhan skala.
- Arnold & Reynolds (2003) membahas enam dimensi motivasi belanja hedonis. Jika penelitian menggunakan lima dimensi, jelaskan alasan dimensi *value shopping* tidak dipakai dan bagaimana lima dimensi yang digunakan diadaptasi.
- Chan et al. (2017) berfokus pada pembelian impulsif daring. Sumber tersebut tidak dapat secara langsung menjadi bukti kondisi toko fisik tanpa penjelasan lintas-konteks.
- Nyrhinen et al. (2024) juga memberi dukungan dalam konteks belanja online; gunakan sebagai dukungan yang relevan tetapi jangan menganggap konteksnya identik.

## MJ-15 — Keterbatasan desain, sampling, dan generalisasi perlu lebih tegas

Purposive sampling dan survei cross-sectional membatasi generalisasi. Kesimpulan terutama berlaku untuk responden yang memenuhi kriteria dan terjangkau oleh mekanisme pengumpulan data, bukan seluruh konsumen Pokémon TCG di Jakarta Barat atau Indonesia.

Tulis batas generalisasi secara tegas. Hindari bahasa yang membuat sampel seolah-olah probabilistik atau mewakili seluruh populasi.

## MJ-16 — Beberapa sitasi belum sepenuhnya cocok dengan konteks klaim

Kecocokan sitasi perlu ditinjau secara substantif, bukan hanya mencocokkan nama penulis dan tahun.

Contoh isu yang perlu dirapikan:

- Gong et al. (2024) membahas unsur lingkungan toko, kejutan, rasa ingin tahu, dan *price consciousness*; itu tidak secara langsung membuktikan motivasi melengkapi set kartu.
- Dewi et al. (2026) membahas scarcity, uncertainty, dan FOMO; hal tersebut dapat mendukung konteks pembelian berbasis ketidakpastian, tetapi tidak identik dengan *set-completion desire*.
- Aryadi & Lingga (2024) membahas keputusan investasi terkait TCG; temuan itu tidak otomatis membuktikan perilaku impulsif membeli booster pack.
- Colline (2024) menggunakan pendekatan wawancara dengan jumlah informan kecil pada investor saham Indonesia; gunakan hanya sebagai konteks eksploratif, bukan bukti yang dapat digeneralisasi ke konsumen TCG.
- Baur et al. (2018) membahas perilaku Bitcoin, emas, dan dolar; penggunaan untuk kartu koleksi bersifat analogis dan perlu diberi batas.

Pastikan setiap sumber mendukung klaim yang tepat, pada populasi, konteks, dan variabel yang benar.

## MJ-17 — Klaim kebaruan penelitian perlu dibuat lebih terukur

Kebaruan tidak cukup dinyatakan sebagai “belum pernah diteliti” atau karena objek Pokémon TCG sedang populer. Jelaskan kontribusi spesifik melalui kombinasi konteks, konstruk, model moderasi, kelompok responden, atau implikasi yang belum dijawab studi terdahulu.

Lakukan pencarian literatur terdahulu yang cukup luas dan hindari klaim tidak ada penelitian serupa tanpa strategi pencarian yang dapat dijelaskan.

---

# 7. Temuan minor dan editorial (MN)

Temuan ini tidak selalu mengubah hasil penelitian, tetapi perlu diperbaiki agar naskah rapi, konsisten, dan profesional.

## MN-01 — Gaya bibliografi `apalike` bukan format APA 7

Naskah menggunakan `\bibliographystyle{apalike}`. Jika pedoman FEB UKRIDA mengharuskan APA edisi ke-7, gaya ini perlu diganti atau disesuaikan. Jangan menyebutnya APA 7 sebelum keluaran daftar pustaka diperiksa terhadap pedoman resmi.

## MN-02 — Metadata Statista tidak konsisten

Entri Statista yang dirujuk tampak menggunakan nama organisasi “Statista” sebagai penulis dan judul yang tidak sama dengan metadata sumber. Metadata yang ditemukan menunjukkan:

- Penulis: Katharina Buchholz.
- Judul: “The Pokémon Franchise Caught 'Em All”.
- Tanggal: 24 Februari 2021.
- Angka yang dirujuk: estimasi penjualan sepanjang masa waralaba, bukan otomatis pendapatan bersih atau laba.

Perbaiki metadata bibliografi dan gunakan istilah yang tepat, misalnya “estimated all-time sales”, bukan “all-time revenue”, bila sumber memang mengacu pada penjualan.

## MN-03 — Harga dinamis PriceCharting perlu tanggal snapshot

Jika data harga PriceCharting digunakan, harga yang tampil dapat berubah. Sebutkan tanggal akses/pengambilan data, mata uang, jenis versi kartu, kondisi kartu, serta cara membandingkan harga.

Tahun pada entri bibliografi jangan dibuat seolah-olah data bersifat statis pada 2024 bila yang dirujuk adalah halaman harga dinamis yang diakses pada 2026.

## MN-04 — Penomoran kartu Pokémon tidak bersifat universal

Contoh rentang kartu `001–150` tidak dapat diperlakukan sebagai pola umum semua set. Nomor kartu berbeda antarset dan kartu *secret rare* dapat berada di luar nomor set utama. Bila memberikan ilustrasi, gunakan satu set yang disebut jelas dan rujuk checklist resmi set tersebut.

## MN-05 — Angka ΔR² perlu ditampilkan dengan presisi konsisten

Selisih R² tampilan yang dibulatkan menghasilkan 0,1050, sementara ΔR² yang dilaporkan 0,1049. Kemungkinan berasal dari presisi internal sebelum pembulatan. Tambahkan catatan atau tampilkan presisi yang konsisten dari output asli.

## MN-06 — Jadwal B1–B6 harus dikonversi ke bulan kalender

Tabel jadwal penelitian menggunakan penanda B1–B6 pada tahun 2026 tanpa menyebut nama bulan secara eksplisit. Karena pengumpulan data disebut berlangsung 8–23 Desember 2026, jadwal harus menunjukkan bulan aktual untuk setiap B1–B6 agar pembaca dapat memahami urutan proposal, pengumpulan data, pengolahan, dan penulisan.

## MN-07 — Istilah “GAGAL memoderasi” terlalu informal

Ganti istilah pada tabel dengan “Tidak ditemukan bukti moderasi yang signifikan” atau “Hipotesis moderasi tidak didukung”. Istilah “gagal” dapat terdengar menghakimi dan kurang presisi.

## MN-08 — Kata “menetralkan” terlalu kuat

Pada X3 di tingkat self-control tinggi, slope 0,0228 tidak signifikan. Ubah klaim “self-control menetralkan speculative motive” menjadi “hubungan X3–Y tidak signifikan secara statistik pada tingkat self-control tinggi (+1 SD) dalam sampel ini”.

## MN-09 — `revisionId 00000030` tidak perlu ditonjolkan sebagai informasi ilmiah

Identitas revisi internal Google Forms tidak memberi makna substantif kepada pembaca skripsi. Hapus dari narasi utama atau pindahkan ke dokumentasi teknis internal jika memang diperlukan untuk audit jejak versi.

## MN-10 — Judul pada sampul luar dan halaman judul tidak konsisten

Sampul luar tampak tidak mencantumkan frasa “(Studi pada Konsumen di Jakarta Barat)” yang terdapat pada makro judul/halaman judul bagian dalam. Samakan seluruh halaman formal dengan judul final yang disetujui.

## MN-11 — Halaman formal masih memuat kolom kosong

Tanggal, NIDN, pembimbing kedua, dan beberapa kolom tanda tangan/penguji masih kosong. Ini dapat dimaklumi pada draft, tetapi harus diselesaikan sebelum pengumpulan final sesuai prosedur kampus.

## MN-12 — Lampiran belum cukup untuk mereplikasi proses survei

Lampiran yang tersedia memuat butir S1–S4 dan P1–P5 serta 27 item Likert, tetapi belum menyertakan seluruh dokumentasi yang diperlukan untuk menilai alur survei. Pertimbangkan menambahkan:

- halaman pengantar dan persetujuan responden;
- penjelasan privasi dan penggunaan data;
- alur pertanyaan dan logika percabangan;
- definisi kriteria inklusi/eksklusi;
- kamus data dan aturan coding;
- daftar pemeriksaan kualitas data;
- skrip analisis atau ringkasan output yang dapat direproduksi.

Pastikan tidak ada informasi pribadi responden yang dibuka dalam lampiran.

---

# 8. Catatan per bab

## Bagian awal

- Samakan judul di sampul, halaman judul, lembar pengesahan, abstrak, dan bagian lain.
- Lengkapi identitas formal dan kolom pengesahan saat masuk tahap final.
- Pastikan abstrak Indonesia dan Inggris memuat angka sampel dan hasil utama yang sama.
- Periksa kembali apakah kata “pengaruh” sudah diberi batas interpretasi sebagai hubungan statistik pada desain cross-sectional.

## Bab I — Pendahuluan

- Perkuat bukti lokal Jakarta Barat dan kondisi pasar Pokémon TCG dengan sumber bertanggal.
- Bedakan data global waralaba, data pasar kartu koleksi, dan data lokal Indonesia.
- Perjelas urgensi dari sudut Manajemen Keuangan: risiko belanja impulsif, pengelolaan pengeluaran, dan persepsi aset.
- Hindari penggunaan data harga kartu sebagai bukti bahwa kartu secara umum merupakan investasi yang menguntungkan.
- Tegaskan kesenjangan penelitian secara spesifik, bukan hanya karena objek penelitian sedang populer.

## Bab II — Tinjauan pustaka dan pengembangan hipotesis

- Revisi pemakaian Gao et al. (2014) untuk X2.
- Jelaskan dengan konsisten definisi, dimensi, indikator, dan arah pengukuran setiap konstruk.
- Periksa apakah teori yang digunakan benar-benar sesuai dengan konteks pembelian booster pack.
- Bedakan motif spekulatif dari investasi dan minat koleksi.
- Tinjau kesesuaian studi terdahulu pada konteks daring/luring, objek, populasi, dan variabel.
- Jelaskan alasan lima dimensi hedonic shopping yang dipakai dan alasan dimensi lain tidak dipakai.
- Perbaiki istilah hipotesis yang tidak didukung agar akademis dan netral.

## Bab III — Metodologi

- Perbaiki definisi populasi menjadi “ukuran populasi tidak diketahui” bila itu yang dimaksud.
- Jelaskan purposive sampling dan jangan menyebut distribusi proporsional tanpa dasar kuota/strata.
- Uraikan dasar ukuran sampel dan hitung power untuk pengujian interaksi secara spesifik bila klaim power dipertahankan.
- Jelaskan prosedur pengembangan serta validasi isi instrumen X3.
- Jelaskan penggabungan data pilot dengan sampel utama.
- Jelaskan proses screening, termasuk aturan untuk kontradiksi S4–P4.
- Nyatakan seluruh diagnostik dan strategi analisis yang memang direncanakan sebelum hasil diketahui, bila hal itu benar.
- Tambahkan uraian etik dan perlindungan responden yang sesuai dengan prosedur nyata.

## Bab IV — Hasil dan pembahasan

- Pastikan semua statistik utama berasal dari output dengan presisi penuh dan konsisten antara tabel, narasi, abstrak, serta kesimpulan.
- Sajikan N=333 dan N=303 secara berdampingan untuk menunjukkan kestabilan hasil.
- Bahas Ramsey RESET yang signifikan secara substantif.
- Hindari menyatakan model “bebas masalah” hanya karena beberapa diagnostik lain tidak signifikan.
- Jelaskan hasil H2/H5 tanpa mengarang perilaku responden yang tidak diukur.
- Gunakan interpretasi simple slopes yang presisi; slope yang tidak signifikan bukan bukti efek sama dengan nol.
- Bahas overlap item Y dan M sebagai batas validitas interpretasi moderasi.
- Pisahkan hasil empiris, penjelasan teoretis, dan dugaan alternatif.

## Bab V — Kesimpulan, implikasi, dan keterbatasan

- Jangan menyimpulkan kausalitas.
- Jangan menyatakan self-control “menetralkan” X3; gunakan interpretasi signifikansi slope pada +1 SD.
- Uraikan implikasi Manajemen Keuangan secara nyata, bukan hanya rekomendasi pemasaran.
- Masukkan keterbatasan purposive sampling, desain cross-sectional, konstruk yang dikembangkan sendiri, overlap item, respons kontradiktif, dan hasil RESET.
- Batasi rekomendasi pada apa yang memang dapat didukung hasil penelitian.

## Lampiran

- Lengkapi instrumen survei dan informasi responden.
- Tambahkan alur screening dan aturan coding.
- Dokumentasikan alasan eksklusi delapan respons dan penanganan 30 kontradiksi.
- Sediakan output/skrip analisis yang mendukung angka tabel, dengan data pribadi dianonimkan.
- Pastikan tidak ada data identitas responden yang dapat dikenali.

---

# 9. Pemeriksaan bibliografi dan sitasi

## 9.1 Hasil pemeriksaan teknis

| Pemeriksaan | Hasil |
|---|---:|
| Kunci sitasi unik dalam teks | 56 |
| Entri bibliografi | 56 |
| Sitasi dalam teks tanpa entri bibliografi | 0 |
| Entri bibliografi yang tidak disitasi | 0 |
| Kunci bibliografi duplikat | 0 |

Secara teknis, pasangan kunci sitasi dan entri bibliografi konsisten. Namun, konsistensi teknis tidak sama dengan kesesuaian isi. Kecocokan setiap sitasi dengan kalimat yang didukung tetap harus diperiksa.

## 9.2 Rujukan yang perlu perhatian khusus

| Rujukan | Catatan audit |
|---|---|
| Gao et al. (2014) | Periksa kembali apakah temuan tentang awal adopsi tujuan koleksi benar-benar mendukung klaim dorongan meningkat saat set hampir lengkap |
| Barasz et al. (2017) | *Pseudo-set framing* dapat mendukung gagasan bahwa framing set memengaruhi motivasi penyelesaian; jangan samakan tanpa penjelasan dengan seri kartu resmi/booster pack |
| Gong et al. (2024) | Dukungan terkait lingkungan toko, surprise, curiosity, dan price consciousness; bukan bukti langsung set-completion desire |
| Dewi et al. (2026) | Berhubungan dengan scarcity, uncertainty, dan FOMO; jangan disamakan dengan konstruk X2 |
| Aryadi & Lingga (2024) | Konteks keputusan investasi TCG; bukan bukti langsung impulsive buying booster pack |
| Colline (2024) | Wawancara terbatas pada investor saham Indonesia; gunakan sebagai konteks, bukan generalisasi ke konsumen TCG |
| Baur et al. (2018) | Konteks Bitcoin, emas, dan dolar; analogi ke kartu koleksi harus diberi batas |
| Chan et al. (2017) | Tinjauan impulse buying online; jangan gunakan sebagai bukti langsung perilaku di toko fisik |
| Nyrhinen et al. (2024) | Konteks belanja daring; jelaskan batas penerapan lintas konteks |
| Verplanken & Herabadi (2001) | Skala kecenderungan impulse buying 20 item dengan aspek kognitif dan afektif; adaptasi enam item perlu dijustifikasi |
| Arnold & Reynolds (2003) | Mengidentifikasi enam dimensi motivasi belanja hedonis; alasan penggunaan lima dimensi perlu dijelaskan |
| PriceCharting | Sumber harga pasar, bukan standar grading |
| Statista (2021) | Metadata penulis/judul/tanggal pada entri bibliografi perlu disesuaikan dengan sumber aktual |

## 9.3 Referensi sumber yang digunakan dalam pemeriksaan tambahan

Daftar ini merangkum sumber yang ditelusuri untuk mengecek beberapa klaim spesifik. Penulis tetap perlu mencocokkan metadata lengkap dan format kutipan dengan sumber asli serta pedoman kampus.

1. Stanford Graduate School of Business — abstrak/uraian penelitian Gao et al. (2014) tentang kapan konsumen mengadopsi tujuan koleksi setelah memiliki sejumlah item.
2. PubMed — abstrak penelitian Barasz et al. (2017) mengenai *pseudo-set framing* dan motivasi menyelesaikan set.
3. Green (1991), “How many subjects does it take to do a regression analysis?”, *Multivariate Behavioral Research* — pembahasan aturan praktis kebutuhan sampel regresi dan batas interpretasinya.
4. Verplanken & Herabadi (2001), “Individual differences in impulse buying tendency: Feeling and no thinking”, *European Journal of Personality* — skala kecenderungan pembelian impulsif.
5. Pokémon TCG — checklist resmi ekspansi Scarlet & Violet—151 sebagai contoh bahwa penomoran set harus merujuk pada set tertentu.
6. PSA — dokumentasi resmi standar grading kartu.
7. Beckett — dokumentasi kriteria grading, termasuk centering, corners, edges, dan surface.
8. PriceCharting — panduan harga berdasarkan transaksi/listing pasar; dipakai untuk konteks harga, bukan definisi grading.
9. PT Anugrah Karya Gemilang (AKG) — informasi resmi tentang peran sebagai master licensee/distributor Pokémon TCG berbahasa Indonesia dan informasi lokasi/event toko yang dipublikasikan.
10. The Jakarta Post — pemberitaan peluncuran Pokémon TCG berbahasa Indonesia pada 2019 sebagai konteks historis pasar lokal.
11. Statista, Katharina Buchholz, “The Pokémon Franchise Caught 'Em All” (24 Februari 2021) — metadata yang perlu dicocokkan dengan entri bibliografi.
12. Aryadi & Lingga (2024) — penelitian terkait keputusan investasi pada TCG; konteksnya berbeda dari impulsive buying booster pack.
13. Colline (2024) — penelitian kualitatif investor saham Indonesia; gunakan sebagai konteks terbatas.
14. Baur et al. (2018) — studi yang membahas perilaku Bitcoin, emas, dan dolar; konteks aset berbeda dari kartu koleksi.
15. Chan et al. (2017) dan Nyrhinen et al. (2024) — literatur impulse buying dan perilaku belanja daring; batas konteks perlu dijelaskan.

---

# 10. Pertanyaan yang mungkin diajukan penguji

Pertanyaan berikut berpotensi muncul karena menyentuh titik paling rentan dari teori, metode, dan interpretasi hasil.

### 1. Tentang Gao dan set-completion desire

“Gao et al. (2014) yang Anda kutip sebenarnya membahas kapan seseorang mulai mengadopsi tujuan koleksi setelah memiliki sejumlah barang. Bagian mana yang membuktikan bahwa dorongan membeli meningkat ketika set hampir lengkap? Apa dasar Anda mengoperasionalkan X2 sebagai keinginan melengkapi set?”

**Yang perlu disiapkan:** definisi X2, teori yang benar-benar mendukung goal proximity/completion, pemetaan item, dan batas klaim.

### 2. Tentang validitas konstruk X3

“Lima item speculative motive Anda susun sendiri. Bagaimana Anda memastikan item tersebut mengukur motif spekulatif, bukan sekadar sikap positif terhadap kartu, ekspektasi harga, atau minat investasi?”

**Yang perlu disiapkan:** proses pengembangan item yang benar-benar dilakukan, pemetaan dimensi, telaah ahli bila ada, uji keterbacaan, dan keterbatasan validitas isi.

### 3. Tentang H2 dan H5 yang tidak didukung

“Mengapa set-completion desire tidak berpengaruh signifikan dan tidak dimoderasi self-control? Apakah responden Anda benar-benar kolektor yang sedang mengejar set, atau hanya pembeli booster pack?”

**Yang perlu disiapkan:** batas data yang tersedia, definisi responden, tidak adanya ukuran status/target kolektor jika memang tidak diukur, serta penjelasan bahwa alternatif membeli kartu single hanya kemungkinan, bukan temuan penelitian.

### 4. Tentang 30 respons kontradiktif

“Mengapa 30 respons yang memiliki kontradiksi S4–P4 tetap Anda masukkan dalam sampel utama? Apa dasar metodologisnya? Apakah hasil utama berubah jika dikeluarkan?”

**Yang perlu disiapkan:** definisi kontradiksi, alasan mempertahankan respons, aturan screening, dan tabel komparasi lengkap N=333 versus N=303.

### 5. Tentang Ramsey RESET

“Jika uji Ramsey RESET signifikan, bagaimana Anda menjamin spesifikasi model regresi sudah tepat? Mengapa uji kuadratik yang tidak signifikan dianggap cukup? Apakah HC3 atau WLS menyelesaikan masalah tersebut?”

**Yang perlu disiapkan:** penjelasan bahwa HC3 bukan koreksi salah spesifikasi, hasil RESET, alasan spesifikasi model, diagnostik tambahan, dan pembatasan kesimpulan.

### 6. Tentang perbedaan Y dan M

“Bagaimana Anda membedakan impulsive buying dengan self-control bila satu item mengukur kesulitan menahan pembelian dan item lain mengukur kemampuan menahan dorongan pembelian? Apakah interaksi yang Anda temukan bukan akibat item yang saling berlawanan?”

**Yang perlu disiapkan:** definisi konstruk yang berbeda, pemetaan item, justifikasi validitas diskriminan, dan pengakuan terhadap potensi overlap semantik.

### 7. Tentang kontribusi Manajemen Keuangan

“Penelitian Anda lebih terlihat seperti penelitian perilaku konsumen atau pemasaran. Di mana kontribusi spesifiknya bagi bidang Manajemen Keuangan?”

**Yang perlu disiapkan:** hubungan pembelian impulsif dengan pengeluaran, anggaran, self-control finansial, persepsi risiko/likuiditas, serta pembedaan koleksi dan investasi.

---

# 11. Urutan revisi yang disarankan

## Prioritas 0 — Wajib sebelum naskah dinyatakan siap sidang

1. **Perbaiki fondasi teori X2:** pastikan Gao et al. dan teori pendukung benar-benar cocok dengan definisi *set-completion desire*.
2. **Jawab masalah overlap item Y–M:** jelaskan dan akui potensi tautologi semantik yang dapat memengaruhi interpretasi moderasi.
3. **Perkuat validitas isi X3:** dokumentasikan proses pengembangan item dan turunkan klaim bila prosedur validasi tidak dilakukan.
4. **Tuntaskan interpretasi Ramsey RESET:** jangan menyatakan spesifikasi model sudah aman tanpa membahas sinyal RESET.
5. **Tampilkan analisis sensitivitas N=303 secara lengkap:** bandingkan koefisien dan kesimpulan dengan N=333.

## Prioritas 1 — Revisi metodologi dan argumentasi

6. Benahi uraian pilot `N=30` yang digabung ke sampel utama.
7. Benahi rumusan populasi, purposive sampling, klaim proporsional, serta dasar ukuran sampel/power.
8. Perjelas etika, persetujuan responden, dan kriteria usia.
9. Batasi klaim kausal dan klaim generalisasi.
10. Perkuat relevansi kontribusi Manajemen Keuangan.
11. Pisahkan penjelasan berbasis data dari dugaan alternatif pada pembahasan H2/H5.
12. Lengkapi rincian metode AVE, HTMT, EFA, Harman, dan WLS bila analisis tersebut tetap dipertahankan.

## Prioritas 2 — Perapian naskah dan lampiran

13. Rapikan metadata Statista, PriceCharting, serta referensi lain yang kurang tepat.
14. Sesuaikan gaya bibliografi dengan pedoman resmi kampus.
15. Tambahkan sumber lokal yang mendukung klaim pasar Pokémon TCG di Jakarta Barat.
16. Perbaiki contoh penomoran kartu dan penjelasan standar grading.
17. Samakan judul pada seluruh halaman formal dan lengkapi halaman pengesahan.
18. Ubah jadwal B1–B6 menjadi bulan kalender yang jelas.
19. Lengkapi lampiran persetujuan, alur survei, screening, coding, dan dokumentasi analisis.
20. Ganti frasa “GAGAL memoderasi” dan “menetralkan” dengan interpretasi statistik yang tepat.

---

# 12. Kesimpulan akhir auditor

Naskah ini sudah memiliki kerangka penelitian dan hasil statistik yang cukup lengkap. Pemeriksaan konsistensi angka kanonis mendukung bahwa hasil utama yang dilaporkan—reliabilitas, diagnostik yang diberikan, hasil MRA, keputusan H1–H6, dan simple slopes—ditulis secara konsisten. Pemeriksaan bibliografi juga menunjukkan bahwa 56 sitasi memiliki pasangan entri daftar pustaka yang lengkap.

Namun, kelengkapan tabel dan signifikansi statistik tidak dengan sendirinya menjamin validitas penelitian. Bagian paling penting yang perlu diperbaiki adalah fondasi teori X2, batas konseptual instrumen X3, overlap antara item impulsive buying dan self-control, penanganan respons kontradiktif, serta interpretasi Ramsey RESET. Isu-isu ini dapat menjadi titik serang utama penguji karena berhubungan langsung dengan validitas konstruk dan ketepatan model.

**Rekomendasi:** lanjutkan revisi substantif sebelum mengajukan naskah untuk sidang akhir. Jangan memprioritaskan kosmetik dokumen sebelum lima temuan kritis dibereskan. Setelah itu, pastikan semua angka dapat ditelusuri ke output atau skrip analisis, dan pastikan setiap klaim teori didukung sumber yang benar-benar membahas konsep yang sama.

**Penilaian akhir audit: 5,5/10 — fondasi dan struktur sudah ada, tetapi masih membutuhkan revisi akademik dan metodologis yang serius sebelum layak dipertahankan sebagai naskah final.**

---

*Dokumen ini merupakan laporan audit akademik berdasarkan versi repositori dan angka kanonis yang disebutkan pada bagian ruang lingkup. Temuan “belum diverifikasi” berarti bukti pendukung belum tersedia atau belum diperiksa dalam audit ini, bukan pernyataan bahwa angka atau analisis tersebut pasti keliru.*
