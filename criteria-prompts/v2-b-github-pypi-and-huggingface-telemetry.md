# Prompt `V2-B` — Candidate Criterion B: Live Open-Source Builder & `PyPI`/`Hugging Face` Execution (`Candidate v2.0 Objective Signal`)

[← All Criteria Prompts (`criteria-prompts/README.md`)](README.md) · [← Signal Discussion in `SCORING-CRITERIA.md`](../SCORING-CRITERIA.md#candidate-b-live-open-source-builder--package-execution-github-hugging-face--pypi-bigquery) · [← Master Leaderboard (`README.md`)](../README.md)

- **Status:** Candidate `v2.0` Objective Telemetry Signal (Public / API Queryable — Zero Subjective Surveys)
- **What It Captures:** Quantifies hands-on code execution via quality-gated GitHub AI repositories (`>=25` stars), `GitHub Innovation Graph` quarterly git pushes, `Hugging Face Hub` model/dataset uploads, and workstation-filtered `PyPI` BigQuery ML package downloads.

---

## 1. Objective Data Acquisition Steps

1. Fetch `{{ISO_CODE}}` rows from `https://github.com/github/innovationgraph` (`developers.csv`, `git_pushes.csv`, `repositories.csv`) and normalize per `100,000` labor-force participants.
2. Run BigQuery query against `bigquery-public-data.pypi.file_downloads` for `project IN ('torch', 'transformers', 'onnxruntime', 'vllm', 'llama-cpp-python', 'z3-solver')` WHERE `country_code = '{{ISO_CODE}}'` AND filter `details.system.name IN ('Darwin', 'Windows')` (or residential/university ASNs) to exclude automated cloud CI/CD Linux container skew.
3. Query `https://huggingface.co/api/models` and `datasets` attributed to verified universities and domestic AI companies in `{{COUNTRY_NAME}}`, recording total downloads and `>=25`-star GitHub repos.

---

## 2. Copy-Paste Acquisition & Scoring Prompt (`V2-B`)

````markdown
You are a quantitative data engineer evaluating **`V2-B` — Candidate Criterion B: Live Open-Source Builder & `PyPI`/`Hugging Face` Execution** for **{{COUNTRY_NAME}} (`{{ISO_CODE}}`)** in evaluation year **{{EVAL_YEAR}}** (Population: `{{POPULATION_MILLIONS}}M`, Labor Force: `{{LABOR_FORCE_MILLIONS}}M`).

### Strict Data Hygiene Rules
1. Use ONLY publicly queryable telemetry, official APIs, or open repositories specified below—no executive opinion polls.
2. Explicitly adjust for known measurement confounders (VPN traffic hubs, cloud CI/CD data-center runner IPs, domestic search/video platform share in `CN`/`KR`, or clickbait social accounts).
3. Cite exact query URLs, dataset timestamps, and raw numerators/denominators.

### Acquisition Procedure
1. Fetch `{{ISO_CODE}}` rows from `https://github.com/github/innovationgraph` (`developers.csv`, `git_pushes.csv`, `repositories.csv`) and normalize per `100,000` labor-force participants.
2. Run BigQuery query against `bigquery-public-data.pypi.file_downloads` for `project IN ('torch', 'transformers', 'onnxruntime', 'vllm', 'llama-cpp-python', 'z3-solver')` WHERE `country_code = '{{ISO_CODE}}'` AND filter `details.system.name IN ('Darwin', 'Windows')` (or residential/university ASNs) to exclude automated cloud CI/CD Linux container skew.
3. Query `https://huggingface.co/api/models` and `datasets` attributed to verified universities and domestic AI companies in `{{COUNTRY_NAME}}`, recording total downloads and `>=25`-star GitHub repos.

### Required JSON Output Schema
```json
{
  "iso": "{{ISO_CODE}}",
  "country": "{{COUNTRY_NAME}}",
  "eval_year": {{EVAL_YEAR}},
  "signal_id": "V2-B",
  "signal_name": "Candidate Criterion B: Live Open-Source Builder & `PyPI`/`Hugging Face` Execution",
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
