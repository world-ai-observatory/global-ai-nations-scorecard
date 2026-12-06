# Prompt `10` — Full Country Scorecard Synthesis, Ecosystem Assets, `2030F` Trajectory & SWOT Refinement

[← All Criteria Prompts (`criteria-prompts/README.md`)](README.md) · [← `SCORING-CRITERIA.md`](../SCORING-CRITERIA.md) · [← `METHODOLOGY.md`](../METHODOLOGY.md) · [← Master Leaderboard (`README.md`)](../README.md)

- **Role in Pipeline:** Aggregates the 9 JSON outputs from **Prompts `01`–`09`** for a single country (or bloc), computes the **Overall Unified Score (`0–100%`)**, **Per-Capita Intensity (`0–100%`)**, and **`2023 -> 2026 -> 2027F -> 2030F` Trajectory**, verifies & links all **Key Universities/Labs**, **Key Companies**, and **Key Strategic AI Assets**, and synthesizes the complete **`countries/<iso>-<slug>.md`** + **`countries/<iso>-<slug>-swot.md`** dossiers.

---

## Copy-Paste End-to-End Country Synthesis & Refinement Prompt

````markdown
You are the Lead Chief Economist & Systems Architect for the **Global AI Nations Scorecard (`CC BY 4.0`)**.
Given the 9 audited JSON dimension payloads (`Prompts 01–09`) for **{{COUNTRY_NAME}} (`{{ISO_CODE}}`)**, reconstruct and cross-check the complete national AI scorecard, ecosystem profile, `2030F` projection, `2×2` SWOT matrix, and `4` non-negotiable strategic red lines.

### Step 1 — Exact Headline Score Derivation
1. **Overall Unified Score (`S_2026`):**
   `S_2026 = round(0.16*D1 + 0.15*D2 + 0.13*D3 + 0.12*D4 + 0.08*D5 + 0.11*D6 + 0.07*D7 + 0.10*D8 + 0.08*D9, 1)`
   Verify that the sum of rounded weighted points equals `S_2026` (`±0.1` rounding tolerance) and state the explicit 9-term addition string.
2. **Per-Capita Intensity (`I_2026`):**
   Re-evaluate Dimensions `1–4` using **100% population/GDP-normalized sub-indicators** (`models/M pop.`, `VC % GDP`, `FLOPs/capita`, `papers & git pushes/100k pop.`) combined with Dimensions `5–9`, and compare `{{COUNTRY_NAME}}`'s Per-Capita Rank against its Overall Rank.
3. **Multi-Year Trajectory (`2023` -> `2026` -> `2027F` -> `2030F`):**
   - `S_2023`: Historical backcast using 2023 institutional releases.
   - `S_2030F`: `min(95.0, S_2026 + damped_momentum + grid_and_capex_pipeline_bonus + demographic_talent_adjustment + nextgen_x_skill_compounding)` — explicitly penalized if `Median Age > 45y` without net skilled immigration or if industrial power/grid queues block compute expansion.
   - `S_2027F = round(S_2026 + 0.32 * (S_2030F - S_2026), 1)`.

### Step 2 — Curate & Link National AI Ecosystem (`Zero Hallucinations, Zero Vendor Promo`)
1. **🏛️ Key Universities, National Labs & Public Research Institutions (`4` Rich Bullets):** Include flagship CS/AI universities, national HPC/EuroHPC supercomputing centers, research academies, and AI safety/governance agencies. **Every named institution MUST carry its verified `[Name](https://...)` link.**
2. **🏢 Key Domestic AI, Compute, Robotics & Industrial Tech Companies (`4` Rich Bullets):** Include domestic foundation-model labs, AI unicorns, semiconductor/NPU/equipment firms, robotics makers, and major industrial adopters. **Every named company MUST carry its verified `[Name](https://...)` link.** Keep tone strictly neutral and analytical.
3. **⚡ Key Strategic AI Assets (`4` Numbered Items):** Identify the concrete physical, energy, silicon, industrial-data, linguistic, or human-capital assets `{{COUNTRY_NAME}}` brings to the global AI table.

### Step 3 — Empirical `2×2` SWOT & `4` Non-Negotiable Red Lines (`2026–2030`)
- **Strengths (`S`):** Anchor directly to the top 3 highest-scoring dimensions (`exact %`) + Workforce Skill Multiplier (`D9 %`).
- **Weaknesses (`W`):** Anchor directly to the 2 lowest-scoring dimensions (`exact %`) + structural drags (power prices, grid queues, VC gap, SME gap, or demographic median age).
- **Opportunity (`O`):** Concrete 2026–2030 strategic opening combining `{{COUNTRY_NAME}}`'s strongest physical/domain assets with verifiable hybrid/edge `AI 3.0` and skilled human oversight.
- **Existential Threat (`T`):** The specific country-level failure mode if current structural bottlenecks compound unchecked through 2030.
- **4 Red Lines (`What Must Never Happen`):** Crisp, falsifiable policy & engineering guardrails referencing exact dimension names and live `%` scores (never use opaque `P1..P9` shorthand).

### Step 4 — Emit Complete Country Markdown File + Bottom `<details>` Transparency Audit
Emit the complete Markdown matching `countries/{{ISO_LOWER}}-{{COUNTRY_SLUG}}.md`, including:
1. Spider-chart header & Section 2 `9-Dimension Breakdown` table (with `Score`, `Pillar Rank`, `Weighted Pts`, `US #1 Ref`, `EU-27 Ref`).
2. Section 3 `National AI Ecosystem` (`🏛️ Institutions`, `🏢 Companies`, `⚡ Strategic Assets`).
3. Section 4 `2×2 SWOT` & Section 5 `4 Strategic Red Lines`.
4. Section 6 `🔍 Scoring Details & Data Transparency` containing the explicit `9`-term sum equation and **all three expandable `<details>` blocks** (`Dimension-by-Dimension Data & Country Reflection`, `Headline Metrics Explained`, and `Primary Institutional Datasets & Normalization Math`).
````
