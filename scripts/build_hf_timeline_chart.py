#!/usr/bin/env python3
"""
Build the longitudinal monthly Hugging Face Open-Weight Model Downloads timeline (2022-present)
and generate a zero-dependency, razor-sharp SVG chart:
  `images/hf-model-downloads-timeline-2022-present.svg`

Combines:
  1. Historical 2022-2026 baseline from `data/history/xcid-hf-origin-2022-2026/`
     (monthly average = annual_downloads / 12, transparently tagged `xcid_annual_monthly_avg`).
  2. Live monthly 30-day Hugging Face Hub API snapshots (`data/hf-open-weight-exports-by-country.csv`)
     appended/upserted into `data/history/hf-open-weight-exports-monthly.csv` (`hf_hub_live_30d_api`).
"""
import csv
import html
import math
import re
import sys
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path

REPO = Path("/data/gits/ypipesrc/githubmarketingrepos/global-ai-nations-scorecard")
XCID_DIR = REPO / "data" / "history" / "xcid-hf-origin-2022-2026"
LIVE_CSV = REPO / "data" / "hf-open-weight-exports-by-country.csv"
HIST_CSV = REPO / "data" / "history" / "hf-open-weight-exports-monthly.csv"
SVG_OUT = REPO / "images" / "hf-model-downloads-timeline-2022-present.svg"

sys.path.insert(0, str(REPO / "scripts"))
from fetch_hf_country_exports import FLAGSHIP_ORGS, VOICES_CSV, HF_RE, SKIP_SLUGS

OWNER_ISO_RE = re.compile(r"\(([A-Z]{2})\)")


def build_namespace_to_iso() -> dict[str, set[str]]:
    ns_to_isos: dict[str, set[str]] = defaultdict(set)
    for iso, orgs in FLAGSHIP_ORGS.items():
        for o in orgs:
            ns_to_isos[o.lower()].add(iso)

    if VOICES_CSV.exists():
        for r in csv.DictReader(VOICES_CSV.open(encoding="utf-8")):
            iso = r.get("iso", "")
            if not iso or iso == "NOMAD":
                continue
            for m in HF_RE.findall(r.get("platforms_markdown", "")):
                if m.lower() not in SKIP_SLUGS:
                    ns_to_isos[m.lower()].add(iso)

    map_p = XCID_DIR / "mapping.csv"
    if map_p.exists():
        for r in csv.DictReader(map_p.open(encoding="utf-8")):
            ns = (r.get("namespace") or "").strip().lower()
            cat = (r.get("category") or "").strip()
            owner = (r.get("owner") or "").strip()
            if not ns:
                continue
            if cat == "US":
                ns_to_isos[ns].add("US")
            elif cat == "China":
                ns_to_isos[ns].add("CN")
            elif cat == "EU":
                ns_to_isos[ns].add("EU27")
                m = OWNER_ISO_RE.search(owner)
                if m:
                    iso_code = "UK" if m.group(1) == "GB" else m.group(1)
                    ns_to_isos[ns].add(iso_code)
    return ns_to_isos


def fmt_num(v: float) -> str:
    if v >= 1e9:
        return f"{v/1e9:.1f}B"
    if v >= 1e6:
        return f"{v/1e6:.0f}M"
    if v >= 1e3:
        return f"{v/1e3:.0f}K"
    return str(int(v))


