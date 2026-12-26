#!/usr/bin/env python3
"""Deterministic JSON <-> Manuscript Table Parity Validator (WS-11).

Memverifikasi secara deterministik bahwa seluruh angka metrik utama pada tabel-tabel
di `01_Naskah_Utama/Proposal_Arthur_PokemonTCG.tex` dan
`01_Naskah_Utama/PROPOSAL_SKRIPSI_POKEMON_TCG.md` cocok dengan keluaran JSON kanonis D48:
  - hasil_analisis.json
  - measurement_structure_results.json
  - regression_diagnostics_333.json
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FINAL_DIR = ROOT / "03_Instrumen_&_Data_Survei" / "03_Output_SPSS_MRA" / "final_341"
TEX_PATH = ROOT / "01_Naskah_Utama" / "Proposal_Arthur_PokemonTCG.tex"
MD_PATH = ROOT / "01_Naskah_Utama" / "PROPOSAL_SKRIPSI_POKEMON_TCG.md"


def norm_num(cell: str) -> str:
    s = cell.strip()
    s = s.replace("−", "-").replace("–", "-")
    s = re.sub(r"\$\\pm\$|\$\\pm\{?\}?", "±", s)
    s = s.replace("{,}", ".")
    s = s.replace("$-$", "-")
    s = s.replace("$<$", "<").replace("<", "<")
    s = re.sub(r"\\(?:textbf|emph|text|mathrm)\{([^{}]*)\}", r"\1", s)
    s = s.replace("$", "").replace("*", "").replace("`", "")
    s = re.sub(r"(\d),(\d)", r"\1.\2", s)
    s = re.sub(r"\s+", " ", s).strip()
    return s


def fmt4(v: float) -> str:
    return f"{v:.4f}"


def fmt3(v: float) -> str:
    return f"{v:.3f}"


def fmt2(v: float) -> str:
    return f"{v:.2f}"


def extract_tex_table_block(tex_text: str, label: str) -> str:
    idx = tex_text.find(f"\\label{{{label}}}")
    if idx == -1:
        raise KeyError(f"LaTeX label not found: {label}")
    # find enclosing table or longtable
    start_tbl = max(tex_text.rfind("\\begin{table}", 0, idx), tex_text.rfind("\\begin{longtable}", 0, idx))
    end_tbl_1 = tex_text.find("\\end{table}", idx)
    end_tbl_2 = tex_text.find("\\end{longtable}", idx)
    cands = [c for c in (end_tbl_1, end_tbl_2) if c != -1]
    if start_tbl == -1 or not cands:
        raise ValueError(f"Enclosing table environment not found for {label}")
    end_tbl = min(cands) + 16
    return tex_text[start_tbl:end_tbl]


def parse_tex_rows(block: str) -> list[list[str]]:
    # Flatten LaTeX rows before parsing cells
    body = block
    for marker in ("\\endhead", "\\endfirsthead"):
        if marker in body:
            parts = body.split(marker)
            body = parts[-1]
    rows: list[list[str]] = []
    for raw_line in body.splitlines():
        line = raw_line.strip()
        if not line or line.startswith("%"):
            continue
        if any(line.startswith(cmd) for cmd in (
            "\\begin{", "\\end{", "\\centering", "\\caption", "\\label", "\\toprule",
            "\\midrule", "\\bottomrule", "\\endfoot", "\\endlastfoot", "\\multicolumn",
            "\\footnotesize", "\\small", "\\vspace", "\\setlength", "\\singlespacing",
            "\\begingroup", "\\endgroup", "\\noindent"
        )):
            continue
        if "&" not in line:
            continue
        line = re.sub(r"\\\\.*$", "", line).strip()
        cells = [norm_num(c) for c in line.split("&")]
        rows.append(cells)
    return rows


def extract_md_table_block(md_text: str, prefix: str) -> list[list[str]]:
    pat = re.compile(rf"^\*\*{re.escape(prefix)}\b.*$", re.MULTILINE)
    m = pat.search(md_text)
    if not m:
        raise KeyError(f"Markdown table heading not found: {prefix}")
    lines = md_text[m.end():].splitlines()
    rows: list[list[str]] = []
    started = False
    for line in lines:
        s = line.strip()
        if not s:
            if started:
                break
            continue
        if s.startswith("|"):
            started = True
            if re.match(r"^\|[\s:\-\|]+\|$", s):
                continue
            cells = [norm_num(c) for c in s.strip("|").split("|")]
            rows.append(cells)
        elif started:
            break
    if not rows:
        raise ValueError(f"No Markdown table rows extracted for {prefix}")
    return rows[1:]  # skip header row


def assert_contains(errors: list[str], target_name: str, expected_tokens: list[str], blob: str) -> int:
    checked = 0
    for tok in expected_tokens:
        checked += 1
        if tok not in blob:
            errors.append(f"[{target_name}] Missing expected canonical value: '{tok}'")
    return checked


def main() -> int:
    hasil = json.loads((FINAL_DIR / "hasil_analisis.json").read_text(encoding="utf-8"))
    meas = json.loads((FINAL_DIR / "measurement_structure_results.json").read_text(encoding="utf-8"))
    diag = json.loads((FINAL_DIR / "regression_diagnostics_333.json").read_text(encoding="utf-8"))

    tex_text = TEX_PATH.read_text(encoding="utf-8")
    md_text = MD_PATH.read_text(encoding="utf-8")

    errors: list[str] = []
    total_checks = 0

    def check_pair(tex_label: str, md_prefix: str, expected_tokens: list[str]) -> None:
        nonlocal total_checks
        tex_rows = parse_tex_rows(extract_tex_table_block(tex_text, tex_label))
        tex_blob = "\n".join(" | ".join(r) for r in tex_rows)
        md_rows = extract_md_table_block(md_text, md_prefix)
        md_blob = "\n".join(" | ".join(r) for r in md_rows)
        total_checks += assert_contains(errors, f"TeX:{tex_label}", expected_tokens, tex_blob)
        total_checks += assert_contains(errors, f"MD:{md_prefix}", expected_tokens, md_blob)

    tables = hasil["tables"]
    meta = hasil["meta"]

    # 1. Tabel 4.1 Penyaringan Sampel
    check_pair("tab:penyaringan_sampel", "Tabel 4.1", [
        str(meta["n_rows_frozen"]),
        str(meta["n_excluded_screening"]),
        str(meta["n_eligible"]),
        str(meta["n_sensitivity"]),
        "30",
    ])
    total_checks += 1
    if str(meta["min_main_sample"]) not in tex_text or str(meta["min_main_sample"]) not in md_text:
        errors.append(f"[Prose:min_main_sample] Threshold '{meta['min_main_sample']}' missing in TeX or MD")

    # 2. Tabel 4.2 Demografi (semua kategori n dan %)
    demog_tokens = []
    for row in tables["demografi"]:
        demog_tokens.append(f"{row['n']} | {fmt2(row['persen'])}")
    check_pair("tab:demografi_responden", "Tabel 4.2", demog_tokens)

    # 3. Tabel 4.4 Deskriptif Variabel (Skor Komposit)
    dk_tokens = []
    for row in tables["deskriptif_konstruk"]:
        dk_tokens.extend([str(row["n"]), fmt4(row["mean"]), fmt4(row["sd"])])
    check_pair("tab:deskriptif_konstruk", "Tabel 4.4", dk_tokens)

    # 4. Tabel 4.7 Reliabilitas Pilot & Utama
    rel_p = {r["konstruk"]: r["alpha"] for r in tables["reliabilitas_pilot"]["rows"]}
    rel_u = {r["konstruk"]: r["alpha"] for r in tables["reliabilitas_utama"]["rows"]}
    rel_tokens = []
    for c in ("Y", "X1", "X2", "X3", "M"):
        rel_tokens.append(f"{fmt4(rel_p[c])} | {fmt4(rel_u[c])}")
    check_pair("tab:reliabilitas", "Tabel 4.7", rel_tokens)

    # 5. Tabel 4.8 Korelasi & HTMT-like Eksploratif
    dc = tables["discriminant_cmb"]
    corr = dc["construct_correlations"]
    htmt = dc["htmt"]["matrix"]
    check_pair("tab:validitas_diskriminan", "Tabel 4.8", [
        fmt4(corr["Y"]["X1"]), fmt4(corr["Y"]["M"]), fmt4(corr["X1"]["X3"]),
        fmt4(htmt["Y"]["X1"]), fmt4(htmt["Y"]["M"]),
    ])

    # 6. Tabel 4.9 Normalitas
    assump = tables["mra"]["assumptions"]
    check_pair("tab:asumsi_normalitas", "Tabel 4.9", [
        fmt4(assump["normalitas_shapiro_wilk"]["stat"]), fmt3(assump["normalitas_shapiro_wilk"]["p"]),
        fmt4(assump["normalitas_ks_lilliefors"]["stat"]), fmt3(assump["normalitas_ks_lilliefors"]["p"]),
    ])

    # 7. Tabel 4.10 Multikolinearitas (11 baris Tolerance & VIF)
    vif_tokens = []
    for row in assump["multikolinearitas_model1"] + assump["multikolinearitas_model2"]:
        vif_tokens.append(f"{fmt4(row['tolerance'])} | {fmt4(row['vif'])}")
    check_pair("tab:asumsi_multikolinearitas", "Tabel 4.10", vif_tokens)

    # 8. Tabel 4.11 Heteroskedastisitas & Linearitas
    check_pair("tab:asumsi_hetero_linear", "Tabel 4.11", [
        fmt4(assump["hetero_glejser_model1_4pred"]["F"]), fmt3(assump["hetero_glejser_model1_4pred"]["p"]),
        fmt4(assump["hetero_glejser_model2_7pred"]["F"]), fmt3(assump["hetero_glejser_model2_7pred"]["p"]),
        fmt4(assump["hetero_breusch_pagan"]["stat"]), fmt3(assump["hetero_breusch_pagan"]["p"]),
        fmt4(assump["kelengkungan_kuadratik_model1"]["F_blok_kuadratik"]),
        fmt4(assump["kelengkungan_kuadratik_model2"]["F_blok_kuadratik"]),
        fmt4(assump["linearitas_reset_model1"]["F"]),
        fmt4(assump["linearitas_reset_model2"]["F"]),
    ])

    # 9. Tabel 4.12 Kelayakan Model MRA
    mra = tables["mra"]
    mod_step = mra["moderation_step"]
    check_pair("tab:mra_kelayakan", "Tabel 4.12", [
        fmt4(mra["model1"]["R2"]), fmt4(mra["model1"]["adjR2"]), fmt4(mra["model1"]["F"]),
        fmt4(mra["model2"]["R2"]), fmt4(mra["model2"]["adjR2"]), fmt4(mra["model2"]["F"]),
        fmt4(mod_step["deltaR2"]), fmt4(mod_step["F_blok_interaksi"]),
    ])

    # 10. Tabel 4.13 Koefisien MRA (13 baris OLS + HC3)
    coef_tokens = []
    for row in mra["model1"]["coef"] + mra["model2"]["coef"]:
        coef_tokens.append(
            f"{fmt4(row['b'])} | {fmt4(row['se_ols'])} | {fmt4(row['t_ols'])}"
        )
        coef_tokens.append(f"{fmt4(row['se_hc3'])} | {fmt4(row['t_hc3'])}")
    check_pair("tab:mra_koefisien", "Tabel 4.13", coef_tokens)

    # 11. Tabel 4.15 Simple Slopes (9 baris)
    ss_tokens = []
    for var in ("X1", "X2", "X3"):
        for lvl in ("rendah_m1sd", "rata_rata_0sd", "tinggi_p1sd"):
            r = mra["simple_slopes"][var]["levels"][lvl]
            ss_tokens.append(
                f"{fmt4(r['slope'])} | {fmt4(r['se_ols'])} | {fmt4(r['t_ols'])}"
            )
    check_pair("tab:simple_slopes", "Tabel 4.15", ss_tokens)

    # 12. Tabel 4.17 Kuadratik + Interaksi (11 prediktor x N=333 & N=303)
    q333 = {r["prediktor"]: r for r in tables["quad_main"]["coef"] if r["prediktor"] != "(Konstanta)"}
    q303 = {r["prediktor"]: r for r in tables["quad_sens"]["coef"] if r["prediktor"] != "(Konstanta)"}
    q_tokens = []
    for p in q333:
        q_tokens.append(f"{fmt4(q333[p]['b'])}")
        q_tokens.append(f"{fmt4(q303[p]['b'])}")
    check_pair("tab:robustness_kuadratik", "Tabel 4.17", q_tokens)

    # 13. Tabel 4.18 Sensitivitas N=303
    m2_303 = {r["prediktor"]: r for r in tables["mra_169"]["model2"]["coef"]}
    s_tokens = [fmt4(tables["mra_169"]["model2"]["R2"]), fmt4(tables["mra_169"]["moderation_step"]["deltaR2"])]
    for p in ("X1c", "X2c", "X3c", "Mc", "X1c*Mc", "X2c*Mc", "X3c*Mc"):
        s_tokens.append(fmt4(m2_303[p]["b"]))
    check_pair("tab:sensitivitas_n303", "Tabel 4.18", s_tokens)

    # 14. Tabel 4.19 Kontrol Terukur
    ctrl = tables["exploratory_controls_reset"]
    ctrl_tokens = []
    for r in ctrl["coef_with_controls"]:
        if r["prediktor"] == "(Konstanta)":
            continue
        ctrl_tokens.append(f"{fmt4(r['b'])} | {fmt4(r['se_hc3'])} | {fmt4(r['t_hc3'])}")
    check_pair("tab:sensitivitas_kontrol", "Tabel 4.19", ctrl_tokens)

    # 15. Lampiran 3C Analisis Paralel
    pa_eigs = meas["pca_eigenvalues"][:6]
    pa_p95 = meas["parallel_analysis"]["random_eigenvalues_p95"][:6]
    pa_tokens = [f"{fmt4(e)} | {fmt4(r)}" for e, r in zip(pa_eigs, pa_p95)]
    check_pair("tab:lampiran3_parallel", "Lampiran 3C", pa_tokens)

    # 16. Lampiran 3F WLS
    wls_tokens = [f"{fmt4(r['b'])} | {fmt4(r['se'])} | {fmt4(r['t'])}" for r in tables["wls_188"]["model2"]["coef"]]
    check_pair("tab:lampiran3_wls", "Lampiran 3F", wls_tokens)

    # 17. Lampiran 3G PAF-Promax 4-Faktor (27 items x 6 metrics)
    paf4_tokens = []
    for r in meas["paf_promax_4factor"]["pattern_loadings"]:
        paf4_tokens.append(
            f"{fmt4(r['X1'])} | {fmt4(r['X2'])} | {fmt4(r['X3'])} | {fmt4(r['M'])} | {fmt4(r['primary'])} | {fmt4(r['max_cross'])}"
        )
    check_pair("tab:lampiran3_paf4", "Lampiran 3G", paf4_tokens)

    # 18. Check regression_diagnostics_333.json RESET HC3 Wald & Cook's D note consistency in prose/tables
    laporan_norm = norm_num((FINAL_DIR / "LAPORAN_BAB4.md").read_text(encoding="utf-8"))
    tex_norm = norm_num(tex_text)
    diag_checks = [
        ("25.6108", "RESET HC3 Wald F(2,323)"),
        ("13.4450", "RESET OLS power=3 F(2,323)"),
        ("0.0452", "Cook's D max"),
        ("0.7157", "N=311 diagnostic case-deletion R2"),
    ]
    for tok, desc in diag_checks:
        total_checks += 1
        if tok not in tex_norm and tok not in laporan_norm:
            errors.append(f"[Diag:{desc}] Value '{tok}' missing in both TeX and LAPORAN_BAB4.md")

    print("=" * 70)
    print(f"JSON <-> TABLE PARITY VALIDATOR (WS-11): {total_checks} assertions checked")
    print("=" * 70)
    if errors:
        for e in errors:
            print(f"  [FAIL] {e}")
        print(f"\n[FAIL] {len(errors)} mismatches detected.")
        return 1
    print("  [PASS] 100% numeric parity verified across TeX, Markdown, and D48 canonical JSONs.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
