# Prompt `V2-E` — Candidate Criterion E: Network-Layer AI Traffic & Citizen Edge VRAM/NPU Share (`Candidate v2.0 Objective Signal`)

[← All Criteria Prompts (`criteria-prompts/README.md`)](README.md) · [← Signal Discussion in `SCORING-CRITERIA.md`](../SCORING-CRITERIA.md#candidate-e-network-layer-ai-traffic--citizen-edge-hardware-cloudflare-radar--steam-survey) · [← Master Leaderboard (`README.md`)](../README.md)

- **Status:** Candidate `v2.0` Objective Telemetry Signal (Public / API Queryable — Zero Subjective Surveys)
- **What It Captures:** Combines objective ISP/DNS generative-AI traffic share and bot crawl ratios from `Cloudflare Radar` with local workstation `>=12 GB` VRAM GPU and NPU penetration from hardware telemetry.

---

## 1. Objective Data Acquisition Steps

1. Query `Cloudflare Radar API` (`https://developers.cloudflare.com/radar/`) for `location={{ISO_CODE}}` AI service DNS/HTTP traffic trends and AI crawler `crawl-to-refer` ratios.
2. Extract regional/language GPU VRAM distribution (`%` of discrete GPUs with `>=12 GB` VRAM capable of 8B–14B quantized local LLM inference) and NPU-equipped laptop renewal rates from `Steam Hardware Survey` + `StatCounter` / `IDC` PC shipment data.
3. Control for Cloudflare `1.1.1.1` resolver market share per country so ISP-resolver differences do not bias cross-country rankings.

---

## 2. Copy-Paste Acquisition & Scoring Prompt (`V2-E`)

````markdown
You are a quantitative data engineer evaluating **`V2-E` — Candidate Criterion E: Network-Layer AI Traffic & Citizen Edge VRAM/NPU Share** for **{{COUNTRY_NAME}} (`{{ISO_CODE}}`)** in evaluation year **{{EVAL_YEAR}}** (Population: `{{POPULATION_MILLIONS}}M`, Labor Force: `{{LABOR_FORCE_MILLIONS}}M`).

### Strict Data Hygiene Rules
1. Use ONLY publicly queryable telemetry, official APIs, or open repositories specified below—no executive opinion polls.
2. Explicitly adjust for known measurement confounders (VPN traffic hubs, cloud CI/CD data-center runner IPs, domestic search/video platform share in `CN`/`KR`, or clickbait social accounts).
3. Cite exact query URLs, dataset timestamps, and raw numerators/denominators.

### Acquisition Procedure
1. Query `Cloudflare Radar API` (`https://developers.cloudflare.com/radar/`) for `location={{ISO_CODE}}` AI service DNS/HTTP traffic trends and AI crawler `crawl-to-refer` ratios.
2. Extract regional/language GPU VRAM distribution (`%` of discrete GPUs with `>=12 GB` VRAM capable of 8B–14B quantized local LLM inference) and NPU-equipped laptop renewal rates from `Steam Hardware Survey` + `StatCounter` / `IDC` PC shipment data.
3. Control for Cloudflare `1.1.1.1` resolver market share per country so ISP-resolver differences do not bias cross-country rankings.

### Required JSON Output Schema
```json
{
  "iso": "{{ISO_CODE}}",
  "country": "{{COUNTRY_NAME}}",
  "eval_year": {{EVAL_YEAR}},
  "signal_id": "V2-E",
  "signal_name": "Candidate Criterion E: Network-Layer AI Traffic & Citizen Edge VRAM/NPU Share",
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
