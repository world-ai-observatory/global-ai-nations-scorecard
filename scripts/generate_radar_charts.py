#!/usr/bin/env python3
"""
Generate publication-grade 1800x1000 9-Axis Spider Charts (PNG via rsvg-convert + SVG)
for all 52 economies and regional comparison overlays, with embedded CC BY 4.0 press
attribution and zero legacy third-party composite index dependencies.
"""
import csv
import html
import math
import subprocess
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
SCORECARD_CSV = REPO_ROOT / "data" / "global-ai-nations-scorecard.csv"
RADARS_DIR = REPO_ROOT / "images" / "radars"
IMAGES_DIR = REPO_ROOT / "images"

AXES = [
    ("AI Models", "LLMs & Benchmarks", "p1_models_16pct", False),
    ("Startup Capital", "VC & Unicorns", "p2_capital_15pct", False),
    ("Compute & Power", "GPUs & Grid", "p3_compute_13pct", False),
    ("Research & Code", "Papers, IP & OSS", "p4_research_12pct", False),
    ("AI Talent", "Researchers & Flow", "p5_talent_8pct", False),
    ("Real Adoption", "Firms & Robotics", "p6_adoption_11pct", False),
    ("Clear Rules", "Policy & Trust", "p7_governance_7pct", False),
    ("Next-Gen & Edge", "Beyond-LLM & NPU", "p8_fairi_future_ai3_4", True),
    ("Workforce Skill", "Human Multiplier", "p9_human_ai_reinforcement_hair", True),
]


def polar_xy(cx: float, cy: float, radius: float, idx: int, total: int = 9) -> tuple[float, float]:
    angle = -math.pi / 2.0 + (2.0 * math.pi * idx / total)
    return cx + radius * math.cos(angle), cy + radius * math.sin(angle)


def polygon_points(cx: float, cy: float, max_r: float, vals: list[float]) -> str:
    pts = []
    for i, v in enumerate(vals):
        r = max_r * max(0.0, min(100.0, v)) / 100.0
        x, y = polar_xy(cx, cy, r, i, len(vals))
        pts.append(f"{x:.1f},{y:.1f}")
    return " ".join(pts)


def esc(s: str) -> str:
    return html.escape(str(s), quote=True)


def wrap_two_lines(text: str, max_chars: int = 68) -> tuple[str, str]:
    words = text.split()
    l1, l2 = [], []
    cur = 0
    on_first = True
    for w in words:
        if on_first and cur + len(w) + (1 if l1 else 0) <= max_chars:
            l1.append(w)
            cur += len(w) + 1
        else:
            on_first = False
            l2.append(w)
    s2 = " ".join(l2)
    if len(s2) > max_chars + 6:
        s2 = s2[: max_chars + 3].rstrip() + "..."
    return " ".join(l1), s2


