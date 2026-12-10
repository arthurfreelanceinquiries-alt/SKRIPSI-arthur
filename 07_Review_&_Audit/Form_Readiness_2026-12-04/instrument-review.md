# Audit read-only: asal indikator X3 dan kesiapan distribusi

**Tanggal audit:** 4 Desember 2026 (WIB).  
**Snapshot:** `/home/arthurreezan/Perkuliahan/Skripsi/SKRIPSI-arthur`, HEAD `11bc2b1`.  
**Batas tugas:** review lokal, bukan penyuntingan instrumen atau izin penyebaran. Tidak menjalankan generator, mengubah repository, mengakses API/Forms, mengirim pesan, atau memasukkan respons.

## Kesimpulan utama

**Belum dapat dinyatakan siap langsung untuk survei utama. Tahap yang tepat berikutnya ialah pilot terpisah n=30, setelah klarifikasi sumber X3 dan pemeriksaan kesiapan peserta/versi formulir dituntaskan.** Hasil psikometrik tidak perlu sudah ada untuk memulai pilot; justru pilot menghasilkan bukti tersebut. Sebaliknya, persetujuan pembimbing atas redaksi tidak menggantikan hasil pilot.

1. Klaim baru **Q36 bahwa Colline (2024) menjadi sumber kelima indikator X3 tidak didukung paper asli**. Artikel itu wawancara kualitatif lima investor saham; tidak menyajikan skala lima indikator motif spekulasi atau item kartu, likuiditas kartu, dan grading. Sitasi bersama di akhir Tabel 3.2 tidak membuktikan asal setiap indikator.
2. Penjelasan lama yang mengaitkan Colline secara khusus dengan X3_2 juga **terlalu kuat** bila disebut sumber operasional/psikometrik. Paper dapat menjadi konteks behavioral finance dan analogi ekspektasi keuntungan, bukan bukti bahwa pertanyaan biaya-versus-potensi-untung mengukur bias spekulatif.
3. **Aryadi dan Lingga adalah artikel 2024**, bukan 2026. Dua PDF lokal bernama tahun berbeda identik SHA-256. Penelitian mengukur Big Five, collector motivation, dan keputusan investasi biner; bukan lima indikator Speculative Motive yang digunakan skripsi. Tidak ditemukan dukungan untuk likuiditas atau grading/PSA pada full text.
4. Dosen mengatakan **“perbaiki dulu baru sebar”** (17 November). Dokumen teknis 24–25 November melaporkan S3/P5/P3a diperbaiki, 27 Likert, nol respons, tetapi pengiriman respons nyata belum diuji. Audit ini tidak memverifikasi ulang keadaan live saat ini.
5. Skema sudah cukup matang: **27 butir unik = Y6 + X1(5) + X2(5) + X3(5) + M6**; dua contoh CSV masing-masing 40 kolom dan 27 Likert. Namun draf profil masih tidak memuat P3a, dan beberapa catatan kesiapan/consent saling tertinggal.

## Sumber dan cakupan

Semua path relatif di bawah berakar pada repository di atas. Nomor halaman PDF dihitung mulai 1; nomor cetak ditulis terpisah.

