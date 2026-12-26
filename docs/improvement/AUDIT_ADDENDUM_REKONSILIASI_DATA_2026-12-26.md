# Audit Addendum — Critical Data Version Reconciliation (2026-12-26)

## Executive finding

A new repository-wide inspection identified materially different survey snapshots and analysis outputs. The thesis currently reports **341 raw / 333 main / 303 sensitivity**, while other tracked analysis artifacts report **296 raw / 188 main / 169 sensitivity** and **328 raw / 320 main / 301 sensitivity**. These cannot all represent the same frozen dataset and inclusion logic.

This is a **critical provenance/reproducibility blocker**. It does not establish which snapshot is correct. The author must identify the final authorized export and collection cutoff before the thesis results are revised.

## Evidence found in main

| Artifact | Snapshot / reported sample | Key issue |
|---|---|---|
| `01_Naskah_Utama/Proposal_Arthur_PokemonTCG.tex` | 341 raw; N=333 main; N=303 sensitivity | Current thesis narrative includes 30 internal-pilot responses in main sample. |
| `03_Instrumen_&_Data_Survei/03_Output_SPSS_MRA/bab4/LAPORAN_BAB4.md` | 296 rows; N=188 main; N=169 sensitivity | Excludes 100-response timing batch; 19 S4/P4 conflicts. |
| `03_Instrumen_&_Data_Survei/03_Output_SPSS_MRA/bab4_n328/LAPORAN_BAB4.md` | 328 rows; N=320 main; N=301 sensitivity | Different snapshot and different batch handling. |
| `07_Review_&_Audit/Respons_Integrity_2026-12-23/KESIAPAN_DATA_BAB4.md` | 296 rows; 100 batch; 188 eligible | Reports pilot M2 r=.313 < r-critical .361; pilot self-control alpha=.750; 19 conflicts. |
| `03_Instrumen_&_Data_Survei/03_Output_SPSS_MRA/bab4/log_batch100.csv` and `07_Review_&_Audit/Respons_Integrity_2026-12-23/jeda_33_detik_data.json` | 100-response batch | Timestamp gaps become unusually regular around 33 seconds. Treat as signal for review, not proof of fabrication. |

## Findings requiring resolution

### F-01 — Dataset lineage conflict (Critical)
Three different row counts and analytic sample sizes are represented in the repository. Establish one authoritative raw export with form revision, export timestamp, collection cutoff, checksum, and documented transformation lineage. Do not copy summary statistics from one snapshot into a manuscript based on another.

### F-02 — Timing batch provenance (Critical)
The 100-row batch was excluded in the 296-row analysis but apparently not excluded in the 328-row report; the thesis uses a 341-row dataset. Review recruitment records, collection channel, event context, consent, eligibility, response provenance, and supervisor-approved criteria. Timestamp regularity alone is insufficient to label responses invalid. Record inclusion/exclusion decisions without inspecting whether they improve significance.

### F-03 — Pilot/main sample overlap (Major)
The 296-row report explicitly says the N=188 main sample includes the pilot (6 pre-batch + 24 post-batch). The thesis also states that 30 internal pilot responses are included in N=333. Confirm whether pilot participants answered the exact final instrument, whether any items/forms were changed, and whether the study protocol permitted pooling. If the pilot identified a failing item or led to instrument changes, pooling requires a defensible methodological explanation and may not be appropriate.

### F-04 — Pilot M2 inconsistency (Major)
The 2026-12-24 readiness report states pilot M2 item-total r=.313, below r-critical .361, while current thesis wording says all 27 pilot items were valid/reliable. Recompute from the exact pilot-only records and item scoring; inspect whether corrected item-total or Pearson item-total was used and reconcile the criterion. Do not silently change the pilot decision.

### F-05 — S4/P4 contradictions (Major)
The 296-row report records 19 contradictions; the current thesis reports 30 in a different snapshot. The sensitivity sample must be derived from the same authoritative dataset and exact rule. Do not infer gift/group purchases absent evidence.

### F-06 — Ethics and minors (Critical)
All three sample snapshots include an age category starting at 17. Verify actual participants under 18 and the institutional protocol for assent/guardian permission. No retroactive ethics approval may be implied.

## Required evidence to close the blocker

1. Authoritative raw export (CSV/XLSX) for the dataset used in the final thesis, or a secure location plus exact export metadata/checksum.
2. Google Form revision history and the date/time at which collection was closed.
3. Pilot participant identifiers/flag and whether they are in the final sample; exact instrument version used by pilot and main participants.
4. Recruitment/provenance evidence for the 100-response timing batch and supervisor-approved inclusion rule.
5. Written confirmation from the author/supervisor about the primary sample definition and institutional ethics guidance for under-18 respondents.

## Safe next action

Freeze the current manuscript and preserve all historical analysis snapshots. Rebuild the analytic dataset only after provenance is resolved. Publish a new deterministic report and then update all thesis outputs from that one source of truth.

**No raw records were changed by this audit addendum. No conclusion is made that the 100 responses are fabricated.**
