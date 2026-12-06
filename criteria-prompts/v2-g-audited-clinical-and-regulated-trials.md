# Prompt `V2-G` — Candidate Criterion G: Audited Regulated Deployments (`ClinicalTrials.gov` & Safety Clearances) (`Candidate v2.0 Objective Signal`)

[← All Criteria Prompts (`criteria-prompts/README.md`)](README.md) · [← Signal Discussion in `SCORING-CRITERIA.md`](../SCORING-CRITERIA.md#candidate-g-audited-regulated-deployments-clinicaltrialsgov-api--medicalindustrial-clearances) · [← Master Leaderboard (`README.md`)](../README.md)

- **Status:** Candidate `v2.0` Objective Telemetry Signal (Public / API Queryable — Zero Subjective Surveys)
- **What It Captures:** Counts legally audited, IRB-approved clinical AI trials and regulatory-cleared (`FDA SaMD` / `CE-MDR`) high-stakes AI systems per million inhabitants—completely immune to chatbot hype surveys.

---

## 1. Objective Data Acquisition Steps

1. Query `ClinicalTrials.gov REST API v2` (`https://clinicaltrials.gov/api/v2/studies?query.term=%22artificial+intelligence%22+OR+%22machine+learning%22+OR+%22deep+learning%22&filter.geo=...`) filtered by facility country `{{COUNTRY_NAME}}` for interventional/observational studies initiated in `{{EVAL_YEAR - 3}}..{{EVAL_YEAR}}` (cross-checked with `WHO ICTRP`).
2. Count `FDA AI/ML-Enabled Medical Devices` (`510(k)` / `De Novo` / `PMA`) and `CE-MDR` / domestic medical-device clearances attributed to manufacturers headquartered in `{{COUNTRY_NAME}}`.
3. Compute both log-damped total audited deployments and per-million-inhabitant clinical AI trial density.

---

## 2. Copy-Paste Acquisition & Scoring Prompt (`V2-G`)

````markdown
You are a quantitative data engineer evaluating **`V2-G` — Candidate Criterion G: Audited Regulated Deployments (`ClinicalTrials.gov` & Safety Clearances)** for **{{COUNTRY_NAME}} (`{{ISO_CODE}}`)** in evaluation year **{{EVAL_YEAR}}** (Population: `{{POPULATION_MILLIONS}}M`, Labor Force: `{{LABOR_FORCE_MILLIONS}}M`).

### Strict Data Hygiene Rules
1. Use ONLY publicly queryable telemetry, official APIs, or open repositories specified below—no executive opinion polls.
2. Explicitly adjust for known measurement confounders (VPN traffic hubs, cloud CI/CD data-center runner IPs, domestic search/video platform share in `CN`/`KR`, or clickbait social accounts).
3. Cite exact query URLs, dataset timestamps, and raw numerators/denominators.

### Acquisition Procedure
1. Query `ClinicalTrials.gov REST API v2` (`https://clinicaltrials.gov/api/v2/studies?query.term=%22artificial+intelligence%22+OR+%22machine+learning%22+OR+%22deep+learning%22&filter.geo=...`) filtered by facility country `{{COUNTRY_NAME}}` for interventional/observational studies initiated in `{{EVAL_YEAR - 3}}..{{EVAL_YEAR}}` (cross-checked with `WHO ICTRP`).
2. Count `FDA AI/ML-Enabled Medical Devices` (`510(k)` / `De Novo` / `PMA`) and `CE-MDR` / domestic medical-device clearances attributed to manufacturers headquartered in `{{COUNTRY_NAME}}`.
3. Compute both log-damped total audited deployments and per-million-inhabitant clinical AI trial density.

### Required JSON Output Schema
```json
{
  "iso": "{{ISO_CODE}}",
  "country": "{{COUNTRY_NAME}}",
  "eval_year": {{EVAL_YEAR}},
  "signal_id": "V2-G",
  "signal_name": "Candidate Criterion G: Audited Regulated Deployments (`ClinicalTrials.gov` & Safety Clearances)",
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
