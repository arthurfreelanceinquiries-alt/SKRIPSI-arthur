# Execution Plan — Roadmap Peningkatan Skripsi ke Target Audit 9,5/10

- **Baseline main:** `6f4ceac6bbf6582f9a3532a757ecf0029fbbbdc3`
- **Working branch:** `improvement/target-audit-9-5`
- **Companion PRD:** `docs/improvement/PRD_PENINGKATAN_MUTU_TARGET_9_5.md`
- **Execution status:** Dataset audit dan reproduksi statistik inti telah dilakukan dari ekspor final 341 respons; revisi naskah substantif, sign-off akademik/etik, diagnostik lanjutan, dan audit format masih berjalan.

## Operating protocol

1. Kerjakan berdasarkan satu sumber data/analisis kanonis.
2. Buat snapshot/backup sebelum perubahan.
3. Setiap perubahan naskah harus memiliki evidence reference (data, output, source, pedoman, atau arahan pembimbing).
4. Jalankan validasi setelah tiap fase dan simpan log.
5. Jangan mengubah `main` sampai review penulis/pembimbing; gunakan draft PR.
6. Jika bukti tidak tersedia, tulis sebagai open issue/limitation, bukan mengarang.
7. Pisahkan revisi format dari revisi metodologi.

## Phase 0 — Repository reconnaissance & evidence freeze (P0)

- [ ] Verifikasi HEAD branch dan file skripsi terbaru.
- [ ] Inventarisasi semua sumber: TeX, DOCX, PDF, Markdown, BibTeX, data mentah, codebook, Google Form/instrumen, skrip, output statistik, pedoman UKRIDA.
- [ ] Identifikasi sumber kanonis untuk setiap angka.
- [ ] Bandingkan status dokumen proyek/dashboard dengan naskah terbaru; tandai artefak yang stale.
- [ ] Buat manifest file, hash, dan tanggal modifikasi untuk data/output.
- [ ] Buat daftar klaim yang belum memiliki bukti.

**Gate 0:** tidak ada perubahan angka atau narasi hasil sampai sumber kanonis ditetapkan.

## Phase 1 — Data integrity and sample adjudication (P0)

- [ ] Reconstruct respondent flow: raw N=341, exclusions=8, primary candidate N=333, conflict subset=30, sensitivity candidate N=303.
- [ ] Inspect wording and raw response records for S4/P4; preserve original responses.
- [ ] Determine whether discrepancy is logically irreconcilable under the actual question wording and skip logic.
- [ ] Draft decision memo comparing N=333 and N=303, with exact rule, strengths, limitations, and implications.
- [ ] Obtain author/supervisor decision on primary sample.
- [ ] Re-run every model on both samples using identical code/specification.
- [ ] Generate a single machine-readable results table and reconcile every manuscript number.

**Gate 1:** primary sample decision is documented; sensitivity is complete; no unexplained N drift.

## Phase 2 — Ethics review (P0; parallel with Phase 1)

- [ ] Inspect consent text and actual recruitment flow.
- [ ] Verify whether any formal institutional review/permission exists.
- [ ] Ask supervisor or authorized UKRIDA office how 17-year-old respondents should be treated for this study, including assent/guardian permission requirements.
- [ ] Record actual procedure, evidence, and any limitation.
- [ ] Revise ethics subsection without implying retroactive approval.

**Gate 2:** ethical account is factually accurate and institutionally checked. If no retrospective remedy exists, disclose limitation rather than fabricate one.

## Phase 3 — Statistical specification and robustness (P0)

- [ ] Reproduce descriptive statistics, reliability, correlations, diagnostics, MRA, HC3, WLS, simple slopes, and N=303 sensitivity.
- [ ] Re-check all p-values, confidence intervals, degrees of freedom, coefficient signs, and rounded values.
- [ ] Investigate RESET: residual-vs-fitted, partial residual/component-plus-residual plots, influential cases, leverage, Cook's distance, and residual patterns.
- [ ] Evaluate theoretically defensible nonlinearity (e.g., pre-specified polynomial terms/splines) only if substantively justified.
- [ ] Report model comparisons transparently; do not select the model with the most favorable p-values.
- [ ] Explain that HC3 adjusts inference for heteroskedasticity; it does not repair functional-form misspecification. WLS likewise requires a defensible variance model.
- [ ] If no defensible alternative is supported, retain transparent caveat: first-order linear interaction model is an approximation.
- [ ] Reconcile ΔR² displayed rounding (e.g., difference of rounded R² may differ by 0.0001 from unrounded ΔR²).
- [ ] Create analysis provenance: script version, package versions, input checksum, run timestamp, output checksum.

