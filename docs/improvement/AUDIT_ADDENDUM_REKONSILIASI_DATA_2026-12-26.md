# Audit Addendum — Rekonsiliasi Snapshot dan Verifikasi Ekspor Final 341 (2026-12-26)

## Executive finding

Sebelum file final diunggah, repository memuat artefak dari beberapa snapshot: naskah 341/333/303, analisis historis 296/188/169, serta analisis historis 328/320/301. Perbedaan itu semula menjadi blocker provenance. Pada 26 Desember 2026 penulis mengunggah ekspor Excel final 341 respons. File ini telah diperiksa secara independen; flow 341 → 333 dan sensitivitas 303 direproduksi, demikian juga ringkasan MRA dan diagnostik utama.

Dengan demikian, blocker teknis yang berasal dari ketiadaan ekspor final **sudah ditutup untuk file unggahan ini**. Hal tersebut tidak otomatis menutup seluruh isu akademik atau etik.

## Bukti terbaru

| Item | Temuan |
|---|---|
| Input | Sheet `Form Responses 1`, 342 baris termasuk header × 39 kolom |
| Respons mentah | 341 |
| SHA-256 | `3967c4fa9f03f537b96c16666ea980f97c2bab02e582db29435a658ed0331204` |
| Respons lengkap/eligible | N=333 |
| Sensitivitas | N=303 setelah mengeluarkan 30 kasus S4 “Dalam 6 bulan” + P4 “0 kali” |
| Duplikasi vektor 27 butir | 0 |
| Straight-lining seluruh 27 butir | 0 |
| Timestamp duplikat | 0 |
| Urutan timestamp | Monotonik dalam ekspor |
| Batch 100 lama | Tidak tereproduksi sebagai blok dalam file baru; hanya satu timestamp dari file baru masuk jendela waktu tersebut |

Rincian flow, definisi pertanyaan, dan batas interpretasi tercantum dalam `AUDIT_DATASET_FINAL_341_REKONSILIASI.md`.

## Rekonsiliasi temuan lama

### F-01 — Dataset lineage conflict

Teratasi untuk analisis file yang diunggah. N=333 dan N=303 kini dapat direproduksi; snapshot 296 dan 328 ditandai sebagai sejarah artefak yang berbeda dan tidak boleh dicampur ke dalam naskah final.

### F-02 — Timing batch provenance

File final terbaru tidak menunjukkan blok 100 respons rapat pada jendela 14:44–15:52 tanggal 23 Desember 2026. Oleh sebab itu, aturan eksklusi batch lama tidak diterapkan ke ekspor 341 baru. File log batch lama tetap perlu dijelaskan secara historis; keteraturan timestamp sendiri bukan bukti fabrikasi.

### F-03 — Pilot/main sample overlap

30 respons lengkap pertama dalam ekspor baru dapat direkonstruksi berdasarkan urutan timestamp. Alpha pilot yang dihitung ulang adalah Y=.9129, X1=.9213, X2=.9232, X3=.9255, M=.9306; semua corrected item-total correlation di atas .361. Ini konsisten dengan klaim inti naskah tentang pilot pada ekspor final dan berbeda dari angka M2=.313/alpha M=.750 pada laporan snapshot 296 lama. Tetap minta sign-off pembimbing bahwa first 30 complete responses adalah pilot dan tidak ada perubahan instrumen sebelum pooling.

### F-04 — Pilot M2 inconsistency

Untuk ekspor final, corrected item-total M2 pada 30 respons pilot adalah .8506, bukan .313. Angka .313 berasal dari laporan kesiapan data berbasis snapshot historis 296 dan tidak boleh digunakan untuk menggambarkan pilot dari ekspor final. Arsip historis jangan dihapus; beri label bahwa sumbernya snapshot berbeda.

### F-05 — S4/P4

30 kasus tegas: S4 “Dalam 6 bulan terakhir” dan P4 “0 kali”. N=333 dipertahankan sebagai sampel utama sesuai screening S4 ≤12 bulan; N=303 menjadi sensitivitas. Sebanyak 108 kasus S4 “6–12 bulan” dan P4>0 tidak otomatis merupakan kontradiksi karena cakupan produk pada S4 dan P4 tidak identik. Pelaporan harus membedakan ketidaksesuaian tegas dari ambiguitas cakupan.

### F-06 — Ethics and minors

Belum teratasi. Ekspor menunjukkan kelompok usia mulai dari 17 tahun, tetapi kategori umur tidak mengidentifikasi berapa responden yang tepat berusia 17. Prosedur persetujuan etik, assent/izin wali, dan arahan institusi tetap perlu diverifikasi kepada pembimbing/otoritas UKRIDA. Jangan mengklaim persetujuan etik retroaktif.

## Reproduksi hasil statistik

Laporan `REPRODUKSI_ANALISIS_DATASET_FINAL_341.md` merekam:
- Alpha konstruk Y=.9329, X1=.9161, X2=.9129, X3=.8994, M=.9220 pada N=333.
- R² Model 1=.5539; R² Model 2=.6589; ΔR²=.1049.
- Koefisien utama: X1=.4665; X2=-.0132; X3=.3145; X1×M=-.1589; X2×M=-.0318; X3×M=-.3424.
- H1/H3/H4/H6 didukung; H2/H5 tidak didukung.
- RESET tetap signifikan (power 2 dan power 3, p<.001) meski blok kuadratik kolektif tidak signifikan.

## Status gates

- **Data freeze / flow:** completed untuk ekspor final yang diunggah.
- **Reproduksi MRA inti:** completed untuk N=333 dan sensitivitas N=303.
- **Pilot sign-off:** pending.
- **S4/P4 wording and sign-off:** pending.
- **Ethics review:** pending.
- **Functional-form diagnostics:** pending.
- **Measurement/theory/format audits:** pending.

File mentah tidak dimasukkan ke repository. Data mentah tetap berada pada kendali penulis; dokumen dalam branch hanya menyimpan hash dan temuan agregat.