def render_svg(months: list[str], records: dict, iso_names: dict[str, str], live_months: list[str]) -> str:
    W, H = 1240, 620
    ML, MR, MT, MB = 90, 210, 72, 86
    PW = W - ML - MR
    PH = H - MT - MB

    top_isos = ["US", "CN", "EU27", "UK", "FR", "DE", "CA", "JP", "KR", "IN"]
    palette = {
        "US": "#3B82F6",
        "CN": "#EF4444",
        "EU27": "#10B981",
        "UK": "#A855F7",
        "FR": "#06B6D4",
        "DE": "#F59E0B",
        "CA": "#F97316",
        "JP": "#EC4899",
        "KR": "#14B8A6",
        "IN": "#84CC16",
    }

    # Log10 y bounds: 1e4 (10K) .. 3e9 (3B)
    y_min_log = 4.0
    y_max_log = 9.5

    def x_pos(i: int) -> float:
        return ML + (PW * i / max(len(months) - 1, 1))

    def y_pos(val: float) -> float:
        lv = max(y_min_log, min(y_max_log, math.log10(max(val, 1.0))))
        return MT + PH - (PH * (lv - y_min_log) / (y_max_log - y_min_log))

    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="Inter, -apple-system, BlinkMacSystemFont, Segoe UI, Roboto, sans-serif">',
        f'  <rect width="{W}" height="{H}" fill="#0F172A" rx="12"/>',
        f'  <rect x="{ML}" y="{MT}" width="{PW}" height="{PH}" fill="#1E293B" stroke="#334155" stroke-width="1"/>',
        f'  <text x="{ML}" y="34" fill="#F8FAFC" font-size="18" font-weight="700">Hugging Face Open-Weight Model Downloads by Origin Country (2022 – Present)</text>',
        f'  <text x="{ML}" y="54" fill="#94A3B8" font-size="12">Monthly Aggregated Downloads (Log Scale · Completed Months Only — In-Progress Month Excluded)</text>',
    ]

    # Horizontal log grid lines
    for exp in (4, 5, 6, 7, 8, 9):
        val = 10 ** exp
        yp = y_pos(val)
        parts.append(f'  <line x1="{ML}" y1="{yp:.1f}" x2="{ML+PW}" y2="{yp:.1f}" stroke="#334155" stroke-dasharray="3,4" stroke-width="1"/>')
        parts.append(f'  <text x="{ML-10}" y="{yp+4:.1f}" fill="#CBD5E1" font-size="11" text-anchor="end">{fmt_num(val)}</text>')

    # X axis ticks (every Jan & Jul + last month)
    for i, m in enumerate(months):
        if m.endswith("-01") or m.endswith("-07") or i == len(months) - 1:
            xp = x_pos(i)
            parts.append(f'  <line x1="{xp:.1f}" y1="{MT}" x2="{xp:.1f}" y2="{MT+PH}" stroke="#334155" stroke-dasharray="2,5" stroke-width="0.8"/>')
            parts.append(f'  <text x="{xp:.1f}" y="{MT+PH+20}" fill="#CBD5E1" font-size="10.5" text-anchor="middle">{m}</text>')

    # Live API vertical marker
    if live_months and live_months[0] in months:
        lx = x_pos(months.index(live_months[0]))
        parts.append(f'  <line x1="{lx:.1f}" y1="{MT}" x2="{lx:.1f}" y2="{MT+PH}" stroke="#F8FAFC" stroke-dasharray="5,4" stroke-width="1.4" opacity="0.8"/>')
        parts.append(f'  <text x="{lx-6:.1f}" y="{MT+18}" fill="#F8FAFC" font-size="10.5" font-weight="600" text-anchor="end">Live Monthly HF API →</text>')

    # Series polylines + right-side legend
    leg_y = MT + 18
    for iso in top_isos:
        pts = []
        last_val = 0
        for i, m in enumerate(months):
            rec = records.get((m, iso))
            if rec:
                v = int(rec["downloads_monthly"])
                if v > 0:
                    pts.append(f"{x_pos(i):.1f},{y_pos(v):.1f}")
                    last_val = v
        if not pts:
            continue
        col = palette[iso]
        sw = "2.8" if iso in ("US", "CN", "EU27", "UK", "FR", "DE") else "2.0"
        parts.append(f'  <polyline fill="none" stroke="{col}" stroke-width="{sw}" stroke-linejoin="round" points="{" ".join(pts)}"/>')

        # Legend entry on right margin
        cname = html.escape(iso_names.get(iso, iso).split(" (")[0])
        parts.append(f'  <line x1="{ML+PW+16}" y1="{leg_y-4}" x2="{ML+PW+34}" y2="{leg_y-4}" stroke="{col}" stroke-width="3"/>')
        parts.append(f'  <text x="{ML+PW+42}" y="{leg_y}" fill="#F1F5F9" font-size="11.5" font-weight="600">{iso} · {cname}</text>')
        parts.append(f'  <text x="{ML+PW+42}" y="{leg_y+14}" fill="#94A3B8" font-size="10">Latest: {fmt_num(last_val)}/mo</text>')
        leg_y += 38

    parts.append(f'  <text x="{ML}" y="{H-18}" fill="#64748B" font-size="10.5">Source: World AI Observatory (world-ai-observatory/global-ai-nations-scorecard) · Auto-updated monthly via GitHub Actions</text>')
    parts.append("</svg>\n")
    return "\n".join(parts)


