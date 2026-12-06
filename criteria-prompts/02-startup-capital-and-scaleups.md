# Prompt `02` — Dimension 2: Startup Capital — Venture Funding, GDP Intensity & Scaleups (`Weight = 15%`)

[← All Criteria Prompts (`criteria-prompts/README.md`)](README.md) · [← Criterion Discussion in `SCORING-CRITERIA.md`](../SCORING-CRITERIA.md#dimension-2-startup-capital-15--venture-funding-gdp-intensity--scaleups) · [← Mathematical Formula Sheet (`METHODOLOGY.md`)](../METHODOLOGY.md) · [← Master Leaderboard (`README.md`)](../README.md)

- **Scorecard Pillar Weight:** **`15%`** of Overall National AI Score (`Sum of 9 Dimensions = 100%`)
- **Normalization & Scale Architecture:** `55% Log-Damped Absolute Private AI Capital ($B) + 45% Venture-to-GDP Intensity & Scaleup Conversion`
- **Primary Purpose:** Reproducibly acquire raw institutional data, compute the exact `0–100%` dimension score for any country, and extract verified institutions, companies, strategic assets, and SWOT/red-line refinements.

---

## 1. Sub-Indicator Specification & Normalization Anchors (`Sum = 100%` of Dimension `02`)

| Code | Sub-Indicator | Sub-Weight | `0–100%` Normalization Formula & Frontier Ceiling | Primary Auditable Data Sources |
| :---: | :--- | :---: | :--- | :--- |
| `S2.1` | **Annual Private AI Venture Investment ($USD Billions, 2-yr average)** | `35%` | Log Power-Law (`A = $285.9B`, US frontier ceiling) | https://hai.stanford.edu/ai-index |
| `S2.2` | **Private AI Investment as `% of National GDP` (basis points of GDP)** | `25%` | Bounded Linear (`L = 0.01%` GDP, `U = 0.95%` GDP) | https://hai.stanford.edu/ai-index , https://www.imf.org/en/Data |
| `S2.3` | **Newly Funded AI Startups (annual Seed/Series A count, total & per million inhabitants)** | `20%` | 50% Log (`A = 2,000`) + 50% Linear (`U = 25` per million pop.) | https://dealroom.co/ , https://stateofeuropeantech.com/ |
| `S2.4` | **Series B+ Graduation Rate & Active AI Unicorns (`>$1B` valuation with core R&D in country)** | `12%` | Log Power-Law (`A = 250` active AI unicorns) | https://dealroom.co/ , https://pitchbook.com/ |
| `S2.5` | **Domestic Institutional Pension / Sovereign LP Allocation to Venture Capital** | `8%` | Bounded Linear (`L = 0.005%`, `U = 1.50%` of pension/SWF assets) | https://www.oecd.org/finance/private-pensions/ |

---

## 2. Step-by-Step Data Retrieval Checklist

1. Extract `{{COUNTRY_NAME}}` annual private AI investment ($B) and newly funded AI companies from Stanford HAI AI Index Chapter 4 (Economy / Quid data) and regional trackers (`Atomico` Europe, `LAVCA` LATAM, `AVCA` Africa, `Magnitt` MENA, `DealStreetAsia` APAC).
2. Audit `Delaware/London HQ flips`: credit `50%` of unicorn/Series B+ weight when founding team + principal engineering R&D hub (`>=100` AI engineers) reside in `{{COUNTRY_NAME}}` even if parent holding company is offshore.
3. Check whether domestic Series B/C rounds are led by local pension/growth funds or force founder relocation abroad.

---

## 3. Copy-Paste Execution Prompt (Single Country × Criterion `02`)

Replace `{{COUNTRY_NAME}}`, `{{ISO_CODE}}`, `{{POPULATION_MILLIONS}}`, `{{GDP_BILLIONS_USD}}`, and `{{EVAL_YEAR}}` before running in a web-grounded research agent or analyst workflow:

````markdown
You are an empirical AI economist and open-benchmark auditor updating **Dimension 02: Dimension 2: Startup Capital — Venture Funding, GDP Intensity & Scaleups (Weight = 15%)** of the Global AI Nations Scorecard for:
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
1. **Acquire Sub-Indicators (`S2.1`–`S2.5`):** Retrieve the latest verifiable raw figures for `{{COUNTRY_NAME}}` across all 5 sub-indicators listed below:
   - `S2.1` (35%): Annual Private AI Venture Investment ($USD Billions, 2-yr average) — Primary sources: https://hai.stanford.edu/ai-index
   - `S2.2` (25%): Private AI Investment as `% of National GDP` (basis points of GDP) — Primary sources: https://hai.stanford.edu/ai-index , https://www.imf.org/en/Data
   - `S2.3` (20%): Newly Funded AI Startups (annual Seed/Series A count, total & per million inhabitants) — Primary sources: https://dealroom.co/ , https://stateofeuropeantech.com/
   - `S2.4` (12%): Series B+ Graduation Rate & Active AI Unicorns (`>$1B` valuation with core R&D in country) — Primary sources: https://dealroom.co/ , https://pitchbook.com/
   - `S2.5` (8%): Domestic Institutional Pension / Sovereign LP Allocation to Venture Capital — Primary sources: https://www.oecd.org/finance/private-pensions/
2. **Compute Normalized Sub-Scores & Weighted Dimension Score:** Calculate each `0–100%` sub-score (`1` decimal place) and compute the weighted sum `dimension_score_0_100`, plus `weighted_points = dimension_score_0_100 * 0.15`.
3. **Extract Country Ecosystem & SWOT Refinements:**
   - **Linked Key Institutions (`1–3`):** Universities, national labs, HPC centers, or regulators driving this dimension in `{{COUNTRY_NAME}}`.
   - **Linked Key Companies (`1–3`):** Domestic AI labs, unicorns, semiconductor/robotics firms, or industrial adopters driving this dimension.
   - **Strategic Asset / Bottleneck Insight:** Depth of risk capital and late-stage Series B+ scaleup retention (Strength) vs. seed-to-exit leakage, foreign M&A buyouts of crown jewels, or risk-averse bank-loan financing culture (Weakness/Red Line).
   - **One-Sentence Empirical Reflection:** A concise `30–45` word explanation suitable for the bottom `<details>` Scoring Transparency table in `countries/{{ISO_LOWER}}-{{COUNTRY_SLUG}}.md`.

### Required Output Format (Emit Both JSON + Markdown Audit Block)

```json
{
  "iso": "{{ISO_CODE}}",
  "country": "{{COUNTRY_NAME}}",
  "eval_year": {{EVAL_YEAR}},
  "dimension_id": "02",
  "dimension_name": "Dimension 2: Startup Capital — Venture Funding, GDP Intensity & Scaleups",
  "scorecard_weight": 0.15,
  "sub_indicators": {
    "S2.1": {"raw_value": "<number_with_unit>", "source_url": "<https://...>", "year": 2026, "normalized_0_100": 0.0, "weight": "35%"},
    "S2.2": {"raw_value": "<number_with_unit>", "source_url": "<https://...>", "year": 2026, "normalized_0_100": 0.0, "weight": "25%"},
    "S2.3": {"raw_value": "<number_with_unit>", "source_url": "<https://...>", "year": 2026, "normalized_0_100": 0.0, "weight": "20%"},
    "S2.4": {"raw_value": "<number_with_unit>", "source_url": "<https://...>", "year": 2026, "normalized_0_100": 0.0, "weight": "12%"},
    "S2.5": {"raw_value": "<number_with_unit>", "source_url": "<https://...>", "year": 2026, "normalized_0_100": 0.0, "weight": "8%"}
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
