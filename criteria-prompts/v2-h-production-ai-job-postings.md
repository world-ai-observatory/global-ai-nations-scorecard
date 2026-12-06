# Prompt `V2-H` — Candidate Criterion H: Production AI Labor Demand & Skill Wage Premium (`Candidate v2.0 Objective Signal`)

[← All Criteria Prompts (`criteria-prompts/README.md`)](README.md) · [← Signal Discussion in `SCORING-CRITERIA.md`](../SCORING-CRITERIA.md#candidate-h-production-ai-labor-demand-indeed-hiring-lab--oecdai-job-telemetry) · [← Master Leaderboard (`README.md`)](../README.md)

- **Status:** Candidate `v2.0` Objective Telemetry Signal (Public / API Queryable — Zero Subjective Surveys)
- **What It Captures:** Measures the exact percentage of live paid employer job postings requiring production AI engineering or domain-AI deployment skills (`Indeed Hiring Lab`, `OECD.AI / Lightcast`, `LinkedIn`).

---

## 1. Objective Data Acquisition Steps

1. Pull `{{COUNTRY_NAME}}` AI share of total job postings (`%`) from `Indeed Hiring Lab AI Tracker` (`https://github.com/hiring-lab/ai-tracker`) and `OECD.AI Live Data` (`Lightcast` job postings).
2. For countries outside direct Lightcast/Indeed coverage, harmonize using `LinkedIn Economic Graph` *AI Hiring Rate* and *AI Skill Penetration* indexed against OECD overlap countries (`UK`, `DE`, `CA`, `SG`, `BR`, `IN`).
3. Separate **Builder Roles** (`ML Engineer`, `CUDA`/`Robotics`/`MLOps`/`Data Engineer`) from **AI-Augmented Domain Roles** to measure both supply-side creation and demand-side absorption.

---

## 2. Copy-Paste Acquisition & Scoring Prompt (`V2-H`)

````markdown
You are a quantitative data engineer evaluating **`V2-H` — Candidate Criterion H: Production AI Labor Demand & Skill Wage Premium** for **{{COUNTRY_NAME}} (`{{ISO_CODE}}`)** in evaluation year **{{EVAL_YEAR}}** (Population: `{{POPULATION_MILLIONS}}M`, Labor Force: `{{LABOR_FORCE_MILLIONS}}M`).

### Strict Data Hygiene Rules
1. Use ONLY publicly queryable telemetry, official APIs, or open repositories specified below—no executive opinion polls.
2. Explicitly adjust for known measurement confounders (VPN traffic hubs, cloud CI/CD data-center runner IPs, domestic search/video platform share in `CN`/`KR`, or clickbait social accounts).
3. Cite exact query URLs, dataset timestamps, and raw numerators/denominators.

### Acquisition Procedure
1. Pull `{{COUNTRY_NAME}}` AI share of total job postings (`%`) from `Indeed Hiring Lab AI Tracker` (`https://github.com/hiring-lab/ai-tracker`) and `OECD.AI Live Data` (`Lightcast` job postings).
2. For countries outside direct Lightcast/Indeed coverage, harmonize using `LinkedIn Economic Graph` *AI Hiring Rate* and *AI Skill Penetration* indexed against OECD overlap countries (`UK`, `DE`, `CA`, `SG`, `BR`, `IN`).
3. Separate **Builder Roles** (`ML Engineer`, `CUDA`/`Robotics`/`MLOps`/`Data Engineer`) from **AI-Augmented Domain Roles** to measure both supply-side creation and demand-side absorption.

### Required JSON Output Schema
```json
{
  "iso": "{{ISO_CODE}}",
  "country": "{{COUNTRY_NAME}}",
  "eval_year": {{EVAL_YEAR}},
  "signal_id": "V2-H",
  "signal_name": "Candidate Criterion H: Production AI Labor Demand & Skill Wage Premium",
  "raw_metrics": {
    "primary_numerator": 0.0,
    "normalization_denominator": 0.0,
    "per_capita_or_ratio_value": 0.0,
    "yoy_growth_pct": 0.0
  },
  "confounder_adjustments_applied": [
    "..."
  ],
  "normalized_signal_0_100": 0.0,
  "source_urls": [
    "https://..."
  ],
  "swot_and_scorecard_implication": "How this objective signal confirms or challenges {{COUNTRY_NAME}}'s survey-based score..."
}
```
````
