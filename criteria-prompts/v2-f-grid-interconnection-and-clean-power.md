# Prompt `V2-F` — Candidate Criterion F: Grid Interconnection Queue Velocity & Hourly Clean Power (`Candidate v2.0 Objective Signal`)

[← All Criteria Prompts (`criteria-prompts/README.md`)](README.md) · [← Signal Discussion in `SCORING-CRITERIA.md`](../SCORING-CRITERIA.md#candidate-f-grid-interconnection-queue-speed--hourly-clean-megawatts-ember-entso-e-eia) · [← Master Leaderboard (`README.md`)](../README.md)

- **Status:** Candidate `v2.0` Objective Telemetry Signal (Public / API Queryable — Zero Subjective Surveys)
- **What It Captures:** Measures physical speed (in months) to energize a new `50–100 MW` data center, 24/7 hourly carbon-free electricity (`gCO2/kWh`), and all-in industrial power cost (`$/MWh`).

---

## 1. Objective Data Acquisition Steps

1. Pull trailing-12-month carbon intensity (`gCO2/kWh`), clean baseload share (`hydro + nuclear + geothermal`), and wholesale electricity prices for `{{ISO_CODE}}` from `Ember Open Electricity Data` (`https://ember-climate.org/data/`).
2. Pull high-voltage commercial/data-center grid interconnection wait times (in months) from national TSO queue disclosures (`LBNL Queued Up` in US, `ENTSO-E` / `BNetzA` / `EirGrid` / `TenneT` in Europe, `World Bank B-READY` utility-connection days elsewhere).
3. Pull all-in industrial electricity price (`ct/kWh` incl. grid fees and non-recoverable levies) from `Eurostat nrg_pc_205` / `IEA Energy Prices`.

---

## 2. Copy-Paste Acquisition & Scoring Prompt (`V2-F`)

````markdown
You are a quantitative data engineer evaluating **`V2-F` — Candidate Criterion F: Grid Interconnection Queue Velocity & Hourly Clean Power** for **{{COUNTRY_NAME}} (`{{ISO_CODE}}`)** in evaluation year **{{EVAL_YEAR}}** (Population: `{{POPULATION_MILLIONS}}M`, Labor Force: `{{LABOR_FORCE_MILLIONS}}M`).

### Strict Data Hygiene Rules
1. Use ONLY publicly queryable telemetry, official APIs, or open repositories specified below—no executive opinion polls.
2. Explicitly adjust for known measurement confounders (VPN traffic hubs, cloud CI/CD data-center runner IPs, domestic search/video platform share in `CN`/`KR`, or clickbait social accounts).
3. Cite exact query URLs, dataset timestamps, and raw numerators/denominators.

### Acquisition Procedure
1. Pull trailing-12-month carbon intensity (`gCO2/kWh`), clean baseload share (`hydro + nuclear + geothermal`), and wholesale electricity prices for `{{ISO_CODE}}` from `Ember Open Electricity Data` (`https://ember-climate.org/data/`).
2. Pull high-voltage commercial/data-center grid interconnection wait times (in months) from national TSO queue disclosures (`LBNL Queued Up` in US, `ENTSO-E` / `BNetzA` / `EirGrid` / `TenneT` in Europe, `World Bank B-READY` utility-connection days elsewhere).
3. Pull all-in industrial electricity price (`ct/kWh` incl. grid fees and non-recoverable levies) from `Eurostat nrg_pc_205` / `IEA Energy Prices`.

### Required JSON Output Schema
```json
{
  "iso": "{{ISO_CODE}}",
  "country": "{{COUNTRY_NAME}}",
  "eval_year": {{EVAL_YEAR}},
  "signal_id": "V2-F",
  "signal_name": "Candidate Criterion F: Grid Interconnection Queue Velocity & Hourly Clean Power",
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