def build_country_svg(row: dict, us_row: dict, eu_row: dict, meta: dict) -> str:
    iso = row["iso"]
    country = row["country"]
    rank = row["rank_2026"]
    rank_label = "EU-27 BLOC" if iso == "EU27" else f"RANK #{rank}/51"
    rank_short = "EU-27 Bloc" if iso == "EU27" else f"Rank #{rank}/51"
    edition = meta.get("edition", "2026-12")
    delta_badge = meta.get("delta_str", "Latest")

    score = float(row["unified_score_2026"])
    s23 = float(row["score_2023"])
    s30 = float(row["score_2030F"])
    skill = float(row["p9_human_ai_reinforcement_hair"])
    inten = float(row["structural_intensity_2026"])
    med_age = float(row["median_age_years"])

    vals = [float(row[col]) for _, _, col, _ in AXES]
    us_vals = [float(us_row[col]) for _, _, col, _ in AXES]
    eu_vals = [float(eu_row[col]) for _, _, col, _ in AXES]

    cx, cy, max_r = 548.0, 565.0, 275.0

    # Grid rings (20, 40, 60, 80, 100)
    rings_svg = []
    for pct in (20, 40, 60, 80, 100):
        pts = polygon_points(cx, cy, max_r, [pct] * 9)
        rings_svg.append(f'<polygon points="{pts}" fill="none" stroke="#CBD5E1" stroke-width="1.2"/>')
        lx, ly = polar_xy(cx, cy, max_r * pct / 100.0, 0, 9)
        rings_svg.append(
            f'<text x="{lx + 24:.1f}" y="{ly + 14:.1f}" font-family="Noto Sans, DejaVu Sans, Arial, sans-serif" '
            f'font-size="12" font-weight="600" fill="#64748B">{pct}%</text>'
        )

    # Spokes + Axis titles
    spokes_svg = []
    labels_svg = []
    for i, (title, sub, _, is_green) in enumerate(AXES):
        ex, ey = polar_xy(cx, cy, max_r, i, 9)
        spokes_svg.append(f'<line x1="{cx}" y1="{cy}" x2="{ex:.1f}" y2="{ey:.1f}" stroke="#CBD5E1" stroke-width="1.2"/>')
        tx, ty = polar_xy(cx, cy, max_r + 48.0, i, 9)
        anchor = "middle"
        if i in (1, 2, 3, 4):
            anchor = "start"
            tx += 6
        elif i in (5, 6, 7, 8):
            anchor = "end"
            tx -= 6
        else:
            ty -= 8
        t_color = "#059669" if is_green else "#0F172A"
        labels_svg.append(
            f'<text x="{tx:.1f}" y="{ty:.1f}" text-anchor="{anchor}" font-family="Noto Sans, DejaVu Sans, Arial, sans-serif" '
            f'font-size="16" font-weight="700" fill="{t_color}">{esc(title)}</text>'
            f'<text x="{tx:.1f}" y="{ty + 19:.1f}" text-anchor="{anchor}" font-family="Noto Sans, DejaVu Sans, Arial, sans-serif" '
            f'font-size="12.5" fill="#64748B">{esc(sub)}</text>'
        )

    # Polygons: EU-27 ref (slate), US #1 ref (blue), Country (emerald)
    eu_poly = polygon_points(cx, cy, max_r, eu_vals)
    us_poly = polygon_points(cx, cy, max_r, us_vals)
    c_poly = polygon_points(cx, cy, max_r, vals)

    # Vertex dots & callout pills for Country
    dots_svg = []
    for i, v in enumerate(vals):
        ux, uy = polar_xy(cx, cy, max_r * us_vals[i] / 100.0, i, 9)
        ex, ey = polar_xy(cx, cy, max_r * eu_vals[i] / 100.0, i, 9)
        dots_svg.append(f'<circle cx="{ex:.1f}" cy="{ey:.1f}" r="3.5" fill="#64748B"/>')
        dots_svg.append(f'<circle cx="{ux:.1f}" cy="{uy:.1f}" r="4" fill="#2563EB"/>')

    for i, v in enumerate(vals):
        vx, vy = polar_xy(cx, cy, max_r * v / 100.0, i, 9)
        dots_svg.append(f'<circle cx="{vx:.1f}" cy="{vy:.1f}" r="5" fill="#059669" stroke="#FFFFFF" stroke-width="2"/>')
        px, py = polar_xy(cx, cy, max_r * v / 100.0 + 24.0, i, 9)
        lbl = f"{round(v):.0f}%"
        dots_svg.append(
            f'<rect x="{px - 22:.1f}" y="{py - 12:.1f}" width="44" height="22" rx="5" fill="#FFFFFF" stroke="#059669" stroke-width="1.5"/>'
            f'<text x="{px:.1f}" y="{py + 4:.1f}" text-anchor="middle" font-family="Noto Sans, DejaVu Sans, Arial, sans-serif" '
            f'font-size="12.5" font-weight="700" fill="#0F172A">{lbl}</text>'
        )

    sub_header = f"{row['region']} · Median Age {med_age:.1f} yrs · Edition {edition} ({delta_badge}) · {meta.get('headline_short', '100% Primary Telemetry & Audited Ledgers')}"
    if len(sub_header) > 138:
        sub_header = sub_header[:135].rsplit(" ", 1)[0] + "..."
    str_l1, str_l2 = wrap_two_lines(meta.get("strength_text", f"Strongest global pillar: {meta.get('best_pillar', 'Compute & Research')}"))
    skl_l1, skl_l2 = wrap_two_lines(meta.get("skill_text", f"GitHub developers, STEM pipeline, and domain workforce amplification ({skill:.1f}%)"))
    bot_l1, bot_l2 = wrap_two_lines(meta.get("bottleneck_text", f"Primary bottleneck by global rank: {meta.get('worst_pillar', 'Regulatory & Grid Friction')}"))

    us_score = float(us_row["unified_score_2026"])
    eu_score = float(eu_row["unified_score_2026"])

    return f"""<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" width="1800" height="1000" viewBox="0 0 1800 1000">
  <rect width="1800" height="1000" fill="#F8FAFC"/>
  <!-- Top Dark Header -->
  <rect width="1800" height="126" fill="#0B132B"/>
  <rect y="122" width="1800" height="5" fill="#10B981"/>

  <rect x="46" y="18" width="430" height="28" rx="14" fill="#064E3B" stroke="#10B981" stroke-width="1.4"/>
  <text x="261" y="37" text-anchor="middle" font-family="Noto Sans, DejaVu Sans, Arial, sans-serif" font-size="13" font-weight="700" letter-spacing="1.2" fill="#6EE7B7">COUNTRY AI SCORECARD · {esc(iso)} ({esc(rank_label)}) · {esc(edition)}</text>

  <text x="46" y="78" font-family="Noto Sans, DejaVu Sans, Arial, sans-serif" font-size="31" font-weight="800" fill="#FFFFFF">{esc(country)} — 9-Axis AI Capability, Edge Readiness &amp; Workforce Skill</text>
  <text x="46" y="106" font-family="Noto Sans, DejaVu Sans, Arial, sans-serif" font-size="15.5" fill="#94A3B8">{esc(sub_header)}</text>

  <!-- Top-Right Score Box -->
  <rect x="1378" y="20" width="376" height="86" rx="10" fill="#0F172A" stroke="#10B981" stroke-width="1.5"/>
  <text x="1566" y="49" text-anchor="middle" font-family="Noto Sans, DejaVu Sans, Arial, sans-serif" font-size="21" font-weight="800" fill="#34D399">Overall: {score:.1f}% ({esc(rank_short)})</text>
  <text x="1566" y="72" text-anchor="middle" font-family="Noto Sans, DejaVu Sans, Arial, sans-serif" font-size="14" fill="#CBD5E1">Intensity: {inten:.1f}% · Skill: {skill:.1f}% · 2030F: {s30:.1f}%</text>
  <text x="1566" y="93" text-anchor="middle" font-family="Noto Sans, DejaVu Sans, Arial, sans-serif" font-size="12.5" font-weight="700" fill="#94A3B8">100% Primary Telemetry · Zero Opinion Polls · CC BY 4.0</text>

  <!-- Main Card -->
  <rect x="38" y="146" width="1724" height="792" rx="16" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1.5"/>

  <!-- Radar Rings & Spokes -->
  {"".join(rings_svg)}
  {"".join(spokes_svg)}

  <!-- Polygons -->
  <polygon points="{eu_poly}" fill="#94A3B8" fill-opacity="0.14" stroke="#64748B" stroke-width="2" stroke-dasharray="5,4"/>
  <polygon points="{us_poly}" fill="#3B82F6" fill-opacity="0.08" stroke="#2563EB" stroke-width="2.2"/>
  <polygon points="{c_poly}" fill="#10B981" fill-opacity="0.24" stroke="#059669" stroke-width="3.6"/>

  {"".join(dots_svg)}
  {"".join(labels_svg)}

  <!-- Right Panel -->
  <rect x="1034" y="176" width="698" height="732" rx="14" fill="#F8FAFC" stroke="#E2E8F0" stroke-width="1.4"/>
  <text x="1062" y="216" font-family="Noto Sans, DejaVu Sans, Arial, sans-serif" font-size="21" font-weight="800" fill="#0F172A">At-a-Glance Scorecard &amp; Key Takeaways ({esc(edition)})</text>

  <!-- Legend -->
  <rect x="1062" y="236" width="20" height="12" rx="3" fill="#059669"/>
  <text x="1092" y="247" font-family="Noto Sans, DejaVu Sans, Arial, sans-serif" font-size="15" font-weight="700" fill="#0F172A">{esc(country)} ({score:.1f}% Overall · {esc(delta_badge)})</text>

  <rect x="1062" y="260" width="20" height="12" rx="3" fill="#2563EB"/>
  <text x="1092" y="271" font-family="Noto Sans, DejaVu Sans, Arial, sans-serif" font-size="15" font-weight="700" fill="#1E293B">United States #1 Ref ({us_score:.1f}%)</text>

  <rect x="1062" y="284" width="20" height="12" rx="3" fill="#64748B"/>
  <text x="1092" y="295" font-family="Noto Sans, DejaVu Sans, Arial, sans-serif" font-size="15" font-weight="700" fill="#334155">EU-27 Bloc Ref ({eu_score:.1f}%)</text>

  <!-- Card 1: Core Strength -->
  <rect x="1062" y="320" width="642" height="124" rx="10" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1.2"/>
  <rect x="1062" y="320" width="6" height="124" rx="3" fill="#10B981"/>
  <text x="1084" y="349" font-family="Noto Sans, DejaVu Sans, Arial, sans-serif" font-size="16" font-weight="800" fill="#0F172A">Strongest Global Pillar &amp; Comparative Edge</text>
  <text x="1686" y="349" text-anchor="end" font-family="Noto Sans, DejaVu Sans, Arial, sans-serif" font-size="15.5" font-weight="800" fill="#059669">{esc(meta.get('best_badge', f'Overall {score:.1f}%'))}</text>
  <text x="1084" y="378" font-family="Noto Sans, DejaVu Sans, Arial, sans-serif" font-size="14" fill="#334155">{esc(str_l1)}</text>
  <text x="1084" y="400" font-family="Noto Sans, DejaVu Sans, Arial, sans-serif" font-size="14" fill="#334155">{esc(str_l2)}</text>
  <text x="1084" y="426" font-family="Noto Sans, DejaVu Sans, Arial, sans-serif" font-size="13" font-weight="700" fill="#059669">{esc(meta.get('podium_line', ''))}</text>

  <!-- Card 2: Workforce Skill -->
  <rect x="1062" y="462" width="642" height="114" rx="10" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1.2"/>
  <rect x="1062" y="462" width="6" height="114" rx="3" fill="#2563EB"/>
  <text x="1084" y="491" font-family="Noto Sans, DejaVu Sans, Arial, sans-serif" font-size="16" font-weight="800" fill="#0F172A">Workforce Skill &amp; Developer Density (Per Head)</text>
  <text x="1686" y="491" text-anchor="end" font-family="Noto Sans, DejaVu Sans, Arial, sans-serif" font-size="15.5" font-weight="800" fill="#2563EB">{skill:.1f}% Skill</text>
  <text x="1084" y="520" font-family="Noto Sans, DejaVu Sans, Arial, sans-serif" font-size="14" fill="#334155">{esc(skl_l1)}</text>
  <text x="1084" y="542" font-family="Noto Sans, DejaVu Sans, Arial, sans-serif" font-size="14" fill="#334155">{esc(skl_l2)}</text>

  <!-- Card 3: Trajectory -->
  <rect x="1062" y="594" width="642" height="114" rx="10" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1.2"/>
  <rect x="1062" y="594" width="6" height="114" rx="3" fill="#7C3AED"/>
  <text x="1084" y="623" font-family="Noto Sans, DejaVu Sans, Arial, sans-serif" font-size="16" font-weight="800" fill="#0F172A">Longitudinal Trajectory (2023 -&gt; {esc(edition)} -&gt; 2030F)</text>
  <text x="1686" y="623" text-anchor="end" font-family="Noto Sans, DejaVu Sans, Arial, sans-serif" font-size="15.5" font-weight="800" fill="#7C3AED">{s23:.1f}% -&gt; {s30:.1f}%</text>
  <text x="1084" y="652" font-family="Noto Sans, DejaVu Sans, Arial, sans-serif" font-size="14" fill="#334155">2023: {s23:.1f}% · Latest ({esc(edition)}): {score:.1f}% · 2030F: {s30:.1f}% (Per-Capita Intensity: {inten:.1f}%)</text>
  <text x="1084" y="676" font-family="Noto Sans, DejaVu Sans, Arial, sans-serif" font-size="13.5" fill="#475569">{esc(meta.get('telemetry_line', ''))}</text>

  <!-- Card 4: Bottleneck -->
  <rect x="1062" y="726" width="642" height="124" rx="10" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1.2"/>
  <rect x="1062" y="726" width="6" height="124" rx="3" fill="#DC2626"/>
  <text x="1084" y="755" font-family="Noto Sans, DejaVu Sans, Arial, sans-serif" font-size="16" font-weight="800" fill="#0F172A">Primary Structural Bottleneck &amp; Strategic Risk</text>
  <text x="1686" y="755" text-anchor="end" font-family="Noto Sans, DejaVu Sans, Arial, sans-serif" font-size="15.5" font-weight="800" fill="#DC2626">{esc(meta.get('worst_badge', f'Med. Age {med_age:.1f}y'))}</text>
  <text x="1084" y="784" font-family="Noto Sans, DejaVu Sans, Arial, sans-serif" font-size="14" fill="#334155">{esc(bot_l1)}</text>
  <text x="1084" y="806" font-family="Noto Sans, DejaVu Sans, Arial, sans-serif" font-size="14" fill="#334155">{esc(bot_l2)}</text>
  <text x="1084" y="832" font-family="Noto Sans, DejaVu Sans, Arial, sans-serif" font-size="13" fill="#64748B">Median Workforce Age: {med_age:.1f} yrs · Industrial Power: {esc(meta.get('power_str', 'Audited'))}</text>

  <!-- Press Watermark Footer -->
  <text x="44" y="974" font-family="Noto Sans, DejaVu Sans, Arial, sans-serif" font-size="14" font-weight="800" fill="#0F172A">World AI Observatory — Global AI Nations Scorecard ({esc(edition)})</text>
  <text x="488" y="974" font-family="Noto Sans, DejaVu Sans, Arial, sans-serif" font-size="13.5" fill="#475569">· Primary Telemetry: OpenAlex, Epoch AI, TOP500, Hugging Face, GitHub, UN Comtrade, Ember, ClinicalTrials.gov &amp; Statutory/VC Ledgers</text>
  <text x="1756" y="974" text-anchor="end" font-family="Noto Sans, DejaVu Sans, Arial, sans-serif" font-size="13.5" font-weight="700" fill="#0F172A">CC BY 4.0 · world-ai-observatory.github.io · iunera.com</text>
</svg>
"""


