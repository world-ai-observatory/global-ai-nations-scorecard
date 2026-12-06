# Prompt `V2-D` — Candidate Criterion D: Active Open-Data Engagement & Sovereign Language Token Commons (`Candidate v2.0 Objective Signal`)

[← All Criteria Prompts (`criteria-prompts/README.md`)](README.md) · [← Signal Discussion in `SCORING-CRITERIA.md`](../SCORING-CRITERIA.md#candidate-d-active-open-data-engagement--sovereign-token-commons-ourdata-portal-apis-fineweb-2) · [← Master Leaderboard (`README.md`)](../README.md)

- **Status:** Candidate `v2.0` Objective Telemetry Signal (Public / API Queryable — Zero Subjective Surveys)
- **What It Captures:** Evaluates whether public datasets are actually machine-readable (`Parquet`/`JSON`/`CSV`), permissively licensed (`CC0`/`CC-BY`), actively downloaded via APIs, and represented in clean native-language pre-training corpora (`FineWeb-2`).

---

## 1. Objective Data Acquisition Steps

1. Retrieve `{{COUNTRY_NAME}}` Openness & Coverage scores from `Open Data Watch ODIN` (`https://odin.opendatawatch.com/`) and `OECD OURdata Index`.
2. Query the national open-data portal API (`CKAN` `/api/3/action/package_search` or `data.europa.eu` Metadata Quality Assurance `MQA` API) for: (a) `%` of datasets in structured machine-readable formats vs. PDF, (b) `%` under `CC0` / `CC-BY-4.0`, and (c) API/download engagement statistics where exposed.
3. Retrieve deduplicated native-language & country-TLD (`.{{ISO_LOWER}}`) token counts from `Hugging Face FineWeb-2` (`https://huggingface.co/datasets/HuggingFaceFW/fineweb-2`) and national library open AI corpora, divided by native-speaking population.

---

## 2. Copy-Paste Acquisition & Scoring Prompt (`V2-D`)

````markdown
You are a quantitative data engineer evaluating **`V2-D` — Candidate Criterion D: Active Open-Data Engagement & Sovereign Language Token Commons** for **{{COUNTRY_NAME}} (`{{ISO_CODE}}`)** in evaluation year **{{EVAL_YEAR}}** (Population: `{{POPULATION_MILLIONS}}M`, Labor Force: `{{LABOR_FORCE_MILLIONS}}M`).

### Strict Data Hygiene Rules
1. Use ONLY publicly queryable telemetry, official APIs, or open repositories specified below—no executive opinion polls.
2. Explicitly adjust for known measurement confounders (VPN traffic hubs, cloud CI/CD data-center runner IPs, domestic search/video platform share in `CN`/`KR`, or clickbait social accounts).
3. Cite exact query URLs, dataset timestamps, and raw numerators/denominators.

### Acquisition Procedure
1. Retrieve `{{COUNTRY_NAME}}` Openness & Coverage scores from `Open Data Watch ODIN` (`https://odin.opendatawatch.com/`) and `OECD OURdata Index`.
2. Query the national open-data portal API (`CKAN` `/api/3/action/package_search` or `data.europa.eu` Metadata Quality Assurance `MQA` API) for: (a) `%` of datasets in structured machine-readable formats vs. PDF, (b) `%` under `CC0` / `CC-BY-4.0`, and (c) API/download engagement statistics where exposed.
3. Retrieve deduplicated native-language & country-TLD (`.{{ISO_LOWER}}`) token counts from `Hugging Face FineWeb-2` (`https://huggingface.co/datasets/HuggingFaceFW/fineweb-2`) and national library open AI corpora, divided by native-speaking population.

### Required JSON Output Schema
```json
{
  "iso": "{{ISO_CODE}}",
  "country": "{{COUNTRY_NAME}}",
  "eval_year": {{EVAL_YEAR}},
  "signal_id": "V2-D",
  "signal_name": "Candidate Criterion D: Active Open-Data Engagement & Sovereign Language Token Commons",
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
