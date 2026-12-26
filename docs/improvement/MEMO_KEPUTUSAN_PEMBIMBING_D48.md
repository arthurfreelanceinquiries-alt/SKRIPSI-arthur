> [!SUMMARY] Tujuan & Solusi Catatan Ini
> - **Untuk Apa:** Memo keputusan ringkas (1 halaman) untuk Dosen Pembimbing (**Dr. Fredella Colline, S.E., M.M., CFP®, PFM, CHCP-A**) dan Program Studi Manajemen FEB UKRIDA mengenai 4 gerbang persetujuan metodologis & etik yang belum memiliki konfirmasi tertulis pada basis data D48 (`N = 333` utama; `N = 303` sensitivitas).
> - **Masalah yang Diselesaikan:** Memisahkan klaim teknis yang sudah dapat diverifikasi dari data (`hasil_analisis.json`, `measurement_structure_results.json`, `regression_diagnostics_333.json`) dari keputusan otoritas akademik/institusional yang bersifat *human-only gate*.
> - **Keputusan/Output:** Lembar keputusan siap tanda tangan dengan status eksplisit **PENDING SUPERVISOR APPROVAL** / **NEEDS PROGRAM/ETHICS CONFIRMATION**.

# Memo Keputusan Pembimbing & Prodi (Basis Data Final D48)

**Mahasiswa / NIM:** Arthur Reezan (`312023002`) — S1 Manajemen, FEB UKRIDA  
**Dosen Pembimbing:** Dr. Fredella Colline, S.E., M.M., CFP®, PFM, CHCP-A  
**Dataset Kanonis:** `341` entri mentah -> `8` gagal skrining -> `N = 333` utama (`N = 303` sensitivitas)  

---

## Ringkasan 4 Keputusan Terbuka (Human Gates)

| Gate | Isu Keputusan & Alternatif Empiris | Dampak Statistik (`D48`) | Status Saat Ini |
|---|---|---|---|
| **HG-01** | ***Pooling* 30 Respons *Pilot* ke Sampel Utama (`N = 333`)**: seluruh 30 entri awal memakai kuesioner, jangkar Likert 1–5, urutan, dan *skip logic* Google Forms yang identik (`--split-by none`). Pilih: (A) Tetap `N = 333` sebagai *internal pilot*; atau (B) Keluarkan 30 baris awal (`N = 303` pasca-pilot). | Seluruh uji reliabilitas ($\alpha = 0{,}8994\text{--}0{,}9329$) & MRA dilaporkan untuk $N = 333$; komparabilitas $N=30$ vs sisa $N=303$ sudah diaudit di Bab IV. | `PENDING SUPERVISOR APPROVAL` |
| **HG-02** | **Basis Utama `N = 333` vs. `N = 303` (30 Kasus S4 "$\le 6$ bln" & P4 "`0` kali") + 108 Pasangan Ambiguitas Cakupan S4–P4**: pilih apakah sampel utama tetap `N = 333` dengan sensitivitas `N = 303`, atau `N = 303` dijadikan sampel utama. | Keputusan hipotesis **identik sempurna** antara `N = 333` ($R^2 = 0{,}6589$; $\Delta R^2 = 0{,}1049$) dan `N = 303` ($R^2 = 0{,}6644$; $\Delta R^2 = 0{,}0939$): H1, H3, H4, H6 didukung ($p_{\text{HC3}} \le 0{,}001$); H2, H5 tidak didukung. | `PENDING SUPERVISOR APPROVAL` |
| **HG-03** | **Batas Usia Minimal $\ge 17$ Tahun Tanpa Surat Komite Etik (IRB)**: penelitian memakai anonimitas penuh (`Collect email = OFF`), *informed consent* `C0`, pelaporan agregat, dan rujukan UU No. 24/2013 (KTP $\ge 17$ thn), baru dikonsultasikan secara lisan. | Memerlukan konfirmasi tertulis apakah mekanisme tersebut memadai tanpa surat clearance etik formal bagi responden berusia 17 tahun di FEB UKRIDA. | `NEEDS PROGRAM/ETHICS CONFIRMATION` |
| **HG-04 / HG-06** | **Kelengkapan Administratif & Akses Audit Privat**: pengisian NIDN pembimbing/Kaprodi, susunan Ketua Penguji / Penguji 1 / Penguji 2 (Pedoman 2023 §2.1.e), tanggal sidang, Meterai Rp10.000, serta verifikasi manual 2 tautan DOI Springer (`gachter2022individual`, `giarlotta2024simon`) yang terkena HTTP 503 di mesin uji. | Data responden mentah (`.xlsx`, SHA-256 `3967c4...1204`) **tidak** diunggah ke GitHub publik; verifikasi mentah diserahkan langsung secara privat ke pembimbing/penguji. | `OPEN` |

---

## Lembar Keputusan Pembimbing (Diisi Oleh Dosen Pembimbing)

- [ ] **Menyetujui** *internal pilot pooling* 30 respons awal ke dalam sampel utama `N = 333` (`HG-01`).
- [ ] **Menyetujui** penetapan `N = 333` sebagai sampel utama dan `N = 303` (tanpa 30 kasus S4–P4) sebagai analisis sensitivitas, serta pencatatan 108 pasangan S4–P4 sebagai ambiguitas cakupan (`HG-02`).
- [ ] **Mencatat / meneruskan** ke Kaprodi terkait kecukupan *informed consent* mandiri responden usia $\ge 17$ tahun (`HG-03`).

**Catatan Pembimbing:** __________________________________________________________________  
**Tanda Tangan & Tanggal:** _________________________ (`PENDING SUPERVISOR APPROVAL`)
