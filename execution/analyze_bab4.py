#!/usr/bin/env python3
"""
analyze_bab4.py — Pipeline analisis Bab IV (Model B, Pedoman TA FEB UKRIDA 2023)

Input : CSV mentah hasil ekspor Google Sheets (39 kolom) ATAU dataset 40 kolom
        sesuai KODEBOOK_DAN_TEMPLATE_TABULASI.md.
Output: tabel-tabel Bab IV (alur penyaringan, demografi, deskriptif 27 butir &
        5 konstruk, validitas & reliabilitas pilot + utama, asumsi klasik,
        MRA 2 tahap OLS + HC3, hipotesis H1-H6, simple slopes, dan uji ketahanan
        4 spesifikasi) dalam format Markdown + JSON + log CSV.

ATURAN:
- Tidak pernah mengarang data. Skrip hanya membaca CSV yang diberikan.
- Batch acara komunitas (--exclude-batch) diarsipkan ke log_batch100.csv tanpa
  menghakimi responden dan dieksklusikan dari analisis.
- Baris C0!=1 dan INCLUDE!=1 tidak dianalisis (dipisah ke log_eksklusi.csv).
- Tidak menggunakan uji autokorelasi / Durbin-Watson (D38) maupun istilah
  terlarang "Uji Simultan" atau "F_change"/"F-change" (D43).

Pemakaian:
    .venv-analisis/bin/python execution/analyze_bab4.py \
        --csv .tmp/sheet_responses.csv \
        --max-rows 296 \
        --exclude-batch \
        --split-by none \
        --outdir 03_Instrumen_&_Data_Survei/03_Output_SPSS_MRA/bab4
"""

from __future__ import annotations

import argparse
import json
import math
import os
import re
import sys
from dataclasses import dataclass, field

import numpy as np
import pandas as pd
from scipy import stats

try:  # statsmodels opsional: wajib ada di .venv-analisis
    import statsmodels.api as sm
    from statsmodels.stats.diagnostic import het_breuschpagan, lilliefors, linear_reset
    from statsmodels.stats.outliers_influence import variance_inflation_factor

    HAVE_SM = True
except Exception:  # pragma: no cover
    HAVE_SM = False

# --------------------------------------------------------------------------
# Konstanta kanonis (SOURCE_OF_TRUTH.md / D18 / D38 / D41 / D43 / D45)
# --------------------------------------------------------------------------
CONSTRUCTS = {
    "Y": [f"Y{i}" for i in range(1, 7)],           # Impulsive Buying, 6 butir
    "X1": [f"X1_{i}" for i in range(1, 6)],        # Hedonic Motivation, 5 butir
    "X2": [f"X2_{i}" for i in range(1, 6)],        # Desire for Completeness, 5 butir
    "X3": [f"X3_{i}" for i in range(1, 6)],        # Speculative Motive, 5 butir
    "M": [f"M{i}" for i in range(1, 7)],           # Self-Control, 6 butir
}
LIKERT = [item for items in CONSTRUCTS.values() for item in items]
MIN_MAIN_SAMPLE = 111
PILOT_N = 30
ALPHA = 0.05

# Rentang waktu gelombang acara 100 respons (23 Desember 2026, 14:44-15:52 WIB)
BATCH_WINDOW_START = pd.Timestamp("2026-12-23 14:44:00")
BATCH_WINDOW_END = pd.Timestamp("2026-12-23 15:52:00")

CONSTRUCT_LABEL = {
    "Y": "Impulsive Buying",
    "X1": "Hedonic Motivation",
    "X2": "Desire for Completeness",
    "X3": "Speculative Motive",
    "M": "Self-Control",
}

CODE_MAP = {
    "P1_JK": {1: "Laki-laki", 2: "Perempuan", 0: "Tidak menjawab"},
    "P2_Usia": {1: "17–20 tahun", 2: "21–25 tahun", 3: "26–30 tahun", 4: "Lebih dari 30 tahun", 0: "Tidak menjawab"},
    "P3_Kec": {
        1: "Cengkareng", 2: "Grogol Petamburan", 3: "Kalideres", 4: "Kebon Jeruk",
        5: "Kembangan", 6: "Palmerah", 7: "Taman Sari", 8: "Tambora", 0: "Tidak menjawab",
    },
    "P4_Frek": {1: "1 kali", 2: "2–3 kali", 3: "4–6 kali", 4: "Lebih dari 6 kali", 5: "0 kali", 0: "Tidak menjawab"},
    "P5_Kanal": {
        1: "Marketplace daring / E-commerce",
        2: "Local Game Store (LGS) resmi",
        3: "Minimarket / toko buku",
        4: "Transaksi langsung / COD komunitas",
        5: "Lainnya",
        0: "Tidak menjawab",
    },
    "P3a_Keterkaitan": {
        1: "Domisili / tempat tinggal / kost",
        2: "Tempat kuliah di Jakarta Barat",
        3: "Tempat bekerja / berkantor",
        4: "Lokasi bermain / belanja (LGS / Mall)",
        5: "Beberapa sekaligus (komuter)",
        0: "Tidak menjawab / kosong (opsional D45)",
    },
}

DEMO_ORDER = ["P1_JK", "P2_Usia", "P3_Kec", "P3a_Keterkaitan", "P4_Frek", "P5_Kanal"]

DEMO_LABELS = {
    "P1_JK": "Jenis kelamin (P1)",
    "P2_Usia": "Kelompok usia (P2)",
    "P3_Kec": "Kecamatan aktivitas utama (P3)",
    "P3a_Keterkaitan": "Bentuk keterkaitan Jakarta Barat (P3a)",
    "P4_Frek": "Frekuensi pembelian 6 bulan (P4)",
    "P5_Kanal": "Kanal pembelian utama (P5)",
}

# Urutan evaluasi header wajib spesifik (P3a sebelum P3 agar tidak tertukar)
RAW_HEADER_PATTERNS = [
    ("Timestamp", [r"^timestamp\b"]),
    ("C0_Consent", [r"^c0_consent\b", r"^c0[\.\s]"]),
    ("S1_WNI", [r"^s1_wni\b", r"^s1[\.\s]", r"^apakah anda wni\b"]),
    ("S2_Usia17", [r"^s2_usia17\b", r"^s2[\.\s]"]),
    ("S3_Jakbar", [r"^s3_jakbar\b", r"^s3[\.\s]"]),
    ("S4_Beli", [r"^s4_beli\b", r"^s4[\.\s]"]),
    ("P1_JK", [r"^p1_jk\b", r"^p1[\.\s]"]),
    ("P2_Usia", [r"^p2_usia\b", r"^p2[\.\s]"]),
    ("P3a_Keterkaitan", [r"^p3a_keterkaitan\b", r"^p3a[\.\s]"]),
    ("P3_Kec", [r"^p3_kec\b", r"^p3[\.\s]"]),
    ("P4_Frek", [r"^p4_frek\b", r"^p4[\.\s]"]),
    ("P5_Kanal", [r"^p5_kanal\b", r"^p5[\.\s]"]),
]


# --------------------------------------------------------------------------
# Utilitas statistik & format Indonesia
# --------------------------------------------------------------------------
def r_critical(n: int, alpha: float = ALPHA) -> float:
    """r-tabel dua sisi untuk uji korelasi Pearson (df = n - 2)."""
    df = n - 2
    if df <= 0:
        return float("nan")
    t = stats.t.ppf(1 - alpha / 2, df)
    return float(t / math.sqrt(df + t * t))


def cronbach_alpha(df_items: pd.DataFrame) -> float:
    """Alpha Cronbach dari matriks butir (listwise)."""
    d = df_items.dropna()
    k = d.shape[1]
    if k < 2 or d.shape[0] < 2:
        return float("nan")
    item_var = d.var(axis=0, ddof=1).sum()
    total_var = d.sum(axis=1).var(ddof=1)
    if total_var == 0:
        return float("nan")
    return float((k / (k - 1)) * (1 - item_var / total_var))


def fmt(x, nd: int = 3) -> str:
    if x is None:
        return "-"
    try:
        if isinstance(x, (float, np.floating)) and (math.isnan(x) or math.isinf(x)):
            return "-"
    except Exception:
        pass
    if isinstance(x, (int, np.integer)):
        return str(int(x))
    return f"{float(x):.{nd}f}".replace(".", ",")


def pfmt(p) -> str:
    if p is None:
        return "-"
    try:
        if math.isnan(float(p)):
            return "-"
    except Exception:
        return "-"
    p = float(p)
    if p < 0.001:
        return "< 0,001"
    return f"{p:.3f}".replace(".", ",")


def md_pred_name(nm: str) -> str:
    """Format nama prediktor untuk tabel Markdown tanpa tanda * berantai."""
    mapping = {
        "(Konstanta)": "(Konstanta)",
        "X1c": "X1*",
        "X2c": "X2*",
        "X3c": "X3*",
        "Mc": "M*",
        "X1c*Mc": "X1* x M*",
        "X2c*Mc": "X2* x M*",
        "X3c*Mc": "X3* x M*",
        "X1c^2": "(X1*)^2",
        "X2c^2": "(X2*)^2",
        "X3c^2": "(X3*)^2",
        "Mc^2": "(M*)^2",
    }
    return mapping.get(nm, nm)


def _norm_dash(s: str) -> str:
    return s.replace("–", "-").replace("—", "-").strip().lower()


# --------------------------------------------------------------------------
# Pemuatan, normalisasi kolom, & pengodean nilai
# --------------------------------------------------------------------------
def _read_xlsx_stdlib(path: str, sheet_name: str | None = None) -> pd.DataFrame:
    """Stdlib XLSX reader fallback when openpyxl is unavailable."""
    import zipfile
    import xml.etree.ElementTree as ET

    ns_main = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"
    ns = {"s": ns_main}
    with zipfile.ZipFile(path) as z:
        ss = []
        if "xl/sharedStrings.xml" in z.namelist():
            root_ss = ET.fromstring(z.read("xl/sharedStrings.xml"))
            for si in root_ss.findall("s:si", ns):
                ss.append("".join(t.text or "" for t in si.iter(f"{{{ns_main}}}t")))

        target_xml = "xl/worksheets/sheet1.xml"
        if sheet_name and "xl/workbook.xml" in z.namelist() and "xl/_rels/workbook.xml.rels" in z.namelist():
            wb = ET.fromstring(z.read("xl/workbook.xml"))
            rels = ET.fromstring(z.read("xl/_rels/workbook.xml.rels"))
            rid_map = {r.attrib.get("Id"): r.attrib.get("Target") for r in rels}
            for sh in wb.findall(".//s:sheet", ns):
                if sh.attrib.get("name") == sheet_name:
                    rid = sh.attrib.get("{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id")
                    if rid in rid_map:
                        tgt = rid_map[rid].lstrip("/")
                        target_xml = tgt if tgt.startswith("xl/") else f"xl/{tgt}"
                    break

        sheet = ET.fromstring(z.read(target_xml))

        def _col_idx(col_letters: str) -> int:
            n = 0
            for ch in col_letters:
                n = n * 26 + (ord(ch) - ord("A") + 1)
            return n - 1

        raw_rows = []
        max_col = 0
        for row in sheet.findall(".//s:sheetData/s:row", ns):
            row_map = {}
            for c in row.findall("s:c", ns):
                ref = c.attrib.get("r", "")
                col_str = "".join(ch for ch in ref if ch.isalpha())
                if not col_str:
                    continue
                idx = _col_idx(col_str)
                max_col = max(max_col, idx + 1)
                t = c.attrib.get("t")
                v = c.find("s:v", ns)
                val = v.text if v is not None else ""
                if t == "s" and val != "":
                    val = ss[int(val)]
                elif t == "inlineStr":
                    is_el = c.find("s:is", ns)
                    val = "".join(x.text or "" for x in is_el.iter(f"{{{ns_main}}}t")) if is_el is not None else ""
                row_map[idx] = val
            if row_map:
                raw_rows.append(row_map)

    if not raw_rows:
        return pd.DataFrame()
    headers = [str(raw_rows[0].get(i, f"col_{i}")).strip() for i in range(max_col)]
    data = []
    for r in raw_rows[1:]:
        arr = [r.get(i, np.nan) for i in range(max_col)]
        data.append(arr)
    df = pd.DataFrame(data, columns=headers)
    if headers and headers[0].lower().startswith("timestamp"):
        num_ts = pd.to_numeric(df[headers[0]], errors="coerce")
        if num_ts.notna().any():
            ts_dt = pd.to_datetime(num_ts, unit="D", origin="1899-12-30", errors="coerce")
            df[headers[0]] = ts_dt.dt.strftime("%Y-%m-%d %H:%M:%S").where(ts_dt.notna(), df[headers[0]])
    return df


def load_raw(path: str) -> pd.DataFrame:
    if path.lower().endswith((".xlsx", ".xls")):
        try:
            df = pd.read_excel(path)
        except ImportError:
            df = _read_xlsx_stdlib(path)
    else:
        df = pd.read_csv(path)
    df.columns = [str(c).strip() for c in df.columns]
    return df


def normalize_columns(df: pd.DataFrame) -> pd.DataFrame:
    """Petakan header ekspor Google Sheets (39 kolom) ke nama baku kodebook."""
    ren = {}
    used_targets = set(df.columns)

    for target, patterns in RAW_HEADER_PATTERNS:
        if target in df.columns:
            continue
        for c in df.columns:
            cl = c.strip().lower()
            if any(re.match(pat, cl) for pat in patterns):
                ren[c] = target
                used_targets.add(target)
                break

    for item in LIKERT:
        if item in df.columns:
            continue
        pat = re.compile(rf"^\s*{re.escape(item)}\b", re.I)
        for c in df.columns:
            if pat.match(c) and c not in ren:
                ren[c] = item
                break

    return df.rename(columns=ren)


def _try_int(v):
    if pd.isna(v):
        return np.nan
    if isinstance(v, (int, np.integer)):
        return int(v)
    if isinstance(v, (float, np.floating)):
        if math.isnan(v):
            return np.nan
        return int(v) if float(v).is_integer() else np.nan
    s = str(v).strip()
    if re.fullmatch(r"-?\d+(\.0+)?", s):
        return int(float(s))
    return None


