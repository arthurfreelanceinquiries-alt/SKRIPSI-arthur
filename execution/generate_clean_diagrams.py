#!/usr/bin/env python3
"""
generate_clean_diagrams.py
Deterministic HTML/SVG + Headless Brave PNG generator for thesis diagrams & Bab 1 figures.
Eliminates matplotlib dependency and guarantees crisp serif typography, clean Indonesian
decimal formatting, zero overlapping text, and strict D44/D45/F005/F006 compliance.
"""

from __future__ import annotations
import math
import os
import subprocess
import tempfile
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
IMG_DIR = ROOT / "01_Naskah_Utama" / "images"
IMG_DIR.mkdir(parents=True, exist_ok=True)
BRAVE = "/usr/bin/brave-browser"

FONT_STACK = "'Times New Roman', 'Liberation Serif', 'Nimbus Roman', Georgia, serif"


def render_svg_html_to_png(html_body: str, width: int, height: int, out_path: Path, scale: int = 2) -> None:
    html = f"""<!DOCTYPE html>
<html lang="id">
<head>
<meta charset="utf-8">
<style>
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  html, body {{
    width: {width}px;
    height: {height}px;
    overflow: hidden;
    background: #FFFFFF;
    font-family: {FONT_STACK};
  }}
</style>
</head>
<body>
{html_body}
</body>
</html>"""
    with tempfile.TemporaryDirectory() as td:
        td_path = Path(td)
        html_file = td_path / "render.html"
        raw_png = td_path / "raw.png"
        html_file.write_text(html, encoding="utf-8")
        cmd = [
            BRAVE,
            "--headless=new",
            "--disable-gpu",
            "--no-sandbox",
            "--hide-scrollbars",
            "--allow-file-access-from-files",
            f"--window-size={width},{height}",
            f"--force-device-scale-factor={scale}",
            f"--screenshot={raw_png}",
            html_file.as_uri(),
        ]
        subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        im = Image.open(raw_png).convert("RGB")
        # Crop strictly to expected scaled canvas if headless padded anything
        target_w, target_h = width * scale, height * scale
        if im.size != (target_w, target_h):
            im = im.crop((0, 0, min(target_w, im.width), min(target_h, im.height)))
        im.save(out_path, format="PNG", dpi=(300, 300))
    print(f"[OK] Rendered {out_path.name} -> {Image.open(out_path).size}")


