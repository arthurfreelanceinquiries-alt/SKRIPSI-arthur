# Open Tasks — Skripsi Arthur

`[READY]` may be selected by `./task next`; `[BLOCKED]` requires a stated gate or approval; `[DONE]` is complete.

- [DONE] Apply and verify D45 instrument patch (S3 wording, P5 option order, P3a item) on live form (`revisionId 0000002b → 0000002c`).
- [DONE] Re-derive response-sheet column map from actual spreadsheet header (39 raw columns, P3a rightmost; 40-column codebook).
- [DONE] Reconcile manuscript "three screening" narrative and abstract purchase window (`12 bulan terakhir`) (`a3e1a99`, `11bc2b1`).
- [DONE] Add B4 retention, restricted-access, and campus contact `arthur.312023002@civitas.ukrida.ac.id` to live form (`0000002f` → `00000030`).
- [DONE] Transfer Hermes `skripsi-orchestrator` skills, Google Forms API integration, memories, and Dec 4–5 audit artifacts into Antigravity (`arthur-hq` + `07_Review_&_Audit/Form_Readiness_2026-12-04/`).
- [DONE] Clarify X3 item provenance (`F001–F002`) in `02_Persiapan_Sidang/PANDUAN_BELAJAR_PROPOSAL.md` Q36 and advisor explanation draft (Colline 2024 & Aryadi & Lingga 2024 as contextual support, items as researcher contextual adaptation to be tested in pilot); 12/12 gate PASS; **delivery to advisor still a human gate**.
- [DONE] Audit respons integrity & 33-second batch evidence (`07_Review_&_Audit/Respons_Integrity_2026-12-23/LAPORAN_INTEGRITAS_RESPONS.md`, 23 Des 2026): 100/113 dikecualikan dari analisis, disimpan sebagai arsip bukti.
- [DONE] Pilot N=30 validity/reliability, klasik assumption checks, 2-stage mean-centered MRA, and 4-specification robustness (`07_Review_&_Audit/Respons_Integrity_2026-12-23/KESIAPAN_DATA_BAB4.md`, 24 Des 2026; 188 sampel bersih).
- [DONE] Record evidence of FEB/UKRIDA institutional policy confirmation for age ≥17 independent consent (date, medium, confirmed points, evidence path; note if oral only) in `04_Riset_&_Metodologi/LOG_SESI_SECOND_BRAIN.md` and `PROJECT_STATE.md`, then close the prior `[READY]` item.
- [DONE] Lock A1–A5 Plan-First decisions (`2026-12-23T21:30:28Z`): frozen 296-row `.tmp/sheet_responses.csv` (`--max-rows 296 --exclude-batch --split-by none`), retain M2 with pilot note, OLS + HC3 companion, main sample N=188 + sensitivity N=169 via `--split-by none`, `TUGAS AKHIR` transition, Model B Pedoman UKRIDA 2023 structure, 100% 8 West Jakarta subdistricts (`P3`), external archive at `03_Instrumen_&_Data_Survei/03_Output_SPSS_MRA/bab4/`, and honest Bab III wording for the 100-response assisted batch.
- [DONE] Write Bab III batch-100 prose and Bab IV–V (compute complete N=169 OLS+HC3 tables, build PDF/DOCX, pass 12/12 + typography/parity/no-ai-markers gates).
- [DONE] With explicit Arthur approval: review and commit pending work (do not push).
- [DONE] Selesaikan sisa edit tex sinkronisasi N=320: 20 butir dipetakan per baris di `docs/agent/HANDOFF_N320_2026-12-24.md` §3 (komposit, validitas pilot/utama, reliabilitas, normalitas, multikolinearitas, hetero/linearitas [pembalikan naratif BP & kuadratik], persamaan MRA, kelayakan, koefisien, putusan H1–H6 [H4 borderline, H5 tidak didukung, H6 didukung], simple slopes, robustness, pembahasan 4.6, keterbatasan 4.6.7, Bab V) + skrip pembangun + `sync_markdown_from_tex.py` → `build_proposal_word.py` → `extract_frontmatter_pages.py` → `soffice --convert-to pdf` → 4 gerbang verifikasi (`verify_docx_typography.py`, `verify_pdf_docx_parity.py`, `verify_no_ai_markers.py`, dan `run_thesis_graph.py --gate extended` 12/12 PASS). Jangan commit/push tanpa persetujuan Arthur.
- [DONE] Regenerasi `01_Naskah_Utama/images/gambar4_1_simple_slopes.png` dengan angka kanonis N=320 (`2460x1080` RGB via SVG + Brave headless tanpa menambah dependensi `matplotlib`, dan inspeksi visual bersih).
- [DONE] Perbarui `docs/agent/PROJECT_STATE.md`, `docs/agent/OPEN_TASKS.md`, dan `04_Riset_&_Metodologi/LOG_SESI_SECOND_BRAIN.md` ke state kanonis N=320/301 (D46).
- [BLOCKED] Commit/push Git dan penyampaian klarifikasi Q36 ke pembimbing (*human gate*) menunggu persetujuan eksplisit Arthur.
