> [!SUMMARY] Tujuan & Solusi Catatan Ini
> - **Untuk Apa:** Spesifikasi baku Google Forms survei utama — disinkronkan 100% dengan form live (`revisionId 00000030`, 5 Des 2026).
> - **Masalah yang Diselesaikan:** Menyelaraskan teks consent B4 & kontak kampus, redaksi S3 (anti-kebingungan komuter), P3a (bentuk keterkaitan Jakbar), P5 (kanal marketplace), dan urutan kode indikator X3 agar identik dengan Tabel 3.2 proposal.
> - **Keputusan/Output:** 1 butir consent (C0) + 4 screening (S1–S4) + 6 profil (P1, P2, P3, P3a, P4, P5) + 27 butir Likert = 38 pertanyaan (50 item / 13 halaman termasuk pengantar), disertai panduan API [`execution/google_forms_api.py`](../../execution/google_forms_api.py).

# DRAF KUESIONER GOOGLE FORMS — Impulsive Buying Booster Pack Pokemon TCG (Jakarta Barat)

> **Acuan kanonis:** Tabel 3.2 Operasionalisasi Variabel (`01_Naskah_Utama/Proposal_Arthur_PokemonTCG.tex` baris 1100), `04_Riset_&_Metodologi/SOURCE_OF_TRUTH.md` (D06/D31/D45), `07_Review_&_Audit/Revisi_Dosen/2026-11-17_Revisi_Fredella_Colline_Validasi_Kuesioner_dan_Kanal_Belanja.md`, dan `07_Review_&_Audit/Form_Readiness_2026-12-04/instrument-review.md`.
> **Status:** Terpasang dan terverifikasi pada form live (`1W23UT6NnR1xchMGuQK_cIVctXGI3xPfPAUwsUJ7Z0Ws`, `revisionId 00000030` per 5 Des 2026) lewat Google Forms API (`forms.get`) dan pembacaan publik tanpa cache.

---

## A. Judul & Deskripsi Formulir

**Judul Forms:**

> Survei Perilaku Pembelian Booster Pack Kartu Pokémon TCG — Konsumen Jakarta Barat

**Deskripsi (Section 1 — identik dengan `revisionId 00000030`):**

> Perkenalkan, saya Arthur Reezan, mahasiswa S1 Manajemen FEB UKRIDA. Survei ini mendukung penelitian mengenai pengaruh Hedonic Motivation, Desire for Completeness, dan Speculative Motive terhadap Impulsive Buying Booster Pack Kartu Pokémon TCG dengan Self-Control sebagai Variabel Moderasi (Studi pada Konsumen di Jakarta Barat).
>
> Partisipasi bersifat sukarela. Peneliti tidak meminta nama, NIM, email, nomor telepon, atau alamat rumah. Jawaban digunakan untuk keperluan akademik dan dilaporkan secara agregat. Anda dapat berhenti dengan menutup formulir sebelum mengirim jawaban.
>
> Jawaban Anda disimpan paling lambat sampai sidang skripsi selesai. Data hanya diakses oleh peneliti dan dosen pembimbing untuk keperluan verifikasi, tidak ada pihak lain yang diberi akses, dan setelah itu data dihapus. Tidak ada jawaban yang dilaporkan secara individual.
>
> Pertanyaan mengenai penelitian ini dapat disampaikan kepada peneliti melalui arthur.312023002@civitas.ukrida.ac.id.
>
> Kriteria: WNI, berusia minimal 17 tahun, memiliki minimal salah satu keterkaitan dengan Jakarta Barat, dan pernah membeli booster pack fisik resmi Pokémon TCG berbahasa Indonesia dalam 12 bulan terakhir.

---

## B. Butir C0 — Persetujuan (Consent)

| Kode | Pertanyaan | Opsi | Logika |
|---|---|---|---|
| C0 | Saya telah membaca informasi penelitian di atas dan bersedia berpartisipasi secara sukarela. | Ya, saya setuju berpartisipasi / Tidak, saya tidak setuju berpartisipasi | Setuju → Section S1. Tidak setuju → **Keluar** (tanpa mengisi apa pun) |