def main():
    ns_to_isos = build_namespace_to_iso()
    iso_names = {
        r["iso"]: r["country"]
        for r in csv.DictReader((REPO / "data" / "global-ai-nations-scorecard.csv").open(encoding="utf-8"))
    }

    records: dict[tuple[str, str], dict] = {}
    if HIST_CSV.exists():
        for r in csv.DictReader(HIST_CSV.open(encoding="utf-8")):
            records[(r["month"], r["iso"])] = r

    dl_p = XCID_DIR / "downloads_by_namespace_year.csv"
    if dl_p.exists():
        yr_iso: dict[tuple[str, str], int] = defaultdict(int)
        for r in csv.DictReader(dl_p.open(encoding="utf-8")):
            ns = (r.get("namespace") or "").strip().lower()
            isos = ns_to_isos.get(ns)
            if not isos:
                continue
            for yr in ("2022", "2023", "2024", "2025", "2026"):
                val = int(r.get(yr) or 0)
                if val <= 0:
                    continue
                for iso in isos:
                    if iso in iso_names:
                        yr_iso[(yr, iso)] += val

        now_ym = datetime.now(timezone.utc).strftime("%Y-%m")
        for (yr, iso), ann_dl in yr_iso.items():
            monthly_avg = ann_dl // 12
            if monthly_avg <= 0:
                continue
            for mo in range(1, 13):
                ym = f"{yr}-{mo:02d}"
                if ym >= now_ym:
                    continue
                key = (ym, iso)
                if key not in records or records[key].get("source") == "xcid_annual_monthly_avg":
                    records[key] = {
                        "month": ym,
                        "iso": iso,
                        "country": iso_names[iso],
                        "downloads_monthly": str(monthly_avg),
                        "source": "xcid_annual_monthly_avg",
                    }

    if LIVE_CSV.exists():
        for r in csv.DictReader(LIVE_CSV.open(encoding="utf-8")):
            ym = (r.get("measured_date_utc") or datetime.now(timezone.utc).strftime("%Y-%m-%d"))[:7]
            iso = r["iso"]
            dl = int(r.get("downloads_30d") or 0)
            records[(ym, iso)] = {
                "month": ym,
                "iso": iso,
                "country": r["country"],
                "downloads_monthly": str(dl),
                "source": "hf_hub_live_30d_api",
            }

    HIST_CSV.parent.mkdir(parents=True, exist_ok=True)
    sorted_rows = sorted(records.values(), key=lambda x: (x["month"], x["iso"]))
    with HIST_CSV.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["month", "iso", "country", "downloads_monthly", "source"])
        w.writeheader()
        w.writerows(sorted_rows)
    print(f"Saved {HIST_CSV} ({len(sorted_rows):,} monthly country-data points)")

    now_utc = datetime.now(timezone.utc)
    now_ym = now_utc.strftime("%Y-%m")
    all_months = sorted({r["month"] for r in sorted_rows})
    # Exclude the current in-progress month from the plotted line so it never shows an artificial partial-month drop
    months = [m for m in all_months if not (m == now_ym and now_utc.day < 28)]
    live_months = sorted({r["month"] for r in sorted_rows if r["source"] == "hf_hub_live_30d_api" and r["month"] in months})
    svg = render_svg(months, records, iso_names, live_months)
    SVG_OUT.parent.mkdir(parents=True, exist_ok=True)
    SVG_OUT.write_text(svg, encoding="utf-8")
    print(f"Generated SVG timeline chart: {SVG_OUT} ({SVG_OUT.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()
