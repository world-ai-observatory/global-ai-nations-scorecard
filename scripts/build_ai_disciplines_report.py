#!/usr/bin/env python3
"""
Builds the visual 9-Discipline National Heatmap (images/global-ai-disciplines-by-nation-heatmap.{svg,png}),
generates AI-Disciplines-by-Nation.md, and injects an idempotent cross-link section into README.md.
"""
import csv
import html
import re
import subprocess
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
COUNTRY_CSV = REPO_ROOT / "data" / "telemetry" / "ai-disciplines-by-country.csv"
LEADERS_CSV = REPO_ROOT / "data" / "telemetry" / "ai-disciplines-global-leaders.csv"
SCORECARD_CSV = REPO_ROOT / "data" / "global-ai-nations-scorecard.csv"
OUT_MD = REPO_ROOT / "AI-Disciplines-by-Nation.md"
OUT_SVG = REPO_ROOT / "images" / "global-ai-disciplines-by-nation-heatmap.svg"
OUT_PNG = REPO_ROOT / "images" / "global-ai-disciplines-by-nation-heatmap.png"

FONT = "Inter, -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif"
MONO = "'JetBrains Mono', 'SFMono-Regular', Consolas, 'Liberation Mono', Menlo, monospace"

DISC_COLS = [
    ("llms", "LLMs", "Generative LLMs"),
    ("nlp", "NLP", "Natural Language Processing"),
    ("cv", "Vision", "Computer Vision"),
    ("robotics", "Robot.", "Robotics & Control"),
    ("symbolic", "Symbol.", "Symbolic & Formal Verification"),
    ("ontologies", "Ontol.", "Ontologies & Knowledge Graphs"),
    ("timeseries", "TimeS.", "Time-Series & Forecasting"),
    ("optimization", "Optim.", "Combinatorial Optimization"),
    ("causal", "Causal", "Causal Inference"),
    ("rl", "RL", "Reinforcement Learning"),
    ("gnn", "GNNs", "Graph Neural Networks"),
    ("science_bio", "Sci/Bio", "AI for Science & Biotech"),
    ("medical_ai", "Medical", "Medical & Clinical AI"),
    ("xai_security", "XAI/Sec", "Explainable AI & Security"),
    ("edge_neuro", "Edge/N.", "Edge & Neuromorphic AI"),
]


def cell_color(score: float) -> tuple[str, str]:
    if score >= 92.0:
        return "#065f46", "#ffffff"
    if score >= 82.0:
        return "#059669", "#ffffff"
    if score >= 72.0:
        return "#34d399", "#064e3b"
    if score >= 62.0:
        return "#a7f3d0", "#064e3b"
    if score >= 50.0:
        return "#e0f2fe", "#0c4a6e"
    return "#f1f5f9", "#475569"


