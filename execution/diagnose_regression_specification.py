#!/usr/bin/env python3
"""
diagnose_regression_specification.py — Phase C Regression Specification & Influence Diagnostics.

Produces aggregate-only diagnostics (zero respondent-level data):
1. Leverage, externally studentized residuals, Cook's Distance, DFFITS, DFBETAs.
2. Diagnostic case-deletion checks (Cook's D > 4/n and top Cook's D observation).
3. HC3-robust Wald test for Ramsey RESET augmentation (fitted^2 + fitted^3) and
   four pre-specified quadratic terms (X1c^2, X2c^2, X3c^2, Mc^2).
4. Aggregate SVG/PNG plots (residual-vs-fitted with LOWESS, partial residuals)
   rendered via headless Brave/Chromium without requiring matplotlib.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import os
import platform
import shutil
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

import numpy as np
import pandas as pd
import scipy
import statsmodels
import statsmodels.api as sm
from statsmodels.nonparametric.smoothers_lowess import lowess
from statsmodels.stats.diagnostic import linear_reset

sys.path.insert(0, str(Path(__file__).resolve().parent))
from analyze_bab4 import CONSTRUCTS, derive_include, load_raw, map_screening_and_demo_values, normalize_columns, to_numeric_likert


def _render_svg_to_png(svg_path: Path, png_path: Path, width: int, height: int) -> bool:
    browser = shutil.which("brave-browser") or shutil.which("google-chrome") or shutil.which("chromium")
    if not browser:
        return False
    html_path = svg_path.with_suffix(".html")
    svg_text = svg_path.read_text(encoding="utf-8")
    html = (
        f"<!DOCTYPE html><html><body style='margin:0;padding:0;overflow:hidden;background:#fff;'>"
        f"{svg_text}</body></html>"
    )
    html_path.write_text(html, encoding="utf-8")
    try:
        cmd = [
            browser,
            "--headless=new",
            "--disable-gpu",
            "--no-sandbox",
            "--hide-scrollbars",
            f"--window-size={width},{height}",
            f"--screenshot={png_path}",
            html_path.resolve().as_uri(),
        ]
        res = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
        return res.returncode == 0 and png_path.exists()
    finally:
        if html_path.exists():
            html_path.unlink()


def _make_scatter_svg(
    points_x: np.ndarray,
    points_y: np.ndarray,
    lowess_x: np.ndarray,
    lowess_y: np.ndarray,
    title: str,
    xlabel: str,
    ylabel: str,
    zero_line: bool = True,
    width: int = 920,
    height: int = 580,
) -> str:
    pad_l, pad_r, pad_t, pad_b = 82, 36, 56, 68
    pw = width - pad_l - pad_r
    ph = height - pad_t - pad_b

    xmin, xmax = float(np.min(points_x)), float(np.max(points_x))
    ymin, ymax = float(np.min(points_y)), float(np.max(points_y))
    xpad = 0.06 * (xmax - xmin if xmax > xmin else 1.0)
    ypad = 0.08 * (ymax - ymin if ymax > ymin else 1.0)
    xmin, xmax = xmin - xpad, xmax + xpad
    ymin, ymax = ymin - ypad, ymax + ypad

    def sx(v: float) -> float:
        return pad_l + (v - xmin) / (xmax - xmin) * pw

    def sy(v: float) -> float:
        return pad_t + ph - (v - ymin) / (ymax - ymin) * ph

    elems = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">',
        '<rect width="100%" height="100%" fill="#ffffff"/>',
        f'<text x="{width/2:.1f}" y="32" text-anchor="middle" font-family="DejaVu Sans, Arial" font-size="16" font-weight="bold" fill="#111111">{title}</text>',
        f'<rect x="{pad_l}" y="{pad_t}" width="{pw}" height="{ph}" fill="#fafafa" stroke="#333333" stroke-width="1.2"/>',
    ]

    for tick in np.linspace(xmin, xmax, 6):
        tx = sx(float(tick))
        elems.append(f'<line x1="{tx:.1f}" y1="{pad_t}" x2="{tx:.1f}" y2="{pad_t+ph}" stroke="#e5e5e5" stroke-width="1"/>')
        elems.append(f'<text x="{tx:.1f}" y="{pad_t+ph+22}" text-anchor="middle" font-family="DejaVu Sans, Arial" font-size="12" fill="#222222">{tick:.2f}</text>')

    for tick in np.linspace(ymin, ymax, 6):
        ty = sy(float(tick))
        elems.append(f'<line x1="{pad_l}" y1="{ty:.1f}" x2="{pad_l+pw}" y2="{ty:.1f}" stroke="#e5e5e5" stroke-width="1"/>')
        elems.append(f'<text x="{pad_l-10}" y="{ty+4:.1f}" text-anchor="end" font-family="DejaVu Sans, Arial" font-size="12" fill="#222222">{tick:.2f}</text>')

    if zero_line and ymin < 0 < ymax:
        zy = sy(0.0)
        elems.append(f'<line x1="{pad_l}" y1="{zy:.1f}" x2="{pad_l+pw}" y2="{zy:.1f}" stroke="#666666" stroke-width="1.2" stroke-dasharray="5,4"/>')

    for x, y in zip(points_x, points_y):
        elems.append(f'<circle cx="{sx(float(x)):.2f}" cy="{sy(float(y)):.2f}" r="3.1" fill="#1f5a8a" fill-opacity="0.58"/>')

    pts = " ".join(f"{sx(float(x)):.2f},{sy(float(y)):.2f}" for x, y in zip(lowess_x, lowess_y))
    elems.append(f'<polyline fill="none" stroke="#b91c1c" stroke-width="2.5" points="{pts}"/>')

    elems.append(f'<text x="{pad_l + pw/2:.1f}" y="{height - 16}" text-anchor="middle" font-family="DejaVu Sans, Arial" font-size="13" font-weight="bold" fill="#111111">{xlabel}</text>')
    elems.append(f'<text x="22" y="{pad_t + ph/2:.1f}" text-anchor="middle" font-family="DejaVu Sans, Arial" font-size="13" font-weight="bold" fill="#111111" transform="rotate(-90 22 {pad_t + ph/2:.1f})">{ylabel}</text>')
    elems.append("</svg>")
    return "\n".join(elems)


def _make_partial_grid_svg(panels: list[dict], width: int = 1280, height: int = 960) -> str:
    pw_tot, ph_tot = width // 2, (height - 56) // 2
    elems = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">',
        '<rect width="100%" height="100%" fill="#ffffff"/>',
        f'<text x="{width/2:.1f}" y="30" text-anchor="middle" font-family="DejaVu Sans, Arial" font-size="18" font-weight="bold" fill="#111111">Component-Plus-Residual Plots Model 2 MRA (N = 333)</text>',
    ]
    for idx, pan in enumerate(panels):
        gx = (idx % 2) * pw_tot
        gy = 52 + (idx // 2) * ph_tot
        pad_l, pad_r, pad_t, pad_b = 72, 24, 38, 60
        pw = pw_tot - pad_l - pad_r
        ph = ph_tot - pad_t - pad_b
        px, py = pan["x"], pan["y"]
        xmin, xmax = float(np.min(px)), float(np.max(px))
        ymin, ymax = float(np.min(py)), float(np.max(py))
        xpad = 0.06 * (xmax - xmin)
        ypad = 0.08 * (ymax - ymin)
        xmin, xmax = xmin - xpad, xmax + xpad
        ymin, ymax = ymin - ypad, ymax + ypad

        def sx(v: float) -> float:
            return gx + pad_l + (v - xmin) / (xmax - xmin) * pw

        def sy(v: float) -> float:
            return gy + pad_t + ph - (v - ymin) / (ymax - ymin) * ph

        elems.append(f'<text x="{gx + pad_l + pw/2:.1f}" y="{gy + 22}" text-anchor="middle" font-family="DejaVu Sans, Arial" font-size="14" font-weight="bold" fill="#111111">{pan["title"]}</text>')
        elems.append(f'<rect x="{gx+pad_l}" y="{gy+pad_t}" width="{pw}" height="{ph}" fill="#fafafa" stroke="#333333" stroke-width="1"/>')
        for x, y in zip(px, py):
            elems.append(f'<circle cx="{sx(float(x)):.2f}" cy="{sy(float(y)):.2f}" r="2.6" fill="#1f5a8a" fill-opacity="0.52"/>')
        lx1, lx2 = float(np.min(px)), float(np.max(px))
        ly1, ly2 = pan["slope"] * lx1, pan["slope"] * lx2
        elems.append(f'<line x1="{sx(lx1):.2f}" y1="{sy(ly1):.2f}" x2="{sx(lx2):.2f}" y2="{sy(ly2):.2f}" stroke="#111111" stroke-width="1.6" stroke-dasharray="5,4"/>')
        pts = " ".join(f"{sx(float(x)):.2f},{sy(float(y)):.2f}" for x, y in zip(pan["lx"], pan["ly"]))
        elems.append(f'<polyline fill="none" stroke="#b91c1c" stroke-width="2.2" points="{pts}"/>')
        elems.append(f'<text x="{gx + pad_l + pw/2:.1f}" y="{gy + ph_tot - 12}" text-anchor="middle" font-family="DejaVu Sans, Arial" font-size="12" fill="#222222">{pan["xlabel"]}</text>')
    elems.append("</svg>")
    return "\n".join(elems)


def _fit_m2(df_sub: pd.DataFrame):
    d = df_sub.copy()
    for col in ["X1", "X2", "X3", "M"]:
        d[f"{col}c"] = d[col] - d[col].mean()
    d["X1c*Mc"] = d["X1c"] * d["Mc"]
    d["X2c*Mc"] = d["X2c"] * d["Mc"]
    d["X3c*Mc"] = d["X3c"] * d["Mc"]
    cols = ["X1c", "X2c", "X3c", "Mc", "X1c*Mc", "X2c*Mc", "X3c*Mc"]
    X = sm.add_constant(d[cols])
    ols = sm.OLS(d["Y"], X).fit()
    hc3 = sm.OLS(d["Y"], X).fit(cov_type="HC3")
    return d, X, ols, hc3, cols


def main() -> int:
    ap = argparse.ArgumentParser(description="Phase C regression diagnostics & plots")
    ap.add_argument("--input", required=True, type=Path)
    ap.add_argument("--outdir", required=True, type=Path)
    args = ap.parse_args()

    args.outdir.mkdir(parents=True, exist_ok=True)
    input_sha256 = hashlib.sha256(args.input.read_bytes()).hexdigest()

    raw = load_raw(str(args.input))
    norm = normalize_columns(raw)
    mapped = map_screening_and_demo_values(norm)
    lik = to_numeric_likert(mapped)
    scr = derive_include(lik)
    df = scr.loc[scr["INCLUDE"] == 1].copy().reset_index(drop=True)
    for c, items in CONSTRUCTS.items():
        df[c] = df[items].astype(float).mean(axis=1)

    d, X, ols, hc3, cols = _fit_m2(df)
    n, p = X.shape
    infl = ols.get_influence()
    hat = infl.hat_matrix_diag
    rstud = infl.resid_studentized_external
    cooks_d = infl.cooks_distance[0]
    dffits = infl.dffits[0]
    dfbetas = infl.dfbetas

    thr_lev2 = 2 * p / n
    thr_lev3 = 3 * p / n
    thr_cook = 4 / n
    thr_dffits = 2 * math.sqrt(p / n)
    thr_dfbeta = 2 / math.sqrt(n)

    # Case-deletion sensitivity (diagnostic only; zero exclusions in canonical sample)
    mask_no_cook4n = cooks_d <= thr_cook
    top_cook_idx = int(np.argmax(cooks_d))
    mask_no_top1 = np.ones(n, dtype=bool)
    mask_no_top1[top_cook_idx] = False

    def _summarize_hc3(sub_df):
        _, _, o_s, h_s, _ = _fit_m2(sub_df)
        return {
            "n": int(len(sub_df)),
            "R2": round(float(o_s.rsquared), 4),
            "adjR2": round(float(o_s.rsquared_adj), 4),
            "coefs": {
                k: {
                    "b": round(float(h_s.params[k]), 4),
                    "se_hc3": round(float(h_s.bse[k]), 4),
                    "p_hc3": round(float(h_s.pvalues[k]), 6),
                }
                for k in cols
            },
        }

    # HC3 Wald RESET & 4 quadratic terms
    fitted = ols.fittedvalues.to_numpy()
    X_reset = X.copy()
    X_reset["fit2"] = fitted ** 2
    X_reset["fit3"] = fitted ** 3
    hc3_reset = sm.OLS(d["Y"], X_reset).fit(cov_type="HC3")
    R_reset = np.zeros((2, X_reset.shape[1]))
    R_reset[0, X_reset.columns.get_loc("fit2")] = 1.0
    R_reset[1, X_reset.columns.get_loc("fit3")] = 1.0
    wald_reset = hc3_reset.f_test(R_reset)

    X_quad = X.copy()
    for qcol in ["X1c", "X2c", "X3c", "Mc"]:
        X_quad[f"{qcol}^2"] = d[qcol] ** 2
    ols_quad = sm.OLS(d["Y"], X_quad).fit()
    hc3_quad = sm.OLS(d["Y"], X_quad).fit(cov_type="HC3")
    R_quad = np.zeros((4, X_quad.shape[1]))
    for i, qcol in enumerate(["X1c^2", "X2c^2", "X3c^2", "Mc^2"]):
        R_quad[i, X_quad.columns.get_loc(qcol)] = 1.0
    wald_quad_ols = ols_quad.f_test(R_quad)
    wald_quad_hc3 = hc3_quad.f_test(R_quad)

    reset_ols_p2 = linear_reset(ols, power=2, use_f=True)
    reset_ols_p3 = linear_reset(ols, power=3, use_f=True)

    # Deciles of fitted values
    dec_df = pd.DataFrame({"fitted": fitted, "resid": ols.resid.to_numpy()})
    dec_df["decile"] = pd.qcut(dec_df["fitted"], 10, labels=False) + 1
    decile_summary = [
        {
            "decile": int(dec),
            "n": int(len(g)),
            "fitted_mean": round(float(g["fitted"].mean()), 4),
            "resid_mean": round(float(g["resid"].mean()), 4),
            "resid_sd": round(float(g["resid"].std(ddof=1)), 4),
        }
        for dec, g in dec_df.groupby("decile")
    ]

    # Render aggregate diagnostic plots (SVG + PNG)
    lw_rf = lowess(ols.resid.to_numpy(), fitted, frac=0.45, return_sorted=True)
    svg_rf = _make_scatter_svg(
        fitted,
        ols.resid.to_numpy(),
        lw_rf[:, 0],
        lw_rf[:, 1],
        title="Residual vs Fitted Values (Model 2 MRA, N = 333) + LOWESS (frac = 0,45)",
        xlabel="Fitted Values (Y-hat)",
        ylabel="OLS Residuals",
    )
    svg_rf_path = args.outdir / "residual_vs_fitted_model2.svg"
    png_rf_path = args.outdir / "residual_vs_fitted_model2.png"
    svg_rf_path.write_text(svg_rf, encoding="utf-8")
    ok_rf = _render_svg_to_png(svg_rf_path, png_rf_path, 920, 580)
    svg_rf_path.unlink(missing_ok=True)

    panels = []
    for var, lbl in [
        ("X1c", "X1* (Hedonic Motivation terpusat)"),
        ("X2c", "X2* (Desire for Completeness terpusat)"),
        ("X3c", "X3* (Speculative Motive terpusat)"),
        ("Mc", "M* (Self-Control terpusat)"),
    ]:
        slope = float(ols.params[var])
        comp_resid = ols.resid.to_numpy() + slope * d[var].to_numpy()
        lw_pr = lowess(comp_resid, d[var].to_numpy(), frac=0.45, return_sorted=True)
        panels.append(
            {
                "title": f"Component + Residual: {var}",
                "xlabel": lbl,
                "x": d[var].to_numpy(),
                "y": comp_resid,
                "slope": slope,
                "lx": lw_pr[:, 0],
                "ly": lw_pr[:, 1],
            }
        )
    svg_pr = _make_partial_grid_svg(panels)
    svg_pr_path = args.outdir / "partial_residuals_model2.svg"
    png_pr_path = args.outdir / "partial_residuals_model2.png"
    svg_pr_path.write_text(svg_pr, encoding="utf-8")
    ok_pr = _render_svg_to_png(svg_pr_path, png_pr_path, 1280, 960)
    svg_pr_path.unlink(missing_ok=True)

    out_data = {
        "meta": {
            "timestamp_utc": datetime.now(timezone.utc).isoformat(),
            "input_file": args.input.name,
            "input_sha256": input_sha256,
            "n": int(n),
            "p": int(p),
            "python": platform.python_version(),
            "numpy": np.__version__,
            "pandas": pd.__version__,
            "scipy": scipy.__version__,
            "statsmodels": statsmodels.__version__,
            "plots_rendered": {"residual_vs_fitted_png": ok_rf, "partial_residuals_png": ok_pr},
        },
        "influence_diagnostics": {
            "thresholds": {
                "leverage_2p_n": round(thr_lev2, 4),
                "leverage_3p_n": round(thr_lev3, 4),
                "cooks_d_4_n": round(thr_cook, 4),
                "dffits_2sqrt_p_n": round(thr_dffits, 4),
                "dfbetas_2_sqrt_n": round(thr_dfbeta, 4),
            },
            "counts": {
                "leverage_gt_2p_n": int((hat > thr_lev2).sum()),
                "leverage_gt_3p_n": int((hat > thr_lev3).sum()),
                "cooks_d_gt_4_n": int((cooks_d > thr_cook).sum()),
                "cooks_d_gt_1": int((cooks_d > 1.0).sum()),
                "cooks_d_max": round(float(cooks_d.max()), 4),
                "rstud_abs_gt_2": int((np.abs(rstud) > 2.0).sum()),
                "rstud_abs_gt_3": int((np.abs(rstud) > 3.0).sum()),
                "dffits_abs_gt_thr": int((np.abs(dffits) > thr_dffits).sum()),
                "dfbetas_any_gt_thr": int((np.abs(dfbetas) > thr_dfbeta).any(axis=1).sum()),
            },
            "diagnostic_case_deletion": {
                "full_n333": _summarize_hc3(df),
                "excluding_cooks_d_gt_4_n_n311": _summarize_hc3(df.loc[mask_no_cook4n]),
                "excluding_max_cooks_d_n332": _summarize_hc3(df.loc[mask_no_top1]),
            },
            "policy": "Diagnostic only; no observations removed from canonical N=333.",
        },
        "functional_form_diagnostics": {
            "reset_ols_power2": {"F": round(float(reset_ols_p2.fvalue), 4), "df1": 1, "df2": int(n - p - 1), "p": float(reset_ols_p2.pvalue)},
            "reset_ols_power3": {"F": round(float(reset_ols_p3.fvalue), 4), "df1": 2, "df2": int(n - p - 2), "p": float(reset_ols_p3.pvalue)},
            "reset_hc3_wald_fitted2_fitted3": {
                "F": round(float(wald_reset.fvalue), 4),
                "df1": 2,
                "df2": int(n - p - 2),
                "p": float(wald_reset.pvalue),
            },
            "quadratic_block_ols": {
                "F": round(float(wald_quad_ols.fvalue), 4),
                "df1": 4,
                "df2": int(n - p - 4),
                "p": float(wald_quad_ols.pvalue),
            },
            "quadratic_block_hc3_wald": {
                "F": round(float(wald_quad_hc3.fvalue), 4),
                "df1": 4,
                "df2": int(n - p - 4),
                "p": float(wald_quad_hc3.pvalue),
            },
            "fitted_deciles": decile_summary,
        },
    }

    out_json = args.outdir / "regression_diagnostics_333.json"
    out_json.write_text(json.dumps(out_data, indent=2, ensure_ascii=False), encoding="utf-8")
    print(json.dumps({"out": str(out_json), "plots": out_data["meta"]["plots_rendered"], "cooks_max": out_data["influence_diagnostics"]["counts"]["cooks_d_max"], "wald_reset_F": out_data["functional_form_diagnostics"]["reset_hc3_wald_fitted2_fitted3"]["F"]}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