def build_gambar_rerangka() -> None:
    """Gambar 2.1: Model Rerangka Konseptual Penelitian (F005 / D45 netral)."""
    W, H = 1100, 620
    # Coordinates
    x_left = 40
    bw_x, bh_x = 270, 86
    x1_y, x2_y, x3_y = 215, 345, 475

    # Y box
    yx, yy, yw, yh = 810, 345, 250, 92
    # M box
    mx, my, mw, mh = 435, 32, 260, 86

    # Anchor points
    x1_right = (x_left + bw_x, x1_y + bh_x / 2)
    x2_right = (x_left + bw_x, x2_y + bh_x / 2)
    x3_right = (x_left + bw_x, x3_y + bh_x / 2)
    y_left = (yx, yy + yh / 2)

    def lerp(a, b, t):
        return (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)

    # Intersection nodes on solid lines
    p1 = lerp(x1_right, y_left, 0.34)
    p2 = lerp(x2_right, y_left, 0.52)
    p3 = lerp(x3_right, y_left, 0.70)

    # White halo crossings where dashed arrows cross solid lines above
    halo_h1_for_p2 = lerp(x1_right, y_left, 0.49)
    # Exact segment intersections between M_anchors -> p2/p3 and solid lines
    def seg_intersect(A, B, C, D):
        x1, y1 = A; x2, y2 = B; x3, y3 = C; x4, y4 = D
        den = (x1 - x2) * (y3 - y4) - (y1 - y2) * (x3 - x4)
        if abs(den) < 1e-6:
            return None
        px = ((x1 * y2 - y1 * x2) * (x3 - x4) - (x1 - x2) * (x3 * y4 - y3 * x4)) / den
        py = ((x1 * y2 - y1 * x2) * (y3 - y4) - (y1 - y2) * (x3 * y4 - y3 * x4)) / den
        return (px, py)

    m_p1 = (mx + mw * 0.25, my + mh)
    m_p2 = (mx + mw * 0.50, my + mh)
    m_p3 = (mx + mw * 0.75, my + mh)

    crossings = [
        seg_intersect(m_p2, p2, x1_right, y_left),
        seg_intersect(m_p3, p3, x1_right, y_left),
        seg_intersect(m_p3, p3, x2_right, y_left),
    ]
    halos_svg = "\n".join(
        f'<circle cx="{c[0]:.1f}" cy="{c[1]:.1f}" r="9" fill="#FFFFFF"/>'
        for c in crossings if c is not None
    )

    # Label positions for H1, H2, H3
    h1_lbl = lerp(x1_right, y_left, 0.16)
    h2_lbl = lerp(x2_right, y_left, 0.16)
    h3_lbl = lerp(x3_right, y_left, 0.16)
    ang1 = math.degrees(math.atan2(y_left[1] - x1_right[1], y_left[0] - x1_right[0]))
    ang3 = math.degrees(math.atan2(y_left[1] - x3_right[1], y_left[0] - x3_right[0]))

    h4_lbl = lerp(m_p1, p1, 0.52)
    h5_lbl = lerp(m_p2, p2, 0.58)
    h6_lbl = lerp(m_p3, p3, 0.56)

    svg = f"""
<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
  <defs>
    <marker id="arrowSolid" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse">
      <path d="M 0 1.2 L 10 5 L 0 8.8 z" fill="#000000"/>
    </marker>
    <marker id="arrowDash" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M 0 1.5 L 10 5 L 0 8.5 z" fill="#000000"/>
    </marker>
  </defs>
  <rect width="{W}" height="{H}" fill="#FFFFFF"/>

  <!-- Solid Main Effect Arrows (drawn to slight inset before Y box left edge) -->
  <line x1="{x1_right[0]}" y1="{x1_right[1]}" x2="{y_left[0]-3}" y2="{y_left[1]-10}" stroke="#000000" stroke-width="2.4" marker-end="url(#arrowSolid)"/>
  <line x1="{x2_right[0]}" y1="{x2_right[1]}" x2="{y_left[0]-3}" y2="{y_left[1]}" stroke="#000000" stroke-width="2.4" marker-end="url(#arrowSolid)"/>
  <line x1="{x3_right[0]}" y1="{x3_right[1]}" x2="{y_left[0]-3}" y2="{y_left[1]+10}" stroke="#000000" stroke-width="2.4" marker-end="url(#arrowSolid)"/>

  <!-- White Halo Bridges -->
  {halos_svg}

  <!-- Dashed Moderation Arrows (D45 neutral H4, H5, H6 without minus sign) -->
  <line x1="{m_p1[0]:.1f}" y1="{m_p1[1]:.1f}" x2="{p1[0]:.1f}" y2="{p1[1]:.1f}" stroke="#000000" stroke-width="2.0" stroke-dasharray="8,6" marker-end="url(#arrowDash)"/>
  <line x1="{m_p2[0]:.1f}" y1="{m_p2[1]:.1f}" x2="{p2[0]:.1f}" y2="{p2[1]:.1f}" stroke="#000000" stroke-width="2.0" stroke-dasharray="8,6" marker-end="url(#arrowDash)"/>
  <line x1="{m_p3[0]:.1f}" y1="{m_p3[1]:.1f}" x2="{p3[0]:.1f}" y2="{p3[1]:.1f}" stroke="#000000" stroke-width="2.0" stroke-dasharray="8,6" marker-end="url(#arrowDash)"/>

  <!-- Intersection Dots -->
  <circle cx="{p1[0]:.1f}" cy="{p1[1]:.1f}" r="4.5" fill="#000000"/>
  <circle cx="{p2[0]:.1f}" cy="{p2[1]:.1f}" r="4.5" fill="#000000"/>
  <circle cx="{p3[0]:.1f}" cy="{p3[1]:.1f}" r="4.5" fill="#000000"/>

  <!-- Direct Labels -->
  <g transform="translate({h1_lbl[0]:.1f}, {h1_lbl[1]-14:.1f}) rotate({ang1:.2f})">
    <text x="0" y="0" text-anchor="middle" font-size="18" font-weight="bold" fill="#000000">H1 (+)</text>
  </g>
  <text x="{h2_lbl[0]:.1f}" y="{h2_lbl[1]-12:.1f}" text-anchor="middle" font-size="18" font-weight="bold" fill="#000000">H2 (+)</text>
  <g transform="translate({h3_lbl[0]:.1f}, {h3_lbl[1]+22:.1f}) rotate({ang3:.2f})">
    <text x="0" y="0" text-anchor="middle" font-size="18" font-weight="bold" fill="#000000">H3 (+)</text>
  </g>

  <!-- Moderation Labels (White Pill Background for Zero Collision) -->
  <rect x="{h4_lbl[0]-36:.1f}" y="{h4_lbl[1]-13:.1f}" width="40" height="24" rx="4" fill="#FFFFFF"/>
  <text x="{h4_lbl[0]-16:.1f}" y="{h4_lbl[1]+5:.1f}" text-anchor="middle" font-size="18" font-weight="bold" fill="#000000">H4</text>

  <rect x="{h5_lbl[0]-42:.1f}" y="{h5_lbl[1]-13:.1f}" width="40" height="24" rx="4" fill="#FFFFFF"/>
  <text x="{h5_lbl[0]-22:.1f}" y="{h5_lbl[1]+5:.1f}" text-anchor="middle" font-size="18" font-weight="bold" fill="#000000">H5</text>

  <rect x="{h6_lbl[0]+6:.1f}" y="{h6_lbl[1]-13:.1f}" width="40" height="24" rx="4" fill="#FFFFFF"/>
  <text x="{h6_lbl[0]+26:.1f}" y="{h6_lbl[1]+5:.1f}" text-anchor="middle" font-size="18" font-weight="bold" fill="#000000">H6</text>

  <!-- Variable Boxes -->
  <g stroke="#000000" stroke-width="2.2">
    <rect x="{x_left}" y="{x1_y}" width="{bw_x}" height="{bh_x}" rx="6" fill="#FFFFFF"/>
    <rect x="{x_left}" y="{x2_y}" width="{bw_x}" height="{bh_x}" rx="6" fill="#FFFFFF"/>
    <rect x="{x_left}" y="{x3_y}" width="{bw_x}" height="{bh_x}" rx="6" fill="#FFFFFF"/>
    <rect x="{yx}" y="{yy}" width="{yw}" height="{yh}" rx="6" fill="#FFFFFF"/>
    <rect x="{mx}" y="{my}" width="{mw}" height="{mh}" rx="8" fill="#F1F5F9"/>
  </g>

  <!-- Variable Labels -->
  <text x="{x_left + bw_x/2}" y="{x1_y + 38}" text-anchor="middle" font-size="21" font-style="italic" font-weight="bold" fill="#000000">Hedonic Motivation</text>
  <text x="{x_left + bw_x/2}" y="{x1_y + 66}" text-anchor="middle" font-size="20" fill="#000000">(X<tspan dy="4" font-size="15">1</tspan><tspan dy="-4">)</tspan></text>

  <text x="{x_left + bw_x/2}" y="{x2_y + 38}" text-anchor="middle" font-size="21" font-style="italic" font-weight="bold" fill="#000000">Desire for Completeness</text>
  <text x="{x_left + bw_x/2}" y="{x2_y + 66}" text-anchor="middle" font-size="20" fill="#000000">(X<tspan dy="4" font-size="15">2</tspan><tspan dy="-4">)</tspan></text>

  <text x="{x_left + bw_x/2}" y="{x3_y + 38}" text-anchor="middle" font-size="21" font-style="italic" font-weight="bold" fill="#000000">Speculative Motive</text>
  <text x="{x_left + bw_x/2}" y="{x3_y + 66}" text-anchor="middle" font-size="20" fill="#000000">(X<tspan dy="4" font-size="15">3</tspan><tspan dy="-4">)</tspan></text>

  <text x="{yx + yw/2}" y="{yy + 40}" text-anchor="middle" font-size="21" font-style="italic" font-weight="bold" fill="#000000">Impulsive Buying</text>
  <text x="{yx + yw/2}" y="{yy + 69}" text-anchor="middle" font-size="20" fill="#000000">(Y)</text>

  <text x="{mx + mw/2}" y="{my + 38}" text-anchor="middle" font-size="21" font-style="italic" font-weight="bold" fill="#000000">Self-Control</text>
  <text x="{mx + mw/2}" y="{my + 66}" text-anchor="middle" font-size="20" fill="#000000">(M)</text>
</svg>
"""
    render_svg_html_to_png(svg, W, H, IMG_DIR / "gambar_rerangka_penelitian.png", scale=2)