---

## C. Bagian 1 — Screening (S1–S4)

Semua bertipe **pilihan ganda, wajib isi**. Opsi diskualifikasi mengarah ke halaman **Penutup — Kriteria partisipasi belum terpenuhi** (`INCLUDE=0`).

| Kode | Pertanyaan | Opsi | Inklusi |
|---|---|---|---|
| S1 | Apakah Anda Warga Negara Indonesia (WNI)? | Ya / Tidak | WNI |
| S2 | Apakah usia Anda sudah mencapai 17 tahun atau lebih? | Ya, 17 tahun atau lebih / Tidak, di bawah 17 tahun | Usia ≥17 th |
| **S3** | **Apakah Anda memiliki MINIMAL SALAH SATU keterkaitan dengan wilayah Jakarta Barat berikut?** (Contoh: tinggal/kost di Jakbar, ATAU kuliah/bekerja di Jakbar seperti kampus UKRIDA/Untar/kantor Jakbar, ATAU pernah atau rutin berbelanja/bermain kartu Pokemon di toko/mall/LGS wilayah Jakbar) | **Ya (memenuhi minimal salah satu kriteria di atas)** / **Tidak (sama sekali tidak memiliki keterkaitan dengan Jakarta Barat)** | Keterkaitan Jakbar (D31 & D45) |
| S4 | Kapan TERAKHIR kali Anda membeli booster pack fisik resmi Pokémon TCG berbahasa Indonesia? | Dalam 6 bulan terakhir / 6–12 bulan terakhir / Lebih dari 12 bulan lalu atau belum pernah | Pembelian ≤12 bulan |

> **Catatan S3 (inti revisi D45):** redaksi sengaja memakai *"minimal salah satu"* agar responden komuter tidak salah diskualifikasi. Lokasi tinggal, kuliah/kerja, dan tempat bermain **boleh berbeda wilayah**; cukup satu di antaranya berada di Jakarta Barat. Bantuan (help text) butir S3 wajib menegaskan hal ini.

> **Catatan S4:** label *"berbahasa Indonesia"* dipertahankan karena menandai pasar ritel resmi Indonesia (harga eceran pack ± Rp20.000, sesuai Bab 1). Opsi *"lebih dari 12 bulan lalu"* dan *"belum pernah"* digabung agar tidak ada responden yang tertahan tanpa opsi.

---

## D. Bagian 2 — Profil Responden (P1–P5, 6 butir termasuk P3a)

| Kode | Pertanyaan | Opsi | Wajib |
|---|---|---|---|
| P1 | Jenis kelamin | Laki-laki / Perempuan | Tidak |
| P2 | Kelompok usia | 17–20 tahun / 21–25 tahun / 26–30 tahun / Lebih dari 30 tahun | Tidak |
| P3 | Kecamatan aktivitas utama di Jakarta Barat | Cengkareng / Grogol Petamburan / Kalideres / Kebon Jeruk / Kembangan / Palmerah / Taman Sari / Tambora | Tidak |
| **P3a** | **Bentuk keterkaitan utama Anda dengan wilayah Jakarta Barat** | Domisili / tempat tinggal / kost di Jakarta Barat / Tempat kuliah di Jakarta Barat (UKRIDA, Untar, Trisakti, Binus, dll.) / Tempat bekerja atau berkantor di Jakarta Barat / Lokasi bermain atau belanja kartu Pokemon (LGS / Mall Jakarta Barat) / Beberapa di antaranya sekaligus (komuter lintas wilayah) | Tidak |
| P4 | Frekuensi pembelian booster pack dalam 6 bulan terakhir | 0 kali / 1 kali / 2–3 kali / 4–6 kali / Lebih dari 6 kali | Ya |
| **P5** | **Kanal/tempat pembelian utama yang paling sering Anda gunakan (pilih yang PALING SERING, bukan yang pernah dicoba sekali)** | **Marketplace daring / E-commerce (Tokopedia, Shopee, TikTok Shop, Blibli, dll.)** / Local Game Store (LGS) resmi (Tanjung Duren/Central Park/Mall Taman Anggrek/Puri Indah) / Minimarket / toko buku (Indomaret/Alfamart/Gramedia/Toys Kingdom) / Transaksi langsung / COD komunitas / Lainnya | Tidak |

