# Prompt `08` — Dimension 8: Next-Gen & Edge AI — Post-LLM Verification, NPUs & Power Prices (`Weight = 10%`)

[← All Criteria Prompts (`criteria-prompts/README.md`)](README.md) · [← Criterion Discussion in `SCORING-CRITERIA.md`](../SCORING-CRITERIA.md#dimension-8-next-gen--edge-ai-10--post-llm-verification-npus--power-prices) · [← Mathematical Formula Sheet (`METHODOLOGY.md`)](../METHODOLOGY.md) · [← Master Leaderboard (`README.md`)](../README.md)

- **Scorecard Pillar Weight:** **`10%`** of Overall National AI Score (`Sum of 9 Dimensions = 100%`)
- **Normalization & Scale Architecture:** `FAIRI Post-LLM Composite: Neuro-Symbolic/Formal Verification + Edge NPU/Robotics + Inverted Industrial Electricity Cost`
- **Primary Purpose:** Reproducibly acquire raw institutional data, compute the exact `0–100%` dimension score for any country, and extract verified institutions, companies, strategic assets, and SWOT/red-line refinements.

---

## 1. Sub-Indicator Specification & Normalization Anchors (`Sum = 100%` of Dimension `08`)

| Code | Sub-Indicator | Sub-Weight | `0–100%` Normalization Formula & Frontier Ceiling | Primary Auditable Data Sources |
| :---: | :--- | :---: | :--- | :--- |
| `S8.1` | **Neuro-Symbolic AI, Formal Verification (`Lean 4`, `SMT`/`Z3`, Model Checking) & Causal/Tabular Foundation R&D** | `30%` | Bounded Linear (`0–100%` output & adoption of verifiable/beyond-LLM architectures) | https://openalex.org/ , https://github.com/neurosymbolic-ai/frameworks-and-architectures |
| `S8.2` | **Low-Power Edge AI Silicon, NPU, Neuromorphic & Photonic Hardware Design (`<15W` inference)** | `25%` | Bounded Linear (`0–100%` domestic NPU/MCU/neuromorphic/photonic R&D & tape-outs) | https://mlcommons.org/benchmarks/inference-tiny/ , https://github.com/world-ai-observatory/cpu-and-npu-edge-ai |
| `S8.3` | **Embodied Physical AI, Sim-to-Real Robotics & Harsh-Environment Edge Autonomy** | `25%` | Bounded Linear (`0–100%` commercial autonomous mining/defense/humanoid/cobot deployments) | https://ifr.org/ |
| `S8.4` | **Inverted Industrial Electricity Price (`USD ct/kWh` all-in industrial tariff)** | `20%` | Inverted Linear (`<=3 ct/kWh` -> `95%`; `10 ct/kWh` -> `70%`; `23 ct/kWh` -> `32%`; `>=32 ct/kWh` -> `10%`) | https://ec.europa.eu/eurostat/databrowser/view/nrg_pc_205/ , https://www.iea.org/ , https://www.globalpetrolprices.com/electricity_prices/ |

---

## 2. Step-by-Step Data Retrieval Checklist

1. Audit `{{COUNTRY_NAME}}` research labs and startups working on neuro-symbolic AI, formal verification (`Lean 4`, `Coq`/`Rocq`, `ProbLog`, `SMT`), state-space/xLSTM models, model compression/quantization (`GPTQ`/tensor networks), and tabular foundation models (`TabPFN`).
2. Audit domestic low-power NPU/MCU/edge silicon (`Arm`, `Hailo`, `FuriosaAI`, `Rebellions`, `Axelera`, `STM32`, `Infineon`, `NXP`, `IMEC`) and physical robotics (`cobots`, `humanoids`, `autonomous mining/maritime/UAV`).
3. Look up `{{COUNTRY_NAME}}` all-in industrial electricity tariff (`USD ct/kWh` or `EUR/MWh` incl. grid fees/taxes) for medium/large industrial consumers.

---

## 3. Copy-Paste Execution Prompt (Single Country × Criterion `08`)

Replace `{{COUNTRY_NAME}}`, `{{ISO_CODE}}`, `{{POPULATION_MILLIONS}}`, `{{GDP_BILLIONS_USD}}`, and `{{EVAL_YEAR}}` before running in a web-grounded research agent or analyst workflow:

````markdown
You are an empirical AI economist and open-benchmark auditor updating **Dimension 08: Dimension 8: Next-Gen & Edge AI — Post-LLM Verification, NPUs & Power Prices (Weight = 10%)** of the Global AI Nations Scorecard for:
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
1. **Acquire Sub-Indicators (`S8.1`–`S8.4`):** Retrieve the latest verifiable raw figures for `{{COUNTRY_NAME}}` across all 4 sub-indicators listed below:
   - `S8.1` (30%): Neuro-Symbolic AI, Formal Verification (`Lean 4`, `SMT`/`Z3`, Model Checking) & Causal/Tabular Foundation R&D — Primary sources: https://openalex.org/ , https://github.com/neurosymbolic-ai/frameworks-and-architectures
   - `S8.2` (25%): Low-Power Edge AI Silicon, NPU, Neuromorphic & Photonic Hardware Design (`<15W` inference) — Primary sources: https://mlcommons.org/benchmarks/inference-tiny/ , https://github.com/world-ai-observatory/cpu-and-npu-edge-ai
   - `S8.3` (25%): Embodied Physical AI, Sim-to-Real Robotics & Harsh-Environment Edge Autonomy — Primary sources: https://ifr.org/
   - `S8.4` (20%): Inverted Industrial Electricity Price (`USD ct/kWh` all-in industrial tariff) — Primary sources: https://ec.europa.eu/eurostat/databrowser/view/nrg_pc_205/ , https://www.iea.org/ , https://www.globalpetrolprices.com/electricity_prices/
2. **Compute Normalized Sub-Scores & Weighted Dimension Score:** Calculate each `0–100%` sub-score (`1` decimal place) and compute the weighted sum `dimension_score_0_100`, plus `weighted_points = dimension_score_0_100 * 0.10`.
3. **Extract Country Ecosystem & SWOT Refinements:**
   - **Linked Key Institutions (`1–3`):** Universities, national labs, HPC centers, or regulators driving this dimension in `{{COUNTRY_NAME}}`.
   - **Linked Key Companies (`1–3`):** Domestic AI labs, unicorns, semiconductor/robotics firms, or industrial adopters driving this dimension.
   - **Strategic Asset / Bottleneck Insight:** Leadership in compact, verifiable neuro-symbolic/edge AI, robotics, or sub-6 ct/kWh clean industrial power (Opportunity/Strength) vs. `>20 ct/kWh` industrial electricity tariffs pricing out brute-force GPU scaling (Weakness/Strategic Pivot Trigger).
   - **One-Sentence Empirical Reflection:** A concise `30–45` word explanation suitable for the bottom `<details>` Scoring Transparency table in `countries/{{ISO_LOWER}}-{{COUNTRY_SLUG}}.md`.

### Required Output Format (Emit Both JSON + Markdown Audit Block)

```json
{
  "iso": "{{ISO_CODE}}",
  "country": "{{COUNTRY_NAME}}",
  "eval_year": {{EVAL_YEAR}},
  "dimension_id": "08",
  "dimension_name": "Dimension 8: Next-Gen & Edge AI — Post-LLM Verification, NPUs & Power Prices",
  "scorecard_weight": 0.10,
  "sub_indicators": {
    "S8.1": {"raw_value": "<number_with_unit>", "source_url": "<https://...>", "year": 2026, "normalized_0_100": 0.0, "weight": "30%"},
    "S8.2": {"raw_value": "<number_with_unit>", "source_url": "<https://...>", "year": 2026, "normalized_0_100": 0.0, "weight": "25%"},
    "S8.3": {"raw_value": "<number_with_unit>", "source_url": "<https://...>", "year": 2026, "normalized_0_100": 0.0, "weight": "25%"},
    "S8.4": {"raw_value": "<number_with_unit>", "source_url": "<https://...>", "year": 2026, "normalized_0_100": 0.0, "weight": "20%"}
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