def build_diagram_alur() -> None:
    """Gambar 3.1: Diagram Alur Pelaksanaan Penelitian (F006, bebas D41/D43 stale text)."""
    W, H = 1140, 1020
    html = f"""
<div style="width:{W}px; height:{H}px; position:relative; background:#FFFFFF; font-family:{FONT_STACK}; color:#000000;">
  <svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" style="position:absolute; inset:0;">
    <defs>
      <marker id="arr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto">
        <path d="M 0 1.2 L 10 5 L 0 8.8 z" fill="#000000"/>
      </marker>
    </defs>

    <!-- Left Column Boxes (Steps 1..5): x=70..520 (width 450, center 295) -->
    <!-- Vertical Arrows Left -->
    <line x1="295" y1="158" x2="295" y2="205" stroke="#000000" stroke-width="2.2" marker-end="url(#arr)"/>
    <line x1="295" y1="335" x2="295" y2="382" stroke="#000000" stroke-width="2.2" marker-end="url(#arr)"/>
    <line x1="295" y1="512" x2="295" y2="559" stroke="#000000" stroke-width="2.2" marker-end="url(#arr)"/>
    <line x1="295" y1="689" x2="295" y2="736" stroke="#000000" stroke-width="2.2" marker-end="url(#arr)"/>

    <!-- Step 5 -> Decision Diamond -->
    <line x1="520" y1="810" x2="665" y2="810" stroke="#000000" stroke-width="2.2" marker-end="url(#arr)"/>

    <!-- Decision Diamond (center 825, 810; width 320, height 136) -->
    <polygon points="825,742 985,810 825,878 665,810" fill="#FEF9C3" stroke="#000000" stroke-width="2.2"/>

    <!-- Branch Tidak: bottom of diamond -> down -> far left -> up to Step 4 left side -->
    <polyline points="825,878 825,952 26,952 26,624 68,624" fill="none" stroke="#000000" stroke-width="2.2" marker-end="url(#arr)"/>
    <rect x="280" y="936" width="290" height="28" fill="#FFFFFF"/>
    <text x="425" y="957" text-anchor="middle" font-size="18" font-weight="bold" fill="#000000">Tidak (Revisi Butir Kuesioner)</text>

    <!-- Branch Ya: top of diamond -> Step 6 -->
    <line x1="825" y1="742" x2="825" y2="691" stroke="#000000" stroke-width="2.2" marker-end="url(#arr)"/>
    <text x="840" y="716" text-anchor="start" font-size="16" font-weight="bold" fill="#000000">Ya (r<tspan dy="3" font-size="12">hitung</tspan><tspan dy="-3"> &gt; r</tspan><tspan dy="3" font-size="12">tabel</tspan><tspan dy="-3">;</tspan></text>
    <text x="868" y="737" text-anchor="start" font-size="16" font-weight="bold" fill="#000000">Cronbach's Alpha &#8805; 0,70)</text>

    <!-- Vertical Arrows Right (6->7->8) -->
    <line x1="825" y1="538" x2="825" y2="480" stroke="#000000" stroke-width="2.2" marker-end="url(#arr)"/>
    <line x1="825" y1="268" x2="825" y2="210" stroke="#000000" stroke-width="2.2" marker-end="url(#arr)"/>
  </svg>

  <!-- HTML Text Boxes for crisp wrapping -->
  <style>
    .box {{
      position:absolute; left:70px; width:450px; height:128px;
      border:2.2px solid #000000; border-radius:4px; background:#FFFFFF;
      display:flex; flex-direction:column; justify-content:center; align-items:center;
      text-align:center; padding:10px 16px; font-size:16.5px; line-height:1.36;
    }}
    .rbox {{
      position:absolute; left:595px; width:460px;
      border:2.2px solid #000000; border-radius:4px; background:#FFFFFF;
      display:flex; flex-direction:column; justify-content:center; align-items:center;
      text-align:center; padding:10px 16px; font-size:16.5px; line-height:1.36;
    }}
    .t {{ font-weight:bold; margin-bottom:4px; font-size:17.5px; }}
  </style>

  <div class="box" style="top:30px;">
    <div class="t">1. Identifikasi Fenomena &amp; Masalah</div>
    <div>Kajian fenomena <i>gacha booster pack</i>, antrean rilis ritel resmi, disparitas harga sekunder, dan sertifikasi kartu (<i>grading</i> PSA).</div>
  </div>
  <div class="box" style="top:207px;">
    <div class="t">2. Studi Kepustakaan &amp; Pemetaan Teori</div>
    <div>Kajian <i>Behavioral Finance</i>, Teori S-O-R (Mehrabian &amp; Russell, 1974), <i>Goal Adoption &amp; Pseudo-Set Framing</i>, &amp; <i>Self-Control</i>.</div>
  </div>
  <div class="box" style="top:384px;">
    <div class="t">3. Perumusan Model &amp; Hipotesis</div>
    <div>Pengembangan rerangka konseptual (H1&#8211;H3 jalur langsung; H4&#8211;H6 moderasi <i>Self-Control</i> diuji dua sisi).</div>
  </div>
  <div class="box" style="top:561px;">
    <div class="t">4. Perancangan Instrumen Kuesioner</div>
    <div>Operasionalisasi variabel <i>Y, X<sub>1</sub>, X<sub>2</sub>, X<sub>3</sub>, M</i> berbasis skala Likert 5 poin (38 butir kuesioner).</div>
  </div>
  <div class="box" style="top:746px;">
    <div class="t">5. Uji Coba Instrumen (<i>Pilot Test</i>)</div>
    <div>Uji awal reliabilitas &amp; validitas instrumen terhadap <i>N</i> = 30 responden kolektor Pok&#233;mon TCG.</div>
  </div>

  <!-- Diamond label -->
  <div style="position:absolute; left:685px; top:772px; width:280px; height:76px; display:flex; align-items:center; justify-content:center; text-align:center; font-size:17px; font-weight:bold; line-height:1.25;">
    Uji Validitas &amp;<br>Reliabilitas Memenuhi?
  </div>

  <div class="rbox" style="top:538px; height:150px;">
    <div class="t">6. Pengumpulan Data Survei Utama</div>
    <div>Penyebaran Google Forms secara daring &amp; fasilitasi tautan QR langsung di lokasi komunitas (target minimal 111 responden; realisasi <i>N</i> = 333 termasuk <i>pilot</i> <i>N</i> = 30).</div>
  </div>

  <div class="rbox" style="top:268px; height:210px;">
    <div class="t">7. Analisis Data Statistik (<i>Python statsmodels</i>)</div>
    <div>Uji Asumsi Klasik (Shapiro-Wilk, KS, VIF, Glejser, Breusch-Pagan, RESET/Kuadratik), Regresi MRA 2 Tahap, Uji Kelayakan Model (Uji F), &Delta;R<sup>2</sup>, Uji t H1&#8211;H6, <i>Simple Slopes</i>, HC3, &amp; WLS.</div>
  </div>

  <div class="rbox" style="top:30px; height:178px; background:#EFF6FF; border-radius:8px;">
    <div class="t">8. Pembahasan &amp; Penarikan Kesimpulan</div>
    <div>Interpretasi temuan asosiatif, sensitivitas model (<i>N</i> = 303) serta uji bentuk fungsional kuadratik, implikasi keuangan perilaku, keterbatasan, dan saran.</div>
  </div>
</div>
"""
    render_svg_html_to_png(html, W, H, IMG_DIR / "diagram_alur_penelitian.png", scale=2)


