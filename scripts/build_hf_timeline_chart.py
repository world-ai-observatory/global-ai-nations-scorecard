#!/usr/bin/env python3
"""
Build the longitudinal monthly Hugging Face Open-Weight Model Downloads timeline (2022-present)
and generate two zero-dependency, razor-sharp SVG charts:
  1. `images/hf-model-downloads-timeline-2022-present.svg` (Total Monthly Downloads)
  2. `images/hf-model-downloads-per-capita-timeline-2022-present.svg` (Downloads per 1,000 Inhabitants)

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
SVG_PC_OUT = REPO / "images" / "hf-model-downloads-per-capita-timeline-2022-present.svg"

sys.path.insert(0, str(REPO / "scripts"))
from fetch_hf_country_exports import FLAGSHIP_ORGS, VOICES_CSV, HF_RE, SKIP_SLUGS

OWNER_ISO_RE = re.compile(r"\(([A-Z]{2})\)")

# Population in millions (UN 2025/2026 estimates) for per-capita normalization
POP_MILLIONS = {
    "US": 342.0, "CN": 1409.0, "IN": 1451.0, "EU27": 449.0, "UK": 69.2,
    "FR": 68.4, "DE": 84.5, "CA": 41.0, "JP": 123.7, "KR": 51.7,
    "IT": 58.9, "ES": 48.6, "NL": 18.0, "SE": 10.6, "CH": 9.0,
    "FI": 5.6, "NO": 5.6, "DK": 6.0, "PL": 36.6, "AT": 9.2,
    "BE": 11.8, "IE": 5.3, "PT": 10.6, "CZ": 10.9, "RO": 19.0,
    "GR": 10.4, "EE": 1.37, "LU": 0.67, "AU": 27.2, "NZ": 5.3,
    "SG": 6.0, "TW": 23.4, "IL": 9.9, "AE": 10.9, "SA": 35.3,
    "QA": 3.0, "TR": 85.4, "ID": 283.5, "VN": 101.0, "MY": 35.6,
    "TH": 71.6, "PH": 115.8, "BR": 212.0, "MX": 130.9, "AR": 45.7,
    "CL": 19.8, "CO": 52.9, "ZA": 64.0, "NG": 232.7, "KE": 56.4,
    "EG": 116.5, "UA": 37.9,
}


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
    if v >= 10:
        return f"{v:.0f}"
    return f"{v:.1f}"


def render_svg(
    months: list[str],
    records: dict,
    iso_names: dict[str, str],
    live_months: list[str],
    per_capita: bool = False,
) -> str:
    W, H = 1240, 620
    ML, MR, MT, MB = 90, 225, 72, 86
    PW = W - ML - MR
    PH = H - MT - MB

    if per_capita:
        top_isos = ["US", "UK", "FI", "FR", "DE", "EU27", "CA", "CN", "KR", "JP"]
        title = "Hugging Face Open-Weight Model Downloads PER CAPITA by Origin Country (2022 – Present)"
        subtitle = "Monthly Downloads per 1,000 Inhabitants (Log Scale · Completed Months Only — Population-Normalized)"
        unit_suffix = "/1k cap/mo"
        y_min_log, y_max_log = 0.0, 4.0  # 1 .. 10,000 downloads per 1,000 inhabitants
        y_exps = (0, 1, 2, 3, 4)
    else:
        top_isos = ["US", "CN", "EU27", "UK", "FR", "DE", "CA", "JP", "KR", "IN"]
        title = "Hugging Face Open-Weight Model Downloads by Origin Country (2022 – Present)"
        subtitle = "Monthly Aggregated Downloads (Log Scale · Completed Months Only — In-Progress Month Excluded)"
        unit_suffix = "/mo"
        y_min_log, y_max_log = 4.0, 9.5  # 10K .. 3B
        y_exps = (4, 5, 6, 7, 8, 9)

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
        "FI": "#38BDF8",
    }

    def x_pos(i: int) -> float:
        return ML + (PW * i / max(len(months) - 1, 1))

    def y_pos(val: float) -> float:
        lv = max(y_min_log, min(y_max_log, math.log10(max(val, 1e-3))))
        return MT + PH - (PH * (lv - y_min_log) / (y_max_log - y_min_log))

    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="Inter, -apple-system, BlinkMacSystemFont, Segoe UI, Roboto, sans-serif">',
        f'  <rect width="{W}" height="{H}" fill="#0F172A" rx="12"/>',
        f'  <rect x="{ML}" y="{MT}" width="{PW}" height="{PH}" fill="#1E293B" stroke="#334155" stroke-width="1"/>',
        f'  <text x="{ML}" y="34" fill="#F8FAFC" font-size="17.5" font-weight="700">{html.escape(title)}</text>',
        f'  <text x="{ML}" y="54" fill="#94A3B8" font-size="12">{html.escape(subtitle)}</text>',
    ]

    for exp in y_exps:
        val = 10 ** exp
        yp = y_pos(val)
        parts.append(f'  <line x1="{ML}" y1="{yp:.1f}" x2="{ML+PW}" y2="{yp:.1f}" stroke="#334155" stroke-dasharray="3,4" stroke-width="1"/>')
        parts.append(f'  <text x="{ML-10}" y="{yp+4:.1f}" fill="#CBD5E1" font-size="11" text-anchor="end">{fmt_num(val)}</text>')

    for i, m in enumerate(months):
        if m.endswith("-01") or m.endswith("-07") or i == len(months) - 1:
            xp = x_pos(i)
            parts.append(f'  <line x1="{xp:.1f}" y1="{MT}" x2="{xp:.1f}" y2="{MT+PH}" stroke="#334155" stroke-dasharray="2,5" stroke-width="0.8"/>')
            parts.append(f'  <text x="{xp:.1f}" y="{MT+PH+20}" fill="#CBD5E1" font-size="10.5" text-anchor="middle">{m}</text>')

    if live_months and live_months[0] in months:
        lx = x_pos(months.index(live_months[0]))
        parts.append(f'  <line x1="{lx:.1f}" y1="{MT}" x2="{lx:.1f}" y2="{MT+PH}" stroke="#F8FAFC" stroke-dasharray="5,4" stroke-width="1.4" opacity="0.8"/>')
        parts.append(f'  <text x="{lx-6:.1f}" y="{MT+18}" fill="#F8FAFC" font-size="10.5" font-weight="600" text-anchor="end">Live Monthly HF API →</text>')

    # Sort legend by latest value descending so it reads cleanly top-to-bottom!
    series_data = []
    for iso in top_isos:
        pts = []
        last_val = 0.0
        pop_k = POP_MILLIONS.get(iso, 50.0) * 1000.0
        for i, m in enumerate(months):
            rec = records.get((m, iso))
            if rec:
                raw_v = float(rec["downloads_monthly"])
                v = (raw_v / pop_k) if per_capita else raw_v
                if v > 0:
                    pts.append(f"{x_pos(i):.1f},{y_pos(v):.1f}")
                    last_val = v
        if pts:
            series_data.append((last_val, iso, pts))

    series_data.sort(key=lambda x: -x[0])
    leg_y = MT + 18
    for last_val, iso, pts in series_data:
        col = palette.get(iso, "#94A3B8")
        sw = "2.8" if iso in ("US", "CN", "EU27", "UK", "FR", "DE", "FI") else "2.0"
        parts.append(f'  <polyline fill="none" stroke="{col}" stroke-width="{sw}" stroke-linejoin="round" points="{" ".join(pts)}"/>')

        cname = html.escape(iso_names.get(iso, iso).split(" (")[0])
        parts.append(f'  <line x1="{ML+PW+16}" y1="{leg_y-4}" x2="{ML+PW+34}" y2="{leg_y-4}" stroke="{col}" stroke-width="3"/>')
        parts.append(f'  <text x="{ML+PW+42}" y="{leg_y}" fill="#F1F5F9" font-size="11.5" font-weight="600">{iso} · {cname}</text>')
        parts.append(f'  <text x="{ML+PW+42}" y="{leg_y+14}" fill="#94A3B8" font-size="10">Latest: {fmt_num(last_val)}{unit_suffix}</text>')
        leg_y += 38

    if per_capita:
        footer1 = "Data Origin: Hugging Face Hub API &amp; XciD/hf-model-downloads-by-origin-2022-2026 · Computation: Monthly org downloads ÷ (UN population / 1,000), log10 scale"
    else:
        footer1 = "Data Origin: Hugging Face Hub API &amp; XciD/hf-model-downloads-by-origin-2022-2026 · Computation: Aggregated monthly org downloads (2022–26: annual/12; live: 30d API), log10 scale"
    parts.append(f'  <text x="{ML}" y="{H-26}" fill="#94A3B8" font-size="10">{footer1}</text>')
    parts.append(f'  <text x="{ML}" y="{H-10}" fill="#38BDF8" font-size="10.5" font-weight="600">World AI Observatory · https://github.com/world-ai-observatory/global-ai-nations-scorecard</text>')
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
                    pop_k = POP_MILLIONS.get(iso, 50.0) * 1000.0
                    records[key] = {
                        "month": ym,
                        "iso": iso,
                        "country": iso_names[iso],
                        "downloads_monthly": str(monthly_avg),
                        "downloads_per_1k_capita": f"{monthly_avg / pop_k:.2f}",
                        "source": "xcid_annual_monthly_avg",
                    }

    if LIVE_CSV.exists():
        for r in csv.DictReader(LIVE_CSV.open(encoding="utf-8")):
            ym = (r.get("measured_date_utc") or datetime.now(timezone.utc).strftime("%Y-%m-%d"))[:7]
            iso = r["iso"]
            dl = int(r.get("downloads_30d") or 0)
            pop_k = POP_MILLIONS.get(iso, 50.0) * 1000.0
            records[(ym, iso)] = {
                "month": ym,
                "iso": iso,
                "country": r["country"],
                "downloads_monthly": str(dl),
                "downloads_per_1k_capita": f"{dl / pop_k:.2f}",
                "source": "hf_hub_live_30d_api",
            }

    # Ensure downloads_per_1k_capita exists on all rows
    for rec in records.values():
        if "downloads_per_1k_capita" not in rec or not rec["downloads_per_1k_capita"]:
            pop_k = POP_MILLIONS.get(rec["iso"], 50.0) * 1000.0
            rec["downloads_per_1k_capita"] = f"{float(rec['downloads_monthly']) / pop_k:.2f}"

    HIST_CSV.parent.mkdir(parents=True, exist_ok=True)
    sorted_rows = sorted(records.values(), key=lambda x: (x["month"], x["iso"]))
    with HIST_CSV.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["month", "iso", "country", "downloads_monthly", "downloads_per_1k_capita", "source"])
        w.writeheader()
        w.writerows(sorted_rows)
    print(f"Saved {HIST_CSV} ({len(sorted_rows):,} monthly country-data points)")

    now_utc = datetime.now(timezone.utc)
    now_ym = now_utc.strftime("%Y-%m")
    all_months = sorted({r["month"] for r in sorted_rows})
    months = [m for m in all_months if not (m == now_ym and now_utc.day < 28)]
    live_months = sorted({r["month"] for r in sorted_rows if r["source"] == "hf_hub_live_30d_api" and r["month"] in months})

    SVG_OUT.write_text(render_svg(months, records, iso_names, live_months, per_capita=False), encoding="utf-8")
    SVG_PC_OUT.write_text(render_svg(months, records, iso_names, live_months, per_capita=True), encoding="utf-8")
    print(f"Generated total chart:      {SVG_OUT} ({SVG_OUT.stat().st_size:,} bytes)")
    print(f"Generated per-capita chart: {SVG_PC_OUT} ({SVG_PC_OUT.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()