def build_heatmap(rows: list[dict]) -> None:
    # Show top 20 single nations by avg_discipline_score + EU-27 Bloc at top of European comparison
    eu = [r for r in rows if r["iso"] == "EU27"]
    singles = sorted([r for r in rows if r["iso"] != "EU27"], key=lambda x: -float(x["avg_discipline_score"]))[:20]
    display = singles[:2] + eu + singles[2:]  # US/CN/EU27 then rest of top 20 (21 rows total)

    w, h = 1800, 1180
    y_start = 204
    row_h = 40
    gap = 3

    col_x0 = 282
    col_w = 72
    col_gap = 4

    header_cells = []
    for i, (_, short_lbl, _) in enumerate(DISC_COLS):
        cx = col_x0 + i * (col_w + col_gap)
        is_neurosym = i in (4, 5, 8, 13)
        fill = "#34d399" if is_neurosym else "#e2e8f0"
        header_cells.append(f'<text x="{cx + col_w / 2:.1f}" y="175" text-anchor="middle" font-family="{MONO}" font-size="11.2" font-weight="800" fill="{fill}">{html.escape(short_lbl)}</text>')

    row_svgs = []
    for idx, r in enumerate(display):
        yy = y_start + idx * (row_h + gap)
        is_eu = r["iso"] == "EU27"
        bg = "#ecfdf5" if is_eu else ("#ffffff" if idx % 2 == 0 else "#f8fafc")
        stroke = "#059669" if is_eu else "#e2e8f0"
        sw = "2.0" if is_eu else "1.0"
        row_svgs.append(f'<rect x="36" y="{yy}" width="1728" height="{row_h}" rx="6" fill="{bg}" stroke="{stroke}" stroke-width="{sw}"/>')

        iso_badge_bg = "#065f46" if is_eu else "#0f172a"
        row_svgs.append(f'<rect x="44" y="{yy + 7}" width="46" height="26" rx="5" fill="{iso_badge_bg}"/>')
        row_svgs.append(f'<text x="67" y="{yy + 24}" text-anchor="middle" font-family="{MONO}" font-size="11" font-weight="800" fill="#ffffff">{html.escape(r["iso"])}</text>')

        cname = "EU-27 Bloc" if is_eu else r["country"]
        row_svgs.append(f'<text x="98" y="{yy + 25}" font-family="{FONT}" font-size="13" font-weight="700" fill="#0f172a">{html.escape(cname[:19])}</text>')

        for i, (key, _, _) in enumerate(DISC_COLS):
            sc = float(r[f"{key}_score"])
            cbg, cfg = cell_color(sc)
            cx = col_x0 + i * (col_w + col_gap)
            row_svgs.append(f'<rect x="{cx}" y="{yy + 5}" width="{col_w}" height="30" rx="5" fill="{cbg}"/>')
            row_svgs.append(f'<text x="{cx + col_w / 2:.1f}" y="{yy + 25}" text-anchor="middle" font-family="{MONO}" font-size="11.5" font-weight="800" fill="{cfg}">{sc:.1f}</text>')

        # Average score & Top RCA Specialization badge on right (x=1428..1756)
        avg_s = float(r["avg_discipline_score"])
        row_svgs.append(f'<text x="1454" y="{yy + 25}" text-anchor="middle" font-family="{MONO}" font-size="12.5" font-weight="800" fill="#0f172a">{avg_s:.1f}</text>')

        rca_disc = r["top_rca_discipline"]
        short_map = {
            "Symbolic & Formal Verification": "Symbolic & Verif.",
            "Ontologies & Knowledge Graphs": "Ontologies & KGs",
            "Combinatorial Optimization": "Optimization",
            "Time-Series & Forecasting": "Time-Series ML",
            "Natural Language Processing": "NLP",
            "Generative LLMs": "Generative LLMs",
            "Computer Vision": "Computer Vision",
            "Robotics & Control": "Robotics & Control",
            "Causal Inference": "Causal Inference",
            "Reinforcement Learning": "Reinforcement ML",
            "Graph Neural Networks": "Graph Neural Nets",
            "AI for Science & Biotech": "AI Science/Biotech",
            "Medical & Clinical AI": "Medical & Clinical",
            "Explainable AI & Security": "XAI & AI Security",
            "Edge & Neuromorphic AI": "Edge/Neuromorphic",
        }
        rca_lbl = f'{short_map.get(rca_disc, rca_disc)} ({float(r["top_rca_value"]):.2f}×)'
        row_svgs.append(f'<rect x="1494" y="{yy + 6}" width="260" height="28" rx="5" fill="#f1f5f9" stroke="#cbd5e1" stroke-width="1"/>')
        row_svgs.append(f'<text x="1624" y="{yy + 24}" text-anchor="middle" font-family="{MONO}" font-size="11" font-weight="700" fill="#1e293b">{html.escape(rca_lbl)}</text>')

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">
  <rect width="{w}" height="{h}" fill="#f8fafc"/>

  <!-- Header -->
  <rect x="36" y="22" width="1728" height="90" rx="10" fill="#0f172a"/>
  <text x="64" y="55" font-family="{MONO}" font-size="13.5" font-weight="700" fill="#34d399" letter-spacing="1.2">WORLD AI OBSERVATORY · LIVE OPENALEX 15-DISCIPLINE NATIONAL SCORING MATRIX (2022–2025)</text>
  <text x="64" y="88" font-family="{FONT}" font-size="24.5" font-weight="800" fill="#ffffff">Who Leads Which AI Discipline? Top 20 Nations &amp; EU-27 Across All 15 Mathematical &amp; Applied Branches of AI</text>
  <rect x="1486" y="40" width="252" height="50" rx="8" fill="#1e293b" stroke="#34d399" stroke-width="1.2"/>
  <text x="1612" y="61" text-anchor="middle" font-family="{MONO}" font-size="11.5" font-weight="700" fill="#34d399">0–100 Log Scale + RCA</text>
  <text x="1612" y="80" text-anchor="middle" font-family="{MONO}" font-size="10.8" fill="#cbd5e1">OpenAlex CS Field 17</text>

  <!-- Column Header Bar -->
  <rect x="36" y="132" width="1728" height="62" rx="9" fill="#1e293b"/>
  <text x="54" y="170" font-family="{MONO}" font-size="12.5" font-weight="700" fill="#e2e8f0">NATION / BLOC</text>
  {chr(10).join(header_cells)}
  <text x="1454" y="170" text-anchor="middle" font-family="{MONO}" font-size="12.5" font-weight="700" fill="#fbbf24">AVG</text>
  <text x="1624" y="170" text-anchor="middle" font-family="{MONO}" font-size="12.5" font-weight="700" fill="#38bdf8">TOP SPECIALIZATION (RCA)</text>

  {chr(10).join(row_svgs)}

  <!-- Bottom Insight Strip -->
  <rect x="36" y="1112" width="1728" height="40" rx="7" fill="#0f172a"/>
  <text x="900" y="1137" text-anchor="middle" font-family="{FONT}" font-size="13.5" font-weight="700" fill="#f8fafc">Key Finding: US &amp; China lead raw LLM &amp; Vision volume — but Germany (#2), France (#3), and the EU-27 Bloc lead globally in Symbolic Verification, Ontologies &amp; Causal AI.</text>

  <!-- SUBTLE-ATTRIBUTION:START -->
  <text x="42" y="1171" font-family="{MONO}" font-size="10.5" fill="#64748b">Open Dataset (CC BY 4.0): World AI Observatory · github.com/world-ai-observatory/global-ai-nations-scorecard</text>
  <text x="1758" y="1171" text-anchor="end" font-family="{MONO}" font-size="10.5" font-weight="600" fill="#475569">ypipe.com · iunera Neuro-Symbolic AI Lab</text>
  <!-- SUBTLE-ATTRIBUTION:END -->
</svg>"""
    OUT_SVG.write_text(svg, encoding="utf-8")
    subprocess.run(["rsvg-convert", "-f", "png", "-o", str(OUT_PNG), str(OUT_SVG)], check=True)
    print(f"Rendered {OUT_PNG.name} ({OUT_PNG.stat().st_size:,} bytes)")


def build_markdown(rows: list[dict], leaders: list[dict]) -> None:
    sc_map = {r["iso"]: r["github_country_report"] for r in csv.DictReader(SCORECARD_CSV.open(encoding="utf-8"))}

    # Build Top-10 per-discipline sections
    by_disc: dict[str, list[dict]] = {}
    for l in leaders:
        by_disc.setdefault(l["discipline_key"], []).append(l)

    disc_blocks = []
    for key, _, full_name in DISC_COLS:
        items = by_disc.get(key, [])
        tlines = [
            f"### {full_name}",
            "",
            "| Global Rank | Nation / Bloc | `2022–2025` Papers | Discipline Score (`0–100`) | Specialization (`RCA`) |",
            "| :---: | :--- | :---: | :---: | :---: |",
        ]
        for it in items:
            iso = it["iso"]
            link = sc_map.get(iso, "")
            cname = f"**[{it['country']}]({link})** (`{iso}`)" if link else f"**{it['country']}** (`{iso}`)"
            tlines.append(
                f"| `{it['rank']}` | {cname} | `{int(it['works_2022_2025']):,}` | **`{float(it['score_0_100']):.1f}`** | `{float(it['rca_specialization']):.2f}×` |"
            )
        disc_blocks.append("\n".join(tlines))

    # Full 52-entity matrix sorted by avg_discipline_score
    sorted_all = sorted(rows, key=lambda x: -float(x["avg_discipline_score"]))
    hdr_cols = " | ".join(short for _, short, _ in DISC_COLS)
    sep_cols = " | ".join(":---:" for _ in DISC_COLS)
    mat_lines = [
        f"| # | Nation / Bloc | Avg | {hdr_cols} | Top Specialization (`RCA`) |",
        f"| :---: | :--- | :---: | {sep_cols} | :--- |",
    ]
    for idx, r in enumerate(sorted_all, 1):
        iso = r["iso"]
        link = sc_map.get(iso, "")
        cname = f"**[{r['country']}]({link})** (`{iso}`)" if link else f"**{r['country']}** (`{iso}`)"
        vals = " | ".join(f"`{float(r[f'{key}_score']):.1f}`" for key, _, _ in DISC_COLS)
        mat_lines.append(
            f"| `{idx}` | {cname} | **`{float(r['avg_discipline_score']):.1f}`** | {vals} | `{r['top_rca_discipline']}` (`{float(r['top_rca_value']):.2f}×`) |"
        )

    md = f"""# 🔬 Global AI Disciplines by Nation (`2022–2025`): Who Leads Each of the 15 Branches of AI?

[← Back to `Global AI Nations Scorecard` (`README.md`)](README.md) · [⚡ AI Compute & Energy Economics](AI-Compute-and-Energy-Economics.md) · [📊 Raw Country Matrix CSV (`52` Nations + EU-27)](data/telemetry/ai-disciplines-by-country.csv) · [🏆 Per-Discipline Leaders CSV](data/telemetry/ai-disciplines-global-leaders.csv) · [📈 2010–2025 Global Trend CSV](data/telemetry/openalex-ai-techniques-2010-2025.csv) · [⚙️ Reproducible Fetcher Script](scripts/fetch_ai_disciplines_by_country.py)

> **📰 Journalist, Ministry & Academic Quick-Cite (`CC BY 4.0` · 100% Live OpenAlex Primary Telemetry):**
> - **Interactive Web Edition (`dofollow`):** **[https://world-ai-observatory.github.io/global-ai-nations-scorecard/AI-Disciplines-by-Nation.html](https://world-ai-observatory.github.io/global-ai-nations-scorecard/AI-Disciplines-by-Nation.html)**
> - **Methodology:** Queries OpenAlex (`2022–2025`, `2,401,186` CS baseline works) across **15 canonical indexed AI disciplines** (`keywords.id`, `topics.id`, `concepts.id`). Each nation receives a **`0–100` log-normalized scale score** (`100.0` = `#1` single nation on that discipline) plus its **Revealed Comparative Advantage (`RCA`)** specialization index (`country discipline share ÷ world discipline share`).
> - **Headline Finding:** While the **US** and **China** lead raw Generative LLM, Computer Vision, and GNN volume, **Germany (`#2` globally)** and **France (`#3` globally)** both outrank China in **Symbolic & Formal Verification**, Germany ranks `#3` in **Ontologies & Knowledge Graphs** and `#5` in **AI for Science/Biotech**, **Medical AI**, and **Explainable AI & Security**, and the **EU-27 Bloc** ranks `#1` globally in **Symbolic Verification**, **Ontologies**, and **Causal Inference**.

![Global AI Disciplines by Nation Heatmap showing 0 to 100 OpenAlex scores across all 15 AI disciplines for the Top 20 nations and EU-27 Bloc](images/global-ai-disciplines-by-nation-heatmap.png)

---

## 1. Full 52-Nation & EU-27 15-Discipline Scoring Matrix (`0–100` Scale)

{chr(10).join(mat_lines)}

---

## 2. Top 10 Nations (+ EU-27 Bloc) per AI Discipline (`2022–2025` OpenAlex Volumes)

{(chr(10) + chr(10) + "---" + chr(10) + chr(10)).join(disc_blocks)}
"""
    OUT_MD.write_text(md, encoding="utf-8")
    print(f"Wrote {OUT_MD.name}")


def link_from_readme() -> None:
    readme = REPO_ROOT / "README.md"
    txt = readme.read_text(encoding="utf-8")
    start = "<!-- AI-DISCIPLINES-BY-NATION:START -->"
    end = "<!-- AI-DISCIPLINES-BY-NATION:END -->"
    block = f"""{start}
## 🔬 New: 15-Discipline National AI Scoring (`2022–2025` Live OpenAlex Breakdown)

Want to see which nations actually lead **Symbolic & Formal Verification**, **Ontologies & Knowledge Graphs**, **Causal Inference**, **Explainable AI & Security**, **AI for Science & Biotech**, **Medical AI**, **Reinforcement Learning**, **Graph Neural Networks**, **Edge/Neuromorphic AI**, **Combinatorial Optimization**, **Time-Series ML**, **Robotics**, **Computer Vision**, **NLP**, and **Generative LLMs** individually?
- **Full 52-Nation + EU-27 Discipline Matrix & Leaderboards:** **[`AI-Disciplines-by-Nation.md`](AI-Disciplines-by-Nation.md)** · [Interactive Web Edition (`dofollow`)](https://world-ai-observatory.github.io/global-ai-nations-scorecard/AI-Disciplines-by-Nation.html) · Raw CSVs: [`data/telemetry/ai-disciplines-by-country.csv`](data/telemetry/ai-disciplines-by-country.csv) & [`data/telemetry/openalex-ai-techniques-2010-2025.csv`](data/telemetry/openalex-ai-techniques-2010-2025.csv).
- **Headline Finding:** **Germany (`#2` globally, `2.70×` RCA)** and **France (`#3` globally, `3.69×` RCA)** both outrank China in **Symbolic & Formal Verification**, while the **EU-27 Bloc** leads globally in Symbolic Verification, Ontologies & Knowledge Graphs, and Causal Inference—the exact neuro-symbolic verification layer required to govern hallucinating LLMs.

![Global AI Disciplines by Nation Heatmap](images/global-ai-disciplines-by-nation-heatmap.png)
{end}"""

    if start in txt and end in txt:
        txt = re.sub(rf"{re.escape(start)}.*?{re.escape(end)}", lambda _: block, txt, flags=re.S)
    else:
        # Insert cleanly before "## 1." or "## Methodology" or append near top summary
        anchor = "\n## 🏆"
        if anchor in txt:
            txt = txt.replace(anchor, f"\n{block}\n\n---{anchor}", 1)
        else:
            txt = txt + "\n\n" + block + "\n"
    readme.write_text(txt, encoding="utf-8")
    print("Updated README.md with AI-Disciplines-by-Nation section.")


def main() -> None:
    rows = list(csv.DictReader(COUNTRY_CSV.open(encoding="utf-8")))
    leaders = list(csv.DictReader(LEADERS_CSV.open(encoding="utf-8")))
    build_heatmap(rows)
    build_markdown(rows, leaders)
    link_from_readme()


if __name__ == "__main__":
    main()