**Gate 3:** no unexplained mismatch; model caveats are explicit; statistical claims reproducible.

## Phase 4 — Measurement model and instrument defense (P1)

- [ ] Map each item to construct, dimension, and source/adaptation.
- [ ] Verify whether factor analysis used PCA or common-factor extraction; correct labels throughout.
- [ ] Document extraction, rotation, retention rule, KMO/Bartlett, loading/cross-loading thresholds, and limitations in Bab III.
- [ ] Verify AVE, Fornell–Larcker, HTMT computations and their exact item sets.
- [ ] Evaluate Y–M semantic overlap item-by-item; do not rely on one discriminant-validity statistic as complete proof.
- [ ] Reframe X3 as self-developed exploratory measure; distinguish internal consistency from content validity.
- [ ] Add future validation recommendations (expert review/CVI, cognitive interviews, pilot, CFA) as future work, not completed work.
- [ ] Ensure no post-collection item rewrite is represented as if it were administered.

**Gate 4:** method chapter fully specifies only the procedures actually conducted; instrument limitations are candid.

## Phase 5 — Theory, novelty, and financial-management contribution (P1)

- [ ] Build theory-to-hypothesis matrix for X1, X2, X3, M, and each interaction.
- [ ] Verify conceptual role of S-O-R and avoid claiming unestimated mediation.
- [ ] Separate TCG investment intention/decision studies from impulsive buying outcome studies.
- [ ] Explain relevance to financial management through consumer financial behavior, budgeting/self-control, and purchase decision quality.
- [ ] Bound claims: no inference about realized returns, portfolio performance, debt, or investment effectiveness unless measured.
- [ ] Strengthen gap and novelty with specific comparison table of population, context, constructs, outcome, and method.
- [ ] Recheck every theory citation against original source.

**Gate 5:** every hypothesis has a coherent and accurately cited rationale; contribution is proportionate to measured outcomes.

## Phase 6 — Results discussion and conclusion (P1)

- [ ] Build discussion matrix for H1–H6: estimate, CI, p, direction, theory, prior studies, plausible interpretation, limitation.
- [ ] Explain unsupported H2/H5 without converting non-significance into proof of no effect.
- [ ] Interpret simple slopes and interaction regions accurately.
- [ ] Remove causal verbs unless design supports them; use association language.
- [ ] Rework managerial implications to fit the sampled population and measured behavior.
- [ ] Ensure conclusion answers research questions without adding new findings.
- [ ] Align abstract, executive summary, conclusion, tables, and appendix with final sample/model.

**Gate 6:** discussion is not a restatement of tables and no claim exceeds evidence.

## Phase 7 — Source and bibliography verification (P1)

- [ ] Build claim-to-source matrix for local TCG prices, booster contents, distribution timeline, stores, and community events.
- [ ] Prioritize official Pokémon/authorized distributor and credible local primary sources.
- [ ] Verify each article's DOI, authors, journal, year, methods, sample, and indexing status.
- [ ] Distinguish primary research, review, industry reporting, and contextual sources.
- [ ] Check every in-text citation against BibTeX and bibliography output.
- [ ] Resolve stale or conflicting sources and archive retrieval dates.

**Gate 7:** all material claims have appropriate sources and citation metadata is complete.

## Phase 8 — UKRIDA formal compliance (P1)

- [ ] Compare every front matter and end matter section against 2023 guide.
- [ ] Confirm publication consent, formula list if applicable, author CV, and all required declarations.
- [ ] Correct preliminary Roman page-number position, logo size, bibliography spacing/color, and other identified deviations.
- [ ] Confirm identity/title/NIDN/date details from official sources; leave unresolved fields as placeholders pending confirmation.
- [ ] Regenerate DOCX/PDF from the designated source of truth.
- [ ] Inspect every PDF page visually: pagination, orphan/widow, tables, figures, equation breaks, hyperlinks, blank pages, headers/footers.
- [ ] Verify page count and body-page requirement from final PDF, not stale dashboard metadata.
- [ ] Re-run automated compliance scripts and manually review their false positives/false negatives.

**Gate 8:** final artifacts comply with the guide and are visually inspected.

## Phase 9 — Independent re-audit and defense readiness (P2)

- [ ] Run a blind audit against PRD scorecard.
- [ ] Require evidence for every score ≥9/10.
- [ ] Resolve all critical findings; document accepted limitations.
- [ ] Prepare concise defense memo for sample conflict, ethics, RESET, X3, Y–M overlap, moderation interpretation, and financial-management contribution.
- [ ] Build question bank with page/table/output references.
- [ ] Re-score after corrections; do not pre-award 9.5.