def build_gambar1_1() -> None:
    """Gambar 1.1: Top 10 Media Franchises (Statista 2021) - ID commas & 'dan'."""
    W, H = 1100, 680
    items = [
        ("Pokémon", 100.0, "US$ 100,0 Miliar (No. 1)", True),
        ("Hello Kitty", 84.5, "US$ 84,5 Miliar (Sanrio)", False),
        ("Winnie the Pooh", 75.0, "US$ 75,0 Miliar (Disney)", False),
        ("Mickey Mouse & Friends", 70.0, "US$ 70,0 Miliar (Disney)", False),
        ("Star Wars", 68.7, "US$ 68,7 Miliar (Lucasfilm / Disney)", False),
        ("Disney Princess", 45.4, "US$ 45,4 Miliar (Disney)", False),
        ("Anpanman", 44.9, "US$ 44,9 Miliar (Froebel-kan)", False),
        ("Marvel Cinematic U.", 35.3, "US$ 35,3 Miliar (Disney / Marvel)", False),
        ("Super Mario", 34.6, "US$ 34,6 Miliar (Nintendo)", False),
        ("Harry Potter", 32.2, "US$ 32,2 Miliar (Warner Bros.)", False),
    ]
    left, right, top, bottom = 250, 1060, 26, 565
    plot_w = right - left
    plot_h = bottom - top
    max_x = 142.0
    row_h = plot_h / len(items)

    grid_svg = []
    for tick in (0, 20, 40, 60, 80, 100, 120):
        x = left + (tick / max_x) * plot_w
        grid_svg.append(f'<line x1="{x:.1f}" y1="{top}" x2="{x:.1f}" y2="{bottom}" stroke="#E2E8F0" stroke-width="1.2" stroke-dasharray="5,4"/>')
        grid_svg.append(f'<text x="{x:.1f}" y="{bottom+24}" text-anchor="middle" font-size="16" fill="#334155">{tick}</text>')

    bars_svg = []
    for idx, (name, val, lbl, hi) in enumerate(items):
        cy = top + (idx + 0.5) * row_h
        bh = row_h * 0.64
        bw = (val / max_x) * plot_w
        fill = "#1A365D" if hi else "#4A5568"
        stroke = "#D69E2E" if hi else "#4A5568"
        sw = 2.6 if hi else 1.0
        bars_svg.append(f'<rect x="{left}" y="{cy - bh/2:.1f}" width="{bw:.1f}" height="{bh:.1f}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')
        fw = "bold" if hi else "normal"
        nc = "#1A365D" if hi else "#111827"
        bars_svg.append(f'<text x="{left-14}" y="{cy+6:.1f}" text-anchor="end" font-size="17" font-weight="{fw}" fill="{nc}">{name}</text>')
        lc = "#1A365D" if hi else "#1F2937"
        bars_svg.append(f'<text x="{left + bw + 12:.1f}" y="{cy+6:.1f}" text-anchor="start" font-size="{17 if hi else 16}" font-weight="{fw}" fill="{lc}">{lbl}</text>')

    svg = f"""
<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
  <rect width="{W}" height="{H}" fill="#FFFFFF"/>
  {''.join(grid_svg)}
  <line x1="{left}" y1="{top}" x2="{left}" y2="{bottom}" stroke="#94A3B8" stroke-width="1.5"/>
  <line x1="{left}" y1="{bottom}" x2="{right}" y2="{bottom}" stroke="#94A3B8" stroke-width="1.5"/>
  {''.join(bars_svg)}
  <text x="{(left+right)/2}" y="{bottom+56}" text-anchor="middle" font-size="17.5" font-weight="bold" fill="#000000">Estimasi Total Penjualan Sepanjang Masa (Miliar Dolar AS / US$ Billion)</text>
  <text x="{right}" y="{H-16}" text-anchor="end" font-size="14.5" font-style="italic" fill="#64748B">*Estimasi mencakup penjualan merchandise, TCG, box office, dan video game.</text>
</svg>
"""
    render_svg_html_to_png(svg, W, H, IMG_DIR / "gambar1_1_media_franchise_ranking.png", scale=2)