> **Catatan P3:** help text menulis *"Tanjung Duren termasuk Kecamatan Grogol Petamburan."* — kampus UKRIDA berada di sana.
> **Catatan P3a (tambahan D45, `itemId 105e79fe`):** ditambahkan via Google Forms API (`revisionId 0000002c`) untuk merekam bukti empiris keterkaitan wilayah tanpa mengubah routing S3. Di Google Sheets hasil ekspor, Google menempatkan P3a di ujung kanan (**kolom ke-39**).
> **Catatan P4:** help text menulis *"Jika pembelian terakhir Anda lebih dari 6 bulan lalu, pilih 0 kali."* Agar konsisten dengan S4, responden yang lolos (S4 ≤12 bulan) tetap boleh menjawab 0 kali bila pembeliannya 7–12 bulan lalu.
> **Catatan P5 (inti revisi D45):** opsi **Marketplace daring ditempatkan di urutan pertama** dengan nama platform disebut eksplisit (Tokopedia, Shopee, TikTok Shop, Blibli) untuk mengakomodasi pembeli daring secara eksplisit.

---

## E. Bagian 3–7 — Butir Likert (27 butir, wajib isi)

Petunjuk (di setiap section): *"Berilah penilaian sesuai pengalaman Anda. 1 = Sangat Tidak Setuju; 2 = Tidak Setuju; 3 = Netral; 4 = Setuju; 5 = Sangat Setuju. Tidak ada jawaban benar atau salah."*

Tipe: **Skala linear 1–5**, label kiri "Sangat Tidak Setuju", label kanan "Sangat Setuju". Urutan butir **tetap** (jangan acak) agar pemetaan ke kodebook konsisten. Seluruh butir **favorabel** — tanpa reverse-scoring.

### E1. Y — Impulsive Buying (6 butir) · Section "Pengalaman pembelian"

| Kode | Indikator Tabel 3.2 | Teks butir |
|---|---|---|
| Y1 | 1. Ketiadaan perencanaan belanja sebelumnya | Saya membeli booster pack Pokémon TCG tanpa merencanakan pembelian tersebut sebelumnya. |
| Y2 | 2. Pengabaian pertimbangan konsekuensi finansial | Saya tidak mempertimbangkan dampak keuangan saat membeli booster pack Pokémon TCG. |
| Y3 | 3. Pembelian melebihi niat awal | Saya membeli booster pack Pokémon TCG lebih banyak daripada yang semula saya niatkan. |
| Y4 | 4. Dorongan belanja spontan saat melihat produk di etalase | Saya terdorong membeli booster pack Pokémon TCG secara spontan saat melihatnya di etalase toko. |
| Y5 | 5. Perasaan gembira dan antusias saat memutuskan membeli seketika | Saya merasa gembira dan antusias ketika memutuskan membeli booster pack Pokémon TCG secara mendadak. |
| Y6 | 6. Kesulitan menahan hasrat saat rilis produk baru | Saya sulit menahan keinginan membeli booster pack Pokémon TCG saat seri baru dirilis. |

> *Sumber Indikator: Verplanken dan Herabadi (2001); Rook (1987).*

### E2. X1 — Hedonic Motivation (5 butir) · Section "Pengalaman dan kesenangan berbelanja"

| Kode | Indikator Tabel 3.2 | Teks butir |
|---|---|---|
| X1_1 | 1. Adventure shopping | Saya merasa senang dan penasaran saat membuka kemasan booster pack Pokémon TCG. |
| X1_2 | 2. Gratification shopping | Membeli booster pack Pokémon TCG menjadi cara saya menghibur diri dan meredakan stres. |
| X1_3 | 3. Social shopping | Saya menikmati interaksi dan kebersamaan dengan teman sehobi saat berbelanja booster pack Pokémon TCG. |
| X1_4 | 4. Role shopping | Saya senang membeli booster pack Pokémon TCG untuk dihadiahkan atau dinikmati bersama orang lain. |
| X1_5 | 5. Idea shopping | Saya antusias mengikuti tren rilis seri dan pembaruan desain kartu Pokémon TCG. |