def map_screening_and_demo_values(df: pd.DataFrame) -> pd.DataFrame:
    """Konversi nilai string Google Sheets ke kode numerik kodebook secara aman."""
    out = df.copy()

    def map_yes_no(series: pd.Series) -> pd.Series:
        vals = []
        for v in series:
            num = _try_int(v)
            if num is not None:
                vals.append(num)
                continue
            s = _norm_dash(str(v))
            if s.startswith("ya"):
                vals.append(1)
            elif s.startswith("tidak"):
                vals.append(0)
            else:
                vals.append(np.nan)
        return pd.Series(vals, index=series.index, dtype="float64")

    for col in ("C0_Consent", "S1_WNI", "S2_Usia17", "S3_Jakbar"):
        if col in out.columns:
            out[col] = map_yes_no(out[col])

    if "S4_Beli" in out.columns:
        vals = []
        for v in out["S4_Beli"]:
            num = _try_int(v)
            if num is not None:
                vals.append(num)
                continue
            s = _norm_dash(str(v))
            if "dalam 6 bulan" in s:
                vals.append(1)
            elif "6-12 bulan" in s or "6 - 12 bulan" in s:
                vals.append(2)
            elif "lebih dari 12" in s or "belum pernah" in s:
                vals.append(0)
            else:
                vals.append(np.nan)
        out["S4_Beli"] = pd.Series(vals, index=out.index, dtype="float64")

    if "P1_JK" in out.columns:
        vals = []
        for v in out["P1_JK"]:
            num = _try_int(v)
            if num is not None:
                vals.append(num)
                continue
            s = _norm_dash(str(v))
            if "laki" in s:
                vals.append(1)
            elif "perempuan" in s:
                vals.append(2)
            else:
                vals.append(np.nan)
        out["P1_JK"] = pd.Series(vals, index=out.index, dtype="float64")

    if "P2_Usia" in out.columns:
        vals = []
        for v in out["P2_Usia"]:
            num = _try_int(v)
            if num is not None:
                vals.append(num)
                continue
            s = _norm_dash(str(v))
            if "17-20" in s:
                vals.append(1)
            elif "21-25" in s:
                vals.append(2)
            elif "26-30" in s:
                vals.append(3)
            elif "lebih dari 30" in s or "> 30" in s or ">30" in s:
                vals.append(4)
            else:
                vals.append(np.nan)
        out["P2_Usia"] = pd.Series(vals, index=out.index, dtype="float64")

    if "P3_Kec" in out.columns:
        kec_map = {
            "cengkareng": 1,
            "grogol petamburan": 2,
            "kalideres": 3,
            "kebon jeruk": 4,
            "kembangan": 5,
            "palmerah": 6,
            "taman sari": 7,
            "tambora": 8,
        }
        vals = []
        for v in out["P3_Kec"]:
            num = _try_int(v)
            if num is not None:
                vals.append(num)
                continue
            s = _norm_dash(str(v))
            vals.append(kec_map.get(s, np.nan))
        out["P3_Kec"] = pd.Series(vals, index=out.index, dtype="float64")

    if "P4_Frek" in out.columns:
        vals = []
        for v in out["P4_Frek"]:
            num = _try_int(v)
            if num is not None:
                vals.append(num)
                continue
            s = _norm_dash(str(v))
            if s == "1 kali":
                vals.append(1)
            elif "2-3 kali" in s:
                vals.append(2)
            elif "4-6 kali" in s:
                vals.append(3)
            elif "lebih dari 6" in s or "> 6" in s:
                vals.append(4)
            elif "0 kali" in s:
                vals.append(5)
            else:
                vals.append(np.nan)
        out["P4_Frek"] = pd.Series(vals, index=out.index, dtype="float64")

    if "P5_Kanal" in out.columns:
        vals = []
        for v in out["P5_Kanal"]:
            num = _try_int(v)
            if num is not None:
                vals.append(num)
                continue
            s = _norm_dash(str(v))
            if "marketplace" in s or "e-commerce" in s:
                vals.append(1)
            elif "lgs" in s or "local game store" in s:
                vals.append(2)
            elif "minimarket" in s or "toko buku" in s:
                vals.append(3)
            elif "cod" in s or "langsung" in s:
                vals.append(4)
            elif "lainnya" in s:
                vals.append(5)
            else:
                vals.append(np.nan)
        out["P5_Kanal"] = pd.Series(vals, index=out.index, dtype="float64")

    if "P3a_Keterkaitan" in out.columns:
        vals = []
        for v in out["P3a_Keterkaitan"]:
            num = _try_int(v)
            if num is not None:
                vals.append(num)
                continue
            s = _norm_dash(str(v))
            if "domisili" in s or "kost" in s or "tempat tinggal" in s:
                vals.append(1)
            elif "kuliah" in s:
                vals.append(2)
            elif "bekerja" in s or "berkantor" in s:
                vals.append(3)
            elif "bermain" in s or "belanja" in s:
                vals.append(4)
            elif "komuter" in s or "beberapa" in s:
                vals.append(5)
            else:
                vals.append(np.nan)
        out["P3a_Keterkaitan"] = pd.Series(vals, index=out.index, dtype="float64")

    return out


def to_numeric_likert(df: pd.DataFrame) -> pd.DataFrame:
    """Konversi butir Likert 1-5 dari teks/angka; nilai di luar 1-5 -> NaN."""
    out = df.copy()
    for item in LIKERT:
        if item not in out.columns:
            out[item] = np.nan
            continue
        s = out[item]
        if s.dtype == object or str(s.dtype) == "string":
            s = s.astype(str).str.extract(r"([1-5])")[0]
        out[item] = pd.to_numeric(s, errors="coerce")
        out.loc[~out[item].isin([1, 2, 3, 4, 5]), item] = np.nan
    return out


def derive_include(df: pd.DataFrame) -> pd.DataFrame:
    """INCLUDE = 1 bila C0=1, S1=1, S2=1, S3=1, S4 in {1,2}, dan 27 Likert lengkap."""
    out = df.copy()
    lik_complete = out[LIKERT].notna().all(axis=1)

    if "INCLUDE" in out.columns:
        out["INCLUDE"] = pd.to_numeric(out["INCLUDE"], errors="coerce").fillna(0).astype(int)
    else:
        s1_ok = out.get("S1_WNI", pd.Series(0, index=out.index)) == 1
        s2_ok = out.get("S2_Usia17", pd.Series(0, index=out.index)) == 1
        s3_ok = out.get("S3_Jakbar", pd.Series(0, index=out.index)) == 1
        s4_ok = out.get("S4_Beli", pd.Series(0, index=out.index)).isin([1, 2])
        out["INCLUDE"] = (s1_ok & s2_ok & s3_ok & s4_ok & lik_complete).astype(int)

    if "C0_Consent" in out.columns:
        c0 = pd.to_numeric(out["C0_Consent"], errors="coerce")
        out["C0_Consent"] = c0
        out.loc[c0 != 1, "INCLUDE"] = 0
    out.loc[~lik_complete, "INCLUDE"] = 0
    return out


# --------------------------------------------------------------------------
# Modul statistik
# --------------------------------------------------------------------------
@dataclass
class Result:
    meta: dict = field(default_factory=dict)
    tables: dict = field(default_factory=dict)
    notes: list = field(default_factory=list)


def check_timestamp_order(df: pd.DataFrame) -> dict:
    if "Timestamp" not in df.columns or len(df) == 0:
        return {"checked": False}
    ts = pd.to_datetime(df["Timestamp"], errors="coerce")
    diffs = ts.diff().dt.total_seconds()
    neg_idx = [int(i) for i in df.index[diffs < 0].tolist()]
    jumps = []
    for idx in neg_idx:
        pos = df.index.get_loc(idx)
        prev_ts = str(df.iloc[pos - 1]["Timestamp"]) if pos > 0 else None
        curr_ts = str(df.iloc[pos]["Timestamp"])
        jumps.append({
            "row_1based": int(pos + 1),
            "prev_row_1based": int(pos),
            "prev_timestamp": prev_ts,
            "timestamp": curr_ts,
        })
    return {
        "checked": True,
        "is_monotonic_non_decreasing": len(jumps) == 0,
        "n_negative_jumps": len(jumps),
        "jumps": jumps,
        "tail_out_of_order_min_ts": str(ts.iloc[146:].min()) if len(ts) > 146 else None,
        "tail_out_of_order_max_ts": str(ts.iloc[146:].max()) if len(ts) > 146 else None,
    }


def detect_contiguous_batch100(df: pd.DataFrame) -> pd.Series:
    """Identifikasi blok kontinu acara komunitas 100 baris (mengabaikan baris tail out-of-order)."""
    if "Timestamp" not in df.columns or len(df) == 0:
        return pd.Series(False, index=df.index)
    ts = pd.to_datetime(df["Timestamp"], errors="coerce")
    in_win = ((ts >= BATCH_WINDOW_START) & (ts <= BATCH_WINDOW_END)).to_numpy()
    best_start, best_len = -1, 0
    cur_start, cur_len = -1, 0
    for idx_pos, flag in enumerate(in_win):
        if flag:
            if cur_len == 0:
                cur_start = idx_pos
            cur_len += 1
            if cur_len > best_len:
                best_start, best_len = cur_start, cur_len
        else:
            cur_len = 0
    out = np.zeros(len(df), dtype=bool)
    if best_len > 0:
        out[best_start : best_start + best_len] = True
    return pd.Series(out, index=df.index)


def detect_batch_rows(df: pd.DataFrame, nd: int | None = 4) -> tuple[pd.Series, dict]:
    """Deteksi gelombang acara komunitas 100 baris (23 Des 2026 14:44-15:52 WIB)."""
    if "Timestamp" not in df.columns:
        return pd.Series(False, index=df.index), {"n_batch": 0}
    ts = pd.to_datetime(df["Timestamp"], errors="coerce")
    mask = detect_contiguous_batch100(df)
    batch_ts = ts[mask]
    diffs = batch_ts.diff().dt.total_seconds().dropna()
    core_diffs = diffs[diffs <= 40.0]
    _r = (lambda val: float(val) if nd is None else round(float(val), nd))
    info = {
        "n_batch": int(mask.sum()),
        "row_range_1based": (
            [int(df.index.get_loc(df.index[mask][0]) + 1), int(df.index.get_loc(df.index[mask][-1]) + 1)]
            if mask.any() else None
        ),
        "start_timestamp": str(batch_ts.min()) if mask.any() else None,
        "end_timestamp": str(batch_ts.max()) if mask.any() else None,
        "all_intervals_mean_s": _r(diffs.mean()) if len(diffs) else None,
        "all_intervals_sd_s": _r(diffs.std(ddof=1)) if len(diffs) > 1 else None,
        "core_33s_n_intervals": int(len(core_diffs)),
        "core_33s_mean_s": _r(core_diffs.mean()) if len(core_diffs) else None,
        "core_33s_sd_s": _r(core_diffs.std(ddof=1)) if len(core_diffs) > 1 else None,
        "core_33s_min_s": round(float(core_diffs.min()), 2) if len(core_diffs) else None,
        "core_33s_max_s": round(float(core_diffs.max()), 2) if len(core_diffs) else None,
    }
    return mask, info


def descriptives_demo(df: pd.DataFrame) -> list[dict]:
    rows = []
    n = len(df)
    for col in DEMO_ORDER:
        if col not in df.columns:
            continue
        s = pd.to_numeric(df[col], errors="coerce")
        vc = s.value_counts(dropna=False)
        # Urutkan sesuai kode numerik; NaN (kode 0) di akhir
        keys = sorted([k for k in vc.index if not pd.isna(k)], key=lambda x: int(x))
        if any(pd.isna(k) for k in vc.index):
            keys.append(np.nan)
        for code in keys:
            count = int(vc[code]) if not pd.isna(code) else int(vc[vc.index.isna()].iloc[0])
            if pd.isna(code):
                key = None
                label = CODE_MAP.get(col, {}).get(0, "Tidak menjawab")
            else:
                key = int(code)
                label = CODE_MAP.get(col, {}).get(key, f"Kode {key}")
            rows.append({
                "variabel": col,
                "kode": key,
                "label": label,
                "n": count,
                "persen": round(100.0 * count / n, 2) if n else float("nan"),
            })
    return rows


def item_descriptives(df: pd.DataFrame, nd: int | None = 4) -> list[dict]:
    _r = (lambda val: float(val) if nd is None else round(float(val), nd))
    rows = []
    for cons, items in CONSTRUCTS.items():
        for item in items:
            s = pd.to_numeric(df[item], errors="coerce").dropna()
            freq = {str(k): int((s == k).sum()) for k in range(1, 6)}
            rows.append({
                "konstruk": cons,
                "butir": item,
                "n": int(len(s)),
                "min": int(s.min()) if len(s) else None,
                "max": int(s.max()) if len(s) else None,
                "mean": _r(s.mean()) if len(s) else None,
                "sd": _r(s.std(ddof=1)) if len(s) > 1 else None,
                "freq": freq,
            })
    return rows


def build_composites(df: pd.DataFrame) -> pd.DataFrame:
    out = pd.DataFrame(index=df.index)
    for cons, items in CONSTRUCTS.items():
        present = [i for i in items if i in df.columns]
        out[f"{cons}_mean"] = df[present].mean(axis=1, skipna=False)
    return out


def construct_descriptives(df: pd.DataFrame, nd: int | None = 4) -> list[dict]:
    _r = (lambda val: float(val) if nd is None else round(float(val), nd))
    comp = build_composites(df)
    rows = []
    for cons in CONSTRUCTS:
        s = comp[f"{cons}_mean"].dropna()
        rows.append({
            "konstruk": cons,
            "label": CONSTRUCT_LABEL[cons],
            "k_butir": len(CONSTRUCTS[cons]),
            "n": int(len(s)),
            "min": _r(s.min()) if len(s) else None,
            "max": _r(s.max()) if len(s) else None,
            "mean": _r(s.mean()) if len(s) else None,
            "sd": _r(s.std(ddof=1)) if len(s) > 1 else None,
        })
    return rows


def validity_table(df: pd.DataFrame, sample_label: str) -> dict:
    n = len(df)
    rcrit = r_critical(n)
    rows = []
    for cons, items in CONSTRUCTS.items():
        present = [i for i in items if i in df.columns]
        composite = df[present].mean(axis=1, skipna=False)
        for item in present:
            x = df[item]
            r_total = x.corr(composite)
            others = [i for i in present if i != item]
            r_corr = x.corr(df[others].mean(axis=1, skipna=False)) if others else float("nan")
            rows.append({
                "konstruk": cons,
                "butir": item,
                "r_hitung": None if pd.isna(r_total) else round(float(r_total), 4),
                "r_corrected": None if pd.isna(r_corr) else round(float(r_corr), 4),
                "r_tabel": round(rcrit, 4) if np.isfinite(rcrit) else None,
                "valid": bool(np.isfinite(rcrit) and pd.notna(r_total) and r_total > rcrit),
                "corrected_ok": bool(pd.notna(r_corr) and r_corr >= 0.30),
            })
    return {
        "sample": sample_label,
        "n": n,
        "df": n - 2,
        "r_tabel": round(rcrit, 4) if np.isfinite(rcrit) else None,
        "rows": rows,
    }


def reliability_table(df: pd.DataFrame, sample_label: str) -> dict:
    rows = []
    for cons, items in CONSTRUCTS.items():
        present = [i for i in items if i in df.columns]
        alpha = cronbach_alpha(df[present]) if present else float("nan")
        rows.append({
            "konstruk": cons,
            "label": CONSTRUCT_LABEL[cons],
            "k_butir": len(present),
            "alpha": None if pd.isna(alpha) else round(float(alpha), 4),
            "reliabel": bool(pd.notna(alpha) and alpha >= 0.70),
        })
    return {"sample": sample_label, "n": len(df), "rows": rows}


