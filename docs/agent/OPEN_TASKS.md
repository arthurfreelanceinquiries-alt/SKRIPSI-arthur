# Open Tasks — Skripsi Arthur

## CURRENT TASKS — D48 final dataset and thesis quality gate (26 Dec 2026)

- [DONE] Verify the uploaded final Google Forms export (341 rows) by SHA-256, map the 27 Likert items from headers, reconcile 341 → 333, and identify 30 strict S4/P4 inconsistencies plus 108 scope-ambiguous pairs.
- [DONE] Reproduce descriptive statistics, Cronbach's alpha, MRA N=333, HC3, N=303 sensitivity, and demographic distributions from the final export.
- [DONE] Reconcile historical 296/328 snapshots and the legacy 100-timestamp block; label old reports historical and do not apply their exclusions to the final export.
- [DONE] Correct PCA/EFA terminology and withdraw unsupported AVE/Fornell–Larcker claims based on PC1.
- [DONE] Add parallel analysis (2,000 item-wise permutations) and PAF-Promax five-/four-factor exploratory diagnostics; disclose that PA suggests four factors and Y item separation is weaker under that alternative.
- [DONE] Add residual-versus-fitted/component-plus-residual plots; repeat RESET augmentation with HC3 Wald covariance.
- [DONE] Align `execution/analyze_bab4.py` default to `--split-by none`, matching the thesis's N=333 pilot pooling.
- [BLOCKED] Obtain supervisor sign-off that the first 30 eligible complete responses are the internal pilot and may remain pooled; confirm no instrument/procedure change invalidated pooling.
- [BLOCKED] Obtain supervisor sign-off on wording of S4/P4 and on retaining N=333 as primary with N=303 as sensitivity.
- [BLOCKED] Confirm whether the oral FEB/UKRIDA age-17 consent-policy guidance recorded on 24 Dec is sufficient for the institution's requirements; do not claim written ethics/IRB approval without evidence.
- [DONE] Rebuild/synchronize Markdown (`1.523` lines), DOCX, 6 modular frontmatter DOCX, and LibreOffice PDF (`112` pages) from the revised TeX; rerun typography, page parity, bibliography, `run_thesis_graph.py --gate extended` (**12/12 PASS**), `verify_no_ai_markers.py` (**PASS**; PPTX SKIP), `verify_intext_citations.py` (**PASS**), `verify_italic_typography.py` (**PASS**, 0 warnings), `verify_evidence_ledger.py` (**PASS**), and visual page-by-page PNG checks (`docs/improvement/LAPORAN_QA_DAN_INSPEKSI_VISUAL_FINAL.md`). Note: direct `xelatex` compile and `python-pptx` audit remain unrun due to container toolchain absence.
- [DONE] Review substantive discussion/theory, source provenance (56/56 BibTeX–TeX parity, 15/15 ledger verification, 4 bot-challenged Springer/De Gruyter URLs flagged for manual browser check), Phase C regression diagnostics (`diagnose_regression_specification.py` + `provenance_manifest.json`), and formal UKRIDA frontmatter fields (manual NIDN/Kaprodi signature placeholders retained as open administrative gate).
- [DONE] Complete an independent audit scorecard (`docs/improvement/AUDIT_SCORECARD_FINAL_TARGET_9_5.md`): **9.31 / 10 (93.05 / 100)** strictly evidence-based; 9.5/10 remains blocked solely by open advisor/ethics human gates and non-container `xelatex`/`pptx` manual checks.

---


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
- [DONE] Remediasi lengkap 26 temuan audit (`F001–F026`, D47): koreksi atribusi 56 referensi (`mehrabian1974approach` & `uu2013adminduk` ditambahkan; anotasi kerja `pengganti` dihapus; APA 7th BibTeX->MD DP), pembaruan 5 diagram PNG bersih (`Gambar 1.1–4.1`), penambahan `Tabel 4.8` (Fornell-Larcker/HTMT/EFA/Harman CMB), `Tabel 4.17` (kuadratik+interaksi HC3), `Tabel 4.18` (sensitivitas non-batch `N=220`), serta `Lampiran 1A/1B` (38 butir + status adopsi/pengembangan); rebuild DOCX (`619` paragraf, `30` tabel, `56` bookmark DP, `327` sitasi) & PDF (`99` halaman); verifikasi `verify_docx_typography.py` PASS, `verify_pdf_docx_parity.py` PASS, `verify_no_ai_markers.py` PASS (PPTX SKIP tanpa `python-pptx`), dan `run_thesis_graph.py --gate extended` **12/12 PASS**.
- [BLOCKED] Konfirmasi manusia untuk pengisian manual NIDN pembimbing/Kaprodi & nama Kaprodi S1 Manajemen aktif (`G-6` / `F019`), penyampaian klarifikasi `Q36` ke pembimbing (*human gate*), serta persetujuan eksplisit Arthur sebelum `git commit`/`push`.