> *Sumber Indikator: Arnold dan Reynolds (2003); Babin et al. (1994).*

### E3. X2 — Desire for Completeness (5 butir) · Section "Kelengkapan koleksi"

| Kode | Indikator Tabel 3.2 | Teks butir |
|---|---|---|
| X2_1 | 1. Perasaan tidak nyaman melihat celah kosong | Saya merasa tidak nyaman melihat bagian yang masih kosong dalam satu seri koleksi kartu Pokémon TCG. |
| X2_2 | 2. Ketidaktenangan pikiran saat ada unit belum dimiliki | Saya merasa tidak tenang saat mengetahui masih ada kartu yang belum saya miliki dalam satu seri koleksi Pokémon TCG. |
| X2_3 | 3. Dorongan menambah unit demi melengkapi | Saya terdorong untuk terus menambah kartu demi melengkapi satu seri koleksi Pokémon TCG. |
| X2_4 | 4. Kepuasan batin saat set lengkap | Saya merasa puas ketika berhasil melengkapi satu set kartu Pokémon TCG. |
| X2_5 | 5. Desakan meningkat saat sisa semakin sedikit | Semakin sedikit kartu yang belum saya miliki dalam satu seri, semakin kuat dorongan saya untuk berbelanja demi melengkapinya. |

> *Sumber Indikator: Barasz et al. (2017); Gao et al. (2014).*

### E4. X3 — Speculative Motive (5 butir) · Section "Pertimbangan nilai kartu"

> **PENTING — koreksi urutan indikator.** Draf sebelumnya menukar posisi indikator 2 dan 4 sehingga kode butir tidak lagi sejajar dengan Tabel 3.2. Tabel di bawah ini **mengikuti urutan Tabel 3.2 apa adanya**.

| Kode | Indikator Tabel 3.2 (urutan baku) | Teks butir |
|---|---|---|
| X3_1 | 1. Ekspektasi memperoleh unit langka bernilai jual tinggi | Saya membeli booster pack Pokémon TCG dengan harapan memperoleh kartu langka yang bernilai jual tinggi di masa depan. |
| **X3_2** | **2. Penilaian kelayakan biaya pembelian vs potensi keuntungan** | Saya menilai biaya membeli booster pack Pokémon TCG sebanding dengan potensi keuntungan dari kartu yang diperoleh di masa depan. |
| X3_3 | 3. Pandangan produk sebagai aset alternatif yang dapat terapresiasi | Saya memandang kartu Pokémon TCG sebagai aset alternatif yang nilainya dapat meningkat di masa depan. |
| X3_4 | 4. Persepsi likuiditas dan kemudahan penjualan kembali | Saya menilai kartu Pokémon TCG mudah dan cepat dijual kembali di pasar sekunder. |
| X3_5 | 5. Ketertarikan pada kartu bersertifikasi resmi | Saya tertarik pada kartu Pokémon TCG bersertifikasi resmi (grading) karena berpotensi memiliki harga jual kembali yang lebih tinggi. |

> *Sumber Indikator di Tabel 3.2: Colline (2024); Aryadi dan Lingga (2024).*

#### E4.1 Catatan Asal-Usul Indikator & Sitasi Colline (2024) (Audit 4 Des 2026)

Berdasarkan audit naskah dan PDF sumber primer (`07_Review_&_Audit/Form_Readiness_2026-12-04/instrument-review.md`, temuan F001–F002):

