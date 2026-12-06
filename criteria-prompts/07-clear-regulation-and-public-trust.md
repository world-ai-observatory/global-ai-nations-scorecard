# Prompt `07` — Dimension 7: Clear Regulation — Institutional Readiness Minus Legal Friction (`Weight = 7%`)

[← All Criteria Prompts (`criteria-prompts/README.md`)](README.md) · [← Criterion Discussion in `SCORING-CRITERIA.md`](../SCORING-CRITERIA.md#dimension-7-clear-regulation-7--institutional-readiness-minus-legal-friction) · [← Mathematical Formula Sheet (`METHODOLOGY.md`)](../METHODOLOGY.md) · [← Master Leaderboard (`README.md`)](../README.md)

- **Scorecard Pillar Weight:** **`7%`** of Overall National AI Score (`Sum of 9 Dimensions = 100%`)
- **Normalization & Scale Architecture:** `Government AI Execution & Open-Data Readiness Minus Measured Enterprise Legal-Uncertainty Friction`
- **Primary Purpose:** Reproducibly acquire raw institutional data, compute the exact `0–100%` dimension score for any country, and extract verified institutions, companies, strategic assets, and SWOT/red-line refinements.

---

## 1. Sub-Indicator Specification & Normalization Anchors (`Sum = 100%` of Dimension `07`)

| Code | Sub-Indicator | Sub-Weight | `0–100%` Normalization Formula & Frontier Ceiling | Primary Auditable Data Sources |
| :---: | :--- | :---: | :--- | :--- |
| `S7.1` | **Government AI Readiness & Public Digital Infrastructure (`Oxford Insights` + `IMF AIPI` Government/Digital Pillar)** | `35%` | Bounded Linear (`L = 30`, `U = 90` normalized index points) | https://oxfordinsights.com/ai-readiness/ , https://www.imf.org/en/Topics/imf-and-covid19/AI-Preparedness-Index |
| `S7.2` | **Operational Regulatory Sandboxes & Statutory Training/Deployment Clarity** | `25%` | Bounded Rubric (`0%` unfunded PDF -> `50%` enacted law -> `100%` live sandbox + fast conformity tooling) | https://oecd.ai/en/dashboards/overview |
| `S7.3` | **Inverted Regulatory Friction (`100% minus % of Firms` citing Legal/Liability Uncertainty as Severe AI Barrier)** | `20%` | Inverted Linear (`5%` friction -> `95%` score; `55%` friction -> `25%` score) | https://ec.europa.eu/eurostat , https://www.eib.org/en/publications/eibis |
| `S7.4` | **Open Government Data Reuse (`OECD OURdata` / `ODIN`) & Societal AI Trust (`Ipsos` / `Edelman`)** | `20%` | Bounded Linear (`0–100%` composite of machine-readable open data + public trust) | https://odin.opendatawatch.com/ , https://www.ipsos.com/ |

---

## 2. Step-by-Step Data Retrieval Checklist

1. Pull `{{COUNTRY_NAME}}` score and rank from Oxford Insights *Government AI Readiness Index* and IMF *AI Preparedness Index (`AIPI`)*.
2. Verify whether `{{COUNTRY_NAME}}` operates an **active, funded AI regulatory sandbox** (e.g., `IMDA AI Verify`, `AESIA` Spain, `CNPD` Luxembourg) and clear copyright/data TDM rules—or merely an unfunded strategy document.
3. Check enterprise survey share reporting regulatory/GDPR/AI-Act compliance ambiguity as a deployment blocker, plus `ODIN` open-data openness score.

---

## 3. Copy-Paste Execution Prompt (Single Country × Criterion `07`)

Replace `{{COUNTRY_NAME}}`, `{{ISO_CODE}}`, `{{POPULATION_MILLIONS}}`, `{{GDP_BILLIONS_USD}}`, and `{{EVAL_YEAR}}` before running in a web-grounded research agent or analyst workflow:

````markdown
You are an empirical AI economist and open-benchmark auditor updating **Dimension 07: Dimension 7: Clear Regulation — Institutional Readiness Minus Legal Friction (Weight = 7%)** of the Global AI Nations Scorecard for:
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
1. **Acquire Sub-Indicators (`S7.1`–`S7.4`):** Retrieve the latest verifiable raw figures for `{{COUNTRY_NAME}}` across all 4 sub-indicators listed below:
   - `S7.1` (35%): Government AI Readiness & Public Digital Infrastructure (`Oxford Insights` + `IMF AIPI` Government/Digital Pillar) — Primary sources: https://oxfordinsights.com/ai-readiness/ , https://www.imf.org/en/Topics/imf-and-covid19/AI-Preparedness-Index
   - `S7.2` (25%): Operational Regulatory Sandboxes & Statutory Training/Deployment Clarity — Primary sources: https://oecd.ai/en/dashboards/overview
   - `S7.3` (20%): Inverted Regulatory Friction (`100% minus % of Firms` citing Legal/Liability Uncertainty as Severe AI Barrier) — Primary sources: https://ec.europa.eu/eurostat , https://www.eib.org/en/publications/eibis
   - `S7.4` (20%): Open Government Data Reuse (`OECD OURdata` / `ODIN`) & Societal AI Trust (`Ipsos` / `Edelman`) — Primary sources: https://odin.opendatawatch.com/ , https://www.ipsos.com/
2. **Compute Normalized Sub-Scores & Weighted Dimension Score:** Calculate each `0–100%` sub-score (`1` decimal place) and compute the weighted sum `dimension_score_0_100`, plus `weighted_points = dimension_score_0_100 * 0.07`.
3. **Extract Country Ecosystem & SWOT Refinements:**
   - **Linked Key Institutions (`1–3`):** Universities, national labs, HPC centers, or regulators driving this dimension in `{{COUNTRY_NAME}}`.
   - **Linked Key Companies (`1–3`):** Domestic AI labs, unicorns, semiconductor/robotics firms, or industrial adopters driving this dimension.
   - **Strategic Asset / Bottleneck Insight:** Agile sandboxes, digital state rails (`X-Road`/`UPI`/`Singpass`), and clear TDM/deployment rules (Strength) vs. fragmented multi-regulator overlap or unfunded policy theater (Weakness).
   - **One-Sentence Empirical Reflection:** A concise `30–45` word explanation suitable for the bottom `<details>` Scoring Transparency table in `countries/{{ISO_LOWER}}-{{COUNTRY_SLUG}}.md`.

### Required Output Format (Emit Both JSON + Markdown Audit Block)

```json
{
  "iso": "{{ISO_CODE}}",
  "country": "{{COUNTRY_NAME}}",
  "eval_year": {{EVAL_YEAR}},
  "dimension_id": "07",
  "dimension_name": "Dimension 7: Clear Regulation — Institutional Readiness Minus Legal Friction",
  "scorecard_weight": 0.07,
  "sub_indicators": {
    "S7.1": {"raw_value": "<number_with_unit>", "source_url": "<https://...>", "year": 2026, "normalized_0_100": 0.0, "weight": "35%"},
    "S7.2": {"raw_value": "<number_with_unit>", "source_url": "<https://...>", "year": 2026, "normalized_0_100": 0.0, "weight": "25%"},
    "S7.3": {"raw_value": "<number_with_unit>", "source_url": "<https://...>", "year": 2026, "normalized_0_100": 0.0, "weight": "20%"},
    "S7.4": {"raw_value": "<number_with_unit>", "source_url": "<https://...>", "year": 2026, "normalized_0_100": 0.0, "weight": "20%"}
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