def build_gambar1_2() -> None:
    """Gambar 1.2: Pertumbuhan Produksi Kartu Pokemon TCG (2019-2024) - no overlap."""
    W, H = 1200, 700
    data = [
        ("2019", "(Mar)", 28.8, "", "#CBD5E0"),
        ("2020", "(Mar)", 30.4, "+1,6 Miliar", "#CBD5E0"),
        ("2021", "(Mar)", 34.1, "+3,7 Miliar", "#90CDF4"),
        ("2022", "(Mar)", 43.2, "+9,1 Miliar", "#63B3ED"),
        ("2023", "(Mar)", 52.9, "+9,7 Miliar", "#3182CE"),
        ("2024", "(Mar)", 64.8, "+11,9 Miliar", "#1A365D"),
    ]
    left, right, top, bottom = 105, 1140, 35, 585
    plot_w, plot_h = right - left, bottom - top
    max_y = 85.0

    def y_px(v):
        return bottom - (v / max_y) * plot_h

    grid_svg = []
    for tick in range(0, 81, 10):
        yp = y_px(tick)
        grid_svg.append(f'<line x1="{left}" y1="{yp:.1f}" x2="{right}" y2="{yp:.1f}" stroke="#E2E8F0" stroke-width="1.2" stroke-dasharray="5,4"/>')
        grid_svg.append(f'<text x="{left-14}" y="{yp+5:.1f}" text-anchor="end" font-size="16" fill="#334155">{tick}</text>')

    step = plot_w / len(data)
    bw = step * 0.58
    pts = []
    bars_svg = []
    for i, (yr, mo, val, delta, col) in enumerate(data):
        cx = left + (i + 0.5) * step
        yp = y_px(val)
        pts.append((cx, yp))
        bars_svg.append(f'<rect x="{cx-bw/2:.1f}" y="{yp:.1f}" width="{bw:.1f}" height="{bottom-yp:.1f}" fill="{col}" stroke="#94A3B8" stroke-width="1.2"/>')
        tc = "#1A365D" if i == 5 else "#1F2937"
        val_txt = f"{val:.1f}".replace(".", ",") + " Miliar"
        bars_svg.append(f'<text x="{cx:.1f}" y="{yp-17:.1f}" text-anchor="middle" font-size="17" font-weight="bold" fill="{tc}" stroke="#FFFFFF" stroke-width="4" paint-order="stroke">{val_txt}</text>')
        if delta:
            dc = "#FFFFFF" if i >= 3 else "#1F2937"
            bars_svg.append(f'<text x="{cx:.1f}" y="{(yp+bottom)/2 + 6:.1f}" text-anchor="middle" font-size="13.5" font-weight="bold" fill="{dc}">{delta}</text>')
        bars_svg.append(f'<text x="{cx:.1f}" y="{bottom+24}" text-anchor="middle" font-size="16.5" fill="#111827">{yr}</text>')
        bars_svg.append(f'<text x="{cx:.1f}" y="{bottom+45}" text-anchor="middle" font-size="15.5" fill="#334155">{mo}</text>')

    poly_pts = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    dots_svg = "\n".join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="6" fill="#9B2C2C" stroke="#FFFFFF" stroke-width="1.5"/>' for x, y in pts)

    # Callout boxes
    c1_target = pts[1]
    c2_target = pts[5]
    svg = f"""
<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
  <defs>
    <marker id="arrRed" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">
      <path d="M 0 1.2 L 10 5 L 0 8.8 z" fill="#9B2C2C"/>
    </marker>
    <marker id="arrNavy" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">
      <path d="M 0 1.2 L 10 5 L 0 8.8 z" fill="#1A365D"/>
    </marker>
  </defs>
  <rect width="{W}" height="{H}" fill="#FFFFFF"/>
  {''.join(grid_svg)}
  <line x1="{left}" y1="{top}" x2="{left}" y2="{bottom}" stroke="#94A3B8" stroke-width="1.5"/>
  <line x1="{left}" y1="{bottom}" x2="{right}" y2="{bottom}" stroke="#94A3B8" stroke-width="1.5"/>
  {''.join(bars_svg)}
  <polyline points="{poly_pts}" fill="none" stroke="#9B2C2C" stroke-width="3.2"/>
  {dots_svg}

  <!-- Callout 1 -->
  <rect x="135" y="122" width="290" height="78" rx="6" fill="#FFF5F5" stroke="#9B2C2C" stroke-width="1.4"/>
  <text x="280" y="147" text-anchor="middle" font-size="15.5" font-weight="bold" fill="#9B2C2C">Agustus 2019/2020:</text>
  <text x="280" y="168" text-anchor="middle" font-size="15" font-weight="bold" fill="#9B2C2C">Ekspansi Resmi Versi Bahasa</text>
  <text x="280" y="188" text-anchor="middle" font-size="15" font-weight="bold" fill="#9B2C2C">Indonesia (AKG Games)</text>
  <line x1="305" y1="200" x2="{c1_target[0]:.1f}" y2="{c1_target[1]-38:.1f}" stroke="#9B2C2C" stroke-width="1.8" marker-end="url(#arrRed)"/>

  <!-- Callout 2 -->
  <rect x="640" y="45" width="295" height="62" rx="6" fill="#EBF8FF" stroke="#1A365D" stroke-width="1.4"/>
  <text x="787" y="71" text-anchor="middle" font-size="15.5" font-weight="bold" fill="#1A365D">2023&#8211;2024: Penetrasi Gerai</text>
  <text x="787" y="92" text-anchor="middle" font-size="15" font-weight="bold" fill="#1A365D">Indomaret &amp; Ledakan Seri 151</text>
  <line x1="935" y1="88" x2="{c2_target[0]-32:.1f}" y2="{c2_target[1]-34:.1f}" stroke="#1A365D" stroke-width="1.8" marker-end="url(#arrNavy)"/>

  <text x="-{(top+bottom)/2}" y="38" transform="rotate(-90)" text-anchor="middle" font-size="17.5" font-weight="bold" fill="#000000">Akumulasi Produksi Kartu Fisik (Miliar Lembar)</text>
  <text x="{right}" y="{H-14}" text-anchor="end" font-size="14.5" font-style="italic" fill="#64748B">*Data mencakup seluruh pencetakan resmi kartu Pok&#233;mon TCG global per akhir tahun fiskal (Maret).</text>
</svg>
"""
    render_svg_html_to_png(svg, W, H, IMG_DIR / "gambar1_2_pokemon_tcg_production_growth.png", scale=2)