1. **Colline (2024)** (*"Biases in Indonesian Stock Investor Behavior"*, wawancara 5 investor saham Indonesia) **tidak menyediakan skala psikometri lima butir untuk kartu koleksi maupun item likuiditas/grading**. Artikel tersebut dipakai sebagai **konteks/analogi *Behavioral Finance* Indonesia** tentang bias perilaku (*herding*, *loss aversion*, *disposition effect*, *anchoring*, *availability*) dan ekspektasi *capital gain* secara umum.
2. **Aryadi dan Lingga (2024)** (*©2024*, studi komunitas TCG Jabodetabek; salinan bernama 2026 terverifikasi identik secara hash) mendukung **konteks investasi TCG dan motif mencari kartu langka bernilai jual tinggi** (terutama relevan secara konseptual bagi **X3_1** dan **X3_3**), namun tidak memuat skala lima butir yang identik ataupun indikator *grading* PSA / likuiditas pasar sekunder.
3. **Implikasi:** kelima butir X3 merupakan **adaptasi/pengembangan kontekstual peneliti** dari literatur keuangan perilaku dan konteks TCG tersebut (bukan salinan skala tervalidasi siap pakai dari Colline 2024 atau Aryadi & Lingga 2024). Kelayakan psikometri tiap butir diuji secara empiris melalui **pilot test N=30** ($r > 0{,}361$ dan Cronbach's $\alpha \ge 0{,}70$).

> **Rumusan jawaban yang akurat untuk Dosen Pembimbing:** *"Bu Colline, artikel Colline (2024) saya pakai sebagai konteks behavioral finance investor Indonesia mengenai bias ekspektasi capital gain dan perilaku ikut-ikutan, sementara Aryadi dan Lingga (2024) memberi konteks motif investasi di komunitas TCG. Kelima indikator X3 saya kembangkan secara kontekstual untuk booster pack Pokémon TCG dan akan saya uji validitas serta reliabilitasnya pada tahap pilot."*

### E5. M — Self-Control (6 butir, moderasi) · Section "Pengendalian diri saat berbelanja"

| Kode | Indikator Tabel 3.2 | Teks butir |
|---|---|---|
| M1 | 1. Kemampuan menolak godaan di luar rencana anggaran | Saya mampu menolak godaan berbelanja di luar anggaran yang sudah saya rencanakan. |
| M2 | 2. Kebiasaan mempertimbangkan konsekuensi keuangan | Saya terbiasa mempertimbangkan konsekuensi keuangan sebelum bertransaksi. |
| M3 | 3. Disiplin diri menahan dorongan belanja spontan | Saya mampu menahan dorongan untuk membeli secara spontan saat melihat barang yang menarik. |
| M4 | 4. Kemampuan menunda kesenangan demi tujuan jangka panjang | Saya mampu menunda kesenangan berbelanja saat ini demi tujuan jangka panjang. |
| M5 | 5. Kemampuan menahan diri dari pengaruh suasana toko | Saya mampu menahan diri agar tidak mudah terpengaruh oleh suasana di toko saat berbelanja. |
| M6 | 6. Konsistensi mematuhi batas anggaran | Saya konsisten mematuhi batas anggaran pengeluaran yang telah saya tetapkan. |

> *Sumber Indikator: Tangney et al. (2004).*

---

## F. Halaman Penutup (2 jalur)

1. **Penutup — Kriteria partisipasi belum terpenuhi** (dari S1/S2/S3/S4 gagal): *"Terima kasih atas kesediaan Anda. Survei ini dikhususkan untuk responden WNI, berusia minimal 17 tahun, berdomisili atau rutin beraktivitas/bertransaksi di Jakarta Barat, dan pernah membeli booster pack fisik resmi Pokémon TCG berbahasa Indonesia dalam 12 bulan terakhir. Anda tidak perlu mengisi butir penelitian berikutnya. Jawaban screening yang dikirim tidak diikutsertakan dalam analisis utama."* → **Submit**.
2. **Keluar — Tidak menyetujui partisipasi** (dari C0): *"Anda memilih tidak berpartisipasi. Tidak ada pertanyaan penelitian yang perlu diisi. Anda dapat menutup formulir ini tanpa menekan Kirim. Jika Anda menekan Kirim, pilihan penolakan akan tercatat dan tidak disertakan dalam analisis penelitian. Pengelolaan data oleh platform Google mengikuti kebijakan platform."*

---

## G. Penerapan & Verifikasi

**Status penerapan (5 Des 2026):** seluruh revisi D45 (S3, P5, P3a) dan penutupan consent/email B4 sudah aktif pada form live (`1W23UT6NnR1xchMGuQK_cIVctXGI3xPfPAUwsUJ7Z0Ws`, `revisionId 00000030`). Verifikasi dilakukan via Google Forms API (`forms.get`) serta pembacaan halaman publik tanpa cache. 27 butir Likert utuh berurutan `Y1..M6`.

**Pengelolaan via API langsung:**
- Gunakan [`execution/google_forms_api.py`](../../execution/google_forms_api.py) atau skill `google-workspace` (`google_api.py`, menggunakan scope `drive` dengan guard `requiredRevisionId`).
- **Peringatan skrip `.gs` lama:** `PATCH_D45_S3_P5_P3a.gs` berstatus **SUPERSEDED** (fungsi mutasinya diblokir guard agar tidak merusak routing S3/S4). `CREATE_GFORM_AUTOMATION.gs` adalah generator awal sebelum pemisahan C0/P3a dan hanya dipakai bila sengaja membangun form baru.
- **Invarian routing:** S1–S4 **wajib tetap terpisah 4 halaman**; menggabungkan lebih dari satu pertanyaan ber-routing ke satu halaman menyebabkan Google hanya mengeksekusi navigasi pertanyaan terakhir yang dijawab.

**Ringkasan perubahan pada form live (`1W23UT6NnR1xchMGuQK_cIVctXGI3xPfPAUwsUJ7Z0Ws`):**

| Butir / Bagian | Sebelum | Sesudah (`00000030`) |
|---|---|---|
| Deskripsi & Kontak (B4) | Belum memuat retensi, akses terbatas, dan alamat kontak benar | Memuat retensi s.d. sidang selesai lalu hapus, akses terbatas peneliti + pembimbing, dan `arthur.312023002@civitas.ukrida.ac.id` |
| S3 | Redaksi lama gabung domisili/aktivitas — opsi Ya/Tidak | Formula *"MINIMAL SALAH SATU"* keterkaitan + keterangan section anti-komuter; opsi eksplisit |
| P3a | Belum ada | Ditambahkan (`itemId 105e79fe`, opsional, 5 opsi) — terekam di kolom 39 Google Sheets |
| P5 | 4 opsi, "Marketplace daring" di urutan terakhir | 5 opsi, "Marketplace daring / E-commerce (Tokopedia, Shopee, TikTok Shop, Blibli, dll.)" di urutan **pertama** |
| S4 | Opsi ke-2 *"Lebih dari 6 bulan s.d. 12 bulan terakhir"* | Diseragamkan ke **"6–12 bulan terakhir"** |
| C0, S1, S2, P1–P4, 27 butir Likert | — | **Utuh** |

---

## H. Catatan Setting Google Forms (wajib)

1. **Wajib isi:** C0, S1–S4, P4, dan seluruh 27 butir Likert. P1, P2, P3, P3a, dan P5 opsional.
2. **Validasi Likert:** gunakan tipe "Skala linear" 1–5; jangan "Respons singkat" bernomor.
3. **Section logic:** aktifkan "Go to section based on answer" pada C0, S1–S4 (masing-masing di halamannya sendiri; total 13 halaman / 12 `pageBreakItem`). Aktifkan "Show progress bar".
4. **Satu respons per orang:** pastikan `Collect email addresses = OFF` (`DO_NOT_COLLECT`) dan cek duplikasi lewat pola profil saat tabulasi.
5. **Anti-bias:** matikan "Shuffle question order" agar urutan Y1..M6 tetap sesuai kodebook.
6. **Ekspor:** unduh CSV/Excel dari Google Sheets (`15Qr6064kOsp6x2ALlQr3QwZvba7JVDhQRVPhxk-SjhQ`), tabulasi mengikuti `02_Data_Mentah_Survei_Excel/KODEBOOK_DAN_TEMPLATE_TABULASI.md` (pemetaan berdasarkan teks pertanyaan karena P3a berada di kolom ke-39 paling kanan).