**Release condition:** weighted internal score ≥95/100, no critical unresolved issue, all P0 gates passed, and independent auditor can reproduce critical results.

## Risk register

| Risk | Impact | Mitigation |
|---|---|---|
| Raw data/output missing | Cannot verify claims | **Closed for current 341-row export** after hash-verified upload; do not commit respondent-level raw data to the public repository |
| Sample rule changed post hoc | Selection bias concern | Document rule, supervisor sign-off, dual-sample sensitivity |
| 17-year-old ethics unclear | Ethical defensibility | Institutional confirmation and accurate disclosure |
| RESET persists | Model specification limitation | Diagnostics, theory-led alternatives, candid caveat |
| X3 unvalidated content | Construct validity limitation | Bound claims; no retrospective fabrication |
| Y–M overlap | Criterion contamination | Item-level analysis and qualified interpretation |
| TeX/DOCX/PDF diverge | Final artifact inconsistency | Single source of truth and build verification |
| UKRIDA guide ambiguity | Formal rejection risk | Confirm with official guide/supervisor |

## Required author inputs before closing P0

1. Evidence/status of UKRIDA ethics permission and procedure for 17-year-old respondents.
2. Supervisor's current preference/approval for N=333 vs N=303.
3. Location of raw dataset, questionnaire, codebook, and analysis scripts.
4. Any supervisor feedback not yet represented in repository.

## Progress log

| Phase | Status | Evidence |
|---|---|---|
| 0 Reconnaissance | In progress | Baseline commit verified |
| 1 Sample adjudication | Blocked pending evidence/decision | 30 S4–P4 conflicts identified in prior audit |
| 2 Ethics | Blocked pending author/institution confirmation | 17-year-old respondents identified |
| 3 Statistics | Planned | RESET caveat and diagnostics required |
| 4 Measurement | Planned | Bab III procedure gap identified |
| 5 Theory/contribution | Planned | Scope and construct positioning required |
| 6 Discussion | Planned | H2/H5 and interaction interpretation |
| 7 Sources | Planned | Local factual claims need primary sourcing |
| 8 Formal compliance | Planned | UKRIDA guide findings recorded |
| 9 Re-audit | Not started | Must follow implementation |

---
**Important:** This plan authorizes no data alteration, no fabricated ethics approval, and no automatic sample exclusion. The target is evidence-led academic quality, not p-value optimization.


## Addendum 2026-12-26 — repository evidence reconciliation (new P0 blocker)

A fresh recursive inventory of `main` found multiple analysis snapshots that must not be treated as interchangeable:

- Current `01_Naskah_Utama/Proposal_Arthur_PokemonTCG.tex` reports 341 raw rows, N=333 main, and N=303 sensitivity; it states 30 internal-pilot responses are included in the main sample.
- `03_Instrumen_&_Data_Survei/03_Output_SPSS_MRA/bab4/LAPORAN_BAB4.md` reports a frozen 296-row snapshot, excludes a 100-response timing batch, and reports N=188 main / N=169 sensitivity.
- `03_Instrumen_&_Data_Survei/03_Output_SPSS_MRA/bab4_n328/LAPORAN_BAB4.md` reports a separate 328-row snapshot, N=320 main / N=301 sensitivity.
- `07_Review_&_Audit/Respons_Integrity_2026-12-23/KESIAPAN_DATA_BAB4.md` documents the 296-row snapshot: 100-response batch exclusion, 188 eligible rows, 19 S4/P4 contradictions, and pilot M2 item-total r=0.313 below r-critical 0.361 (pilot self-control alpha 0.750). The same report says the 188-row main sample's M2 is above threshold.
- `log_batch100.csv` and `jeda_33_detik_data.json` show a highly regular timing sequence in a 100-response batch. This is an integrity signal requiring neutral verification; it is not, by itself, proof that responses are fabricated or automated.

**Immediate consequence:** the previously recorded N=333/N=303 cannot be assumed to be the only or latest canonical analysis merely because it appears in the TeX. The repository contains materially different frozen datasets and results. No chapter/table/PDF edits may proceed until the author identifies the authoritative export, its collection cutoff, and the approved treatment of the batch and pilot responses.

### Additional Phase 0 tasks (mandatory)

