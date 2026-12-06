# Prompt `03` — Dimension 3: Compute & Power — GPUs, Supercomputers, Silicon Chokepoints & Grid (`Weight = 13%`)

[← All Criteria Prompts (`criteria-prompts/README.md`)](README.md) · [← Criterion Discussion in `SCORING-CRITERIA.md`](../SCORING-CRITERIA.md#dimension-3-compute--power-13--gpus-supercomputers-silicon-chokepoints--grid) · [← Mathematical Formula Sheet (`METHODOLOGY.md`)](../METHODOLOGY.md) · [← Master Leaderboard (`README.md`)](../README.md)

- **Scorecard Pillar Weight:** **`13%`** of Overall National AI Score (`Sum of 9 Dimensions = 100%`)
- **Normalization & Scale Architecture:** `Log-Scale Sovereign Compute FLOPs + Power-Grid Headroom + Upstream Semiconductor Chokepoint Leverage`
- **Primary Purpose:** Reproducibly acquire raw institutional data, compute the exact `0–100%` dimension score for any country, and extract verified institutions, companies, strategic assets, and SWOT/red-line refinements.

---

## 1. Sub-Indicator Specification & Normalization Anchors (`Sum = 100%` of Dimension `03`)

| Code | Sub-Indicator | Sub-Weight | `0–100%` Normalization Formula & Frontier Ceiling | Primary Auditable Data Sources |
| :---: | :--- | :---: | :--- | :--- |
| `S3.1` | **Deployed AI Compute Capacity (`TOP500` Rmax PFLOPS + `Epoch AI` GPU cluster share, total & per capita)** | `30%` | 65% Log (`A = 165` TOP500 systems / `75%` FLOP share) + 35% Per-Capita FLOPs | https://www.top500.org/ , https://epoch.ai/data/ai-supercomputers |
| `S3.2` | **Green Supercomputing & Data-Center Cooling Efficiency (`Green500` GFLOPS/Watt & PUE)** | `10%` | Bounded Linear (`L = 15`, `U = 75` GFLOPS/W) | https://www.top500.org/lists/green500/ |
| `S3.3` | **Electricity Grid Headroom, Clean Baseload Share & Data-Center GW Pipeline** | `25%` | Bounded Linear (`0–100%`: reserve margin + low-carbon baseload % minus grid congestion) | https://www.iea.org/ , https://ember-climate.org/data/ |
| `S3.4` | **Strategic Semiconductor & Hardware Supply-Chain Chokepoints (EUV, sub-3nm foundry, HBM, CoWoS/ATP, EDA, wafer/metrology)** | `25%` | Tiered Chokepoint Score (`0%` none -> `50%` regional fab/ATP/EDA -> `100%` global monopoly) | https://www.semiconductors.org/ , https://www.wsts.org/ |
| `S3.5` | **Subsea Fiber Landings, IXP Peering Bandwidth & 5G/Gigabit Fiber Penetration** | `10%` | Bounded Linear (`L = 30%`, `U = 99%` connectivity index) | https://www.submarinecablemap.com/ , https://www.itu.int/ |

---

## 2. Step-by-Step Data Retrieval Checklist

1. Count operational `TOP500` and `Green500` supercomputers in `{{COUNTRY_NAME}}` (plus EuroHPC / national AI Factories / sovereign GPU clouds) and sum total `Rmax` PFLOPS + AI `FP8`/`BF16` exaFLOPs.
2. Assess power-grid reality: live data-center megawatts/gigawatts, low-carbon baseload share (nuclear, hydro, geothermal, solar+storage), and whether grid interconnection queues block new data centers (e.g., Dublin/Amsterdam/Querétaro/Johor strain).
3. Evaluate physical semiconductor leverage: fabs, HBM memory, EUV/metrology equipment, IC design, AI server rack manufacturing, or back-end packaging (`ATP`).

---

## 3. Copy-Paste Execution Prompt (Single Country × Criterion `03`)

Replace `{{COUNTRY_NAME}}`, `{{ISO_CODE}}`, `{{POPULATION_MILLIONS}}`, `{{GDP_BILLIONS_USD}}`, and `{{EVAL_YEAR}}` before running in a web-grounded research agent or analyst workflow:

````markdown
You are an empirical AI economist and open-benchmark auditor updating **Dimension 03: Dimension 3: Compute & Power — GPUs, Supercomputers, Silicon Chokepoints & Grid (Weight = 13%)** of the Global AI Nations Scorecard for:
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
1. **Acquire Sub-Indicators (`S3.1`–`S3.5`):** Retrieve the latest verifiable raw figures for `{{COUNTRY_NAME}}` across all 5 sub-indicators listed below:
   - `S3.1` (30%): Deployed AI Compute Capacity (`TOP500` Rmax PFLOPS + `Epoch AI` GPU cluster share, total & per capita) — Primary sources: https://www.top500.org/ , https://epoch.ai/data/ai-supercomputers
   - `S3.2` (10%): Green Supercomputing & Data-Center Cooling Efficiency (`Green500` GFLOPS/Watt & PUE) — Primary sources: https://www.top500.org/lists/green500/
   - `S3.3` (25%): Electricity Grid Headroom, Clean Baseload Share & Data-Center GW Pipeline — Primary sources: https://www.iea.org/ , https://ember-climate.org/data/
   - `S3.4` (25%): Strategic Semiconductor & Hardware Supply-Chain Chokepoints (EUV, sub-3nm foundry, HBM, CoWoS/ATP, EDA, wafer/metrology) — Primary sources: https://www.semiconductors.org/ , https://www.wsts.org/
   - `S3.5` (10%): Subsea Fiber Landings, IXP Peering Bandwidth & 5G/Gigabit Fiber Penetration — Primary sources: https://www.submarinecablemap.com/ , https://www.itu.int/
2. **Compute Normalized Sub-Scores & Weighted Dimension Score:** Calculate each `0–100%` sub-score (`1` decimal place) and compute the weighted sum `dimension_score_0_100`, plus `weighted_points = dimension_score_0_100 * 0.13`.
3. **Extract Country Ecosystem & SWOT Refinements:**
   - **Linked Key Institutions (`1–3`):** Universities, national labs, HPC centers, or regulators driving this dimension in `{{COUNTRY_NAME}}`.
   - **Linked Key Companies (`1–3`):** Domestic AI labs, unicorns, semiconductor/robotics firms, or industrial adopters driving this dimension.
   - **Strategic Asset / Bottleneck Insight:** Sovereign GPU/HPC clusters, clean gigawatt baseload power, or indispensable silicon chokepoints (Strength/Asset) vs. power-grid saturation, hardware import dependency, or semiconductor export-control exposure (Weakness/Threat).
   - **One-Sentence Empirical Reflection:** A concise `30–45` word explanation suitable for the bottom `<details>` Scoring Transparency table in `countries/{{ISO_LOWER}}-{{COUNTRY_SLUG}}.md`.

### Required Output Format (Emit Both JSON + Markdown Audit Block)

```json
{
  "iso": "{{ISO_CODE}}",
  "country": "{{COUNTRY_NAME}}",
  "eval_year": {{EVAL_YEAR}},
  "dimension_id": "03",
  "dimension_name": "Dimension 3: Compute & Power — GPUs, Supercomputers, Silicon Chokepoints & Grid",
  "scorecard_weight": 0.13,
  "sub_indicators": {
    "S3.1": {"raw_value": "<number_with_unit>", "source_url": "<https://...>", "year": 2026, "normalized_0_100": 0.0, "weight": "30%"},
    "S3.2": {"raw_value": "<number_with_unit>", "source_url": "<https://...>", "year": 2026, "normalized_0_100": 0.0, "weight": "10%"},
    "S3.3": {"raw_value": "<number_with_unit>", "source_url": "<https://...>", "year": 2026, "normalized_0_100": 0.0, "weight": "25%"},
    "S3.4": {"raw_value": "<number_with_unit>", "source_url": "<https://...>", "year": 2026, "normalized_0_100": 0.0, "weight": "25%"},
    "S3.5": {"raw_value": "<number_with_unit>", "source_url": "<https://...>", "year": 2026, "normalized_0_100": 0.0, "weight": "10%"}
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