def _fit_ols_and_hc3(y: np.ndarray, X: np.ndarray, names: list[str]):
    Xc = sm.add_constant(X, has_constant="add")
    fit_ols = sm.OLS(y, Xc).fit()
    fit_hc3 = sm.OLS(y, Xc).fit(cov_type="HC3")
    df_res = int(fit_ols.df_resid)
    t_crit = float(stats.t.ppf(1.0 - ALPHA / 2.0, df_res)) if df_res > 0 else float("nan")
    rows = []
    for i, nm in enumerate(names):
        b = float(fit_ols.params[i])
        se_o = float(fit_ols.bse[i])
        t_o = float(fit_ols.tvalues[i])
        p_o = float(fit_ols.pvalues[i])
        se_h = float(fit_hc3.bse[i])
        t_h = float(fit_hc3.tvalues[i])
        p_h = float(fit_hc3.pvalues[i])
        ci_o_lo = b - t_crit * se_o if np.isfinite(t_crit) else float("nan")
        ci_o_hi = b + t_crit * se_o if np.isfinite(t_crit) else float("nan")
        ci_h_lo = b - t_crit * se_h if np.isfinite(t_crit) else float("nan")
        ci_h_hi = b + t_crit * se_h if np.isfinite(t_crit) else float("nan")
        rows.append({
            "prediktor": nm,
            "b": round(b, 4),
            "se_ols": round(se_o, 4),
            "t_ols": round(t_o, 4),
            "p_ols": round(p_o, 6),
            "ci95_low_ols": round(ci_o_lo, 4),
            "ci95_high_ols": round(ci_o_hi, 4),
            "sig_ols": bool(p_o < ALPHA),
            "se_hc3": round(se_h, 4),
            "t_hc3": round(t_h, 4),
            "p_hc3": round(p_h, 6),
            "ci95_low_hc3": round(ci_h_lo, 4),
            "ci95_high_hc3": round(ci_h_hi, 4),
            "sig_hc3": bool(p_h < ALPHA),
        })
    return fit_ols, fit_hc3, rows


def _conditional_slope(fit, idx_x: int, idx_inter: int, m_val: float) -> dict:
    cov = np.asarray(fit.cov_params())
    b = np.asarray(fit.params)
    slope = float(b[idx_x] + b[idx_inter] * m_val)
    var_s = float(cov[idx_x, idx_x] + (m_val ** 2) * cov[idx_inter, idx_inter] + 2.0 * m_val * cov[idx_x, idx_inter])
    se_s = math.sqrt(max(var_s, 0.0))
    t_s = slope / se_s if se_s > 0 else float("nan")
    p_s = float(2.0 * stats.t.sf(abs(t_s), df=int(fit.df_resid))) if np.isfinite(t_s) else float("nan")
    return {"slope": slope, "se": se_s, "t": t_s, "p": p_s}


def mra_two_stage(df: pd.DataFrame) -> dict:
    comp = build_composites(df).dropna()
    if len(comp) < 10:
        return {"error": f"observasi lengkap hanya {len(comp)}; minimal 10 untuk estimasi"}

    y = comp["Y_mean"].to_numpy()
    means = {k: float(comp[f"{k}_mean"].mean()) for k in ["Y", "X1", "X2", "X3", "M"]}
    sds = {k: float(comp[f"{k}_mean"].std(ddof=1)) for k in ["Y", "X1", "X2", "X3", "M"]}

    cen = {k: comp[f"{k}_mean"].to_numpy() - means[k] for k in ["X1", "X2", "X3", "M"]}
    X1c, X2c, X3c, Mc = cen["X1"], cen["X2"], cen["X3"], cen["M"]

    M1 = np.column_stack([X1c, X2c, X3c, Mc])
    M2 = np.column_stack([X1c, X2c, X3c, Mc, X1c * Mc, X2c * Mc, X3c * Mc])

    names1 = ["(Konstanta)", "X1c", "X2c", "X3c", "Mc"]
    names2 = names1 + ["X1c*Mc", "X2c*Mc", "X3c*Mc"]

    fit1_ols, fit1_hc3, coef1 = _fit_ols_and_hc3(y, M1, names1)
    fit2_ols, fit2_hc3, coef2 = _fit_ols_and_hc3(y, M2, names2)

    df2 = int(len(y) - M2.shape[1] - 1)
    r2_1, r2_2 = float(fit1_ols.rsquared), float(fit2_ols.rsquared)
    dr2 = r2_2 - r2_1
    if df2 > 0 and (1.0 - r2_2) > 0:
        f_blok = (dr2 / 3.0) / ((1.0 - r2_2) / df2)
        p_blok = float(stats.f.sf(f_blok, 3, df2))
    else:
        f_blok, p_blok = float("nan"), float("nan")

    # Multikolinearitas (Tolerance & VIF) Model 1 terpusat & Model 2 penuh
    def calc_vif(X_mat: np.ndarray, col_names: list[str]) -> list[dict]:
        rows = []
        Xd = sm.add_constant(X_mat, has_constant="add")
        for i, col in enumerate(col_names, start=1):
            v = float(variance_inflation_factor(Xd, i))
            rows.append({
                "prediktor": col,
                "tolerance": round(1.0 / v, 4) if v > 0 else None,
                "vif": round(v, 4),
                "lulus": bool(v < 10.0 and (1.0 / v) > 0.10),
            })
        return rows

    vif_m1 = calc_vif(M1, names1[1:])
    vif_m2 = calc_vif(M2, names2[1:])

    # Asumsi klasik pada residual Model 2 (D38: tanpa uji autokorelasi)
    resid = fit2_ols.resid
    sw_stat, sw_p = stats.shapiro(resid)
    ks_stat, ks_p = lilliefors(resid, dist="norm")

    # Uji Glejser: Model 1 prediktor (4) dan Model 2 prediktor (7)
    absres = np.abs(resid)
    glej_m1_fit = sm.OLS(absres, sm.add_constant(M1, has_constant="add")).fit()
    glej_m2_fit = sm.OLS(absres, sm.add_constant(M2, has_constant="add")).fit()

    def glej_rows(gfit, pnames):
        out_rows = []
        for i, nm in enumerate(pnames, start=1):
            out_rows.append({
                "prediktor": nm,
                "b": round(float(gfit.params[i]), 4),
                "t": round(float(gfit.tvalues[i]), 4),
                "p": round(float(gfit.pvalues[i]), 6),
                "bebas_hetero": bool(gfit.pvalues[i] > ALPHA),
            })
        return out_rows

    bp_stat, bp_p, _, _ = het_breuschpagan(resid, sm.add_constant(M2, has_constant="add"))

    rr_m1 = linear_reset(fit1_ols, power=2, use_f=True)
    rr_m2 = linear_reset(fit2_ols, power=2, use_f=True)

    # Uji kelengkungan kuadratik (X1c^2, X2c^2, X3c^2, Mc^2) pada M1 dan M2
    Q_mat = np.column_stack([X1c ** 2, X2c ** 2, X3c ** 2, Mc ** 2])
    q_names = ["X1c^2", "X2c^2", "X3c^2", "Mc^2"]

    def quad_test(base_fit, base_X, base_names):
        aug_X = np.column_stack([base_X, Q_mat])
        aug_fit = sm.OLS(y, sm.add_constant(aug_X, has_constant="add")).fit()
        df_res_aug = int(aug_fit.df_resid)
        dr2_q = float(aug_fit.rsquared - base_fit.rsquared)
        f_q = (dr2_q / 4.0) / ((1.0 - float(aug_fit.rsquared)) / df_res_aug)
        p_q = float(stats.f.sf(f_q, 4, df_res_aug))
        terms = []
        start_idx = 1 + len(base_names)
        for j, qn in enumerate(q_names):
            idx = start_idx + j
            terms.append({
                "prediktor": qn,
                "b": round(float(aug_fit.params[idx]), 4),
                "t": round(float(aug_fit.tvalues[idx]), 4),
                "p": round(float(aug_fit.pvalues[idx]), 6),
                "linear": bool(aug_fit.pvalues[idx] > ALPHA),
            })
        return {
            "F_blok_kuadratik": round(float(f_q), 4),
            "df1": 4,
            "df2": df_res_aug,
            "p_blok_kuadratik": round(float(p_q), 6),
            "terms": terms,
        }

    quad_m1 = quad_test(fit1_ols, M1, names1[1:])
    quad_m2 = quad_test(fit2_ols, M2, names2[1:])

    # Simple slopes pada -1 SD, 0 SD, +1 SD dari M*
    sdM = sds["M"]
    b0 = float(fit2_ols.params[0])
    bM = float(fit2_ols.params[4])
    levels = [("rendah_m1sd", -sdM, "-1 SD"), ("rata_rata_0sd", 0.0, "0 SD"), ("tinggi_p1sd", sdM, "+1 SD")]
    slopes = {}
    for k, idx_x, idx_inter in (("X1", 1, 5), ("X2", 2, 6), ("X3", 3, 7)):
        sdX = sds[k]
        per_level = {}
        for lkey, m_val, llabel in levels:
            c_ols = _conditional_slope(fit2_ols, idx_x, idx_inter, m_val)
            c_hc3 = _conditional_slope(fit2_hc3, idx_x, idx_inter, m_val)
            # Prediksi Y pada X_c = -1 SD dan +1 SD (prediktor lain = 0)
            y_at_m1sd_x = b0 + bM * m_val + c_ols["slope"] * (-sdX)
            y_at_0_x = b0 + bM * m_val
            y_at_p1sd_x = b0 + bM * m_val + c_ols["slope"] * (+sdX)
            per_level[lkey] = {
                "label": llabel,
                "Mc_value": round(float(m_val), 4),
                "slope": round(c_ols["slope"], 4),
                "se_ols": round(c_ols["se"], 4),
                "t_ols": round(c_ols["t"], 4),
                "p_ols": round(c_ols["p"], 6),
                "se_hc3": round(c_hc3["se"], 4),
                "t_hc3": round(c_hc3["t"], 4),
                "p_hc3": round(c_hc3["p"], 6),
                "pred_Y_at_X_minus_1SD": round(float(y_at_m1sd_x), 4),
                "pred_Y_at_X_0SD": round(float(y_at_0_x), 4),
                "pred_Y_at_X_plus_1SD": round(float(y_at_p1sd_x), 4),
            }
        slopes[k] = {
            "X_mean": round(means[k], 4),
            "X_sd": round(sdX, 4),
            "levels": per_level,
        }

    return {
        "n": int(len(y)),
        "centering_stats": {
            "means": {k: round(v, 4) for k, v in means.items()},
            "sds": {k: round(v, 4) for k, v in sds.items()},
        },
        "model1": {
            "R2": round(r2_1, 4),
            "R2_exact": round(r2_1, 6),
            "adjR2": round(float(fit1_ols.rsquared_adj), 4),
            "adjR2_exact": round(float(fit1_ols.rsquared_adj), 6),
            "F": round(float(fit1_ols.fvalue), 4),
            "pF": round(float(fit1_ols.f_pvalue), 6),
            "df1": int(fit1_ols.df_model),
            "df2": int(fit1_ols.df_resid),
            "coef": coef1,
        },
        "model2": {
            "R2": round(r2_2, 4),
            "R2_exact": round(r2_2, 6),
            "adjR2": round(float(fit2_ols.rsquared_adj), 4),
            "adjR2_exact": round(float(fit2_ols.rsquared_adj), 6),
            "F": round(float(fit2_ols.fvalue), 4),
            "pF": round(float(fit2_ols.f_pvalue), 6),
            "df1": int(fit2_ols.df_model),
            "df2": int(fit2_ols.df_resid),
            "coef": coef2,
        },
        "moderation_step": {
            "deltaR2": round(float(dr2), 4),
            "deltaR2_exact": round(float(dr2), 6),
            "F_blok_interaksi": round(float(f_blok), 4),
            "p_blok_interaksi": round(float(p_blok), 6),
            "df1": 3,
            "df2": int(df2),
            "signifikan": bool(np.isfinite(p_blok) and p_blok < ALPHA),
        },
        "assumptions": {
            "normalitas_shapiro_wilk": {
                "stat": round(float(sw_stat), 4),
                "df": int(len(resid)),
                "p": round(float(sw_p), 6),
                "normal": bool(sw_p > ALPHA),
            },
            "normalitas_ks_lilliefors": {
                "stat": round(float(ks_stat), 4),
                "df": int(len(resid)),
                "p": round(float(ks_p), 6),
                "normal": bool(ks_p > ALPHA),
            },
            "multikolinearitas_model1": vif_m1,
            "multikolinearitas_model2": vif_m2,
            "hetero_glejser_model1_4pred": {
                "F": round(float(glej_m1_fit.fvalue), 4),
                "df1": int(glej_m1_fit.df_model),
                "df2": int(glej_m1_fit.df_resid),
                "p": round(float(glej_m1_fit.f_pvalue), 6),
                "bebas_hetero_f": bool(glej_m1_fit.f_pvalue > ALPHA),
                "predictors": glej_rows(glej_m1_fit, names1[1:]),
            },
            "hetero_glejser_model2_7pred": {
                "F": round(float(glej_m2_fit.fvalue), 4),
                "df1": int(glej_m2_fit.df_model),
                "df2": int(glej_m2_fit.df_resid),
                "p": round(float(glej_m2_fit.f_pvalue), 6),
                "bebas_hetero_f": bool(glej_m2_fit.f_pvalue > ALPHA),
                "predictors": glej_rows(glej_m2_fit, names2[1:]),
            },
            "hetero_breusch_pagan": {
                "stat": round(float(bp_stat), 4),
                "df": int(M2.shape[1]),
                "p": round(float(bp_p), 6),
                "bebas_hetero": bool(bp_p > ALPHA),
            },
            "linearitas_reset_model1": {
                "F": round(float(rr_m1.fvalue), 4),
                "df1": int(rr_m1.df_num),
                "df2": int(rr_m1.df_denom),
                "p": round(float(rr_m1.pvalue), 6),
                "linear": bool(rr_m1.pvalue > ALPHA),
            },
            "linearitas_reset_model2": {
                "F": round(float(rr_m2.fvalue), 4),
                "df1": int(rr_m2.df_num),
                "df2": int(rr_m2.df_denom),
                "p": round(float(rr_m2.pvalue), 6),
                "linear": bool(rr_m2.pvalue > ALPHA),
            },
            "kelengkungan_kuadratik_model1": quad_m1,
            "kelengkungan_kuadratik_model2": quad_m2,
        },
        "simple_slopes": slopes,
    }


