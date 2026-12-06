# Prompt `V2-C` — Candidate Criterion C: Technical AI Influencer, Maintainer & Educator Reach (`Candidate v2.0 Objective Signal`)

[← All Criteria Prompts (`criteria-prompts/README.md`)](README.md) · [← Signal Discussion in `SCORING-CRITERIA.md`](../SCORING-CRITERIA.md#candidate-c-technical-ai-influencer--educator-reach-youtube-api-github-openalex) · [← Master Leaderboard (`README.md`)](../README.md)

- **Status:** Candidate `v2.0` Objective Telemetry Signal (Public / API Queryable — Zero Subjective Surveys)
- **What It Captures:** Measures domestic peer-to-peer technical AI upskilling bandwidth via the verified audience reach and engagement of `{{COUNTRY_NAME}}`'s top 25 technical educators, open-source maintainers, and researchers who pass a strict code/paper substance gate.

---

## 1. Objective Data Acquisition Steps

1. Start from `https://github.com/world-ai-observatory/global-ai-voices` (`Global-AI-Voices-{{COUNTRY_SLUG}}.md`), `GitHub REST API` (`https://api.github.com/search/users` top-starred ML authors by location), `OpenAlex` (`https://api.openalex.org/authors` top-cited AI researchers based in `{{ISO_CODE}}`), and `YouTube Data API v3` technical AI channels tagged with `country = {{ISO_CODE}}`.
2. Apply the **Mandatory Technical Substance Gate**: retain ONLY voices with >=1 verifiable public GitHub code repository (`>=50` stars), peer-reviewed `OpenAlex`/`arXiv` AI paper, university course, or engineering architecture blog (exclude generic 'AI side-hustle / news-aggregator' accounts).
3. Query `YouTube Data API v3` (`subscriberCount`, `viewCount` on technical tutorials; `Bilibili` for `CN`), `GitHub REST API` (`followers`), and `OpenAlex` (`cited_by_count`), computing log-damped total reach + reach per million citizens.

---

## 2. Copy-Paste Acquisition & Scoring Prompt (`V2-C`)

````markdown
You are a quantitative data engineer evaluating **`V2-C` — Candidate Criterion C: Technical AI Influencer, Maintainer & Educator Reach** for **{{COUNTRY_NAME}} (`{{ISO_CODE}}`)** in evaluation year **{{EVAL_YEAR}}** (Population: `{{POPULATION_MILLIONS}}M`, Labor Force: `{{LABOR_FORCE_MILLIONS}}M`).

### Strict Data Hygiene Rules
1. Use ONLY publicly queryable telemetry, official APIs, or open repositories specified below—no executive opinion polls.
2. Explicitly adjust for known measurement confounders (VPN traffic hubs, cloud CI/CD data-center runner IPs, domestic search/video platform share in `CN`/`KR`, or clickbait social accounts).
3. Cite exact query URLs, dataset timestamps, and raw numerators/denominators.

### Acquisition Procedure
1. Start from `https://github.com/world-ai-observatory/global-ai-voices` (`Global-AI-Voices-{{COUNTRY_SLUG}}.md`), `GitHub REST API` (`https://api.github.com/search/users` top-starred ML authors by location), `OpenAlex` (`https://api.openalex.org/authors` top-cited AI researchers based in `{{ISO_CODE}}`), and `YouTube Data API v3` technical AI channels tagged with `country = {{ISO_CODE}}`.
2. Apply the **Mandatory Technical Substance Gate**: retain ONLY voices with >=1 verifiable public GitHub code repository (`>=50` stars), peer-reviewed `OpenAlex`/`arXiv` AI paper, university course, or engineering architecture blog (exclude generic 'AI side-hustle / news-aggregator' accounts).
3. Query `YouTube Data API v3` (`subscriberCount`, `viewCount` on technical tutorials; `Bilibili` for `CN`), `GitHub REST API` (`followers`), and `OpenAlex` (`cited_by_count`), computing log-damped total reach + reach per million citizens.

### Required JSON Output Schema
```json
{
  "iso": "{{ISO_CODE}}",
  "country": "{{COUNTRY_NAME}}",
  "eval_year": {{EVAL_YEAR}},
  "signal_id": "V2-C",
  "signal_name": "Candidate Criterion C: Technical AI Influencer, Maintainer & Educator Reach",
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