| Alias | Sumber | Cakupan dibaca |
|---|---|---|
| C | `06_Referensi_Jurnal_PDF/01_Empiris_Utama_2021-2025/2024_Colline_Biases_Indonesian_Stock_Investor_AFS.pdf` | Seluruh 11 halaman, cetak 88–98; judul/DOI/metode/hasil/rujukan |
| A | `06_Referensi_Jurnal_PDF/01_Empiris_Utama_2021-2025/2024_Aryadi_Lingga_TCG_Collectibles_Jakarta_Springer_Atlantis.pdf` | Seluruh 17 halaman, cetak 77–93; metode, model, hasil dan daftar pustaka; gambar model p10 dan tabel p12 dicek visual |
| A-duplikat | `06_Referensi_Jurnal_PDF/02_Jurnal_Teori_&_Metodologi/2026_Aryadi_aryadi2024personal.pdf` | Integrity + hash; identik dengan A |
| TEX | `01_Naskah_Utama/Proposal_Arthur_PokemonTCG.tex` | Khusus kriteria, distribusi, sampel, Tabel 3.2 dan tahapan pilot/metode (baris 970–1195) |
| DRAF | `03_Instrumen_&_Data_Survei/01_Kuesioner_Google_Forms/DRAF_KUESIONER_GOOGLE_FORMS.md` | Seluruh 192 baris, working tree yang sudah dirty sebelumnya |
| KODE | `03_Instrumen_&_Data_Survei/02_Data_Mentah_Survei_Excel/KODEBOOK_DAN_TEMPLATE_TABULASI.md` | Seluruh 115 baris, working tree yang sudah dirty sebelumnya |
| REKAP | `03_Instrumen_&_Data_Survei/01_Kuesioner_Google_Forms/REKAP_PERBAIKAN_FORM_D45.md` | Seluruh 167 baris |
| DOSEN | `07_Review_&_Audit/Revisi_Dosen/2026-11-17_Revisi_Fredella_Colline_Validasi_Kuesioner_dan_Kanal_Belanja.md` | Seluruh 67 baris; membedakan salinan chat dari analisis penyusun |
| WA | `07_Review_&_Audit/Revisi_Dosen/2026-11-24_Draf_Balasan_WA_Fredella_Revisi_D45.md` | Seluruh 56 baris; ini draf, bukan bukti sudah dikirim/disetujui |
| Q | `02_Persiapan_Sidang/PANDUAN_BELAJAR_PROPOSAL.md` | Q34–Q38 dan konteks sumber/analisis; bukan audit seluruh panduan |
| LOG | `04_Riset_&_Metodologi/LOG_SESI_SECOND_BRAIN.md` | Bagian sesi terbaru baris 2508–2591 dan hasil pencarian pilot |

Dibaca pula `docs/agent/PROJECT_STATE.md`, `OPEN_TASKS.md`, `DECISIONS.md`, README instrumen/output SPSS, bagian sumber relevan `references.bib`, SOURCE_OF_TRUTH, dan sintaks pilot sampai baris 100. Ini **bukan audit seluruh skala Y/X1/X2/M atau seluruh analisis statistik**.

### Integrity sumber primer

- C: header `%PDF-`, 11 halaman, tidak terenkripsi, seluruh halaman memiliki teks, SHA-256 `eb26ffc7722bcbd05e324c972995ae0ae5288ee0fa9339259e2fa8b639e1409e`.
- A dan A-duplikat: header `%PDF-`, 17 halaman, tidak terenkripsi, SHA-256 sama `371a2456c0fe4fd9e885d84ef756fc255599729c827179f2b7db10c406ce061f`.
- C p1: *Biases in Indonesian Stock Investor Behavior*, Fredella Colline, AFS 4(2), 2024, 88–98, DOI `10.47153/afs42.9372024`.
- A p1: *Personal Traits and Motivation Impact on Collectibles as an Alternative Investment: A Case Study of Trading Card Game Community in Greater Jakarta*, Aldrich Aryadi dan Margaretha Lingga, ©2024, DOI `10.2991/978-94-6463-585-0_7`.

## F001 — Q36 melampaui bukti Colline, termasuk klaim “imbal hasil instan”

**Major | Unsupported claim | keyakinan tinggi.**

**Lokasi klaim:** Q baris 698–700 menyebut “sumber bersama seluruh lima indikator X3” dan temuan “ekspektasi imbal hasil instan”; TEX baris 1100 hanya menempatkan dua sitasi bersama di akhir daftar. DRAF baris 129–137, DOSEN baris 35–42, dan WA baris 13–15 membuat versi pemetaan lain: Colline paling utama untuk X3_2 dan pendukung X3_1.

**Bukti primer:**

- C p1 (cetak 88) dan p4 (91): wawancara semi-terstruktur **5 investor saham Indonesia**, usia aktual 34–69 tahun; bukan pengembangan skala Likert.
- C p5 (92): “Most of those who invest in the stock market are to get the capital gain ...”; **tiga dari lima adalah value investors yang jarang trading dan menahan saham untuk jangka panjang**, semuanya risk-averse atau indifferent, bukan risk taker.
- C p5–7 (92–94): lima temuan adalah **herding, loss aversion, disposition effect, anchoring, availability**. Harapan harga naik muncul dalam kutipan FY p7; itu konteks anchoring, bukan validasi indikator biaya versus keuntungan.
- C p2 (89): kata *instantaneously* menyangkut **asumsi reaksi harga/investor terhadap informasi dalam Efficient Market Hypothesis**, bukan temuan imbal hasil instan.
- C p4/p6 membahas menjual saham untung terlalu dini (*disposition effect*); hal itu tidak sama dengan mengukur ekspektasi cuan instan saat membeli booster pack.
- Tidak ada skala X3, item kartu, PSA/grading, atau likuiditas kartu dalam full text. Pencarian kata membantu penelusuran, tetapi simpulan juga berdasar pembacaan metode dan hasil.