def build_multi_overlay_svg(title: str, subtitle: str, badge_left: str, badge_right: str, series: list[tuple[dict, str]], cards: list[tuple[str, str, str, str]], edition: str = "2026-12") -> str:
    cx, cy, max_r = 548.0, 565.0, 275.0
    rings_svg = []
    for pct in (20, 40, 60, 80, 100):
        pts = polygon_points(cx, cy, max_r, [pct] * 9)
        rings_svg.append(f'<polygon points="{pts}" fill="none" stroke="#CBD5E1" stroke-width="1.2"/>')
        lx, ly = polar_xy(cx, cy, max_r * pct / 100.0, 0, 9)
        rings_svg.append(f'<text x="{lx + 24:.1f}" y="{ly + 14:.1f}" font-family="Noto Sans, DejaVu Sans, Arial, sans-serif" font-size="12" font-weight="600" fill="#64748B">{pct}%</text>')

    spokes_svg, labels_svg = [], []
    for i, (atitle, asub, _, is_green) in enumerate(AXES):
        ex, ey = polar_xy(cx, cy, max_r, i, 9)
        spokes_svg.append(f'<line x1="{cx}" y1="{cy}" x2="{ex:.1f}" y2="{ey:.1f}" stroke="#CBD5E1" stroke-width="1.2"/>')
        tx, ty = polar_xy(cx, cy, max_r + 48.0, i, 9)
        anchor = "start" if i in (1, 2, 3, 4) else ("end" if i in (5, 6, 7, 8) else "middle")
        if anchor == "start":
            tx += 6
        elif anchor == "end":
            tx -= 6
        else:
            ty -= 8
        t_color = "#059669" if is_green else "#0F172A"
        labels_svg.append(
            f'<text x="{tx:.1f}" y="{ty:.1f}" text-anchor="{anchor}" font-family="Noto Sans, DejaVu Sans, Arial, sans-serif" font-size="16" font-weight="700" fill="{t_color}">{esc(atitle)}</text>'
            f'<text x="{tx:.1f}" y="{ty + 19:.1f}" text-anchor="{anchor}" font-family="Noto Sans, DejaVu Sans, Arial, sans-serif" font-size="12.5" fill="#64748B">{esc(asub)}</text>'
        )

    polys_svg, legend_svg = [], []
    for idx, (r, color) in enumerate(series):
        vals = [float(r[col]) for _, _, col, _ in AXES]
        pts = polygon_points(cx, cy, max_r, vals)
        polys_svg.append(f'<polygon points="{pts}" fill="{color}" fill-opacity="0.09" stroke="{color}" stroke-width="2.6"/>')
        for i, v in enumerate(vals):
            vx, vy = polar_xy(cx, cy, max_r * v / 100.0, i, 9)
            polys_svg.append(f'<circle cx="{vx:.1f}" cy="{vy:.1f}" r="4" fill="{color}" stroke="#FFFFFF" stroke-width="1.4"/>')
        ly = 246 + idx * 25
        rk = "Bloc" if r["iso"] == "EU27" else f"#{r['rank_2026']}"
        legend_svg.append(
            f'<rect x="1062" y="{ly - 11}" width="20" height="12" rx="3" fill="{color}"/>'
            f'<text x="1092" y="{ly}" font-family="Noto Sans, DejaVu Sans, Arial, sans-serif" font-size="14.5" font-weight="700" fill="#0F172A">'
            f'{esc(r["country"])} ({rk} · {float(r["unified_score_2026"]):.1f}% | {float(r["p9_human_ai_reinforcement_hair"]):.0f}% Skill)</text>'
        )

    cards_svg = []
    cy_start = 246 + len(series) * 25 + 18
    for c_idx, (ctitle, cbadge, cbody, ccolor) in enumerate(cards[:4]):
        y0 = cy_start + c_idx * 124
        l1, l2 = wrap_two_lines(cbody, 68)
        cards_svg.append(
            f'<rect x="1062" y="{y0}" width="642" height="108" rx="10" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1.2"/>'
            f'<rect x="1062" y="{y0}" width="6" height="108" rx="3" fill="{ccolor}"/>'
            f'<text x="1084" y="{y0 + 28}" font-family="Noto Sans, DejaVu Sans, Arial, sans-serif" font-size="15.5" font-weight="800" fill="#0F172A">{esc(ctitle)}</text>'
            f'<text x="1686" y="{y0 + 28}" text-anchor="end" font-family="Noto Sans, DejaVu Sans, Arial, sans-serif" font-size="14.5" font-weight="800" fill="{ccolor}">{esc(cbadge)}</text>'
            f'<text x="1084" y="{y0 + 56}" font-family="Noto Sans, DejaVu Sans, Arial, sans-serif" font-size="13.5" fill="#334155">{esc(l1)}</text>'
            f'<text x="1084" y="{y0 + 78}" font-family="Noto Sans, DejaVu Sans, Arial, sans-serif" font-size="13.5" fill="#334155">{esc(l2)}</text>'
        )

    return f"""<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" width="1800" height="1000" viewBox="0 0 1800 1000">
  <rect width="1800" height="1000" fill="#F8FAFC"/>
  <rect width="1800" height="126" fill="#0B132B"/>
  <rect y="122" width="1800" height="5" fill="#10B981"/>
  <rect x="46" y="18" width="440" height="28" rx="14" fill="#064E3B" stroke="#10B981" stroke-width="1.4"/>
  <text x="266" y="37" text-anchor="middle" font-family="Noto Sans, DejaVu Sans, Arial, sans-serif" font-size="13" font-weight="700" letter-spacing="1.2" fill="#6EE7B7">{esc(badge_left)} · {esc(edition)}</text>
  <text x="46" y="78" font-family="Noto Sans, DejaVu Sans, Arial, sans-serif" font-size="30" font-weight="800" fill="#FFFFFF">{esc(title)}</text>
  <text x="46" y="106" font-family="Noto Sans, DejaVu Sans, Arial, sans-serif" font-size="15.5" fill="#94A3B8">{esc(subtitle)}</text>
  <rect x="1378" y="20" width="376" height="86" rx="10" fill="#0F172A" stroke="#10B981" stroke-width="1.5"/>
  <text x="1566" y="49" text-anchor="middle" font-family="Noto Sans, DejaVu Sans, Arial, sans-serif" font-size="20" font-weight="800" fill="#34D399">{esc(badge_right)}</text>
  <text x="1566" y="72" text-anchor="middle" font-family="Noto Sans, DejaVu Sans, Arial, sans-serif" font-size="14" fill="#CBD5E1">Edition {esc(edition)} · 51 Nations + EU-27</text>
  <text x="1566" y="93" text-anchor="middle" font-family="Noto Sans, DejaVu Sans, Arial, sans-serif" font-size="12.5" font-weight="700" fill="#94A3B8">100% Primary Telemetry · CC BY 4.0</text>
  <rect x="38" y="146" width="1724" height="792" rx="16" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1.5"/>
  {"".join(rings_svg)}
  {"".join(spokes_svg)}
  {"".join(polys_svg)}
  {"".join(labels_svg)}
  <rect x="1034" y="176" width="698" height="732" rx="14" fill="#F8FAFC" stroke="#E2E8F0" stroke-width="1.4"/>
  <text x="1062" y="214" font-family="Noto Sans, DejaVu Sans, Arial, sans-serif" font-size="21" font-weight="800" fill="#0F172A">At-a-Glance Regional Comparison ({esc(edition)})</text>
  {"".join(legend_svg)}
  {"".join(cards_svg)}
  <text x="44" y="974" font-family="Noto Sans, DejaVu Sans, Arial, sans-serif" font-size="14" font-weight="800" fill="#0F172A">World AI Observatory — Global AI Nations Scorecard ({esc(edition)})</text>
  <text x="488" y="974" font-family="Noto Sans, DejaVu Sans, Arial, sans-serif" font-size="13.5" fill="#475569">· Primary Telemetry: OpenAlex, Epoch AI, TOP500, Hugging Face, GitHub, UN Comtrade, Ember, ClinicalTrials.gov &amp; Statutory/VC Ledgers</text>
  <text x="1756" y="974" text-anchor="end" font-family="Noto Sans, DejaVu Sans, Arial, sans-serif" font-size="13.5" font-weight="700" fill="#0F172A">CC BY 4.0 · world-ai-observatory.github.io · iunera.com</text>
</svg>
"""


