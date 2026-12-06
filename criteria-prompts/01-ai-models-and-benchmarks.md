# Prompt `01` — Dimension 1: AI Models — LLMs, Specialized Models & Audited Benchmarks (`Weight = 16%`)

[← All Criteria Prompts (`criteria-prompts/README.md`)](README.md) · [← Criterion Discussion in `SCORING-CRITERIA.md`](../SCORING-CRITERIA.md#dimension-1-ai-models-16--llms-specialized-models--audited-benchmarks) · [← Mathematical Formula Sheet (`METHODOLOGY.md`)](../METHODOLOGY.md) · [← Master Leaderboard (`README.md`)](../README.md)

- **Scorecard Pillar Weight:** **`16%`** of Overall National AI Score (`Sum of 9 Dimensions = 100%`)
- **Normalization & Scale Architecture:** `60% Log-Scale Sovereign Model Output + 40% Contamination-Audited Benchmark Quality & Efficiency`
- **Primary Purpose:** Reproducibly acquire raw institutional data, compute the exact `0–100%` dimension score for any country, and extract verified institutions, companies, strategic assets, and SWOT/red-line refinements.

---

## 1. Sub-Indicator Specification & Normalization Anchors (`Sum = 100%` of Dimension `01`)

| Code | Sub-Indicator | Sub-Weight | `0–100%` Normalization Formula & Frontier Ceiling | Primary Auditable Data Sources |
| :---: | :--- | :---: | :--- | :--- |
| `S1.1` | **Annual Notable AI Models (3-yr rolling count, HQ + lead-author attributed)** | `25%` | Log Power-Law (`A = 180` models, US 3-yr frontier ceiling) | https://epoch.ai/data/notable-ai-models |
| `S1.2` | **Open-Weight Ecosystem Impact (cumulative downloads & derivative fine-tunes of domestic orgs)** | `20%` | Log Power-Law (`A = 500M` downloads across org models) | https://huggingface.co/models |
| `S1.3` | **Contamination-Audited Reasoning, Coding & Tool-Calling (`ARC-AGI`, `LiveCodeBench`, `BFCL` best domestic model)** | `25%` | Bounded Linear (`L = 10%`, `U = 85%` composite accuracy) | https://arcprize.org/ , https://livecodebench.github.io/ , https://gorilla.cs.berkeley.edu/leaderboard.html |
| `S1.4` | **Non-LLM & Domain Foundation Breakthroughs (vision/diffusion, audio, protein/bio, tabular ML e.g. `TabPFN`, frugal sub-2B SLMs)** | `15%` | Bounded Rubric (`0–100%` verified peer-reviewed / global adoption impact) | https://artificialanalysis.ai/ , https://paperswithcode.com/ |
| `S1.5` | **Inference Cost-Efficiency & Sovereign Language Mastery (native-language accuracy & `$/1M` token efficiency)** | `15%` | Bounded Linear (`L = 25%`, `U = 95%` native benchmark parity) | https://artificialanalysis.ai/ |

---

## 2. Step-by-Step Data Retrieval Checklist

1. Filter Epoch AI `notable_ai_models.csv` by `Country (of organization)` matching `{{COUNTRY_NAME}}` across `{{EVAL_YEAR - 2}}..{{EVAL_YEAR}}`.
2. Query Hugging Face Hub API (`https://huggingface.co/api/models?search=...` or top verified university/lab orgs in `{{COUNTRY_NAME}}`) for open-weight LLMs, SLMs, vision, speech, and tabular foundation models.
3. Check best domestic model scores on `LiveCodeBench`, `ARC-AGI`, `Chatbot Arena`, `BFCL`, and national-language evaluation suites (e.g., `SEA-LION` / `AraBench` / `EuroEval` / `ILIA`).

---

## 3. Copy-Paste Execution Prompt (Single Country × Criterion `01`)

Replace `{{COUNTRY_NAME}}`, `{{ISO_CODE}}`, `{{POPULATION_MILLIONS}}`, `{{GDP_BILLIONS_USD}}`, and `{{EVAL_YEAR}}` before running in a web-grounded research agent or analyst workflow:

````markdown
You are an empirical AI economist and open-benchmark auditor updating **Dimension 01: Dimension 1: AI Models — LLMs, Specialized Models & Audited Benchmarks (Weight = 16%)** of the Global AI Nations Scorecard for:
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
1. **Acquire Sub-Indicators (`S1.1`–`S1.5`):** Retrieve the latest verifiable raw figures for `{{COUNTRY_NAME}}` across all 5 sub-indicators listed below:
   - `S1.1` (25%): Annual Notable AI Models (3-yr rolling count, HQ + lead-author attributed) — Primary sources: https://epoch.ai/data/notable-ai-models
   - `S1.2` (20%): Open-Weight Ecosystem Impact (cumulative downloads & derivative fine-tunes of domestic orgs) — Primary sources: https://huggingface.co/models
   - `S1.3` (25%): Contamination-Audited Reasoning, Coding & Tool-Calling (`ARC-AGI`, `LiveCodeBench`, `BFCL` best domestic model) — Primary sources: https://arcprize.org/ , https://livecodebench.github.io/ , https://gorilla.cs.berkeley.edu/leaderboard.html
   - `S1.4` (15%): Non-LLM & Domain Foundation Breakthroughs (vision/diffusion, audio, protein/bio, tabular ML e.g. `TabPFN`, frugal sub-2B SLMs) — Primary sources: https://artificialanalysis.ai/ , https://paperswithcode.com/
   - `S1.5` (15%): Inference Cost-Efficiency & Sovereign Language Mastery (native-language accuracy & `$/1M` token efficiency) — Primary sources: https://artificialanalysis.ai/
2. **Compute Normalized Sub-Scores & Weighted Dimension Score:** Calculate each `0–100%` sub-score (`1` decimal place) and compute the weighted sum `dimension_score_0_100`, plus `weighted_points = dimension_score_0_100 * 0.16`.
3. **Extract Country Ecosystem & SWOT Refinements:**
   - **Linked Key Institutions (`1–3`):** Universities, national labs, HPC centers, or regulators driving this dimension in `{{COUNTRY_NAME}}`.
   - **Linked Key Companies (`1–3`):** Domestic AI labs, unicorns, semiconductor/robotics firms, or industrial adopters driving this dimension.
   - **Strategic Asset / Bottleneck Insight:** Whether `{{COUNTRY_NAME}}` owns competitive frontier, open-weight, or specialized foundation models (Strength) vs. relying `>80%` on foreign closed APIs without sovereign weights for domestic languages/industries (Weakness/Threat).
   - **One-Sentence Empirical Reflection:** A concise `30–45` word explanation suitable for the bottom `<details>` Scoring Transparency table in `countries/{{ISO_LOWER}}-{{COUNTRY_SLUG}}.md`.

### Required Output Format (Emit Both JSON + Markdown Audit Block)

```json
{
  "iso": "{{ISO_CODE}}",
  "country": "{{COUNTRY_NAME}}",
  "eval_year": {{EVAL_YEAR}},
  "dimension_id": "01",
  "dimension_name": "Dimension 1: AI Models — LLMs, Specialized Models & Audited Benchmarks",
  "scorecard_weight": 0.16,
  "sub_indicators": {
    "S1.1": {"raw_value": "<number_with_unit>", "source_url": "<https://...>", "year": 2026, "normalized_0_100": 0.0, "weight": "25%"},
    "S1.2": {"raw_value": "<number_with_unit>", "source_url": "<https://...>", "year": 2026, "normalized_0_100": 0.0, "weight": "20%"},
    "S1.3": {"raw_value": "<number_with_unit>", "source_url": "<https://...>", "year": 2026, "normalized_0_100": 0.0, "weight": "25%"},
    "S1.4": {"raw_value": "<number_with_unit>", "source_url": "<https://...>", "year": 2026, "normalized_0_100": 0.0, "weight": "15%"},
    "S1.5": {"raw_value": "<number_with_unit>", "source_url": "<https://...>", "year": 2026, "normalized_0_100": 0.0, "weight": "15%"}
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