**Konsekuensi:** Kesalahan asal skala dapat membuat jawaban kepada pembimbing menyesatkan dan memberi kesan bahwa lima item sudah tervalidasi oleh paper. Ini tidak otomatis membuktikan kelima item tidak layak; yang belum terbukti adalah atribusi dan validasi konstruknya.

**Perbaikan minimum yang disarankan (tidak dieksekusi):** sebut Colline sebagai **konteks/analogi behavioral finance investor saham Indonesia**, bukan sumber langsung kelima indikator dan bukan bukti return instan. Dokumentasikan tiap item sebagai adaptasi atau pengembangan peneliti dengan bukti halaman yang benar. Jangan mengganti klaim “semua lima” dengan klaim “pasti X3_2” tanpa bukti item-level.

## F002 — Aryadi mendukung konteks investasi TCG, bukan skala X3/likuiditas/grading

**Major | Unsupported claim; tahun 2026 adalah definite error untuk PDF ini.**

**Lokasi klaim:** DRAF baris 125 dan 135 memakai Aryadi dan Lingga (2026), serta memberi dukungan untuk likuiditas dan grading; DOSEN baris 42 dan WA baris 15/40 menyebut skala psikometrik dari Aryadi dan Baur. Q36 menyebut semua indikator bersumber bersama.

**Bukti primer:**

- A p1 menyatakan 2024. Salinan bernama 2026 identik, sehingga tidak ada bukti studi 2026 terpisah.
- A p9 (85), §3.3: BFI-S 15 pertanyaan dengan skala 7 poin; keputusan investasi adalah **variabel biner investor collector atau bukan**; collector motivations berisi **adventure, social, gratification, idea, value**, bersumber Saridakis–Angelidou, Arnold–Reynolds, dan Formanek.
- A p10 (86), Figure 1 yang dibaca visual: Big Five + Collector Motivation → Investment Decision. Tidak terdapat konstruk Speculative Motive dengan lima indikator skripsi.
- A p11–12 (87–88): 158 responden; 60 memilih berinvestasi; 42 responden aktif Pokémon (boleh memilih lebih dari satu TCG). Hasil collector motivation: **B=1,410; p<0,001 (cetak .000); Exp(B)=4,097; IK95% 2,540–6,609**. Ini hubungan terhadap keputusan investasi, bukan impulsive buying atau pembuktian skala motif spekulasi.
- A p3 (79) memuat contoh kartu langka bernilai tinggi dan transaksi TCG; p5 (81) meninjau capital appreciation barang koleksi; p14–15 (90–91) membahas motif menemukan kartu langka dan venture berpotensi untung. Dukungan konseptual ini lebih dekat dengan X3_1/X3_3, tetapi bukan item psikometrik yang identik.
- Full text tidak memuat PSA, grading atau liquidity; tidak ada appendix lima item X3.

**Batas Baur:** sumber kanonis `references.bib` baris 130–137 adalah *Bitcoin, Gold and the US Dollar — A Replication and Extension*, Baur/Dimpfl/Kuck, DOI `10.1016/j.frl.2017.10.012`. Full text Baur tidak diperiksa dalam tugas ini dan tidak ditemukan dalam inventory PDF folder referensi yang dibaca. **Tidak boleh dinyatakan sudah terbukti sebagai asal skala** hanya karena judul menyangkut aset. Audit tidak menyimpulkan seluruh isi Baur tanpa membaca paper.

### Peta item X3 yang dapat dipertanggungjawabkan dari C dan A

Urutan DRAF baris 119–123 **sesuai** TEX baris 1100. Tidak ada dasar mengusulkan pertukaran X3_2 dan X3_4.