def render_svg_to_png(svg_str: str, out_png: Path) -> None:
    out_png.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(
        ["rsvg-convert", "-w", "1800", "-h", "1000", "-o", str(out_png)],
        input=svg_str.encode("utf-8"),
        check=True,
    )


def generate_all(meta_by_iso: dict[str, dict] | None = None, edition: str = "2026-12") -> None:
    rows = list(csv.DictReader(SCORECARD_CSV.open(encoding="utf-8")))
    by_iso = {r["iso"]: r for r in rows}
    us_row = by_iso["US"]
    eu_row = by_iso["EU27"]
    meta_by_iso = meta_by_iso or {}

    for r in rows:
        iso = r["iso"]
        out_png = REPO_ROOT / r["radar_chart_png"]
        svg = build_country_svg(r, us_row, eu_row, meta_by_iso.get(iso, {"edition": edition}))
        render_svg_to_png(svg, out_png)

    # Global 6-Powers overlay
    g6_svg = build_multi_overlay_svg(
        "US, China, UK, Germany, Singapore & UAE Across All 9 Dimensions",
        "Plain-English 9-axis primary-telemetry breakdown separating superpower scale from Workforce Skill & Real Adoption",
        "GLOBAL AI SCORECARD · 6 MAJOR POWERS",
        "51 Nations + EU-27 Live",
        [
            (by_iso["US"], "#2563EB"),
            (by_iso["CN"], "#DC2626"),
            (by_iso["UK"], "#0891B2"),
            (by_iso["SG"], "#7C3AED"),
            (by_iso["DE"], "#059669"),
            (by_iso["AE"], "#D97706"),
        ],
        [
            ("Scale Superpowers (US & China)", f"US {float(by_iso['US']['unified_score_2026']):.1f}% · CN {float(by_iso['CN']['unified_score_2026']):.1f}%", "US leads Epoch frontier models, VC ledger & TOP500 FLOPs; China leads OpenAlex papers, HF exports & robot imports.", "#2563EB"),
            ("European & Sovereign Anchors (UK, DE, FR)", f"UK #{by_iso['UK']['rank_2026']} · DE #{by_iso['DE']['rank_2026']}", "UK leads Europe in AI scientist brain-gain (+113) & VC; Germany holds #2 global TOP500 fleet (47 HPCs) & robotics.", "#059669"),
            ("Per-Capita Skill & Intensity Leaders", f"SG {float(by_iso['SG']['p9_human_ai_reinforcement_hair']):.1f}% · CH {float(by_iso['CH']['p9_human_ai_reinforcement_hair']):.1f}%", "Singapore (665 GitHub devs/1k workers) and Switzerland (12.6 clinical AI trials/1M pop) lead per-citizen leverage.", "#7C3AED"),
            ("Low-Cost Power & Brain-Gain Magnets", f"AE 5.4 ct/kWh · CA 6.9 ct/kWh", "Affordable industrial power and fast-track AI talent visas drive rapid sovereign compute and researcher inflows.", "#D97706"),
        ],
        edition=edition,
    )
    render_svg_to_png(g6_svg, IMAGES_DIR / "global-6-powers-radar-overlay-us-cn-eu-de-sg-uae.png")

    # Regional comparison overlays
    eu_svg = build_multi_overlay_svg(
        "European Powers: UK, France, Germany, Switzerland & Sweden",
        "Live primary-telemetry comparison across OpenAlex research, TOP500 HPC, Eurostat power tariffs, and developer density",
        "EUROPEAN AI POWERS · 9-AXIS OVERLAY",
        "Europe Benchmark",
        [(by_iso["UK"], "#2563EB"), (by_iso["FR"], "#7C3AED"), (by_iso["DE"], "#059669"), (by_iso["CH"], "#DC2626"), (by_iso["SE"], "#D97706")],
        [
            ("Research & Open-Weight Leaders", "UK · DE · FR", "UK (+113 net researchers), Germany (229k AI papers, FLUX/TabPFN), and France (Mistral, 94.9% low-carbon power).", "#2563EB"),
            ("Supercomputing & Clean Grid Split", "DE 47 HPCs · SE 8.2 ct/kWh", "Germany commands 1,520 PFLOPS TOP500 compute but faces ~23 ct/kWh power vs. Sweden/Finland <12 ct/kWh clean hydro/nuclear.", "#059669"),
            ("Switzerland Per-Capita Excellence", f"CH #{by_iso['CH']['rank_2026']} Overall", "97.7% low-carbon power, +18 net elite AI scientist inflow, and #1 global clinical AI trial intensity per capita.", "#DC2626"),
            ("Primary European Bottleneck", "Statutory & Grid Friction", "Fragmented regulatory injunctions and industrial power tariffs remain Europe's main drag against US/Asian scale.", "#D97706"),
        ],
        edition=edition,
    )
    render_svg_to_png(eu_svg, IMAGES_DIR / "compare-europe-ch-de-fr-uk-se.png")

    apac_svg = build_multi_overlay_svg(
        "Asia-Pacific Powers: China, Singapore, South Korea, Japan & India",
        "Live primary-telemetry comparison across Hugging Face open-weight exports, UN Comtrade robotics, HBM silicon, and GitHub scale",
        "ASIA-PACIFIC AI POWERS · 9-AXIS OVERLAY",
        "APAC Benchmark",
        [(by_iso["CN"], "#DC2626"), (by_iso["SG"], "#7C3AED"), (by_iso["KR"], "#2563EB"), (by_iso["JP"], "#059669"), (by_iso["IN"], "#D97706")],
        [
            ("Open-Weight & Research Mass (China)", "334.5M 30d HF Downloads", "China leads global OpenAlex AI publications (1.20M), Hugging Face 30d downloads, and UN Comtrade robot imports ($1.09B/yr).", "#DC2626"),
            ("Per-Capita & Silicon Guardians (SG, KR, JP)", "SG #1 Intensity · JP $1.98B Robots", "Singapore leads developer density; Korea commands HBM memory & 5.21% GERD/GDP; Japan exports $1.98B/yr in industrial robots.", "#2563EB"),
            ("India Developer & STEM Scaleup", "50k+ OpenAlex AI Authors", "India's young workforce (28.8y median age) and massive GitHub developer base drive fastest 2030F capability compounding.", "#D97706"),
            ("Clinical & Physical AI Momentum", "CN 1,571 · KR 171 Trials", "APAC hospitals and factories lead physical robotics trade and IRB-registered clinical AI trials.", "#059669"),
        ],
        edition=edition,
    )
    render_svg_to_png(apac_svg, IMAGES_DIR / "compare-apac-cn-jp-kr-sg-in.png")

    mena_svg = build_multi_overlay_svg(
        "Middle East & Eurasia Hubs: Israel, UAE, Saudi Arabia, Qatar & Turkey",
        "Comparing deep R&D intensity (6.02% GERD/GDP in Israel) against <6 ct/kWh Gulf sovereign compute & researcher inflows",
        "MENA & EURASIA AI HUBS · 9-AXIS OVERLAY",
        "MENA Benchmark",
        [(by_iso["IL"], "#2563EB"), (by_iso["AE"], "#059669"), (by_iso["SA"], "#7C3AED"), (by_iso["QA"], "#D97706"), (by_iso["TR"], "#DC2626")],
        [
            ("R&D & Startup Density (Israel)", "6.02% GERD · 221 Devs/1k", "World's highest R&D share of GDP (6.02%), 221 GitHub developers per 1,000 workers, and deep AI cybersecurity/chip design.", "#2563EB"),
            ("Sovereign Compute & Talent Magnet (UAE)", "+12 Net Elite Researchers", "5.4 ct/kWh power, Falcon/Jais open models, fast-track Golden Visas, and top citizen AI adoption.", "#059669"),
            ("Gigawatt Power Economics (SA & QA)", "QA 3.6 · SA 4.8 ct/kWh", "Ultra-low industrial electricity tariffs and sovereign capital funds back multi-hundred-megawatt AI cluster buildouts.", "#7C3AED"),
            ("Young Engineering Scale (Turkey)", "34.1y Median Age", "Growing defence/industrial robotics, STEM university pipeline, and open-source developer community.", "#DC2626"),
        ],
        edition=edition,
    )
    render_svg_to_png(mena_svg, IMAGES_DIR / "compare-mena-ae-il-sa-qa-tr.png")
    print(f"Rendered {len(rows)} country 9-axis radars + 4 regional comparison PNGs")


if __name__ == "__main__":
    generate_all()