def build_gambar1_3() -> None:
    """Gambar 1.3: Disparitas Harga Ungraded vs PSA 10 (no baked bottom footnote)."""
    W, H = 1240, 680
    cards = [
        ("Charizard VMAX", "(#SV107)", 125.71, 250.25, "2,0x"),
        ("Suicune", "(#SV022)", 18.50, 110.00, "5,9x"),
        ("Kyogre", "(#21)", 4.08, 96.55, "23,7x"),
        ("Reshiram", "(#17)", 2.50, 65.00, "26,0x"),
        ("Ditto VMAX", "(#51)", 3.15, 55.00, "17,5x"),
    ]
    left, right, top, bottom = 105, 1190, 35, 595
    plot_w, plot_h = right - left, bottom - top
    max_y = 320.0

    def y_px(v):
        return bottom - (v / max_y) * plot_h

    grid_svg = []
    for tick in range(0, 301, 50):
        yp = y_px(tick)
        grid_svg.append(f'<line x1="{left}" y1="{yp:.1f}" x2="{right}" y2="{yp:.1f}" stroke="#E2E8F0" stroke-width="1.2" stroke-dasharray="5,4"/>')
        grid_svg.append(f'<text x="{left-14}" y="{yp+5:.1f}" text-anchor="end" font-size="16" fill="#334155">${tick}</text>')

    step = plot_w / len(cards)
    bw = step * 0.32
    gap = 6
    bars_svg = []
    for i, (nm, num, raw, psa, mult) in enumerate(cards):
        cx = left + (i + 0.5) * step
        y_raw = y_px(raw)
        y_psa = y_px(psa)
        xr = cx - bw - gap / 2
        xp = cx + gap / 2

        bars_svg.append(f'<rect x="{xr:.1f}" y="{y_raw:.1f}" width="{bw:.1f}" height="{bottom-y_raw:.1f}" fill="#2563EB" stroke="#1D4ED8" stroke-width="1.5"/>')
        bars_svg.append(f'<rect x="{xp:.1f}" y="{y_psa:.1f}" width="{bw:.1f}" height="{bottom-y_psa:.1f}" fill="#D97706" stroke="#B45309" stroke-width="1.5"/>')

        r_txt = "US$" + f"{raw:.2f}".replace(".", ",")
        p_txt = "US$" + f"{psa:.2f}".replace(".", ",")
        bars_svg.append(f'<text x="{xr + bw/2:.1f}" y="{y_raw-10:.1f}" text-anchor="middle" font-size="15.5" font-weight="bold" fill="#1E40AF">{r_txt}</text>')
        bars_svg.append(f'<text x="{xp + bw/2:.1f}" y="{y_psa-10:.1f}" text-anchor="middle" font-size="16" font-weight="bold" fill="#92400E">{p_txt}</text>')

        # Badge above PSA label
        bx = xp + bw / 2
        by = y_psa - 56
        bars_svg.append(f'<rect x="{bx-36:.1f}" y="{by:.1f}" width="72" height="24" rx="5" fill="#FEF2F2" stroke="#EF4444" stroke-width="1.2"/>')
        bars_svg.append(f'<text x="{bx:.1f}" y="{by+17:.1f}" text-anchor="middle" font-size="14.5" font-weight="bold" fill="#991B1B">&#9650; {mult}</text>')

        bars_svg.append(f'<text x="{cx:.1f}" y="{bottom+26}" text-anchor="middle" font-size="17" font-weight="bold" fill="#1E293B">{nm}</text>')
        bars_svg.append(f'<text x="{cx:.1f}" y="{bottom+48}" text-anchor="middle" font-size="16" font-weight="bold" fill="#334155">{num}</text>')

    svg = f"""
<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
  <rect width="{W}" height="{H}" fill="#FFFFFF"/>
  {''.join(grid_svg)}
  <line x1="{left}" y1="{top}" x2="{left}" y2="{bottom}" stroke="#CBD5E1" stroke-width="1.5"/>
  <line x1="{left}" y1="{bottom}" x2="{right}" y2="{bottom}" stroke="#94A3B8" stroke-width="1.8"/>
  {''.join(bars_svg)}

  <!-- Legend -->
  <rect x="755" y="45" width="415" height="72" rx="6" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1.4"/>
  <rect x="773" y="60" width="24" height="15" fill="#2563EB" stroke="#1D4ED8" stroke-width="1.2"/>
  <text x="806" y="73" font-size="16" fill="#111827">Kartu Mentah (<tspan font-style="italic">Ungraded</tspan> / Tanpa Sertifikasi)</text>
  <rect x="773" y="88" width="24" height="15" fill="#D97706" stroke="#B45309" stroke-width="1.2"/>
  <text x="806" y="101" font-size="16" fill="#111827">Bersertifikasi PSA 10 <tspan font-style="italic">Gem Mint</tspan></text>

  <text x="-{(top+bottom)/2}" y="38" transform="rotate(-90)" text-anchor="middle" font-size="18" font-weight="bold" fill="#1E293B">Harga Transaksi Pasar Sekunder (Dolar AS / US$)</text>
</svg>
"""
    render_svg_html_to_png(svg, W, H, IMG_DIR / "gambar1_3_psa_grading_price_disparity.png", scale=2)


