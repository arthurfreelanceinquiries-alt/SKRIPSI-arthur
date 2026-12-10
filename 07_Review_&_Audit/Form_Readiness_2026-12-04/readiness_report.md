# Audit kesiapan Google Form — READ ONLY

**Waktu pemeriksaan:** 2026-12-04T10:16:09.354412+00:00 (UTC; WIB = UTC+7).  
**Kesimpulan:** BELUM dapat dinyatakan siap disebar. Ada gap consent terbukti; verifikasi akses dan status data terhalang autentikasi.

## Sumber dan batas audit
- GET halaman publik tanpa login (HTTP 200), payload publik `FB_PUBLIC_LOAD_DATA_`, dan pembacaan DOM browser tanpa mengisi atau mengeklik Berikutnya/Kirim.
- Google API gagal autentikasi: `invalid_grant` pada check dan helper dengan scope tersimpan lengkap. Tidak re-auth. `form_live.json` berisi status kegagalan, **bukan snapshot resmi yang berhasil**.
- Tidak ada mutasi Forms/Drive/Sheets, dummy, respons uji, pembacaan jawaban, atau perubahan repo.

## Blocker / gate belum tertutup
1. **Consent belum memuat B2/B4.** Tidak ditemukan retensi sampai sidang lalu penghapusan ataupun akses hanya peneliti+pembimbing dalam deskripsi, C0, atau seluruh teks item publik. Ini bertentangan dengan klaim ✔ pada REKAP D45 baris 99–101.
2. **Akses data dan jumlah respons belum dapat dipastikan.** API permissions dan response count tidak tersedia. Probe anonim sheet terbatas header `A1:BM1` + `select * limit 0` mendapat **401**, tetapi itu tidak mengungkap siapa yang memiliki akses. Jumlah respons saat ini **tidak diketahui**, jangan memakai angka historis 0.
3. **Kontak penelitian belum jelas.** Tidak ada kanal kontak peneliti eksplisit pada informasi penelitian. HTML memiliki menu generik Google “Hubungi pemilik formulir”, bukan kontak tertulis dalam consent; fungsi menu tidak diuji. Kontak peneliti untuk pertanyaan/keluhan berbeda dari pengumpulan kontak responden (yang tetap tidak diminta).
4. **Gate usia 17 institusional belum terbukti selesai.** S2 ≥17 sudah benar terpasang sesuai keputusan pengguna, tetapi audit ini tidak memverifikasi aturan/prosedur kampus atau persetujuan pembimbing. PROJECT_STATE baris 28 masih mencatatnya terbuka.

## Kutipan publik persis
> Partisipasi bersifat sukarela. Peneliti tidak meminta nama, NIM, email, nomor telepon, atau alamat rumah. Jawaban digunakan untuk keperluan akademik dan dilaporkan secara agregat. Anda dapat berhenti dengan menutup formulir sebelum mengirim jawaban.

> C0. Saya telah membaca informasi penelitian di atas dan bersedia berpartisipasi secara sukarela.

> Pilih persetujuan Anda. Jika tidak setuju, Anda diarahkan ke halaman keluar tanpa mengisi screening atau butir penelitian. Tutup formulir sebelum Kirim jika tidak ingin mengirim jawaban penolakan.

Seluruh teks form publik dipindai; kata `retensi`, `sidang`, `dihapus`, `pembimbing`, `akses`, `disimpan` masing-masing **0** kemunculan. Nama dan afiliasi peneliti ada; field meminta nama/NIM/email/telepon/alamat rumah tidak ada. `emailCollectionType` tetap belum terverifikasi via API.

## Required dan routing
- **50 item; 12 pageBreak; 13 halaman aktual termasuk pengantar; 38 pertanyaan unik; 33 wajib; 27 Likert wajib.** Angka dihitung ulang dari file payload tersimpan.
- Wajib: C0, S1–S4, P4, Y1–Y6, X1_1–X1_5, X2_1–X2_5, X3_1–X3_5, M1–M6.
- Opsional: P1, P2, P3, P3a, P5. Semua 175 opsi terinventaris di `public_structure_audit.json`; 11 opsi memiliki tujuan cabang.
- 11/11 tujuan cabang ada; tidak ada campuran opsi routed/non-routed; maksimum satu routing question per halaman. Empat screening **tetap terpisah**, tidak perlu digabung.

| Pertanyaan | Opsi | Tujuan payload publik |
|---|---|---|
| C0 | Ya, saya setuju berpartisipasi | Penyaringan — S1 |
| C0 | Tidak, saya tidak setuju berpartisipasi | Keluar — Tidak menyetujui partisipasi |
| S1 | Ya | Penyaringan — S2 |
| S1 | Tidak | Penutup — Kriteria partisipasi belum terpenuhi |
| S2 | Ya, 17 tahun atau lebih | Penyaringan — S3 |
| S2 | Tidak, di bawah 17 tahun | Penutup — Kriteria partisipasi belum terpenuhi |
| S3 | Ya (memenuhi minimal salah satu kriteria di atas) | Penyaringan — S4 |
| S3 | Tidak (sama sekali tidak memiliki keterkaitan dengan Jakarta Barat) | Penutup — Kriteria partisipasi belum terpenuhi |
| S4 | Dalam 6 bulan terakhir | Profil responden |
| S4 | 6–12 bulan terakhir | Profil responden |
| S4 | Lebih dari 12 bulan lalu atau belum pernah | Penutup — Kriteria partisipasi belum terpenuhi |

Ini verifikasi statis payload publik, **bukan uji pengisian end-to-end**. Navigasi akhir section M/halaman keluar tidak ditafsirkan pasti dari slot internal; perlu verifikasi terpisah yang diizinkan sebelum menyebut seluruh alur submit lulus.

## Published / accepting
- Form dapat dibuka publik; browser menampilkan C0 wajib, dua opsi, dan tombol **Berikutnya** aktif, tanpa login wall. Dua radio tersedia dan **0 terpilih** setelah audit.
- UI memberi indikasi formulir sedang menerima pengisian, bukan halaman closed/unpublished. Boolean resmi `isPublished` / `isAcceptingResponses`, revisionId, linkedSheetId, dan sukses Kirim **belum diverifikasi** karena API gagal dan submit dilarang.

## Opsional / dokumentasi
- Koreksi REKAP yang menyebut “12 section”: ada 12 pageBreak → 13 halaman.
- Pertimbangkan estimasi durasi hanya setelah pilot berizin dan terukur.
- Profil opsional berarti potensi missing data; bukan kesalahan otomatis, tidak diubah.

## Artefak
- `form_live.json`: status API unavailable, tanpa data palsu.
- `public_load_data.json`: snapshot payload publik lengkap.
- `public_structure_audit.json`: semua 38 pertanyaan, required, 175 opsi, dan 13 halaman.
- `public_landing_text.txt`, `public_browser_evidence.json`, `public_snapshot_metadata.json`: bukti publik.
- `sheet_access_probe.json`: hasil probe header-only HTTP 401.
- `response_count.json`: count=null, bukan 0.
- `readiness_summary.json`: temuan terstruktur.

Repo hanya dibaca (`PROJECT_STATE.md`, `REKAP_PERBAIKAN_FORM_D45.md`). Dua perubahan pengguna pada draft/codebook tidak disentuh. Tidak ada kredensial, identitas pemilik sheet, atau isi respons disimpan dalam laporan.
