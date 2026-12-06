# Prompt `09` — Dimension 9: Workforce Skill Multiplier — Per-Capita Human Amplification (`HAIR`) (`Weight = 8%`)

[← All Criteria Prompts (`criteria-prompts/README.md`)](README.md) · [← Criterion Discussion in `SCORING-CRITERIA.md`](../SCORING-CRITERIA.md#dimension-9-workforce-skill-multiplier-8--per-capita-human-amplification-hair) · [← Mathematical Formula Sheet (`METHODOLOGY.md`)](../METHODOLOGY.md) · [← Master Leaderboard (`README.md`)](../README.md)

- **Scorecard Pillar Weight:** **`8%`** of Overall National AI Score (`Sum of 9 Dimensions = 100%`)
- **Normalization & Scale Architecture:** `100% Per-Worker Equal 4 × 25% Composite (Quantitative Literacy + Vocational Mastery + Dev Density + HITL Training)`
- **Primary Purpose:** Reproducibly acquire raw institutional data, compute the exact `0–100%` dimension score for any country, and extract verified institutions, companies, strategic assets, and SWOT/red-line refinements.

---

## 1. Sub-Indicator Specification & Normalization Anchors (`Sum = 100%` of Dimension `09`)

| Code | Sub-Indicator | Sub-Weight | `0–100%` Normalization Formula & Frontier Ceiling | Primary Auditable Data Sources |
| :---: | :--- | :---: | :--- | :--- |
| `S9.1` | **Adult Quantitative & Adaptive Problem-Solving Literacy (`OECD PIAAC` Numeracy / `PISA` Math & Science)** | `25%` | Bounded Linear (`L = 360`, `U = 545` PISA-equivalent points; `PIAAC` `L = 210`, `U = 295`) | https://www.oecd.org/en/about/programmes/piaac.html , https://www.oecd.org/en/about/programmes/pisa.html |
| `S9.2` | **Vocational, Clinical & Precision-Technician Mastery (`Dual VET`, `Meister`, `Monozukuri`, Engineering Technicians %)** | `25%` | Bounded Linear (`0–100%` certified technical/vocational workforce share & quality) | https://www.cedefop.europa.eu/ , https://ilostat.ilo.org/ |
| `S9.3` | **Per-Capita Software & Data Builder Density (`GitHub` Developers & ICT Specialists per `1,000` Workers)** | `25%` | Bounded Linear (`L = 2` devs/1k workers, `U = 95` devs/1k workers) | https://innovationgraph.github.com/ , https://ilostat.ilo.org/ |
| `S9.4` | **Workplace Autonomy & Employer Continuing AI/Digital Upskilling Participation** | `25%` | Bounded Linear (`L = 10%`, `U = 75%` annual adult/workplace training participation) | https://www.worldbank.org/en/publication/human-capital , https://www.oecd.org/skills/ |

---

## 2. Step-by-Step Data Retrieval Checklist

1. Retrieve `{{COUNTRY_NAME}}` latest `OECD PIAAC` adult numeracy/problem-solving and `OECD PISA` mathematics/science mean scores (or `World Bank Harmonized Learning Outcomes` for non-PISA nations).
2. Divide `{{COUNTRY_NAME}}` active GitHub developer count (`GitHub Innovation Graph`) by total labor force (`ILOSTAT` / `World Bank SL.TLF.TOTL.IN`) to compute **exact developers per 1,000 workers** (strictly per-capita!).
3. Assess dual-vocational/shop-floor technician depth (`Facharbeiter`, `HTL`, `Politecnico` technicians, `SkillsFuture`, clinical nursing/radiology rigor) and adult upskilling coverage.

---

## 3. Copy-Paste Execution Prompt (Single Country × Criterion `09`)

Replace `{{COUNTRY_NAME}}`, `{{ISO_CODE}}`, `{{POPULATION_MILLIONS}}`, `{{GDP_BILLIONS_USD}}`, and `{{EVAL_YEAR}}` before running in a web-grounded research agent or analyst workflow:

````markdown
You are an empirical AI economist and open-benchmark auditor updating **Dimension 09: Dimension 9: Workforce Skill Multiplier — Per-Capita Human Amplification (`HAIR`) (Weight = 8%)** of the Global AI Nations Scorecard for:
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
1. **Acquire Sub-Indicators (`S9.1`–`S9.4`):** Retrieve the latest verifiable raw figures for `{{COUNTRY_NAME}}` across all 4 sub-indicators listed below:
   - `S9.1` (25%): Adult Quantitative & Adaptive Problem-Solving Literacy (`OECD PIAAC` Numeracy / `PISA` Math & Science) — Primary sources: https://www.oecd.org/en/about/programmes/piaac.html , https://www.oecd.org/en/about/programmes/pisa.html
   - `S9.2` (25%): Vocational, Clinical & Precision-Technician Mastery (`Dual VET`, `Meister`, `Monozukuri`, Engineering Technicians %) — Primary sources: https://www.cedefop.europa.eu/ , https://ilostat.ilo.org/
   - `S9.3` (25%): Per-Capita Software & Data Builder Density (`GitHub` Developers & ICT Specialists per `1,000` Workers) — Primary sources: https://innovationgraph.github.com/ , https://ilostat.ilo.org/
   - `S9.4` (25%): Workplace Autonomy & Employer Continuing AI/Digital Upskilling Participation — Primary sources: https://www.worldbank.org/en/publication/human-capital , https://www.oecd.org/skills/
2. **Compute Normalized Sub-Scores & Weighted Dimension Score:** Calculate each `0–100%` sub-score (`1` decimal place) and compute the weighted sum `dimension_score_0_100`, plus `weighted_points = dimension_score_0_100 * 0.08`.
3. **Extract Country Ecosystem & SWOT Refinements:**
   - **Linked Key Institutions (`1–3`):** Universities, national labs, HPC centers, or regulators driving this dimension in `{{COUNTRY_NAME}}`.
   - **Linked Key Companies (`1–3`):** Domestic AI labs, unicorns, semiconductor/robotics firms, or industrial adopters driving this dimension.
   - **Strategic Asset / Bottleneck Insight:** High per-worker domain & mathematical rigor enabling human-in-the-loop auditing of AI errors (Strength) vs. severe urban-rural/micro-SME skill polarization where unverified AI outputs cannot be audited by frontline staff (Weakness/Red Line).
   - **One-Sentence Empirical Reflection:** A concise `30–45` word explanation suitable for the bottom `<details>` Scoring Transparency table in `countries/{{ISO_LOWER}}-{{COUNTRY_SLUG}}.md`.

### Required Output Format (Emit Both JSON + Markdown Audit Block)

```json
{
  "iso": "{{ISO_CODE}}",
  "country": "{{COUNTRY_NAME}}",
  "eval_year": {{EVAL_YEAR}},
  "dimension_id": "09",
  "dimension_name": "Dimension 9: Workforce Skill Multiplier — Per-Capita Human Amplification (`HAIR`)",
  "scorecard_weight": 0.08,
  "sub_indicators": {
    "S9.1": {"raw_value": "<number_with_unit>", "source_url": "<https://...>", "year": 2026, "normalized_0_100": 0.0, "weight": "25%"},
    "S9.2": {"raw_value": "<number_with_unit>", "source_url": "<https://...>", "year": 2026, "normalized_0_100": 0.0, "weight": "25%"},
    "S9.3": {"raw_value": "<number_with_unit>", "source_url": "<https://...>", "year": 2026, "normalized_0_100": 0.0, "weight": "25%"},
    "S9.4": {"raw_value": "<number_with_unit>", "source_url": "<https://...>", "year": 2026, "normalized_0_100": 0.0, "weight": "25%"}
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