| Item dan isi tepat DRAF | Colline | Aryadi | Kesimpulan asal bukti |
|---|---|---|---|
| **X3_1:** “Saya membeli booster pack Pokémon TCG dengan harapan memperoleh kartu langka yang bernilai jual tinggi di masa depan.” | Capital gain saham (p5/92), harapan kenaikan harga (p7/94): analogi umum | Kartu langka bernilai tinggi (p3/79), thrill mencari kartu langka (p14/90), potensi untung (p15/91): dukungan konteks | Masuk akal sebagai pengembangan kontekstual peneliti; **bukan item tervalidasi yang disalin dari kedua paper** |
| **X3_2:** “Saya menilai biaya membeli booster pack Pokémon TCG sebanding dengan potensi keuntungan dari kartu yang diperoleh di masa depan.” | Kutipan PER/PBV pada p6/93 serta harapan harga naik tidak mengukur perbandingan biaya pack–return; **tidak cukup untuk klaim operasionalisasi utama Colline** | Kajian biaya transaksi/storage mobil klasik p7/83 dan value motive p15/91 bukan skala pertanyaan ini | Jalur sumber langsung belum ditunjukkan; persetujuan pada item juga bisa mencerminkan penilaian rasional, bukan otomatis bias |
| **X3_3:** “Saya memandang kartu Pokémon TCG sebagai aset alternatif yang nilainya dapat meningkat di masa depan.” | Investor saham; tidak mengukur kartu sebagai aset alternatif | Tema artikel, p1/77, p3/79 dan tinjauan p5/81 relevan | Dukungan konseptual paling jelas dari A, tetapi bukan bukti validasi item X3_3 |
| **X3_4:** “Saya menilai kartu Pokémon TCG mudah dan cepat dijual kembali di pasar sekunder.” | Tidak ada indikator tersebut | Kehadiran transaksi/platform p3/79 **tidak membuktikan mudah/cepat dijual**; tidak ada pengukuran likuiditas | Perlu sumber langsung atau secara jujur dinyatakan item pengembangan peneliti + evaluasi isi |
| **X3_5:** “Saya tertarik pada kartu Pokémon TCG bersertifikasi resmi (grading) karena berpotensi memiliki harga jual kembali yang lebih tinggi.” | Tidak ada | Tidak ada grading/PSA | Perlu sumber relevan grading/penilaian kembali atau justifikasi pengembangan peneliti; data harga industri berbeda dari skala psikometrik |

**Implikasi konstruk:** X3_1 mengukur alasan membeli; X3_2–X3_4 terutama penilaian keuntungan/aset/likuiditas; X3_5 minat pada kartu grading, yang bisa berupa pembelian single, bukan pack. Ini **pertanyaan validitas isi untuk dibahas/dipilotkan**, bukan putusan bahwa item pasti tidak valid. Alpha yang tinggi kelak tidak dengan sendirinya menghapus perbedaan isi tersebut.

## F003 — Validasi pembimbing belum sama dengan kelulusan pilot atau kesiapan survei utama

**Major untuk klaim siap survei utama | Needs verification atas hasil pilot terkini.**

**Bukti yang tersedia:**

- DOSEN baris 16–26: “udah ok kuesionernya”, disertai pertanyaan sumber X3, marketplace P5 dan ambigu S3; ditutup **“perbaiki dulu baru sebar”**. Ini penerimaan substansi secara bersyarat, bukan output reliabilitas.
- REKAP baris 13, 135–140, 160 dan 167: laporan 24–25 November menyatakan 0 respons/belum disebar, menunggu konfirmasi Arthur, dan **pengiriman respons nyata belum diuji**.
- LOG baris 2587–2591 dan `docs/agent/PROJECT_STATE.md` baris 23–31 masih menyebut beberapa gate terbuka. Sebagian sudah diklaim selesai oleh REKAP yang lebih baru; jangan mengulang semua gate lama seolah pasti masih terbuka.
- Inventory lokal folder data/output berisi template, README, sintaks dan `.gitkeep`, bukan dataset pilot atau output `.spv`. Ini berarti **bukti hasil pilot tidak tersedia dalam cakupan lokal yang diperiksa**, bukan kepastian bahwa tidak ada data di luar repo.
- KODE baris 89–96: baris contoh eksplisit **ilustratif dan harus dihapus**. Bukan responden nyata dan tidak boleh dipakai menghitung reliabilitas.
- TEX baris 1026: utama **minimal 111 di luar pilot 30**. TEX baris 1126, 1158–1173 dan 1191–1193 menetapkan pilot → evaluasi validitas/reliabilitas → utama. KODE baris 96 merinci r>0,361, corrected item-total≥0,30 dan alpha≥0,70 sebagai kriteria proyek, **bukan hasil yang telah diperoleh**.

**Keputusan menurut tahap:**

