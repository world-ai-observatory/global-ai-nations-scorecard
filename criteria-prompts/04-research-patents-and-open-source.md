# Prompt `04` — Dimension 4: Research & Code — High-Impact Papers, WIPO Patents & Open Source (`Weight = 12%`)

[← All Criteria Prompts (`criteria-prompts/README.md`)](README.md) · [← Criterion Discussion in `SCORING-CRITERIA.md`](../SCORING-CRITERIA.md#dimension-4-research--code-12--high-impact-papers-wipo-patents--open-source) · [← Mathematical Formula Sheet (`METHODOLOGY.md`)](../METHODOLOGY.md) · [← Master Leaderboard (`README.md`)](../README.md)

- **Scorecard Pillar Weight:** **`12%`** of Overall National AI Score (`Sum of 9 Dimensions = 100%`)
- **Normalization & Scale Architecture:** `55% Log-Scale Scientific, Patent & Code Output + 45% Top-Citation Quality & Per-Capita R&D Intensity`
- **Primary Purpose:** Reproducibly acquire raw institutional data, compute the exact `0–100%` dimension score for any country, and extract verified institutions, companies, strategic assets, and SWOT/red-line refinements.

---

## 1. Sub-Indicator Specification & Normalization Anchors (`Sum = 100%` of Dimension `04`)

| Code | Sub-Indicator | Sub-Weight | `0–100%` Normalization Formula & Frontier Ceiling | Primary Auditable Data Sources |
| :---: | :--- | :---: | :--- | :--- |
| `S4.1` | **Peer-Reviewed AI Publications & Top-10% Citation Impact (`OECD.AI` / `Scopus` / `OpenAlex`)** | `30%` | 50% Log Volume (`A = 120k` papers/yr) + 50% Top-10% Field-Weighted Citation Share | https://oecd.ai/en/data , https://openalex.org/ |
| `S4.2` | **Granted AI Patents (`WIPO` PCT/Triadic & National Granted Patents, total & per 100k pop.)** | `25%` | 55% Log Total (`A = 50,000/yr`) + 45% Per-100k Linear (`U = 25` per 100k) | https://www.wipo.int/ipstats/ |
| `S4.3` | **Open-Source Developer Population & AI Repo Contributions (`GitHub Innovation Graph` / `Octoverse`)** | `25%` | 55% Log Total Devs (`A = 35M`) + 45% Git Pushes per 100k Pop. | https://innovationgraph.github.com/ |
| `S4.4` | **National R&D Expenditure Intensity (`GERD` as `% of GDP`)** | `20%` | Bounded Linear (`L = 0.20%` GDP, `U = 5.20%` GDP) | https://data.oecd.org/rd/gross-domestic-spending-on-r-d.htm , https://uis.unesco.org/ |

---

## 2. Step-by-Step Data Retrieval Checklist

1. Pull `{{COUNTRY_NAME}}` AI publication counts and top-10% most-cited share from `OECD.AI` / `OpenAlex` (`concepts.id:C154945302`, `authorships.institutions.country_code:{{ISO_CODE}}`).
2. Pull WIPO Patent Landscape Report on Generative/Core AI & PCT filings for `{{COUNTRY_NAME}}` (distinguishing international PCT/triadic patents from subsidized domestic-only utility filings).
3. Pull developer headcount, YoY developer growth %, and quarterly public git pushes for `{{ISO_CODE}}` from GitHub Innovation Graph (`economies.csv`) + UNESCO/OECD `GERD % of GDP`.

---

## 3. Copy-Paste Execution Prompt (Single Country × Criterion `04`)

Replace `{{COUNTRY_NAME}}`, `{{ISO_CODE}}`, `{{POPULATION_MILLIONS}}`, `{{GDP_BILLIONS_USD}}`, and `{{EVAL_YEAR}}` before running in a web-grounded research agent or analyst workflow:

````markdown
You are an empirical AI economist and open-benchmark auditor updating **Dimension 04: Dimension 4: Research & Code — High-Impact Papers, WIPO Patents & Open Source (Weight = 12%)** of the Global AI Nations Scorecard for:
- **Country:** {{COUNTRY_NAME}} (`{{ISO_CODE}}`)
- **Population:** {{POPULATION_MILLIONS}} million · **Nominal GDP:** ${{GDP_BILLIONS_USD}}B USD
- **Evaluation Year:** {{EVAL_YEAR}}

### Strict Non-Hallucination & Attribution Rules
1. **Zero Fabricated Numbers:** Every raw metric MUST cite an exact primary institutional report, database table, or API endpoint URL plus its publication/reference year. If an official series does not cover `{{COUNTRY_NAME}}`, document the exact regional statistical fallback (`World Bank`, `UNESCO`, `ITU`, `UNCTAD`) rather than guessing.
2. **Apply Exact Normalization Formulas:**
   - **Bounded Linear:** `score = clip(0, 100, ((x - L) / (U - L)) * 100)`
   - **Log Power-Law Scale:** `score = min(100, (ln(1 + x) / ln(1 + A)) * 100)`
   - **Inverted Cost / Friction:** `score_inv = 100 - clip(0, 100, ((x - L) / (U - L)) * 100)`
3. **Link Every Named Entity:** Every university, national lab, supercomputer, government agency, startup, or enterprise mentioned MUST include its official canonical `https://...` URL.

### Tasks to Execute
1. **Acquire Sub-Indicators (`S4.1`–`S4.4`):** Retrieve the latest verifiable raw figures for `{{COUNTRY_NAME}}` across all 4 sub-indicators listed below:
   - `S4.1` (30%): Peer-Reviewed AI Publications & Top-10% Citation Impact (`OECD.AI` / `Scopus` / `OpenAlex`) — Primary sources: https://oecd.ai/en/data , https://openalex.org/
   - `S4.2` (25%): Granted AI Patents (`WIPO` PCT/Triadic & National Granted Patents, total & per 100k pop.) — Primary sources: https://www.wipo.int/ipstats/
   - `S4.3` (25%): Open-Source Developer Population & AI Repo Contributions (`GitHub Innovation Graph` / `Octoverse`) — Primary sources: https://innovationgraph.github.com/
   - `S4.4` (20%): National R&D Expenditure Intensity (`GERD` as `% of GDP`) — Primary sources: https://data.oecd.org/rd/gross-domestic-spending-on-r-d.htm , https://uis.unesco.org/
2. **Compute Normalized Sub-Scores & Weighted Dimension Score:** Calculate each `0–100%` sub-score (`1` decimal place) and compute the weighted sum `dimension_score_0_100`, plus `weighted_points = dimension_score_0_100 * 0.12`.
3. **Extract Country Ecosystem & SWOT Refinements:**
   - **Linked Key Institutions (`1–3`):** Universities, national labs, HPC centers, or regulators driving this dimension in `{{COUNTRY_NAME}}`.
   - **Linked Key Companies (`1–3`):** Domestic AI labs, unicorns, semiconductor/robotics firms, or industrial adopters driving this dimension.
   - **Strategic Asset / Bottleneck Insight:** Foundational theoretical/algorithmic breakthroughs, open-source developer momentum, and R&D `% GDP` commitment (Strength) vs. academic-to-commercial valley of death or low `<1%` GDP R&D spending (Weakness).
   - **One-Sentence Empirical Reflection:** A concise `30–45` word explanation suitable for the bottom `<details>` Scoring Transparency table in `countries/{{ISO_LOWER}}-{{COUNTRY_SLUG}}.md`.

### Required Output Format (Emit Both JSON + Markdown Audit Block)

```json
{
  "iso": "{{ISO_CODE}}",
  "country": "{{COUNTRY_NAME}}",
  "eval_year": {{EVAL_YEAR}},
  "dimension_id": "04",
  "dimension_name": "Dimension 4: Research & Code — High-Impact Papers, WIPO Patents & Open Source",
  "scorecard_weight": 0.12,
  "sub_indicators": {
    "S4.1": {"raw_value": "<number_with_unit>", "source_url": "<https://...>", "year": 2026, "normalized_0_100": 0.0, "weight": "30%"},
    "S4.2": {"raw_value": "<number_with_unit>", "source_url": "<https://...>", "year": 2026, "normalized_0_100": 0.0, "weight": "25%"},
    "S4.3": {"raw_value": "<number_with_unit>", "source_url": "<https://...>", "year": 2026, "normalized_0_100": 0.0, "weight": "25%"},
    "S4.4": {"raw_value": "<number_with_unit>", "source_url": "<https://...>", "year": 2026, "normalized_0_100": 0.0, "weight": "20%"}
  },
  "dimension_score_0_100": 0.0,
  "weighted_points_contribution": 0.00,
  "linked_institutions": [
    {"name": "...", "url": "https://...", "role": "..."}
  ],
  "linked_companies": [
    {"name": "...", "url": "https://...", "role": "..."}
  ],
  "swot_delta": {
    "strength_or_asset": "...",
    "weakness_or_bottleneck": "...",
    "red_line_candidate": "..."
  },
  "country_table_reflection_sentence": "..."
}
```
````