- [ ] Compare timestamps, respondent counts, form revision IDs, and hashes/metadata for every dataset snapshot.
- [ ] Identify whether the 341-row export is available and recoverable; if not, stop and request it rather than reconstructing it from summaries.
- [ ] Reconcile 296 / 328 / 341 row snapshots and the respective 188 / 320 / 333 analysis populations.
- [ ] Verify whether the 100-row batch is included in the 328/341 snapshots and document the objective exclusion rule, provenance, and supervisor approval.
- [ ] Verify whether pilot respondents were also included in the final analytic sample and whether any item wording or form revision changed after the pilot.
- [ ] Reconcile the pilot M2 result (r=0.313 in the 296-row readiness report) with the thesis claim that all 27 pilot items passed.
- [ ] Verify the actual latest Google Form revision and data freeze; the readiness report dated 2026-12-24 states the form was still accepting responses at that snapshot.
- [ ] Create one immutable canonical dataset plus separate, reproducible analysis populations and logs; keep historical snapshots archived and clearly labeled.

**Gate 0 revised:** no score improvement claim and no substantive thesis rewrite until these discrepancies are resolved. Treat this as a critical blocker, not a cosmetic documentation task.


## Addendum 2026-12-26 — author confirms final dataset = 341

The author explicitly confirmed that the final research dataset contains **341 responses**. Record this as the authoritative dataset selection for the next phase. See `KEPUTUSAN_DATASET_FINAL_341.md`.

### Repository verification result
The raw-data directory `03_Instrumen_&_Data_Survei/02_Data_Mentah_Survei_Excel/` currently contains only `.gitkeep` and the codebook; no 341-row CSV/XLSX/SAV is tracked. The repository contains historic 296-row and 328-row analysis artifacts, but not the raw 341-row export needed to independently reproduce N=333/N=303.

### Phase 0 status update
- [x] Author confirms 341 is the final dataset.
- [x] Record the decision and distinguish historical snapshots.
- [x] Verify raw-data directory contents.
- [ ] Obtain final 341-row raw export and export metadata.
- [ ] Verify Form revision/collection cutoff and pilot/batch provenance.
- [ ] Reproduce 341 → 333 → 303 filtering and all reported results from the raw export.

**Gate 0 remains BLOCKED for empirical implementation** until the raw 341-row export is available. Non-data-dependent documentation and formal checks may proceed, but do not revise statistical results or claims from summaries alone.


## Status Update — 26 Desember 2026: ekspor final 341 respons telah diverifikasi

### Data integrity dan sample adjudication
- [x] Ekspor final 341 baris diterima dan hash input direkam.
- [x] Struktur workbook 342 × 39 diverifikasi; pemetaan mengikuti teks header, bukan posisi kolom.
- [x] Flow 341 → 333 direkonsiliasi: 7 gagal S4 (>12 bulan/tidak pernah), 1 gagal S3, seluruh 8 tidak mengisi 27 butir.
- [x] Pemeriksaan duplikasi vektor, straight-lining seluruh 27 butir, timestamp duplikat, dan urutan timestamp dijalankan.
- [x] Sensitivitas N=303 direkonstruksi dari 30 pasangan S4 “Dalam 6 bulan terakhir” + P4 “0 kali”.
- [x] Reproduksi deskriptif, alpha, MRA N=333, HC3, diagnostik dasar, dan sensitivitas N=303 dicatat dalam laporan terpisah.
- [x] Snapshot lama 296/328 dan batch 100 dibedakan dari ekspor final yang diunggah.
- [ ] Penulis/pembimbing mengesahkan pooling 30 pilot pertama ke N=333.
- [ ] Penulis/pembimbing menyetujui definisi dan interpretasi S4/P4, termasuk 108 pasangan yang hanya ambigu cakupan.
- [ ] Konteks dan provenance batch 100 pada snapshot historis ditutup atau diarsipkan sebagai snapshot yang tidak berlaku untuk ekspor final.
- [ ] Buat artefak machine-readable hasil analisis kanonis dan provenance lengkap (skrip, package versions, input hash, output hash).

### Status fase statistik
Pemeriksaan awal pada file final mereproduksi R² Model 1=0,5539; R² Model 2=0,6589; ΔR²=0,1049. Diagnostik Shapiro–Wilk, Breusch–Pagan, Glejser, dan VIF tidak menunjukkan masalah pada pengujian tersebut, tetapi Ramsey RESET tetap signifikan pada power 2 dan 3 (p<0,001). Blok kuadratik kolektif tidak signifikan (p=0,2359), namun itu tidak menghapus sinyal RESET.

Pekerjaan fase 3 yang masih harus dijalankan:
- [x] residual-vs-fitted dan partial-residual/component-plus-residual plots untuk N=333.
- [ ] leverage, Cook's distance, dan pemeriksaan observasi berpengaruh.
- [ ] validasi ulang WLS dan interval kepercayaan seluruh spesifikasi dengan skrip kanonis.
- [x] Uji robust Wald HC3 untuk tambahan fitted² dan fitted³; sinyal RESET tetap signifikan.
- [ ] spesifikasi alternatif yang dibenarkan teori (bukan pencarian p-value) atau limitation yang disetujui pembimbing.

