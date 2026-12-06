# Prompt `05` — Dimension 5: AI Talent — Elite Researchers, Net Migration & Demographics (`Weight = 8%`)

[← All Criteria Prompts (`criteria-prompts/README.md`)](README.md) · [← Criterion Discussion in `SCORING-CRITERIA.md`](../SCORING-CRITERIA.md#dimension-5-ai-talent-8--elite-researchers-net-migration--demographics) · [← Mathematical Formula Sheet (`METHODOLOGY.md`)](../METHODOLOGY.md) · [← Master Leaderboard (`README.md`)](../README.md)

- **Scorecard Pillar Weight:** **`8%`** of Overall National AI Score (`Sum of 9 Dimensions = 100%`)
- **Normalization & Scale Architecture:** `Per-Capita AI Workforce Concentration + Elite Researcher Retention + Net Migration & Demographic Curve`
- **Primary Purpose:** Reproducibly acquire raw institutional data, compute the exact `0–100%` dimension score for any country, and extract verified institutions, companies, strategic assets, and SWOT/red-line refinements.

---

## 1. Sub-Indicator Specification & Normalization Anchors (`Sum = 100%` of Dimension `05`)

| Code | Sub-Indicator | Sub-Weight | `0–100%` Normalization Formula & Frontier Ceiling | Primary Auditable Data Sources |
| :---: | :--- | :---: | :--- | :--- |
| `S5.1` | **Elite AI Researcher Domestic Retention & Attraction (`MacroPolo` / Top-Conference Author Affiliations)** | `25%` | Bounded Linear (`0–100%` retention + global share of top-tier authors) | https://macropolo.org/digital-projects/the-global-ai-talent-tracker/ |
| `S5.2` | **AI Workforce Concentration (`% of LinkedIn/ICT Workforce` in AI Engineering Roles)** | `25%` | Bounded Linear (`L = 0.15%`, `U = 2.10%` — Israel/Singapore frontier) | https://oecd.ai/en/data , https://economicgraph.linkedin.com/ |
| `S5.3` | **Net Cross-Border AI Talent Migration (`Inflow minus Outflow` per 10,000 AI Workers)** | `20%` | Bounded Linear (`L = -15` net drain -> `0%`, `0` balanced -> `55%`, `U = +25` net gain -> `100%`) | https://oecd.ai/en/data |
| `S5.4` | **Annual Tertiary STEM & ICT Graduate Output (`% of Total Graduates` & per 100k pop.)** | `15%` | Bounded Linear (`L = 14%`, `U = 42%` STEM share) | https://uis.unesco.org/ |
| `S5.5` | **Demographic Workforce Sustainability (`UN Median Age` & 2026–2035 Working-Age Cohort Delta)** | `15%` | Inverted Age Penalty (`<=28y` -> `95%`, `38y` -> `75%`, `45y` -> `45%`, `>=50y` -> `25%`, adjusted for skilled immigration) | https://population.un.org/wpp/ |

---

## 2. Step-by-Step Data Retrieval Checklist

1. Compare undergraduate origin vs. current institutional employment for `{{COUNTRY_NAME}}` researchers at `NeurIPS`/`ICML`/`ICLR` (`MacroPolo` & `OpenAlex` affiliation mobility).
2. Retrieve `OECD.AI` / LinkedIn Economic Graph `AI Talent Concentration` and `Net AI Talent Migration` for `{{COUNTRY_NAME}}`.
3. Record UN World Population Prospects `{{EVAL_YEAR}}` Median Age (in years) and STEM graduate share (`UNESCO UIS`).

---

## 3. Copy-Paste Execution Prompt (Single Country × Criterion `05`)

Replace `{{COUNTRY_NAME}}`, `{{ISO_CODE}}`, `{{POPULATION_MILLIONS}}`, `{{GDP_BILLIONS_USD}}`, and `{{EVAL_YEAR}}` before running in a web-grounded research agent or analyst workflow:

````markdown
You are an empirical AI economist and open-benchmark auditor updating **Dimension 05: Dimension 5: AI Talent — Elite Researchers, Net Migration & Demographics (Weight = 8%)** of the Global AI Nations Scorecard for:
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
1. **Acquire Sub-Indicators (`S5.1`–`S5.5`):** Retrieve the latest verifiable raw figures for `{{COUNTRY_NAME}}` across all 5 sub-indicators listed below:
   - `S5.1` (25%): Elite AI Researcher Domestic Retention & Attraction (`MacroPolo` / Top-Conference Author Affiliations) — Primary sources: https://macropolo.org/digital-projects/the-global-ai-talent-tracker/
   - `S5.2` (25%): AI Workforce Concentration (`% of LinkedIn/ICT Workforce` in AI Engineering Roles) — Primary sources: https://oecd.ai/en/data , https://economicgraph.linkedin.com/
   - `S5.3` (20%): Net Cross-Border AI Talent Migration (`Inflow minus Outflow` per 10,000 AI Workers) — Primary sources: https://oecd.ai/en/data
   - `S5.4` (15%): Annual Tertiary STEM & ICT Graduate Output (`% of Total Graduates` & per 100k pop.) — Primary sources: https://uis.unesco.org/
   - `S5.5` (15%): Demographic Workforce Sustainability (`UN Median Age` & 2026–2035 Working-Age Cohort Delta) — Primary sources: https://population.un.org/wpp/
2. **Compute Normalized Sub-Scores & Weighted Dimension Score:** Calculate each `0–100%` sub-score (`1` decimal place) and compute the weighted sum `dimension_score_0_100`, plus `weighted_points = dimension_score_0_100 * 0.08`.
3. **Extract Country Ecosystem & SWOT Refinements:**
   - **Linked Key Institutions (`1–3`):** Universities, national labs, HPC centers, or regulators driving this dimension in `{{COUNTRY_NAME}}`.
   - **Linked Key Companies (`1–3`):** Domestic AI labs, unicorns, semiconductor/robotics firms, or industrial adopters driving this dimension.
   - **Strategic Asset / Bottleneck Insight:** Net brain-gain magnet status or youthful STEM demographic dividend (Strength) vs. chronic senior-architect brain drain (*Fuga di Cervelli*, *Japa*, US/Gulf wage pull) or rapid workforce aging `>45y` (Weakness/Existential Threat).
   - **One-Sentence Empirical Reflection:** A concise `30–45` word explanation suitable for the bottom `<details>` Scoring Transparency table in `countries/{{ISO_LOWER}}-{{COUNTRY_SLUG}}.md`.

### Required Output Format (Emit Both JSON + Markdown Audit Block)

```json
{
  "iso": "{{ISO_CODE}}",
  "country": "{{COUNTRY_NAME}}",
  "eval_year": {{EVAL_YEAR}},
  "dimension_id": "05",
  "dimension_name": "Dimension 5: AI Talent — Elite Researchers, Net Migration & Demographics",
  "scorecard_weight": 0.08,
  "sub_indicators": {
    "S5.1": {"raw_value": "<number_with_unit>", "source_url": "<https://...>", "year": 2026, "normalized_0_100": 0.0, "weight": "25%"},
    "S5.2": {"raw_value": "<number_with_unit>", "source_url": "<https://...>", "year": 2026, "normalized_0_100": 0.0, "weight": "25%"},
    "S5.3": {"raw_value": "<number_with_unit>", "source_url": "<https://...>", "year": 2026, "normalized_0_100": 0.0, "weight": "20%"},
    "S5.4": {"raw_value": "<number_with_unit>", "source_url": "<https://...>", "year": 2026, "normalized_0_100": 0.0, "weight": "15%"},
    "S5.5": {"raw_value": "<number_with_unit>", "source_url": "<https://...>", "year": 2026, "normalized_0_100": 0.0, "weight": "15%"}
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
