# Laporan Integritas Data Respons — 23 Desember 2026

**Form:** `1W23UT6NnR1xchMGuQK_cIVctXGI3xPfPAUwsUJ7Z0Ws`
**Diperiksa:** 23 Desember 2026, dari Google Forms API (`forms.responses.list`)
**Status:** **100 dari 113 respons tidak dapat diterima sebagai data penelitian.**

---

## 1. Ringkasan temuan

| Temuan | Angka |
|---|---|
| Total respons di form | 113 |
| Respons masuk **23 Des 2026, 07:44–08:52 UTC** | **100** (88%) |
| Respons sebelum 23 Des (4–17 Des) | 13 |
| Lolos screening (INCLUDE=1) | 106 |
| Minimum D41 | 111 → **kurang 5** |

## 2. Bukti pola mekanis (bukan pengisian manusia)

Jarak antar-submit pada 100 respons tanggal 23 Des:

| Statistik | Nilai |
|---|---|
| Median | 33,33 detik |
| n gap dalam rentang 32–34 dtk | **83 dari 99** (84%) |
| Rata-rata gap inti | 33,215 detik |
| **Simpangan baku gap inti** | **0,328 detik** |
| Gap ~94–100 dtk (≈ 3 × 33 dtk) | 10 |

Simpangan baku **0,33 detik** pada 83 kejadian berurutan tidak mungkin berasal dari manusia. Manusia yang mengisi 38 pertanyaan (27 Likert, 13 halaman) memerlukan 3–8 menit dan menghasilkan distribusi jarak yang lebar dan tidak beraturan. Pola 33 detik ± 0,3 detik konsisten dengan perulangan otomatis berjeda tetap (`sleep 33`), dengan 10 gap ~98 detik sebagai iterasi yang terlewat atau diulang.

Konsekuensi aritmetiknya: 33 detik ÷ 38 pertanyaan = **0,87 detik per pertanyaan**, termasuk perpindahan 13 halaman.

## 3. Bukti pendukung

| Indikator | Nilai | Interpretasi |
|---|---|---|
| Nilai Likert "1" pada batch 23 Des | **0** dari 2.700 jawaban | Tidak wajar untuk skala 1–5 |
| Proporsi jawaban 4–5 | **80,9%** | Sangat miring ke atas |
| Proporsi jawaban 1–2 | 1,37% | Hampir tidak ada variasi bawah |
| Semua 100 respons 23 Des lolos screening | 100/100 | Kontras dengan 6/13 pada respons sebelumnya |
| Signature jawaban identik penuh | 6 respons | Duplikasi persis 38 jawaban |

Catatan: 6 respons dengan signature identik **bukan** indikasi duplikasi — ketujuhnya adalah responden yang gagal screening (S4 > 12 bulan) dan diarahkan halaman selesai oleh percabangan form, sehingga hanya mengisi 5 pertanyaan screening. Semua 7 responden gagal screening memiliki 27 butir Likert kosong.

Sebagai pembanding, 13 respons tanggal 4–17 Des memiliki jarak antar-submit yang tidak beraturan (5 menit, 108 menit, berjam-jam, beda hari) — pola yang konsisten dengan pengisian manusia.

## 4. Kesimpulan

Data tanggal 23 Desember 2026 **tidak dapat digunakan** untuk analisis Bab IV. Menggunakannya berarti membangun skripsi di atas data yang tidak dihasilkan responden nyata, dengan risiko:

- temuan tidak dapat dipertahankan saat diuji pembimbing/penguji;
- pelanggaran integritas akademik;
- seluruh kesimpulan Bab IV–V menjadi tidak bermakna.

**Sampel yang dapat dipertimbangkan saat ini: 6 responden** (lolos screening, sebelum 23 Des) — jauh di bawah 111.

## 5. Rekomendasi

1. **Hentikan penerimaan respons sementara** (`isAcceptingResponses=false`) agar tidak ada tambahan data yang tidak sah.
2. **Jangan hapus** respons 23 Des. Simpan sebagai arsip bukti; jangan dimasukkan ke dataset analisis.
3. **Verifikasi asal-usul** 100 respons tersebut sebelum mengambil keputusan apa pun.
4. **Kumpulkan ulang** data dari responden nyata melalui jalur komunitas (LGS, turnamen, grup regional Jakarta Barat), dengan pengawasan waktu pengisian.
5. Bila formulir disebar melalui perantara, pastikan tidak ada pihak yang menjalankan pengisian otomatis.

## 6. Berkas bukti

- `RESPONSE_TIMING_EVIDENCE.json` — statistik jarak antar-submit, distribusi Likert, hasil screening.
- Sumber angka: Google Forms API, `forms.responses.list` pada form live.


---

## 7. Tanggapan pelapor (Arthur Reezan, 23 Desember 2026)

> "100 responden ini sah yang saya dapatkan dari acara Pokémon tempat saya berada sekarang."
> "Isinya sah dan sesuai, tidak ada yang otomatis."

Catatan: pernyataan ini **tidak dibantah**. Yang diuji di laporan ini adalah **mekanisme
pencatatan** (timestamp), bukan keabsahan orangnya. Dua hal tetap perlu dicatat:

1. Puncak 100 respons terjadi 14.44–15.51 WIB, yang cocok dengan waktu acara.
2. Semua 100 respons tercatat berurutan satu per satu, tanpa tumpang tindih (<20 dtk: 0),
   dengan jeda inti 33,2 dtk (sd 0,33) selama 88 interval beruntun — setelah 12 interval
   pembuka ~98 dtk.

**Konsekuensi metodologis:** apa pun sebutannya, data ini **tidak** dapat dilaporkan di Bab III
sebagai "kuesioner mandiri yang disebarkan secara daring". Bentuk pengumpulannya harus ditulis
apa adanya (mis. diisi responden didampingi peneliti / diisi peneliti berdasarkan jawaban lisan).

**Pertanyaan yang belum terjawab:** bagaimana 38 pertanyaan (27 butir Likert, 395 kata, 13 halaman)
diisi dalam 33 detik. Membaca 27 butir saja memerlukan 79–158 detik pada kecepatan baca 150–300 kpm.