### Laporan hasil
- `docs/improvement/AUDIT_DATASET_FINAL_341_REKONSILIASI.md`
- `docs/improvement/REPRODUKSI_ANALISIS_DATASET_FINAL_341.md`
- `docs/improvement/KEPUTUSAN_DATASET_FINAL_341.md`

**Batas perubahan:** file mentah responden tidak disalin ke repository. `main` tidak diubah; seluruh dokumen audit berada pada branch kerja dan draft PR.


### Status tambahan fase 3 — diagnostik pengaruh awal

- [x] Hitung leverage, residual studentized eksternal, Cook's distance, DFFITS, dan DFBETAs untuk model utama N=333.
- [x] Lakukan pemeriksaan case-deletion secara diagnostik atas 22 observasi dengan Cook's D > 4/n dan satu observasi dengan Cook's D tertinggi.
- [x] Verifikasi bahwa pola keputusan H1–H6 tidak berubah pada dua uji pengaruh tersebut.
- [x] Inspeksi visual residual-vs-fitted dan component/partial-residual plots (`03_Instrumen_&_Data_Survei/03_Output_SPSS_MRA/final_341/residual_vs_fitted_model2.png`, `partial_residuals_model2.png`).
- [ ] Tinjau observasi ber-leverage tinggi/DFBETAs berdasarkan konteks data dan masukan pembimbing.
- [ ] Dokumentasikan keputusan final tentang kecukupan bentuk fungsional; jangan menghapus observasi hanya karena melewati ambang statistik.


### Status tambahan — audit struktur pengukuran (26 Desember 2026)

- [x] Audit skrip dan koreksi PCA yang sebelumnya salah label EFA.
- [x] Hapus klaim AVE/Fornell–Larcker yang tidak didukung prosedur penghitungan.
- [x] Jalankan analisis paralel 2.000 permutasi, seed 20261226 (empat faktor disarankan).
- [x] Jalankan PAF-Promax lima faktor dan sensitivitas empat faktor.
- [x] Revisi naskah Bab III/IV/V untuk mengungkap ketidakstabilan pemisahan Y–X1.
- [ ] Dosen pembimbing mengesahkan interpretasi struktur pengukuran dan keterbatasannya.
- [ ] CFA pada sampel independen bila waktu, instrumen, dan ketentuan akademik memungkinkan; jangan menyebut PAF sebagai CFA.
- [x] Audit silang semua tabel/abstrak/kesimpulan agar tidak ada klaim validitas konvergen/diskriminan yang tertinggal.

**Gate pengukuran:** sampai sign-off akademik tersedia, penelitian tidak boleh menyatakan validitas diskriminan terkonfirmasi. Koefisien H1 harus dibahas dengan keterbatasan pemisahan Y–X1.


### Reproducibility alignment — pilot pooling default

Audit source review found that `execution/analyze_bab4.py` originally defaulted to `--split-by head`, which excludes the first 30 eligible pilot responses from the analysis sample. That default did not match the final thesis specification (N=333 pools the 30 pilot responses). The pipeline default is now `--split-by none`; excluding the pilot requires the explicit `--split-by head` option.

Canonical run for the final export:
```bash
python execution/analyze_bab4.py \
  --csv "/path/to/final-google-forms-export.xlsx" \
  --split-by none \
  --outdir "03_Instrumen_&_Data_Survei/03_Output_SPSS_MRA/final_341"
```

Do **not** add `--exclude-batch` or `--max-rows` for the uploaded final 341 export. The 100-response timing block belongs to an older snapshot and is not reproduced in the final upload. The canonical run above still requires author/supervisor sign-off on pooling pilot cases before final submission.


### Status tambahan diagnostik bentuk fungsi — 26 Desember 2026

Pemeriksaan visual menunjukkan pola LOWESS melengkung pada residual-versus-fitted. Uji Wald HC3 bersama untuk fitted² dan fitted³ juga signifikan (F(2,323)=25,6108; p=4,74×10⁻¹¹). Empat suku kuadratik individual konstruk tetap tidak signifikan secara bersama (Wald HC3 F(4,321)=1,2927; p=0,2727). Maka RESET bukan sekadar artefak uji OLS standar, tetapi penyebab spesifiknya belum diketahui. Jangan melakukan spesifikasi ulang berbasis p-value; pilih model alternatif hanya jika ada alasan teori yang jelas atau nyatakan sebagai keterbatasan dan minta sign-off pembimbing.