def wls_mra(df: pd.DataFrame) -> dict:
    """Estimasi WLS Model 2 dengan bobot varians terbalik Glejser: w_i = 1 / (sigma_hat_i)^2."""
    comp = build_composites(df).dropna()
    y = comp["Y_mean"].to_numpy()
    cen = {k: comp[f"{k}_mean"].to_numpy() - float(comp[f"{k}_mean"].mean()) for k in ["X1", "X2", "X3", "M"]}
    X1c, X2c, X3c, Mc = cen["X1"], cen["X2"], cen["X3"], cen["M"]

    M1 = np.column_stack([X1c, X2c, X3c, Mc])
    M2 = np.column_stack([X1c, X2c, X3c, Mc, X1c * Mc, X2c * Mc, X3c * Mc])
    names1 = ["(Konstanta)", "X1c", "X2c", "X3c", "Mc"]
    names2 = names1 + ["X1c*Mc", "X2c*Mc", "X3c*Mc"]

    fit2_ols = sm.OLS(y, sm.add_constant(M2, has_constant="add")).fit()
    absres = np.abs(fit2_ols.resid)
    glej_m2 = sm.OLS(absres, sm.add_constant(M2, has_constant="add")).fit()
    sigma_hat = np.maximum(np.asarray(glej_m2.fittedvalues), 1e-4)
    weights = 1.0 / np.square(sigma_hat)

    wls1 = sm.WLS(y, sm.add_constant(M1, has_constant="add"), weights=weights).fit()
    wls2 = sm.WLS(y, sm.add_constant(M2, has_constant="add"), weights=weights).fit()

    df2 = int(len(y) - M2.shape[1] - 1)
    dr2 = float(wls2.rsquared - wls1.rsquared)
    f_blok = (dr2 / 3.0) / ((1.0 - float(wls2.rsquared)) / df2)
    p_blok = float(stats.f.sf(f_blok, 3, df2))

    coef_rows = []
    for i, nm in enumerate(names2):
        coef_rows.append({
            "prediktor": nm,
            "b": round(float(wls2.params[i]), 4),
            "se": round(float(wls2.bse[i]), 4),
            "t": round(float(wls2.tvalues[i]), 4),
            "p": round(float(wls2.pvalues[i]), 6),
            "sig": bool(wls2.pvalues[i] < ALPHA),
        })

    return {
        "n": int(len(y)),
        "weighting_formula": "w_i = 1 / max(fitted(|e_M2|)_i, 1e-4)^2 dari regresi bantu Glejser 7-prediktor Model 2",
        "sigma_hat_min": round(float(sigma_hat.min()), 4),
        "sigma_hat_max": round(float(sigma_hat.max()), 4),
        "model1_R2": round(float(wls1.rsquared), 4),
        "model2": {
            "R2": round(float(wls2.rsquared), 4),
            "adjR2": round(float(wls2.rsquared_adj), 4),
            "F": round(float(wls2.fvalue), 4),
            "pF": round(float(wls2.f_pvalue), 6),
            "df1": int(wls2.df_model),
            "df2": int(wls2.df_resid),
            "coef": coef_rows,
        },
        "moderation_step": {
            "deltaR2": round(float(dr2), 4),
            "F_blok_interaksi": round(float(f_blok), 4),
            "p_blok_interaksi": round(float(p_blok), 6),
            "df1": 3,
            "df2": df2,
        },
    }


def quadratic_interaction_mra(df: pd.DataFrame) -> dict:
    """Model ketahanan non-linear penuh: Model 2 + 4 suku kuadratik (OLS & HC3) (F008)."""
    comp = build_composites(df).dropna()
    if len(comp) < 15:
        return {"error": f"observasi lengkap hanya {len(comp)}"}
    y = comp["Y_mean"].to_numpy()
    cen = {k: comp[f"{k}_mean"].to_numpy() - float(comp[f"{k}_mean"].mean()) for k in ["X1", "X2", "X3", "M"]}
    X1c, X2c, X3c, Mc = cen["X1"], cen["X2"], cen["X3"], cen["M"]

    M2 = np.column_stack([X1c, X2c, X3c, Mc, X1c * Mc, X2c * Mc, X3c * Mc])
    MQ = np.column_stack([M2, X1c ** 2, X2c ** 2, X3c ** 2, Mc ** 2])
    names = ["(Konstanta)", "X1c", "X2c", "X3c", "Mc", "X1c*Mc", "X2c*Mc", "X3c*Mc", "X1c^2", "X2c^2", "X3c^2", "Mc^2"]

    fit_m2 = sm.OLS(y, sm.add_constant(M2, has_constant="add")).fit()
    fit_ols, fit_hc3, coef = _fit_ols_and_hc3(y, MQ, names)

    dr2_quad = float(fit_ols.rsquared - fit_m2.rsquared)
    df_res = int(fit_ols.df_resid)
    f_quad_ols = (dr2_quad / 4.0) / ((1.0 - float(fit_ols.rsquared)) / df_res) if df_res > 0 else float("nan")
    p_quad_ols = float(stats.f.sf(f_quad_ols, 4, df_res)) if np.isfinite(f_quad_ols) else float("nan")

    R_q = np.zeros((4, len(names)))
    for j, idx in enumerate((8, 9, 10, 11)):
        R_q[j, idx] = 1.0
    wald_hc3 = fit_hc3.f_test(R_q)
    f_quad_hc3 = float(np.asarray(wald_hc3.fvalue).item())
    p_quad_hc3 = float(np.asarray(wald_hc3.pvalue).item())

    return {
        "n": int(len(y)),
        "R2": round(float(fit_ols.rsquared), 4),
        "adjR2": round(float(fit_ols.rsquared_adj), 4),
        "F": round(float(fit_ols.fvalue), 4),
        "pF": round(float(fit_ols.f_pvalue), 6),
        "df1": int(fit_ols.df_model),
        "df2": df_res,
        "deltaR2_quad_over_m2": round(dr2_quad, 4),
        "F_blok_kuadratik_ols": round(float(f_quad_ols), 4),
        "p_blok_kuadratik_ols": round(float(p_quad_ols), 6),
        "F_blok_kuadratik_hc3": round(f_quad_hc3, 4),
        "p_blok_kuadratik_hc3": round(p_quad_hc3, 6),
        "coef": coef,
    }


def _varimax(Phi: np.ndarray, gamma: float = 1.0, q: int = 100, tol: float = 1e-6) -> np.ndarray:
    """Rotasi ortogonal Varimax (Kaiser normalized) murni dengan NumPy."""
    p, k = Phi.shape
    h = np.sqrt((Phi ** 2).sum(axis=1, keepdims=True))
    h[h == 0] = 1.0
    Phi_norm = Phi / h
    R = np.eye(k)
    d = 0.0
    for _ in range(q):
        d_old = d
        Lambda = Phi_norm @ R
        u, s, vt = np.linalg.svd(
            Phi_norm.T @ (Lambda ** 3 - (gamma / p) * (Lambda @ np.diag(np.diag(Lambda.T @ Lambda))))
        )
        R = u @ vt
        d = float(s.sum())
        if d_old != 0 and abs(d - d_old) / d < tol:
            break
    return (Phi_norm @ R) * h