def build_gambar4_1() -> None:
    """Gambar 4.1: Analisis Kemiringan Bersyarat (Simple Slopes) Moderasi Self-Control (N = 333)."""
    import json

    W, H = 1320, 560
    json_path = ROOT / ".tmp" / "v2_final341_newform" / "hasil_analisis.json"
    data = json.loads(json_path.read_text(encoding="utf-8"))
    ss = data["tables"]["mra"]["simple_slopes"]
    n_main = data["meta"]["n_main"]

    def _pfmt(p: float) -> str:
        if p < 0.001:
            return "p < 0,001"
        return f"p = {p:.3f}".replace(".", ",")

    def _bfmt(b: float) -> str:
        s = f"{b:.3f}".replace(".", ",")
        if b < 0 and s.startswith("-"):
            return "−" + s[1:]
        return s

    panels = [
        ("Panel A: Hedonic Motivation (X1)", "Taraf X1* (Terpusat)", ss["X1"]),
        ("Panel B: Desire for Completeness (X2)", "Taraf X2* (Terpusat)", ss["X2"]),
        ("Panel C: Speculative Motive (X3)", "Taraf X3* (Terpusat)", ss["X3"]),
    ]
    levels_cfg = [
        ("rendah_m1sd", "−1 SD", "#111827", "", "#111827", "circle"),
        ("rata_rata_0sd", "0 SD", "#4B5563", "8 5", "#4B5563", "square"),
        ("tinggi_p1sd", "+1 SD", "#6B7280", "2 5", "#FFFFFF", "circle"),
    ]

    pw, ph = 340, 355
    gap_x = 55
    x0 = 90
    y_top = 115
    y_bot = y_top + ph
    ymin, ymax = 2.5, 4.5

    def y_px(val: float) -> float:
        return y_bot - ((val - ymin) / (ymax - ymin)) * ph

    elems = []
    # Title & Legend
    elems.append(
        f'<text x="{W/2:.1f}" y="38" text-anchor="middle" font-size="22" font-weight="bold" fill="#000000">'
        f'Analisis Kemiringan Bersyarat (Simple Slopes) Moderasi Self-Control (N = {n_main})</text>'
    )
    leg_items = [
        (330, "M Rendah (−1 SD)", "#111827", "", "#111827", "circle"),
        (585, "M Rata-Rata (0 SD)", "#4B5563", "8 5", "#4B5563", "square"),
        (840, "M Tinggi (+1 SD)", "#6B7280", "2 5", "#FFFFFF", "circle"),
    ]
    for lx, lbl, stroke, dash, fill_pt, shape in leg_items:
        d_attr = f' stroke-dasharray="{dash}"' if dash else ""
        elems.append(f'<line x1="{lx}" y1="67" x2="{lx+52}" y2="67" stroke="{stroke}" stroke-width="2.5"{d_attr}/>')
        cx_l = lx + 26
        if shape == "circle":
            elems.append(f'<circle cx="{cx_l}" cy="67" r="5" fill="{fill_pt}" stroke="{stroke}" stroke-width="2"/>')
        else:
            elems.append(f'<rect x="{cx_l-4.5}" y="62.5" width="9" height="9" fill="{fill_pt}" stroke="{stroke}" stroke-width="2"/>')
        elems.append(f'<text x="{lx+60}" y="72" font-size="16" fill="#000000">{lbl}</text>')

    for idx, (ptitle, xlabel, pdata) in enumerate(panels):
        px = x0 + idx * (pw + gap_x)
        # Panel frame
        elems.append(f'<rect x="{px}" y="{y_top}" width="{pw}" height="{ph}" fill="#FFFFFF" stroke="#111827" stroke-width="1.3"/>')
        elems.append(f'<text x="{px + pw/2:.1f}" y="{y_top - 12}" text-anchor="middle" font-size="17" font-weight="bold" fill="#000000">{ptitle}</text>')
        elems.append(f'<text x="{px + pw/2:.1f}" y="{y_bot + 44}" text-anchor="middle" font-size="15.5" font-weight="bold" fill="#000000">{xlabel}</text>')

        # Horizontal grid lines (2.5, 3.0, 3.5, 4.0, 4.5)
        for gv in [2.5, 3.0, 3.5, 4.0, 4.5]:
            gy = y_px(gv)
            if 2.5 < gv < 4.5:
                elems.append(f'<line x1="{px}" y1="{gy:.1f}" x2="{px+pw}" y2="{gy:.1f}" stroke="#E5E7EB" stroke-width="1" stroke-dasharray="3 3"/>')
            if idx == 0:
                glbl = f"{gv:.1f}".replace(".", ",")
                elems.append(f'<line x1="{px-5}" y1="{gy:.1f}" x2="{px}" y2="{gy:.1f}" stroke="#111827" stroke-width="1.2"/>')
                elems.append(f'<text x="{px-10}" y="{gy+5:.1f}" text-anchor="end" font-size="14.5" fill="#000000">{glbl}</text>')

        # X ticks (-1 SD, 0 SD, +1 SD)
        xs = [px + 34, px + pw / 2, px + pw - 34]
        xt_lbls = ["−1 SD", "0 SD", "+1 SD"]
        for xv, xlbl in zip(xs, xt_lbls):
            elems.append(f'<line x1="{xv:.1f}" y1="{y_bot}" x2="{xv:.1f}" y2="{y_bot+5}" stroke="#111827" stroke-width="1.2"/>')
            elems.append(f'<text x="{xv:.1f}" y="{y_bot+22}" text-anchor="middle" font-size="14.5" fill="#000000">{xlbl}</text>')

        # Plot 3 slope lines
        box_lines = []
        for lkey, ltxt, stroke, dash, fill_pt, shape in levels_cfg:
            lv = pdata["levels"][lkey]
            pts = [
                (xs[0], y_px(lv["pred_Y_at_X_minus_1SD"])),
                (xs[1], y_px(lv["pred_Y_at_X_0SD"])),
                (xs[2], y_px(lv["pred_Y_at_X_plus_1SD"])),
            ]
            d_attr = f' stroke-dasharray="{dash}"' if dash else ""
            elems.append(
                f'<polyline points="{pts[0][0]:.1f},{pts[0][1]:.1f} {pts[1][0]:.1f},{pts[1][1]:.1f} {pts[2][0]:.1f},{pts[2][1]:.1f}" '
                f'fill="none" stroke="{stroke}" stroke-width="2.5"{d_attr}/>'
            )
            for cx_p, cy_p in pts:
                if shape == "circle":
                    elems.append(f'<circle cx="{cx_p:.1f}" cy="{cy_p:.1f}" r="5" fill="{fill_pt}" stroke="{stroke}" stroke-width="2"/>')
                else:
                    elems.append(f'<rect x="{cx_p-4.5:.1f}" y="{cy_p-4.5:.1f}" width="9" height="9" fill="{fill_pt}" stroke="{stroke}" stroke-width="2"/>')
            box_lines.append(f"{ltxt}: b = {_bfmt(lv['slope'])} ({_pfmt(lv['p_ols'])})")

        # Annotation callout box at clean top-left of each panel (lines in X2 sit below y=3.75)
        bx = px + 14
        by = y_top + 14
        bw, bh = 238, 76
        elems.append(f'<rect x="{bx}" y="{by}" width="{bw}" height="{bh}" rx="6" fill="#FFFFFF" fill-opacity="0.95" stroke="#9CA3AF" stroke-width="1.2"/>')
        for li, line_txt in enumerate(box_lines):
            elems.append(f'<text x="{bx+10}" y="{by + 21 + li*23}" font-size="13.5" fill="#000000">{line_txt}</text>')

    # Y axis label
    elems.append(
        f'<text x="-{(y_top + y_bot)/2:.1f}" y="30" transform="rotate(-90)" text-anchor="middle" '
        f'font-size="16" font-weight="bold" fill="#000000">Prediksi Impulsive Buying (Y)</text>'
    )
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}"><rect width="{W}" height="{H}" fill="#FFFFFF"/>{"".join(elems)}</svg>'
    render_svg_html_to_png(svg, W, H, IMG_DIR / "gambar4_1_simple_slopes.png", scale=2)


def main() -> None:
    build_gambar1_1()
    build_diagram_alur()
    build_gambar4_1()


if __name__ == "__main__":
    main()
