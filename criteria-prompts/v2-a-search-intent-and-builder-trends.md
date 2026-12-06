# Prompt `V2-A` — Candidate Criterion A: Search-Intent & Builder-to-Buzz Topic Velocity (`Candidate v2.0 Objective Signal`)

[← All Criteria Prompts (`criteria-prompts/README.md`)](README.md) · [← Signal Discussion in `SCORING-CRITERIA.md`](../SCORING-CRITERIA.md#candidate-a-search-intent--builder-topic-velocity-google-trends-search-volume--wikipedia-apis) · [← Master Leaderboard (`README.md`)](../README.md)

- **Status:** Candidate `v2.0` Objective Telemetry Signal (Public / API Queryable — Zero Subjective Surveys)
- **What It Captures:** Measures real-time developer vs. passive consumer search momentum per 100k internet users across `Google Trends` Knowledge Graph Topic MIDs, monthly search-volume buckets, `Baidu`/`Naver` equivalents, and zero-ad-bias `Wikimedia REST Pageviews`.

---

## 1. Objective Data Acquisition Steps

1. Query Google Trends API (or `pytrends` / Trends Explore CSV) for `geo={{ISO_CODE}}` over trailing `12 months` comparing **Builder Basket** (`PyTorch`, `ONNX`, `CUDA`, `Retrieval-augmented generation`, `Model Context Protocol`, `llama.cpp`, `Hugging Face`) vs. **Consumer Buzz Basket** (`ChatGPT`, `Gemini`, `AI image generator`).
2. Pull monthly absolute search volume from Google Ads Keyword Planner (adjusted by StatCounter domestic Google Search share—supplementing with `Baidu Index` for `CN` and `Naver DataLab` for `KR`) and divide by `ITU` internet-using population (`per 100k internet users`).
3. Cross-check against Wikimedia Analytics REST API (`https://wikimedia.org/api/rest_v1/metrics/pageviews/top-by-country/{{ISO_CODE}}/all-access/...`) on technical ML/CS articles to strip VPN/ad-bot distortion.

---

## 2. Copy-Paste Acquisition & Scoring Prompt (`V2-A`)

````markdown
You are a quantitative data engineer evaluating **`V2-A` — Candidate Criterion A: Search-Intent & Builder-to-Buzz Topic Velocity** for **{{COUNTRY_NAME}} (`{{ISO_CODE}}`)** in evaluation year **{{EVAL_YEAR}}** (Population: `{{POPULATION_MILLIONS}}M`, Labor Force: `{{LABOR_FORCE_MILLIONS}}M`).

### Strict Data Hygiene Rules
1. Use ONLY publicly queryable telemetry, official APIs, or open repositories specified below—no executive opinion polls.
2. Explicitly adjust for known measurement confounders (VPN traffic hubs, cloud CI/CD data-center runner IPs, domestic search/video platform share in `CN`/`KR`, or clickbait social accounts).
3. Cite exact query URLs, dataset timestamps, and raw numerators/denominators.

### Acquisition Procedure
1. Query Google Trends API (or `pytrends` / Trends Explore CSV) for `geo={{ISO_CODE}}` over trailing `12 months` comparing **Builder Basket** (`PyTorch`, `ONNX`, `CUDA`, `Retrieval-augmented generation`, `Model Context Protocol`, `llama.cpp`, `Hugging Face`) vs. **Consumer Buzz Basket** (`ChatGPT`, `Gemini`, `AI image generator`).
2. Pull monthly absolute search volume from Google Ads Keyword Planner (adjusted by StatCounter domestic Google Search share—supplementing with `Baidu Index` for `CN` and `Naver DataLab` for `KR`) and divide by `ITU` internet-using population (`per 100k internet users`).
3. Cross-check against Wikimedia Analytics REST API (`https://wikimedia.org/api/rest_v1/metrics/pageviews/top-by-country/{{ISO_CODE}}/all-access/...`) on technical ML/CS articles to strip VPN/ad-bot distortion.

### Required JSON Output Schema
```json
{
  "iso": "{{ISO_CODE}}",
  "country": "{{COUNTRY_NAME}}",
  "eval_year": {{EVAL_YEAR}},
  "signal_id": "V2-A",
  "signal_name": "Candidate Criterion A: Search-Intent & Builder-to-Buzz Topic Velocity",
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