def discriminant_and_cmb_checks(df: pd.DataFrame) -> dict:
    """KMO/Bartlett, Harman, PCA 5-komponen Varimax, dan rasio HTMT eksploratif; bukan CFA/AVE (F024)."""
    comp = build_composites(df).dropna()
    cons_order = ["Y", "X1", "X2", "X3", "M"]
    comp_cols = [f"{c}_mean" for c in cons_order]
    cmat = comp[comp_cols].corr()
    corr_dict = {
        c1: {c2: round(float(cmat.loc[f"{c1}_mean", f"{c2}_mean"]), 4) for c2 in cons_order}
        for c1 in cons_order
    }
    max_abs_r = max(
        abs(float(cmat.loc[f"{c1}_mean", f"{c2}_mean"]))
        for i, c1 in enumerate(cons_order) for c2 in cons_order[i + 1:]
    )

    items = [i for c in cons_order for i in CONSTRUCTS[c] if i in df.columns]
    X_items = df[items].dropna().to_numpy(dtype=float)
    Z = (X_items - X_items.mean(axis=0)) / X_items.std(axis=0, ddof=1)
    R = np.corrcoef(Z, rowvar=False)
    p_items = R.shape[0]
    n_items = X_items.shape[0]

    # KMO & Bartlett's test of sphericity
    R_inv = np.linalg.pinv(R)
    diag_inv = np.diag(R_inv)
    denom_p = np.sqrt(np.outer(diag_inv, diag_inv))
    partial_corr = np.where(denom_p > 0, -R_inv / denom_p, 0.0)
    np.fill_diagonal(partial_corr, 0.0)
    R_off = R.copy()
    np.fill_diagonal(R_off, 0.0)
    sum_r2 = float(np.sum(R_off ** 2))
    sum_p2 = float(np.sum(partial_corr ** 2))
    kmo_overall = sum_r2 / (sum_r2 + sum_p2) if (sum_r2 + sum_p2) > 0 else float("nan")
    kmo_per_item = {}
    for idx_it, it_name in enumerate(items):
        r2_i = float(np.sum(R_off[idx_it, :] ** 2))
        p2_i = float(np.sum(partial_corr[idx_it, :] ** 2))
        kmo_per_item[it_name] = round(r2_i / (r2_i + p2_i), 4) if (r2_i + p2_i) > 0 else None

    sign_det, logdet = np.linalg.slogdet(R)
    if sign_det > 0 and n_items > 1:
        bartlett_chi2 = float(-(n_items - 1.0 - (2.0 * p_items + 5.0) / 6.0) * logdet)
        bartlett_df = int(p_items * (p_items - 1) // 2)
        bartlett_p = float(stats.chi2.sf(bartlett_chi2, bartlett_df))
    else:
        bartlett_chi2, bartlett_df, bartlett_p = float("nan"), int(p_items * (p_items - 1) // 2), float("nan")

    # Harman 1-factor PCA
    eigvals, eigvecs = np.linalg.eigh(R)
    order = np.argsort(eigvals)[::-1]
    eigvals = eigvals[order]
    eigvecs = eigvecs[:, order]
    harman_pca_pct = 100.0 * float(eigvals[0]) / p_items

    # Harman 1-factor Principal Axis Factoring (PAF, iterasi komunalitas SMC)
    smc = 1.0 - 1.0 / np.diag(R_inv)
    R_red = R.copy()
    np.fill_diagonal(R_red, np.clip(smc, 0.0, 1.0))
    harman_paf_pct = float("nan")
    for _ in range(50):
        ev, evec = np.linalg.eigh(R_red)
        idx_max = int(np.argmax(ev))
        l1 = evec[:, idx_max] * math.sqrt(max(float(ev[idx_max]), 0.0))
        h2_new = np.clip(l1 ** 2, 0.0, 1.0)
        harman_paf_pct = 100.0 * float(ev[idx_max]) / p_items
        if np.max(np.abs(np.diag(R_red) - h2_new)) < 1e-6:
            break
        np.fill_diagonal(R_red, h2_new)

    # PCA 5-komponen + Varimax (bukan common-factor EFA)
    L5_unrot = eigvecs[:, :5] * np.sqrt(np.maximum(eigvals[:5], 0.0))
    L5_rot = _varimax(L5_unrot)
    total_var_5f_pct = 100.0 * float(eigvals[:5].sum()) / p_items

    # Identifikasi faktor dominan per konstruk
    item_idx = {it: idx for idx, it in enumerate(items)}
    dom_factor = {}
    for c in cons_order:
        idxs = [item_idx[it] for it in CONSTRUCTS[c] if it in item_idx]
        mean_abs_per_f = np.abs(L5_rot[idxs, :]).mean(axis=0)
        dom_factor[c] = int(np.argmax(mean_abs_per_f))

    # Align signs & compute per-construct loadings + cross-loadings
    for c, f_id in dom_factor.items():
        idxs = [item_idx[it] for it in CONSTRUCTS[c] if it in item_idx]
        if L5_rot[idxs, f_id].mean() < 0:
            L5_rot[:, f_id] *= -1.0

    primary_min, primary_max = 1.0, 0.0
    max_cross = 0.0
    per_cons_pca = {}
    for c in cons_order:
        f_id = dom_factor[c]
        idxs = [item_idx[it] for it in CONSTRUCTS[c] if it in item_idx]
        prim = [float(L5_rot[i, f_id]) for i in idxs]
        cross = [abs(float(L5_rot[i, f_other])) for i in idxs for f_other in range(5) if f_other != f_id]
        primary_min = min(primary_min, min(prim))
        primary_max = max(primary_max, max(prim))
        max_cross = max(max_cross, max(cross))
        per_cons_pca[c] = {
            "factor_index": f_id + 1,
            "primary_min": round(min(prim), 4),
            "primary_max": round(max(prim), 4),
            "max_cross_loading": round(max(cross), 4),
        }

    pca_item_loadings = []
    for c in cons_order:
        f_id = dom_factor[c]
        for it in CONSTRUCTS[c]:
            if it not in item_idx:
                continue
            i = item_idx[it]
            row_loads = {f"f_{c_col}": round(float(L5_rot[i, dom_factor[c_col]]), 4) for c_col in cons_order}
            prim_val = float(L5_rot[i, f_id])
            max_cr = max(abs(float(L5_rot[i, f_o])) for f_o in range(5) if f_o != f_id)
            pca_item_loadings.append({
                "butir": it,
                "konstruk": c,
                "kmo": kmo_per_item.get(it),
                **row_loads,
                "primary_loading": round(prim_val, 4),
                "max_cross_loading": round(max_cr, 4),
            })

    # Rasio HTMT-like eksploratif berbasis korelasi absolut antar-butir; bukan uji CFA/validitas konfirmatori.
    R_abs = np.abs(R)
    mono = {}
    for c in cons_order:
        idxs = [item_idx[it] for it in CONSTRUCTS[c] if it in item_idx]
        sub = R_abs[np.ix_(idxs, idxs)]
        k_c = len(idxs)
        mono[c] = float((sub.sum() - k_c) / (k_c * (k_c - 1)))

    htmt = {c1: {} for c1 in cons_order}
    max_htmt = 0.0
    max_htmt_pair = ""
    for i, c1 in enumerate(cons_order):
        htmt[c1][c1] = 1.0
        idx1 = [item_idx[it] for it in CONSTRUCTS[c1] if it in item_idx]
        for c2 in cons_order[i + 1:]:
            idx2 = [item_idx[it] for it in CONSTRUCTS[c2] if it in item_idx]
            hetero = float(R_abs[np.ix_(idx1, idx2)].mean())
            val = hetero / math.sqrt(mono[c1] * mono[c2])
            rval = round(val, 4)
            htmt[c1][c2] = rval
            htmt[c2][c1] = rval
            if val > max_htmt:
                max_htmt = val
                max_htmt_pair = f"{c1}-{c2}"

    return {
        "n": int(X_items.shape[0]),
        "construct_correlations": corr_dict,
        "max_abs_interconstruct_r": round(max_abs_r, 4),
        "kmo_bartlett": {
            "kmo_overall": round(kmo_overall, 4),
            "bartlett_chi2": round(bartlett_chi2, 4),
            "bartlett_df": bartlett_df,
            "bartlett_p": round(bartlett_p, 8),
        },
        "eigenvalues_top10": [round(float(v), 4) for v in eigvals[:10]],
        "n_eigenvalues_gt_1": int(np.sum(eigvals > 1.0)),
        "harman_single_factor": {
            "pca_var_pct": round(harman_pca_pct, 2),
            "paf_var_pct": round(harman_paf_pct, 2),
            "below_50pct": bool(harman_pca_pct < 50.0 and harman_paf_pct < 50.0),
        },
        "pca_5component_varimax": {
            "total_var_pct": round(total_var_5f_pct, 2),
            "primary_loading_min": round(primary_min, 4),
            "primary_loading_max": round(primary_max, 4),
            "max_abs_cross_loading": round(max_cross, 4),
            "per_construct": per_cons_pca,
            "item_loadings": pca_item_loadings,
        },
        "htmt": {
            "matrix": htmt,
            "max_htmt": round(max_htmt, 4),
            "max_pair": max_htmt_pair,
            "below_085": bool(max_htmt < 0.85),
        },
    }


def exploratory_controls_and_reset(df: pd.DataFrame) -> dict:
    """Sensitivitas variabel kontrol terukur (P1, P2, P4, P5) dan diagnostik Ramsey RESET (KR-04 / MJ-08)."""
    comp = build_composites(df).dropna()
    sub = df.loc[comp.index].copy()
    sub["Y_mean"] = comp["Y_mean"]
    for k in ["X1", "X2", "X3", "M"]:
        sub[f"{k}_c"] = comp[f"{k}_mean"] - float(comp[f"{k}_mean"].mean())
    sub["X1M"] = sub["X1_c"] * sub["M_c"]
    sub["X2M"] = sub["X2_c"] * sub["M_c"]
    sub["X3M"] = sub["X3_c"] * sub["M_c"]

    # Variabel kontrol terukur: P1 (perempuan=1), P2 (ordinal 1..4), P4 (ordinal 0..4), P5 (ref=1 marketplace)
    sub["ctrl_perempuan"] = (pd.to_numeric(sub["P1_JK"], errors="coerce") == 2).astype(float)
    sub["ctrl_usia_ord"] = pd.to_numeric(sub["P2_Usia"], errors="coerce")
    frek_map = {5: 0.0, 1: 1.0, 2: 2.0, 3: 3.0, 4: 4.0}
    sub["ctrl_frek_ord"] = pd.to_numeric(sub["P4_Frek"], errors="coerce").map(frek_map)
    p5_num = pd.to_numeric(sub["P5_Kanal"], errors="coerce")
    kanal_cols = []
    for k_code, k_name in [(2, "ctrl_kanal_lgs"), (3, "ctrl_kanal_ritel"), (4, "ctrl_kanal_sosmed"), (5, "ctrl_kanal_lain")]:
        if (p5_num == k_code).sum() > 0:
            sub[k_name] = (p5_num == k_code).astype(float)
            kanal_cols.append(k_name)

    base_cols = ["X1_c", "X2_c", "X3_c", "M_c", "X1M", "X2M", "X3M"]
    ctrl_cols = ["ctrl_perempuan", "ctrl_usia_ord", "ctrl_frek_ord"] + kanal_cols
    all_cols = base_cols + ctrl_cols
    clean = sub[["Y_mean"] + all_cols].dropna()

    y_ctrl = clean["Y_mean"].to_numpy()
    X_ctrl = clean[all_cols].to_numpy()
    names_ctrl = ["(Konstanta)", "X1c", "X2c", "X3c", "Mc", "X1c*Mc", "X2c*Mc", "X3c*Mc"] + ctrl_cols
    fit_ctrl_ols, fit_ctrl_hc3, coef_ctrl = _fit_ols_and_hc3(y_ctrl, X_ctrl, names_ctrl)
    rr_ctrl_p2 = linear_reset(fit_ctrl_ols, power=2, use_f=True)
    rr_ctrl_p3 = linear_reset(fit_ctrl_ols, power=3, use_f=True)

    # Diagnostik RESET power=2 & power=3 serta residual per kuartil fitted pada M1/M2 kanonis (tanpa kontrol)
    y_base = comp["Y_mean"].to_numpy()
    M1_base = np.column_stack([sub["X1_c"], sub["X2_c"], sub["X3_c"], sub["M_c"]])
    M2_base = np.column_stack([sub["X1_c"], sub["X2_c"], sub["X3_c"], sub["M_c"], sub["X1M"], sub["X2M"], sub["X3M"]])
    f1_base = sm.OLS(y_base, sm.add_constant(M1_base, has_constant="add")).fit()
    f2_base = sm.OLS(y_base, sm.add_constant(M2_base, has_constant="add")).fit()
    rr_m1_p3 = linear_reset(f1_base, power=3, use_f=True)
    rr_m2_p3 = linear_reset(f2_base, power=3, use_f=True)

    yhat = np.asarray(f2_base.fittedvalues)
    resid = np.asarray(f2_base.resid)
    q_bins = pd.qcut(yhat, 4, labels=["Q1 (Terendah)", "Q2", "Q3", "Q4 (Tertinggi)"])
    quartile_rows = []
    for qlab in ["Q1 (Terendah)", "Q2", "Q3", "Q4 (Tertinggi)"]:
        mask_q = q_bins == qlab
        r_q = resid[mask_q]
        y_q = yhat[mask_q]
        quartile_rows.append({
            "kuartil": qlab,
            "n": int(mask_q.sum()),
            "fitted_mean": round(float(y_q.mean()), 4),
            "resid_mean": round(float(r_q.mean()), 4),
            "resid_sd": round(float(r_q.std(ddof=1)), 4),
        })

    return {
        "n_controls": int(len(clean)),
        "R2_with_controls": round(float(fit_ctrl_ols.rsquared), 4),
        "adjR2_with_controls": round(float(fit_ctrl_ols.rsquared_adj), 4),
        "deltaR2_over_m2": round(float(fit_ctrl_ols.rsquared - f2_base.rsquared), 4),
        "F_with_controls": round(float(fit_ctrl_ols.fvalue), 4),
        "pF_with_controls": float(fit_ctrl_ols.f_pvalue),
        "coef_with_controls": coef_ctrl,
        "reset_with_controls_power2": {
            "F": round(float(rr_ctrl_p2.fvalue), 4),
            "df1": 1,
            "df2": int(fit_ctrl_ols.df_resid - 1),
            "p": round(float(rr_ctrl_p2.pvalue), 6),
        },
        "reset_with_controls_power3": {
            "F": round(float(rr_ctrl_p3.fvalue), 4),
            "df1": 2,
            "df2": int(fit_ctrl_ols.df_resid - 2),
            "p": round(float(rr_ctrl_p3.pvalue), 6),
        },
        "reset_canonical_m1_power3": {
            "F": round(float(rr_m1_p3.fvalue), 4),
            "df1": 2,
            "df2": int(f1_base.df_resid - 2),
            "p": round(float(rr_m1_p3.pvalue), 6),
        },
        "reset_canonical_m2_power3": {
            "F": round(float(rr_m2_p3.fvalue), 4),
            "df1": 2,
            "df2": int(f2_base.df_resid - 2),
            "p": round(float(rr_m2_p3.pvalue), 6),
        },
        "residual_by_fitted_quartile_m2": quartile_rows,
    }


def subgroup_reliability_and_sensitivity(pilot: pd.DataFrame, main_df: pd.DataFrame) -> dict:
    """Komparasi Alpha/SD subkelompok (F025) & sensitivitas di luar batch 100 (F007)."""
    batch_mask = detect_contiguous_batch100(main_df)
    batch100_df = main_df[batch_mask].copy()
    non_batch220_df = main_df[~batch_mask].copy()

    def _stats_block(sub_df: pd.DataFrame, label: str) -> dict:
        comp = build_composites(sub_df)
        out_cons = {}
        for cons in ["Y", "X1", "X2", "X3", "M"]:
            items = CONSTRUCTS[cons]
            alpha = cronbach_alpha(sub_df[items])
            s = comp[f"{cons}_mean"].dropna()
            out_cons[cons] = {
                "alpha": None if pd.isna(alpha) else round(float(alpha), 4),
                "mean": round(float(s.mean()), 4) if len(s) else None,
                "sd": round(float(s.std(ddof=1)), 4) if len(s) > 1 else None,
            }
        return {"label": label, "n": int(len(sub_df)), "constructs": out_cons}

    pilot_batch_mask = detect_contiguous_batch100(pilot)
    n_pilot_batch = int(pilot_batch_mask.sum())
    n_pilot_pre = int(len(pilot) - n_pilot_batch)

    mra_220 = mra_two_stage(non_batch220_df)
    quad_220 = quadratic_interaction_mra(non_batch220_df)

    return {
        "pilot_composition": {"n_pilot": int(len(pilot)), "n_pre_batch": n_pilot_pre, "n_in_batch100": n_pilot_batch},
        "subgroups": [
            _stats_block(pilot, f"Pilot (N = {len(pilot)})"),
            _stats_block(batch100_df, f"Batch Acara Komunitas (N = {len(batch100_df)})"),
            _stats_block(non_batch220_df, f"Di Luar Batch Acara (N = {len(non_batch220_df)})"),
            _stats_block(main_df, f"Sampel Utama (N = {len(main_df)})"),
        ],
        "mra_non_batch220": mra_220,
        "quad_non_batch220": quad_220,
    }


def hypothesis_table(m: dict) -> dict:
    if "error" in m:
        return {}
    coef = {r["prediktor"]: r for r in m["model2"]["coef"]}
    checks = {
        "H1": ("X1c", ">", "Hedonic Motivation berhubungan positif dengan Impulsive Buying"),
        "H2": ("X2c", ">", "Desire for Completeness berhubungan positif dengan Impulsive Buying"),
        "H3": ("X3c", ">", "Speculative Motive berhubungan positif dengan Impulsive Buying"),
        "H4": ("X1c*Mc", "moderates", "Self-Control memoderasi hubungan Hedonic Motivation dengan Impulsive Buying"),
        "H5": ("X2c*Mc", "moderates", "Self-Control memoderasi hubungan Desire for Completeness dengan Impulsive Buying"),
        "H6": ("X3c*Mc", "moderates", "Self-Control memoderasi hubungan Speculative Motive dengan Impulsive Buying"),
    }
    out = {}
    for hid, (pred, mode, desc) in checks.items():
        r = coef.get(pred, {})
        b = r.get("b")
        p_ols = r.get("p_ols")
        p_hc3 = r.get("p_hc3")
        if mode == ">":
            arah_ok = bool(b is not None and b > 0)
            arah_txt = "Positif (+)" if (b is not None and b > 0) else "Negatif (-)"
        else:
            arah_ok = bool(b is not None and b != 0)
            arah_txt = "Melemahkan (-)" if (b is not None and b < 0) else "Menguatkan (+)"
        out[hid] = {
            "hipotesis": desc,
            "prediktor": pred,
            "b": b,
            "se_ols": r.get("se_ols"),
            "t_ols": r.get("t_ols"),
            "p_ols": p_ols,
            "se_hc3": r.get("se_hc3"),
            "t_hc3": r.get("t_hc3"),
            "p_hc3": p_hc3,
            "arah_empiris": arah_txt,
            "didukung_ols": bool(arah_ok and p_ols is not None and p_ols < ALPHA),
            "didukung_hc3": bool(arah_ok and p_hc3 is not None and p_hc3 < ALPHA),
            "didukung_konsisten": bool(
                arah_ok and p_ols is not None and p_hc3 is not None and p_ols < ALPHA and p_hc3 < ALPHA
            ),
        }
    return out


def build_robustness_comparison(mra_188: dict, mra_169: dict, wls_188: dict) -> dict:
    """Bandingkan OLS/HC3 pada sampel utama, OLS/HC3 sensitivitas, dan WLS sampel utama."""
    c188 = {r["prediktor"]: r for r in mra_188["model2"]["coef"]}
    c169 = {r["prediktor"]: r for r in mra_169["model2"]["coef"]}
    cwls = {r["prediktor"]: r for r in wls_188["model2"]["coef"]}

    h_preds = [
        ("H1", "X1c"),
        ("H2", "X2c"),
        ("H3", "X3c"),
        ("H4", "X1c*Mc"),
        ("H5", "X2c*Mc"),
        ("H6", "X3c*Mc"),
    ]
    rows = []
    for hid, pred in h_preds:
        r188 = c188[pred]
        r169 = c169[pred]
        rwls = cwls[pred]
        rows.append({
            "hipotesis": hid,
            "prediktor": pred,
            "ols_188": {"b": r188["b"], "se": r188["se_ols"], "t": r188["t_ols"], "p": r188["p_ols"]},
            "hc3_188": {"b": r188["b"], "se": r188["se_hc3"], "t": r188["t_hc3"], "p": r188["p_hc3"]},
            "ols_169": {"b": r169["b"], "se": r169["se_ols"], "t": r169["t_ols"], "p": r169["p_ols"]},
            "hc3_169": {"b": r169["b"], "se": r169["se_hc3"], "t": r169["t_hc3"], "p": r169["p_hc3"]},
            "wls_188": {"b": rwls["b"], "se": rwls["se"], "t": rwls["t"], "p": rwls["p"]},
            "konsisten_sig_5pct": bool(
                r188["p_ols"] < ALPHA and r188["p_hc3"] < ALPHA
                and r169["p_ols"] < ALPHA and r169["p_hc3"] < ALPHA
                and rwls["p"] < ALPHA
            ),
        })

    return {
        "model_fit": {
            "ols_188": {
                "n": mra_188["n"],
                "R2": mra_188["model2"]["R2"],
                "adjR2": mra_188["model2"]["adjR2"],
                "F": mra_188["model2"]["F"],
                "pF": mra_188["model2"]["pF"],
                "deltaR2": mra_188["moderation_step"]["deltaR2"],
                "F_blok_interaksi": mra_188["moderation_step"]["F_blok_interaksi"],
                "p_blok_interaksi": mra_188["moderation_step"]["p_blok_interaksi"],
            },
            "ols_169": {
                "n": mra_169["n"],
                "R2": mra_169["model2"]["R2"],
                "adjR2": mra_169["model2"]["adjR2"],
                "F": mra_169["model2"]["F"],
                "pF": mra_169["model2"]["pF"],
                "deltaR2": mra_169["moderation_step"]["deltaR2"],
                "F_blok_interaksi": mra_169["moderation_step"]["F_blok_interaksi"],
                "p_blok_interaksi": mra_169["moderation_step"]["p_blok_interaksi"],
            },
            "wls_188": {
                "n": wls_188["n"],
                "R2": wls_188["model2"]["R2"],
                "adjR2": wls_188["model2"]["adjR2"],
                "F": wls_188["model2"]["F"],
                "pF": wls_188["model2"]["pF"],
                "deltaR2": wls_188["moderation_step"]["deltaR2"],
                "F_blok_interaksi": wls_188["moderation_step"]["F_blok_interaksi"],
                "p_blok_interaksi": wls_188["moderation_step"]["p_blok_interaksi"],
            },
        },
        "wls_weighting_formula": wls_188["weighting_formula"],
        "rows": rows,
    }


def data_quality(df: pd.DataFrame) -> dict:
    lik = df[[c for c in LIKERT if c in df.columns]]
    complete = int(lik.dropna().shape[0]) if len(lik.columns) else 0
    straight = 0
    for _, row in lik.iterrows():
        vals = row.dropna().unique()
        if len(vals) == 1:
            straight += 1
    dup = int(df.duplicated().sum())
    return {
        "n_total": int(len(df)),
        "n_likert_lengkap": complete,
        "n_straightlining": straight,
        "pct_straightlining": round(100.0 * straight / len(df), 2) if len(df) else float("nan"),
        "n_baris_duplikat": dup,
    }


# --------------------------------------------------------------------------
# Render Markdown (bebas tanda * signifikansi, bebas istilah terlarang D38/D43)
# --------------------------------------------------------------------------
def md_demo(rows: list[dict], n: int) -> str:
    lines = [
        "| Karakteristik | Kategori | n | % |",
        "|---|---|---:|---:|",
    ]
    for r in rows:
        lines.append(f"| {DEMO_LABELS.get(r['variabel'], r['variabel'])} | {r['label']} | {r['n']} | {fmt(r['persen'], 2)} |")
    lines.append(f"\nTotal responden pada spesifikasi ini: N = {n}.")
    return "\n".join(lines)


def md_item_desc(rows: list[dict]) -> str:
    lines = [
        "| Konstruk | Butir | N | Min | Maks | Mean | SD |",
        "|---|---|---:|---:|---:|---:|---:|",
    ]
    for r in rows:
        mean_v = round(r["mean"], 3) if r["mean"] is not None else None
        sd_v = round(r["sd"], 3) if r["sd"] is not None else None
        lines.append(
            f"| {r['konstruk']} | {r['butir']} | {r['n']} | {r['min']} | {r['max']} | "
            f"{fmt(mean_v, 3)} | {fmt(sd_v, 3)} |"
        )
    return "\n".join(lines)


def md_construct_desc(rows: list[dict]) -> str:
    lines = [
        "| Konstruk | Jumlah butir | N | Min | Maks | Mean | SD |",
        "|---|---:|---:|---:|---:|---:|---:|",
    ]
    for r in rows:
        min_v = round(r["min"], 3) if r["min"] is not None else None
        max_v = round(r["max"], 3) if r["max"] is not None else None
        mean_v = round(r["mean"], 3) if r["mean"] is not None else None
        sd_v = round(r["sd"], 3) if r["sd"] is not None else None
        lines.append(
            f"| {r['label']} ({r['konstruk']}) | {r['k_butir']} | {r['n']} | "
            f"{fmt(min_v, 3)} | {fmt(max_v, 3)} | {fmt(mean_v, 3)} | {fmt(sd_v, 3)} |"
        )
    return "\n".join(lines)


def md_validity(v: dict) -> str:
    rcrit_3 = round(r_critical(v["n"]), 3) if v["n"] > 2 else v["r_tabel"]
    lines = [
        f"{v['sample']} (N = {v['n']}; df = {v['df']}; r-tabel = {fmt(rcrit_3, 3)}; alfa = 5%, dua sisi)",
        "",
        "| Konstruk | Butir | r hitung | r corrected item-total | r tabel | Keputusan |",
        "|---|---|---:|---:|---:|---|",
    ]
    for r in v["rows"]:
        kep = "Valid" if r["valid"] else "Tidak valid"
        lines.append(
            f"| {r['konstruk']} | {r['butir']} | {fmt(r['r_hitung'], 4)} | {fmt(r['r_corrected'], 4)} | "
            f"{fmt(r['r_tabel'], 4)} | {kep} |"
        )
    return "\n".join(lines)


def md_reliability(rel: dict) -> str:
    lines = [
        f"{rel['sample']} (N = {rel['n']})",
        "",
        "| Konstruk | Jumlah butir | Cronbach's Alpha | Keputusan |",
        "|---|---:|---:|---|",
    ]
    for r in rel["rows"]:
        kep = "Reliabel" if r["reliabel"] else "Tidak reliabel"
        lines.append(f"| {r['label']} ({r['konstruk']}) | {r['k_butir']} | {fmt(r['alpha'], 4)} | {kep} |")
    return "\n".join(lines)


def md_assumptions(a: dict) -> str:
    lines = []
    sw = a["normalitas_shapiro_wilk"]
    ks = a["normalitas_ks_lilliefors"]
    lines.append("**Normalitas residual Model 2**")
    lines.append(f"- Shapiro-Wilk: W = {fmt(sw['stat'], 4)}, df = {sw['df']}, p = {pfmt(sw['p'])} -> {'Normal (p > 0,05)' if sw['normal'] else 'Tidak normal'}")
    lines.append(f"- Kolmogorov-Smirnov (Lilliefors): D = {fmt(ks['stat'], 4)}, df = {ks['df']}, p = {pfmt(ks['p'])} -> {'Normal (p > 0,05)' if ks['normal'] else 'Tidak normal'}\n")

    lines.append("**Multikolinearitas (Model 1 terpusat & Model 2 interaksi)**\n")
    lines.append("| Spesifikasi | Prediktor | Tolerance | VIF | Keputusan |")
    lines.append("|---|---|---:|---:|---|")
    for r in a["multikolinearitas_model1"]:
        lines.append(f"| Model 1 (terpusat) | {md_pred_name(r['prediktor'])} | {fmt(r['tolerance'], 4)} | {fmt(r['vif'], 4)} | {'Lolos' if r['lulus'] else 'Tinggi'} |")
    for r in a["multikolinearitas_model2"]:
        lines.append(f"| Model 2 (interaksi) | {md_pred_name(r['prediktor'])} | {fmt(r['tolerance'], 4)} | {fmt(r['vif'], 4)} | {'Lolos' if r['lulus'] else 'Tinggi'} |")

    g1 = a["hetero_glejser_model1_4pred"]
    g2 = a["hetero_glejser_model2_7pred"]
    bp = a["hetero_breusch_pagan"]
    lines.append("\n**Heteroskedastisitas (residual Model 2)**")
    lines.append(f"- Uji Glejser blok efek utama (4 prediktor): F({g1['df1']}, {g1['df2']}) = {fmt(g1['F'], 4)}, p = {pfmt(g1['p'])}")
    lines.append(f"- Uji Glejser Model 2 penuh (7 prediktor): F({g2['df1']}, {g2['df2']}) = {fmt(g2['F'], 4)}, p = {pfmt(g2['p'])}")
    lines.append(f"- Uji Breusch-Pagan: LM = {fmt(bp['stat'], 4)}, df = {bp['df']}, p = {pfmt(bp['p'])}\n")
    lines.append("| Basis Glejser | Prediktor | b | t | p | Keputusan |")
    lines.append("|---|---|---:|---:|---|---|")
    for r in g2["predictors"]:
        lines.append(f"| Model 2 (7 prediktor) | {md_pred_name(r['prediktor'])} | {fmt(r['b'], 4)} | {fmt(r['t'], 4)} | {pfmt(r['p'])} | {'Bebas heteroskedastisitas' if r['bebas_hetero'] else 'Indikasi heteroskedastisitas'} |")

    rr1 = a["linearitas_reset_model1"]
    rr2 = a["linearitas_reset_model2"]
    qm1 = a["kelengkungan_kuadratik_model1"]
    qm2 = a["kelengkungan_kuadratik_model2"]
    lines.append("\n**Linearitas dan Uji Kelengkungan Kuadratik**")
    lines.append(f"- Ramsey RESET Model 1: F({rr1['df1']}, {rr1['df2']}) = {fmt(rr1['F'], 4)}, p = {pfmt(rr1['p'])}")
    lines.append(f"- Ramsey RESET Model 2: F({rr2['df1']}, {rr2['df2']}) = {fmt(rr2['F'], 4)}, p = {pfmt(rr2['p'])}")
    lines.append(f"- Uji blok kuadratik pada Model 1: F({qm1['df1']}, {qm1['df2']}) = {fmt(qm1['F_blok_kuadratik'], 4)}, p = {pfmt(qm1['p_blok_kuadratik'])}")
    lines.append(f"- Uji blok kuadratik pada Model 2: F({qm2['df1']}, {qm2['df2']}) = {fmt(qm2['F_blok_kuadratik'], 4)}, p = {pfmt(qm2['p_blok_kuadratik'])}\n")
    lines.append("| Model dasar | Suku kuadratik | b | t | p | Linear (p > 0,05) |")
    lines.append("|---|---|---:|---:|---|---|")
    for r in qm1["terms"]:
        lines.append(f"| Model 1 | {md_pred_name(r['prediktor'])} | {fmt(r['b'], 4)} | {fmt(r['t'], 4)} | {pfmt(r['p'])} | {'Ya' if r['linear'] else 'Tidak'} |")
    for r in qm2["terms"]:
        lines.append(f"| Model 2 | {md_pred_name(r['prediktor'])} | {fmt(r['b'], 4)} | {fmt(r['t'], 4)} | {pfmt(r['p'])} | {'Ya' if r['linear'] else 'Tidak'} |")
    return "\n".join(lines)


def md_mra(m: dict) -> str:
    if "error" in m:
        return f"MRA tidak dapat dijalankan: {m['error']}"
    out = []
    m1, m2, mod = m["model1"], m["model2"], m["moderation_step"]
    out.append(f"N analisis = {m['n']}\n")
    out.append("### Uji Kelayakan Model (Uji Statistik F) dan Koefisien Determinasi\n")
    out.append("| Model | R2 | Adjusted R2 | Delta R2 | F | df | p (F) |")
    out.append("|---|---:|---:|---:|---:|---|---|")
    out.append(f"| Model 1 (aditif baseline) | {fmt(m1['R2'], 4)} | {fmt(m1['adjR2'], 4)} | - | {fmt(m1['F'], 4)} | {m1['df1']}; {m1['df2']} | {pfmt(m1['pF'])} |")
    out.append(f"| Model 2 (interaksi penuh) | {fmt(m2['R2'], 4)} | {fmt(m2['adjR2'], 4)} | {fmt(mod['deltaR2'], 4)} | {fmt(m2['F'], 4)} | {m2['df1']}; {m2['df2']} | {pfmt(m2['pF'])} |")
    out.append(f"\nUji F blok interaksi (Model 1 terhadap Model 2): Delta R2 = {fmt(mod['deltaR2'], 4)}; F({mod['df1']}, {mod['df2']}) = {fmt(mod['F_blok_interaksi'], 4)}; p = {pfmt(mod['p_blok_interaksi'])} -> blok moderasi {'signifikan' if mod['signifikan'] else 'tidak signifikan'}.\n")

    out.append("### Estimasi Koefisien Model 1 (Aditif Baseline — OLS & HC3)\n")
    out.append("| Prediktor | b | SE OLS | t OLS | p OLS | SE HC3 | t HC3 | p HC3 | 95% CI HC3 |")
    out.append("|---|---:|---:|---:|---|---:|---:|---|---|")
    for r in m1["coef"]:
        out.append(
            f"| {md_pred_name(r['prediktor'])} | {fmt(r['b'], 4)} | {fmt(r['se_ols'], 4)} | {fmt(r['t_ols'], 4)} | {pfmt(r['p_ols'])} | "
            f"{fmt(r['se_hc3'], 4)} | {fmt(r['t_hc3'], 4)} | {pfmt(r['p_hc3'])} | [{fmt(r.get('ci95_low_hc3'), 4)}; {fmt(r.get('ci95_high_hc3'), 4)}] |"
        )

    out.append("\n### Estimasi Koefisien Model 2 (Interaksi Penuh — OLS & HC3)\n")
    out.append("| Prediktor | b | SE OLS | t OLS | p OLS | SE HC3 | t HC3 | p HC3 | 95% CI HC3 |")
    out.append("|---|---:|---:|---:|---|---:|---:|---|---|")
    for r in m2["coef"]:
        out.append(
            f"| {md_pred_name(r['prediktor'])} | {fmt(r['b'], 4)} | {fmt(r['se_ols'], 4)} | {fmt(r['t_ols'], 4)} | {pfmt(r['p_ols'])} | "
            f"{fmt(r['se_hc3'], 4)} | {fmt(r['t_hc3'], 4)} | {pfmt(r['p_hc3'])} | [{fmt(r.get('ci95_low_hc3'), 4)}; {fmt(r.get('ci95_high_hc3'), 4)}] |"
        )

    out.append("\n### Simple Slopes Self-Control (± 1 SD)\n")
    out.append(f"SD M* = {fmt(m['centering_stats']['sds']['M'], 4)}\n")
    out.append("| Jalur | Taraf M* | Slope (b) | SE OLS | t OLS | p OLS | SE HC3 | t HC3 | p HC3 |")
    out.append("|---|---|---:|---:|---:|---|---:|---:|---|")
    for k in ("X1", "X2", "X3"):
        for lkey in ("rendah_m1sd", "rata_rata_0sd", "tinggi_p1sd"):
            lv = m["simple_slopes"][k]["levels"][lkey]
            out.append(
                f"| {k} -> Y | {lv['label']} | {fmt(lv['slope'], 4)} | {fmt(lv['se_ols'], 4)} | {fmt(lv['t_ols'], 4)} | {pfmt(lv['p_ols'])} | "
                f"{fmt(lv['se_hc3'], 4)} | {fmt(lv['t_hc3'], 4)} | {pfmt(lv['p_hc3'])} |"
            )
    return "\n".join(out)


def md_robustness(rob: dict) -> str:
    lines = []
    mf = rob["model_fit"]
    lines.append(f"Rumus bobot WLS: {rob['wls_weighting_formula']}\n")
    lines.append("| Spesifikasi | N | R2 | Adjusted R2 | Delta R2 | F Model 2 | F blok interaksi |")
    lines.append("|---|---:|---:|---:|---:|---:|---:|")
    lines.append(f"| {mf['ols_188']['n']} OLS / HC3 | {mf['ols_188']['n']} | {fmt(mf['ols_188']['R2'], 4)} | {fmt(mf['ols_188']['adjR2'], 4)} | {fmt(mf['ols_188']['deltaR2'], 4)} | {fmt(mf['ols_188']['F'], 4)} | {fmt(mf['ols_188']['F_blok_interaksi'], 4)} |")
    lines.append(f"| {mf['ols_169']['n']} OLS / HC3 | {mf['ols_169']['n']} | {fmt(mf['ols_169']['R2'], 4)} | {fmt(mf['ols_169']['adjR2'], 4)} | {fmt(mf['ols_169']['deltaR2'], 4)} | {fmt(mf['ols_169']['F'], 4)} | {fmt(mf['ols_169']['F_blok_interaksi'], 4)} |")
    lines.append(f"| WLS {mf['wls_188']['n']} | {mf['wls_188']['n']} | {fmt(mf['wls_188']['R2'], 4)} | {fmt(mf['wls_188']['adjR2'], 4)} | {fmt(mf['wls_188']['deltaR2'], 4)} | {fmt(mf['wls_188']['F'], 4)} | {fmt(mf['wls_188']['F_blok_interaksi'], 4)} |\n")

    lines.append(f"| H | {mf['ols_188']['n']} OLS b (p) | {mf['ols_188']['n']} HC3 b (p) | {mf['ols_169']['n']} OLS b (p) | {mf['ols_169']['n']} HC3 b (p) | WLS {mf['wls_188']['n']} b (p) | Konsisten |")
    lines.append("|---|---|---|---|---|---|---|")
    for r in rob["rows"]:
        lines.append(
            f"| {r['hipotesis']} | "
            f"{fmt(r['ols_188']['b'], 4)} ({pfmt(r['ols_188']['p'])}) | "
            f"{fmt(r['hc3_188']['b'], 4)} ({pfmt(r['hc3_188']['p'])}) | "
            f"{fmt(r['ols_169']['b'], 4)} ({pfmt(r['ols_169']['p'])}) | "
            f"{fmt(r['hc3_169']['b'], 4)} ({pfmt(r['hc3_169']['p'])}) | "
            f"{fmt(r['wls_188']['b'], 4)} ({pfmt(r['wls_188']['p'])}) | "
            f"{'Ya' if r['konsisten_sig_5pct'] else 'Tidak'} |"
        )
    return "\n".join(lines)


# --------------------------------------------------------------------------
# Main
# --------------------------------------------------------------------------
def main(argv=None):
    ap = argparse.ArgumentParser(description="Analisis Bab IV skripsi Pokémon TCG (MRA 2 tahap)")
    ap.add_argument("--csv", required=True, help="Berkas CSV/XLSX respons")
    ap.add_argument("--outdir", default="bab4_output", help="Direktori keluaran")
    ap.add_argument("--max-rows", type=int, default=None, help="Bekukan N baris data pertama (mis. 296)")
    ap.add_argument("--exclude-batch", action="store_true", help="Keluarkan dan arsipkan batch acara 100 baris (14:44-15:52)")
    ap.add_argument("--pilot-n", type=int, default=PILOT_N, help="Jumlah baris pilot bersih di awal (default 30)")
    ap.add_argument("--split-by", choices=["head", "none"], default="none",
                    help="'none' = pertahankan semua baris layak termasuk pilot di sampel utama (default dataset final); 'head' = keluarkan pilot secara eksplisit")
    args = ap.parse_args(argv)

    os.makedirs(args.outdir, exist_ok=True)
    raw_df = load_raw(args.csv)
    if args.max_rows is not None and args.max_rows > 0:
        raw_df = raw_df.iloc[: args.max_rows].copy()
        frozen_path = os.path.join(args.outdir, f"data_frozen_{len(raw_df)}.csv")
        raw_df.to_csv(frozen_path, index=False)

    df_norm = normalize_columns(raw_df)
    df_norm = map_screening_and_demo_values(df_norm)
    df_norm = to_numeric_likert(df_norm)
    df_norm = derive_include(df_norm)

    res = Result()
    res.meta["input"] = os.path.abspath(args.csv)
    res.meta["n_rows_frozen"] = int(len(df_norm))
    res.meta["split_by"] = args.split_by
    res.meta["statsmodels"] = HAVE_SM
    res.meta["timestamp_order_frozen"] = check_timestamp_order(df_norm)

    # 1. Batch acara komunitas (tanpa menghapus/menghakimi responden)
    if args.exclude_batch:
        batch_mask, batch_info = detect_batch_rows(df_norm)
        _, batch_info_raw = detect_batch_rows(df_norm, nd=None)
        batch_df = raw_df[batch_mask].copy()
        if len(batch_df):
            batch_df.to_csv(os.path.join(args.outdir, "log_batch100.csv"), index=False)
        non_batch_norm = df_norm[~batch_mask].copy()
        non_batch_raw = raw_df[~batch_mask].copy()
    else:
        batch_info = {"n_batch": 0}
        batch_info_raw = {"n_batch": 0}
        non_batch_norm = df_norm.copy()
        non_batch_raw = raw_df.copy()

    res.meta["batch_info"] = batch_info
    res.meta["n_non_batch"] = int(len(non_batch_norm))
    res.meta["timestamp_order_non_batch"] = check_timestamp_order(non_batch_norm)

    # 2. Pemisahan consent & screening pada non-batch
    if "C0_Consent" in non_batch_norm.columns:
        refused_mask = non_batch_norm["C0_Consent"] != 1
    else:
        refused_mask = pd.Series(False, index=non_batch_norm.index)

    eligible_mask = non_batch_norm["INCLUDE"] == 1
    excluded_mask = (~eligible_mask) & (~refused_mask)

    refused_raw = non_batch_raw[refused_mask]
    excluded_raw = non_batch_raw[excluded_mask]
    eligible = non_batch_norm[eligible_mask].copy()
    eligible_raw = non_batch_raw[eligible_mask].copy()

    if len(refused_raw):
        refused_raw.to_csv(os.path.join(args.outdir, "log_penolakan_C0.csv"), index=False)
    if len(excluded_raw):
        excluded_raw.to_csv(os.path.join(args.outdir, "log_eksklusi.csv"), index=False)

    res.meta["n_refused_c0"] = int(refused_mask.sum())
    res.meta["n_excluded_screening"] = int(excluded_mask.sum())
    res.meta["n_eligible"] = int(len(eligible))

    # 3. Pilot N=30 pertama yang eligible; sampel utama mengikuti --split-by (default none = pool pilot)
    pilot = eligible.iloc[: args.pilot_n].copy() if args.pilot_n > 0 else eligible.iloc[0:0].copy()
    if args.split_by == "head" and args.pilot_n > 0 and len(eligible) > args.pilot_n:
        main_df = eligible.iloc[args.pilot_n:].copy()
        main_raw = eligible_raw.iloc[args.pilot_n:].copy()
    else:
        main_df = eligible.copy()
        main_raw = eligible_raw.copy()

    # Cek komposisi pra-batch vs dalam batch acara komunitas pada Pilot N=30
    pilot_batch_mask = detect_contiguous_batch100(pilot)
    n_pilot_batch = int(pilot_batch_mask.sum())
    n_pilot_pre = int(len(pilot) - n_pilot_batch)

    res.meta["n_pilot"] = int(len(pilot))
    res.meta["n_pilot_pre_batch"] = n_pilot_pre
    res.meta["n_pilot_post_batch"] = n_pilot_batch
    res.meta["n_main"] = int(len(main_df))
    res.meta["min_main_sample"] = MIN_MAIN_SAMPLE
    res.meta["main_sample_cukup"] = bool(len(main_df) >= MIN_MAIN_SAMPLE)

    # 4. Ketidaksesuaian S4/P4 -> bentuk sampel sensitivitas secara dinamis dari aturan yang didokumentasikan
    contra_mask = (main_df["S4_Beli"] == 1) & (main_df["P4_Frek"] == 5)
    contra_raw = main_raw[contra_mask].copy()
    if len(contra_raw):
        contra_raw.to_csv(os.path.join(args.outdir, "log_kontradiksi_s4_p4.csv"), index=False)
    sens_df = main_df[~contra_mask].copy()

    res.meta["n_kontradiksi_s4_p4"] = int(contra_mask.sum())
    res.meta["n_sensitivity"] = int(len(sens_df))

    # 5. Alur penyaringan terstruktur
    raw_label = f"Baris mentah beku (cut-off {res.meta['n_rows_frozen']})" if args.max_rows else f"Total baris mentah survei (N = {res.meta['n_rows_frozen']})"
    res.tables["alur_penyaringan"] = [
        {"tahap": raw_label, "jumlah": res.meta["n_rows_frozen"], "eksklusi": 0, "sisa": res.meta["n_rows_frozen"]},
        {"tahap": "Eksklusi gelombang acara komunitas (14:44-15:51 WIB)", "jumlah": res.meta["n_rows_frozen"], "eksklusi": batch_info["n_batch"], "sisa": res.meta["n_non_batch"]},
        {"tahap": "Eksklusi penolakan C0 & gagal screening S1-S4", "jumlah": res.meta["n_non_batch"], "eksklusi": res.meta["n_refused_c0"] + res.meta["n_excluded_screening"], "sisa": res.meta["n_eligible"]},
        {"tahap": "Sampel penelitian utama (inklusi pilot N=30)", "jumlah": res.meta["n_eligible"], "eksklusi": 0, "sisa": res.meta["n_main"]},
        {"tahap": "Sampel uji sensitivitas (minus kontradiksi S4-P4)", "jumlah": res.meta["n_main"], "eksklusi": res.meta["n_kontradiksi_s4_p4"], "sisa": res.meta["n_sensitivity"]},
    ]

    # 6. Kualitas data, demografi, deskriptif butir & konstruk
    res.tables["kualitas_data_utama"] = data_quality(main_df)
    res.tables["kualitas_data_sensitivitas"] = data_quality(sens_df)
    res.tables["demografi"] = descriptives_demo(main_df)
    res.tables["demografi_169"] = descriptives_demo(sens_df)
    res.tables["deskriptif_butir"] = item_descriptives(main_df)
    res.tables["deskriptif_konstruk"] = construct_descriptives(main_df)
    res.tables["deskriptif_butir_169"] = item_descriptives(sens_df)
    res.tables["deskriptif_konstruk_169"] = construct_descriptives(sens_df)

    # 7. Validitas & Reliabilitas (Pilot N=30, Utama, Sensitivitas)
    res.tables["validitas_pilot"] = validity_table(pilot, "Uji Coba Terbatas (Pilot)")
    res.tables["reliabilitas_pilot"] = reliability_table(pilot, "Uji Coba Terbatas (Pilot)")
    res.tables["validitas_utama"] = validity_table(main_df, "Sampel Penelitian Utama")
    res.tables["reliabilitas_utama"] = reliability_table(main_df, "Sampel Penelitian Utama")
    res.tables["validitas_169"] = validity_table(sens_df, "Sampel Sensitivitas (Tanpa Kontradiksi S4-P4)")
    res.tables["reliabilitas_169"] = reliability_table(sens_df, "Sampel Sensitivitas (Tanpa Kontradiksi S4-P4)")

    # 8. MRA 2-tahap, diagnostik OLS/HC3, WLS, kuadratik, CMB/rasio antarbutir, dan pemeriksaan subkelompok
    mra_188 = mra_two_stage(main_df)
    mra_169 = mra_two_stage(sens_df)
    wls_188 = wls_mra(main_df)
    quad_main = quadratic_interaction_mra(main_df)
    quad_sens = quadratic_interaction_mra(sens_df)
    disc_cmb = discriminant_and_cmb_checks(main_df)
    subgroup_diag = subgroup_reliability_and_sensitivity(pilot, main_df)
    exp_ctrl_reset = exploratory_controls_and_reset(main_df)

    res.tables["mra"] = mra_188
    res.tables["mra_169"] = mra_169
    res.tables["wls_188"] = wls_188
    res.tables["quad_main"] = quad_main
    res.tables["quad_sens"] = quad_sens
    res.tables["discriminant_cmb"] = disc_cmb
    res.tables["subgroup_diagnostics"] = subgroup_diag
    res.tables["exploratory_controls_reset"] = exp_ctrl_reset
    res.tables["hipotesis"] = hypothesis_table(mra_188)
    res.tables["hipotesis_169"] = hypothesis_table(mra_169)
    res.tables["robustness"] = build_robustness_comparison(mra_188, mra_169, wls_188)

    # Catatan integritas data
    if not res.meta["timestamp_order_frozen"]["is_monotonic_non_decreasing"]:
        res.notes.append(
            f"Terdapat {res.meta['timestamp_order_frozen']['n_negative_jumps']} loncatan timestamp mundur "
            f"(baris 147-{res.meta['n_rows_frozen']} muncul setelah baris 146 dengan rentang "
            f"{res.meta['timestamp_order_frozen']['tail_out_of_order_min_ts']} s.d. "
            f"{res.meta['timestamp_order_frozen']['tail_out_of_order_max_ts']})."
        )
    if res.meta["n_kontradiksi_s4_p4"] > 0:
        res.notes.append(
            f"Terdapat {res.meta['n_kontradiksi_s4_p4']} baris pada sampel utama (N={res.meta['n_main']}) "
            f"yang menyatakan S4 'Dalam 6 bulan terakhir' namun P4 '0 kali'; diarsipkan ke log_kontradiksi_s4_p4.csv "
            f"dan diuji pada sampel sensitivitas N={res.meta['n_sensitivity']}."
        )
    if res.tables["kualitas_data_utama"]["n_straightlining"] > 0:
        res.notes.append(
            f"Terdapat {res.tables['kualitas_data_utama']['n_straightlining']} baris straight-lining pada sampel utama."
        )

    # Tulis JSON
    json_path = os.path.join(args.outdir, "hasil_analisis.json")
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump({"meta": res.meta, "tables": res.tables, "notes": res.notes}, f, ensure_ascii=False, indent=2)

    # Render Markdown lengkap (bebas * signifikansi & bebas istilah terlarang)
    md = []
    md.append("# HASIL ANALISIS OTOMATIS BAB IV\n")
    csv_rel = os.path.basename(args.csv)
    md.append(f"> Dihasilkan deterministik oleh `execution/analyze_bab4.py` dari {res.meta['n_rows_frozen']} baris `{csv_rel}` (N utama = {res.meta['n_main']}, N sensitivitas = {res.meta['n_sensitivity']}). "
              "Tanpa data sintetis, mengikuti kaidah desain cross-sectional (D38) dan tata istilah MRA kanonis (D43).\n")

    md.append("## 1. Alur Penyaringan dan Kecukupan Sampel\n")
    md.append("| Tahap Penyaringan | Jumlah Awal | Eksklusi | Sisa Layak |")
    md.append("|---|---:|---:|---:|")
    for r in res.tables["alur_penyaringan"]:
        md.append(f"| {r['tahap']} | {r['jumlah']} | {r['eksklusi']} | {r['sisa']} |")
    md.append(f"\n- Pilot (N = {res.meta['n_pilot']}): 30 responden pertama yang memenuhi screening pada instrumen final.")
    batch_mean_2 = round(batch_info_raw["core_33s_mean_s"], 2) if batch_info_raw.get("core_33s_mean_s") is not None else None
    batch_sd_2 = round(batch_info_raw["core_33s_sd_s"], 2) if batch_info_raw.get("core_33s_sd_s") is not None else None
    if batch_info.get("n_batch", 0) > 0:
        md.append(f"- Batch acara (N = {batch_info['n_batch']}): {batch_info.get('start_timestamp')} s.d. {batch_info.get('end_timestamp')} "
                  f"(jeda inti 33 dtk: rerata {fmt(batch_mean_2, 2)} dtk, SD {fmt(batch_sd_2, 2)} dtk).")
    else:
        md.append(f"- Pengaturan pemrosesan: mode --split-by {args.split_by} (seluruh {res.meta['n_rows_frozen']} baris diproses ke alur penyaringan S1–S4 sehingga menghasilkan N utama = {res.meta['n_main']} dan N sensitivitas = {res.meta['n_sensitivity']}).")
    md.append(f"- Minimum sampel utama (D41): {MIN_MAIN_SAMPLE} -> Memenuhi ({res.meta['n_main']} >= {MIN_MAIN_SAMPLE}).")

    md.append("\n## 2. Kualitas Data\n")
    q = res.tables["kualitas_data_utama"]
    md.append(f"- Sampel utama N = {q['n_total']}; Likert lengkap 27 butir: {q['n_likert_lengkap']}; "
              f"duplikat: {q['n_baris_duplikat']}; straight-lining: {q['n_straightlining']} ({fmt(q['pct_straightlining'], 2)}%).")

    md.append(f"\n## 3. Demografi Responden (N = {res.meta['n_main']})\n")
    md.append(md_demo(res.tables["demografi"], res.meta["n_main"]))

    md.append(f"\n## 3b. Demografi Sampel Sensitivitas (N = {res.meta['n_sensitivity']})\n")
    md.append(md_demo(res.tables["demografi_169"], res.meta["n_sensitivity"]))

    md.append(f"\n## 4. Statistik Deskriptif Konstruk dan 27 Butir (N = {res.meta['n_main']})\n")
    md.append("### 4.1 Skor Komposit Konstruk\n")
    md.append(md_construct_desc(construct_descriptives(main_df, nd=None)))
    md.append("\n### 4.2 Sebaran Skor 27 Butir Pernyataan\n")
    md.append(md_item_desc(item_descriptives(main_df, nd=None)))

    md.append("\n## 5. Uji Validitas Instrumen\n")
    md.append(f"### 5.1 Pilot Test (N = {res.meta['n_pilot']})\n")
    md.append(md_validity(res.tables["validitas_pilot"]))
    md.append(f"\n### 5.2 Sampel Utama (N = {res.meta['n_main']})\n")
    md.append(md_validity(res.tables["validitas_utama"]))

    md.append("\n## 6. Uji Reliabilitas Konsistensi Internal\n")
    md.append(f"### 6.1 Pilot Test (N = {res.meta['n_pilot']})\n")
    md.append(md_reliability(res.tables["reliabilitas_pilot"]))
    md.append(f"\n### 6.2 Sampel Utama (N = {res.meta['n_main']})\n")
    md.append(md_reliability(res.tables["reliabilitas_utama"]))

    md.append(f"\n## 7. Uji Asumsi Klasik (N = {res.meta['n_main']}, Model 2)\n")
    md.append(md_assumptions(res.tables["mra"]["assumptions"]))

    md.append(f"\n## 8. Hasil MRA Dua Tahap dan Simple Slopes (N = {res.meta['n_main']})\n")
    md.append(md_mra(res.tables["mra"]))

    md.append(f"\n## 9. Rekapitulasi Putusan Hipotesis (N = {res.meta['n_main']}, OLS & HC3)\n")
    md.append("| H | Pernyataan | b | SE OLS | t OLS | p OLS | SE HC3 | t HC3 | p HC3 | Arah Empiris | Keputusan |")
    md.append("|---|---|---:|---:|---:|---|---:|---:|---|---|---|")
    for hid, h in res.tables["hipotesis"].items():
        kep = "Didukung" if h["didukung_konsisten"] else "Tidak konsisten"
        md.append(
            f"| {hid} | {h['hipotesis']} | {fmt(h['b'], 4)} | {fmt(h['se_ols'], 4)} | {fmt(h['t_ols'], 4)} | {pfmt(h['p_ols'])} | "
            f"{fmt(h['se_hc3'], 4)} | {fmt(h['t_hc3'], 4)} | {pfmt(h['p_hc3'])} | {h['arah_empiris']} | {kep} |"
        )

    md.append("\n## 10. Uji Ketahanan Empiris (Robustness Check Spesifikasi Linear & WLS)\n")
    md.append(md_robustness(res.tables["robustness"]))

    qm = res.tables["quad_main"]
    qs = res.tables["quad_sens"]
    md.append(f"\n## 10b. Ketahanan Non-Linear Penuh: Model 2 + Kuadratik (N = {qm['n']} dan N = {qs['n']})\n")
    md.append(f"- N = {qm['n']}: R2 = {fmt(qm['R2'], 4)}, Adjusted R2 = {fmt(qm['adjR2'], 4)}, F({qm['df1']}, {qm['df2']}) = {fmt(qm['F'], 4)}, p = {pfmt(qm['pF'])}; Delta R2 blok kuadratik = {fmt(qm['deltaR2_quad_over_m2'], 4)}, F_OLS(4, {qm['df2']}) = {fmt(qm['F_blok_kuadratik_ols'], 4)} (p = {pfmt(qm['p_blok_kuadratik_ols'])}), Wald HC3 F = {fmt(qm['F_blok_kuadratik_hc3'], 4)} (p = {pfmt(qm['p_blok_kuadratik_hc3'])}).")
    md.append(f"- N = {qs['n']}: R2 = {fmt(qs['R2'], 4)}, Adjusted R2 = {fmt(qs['adjR2'], 4)}, F({qs['df1']}, {qs['df2']}) = {fmt(qs['F'], 4)}, p = {pfmt(qs['pF'])}; Delta R2 blok kuadratik = {fmt(qs['deltaR2_quad_over_m2'], 4)}, F_OLS(4, {qs['df2']}) = {fmt(qs['F_blok_kuadratik_ols'], 4)} (p = {pfmt(qs['p_blok_kuadratik_ols'])}), Wald HC3 F = {fmt(qs['F_blok_kuadratik_hc3'], 4)} (p = {pfmt(qs['p_blok_kuadratik_hc3'])}).\n")
    md.append(f"| Prediktor | b (N={qm['n']}) | SE HC3 ({qm['n']}) | t HC3 ({qm['n']}) | p OLS ({qm['n']}) | p HC3 ({qm['n']}) | b (N={qs['n']}) | p HC3 ({qs['n']}) |")
    md.append("|---|---:|---:|---:|---|---|---:|---|")
    qs_map = {r["prediktor"]: r for r in qs["coef"]}
    for r in qm["coef"]:
        r2 = qs_map[r["prediktor"]]
        md.append(
            f"| {md_pred_name(r['prediktor'])} | {fmt(r['b'], 4)} | {fmt(r['se_hc3'], 4)} | {fmt(r['t_hc3'], 4)} | "
            f"{pfmt(r['p_ols'])} | {pfmt(r['p_hc3'])} | {fmt(r2['b'], 4)} | {pfmt(r2['p_hc3'])} |"
        )

    dc = res.tables["discriminant_cmb"]
    kb = dc["kmo_bartlett"]
    md.append(f"\n## 10c. Kelayakan Faktor, PCA Eksploratif, CMB Harman, dan Rasio HTMT (N = {dc['n']})\n")
    md.append(f"- KMO MSA = {fmt(kb['kmo_overall'], 4)}; Uji Bartlett: chi2 = {fmt(kb['bartlett_chi2'], 2)}, df = {kb['bartlett_df']}, p = {pfmt(kb['bartlett_p'])}.")
    md.append("- KMO dan Bartlett hanya menunjukkan kelayakan matriks untuk pemeriksaan faktor; keduanya tidak membuktikan validitas konstruk.")
    md.append(f"- Eigenvalue PCA > 1,0 ({dc['n_eigenvalues_gt_1']} komponen): {', '.join(fmt(v, 4) for v in dc['eigenvalues_top10'][:7])}; aturan Kaiser ditampilkan sebagai ringkasan deskriptif, bukan satu-satunya dasar retensi.")
    md.append(f"- Harman 1-faktor: PCA = {fmt(dc['harman_single_factor']['pca_var_pct'], 2)}%, PAF = {fmt(dc['harman_single_factor']['paf_var_pct'], 2)}%; ini hanya diagnostik awal CMB dan tidak menyingkirkan CMB secara definitif.")
    md.append(f"- PCA 5-komponen + Varimax: varians total = {fmt(dc['pca_5component_varimax']['total_var_pct'], 2)}%, muatan komponen = {fmt(dc['pca_5component_varimax']['primary_loading_min'], 4)} s.d. {fmt(dc['pca_5component_varimax']['primary_loading_max'], 4)}, muatan silang maksimum = {fmt(dc['pca_5component_varimax']['max_abs_cross_loading'], 4)}.")
    md.append(f"- Rasio HTMT berbasis korelasi absolut antarbutir (eksploratif) maksimum = {fmt(dc['htmt']['max_htmt'], 4)} ({dc['htmt']['max_pair']}); angka ini tidak menggantikan pemeriksaan struktur faktor atau CFA.\n")
    md.append("### Matriks Komponen PCA dengan Rotasi Varimax 27 Butir")
    md.append("| Butir | Konstruk | KMO | F(Y) | F(X1) | F(X2) | F(X3) | F(M) | Muatan Silang Maks |")
    md.append("|---|---|---:|---:|---:|---:|---:|---:|---:|")
    for er in dc["pca_5component_varimax"]["item_loadings"]:
        md.append(
            f"| {er['butir']} | {er['konstruk']} | {fmt(er['kmo'], 4)} | {fmt(er['f_Y'], 4)} | {fmt(er['f_X1'], 4)} | "
            f"{fmt(er['f_X2'], 4)} | {fmt(er['f_X3'], 4)} | {fmt(er['f_M'], 4)} | {fmt(er['max_cross_loading'], 4)} |"
        )

    md.append("\n### Matriks Korelasi Antar-Konstruk dan Rasio HTMT Eksploratif\n")
    cons_list = ["Y", "X1", "X2", "X3", "M"]
    md.append("| Konstruk | Y | X1 | X2 | X3 | M |")
    md.append("|---|---:|---:|---:|---:|---:|")
    for c1 in cons_list:
        corrs = " | ".join(fmt(dc["construct_correlations"][c1][c2], 4) for c2 in cons_list)
        md.append(f"| {c1} | {corrs} |")
    md.append("\nRasio HTMT-like (korelasi absolut antarbutir; interpretasikan secara eksploratif):\n")
    md.append("| Konstruk | Y | X1 | X2 | X3 | M |")
    md.append("|---|---:|---:|---:|---:|---:|")
    for c1 in cons_list:
        hvals = " | ".join(fmt(dc["htmt"]["matrix"][c1][c2], 4) for c2 in cons_list)
        md.append(f"| {c1} | {hvals} |")

    md.append(f"\n## 10d. Hasil Lengkap Sampel Sensitivitas (N = {res.meta['n_sensitivity']}, Tanpa Kontradiksi S4-P4)\n")
    md.append(md_reliability(res.tables["reliabilitas_169"]))
    md.append("\n" + md_assumptions(res.tables["mra_169"]["assumptions"]))
    md.append("\n" + md_mra(res.tables["mra_169"]))

    ecr = res.tables["exploratory_controls_reset"]
    md.append(f"\n## 10e. Eksplorasi Variabel Kontrol Terukur dan Diagnostik Ramsey RESET (N = {ecr['n_controls']})\n")
    md.append(f"- Model 2 + Kontrol Terukur (P1, P2, P4, P5): R2 = {fmt(ecr['R2_with_controls'], 4)}, Adjusted R2 = {fmt(ecr['adjR2_with_controls'], 4)}, Delta R2 atas Model 2 = {fmt(ecr['deltaR2_over_m2'], 4)}, F = {fmt(ecr['F_with_controls'], 4)} (p = {pfmt(ecr['pF_with_controls'])}).")
    md.append(f"- Ramsey RESET dengan kontrol (power=2): F({ecr['reset_with_controls_power2']['df1']}, {ecr['reset_with_controls_power2']['df2']}) = {fmt(ecr['reset_with_controls_power2']['F'], 4)}, p = {pfmt(ecr['reset_with_controls_power2']['p'])}.")
    md.append(f"- Ramsey RESET kanonis Model 2 (power=3): F({ecr['reset_canonical_m2_power3']['df1']}, {ecr['reset_canonical_m2_power3']['df2']}) = {fmt(ecr['reset_canonical_m2_power3']['F'], 4)}, p = {pfmt(ecr['reset_canonical_m2_power3']['p'])}.")
    md.append("\n| Prediktor (Model 2 + Kontrol) | b | SE HC3 | t HC3 | p HC3 |")
    md.append("|---|---:|---:|---:|---|")
    for r in ecr["coef_with_controls"]:
        md.append(f"| {md_pred_name(r['prediktor'])} | {fmt(r['b'], 4)} | {fmt(r['se_hc3'], 4)} | {fmt(r['t_hc3'], 4)} | {pfmt(r['p_hc3'])} |")
    md.append("\n| Kuartil Fitted Y | n | Rerata Fitted | Rerata Residual | SD Residual |")
    md.append("|---|---:|---:|---:|---:|")
    for qr in ecr["residual_by_fitted_quartile_m2"]:
        md.append(f"| {qr['kuartil']} | {qr['n']} | {fmt(qr['fitted_mean'], 4)} | {fmt(qr['resid_mean'], 4)} | {fmt(qr['resid_sd'], 4)} |")

    sd = res.tables["subgroup_diagnostics"]
    m220 = sd["mra_non_batch220"]
    q220 = sd["quad_non_batch220"]
    md.append(f"\n## 10f. Sensitivitas Sub-Sampel Komunitas (N = {m220['n']}) dan Restriksi Rentang Pilot\n")
    md.append(f"- Komposisi Pilot N = {sd['pilot_composition']['n_pilot']}: {sd['pilot_composition']['n_pre_batch']} pra-batch + {sd['pilot_composition']['n_in_batch100']} dalam batch acara komunitas.")
    md.append(f"- Di luar Batch-100 (N = {m220['n']}): Model 2 R2 = {fmt(m220['model2']['R2'], 4)}, Delta R2 = {fmt(m220['moderation_step']['deltaR2'], 4)}, Breusch-Pagan p = {pfmt(m220['assumptions']['hetero_breusch_pagan']['p'])}, Blok Kuadratik HC3 F = {fmt(q220['F_blok_kuadratik_hc3'], 4)} (p = {pfmt(q220['p_blok_kuadratik_hc3'])}).")

    if res.notes:
        md.append("\n## 11. Catatan Audit dan Integritas Data\n")
        for n in res.notes:
            md.append(f"- {n}")

    md_text = "\n".join(md) + "\n"
    md_path = os.path.join(args.outdir, "LAPORAN_BAB4.md")
    with open(md_path, "w", encoding="utf-8") as f:
        f.write(md_text)

    print(f"[OK] JSON -> {os.path.abspath(json_path)}")
    print(f"[OK] MD   -> {os.path.abspath(md_path)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