| Tahap | Status audit | Syarat realistis |
|---|---|---|
| Review dokumen/preview tanpa pengumpulan data | Dapat dilanjutkan | Tidak mengubah atau menyebar otomatis; audit ini hanya lokal |
| Uji keterbacaan/teknis terbatas | Layak menjadi langkah terdekat setelah izin yang diperlukan | Konfirmasi versi, informasi peserta, alur C0/S1–S4 dan ekspor; data uji dipisahkan dari penelitian |
| Pilot n=30 | **Bersyarat**, bukan menunggu hasil psikometrik terlebih dahulu | Klarifikasi jujur sumber/pengembangan X3, tutup ketidaksamaan draf–form, pastikan informasi peserta dan keputusan pelaksanaan, baru rekrut kelompok pilot |
| Survei utama ≥111 | **Belum terbukti siap** | Hasil pilot aktual per konstruk + keputusan revisi/finalisasi; bekukan versi instrumen; responden utama terpisah dari pilot |

Tidak perlu mengarang keharusan tanda tangan/persetujuan hukum baru atau komite etik tertentu. Konfirmasikan hanya aturan institusi yang memang berlaku; kutipan dosen tidak sama dengan izin agen untuk menekan tombol kirim atau menyebarkan tautan.

## F004 — Dokumen kesiapan tidak sepenuhnya sinkron

**Major bila draf dipakai membangun ulang form; Minor/Needs verification untuk laporan keadaan live.**

- **P3a hilang di spesifikasi DRAF:** baris 4 dan 54–66 menyebut 5 profil (total 37 pertanyaan = 1+4+5+27). KODE baris 17, 57 dan 71 serta REKAP baris 54–68/115 menetapkan 6 profil termasuk P3a (38 pertanyaan, ekspor 39 kolom mentah, dataset 40). Jangan membangun ulang dari draf yang tertinggal tanpa rekonsiliasi.
- **Informasi retensi/akses:** REKAP baris 98–101 mengatakan retensi sampai sidang selesai dan akses Arthur+pembimbing telah tercantum di consent. DRAF baris 21–25/33 tidak memuat dua ketentuan itu. TEX baris 981 memuat akses terbatas dan penghapusan setelah proses akademik, sekaligus klaim bahwa kebijakan sudah dikonfirmasi ke pembimbing. Audit lokal tidak membuktikan apa yang benar-benar tampil live atau rekaman konfirmasi tersebut. Periksa, **jangan otomatis menyatakan belum dikonfirmasi atau sudah aman**.
- Narasi empat screening+consent **sudah benar dalam TEX baris 992**, walau `PROJECT_STATE`/`OPEN_TASKS` masih menyebut tugas rekonsiliasi tiga-versus-empat terbuka. Tidak perlu mengulang ini sebagai blocker naskah yang masih nyata.
- KODE baris 20/PROJECT_STATE baris 16 menyebut 13 section; REKAP baris 13/123/154 menyebut 12. Ini perbedaan catatan/snapshot atau cara hitung yang perlu dipastikan, bukan bukti sendiri routing rusak.
- KODE baris 52, 98–107 masih memuat rentang 111–150, sedangkan TEX baris 1026 menetapkan **minimal 111**, tanpa plafon 150. KODE baris 49 menulis gagal `≥12 bulan` padahal S4 dan kategori kedua mencakup tepat 12 bulan; label gagal seharusnya **lebih dari 12 bulan**. Ini koreksi dokumentasi, tidak mengubah prinsip inklusi.
- DRAF baris 115 mengklaim koreksi pertukaran urutan X3; REKAP baris 125–131 dan WA baris 54 menyatakan dugaan pertukaran live tidak terbukti. Yang terverifikasi lokal sekarang: urutan DRAF sama dengan TEX.

## F005 — Q37 “mayoritas pembelian daring” tidak ditopang bukti yang dibaca

**Minor untuk instrumen, Unsupported claim untuk alasan pasar.**

- Q baris 704 menyatakan mayoritas pembelian booster pack terjadi daring. REKAP baris 39/50 serta DOSEN bagian analisis baris 45 mengulang dominasi kanal.
- Chat asli DOSEN baris 20 hanya menyebut pengalaman pribadi pembimbing membeli online.
- A p3 (79) menyebut **“significant TCG transactions occur on platforms like Tokopedia and Facebook”**, bukan proporsi mayoritas, bukan khusus booster pack Pokémon Indonesia. Tabel demografi A tidak mengestimasi pangsa kanal.
- Opsi marketplace tetap relevan dan P5 pertama sesuai revisi. Alasan defensibel: **mengakomodasi pembeli daring secara eksplisit**, bukan mengklaim mayoritas yang belum dihitung. P5 adalah profil opsional, bukan filter penyaring (DRAF baris 62; KODE baris 70).

