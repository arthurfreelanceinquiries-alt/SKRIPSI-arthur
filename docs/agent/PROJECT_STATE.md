# Project State — Skripsi Arthur

Last verified: 2026-12-10 (WIB)
Status: manuscript current (63 pages, 12/12 PASS); live form updated to revisionId `00000030` (consent B4 + campus email verified); pilot collection underway (11 responses); X3 source provenance clarification open (`F001–F002`).

## Canonical project

- Repository root: this directory (`.`).
- Model: Hedonic Motivation ($X_1$), Desire for Completeness ($X_2$), Speculative Motive ($X_3$) → Impulsive Buying ($Y$); Self-Control ($M$) neutral moderation (`memoderasi`).
- Sample wording: minimum 111 respondents (outside pilot N=30).
- Instrument: 27 first-order items (`Y=6, X1=5, X2=5, X3=5, M=6`), plus consent (`C0`), 4 screening items (`S1–S4`), and 6 profile items (`P1, P2, P3, P3a, P4, P5`).

## Verified instrument state (2026-12-10)

- Live Form ID: `1W23UT6NnR1xchMGuQK_cIVctXGI3xPfPAUwsUJ7Z0Ws` (linked sheet `15Qr6064kOsp6x2ALlQr3QwZvba7JVDhQRVPhxk-SjhQ`).
- `forms.get` revisionId: **`00000030`** (history: `0000002c` P3a → `0000002f` B4 consent → `00000030` email `arthur.312023002@civitas.ukrida.ac.id`).
- Structure: 50 items, 12 `pageBreakItem` (13 actual pages), 38 questions (33 required), 27 Likert items.
- Consent description (1174 chars): includes voluntary participation, non-collection of respondent identity, retention until thesis defense completion then deletion, restricted access (researcher + advisor only), and campus contact `arthur.312023002@civitas.ukrida.ac.id`.
- S1–S4 remain 4 separate pages (mandatory; merging breaks Google Forms per-page option routing).
- S3 uses inclusive "MINIMAL SALAH SATU" wording; P5 lists marketplace first; P3a records linkage type (sits in rightmost column 39 of Google Sheets).
- `emailCollectionType`: `DO_NOT_COLLECT`. `publishSettings`: `isPublished=true`, `isAcceptingResponses=true`.
- Live response count (read-only count check 2026-12-10): **11** responses (pilot N=30 in progress; main survey N≥111 separate).

## Current gates

- Manuscript Extended Quality Gates: **12/12 PASS** (`G1–G9 + X1, X3, X4`).
- Three-versus-four screening wording in manuscript (`Proposal_Arthur_PokemonTCG.tex` / PDF): **reconciled** (commit `a3e1a99` / `11bc2b1`).
- Privacy, retention, restricted access, and campus email on live form: **closed & verified** (`0000002f` / `00000030`).
- X3 source provenance (`F001–F002` in `07_Review_&_Audit/Form_Readiness_2026-12-04/instrument-review.md`): **open** — clarify Colline (2024) & Aryadi & Lingga (2024) as behavioral-finance/TCG context and researcher-developed contextual adaptation rather than validated 5-item card scale; settle wording before advisor reporting / main survey.
- Institutional age-17 rule confirmation with FEB/UKRIDA: **open question** (tracked as documentary confirmation).
- Pilot N=30 validity/reliability check: **in progress** (11/30 responses collected; SPSS/reliability run awaits N=30).
- Main survey release / Bab IV–V drafting: **blocked** until pilot N=30 psychometric check and X3 provenance cleanup finish.

## Tooling & Harness Transfer (2026-12-10)

- Migrated from Hermes (`skripsi-orchestrator` + `google-workspace` + `paper-audit` + `thesis-orchestration`) into Antigravity `arthur-hq` plugin and `execution/google_forms_api.py` (Drive-scope Forms API access via `~/.gemini/antigravity/google_auth/google_token.json`).
- `PATCH_D45_S3_P5_P3a.gs` is **SUPERSEDED**; do not run legacy `.gs` patch scripts against the live form.
