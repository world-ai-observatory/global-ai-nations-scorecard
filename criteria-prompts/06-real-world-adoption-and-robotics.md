# Prompt `06` — Dimension 6: Real-World Adoption — Enterprises, Citizens & Physical Robotics (`Weight = 11%`)

[← All Criteria Prompts (`criteria-prompts/README.md`)](README.md) · [← Criterion Discussion in `SCORING-CRITERIA.md`](../SCORING-CRITERIA.md#dimension-6-real-world-adoption-11--enterprises-citizens--physical-robotics) · [← Mathematical Formula Sheet (`METHODOLOGY.md`)](../METHODOLOGY.md) · [← Master Leaderboard (`README.md`)](../README.md)

- **Scorecard Pillar Weight:** **`11%`** of Overall National AI Score (`Sum of 9 Dimensions = 100%`)
- **Normalization & Scale Architecture:** `40% Formal Enterprise AI Uptake + 30% Working-Age Citizen Diffusion + 30% Industrial Robotics Density`
- **Primary Purpose:** Reproducibly acquire raw institutional data, compute the exact `0–100%` dimension score for any country, and extract verified institutions, companies, strategic assets, and SWOT/red-line refinements.

---

## 1. Sub-Indicator Specification & Normalization Anchors (`Sum = 100%` of Dimension `06`)

| Code | Sub-Indicator | Sub-Weight | `0–100%` Normalization Formula & Frontier Ceiling | Primary Auditable Data Sources |
| :---: | :--- | :---: | :--- | :--- |
| `S6.1` | **Enterprise AI Adoption in `10+` Employee Firms (`% of Enterprises` using >=1 AI technology in production)** | `40%` | Bounded Linear (`L = 3.0%`, `U = 50.0%` — Denmark `42%` EU benchmark) | https://ec.europa.eu/eurostat/databrowser/view/isoc_eb_ai/ , https://www.census.gov/hfp/btos/ , https://www.oecd.org/digital/ |
| `S6.2` | **Working-Age Population Generative AI Diffusion (`% of Working-Age Adults` actively using GenAI)** | `30%` | Bounded Linear (`L = 8.0%`, `U = 75.0%` — UAE `73.3%` / SG benchmark) | https://www.microsoft.com/en-us/research/group/ai-economy-institute/ |
| `S6.3` | **Physical Industrial Robotics (`IFR` Operational Robot Density per `10,000` Manufacturing Workers + Annual Installs)** | `30%` | 60% Linear Density (`L = 10`, `U = 1,050` per 10k — KR `#1`) + 40% Log Annual Installs (`A = 290,000` — CN `#1`) | https://ifr.org/worldrobotics/ |

---

## 2. Step-by-Step Data Retrieval Checklist

1. Retrieve the latest official statistical-office enterprise AI adoption rate (`10+` employees) for `{{COUNTRY_NAME}}` (`Eurostat isoc_eb_ai`, `US Census BTOS`, `UK ONS`, `Singapore IMDA`, `Statistics Canada`, `OECD ICT Database`, or `UNCTAD`/`World Bank` enterprise surveys). Note any gap between `250+` large enterprises and `10–49` SMEs!
2. Retrieve working-age citizen GenAI usage % from Microsoft AI Economy Institute *Global AI Diffusion Report* and `Ipsos` / national digital surveys.
3. Retrieve `IFR World Robotics` manufacturing robot density (per `10,000` employees) and annual robot installations for `{{COUNTRY_NAME}}`.

---

## 3. Copy-Paste Execution Prompt (Single Country × Criterion `06`)

Replace `{{COUNTRY_NAME}}`, `{{ISO_CODE}}`, `{{POPULATION_MILLIONS}}`, `{{GDP_BILLIONS_USD}}`, and `{{EVAL_YEAR}}` before running in a web-grounded research agent or analyst workflow:

````markdown
You are an empirical AI economist and open-benchmark auditor updating **Dimension 06: Dimension 6: Real-World Adoption — Enterprises, Citizens & Physical Robotics (Weight = 11%)** of the Global AI Nations Scorecard for:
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
1. **Acquire Sub-Indicators (`S6.1`–`S6.3`):** Retrieve the latest verifiable raw figures for `{{COUNTRY_NAME}}` across all 3 sub-indicators listed below:
   - `S6.1` (40%): Enterprise AI Adoption in `10+` Employee Firms (`% of Enterprises` using >=1 AI technology in production) — Primary sources: https://ec.europa.eu/eurostat/databrowser/view/isoc_eb_ai/ , https://www.census.gov/hfp/btos/ , https://www.oecd.org/digital/
   - `S6.2` (30%): Working-Age Population Generative AI Diffusion (`% of Working-Age Adults` actively using GenAI) — Primary sources: https://www.microsoft.com/en-us/research/group/ai-economy-institute/
   - `S6.3` (30%): Physical Industrial Robotics (`IFR` Operational Robot Density per `10,000` Manufacturing Workers + Annual Installs) — Primary sources: https://ifr.org/worldrobotics/
2. **Compute Normalized Sub-Scores & Weighted Dimension Score:** Calculate each `0–100%` sub-score (`1` decimal place) and compute the weighted sum `dimension_score_0_100`, plus `weighted_points = dimension_score_0_100 * 0.11`.
3. **Extract Country Ecosystem & SWOT Refinements:**
   - **Linked Key Institutions (`1–3`):** Universities, national labs, HPC centers, or regulators driving this dimension in `{{COUNTRY_NAME}}`.
   - **Linked Key Companies (`1–3`):** Domestic AI labs, unicorns, semiconductor/robotics firms, or industrial adopters driving this dimension.
   - **Strategic Asset / Bottleneck Insight:** Broad SME/citizen diffusion or physical factory automation leadership (Strength) vs. K-shaped divide where big banks/telcos adopt AI while micro-SMEs sit below `15%` or pilots stall at `95%` without ROI (Weakness/Threat).
   - **One-Sentence Empirical Reflection:** A concise `30–45` word explanation suitable for the bottom `<details>` Scoring Transparency table in `countries/{{ISO_LOWER}}-{{COUNTRY_SLUG}}.md`.

### Required Output Format (Emit Both JSON + Markdown Audit Block)

```json
{
  "iso": "{{ISO_CODE}}",
  "country": "{{COUNTRY_NAME}}",
  "eval_year": {{EVAL_YEAR}},
  "dimension_id": "06",
  "dimension_name": "Dimension 6: Real-World Adoption — Enterprises, Citizens & Physical Robotics",
  "scorecard_weight": 0.11,
  "sub_indicators": {
    "S6.1": {"raw_value": "<number_with_unit>", "source_url": "<https://...>", "year": 2026, "normalized_0_100": 0.0, "weight": "40%"},
    "S6.2": {"raw_value": "<number_with_unit>", "source_url": "<https://...>", "year": 2026, "normalized_0_100": 0.0, "weight": "30%"},
    "S6.3": {"raw_value": "<number_with_unit>", "source_url": "<https://...>", "year": 2026, "normalized_0_100": 0.0, "weight": "30%"}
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