## Hal yang sudah selaras dan tidak perlu dianggap blocker

- S3 menggunakan logika **ATAU/minimal salah satu** (DRAF 45–48; KODE 48). Rumah Tangerang, kerja UKRIDA Jakbar, main Jakarta Pusat tetap eligible bila kriteria lainnya terpenuhi. Tidak perlu memaksa seluruh lokasi sama.
- P5 marketplace diletakkan pertama dengan contoh platform; ini tercatat di dokumen dan REKAP. Tidak ada bukti baru live dari audit ini.
- S4 memakai 12 bulan, P4 6 bulan dengan opsi 0 kali; orang yang terakhir membeli 7–12 bulan lalu tetap bisa lolos dan menjawab 0 kali (DRAF 46, 61, 65; KODE 54).
- Skala 27 item dan pemetaan urutan X3 konsisten, bukan kuesioner legacy 60 item.
- Pemisahan kode P4 nol pembelian nyata `5` dari tidak menjawab `0`, serta mapping kolom berdasarkan teks/versi bukan posisi mentah, sudah dinyatakan dalam KODE 22–24/69/82/111–115.

### Hal yang cocok diuji pada pilot, bukan diasumsikan selesai

Uji pemahaman “aset alternatif”, “pasar sekunder” dan “grading”; apakah responden memahami X3 sebagai motif membeli booster pack atau sekadar pengetahuan harga/single card; apakah pernyataan Y4 “etalase toko” dan M5 “suasana toko” relevan bagi pembeli daring (DRAF 83 dan 147); waktu pengisian dan jalur keluar/ekspor. Menyebut toko fisik tidak otomatis salah dalam studi campuran, tetapi potensi ketidakrelevanan kanal perlu diuji.

## Rumusan jawaban aman kepada pembimbing (usulan, tidak dikirim)

> Setelah saya cek paper aslinya, Colline (2024) saya gunakan sebagai konteks behavioral finance tentang bias keputusan investor saham Indonesia, bukan sumber langsung kelima indikator X3. Paper itu membahas herding, loss aversion, disposition effect, anchoring, dan availability. Ekspektasi capital gain dapat menjadi analogi umum, tetapi pemetaan khusus ke biaya–potensi untung, likuiditas kartu, dan grading perlu saya jelaskan sebagai pengembangan instrumen beserta sumber langsungnya. Aryadi dan Lingga (2024) mendukung konteks investasi TCG, bukan skala lima indikator yang sama. Karena itu saya perlu merapikan penelusuran sumber sebelum memfinalkan versi untuk pilot.

## Verifikasi dan berkas hasil audit

- Ekstraksi full text berhasil memakai `.venv/bin/python` + PyMuPDF. Percobaan awal `python` gagal karena tidak tersedia; beralih ke interpreter proyek berhasil. Satu perintah pemeriksaan inline gagal karena backtick shell; dipindahkan ke helper scratch dan sukses. Tidak ada keluaran statistik responden yang dibuat-buat.
- `verify_snapshot.py` dijalankan: **27 item unik**, distribusi **6/5/5/5/6**, dua blok CSV **40/40 kolom**, masing-masing header **27 Likert**, semua hash sumber yang dicatat **tidak berubah**.
- `git status --short` akhir sama dengan awal: hanya DRAF dan KODE dirty yang sudah ada sebelum audit. Tidak ada file repository yang dimodifikasi oleh audit.
- Artefak scratch: laporan ini, `source-snapshot.json`, `verification.json`, `extract_sources.py`, `verify_snapshot.py`, tiga ekstraksi TXT, serta render `aryadi-p9.png`, `aryadi-p10.png`, `aryadi-p12.png`.
- Pelajaran prosedural disimpan pada skill profil aktif `paper-audit/references/thesis.md`: sitasi bersama bukan provenance tiap item; verifikasi duplikat PDF berdasarkan hash dan tahun internal. Bukan perubahan repository penelitian.

**Batas akhir:** Tidak menguji formulir live, tidak menjalankan SPSS, tidak menghitung alpha/validitas tanpa data, tidak menilai aturan hukum peserta usia 17 secara mandiri, dan tidak menyimpulkan bahwa semua lima indikator pasti harus dibuang. Temuan utama ialah **bukti asal indikator harus diperbaiki, sementara pilot dan survei utama harus diputuskan pada tahap berbeda**.
