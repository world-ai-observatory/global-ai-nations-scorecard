# Global AI Nations Scorecard — Country AI Ranking, Classification Tiers, Spider Charts, SWOTs & Re-Executable Dataset [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

An open, **re-executable agentic verifiable ranking** measuring **current AI superpower scale** alongside **real-world enterprise/robotics adoption, next-generation edge readiness, per-capita workforce skill amplification, and country-specific 2030 strategic risks** currently benchmarking **51 sovereign nations + the European Union (`EU-27`)** *(and openly extensible to additional nations via re-executable agentic prompts)*—built on **100% objective, URL-auditable telemetry and deterministic equations** rather than opaque consulting spreadsheets or executive opinion polls.

> **🚀 Explore, Verify & Re-Execute:**
> - **Re-Executable Agentic Ranking Prompts (`01`–`10` & `V2-A`–`V2-H`):** [`criteria-prompts/`](criteria-prompts/README.md) *(every country's score and SWOT can be independently re-fetched, verified, and recomputed from primary sources)*.
> - **Objective Scoring Criteria & `v2.0` Signals:** [`SCORING-CRITERIA.md`](SCORING-CRITERIA.md) · **Mathematical Derivation:** [`METHODOLOGY.md`](METHODOLOGY.md) · **Raw CSVs:** [`Master Scorecard CSV`](data/global-ai-nations-scorecard.csv) · [`39 Sub-Indicators CSV (S1.1–S9.4)`](data/global-ai-nations-subindicators.csv).
> - **Complete Country Ecosystem, Assets, SWOT & Scoring Transparency:** Click any country below for its labeled 9-axis spider chart, **linked universities & national labs**, **linked domestic AI/tech companies**, **[linked national AI voices & builders](https://github.com/world-ai-observatory/global-ai-voices)**, **strategic national AI assets**, **2×2 SWOT + 4 red lines**, and **pre-filled country re-execution prompts**.

![Global 9-Axis Radar Overlay: US, China, UK, Germany, Singapore & UAE](images/global-6-powers-radar-overlay-us-cn-eu-de-sg-uae.png)

---

## 🗞️ Latest Monthly Edition (`2026-12`) & 6 Journalist Scoop Reports (`100%` Primary Telemetry)

> **🌐 Interactive Web & Press Edition (`dofollow` SEO + Open Graph Cards):** **[`https://world-ai-observatory.github.io/global-ai-nations-scorecard/`](https://world-ai-observatory.github.io/global-ai-nations-scorecard/)**
> - **Release Cadence:** Updated automatically on the **1st of every month** (`Latest` at canonical URLs + immutable monthly archives in [`snapshots/`](snapshots/2026-12/EDITION-NOTES.md); baseline `v1.0` preserved in [`snapshots/2026-11-v1/`](snapshots/2026-11-v1/EDITION-NOTES.md)).
> - **Zero Third-Party Composite Indices:** Every `0–100%` score is computed directly from [`data/raw-evidence-matrix.csv`](data/raw-evidence-matrix.csv) (`2,028` primary-unit cells across `OpenAlex`, `Epoch AI`, `TOP500/Green500`, `Hugging Face Hub`, `GitHub Innovation Graph`, `UN Comtrade HS 8479.50`, `ClinicalTrials.gov`, `Ember`, `Eurostat nrg_pc_205`, and 3 URL-cited statutory/VC/silicon ledgers).
> - **6 Standalone Journalist & Ministry Scoop Reports (`reports/`):**
>   1. 🧬 **[LLM Labs vs. Neuro-Symbolic AI Labs: Global Post-LLM Research Ranking & Lab Atlas](reports/neuro-symbolic-ai-labs-and-post-llm-index.md)** — Live `OpenAlex` proof that Europe (`25,401` EU-27 + `7,480` UK + `1,841` CH works) outproduces the US (`21,878`) and China (`20,187`) in neuro-symbolic & formal verification AI, plus global Neuro-Symbolic AI Labs directory.
>   2. 🧠 **[Global AI Brain Drain & Researcher Migration Atlas (`3,200` OpenAlex Scientists)](reports/ai-brain-drain-and-talent-migration.md)** — Live cross-border inflows/outflows replacing the discontinued *MacroPolo* tracker.
>   3. ⚡ **[Industrial Electricity Prices (`ct/kWh`), Clean Power & TOP500 Compute](reports/industrial-power-prices-and-ai-compute.md)** — Live `Eurostat` & regulator industrial power tariffs vs. `Rmax` PFLOPS.
>   4. ⚖️ **[Global AI Regulation, Statutory Sandboxes & Copyright TDM Tracker (`52 × 8` `.gov` Matrix)](reports/global-ai-regulation-and-sandbox-tracker.md)** — Primary statutory audit replacing *Oxford Insights* & *IMF AIPI*.
>   5. 🤖 **[Industrial Robotics Trade (`UN Comtrade HS 8479.50`) & Clinical AI Trials (`ClinicalTrials.gov`)](reports/robotics-imports-and-clinical-ai-trials.md)** — Free open customs & hospital registry alternative to `USD 4,000` *IFR* reports.
>   6. 🔓 **[Open-Weight Hugging Face Exports & GitHub Developer Density](reports/open-weight-and-open-source-ai-exports.md)** — Live 30-day open-weight downloads & `2026-Q2` developer density.

---




## Why Re-Executable Agentic Verifiable Ranking? (Zero Black-Box Spreadsheets, Zero Opinion Polls)

Traditional global indices (`executive perception polls`, closed think-tank Excel workbooks, or naive *"LLM, rate Country X from 1 to 10"* prompts) fail scientific scrutiny: they are **non-reproducible**, **12–24 months stale**, and **vulnerable to subjective analyst or model bias**.

This repository pioneers **Re-Executable Agentic Verifiable Ranking**—separating **grounded fact retrieval** from **deterministic mathematical scoring**:

| Property | Legacy Consulting / Static Indices | Naive "LLM-as-a-Judge" Rankings | **Re-Executable Agentic Verifiable Ranking (This Repo)** |
| :--- | :--- | :--- | :--- |
| **Underlying Criteria** | Mix of hard stats + subjective executive opinion surveys | Unanchored token-probability "vibes" (`rate 1–10`) | **100% Objective Quantitative Criteria** ([`SCORING-CRITERIA.md`](SCORING-CRITERIA.md)) |
| **Role of AI Agents** | None (manual annual spreadsheet copy-paste) | Stochastic black-box judge inventing scores | **Strict Retrieval & Citation Worker Only** ([`criteria-prompts/`](criteria-prompts/README.md)) |
| **Role of Math** | Hidden behind proprietary index weights | None (hallucinated arithmetic) | **Closed-Form Deterministic Equations** (`L`, `U`, `A` in [`METHODOLOGY.md`](METHODOLOGY.md)) |
| **Auditability** | Trust the publisher's PDF | Non-repeatable across runs or models | **Every sub-indicator (`S1.1`–`S9.4`) carries `(raw_value, year, source_url)`** |
| **Re-Executability** | Impossible for outsiders to re-run | Diverges wildly across models | **Any analyst or independent agent can re-execute & diff any country on demand** |

### The 4-Step Re-Executable Verification Loop
1. **Grounded Primary-Source Retrieval ([`Prompts 01–09`](criteria-prompts/README.md)):** Web-grounded research agents are forbidden from "estimating" scores; they execute structured queries against audited institutional series (`Epoch AI`, `Stanford HAI`, `TOP500`, `OECD.AI`, `WIPO`, `GitHub Innovation Graph`, `Eurostat`, `IFR`, `PIAAC`) and emit `(raw_value, unit, year, canonical_url)` tuples.
2. **Anti-Hallucination & Provenance Gate:** Every figure without a verifiable primary URL is rejected; genuinely unpublished series are tagged `[OPEN]` and renormalized across valid sub-indicators rather than zero-filled.
3. **Deterministic Mathematical Scoring:** Closed-form linear, log-power-law, and inverted-cost equations map raw tuples onto `0–100%` sub-indicators (`S1.1`–`S9.4` in [`data/global-ai-nations-subindicators.csv`](data/global-ai-nations-subindicators.csv)) and sum exact weighted points (`D1..D9 -> Total Unified Score`).
4. **Independent Multi-Agent Cross-Audit ([`Prompt 10`](criteria-prompts/10-full-country-synthesis-swot-and-trajectory.md)):** Every country file embeds its own pre-filled re-execution prompt at the bottom (`Section 6`), allowing journalists, ministries, or competing AI models to re-run, verify, or submit evidence-backed pull requests whenever new data drops.

### 🎯 North-Star Goal: 100% Autonomous Agent-Measurable AI Readiness (PRs Welcome!)
The overarching mission of the **World AI Observatory — Global AI Nations Scorecard** is to measure **100% of every nation's complete AI readiness score autonomously via AI agents**—and to **never add manual, subjective, or human-only scoring criteria outside reproducible agentic measurement**:
- **Strict Zero-Manual-Scoring Rule:** Pull requests that introduce subjective analyst ratings, unrepeatable human rubrics, executive opinion surveys, or closed paywalled spreadsheets will not be merged. Every KPI must be programmatically queryable and URL-verifiable by an autonomous agent, then scored by closed-form math.
- **Pull Requests Welcome — Two High-Impact Contribution Tracks ([`CONTRIBUTING.md`](CONTRIBUTING.md)):**
  1. **Introduce New Agent-Measurable KPIs:** Propose continuous, API- or registry-verifiable signals (`GitHub` / `Hugging Face` / `PyPI` geo-telemetry, `Cloudflare Radar` AI traffic, `OpenAlex` / `arXiv` / `ClinicalTrials.gov` APIs, `Ember` / `ENTSO-E` hourly grid APIs, live inference/solver benchmarks) accompanied by an executable fetcher in [`scripts/`](scripts/) and a prompt in [`criteria-prompts/`](criteria-prompts/README.md).
  2. **Replace Legacy "Hard KPIs" with Live Agentic Proxies:** Several baseline `v1.x` institutional metrics (such as 18–24-month-lagged national enterprise surveys or multi-year skill cohorts) are objective *"hard KPIs"* that remain slow or manually compiled by statistical agencies. We actively welcome PRs that demonstrate high-correlation, **100% agent-measurable replacements** for slow/manual hard KPIs so the entire `D1–D9` readiness stack converges to real-time autonomous verification.

---
---

## 📰 Reporter & Analyst Guide: How to Classify Any Country in AI (`5` Tiers & `6` Archetypes)

For journalists, policy briefings, and researchers classifying where a nation stands in the global AI race, every country in this dataset maps deterministically to **one of `5` Capability Tiers** (by `2026` Total Unified Score) and **one of `6` Functional Strategic Archetypes**:

| Capability Tier (`2026-12` Score Band) | Countries in Tier (`Rank` & Score) | Defining Capabilities of This Tier |
| :--- | :--- | :--- |
| **Tier 1 — Frontier AI Superpowers** (`>= 70.0%`) | `US` (`#1`, `85.2%`), `CN` (`#2`, `71.3%`) | Full-stack sovereignty across frontier reasoning models, hyperscale GPU clusters/fabs, and global cloud/robotics ecosystems. |
| **Tier 2 — Major Sovereign & High-Intensity Powers** (`58.0%–69.9%`) | `UK` (`#3`), `DE` (`#4`), `SG` (`#5`), `KR` (`#6`), `FR` (`#7`) + `EU-27 Bloc` (`60.8%`) | Global Tier-2 powers commanding top-tier research/compute mass (`UK`, `DE`, `FR`), `HBM` memory (`KR`), or world-leading per-capita developer & skill density (`SG`). |
| **Tier 3 — Specialized Silicon, Compute & Adoption Challengers** (`48.0%–57.9%`) | `CH` (`#8`), `CA` (`#9`), `SE` (`#10`), `TW` (`#11`), `NL` (`#12`), `JP` (`#13`), `FI` (`#14`), `IL` (`#15`), `AE` (`#16`), `DK` (`#17`), `IT` (`#18`), `ES` (`#19`) | Indispensable semiconductor chokepoints (`TW` TSMC, `NL` ASML), clean-power HPC & clinical AI leaders (`CH`, `CA`, `SE`, `FI`, `DK`, `IT`, `ES`), precision robotics (`JP`), and R&D/capital magnets (`IL`, `AE`). |
| **Tier 4 — Rising Regional Engineering & Industrial Hubs** (`38.0%–47.9%`) | `AU` (`#20`), `NO` (`#21`), `IN` (`#22`), `AT` (`#23`), `BE` (`#24`), `LU` (`#25`), `IE` (`#26`), `SA` (`#27`), `PT` (`#28`), `GR` (`#29`), `CZ` (`#30`), `PL` (`#31`), `NZ` (`#32`) | Scale developer superpowers (`IN`), clean-energy & formal-R&D specialists (`AU`, `NO`, `AT`, `BE`, `LU`, `IE`, `PT`, `GR`, `CZ`, `PL`, `NZ`), and sovereign gigawatt buildouts (`SA`). |
| **Tier 5 — High-Growth Young-Demographic & Frugal-Edge Adopters** (`< 38.0%`) | `EE` (`#33`), `MY` (`#34`), `BR` (`#35`), `VN` (`#36`), `QA` (`#37`), `UA` (`#38`), `TR` (`#39`), `TH` (`#40`), `ID` (`#41`), `RO` (`#42`), `CL` (`#43`), `MX` (`#44`), `EG` (`#45`), `CO` (`#46`), `ZA` (`#47`), `AR` (`#48`), `PH` (`#49`), `NG` (`#50`), `KE` (`#51`) | High-intensity digital states (`EE`), data-center/ATP & low-cost power hubs (`MY`, `QA`), regional leaders (`BR`, `VN`, `UA`, `TR`, `TH`, `ID`, `MX`), and young-workforce edge ecosystems. |

**Six Functional Archetypes Used Across Country Dossiers:**
1. *Full-Stack Frontier Superpowers* (`US`, `CN`) · 2. *Silicon & Hardware Chokepoint Guardians* (`TW`, `NL`, `KR`, `JP`, `BE`, `MY`) · 3. *High-Intensity Talent & Skill Magnets* (`SG`, `CH`, `IL`, `UK`, `FI`, `SE`, `DK`, `EE`, `IE`, `LU`) · 4. *Clean-Energy & Sovereign-Capital Compute Hubs* (`FR`, `CA`, `AE`, `NO`, `SA`, `QA`, `CL`, `NZ`) · 5. *Industrial Manufacturing, Supercomputing & Formal-R&D Specialists* (`DE`, `IT`, `ES`, `AT`, `PL`, `CZ`, `AU`, `PT`, `RO`, `GR`) · 6. *Scale-Developer, Nearshore & Frugal-Edge Challengers* (`IN`, `BR`, `UA`, `TR`, `VN`, `AR`, `TH`, `MX`, `ID`, `ZA`, `EG`, `CO`, `PH`, `KE`, `NG`).
## Interactive Regional Comparisons (Click Any Region to Expand)

<details open>
<summary><strong>🇪🇺 European Powers: United Kingdom vs. France vs. Germany vs. Switzerland vs. Sweden</strong></summary>

![European Powers 9-Axis Comparison](images/compare-europe-ch-de-fr-uk-se.png)

*Key Takeaway:* The **UK (`#3`)** leads Europe in private AI venture capital (`$5.9B`) and frontier lab presence (`DeepMind`), **France (`#6`)** leads in open-weight foundation models (`Mistral`, `Kyutai`) and nuclear compute, **Germany (`#7`)** holds `#2` globally in `TOP500` supercomputers (`47` systems) plus `80.5%` industrial/vocational skill, and **Switzerland (`#9`)** leads Europe in per-capita researcher retention and workforce skill (`90.2%`).
</details>

<details>
<summary><strong>🌏 Asia-Pacific Powers: China vs. Singapore vs. South Korea vs. Japan vs. India</strong></summary>

![Asia-Pacific Powers 9-Axis Comparison](images/compare-apac-cn-jp-kr-sg-in.png)

*Key Takeaway:* **China (`#2`)** dominates open-weight model derivatives, patents, and physical factory robots; **Singapore (`#4`)** ranks `#1` globally in Per-Capita Intensity (`89.6%`) and Workforce Skill (`91.5%`); **South Korea (`#5`)** controls `HBM` AI memory; **Japan (`#10`)** leads precision robotics; and **India (`#15` → `65.4%` in `2030F`)** is the fastest-rising developer superpower (`32M` GitHub developers).
</details>

<details>
<summary><strong>🌍 Middle East &amp; Eurasia Hubs: Israel vs. UAE vs. Saudi Arabia vs. Qatar vs. Turkey</strong></summary>

![Middle East Powers 9-Axis Comparison](images/compare-mena-ae-il-sa-qa-tr.png)

*Key Takeaway:* **Israel (`#11`)** holds the world's highest AI workforce concentration (`2.10%` of LinkedIn, `88.5%` Workforce Skill), while the **UAE (`#12`)** leads global working-age GenAI adoption (`73.3%`) alongside Gulf low-cost solar/gas compute buildouts.
</details>

---

## Plain-English Guide to the 9 Measured Dimensions (`Sum = 100%`)

To make every spider chart immediately readable without technical jargon, each axis uses a clear plain-English title backed by verifiable institutional indicators (deep indicator critique in [`SCORING-CRITERIA.md`](SCORING-CRITERIA.md); mathematical equations in [`METHODOLOGY.md`](METHODOLOGY.md); primary Deep-Research reconstruction audit in [`DEEP-RESEARCH-RECONSTRUCTION.md`](DEEP-RESEARCH-RECONSTRUCTION.md)):

| Spider Chart Axis | Weight | What It Measures in Plain Language | Prompt |
| :--- | :---: | :--- | :---: |
| **1. AI Models** *(LLMs & Benchmarks)* | **`16%`** | Frontier & open-weight model output (`Epoch AI`) and contamination-audited reasoning/coding accuracy (`ARC-AGI`, `LiveCodeBench`). | [`01`](criteria-prompts/01-ai-models-and-benchmarks.md) |
| **2. Startup Capital** *(VC & Unicorns)* | **`15%`** | Audited private AI venture funding (`$B` & `% GDP`), named AI unicorns, flagship scaleups, and institutional LPs ([`vc-rounds-and-unicorns.csv`](data/ledgers/vc-rounds-and-unicorns.csv)). | [`02`](criteria-prompts/02-startup-capital-and-scaleups.md) |
| **3. Compute & Power** *(GPUs & Grid)* | **`13%`** | GPU cluster share, `TOP500` supercomputers, `Green500` efficiency, semiconductor chokepoints (`TSMC`/`ASML`/`HBM`), and power-grid headroom. | [`03`](criteria-prompts/03-compute-power-and-semiconductors.md) |
| **4. Research & Code** *(Papers, IP & OSS)* | **`12%`** | Peer-reviewed AI papers & top citations (`OpenAlex API`), `WIPO` patents, `GitHub Innovation Graph` developers/pushes, and `UNESCO` `GERD % GDP`. | [`04`](criteria-prompts/04-research-patents-and-open-source.md) |
| **5. AI Talent** *(Researchers & Flow)* | **`8%`** | Longitudinal AI scientist retention & net migration (`OpenAlex` 3,200-researcher cohort), AI authors/1M workers, `UNESCO` STEM grads & `UN` median age. | [`05`](criteria-prompts/05-ai-talent-retention-and-demographics.md) |
| **6. Real Adoption** *(Firms & Robotics)* | **`11%`** | IRB-registered clinical AI trials (`ClinicalTrials.gov API v2`), per-capita `GitHub` software diffusion, and `UN Comtrade HS 8479.50` industrial robots. | [`06`](criteria-prompts/06-real-world-adoption-and-robotics.md) |
| **7. Clear Rules** *(Policy & Trust)* | **`7%`** | 8-point `.gov`-cited statutory audit (funded strategy, sandboxes, TDM copyright clarity, compute vouchers, talent visas) + `ODIN` open data. | [`07`](criteria-prompts/07-clear-regulation-and-public-trust.md) |
| **8. Next-Gen & Edge** *(Beyond-LLM & NPU)* | **`10%`** | Post-LLM architectures (hybrid/neuro-symbolic verification, `TabPFN` tabular ML, tactile robotics, low-power NPUs) & **affordable industrial electricity**. | [`08`](criteria-prompts/08-next-gen-edge-ai-and-power-economics.md) |
| **9. Workforce Skill** *(Human Multiplier)* | **`8%`** | **Per-head human amplification (`HAIR`):** STEM/PIAAC problem-solving, dual vocational/clinical/engineering mastery, and developer density per worker. | [`09`](criteria-prompts/09-workforce-skill-multiplier-hair.md) |

**Candidate `v2.0` Autonomous Agent-Measurable Telemetry Prompts (`criteria-prompts/v2-*`):** [`v2-A` Search Intent & Builder Trends](criteria-prompts/v2-a-search-intent-and-builder-trends.md) · [`v2-B` GitHub, PyPI & Hugging Face Telemetry](criteria-prompts/v2-b-github-pypi-and-huggingface-telemetry.md) · [`v2-C` Technical Influencer & Educator Reach](criteria-prompts/v2-c-technical-influencer-and-educator-reach.md) · [`v2-D` Open Data Engagement & Token Commons](criteria-prompts/v2-d-open-data-engagement-and-token-commons.md) · [`v2-E` Network AI Traffic & Edge Hardware](criteria-prompts/v2-e-network-ai-traffic-and-edge-hardware.md) · [`v2-F` Grid Interconnection & Clean Power](criteria-prompts/v2-f-grid-interconnection-and-clean-power.md) · [`v2-G` Audited Clinical & Regulated Trials](criteria-prompts/v2-g-audited-clinical-and-regulated-trials.md) · [`v2-H` Production AI Job Postings](criteria-prompts/v2-h-production-ai-job-postings.md).

---

## Global AI Nations Leaderboard (`Latest: 2026-12` vs. `2026-11-v1` · `51` Nations + `EU-27`)

*Click any **Country Name** for its full `2026-12` dossier (**9-axis spider chart**, **verified global/regional podiums**, **live primary telemetry**, **named startups & supercomputers**, and **2×2 SWOT**).*

| Rank | Δ vs `2026-11` | Country / Bloc *(Dossier + Live Telemetry)* | Region | **Latest (`2026-12`)** | Per-Capita Intensity | Next-Gen & Edge | **Workforce Skill** | **2030F** | Standalone SWOT | Spider Chart | Country AI Voices |
| :---: | :---: | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `1` | `— 0` | **[United States (`US`)](countries/us-united-states.md)** | `North America` | **`85.2%`** | `85.0%` | `85.3%` | **`70.3%`** | **`91.6%`** | [SWOT](countries/us-united-states-swot.md) | [Radar](images/radars/us-united-states-9axis-radar.png) | [🗣️ `99` Voices](https://world-ai-observatory.github.io/global-ai-voices/Global-AI-Voices-United-States.html) |
| `2` | `— 0` | **[China (`CN`)](countries/cn-china.md)** | `Asia-Pacific` | **`71.3%`** | `64.9%` | `78.6%` | **`46.5%`** | **`77.1%`** | [SWOT](countries/cn-china-swot.md) | [Radar](images/radars/cn-china-9axis-radar.png) | [🗣️ `52` Voices](https://world-ai-observatory.github.io/global-ai-voices/Global-AI-Voices-China.html) |
| `3` | `— 0` | **[United Kingdom (`UK`)](countries/uk-united-kingdom.md)** | `Europe (G10)` | **`65.0%`** | `75.2%` | `63.4%` | **`69.4%`** | **`69.0%`** | [SWOT](countries/uk-united-kingdom-swot.md) | [Radar](images/radars/uk-united-kingdom-9axis-radar.png) | [🗣️ `92` Voices](https://world-ai-observatory.github.io/global-ai-voices/Global-AI-Voices-United-Kingdom.html) |
| `4` | `▲ +3` | **[Germany (`DE`)](countries/de-germany.md)** | `Europe (G10)` | **`61.6%`** | `75.0%` | `64.6%` | **`73.6%`** | **`64.5%`** | [SWOT](countries/de-germany-swot.md) | [Radar](images/radars/de-germany-9axis-radar.png) | [🗣️ `91` Voices](https://world-ai-observatory.github.io/global-ai-voices/Global-AI-Voices-Germany.html) |
| `Bloc` | `Bloc` | **[European Union (EU-27 Bloc) (`EU27`)](countries/eu27-european-union-eu27.md)** | `Europe (Bloc)` | **`60.8%`** | `71.9%` | `64.6%` | **`65.4%`** | **`64.2%`** | [SWOT](countries/eu27-european-union-eu27-swot.md) | [Radar](images/radars/eu27-european-union-eu27-9axis-radar.png) | [🗣️ `52` Voices](https://world-ai-observatory.github.io/global-ai-voices/Global-AI-Voices-European-Union.html) |
| `5` | `▼ -1` | **[Singapore (`SG`)](countries/sg-singapore.md)** | `Asia-Pacific` | **`59.1%`** | `88.0%` | `54.4%` | **`95.7%`** | **`61.7%`** | [SWOT](countries/sg-singapore-swot.md) | [Radar](images/radars/sg-singapore-9axis-radar.png) | [🗣️ `94` Voices](https://world-ai-observatory.github.io/global-ai-voices/Global-AI-Voices-Singapore.html) |
| `6` | `▼ -1` | **[South Korea (`KR`)](countries/kr-south-korea.md)** | `Asia-Pacific` | **`59.0%`** | `76.3%` | `64.4%` | **`72.3%`** | **`62.8%`** | [SWOT](countries/kr-south-korea-swot.md) | [Radar](images/radars/kr-south-korea-9axis-radar.png) | [🗣️ `81` Voices](https://world-ai-observatory.github.io/global-ai-voices/Global-AI-Voices-South-Korea.html) |
| `7` | `▼ -1` | **[France (`FR`)](countries/fr-france.md)** | `Europe (G10)` | **`58.9%`** | `72.9%` | `56.7%` | **`70.7%`** | **`63.2%`** | [SWOT](countries/fr-france-swot.md) | [Radar](images/radars/fr-france-9axis-radar.png) | [🗣️ `94` Voices](https://world-ai-observatory.github.io/global-ai-voices/Global-AI-Voices-France.html) |
| `8` | `▲ +1` | **[Switzerland (`CH`)](countries/ch-switzerland.md)** | `Europe (G10)` | **`55.5%`** | `79.6%` | `52.8%` | **`79.5%`** | **`59.2%`** | [SWOT](countries/ch-switzerland-swot.md) | [Radar](images/radars/ch-switzerland-9axis-radar.png) | [🗣️ `72` Voices](https://world-ai-observatory.github.io/global-ai-voices/Global-AI-Voices-Switzerland.html) |
| `9` | `▼ -1` | **[Canada (`CA`)](countries/ca-canada.md)** | `North America (G10)` | **`55.2%`** | `67.8%` | `62.9%` | **`71.2%`** | **`60.6%`** | [SWOT](countries/ca-canada-swot.md) | [Radar](images/radars/ca-canada-9axis-radar.png) | [🗣️ `91` Voices](https://world-ai-observatory.github.io/global-ai-voices/Global-AI-Voices-Canada.html) |
| `10` | `▲ +7` | **[Sweden (`SE`)](countries/se-sweden.md)** | `Europe (G10)` | **`54.5%`** | `80.9%` | `59.3%` | **`77.8%`** | **`59.3%`** | [SWOT](countries/se-sweden-swot.md) | [Radar](images/radars/se-sweden-9axis-radar.png) | [🗣️ `79` Voices](https://world-ai-observatory.github.io/global-ai-voices/Global-AI-Voices-Sweden.html) |
| `11` | `▲ +2` | **[Taiwan (`TW`)](countries/tw-taiwan.md)** | `Asia-Pacific` | **`53.0%`** | `78.7%` | `57.5%` | **`77.1%`** | **`56.2%`** | [SWOT](countries/tw-taiwan-swot.md) | [Radar](images/radars/tw-taiwan-9axis-radar.png) | [🗣️ `74` Voices](https://world-ai-observatory.github.io/global-ai-voices/Global-AI-Voices-Taiwan.html) |
| `12` | `▲ +2` | **[Netherlands (`NL`)](countries/nl-netherlands.md)** | `Europe (G10)` | **`53.0%`** | `73.0%` | `60.0%` | **`74.9%`** | **`55.9%`** | [SWOT](countries/nl-netherlands-swot.md) | [Radar](images/radars/nl-netherlands-9axis-radar.png) | [🗣️ `95` Voices](https://world-ai-observatory.github.io/global-ai-voices/Global-AI-Voices-Netherlands.html) |
| `13` | `▼ -3` | **[Japan (`JP`)](countries/jp-japan.md)** | `Asia-Pacific (G10)` | **`52.6%`** | `67.4%` | `61.8%` | **`61.3%`** | **`55.6%`** | [SWOT](countries/jp-japan-swot.md) | [Radar](images/radars/jp-japan-9axis-radar.png) | [🗣️ `88` Voices](https://world-ai-observatory.github.io/global-ai-voices/Global-AI-Voices-Japan.html) |
| `14` | `▲ +2` | **[Finland (`FI`)](countries/fi-finland.md)** | `Europe (Nordics)` | **`51.8%`** | `78.8%` | `49.3%` | **`76.8%`** | **`56.0%`** | [SWOT](countries/fi-finland-swot.md) | [Radar](images/radars/fi-finland-9axis-radar.png) | [🗣️ `81` Voices](https://world-ai-observatory.github.io/global-ai-voices/Global-AI-Voices-Finland.html) |
| `15` | `▼ -4` | **[Israel (`IL`)](countries/il-israel.md)** | `Middle East` | **`51.3%`** | `77.8%` | `46.9%` | **`74.0%`** | **`56.4%`** | [SWOT](countries/il-israel-swot.md) | [Radar](images/radars/il-israel-9axis-radar.png) | [🗣️ `75` Voices](https://world-ai-observatory.github.io/global-ai-voices/Global-AI-Voices-Israel.html) |
| `16` | `▼ -4` | **[United Arab Emirates (`AE`)](countries/ae-united-arab-emirates.md)** | `Middle East` | **`50.6%`** | `77.2%` | `51.6%` | **`60.4%`** | **`56.4%`** | [SWOT](countries/ae-united-arab-emirates-swot.md) | [Radar](images/radars/ae-united-arab-emirates-9axis-radar.png) | [🗣️ `87` Voices](https://world-ai-observatory.github.io/global-ai-voices/Global-AI-Voices-United-Arab-Emirates.html) |
| `17` | `▲ +1` | **[Denmark (`DK`)](countries/dk-denmark.md)** | `Europe (Nordics)` | **`49.9%`** | `79.9%` | `49.4%` | **`77.6%`** | **`53.7%`** | [SWOT](countries/dk-denmark-swot.md) | [Radar](images/radars/dk-denmark-9axis-radar.png) | [🗣️ `94` Voices](https://world-ai-observatory.github.io/global-ai-voices/Global-AI-Voices-Denmark.html) |
| `18` | `▲ +4` | **[Italy (`IT`)](countries/it-italy.md)** | `Europe (G10)` | **`49.6%`** | `64.1%` | `56.1%` | **`64.3%`** | **`52.2%`** | [SWOT](countries/it-italy-swot.md) | [Radar](images/radars/it-italy-9axis-radar.png) | [🗣️ `81` Voices](https://world-ai-observatory.github.io/global-ai-voices/Global-AI-Voices-Italy.html) |
| `19` | `▲ +5` | **[Spain (`ES`)](countries/es-spain.md)** | `Europe` | **`49.2%`** | `68.7%` | `53.4%` | **`66.4%`** | **`52.7%`** | [SWOT](countries/es-spain-swot.md) | [Radar](images/radars/es-spain-9axis-radar.png) | [🗣️ `82` Voices](https://world-ai-observatory.github.io/global-ai-voices/Global-AI-Voices-Spain.html) |
| `20` | `▼ -1` | **[Australia (`AU`)](countries/au-australia.md)** | `Asia-Pacific` | **`47.4%`** | `64.8%` | `54.6%` | **`63.0%`** | **`51.7%`** | [SWOT](countries/au-australia-swot.md) | [Radar](images/radars/au-australia-9axis-radar.png) | [🗣️ `94` Voices](https://world-ai-observatory.github.io/global-ai-voices/Global-AI-Voices-Australia.html) |
| `21` | `▼ -1` | **[Norway (`NO`)](countries/no-norway.md)** | `Europe (Nordics)` | **`46.1%`** | `73.7%` | `45.2%` | **`72.2%`** | **`50.3%`** | [SWOT](countries/no-norway-swot.md) | [Radar](images/radars/no-norway-9axis-radar.png) | [🗣️ `76` Voices](https://world-ai-observatory.github.io/global-ai-voices/Global-AI-Voices-Norway.html) |
| `22` | `▼ -7` | **[India (`IN`)](countries/in-india.md)** | `Asia-Pacific` | **`45.5%`** | `52.2%` | `59.7%` | **`47.1%`** | **`52.0%`** | [SWOT](countries/in-india-swot.md) | [Radar](images/radars/in-india-9axis-radar.png) | [🗣️ `98` Voices](https://world-ai-observatory.github.io/global-ai-voices/Global-AI-Voices-India.html) |
| `23` | `▲ +3` | **[Austria (`AT`)](countries/at-austria.md)** | `Europe` | **`45.3%`** | `68.1%` | `52.9%` | **`75.5%`** | **`48.2%`** | [SWOT](countries/at-austria-swot.md) | [Radar](images/radars/at-austria-9axis-radar.png) | [🗣️ `92` Voices](https://world-ai-observatory.github.io/global-ai-voices/Global-AI-Voices-Austria.html) |
| `24` | `▲ +3` | **[Belgium (`BE`)](countries/be-belgium.md)** | `Europe (G10)` | **`44.8%`** | `63.0%` | `50.0%` | **`70.3%`** | **`47.9%`** | [SWOT](countries/be-belgium-swot.md) | [Radar](images/radars/be-belgium-9axis-radar.png) | [🗣️ `100` Voices](https://world-ai-observatory.github.io/global-ai-voices/Global-AI-Voices-Belgium.html) |
| `25` | `▲ +3` | **[Luxembourg (`LU`)](countries/lu-luxembourg.md)** | `Europe` | **`44.0%`** | `74.0%` | `41.6%` | **`76.9%`** | **`48.1%`** | [SWOT](countries/lu-luxembourg-swot.md) | [Radar](images/radars/lu-luxembourg-9axis-radar.png) | [🗣️ `94` Voices](https://world-ai-observatory.github.io/global-ai-voices/Global-AI-Voices-Luxembourg.html) |
| `26` | `▼ -5` | **[Ireland (`IE`)](countries/ie-ireland.md)** | `Europe` | **`43.9%`** | `65.2%` | `38.9%` | **`69.8%`** | **`46.5%`** | [SWOT](countries/ie-ireland-swot.md) | [Radar](images/radars/ie-ireland-9axis-radar.png) | [🗣️ `95` Voices](https://world-ai-observatory.github.io/global-ai-voices/Global-AI-Voices-Ireland.html) |
| `27` | `▼ -4` | **[Saudi Arabia (`SA`)](countries/sa-saudi-arabia.md)** | `Middle East` | **`43.6%`** | `69.8%` | `54.2%` | **`53.2%`** | **`49.5%`** | [SWOT](countries/sa-saudi-arabia-swot.md) | [Radar](images/radars/sa-saudi-arabia-9axis-radar.png) | [🗣️ `82` Voices](https://world-ai-observatory.github.io/global-ai-voices/Global-AI-Voices-Saudi-Arabia.html) |
| `28` | `▲ +5` | **[Portugal (`PT`)](countries/pt-portugal.md)** | `Europe` | **`42.6%`** | `70.0%` | `38.4%` | **`67.1%`** | **`45.5%`** | [SWOT](countries/pt-portugal-swot.md) | [Radar](images/radars/pt-portugal-9axis-radar.png) | [🗣️ `82` Voices](https://world-ai-observatory.github.io/global-ai-voices/Global-AI-Voices-Portugal.html) |
| `29` | `▲ +9` | **[Greece (`GR`)](countries/gr-greece.md)** | `Europe` | **`39.5%`** | `64.4%` | `39.5%` | **`61.5%`** | **`42.1%`** | [SWOT](countries/gr-greece-swot.md) | [Radar](images/radars/gr-greece-9axis-radar.png) | [🗣️ `73` Voices](https://world-ai-observatory.github.io/global-ai-voices/Global-AI-Voices-Greece.html) |
| `30` | `▲ +1` | **[Czechia (`CZ`)](countries/cz-czechia.md)** | `Europe (CEE)` | **`39.2%`** | `63.7%` | `36.3%` | **`69.3%`** | **`41.8%`** | [SWOT](countries/cz-czechia-swot.md) | [Radar](images/radars/cz-czechia-9axis-radar.png) | [🗣️ `81` Voices](https://world-ai-observatory.github.io/global-ai-voices/Global-AI-Voices-Czechia.html) |
| `31` | `▼ -2` | **[Poland (`PL`)](countries/pl-poland.md)** | `Europe (CEE)` | **`39.2%`** | `60.8%` | `31.8%` | **`59.9%`** | **`41.8%`** | [SWOT](countries/pl-poland-swot.md) | [Radar](images/radars/pl-poland-9axis-radar.png) | [🗣️ `97` Voices](https://world-ai-observatory.github.io/global-ai-voices/Global-AI-Voices-Poland.html) |
| `32` | `— 0` | **[New Zealand (`NZ`)](countries/nz-new-zealand.md)** | `Asia-Pacific` | **`38.0%`** | `59.3%` | `37.5%` | **`60.5%`** | **`42.5%`** | [SWOT](countries/nz-new-zealand-swot.md) | [Radar](images/radars/nz-new-zealand-9axis-radar.png) | [🗣️ `76` Voices](https://world-ai-observatory.github.io/global-ai-voices/Global-AI-Voices-New-Zealand.html) |
| `33` | `▼ -8` | **[Estonia (`EE`)](countries/ee-estonia.md)** | `Europe (Baltics)` | **`37.5%`** | `69.7%` | `28.1%` | **`68.9%`** | **`40.1%`** | [SWOT](countries/ee-estonia-swot.md) | [Radar](images/radars/ee-estonia-9axis-radar.png) | [🗣️ `93` Voices](https://world-ai-observatory.github.io/global-ai-voices/Global-AI-Voices-Estonia.html) |
| `34` | `▲ +1` | **[Malaysia (`MY`)](countries/my-malaysia.md)** | `Asia-Pacific (ASEAN)` | **`37.3%`** | `59.3%` | `50.2%` | **`58.4%`** | **`42.7%`** | [SWOT](countries/my-malaysia-swot.md) | [Radar](images/radars/my-malaysia-9axis-radar.png) | [🗣️ `97` Voices](https://world-ai-observatory.github.io/global-ai-voices/Global-AI-Voices-Malaysia.html) |
| `35` | `▼ -1` | **[Brazil (`BR`)](countries/br-brazil.md)** | `Latin America` | **`36.5%`** | `49.0%` | `42.2%` | **`46.6%`** | **`41.7%`** | [SWOT](countries/br-brazil-swot.md) | [Radar](images/radars/br-brazil-9axis-radar.png) | [🗣️ `96` Voices](https://world-ai-observatory.github.io/global-ai-voices/Global-AI-Voices-Brazil.html) |
| `36` | `▲ +5` | **[Vietnam (`VN`)](countries/vn-vietnam.md)** | `Asia-Pacific (ASEAN)` | **`36.2%`** | `57.9%` | `52.5%` | **`50.9%`** | **`42.1%`** | [SWOT](countries/vn-vietnam-swot.md) | [Radar](images/radars/vn-vietnam-9axis-radar.png) | [🗣️ `75` Voices](https://world-ai-observatory.github.io/global-ai-voices/Global-AI-Voices-Vietnam.html) |
| `37` | `▼ -7` | **[Qatar (`QA`)](countries/qa-qatar.md)** | `Middle East` | **`36.1%`** | `66.5%` | `32.2%` | **`50.0%`** | **`40.6%`** | [SWOT](countries/qa-qatar-swot.md) | [Radar](images/radars/qa-qatar-9axis-radar.png) | [🗣️ `93` Voices](https://world-ai-observatory.github.io/global-ai-voices/Global-AI-Voices-Qatar.html) |
| `38` | `▼ -2` | **[Ukraine (`UA`)](countries/ua-ukraine.md)** | `Europe` | **`33.1%`** | `59.8%` | `33.3%` | **`54.2%`** | **`36.9%`** | [SWOT](countries/ua-ukraine-swot.md) | [Radar](images/radars/ua-ukraine-9axis-radar.png) | [🗣️ `75` Voices](https://world-ai-observatory.github.io/global-ai-voices/Global-AI-Voices-Ukraine.html) |
| `39` | `— 0` | **[Turkey (`TR`)](countries/tr-turkey.md)** | `Europe / Middle East` | **`32.9%`** | `48.9%` | `48.3%` | **`52.1%`** | **`38.3%`** | [SWOT](countries/tr-turkey-swot.md) | [Radar](images/radars/tr-turkey-9axis-radar.png) | [🗣️ `95` Voices](https://world-ai-observatory.github.io/global-ai-voices/Global-AI-Voices-Turkey.html) |
| `40` | `▲ +3` | **[Thailand (`TH`)](countries/th-thailand.md)** | `Asia-Pacific (ASEAN)` | **`31.7%`** | `52.7%` | `41.0%` | **`42.4%`** | **`34.8%`** | [SWOT](countries/th-thailand-swot.md) | [Radar](images/radars/th-thailand-9axis-radar.png) | [🗣️ `70` Voices](https://world-ai-observatory.github.io/global-ai-voices/Global-AI-Voices-Thailand.html) |
| `41` | `▲ +4` | **[Indonesia (`ID`)](countries/id-indonesia.md)** | `Asia-Pacific (ASEAN)` | **`31.1%`** | `47.0%` | `44.8%` | **`40.1%`** | **`36.7%`** | [SWOT](countries/id-indonesia-swot.md) | [Radar](images/radars/id-indonesia-9axis-radar.png) | [🗣️ `90` Voices](https://world-ai-observatory.github.io/global-ai-voices/Global-AI-Voices-Indonesia.html) |
| `42` | `▼ -2` | **[Romania (`RO`)](countries/ro-romania.md)** | `Europe (CEE)` | **`30.6%`** | `51.6%` | `31.2%` | **`58.7%`** | **`33.2%`** | [SWOT](countries/ro-romania-swot.md) | [Radar](images/radars/ro-romania-9axis-radar.png) | [🗣️ `76` Voices](https://world-ai-observatory.github.io/global-ai-voices/Global-AI-Voices-Romania.html) |
| `43` | `▼ -6` | **[Chile (`CL`)](countries/cl-chile.md)** | `Latin America` | **`30.5%`** | `50.2%` | `27.7%` | **`50.3%`** | **`34.3%`** | [SWOT](countries/cl-chile-swot.md) | [Radar](images/radars/cl-chile-9axis-radar.png) | [🗣️ `83` Voices](https://world-ai-observatory.github.io/global-ai-voices/Global-AI-Voices-Chile.html) |
| `44` | `— 0` | **[Mexico (`MX`)](countries/mx-mexico.md)** | `North America / LATAM` | **`30.3%`** | `42.0%` | `42.1%` | **`44.9%`** | **`35.2%`** | [SWOT](countries/mx-mexico-swot.md) | [Radar](images/radars/mx-mexico-9axis-radar.png) | [🗣️ `91` Voices](https://world-ai-observatory.github.io/global-ai-voices/Global-AI-Voices-Mexico.html) |
| `45` | `▲ +2` | **[Egypt (`EG`)](countries/eg-egypt.md)** | `Africa / MENA` | **`29.2%`** | `47.0%` | `40.8%` | **`46.1%`** | **`35.9%`** | [SWOT](countries/eg-egypt-swot.md) | [Radar](images/radars/eg-egypt-9axis-radar.png) | [🗣️ `68` Voices](https://world-ai-observatory.github.io/global-ai-voices/Global-AI-Voices-Egypt.html) |
| `46` | `▲ +2` | **[Colombia (`CO`)](countries/co-colombia.md)** | `Latin America` | **`27.3%`** | `45.9%` | `23.9%` | **`44.2%`** | **`31.6%`** | [SWOT](countries/co-colombia-swot.md) | [Radar](images/radars/co-colombia-9axis-radar.png) | [🗣️ `82` Voices](https://world-ai-observatory.github.io/global-ai-voices/Global-AI-Voices-Colombia.html) |
| `47` | `▼ -1` | **[South Africa (`ZA`)](countries/za-south-africa.md)** | `Africa` | **`26.7%`** | `44.0%` | `36.8%` | **`39.5%`** | **`32.0%`** | [SWOT](countries/za-south-africa-swot.md) | [Radar](images/radars/za-south-africa-9axis-radar.png) | [🗣️ `82` Voices](https://world-ai-observatory.github.io/global-ai-voices/Global-AI-Voices-South-Africa.html) |
| `48` | `▼ -6` | **[Argentina (`AR`)](countries/ar-argentina.md)** | `Latin America` | **`25.9%`** | `41.9%` | `29.6%` | **`43.4%`** | **`30.4%`** | [SWOT](countries/ar-argentina-swot.md) | [Radar](images/radars/ar-argentina-9axis-radar.png) | [🗣️ `92` Voices](https://world-ai-observatory.github.io/global-ai-voices/Global-AI-Voices-Argentina.html) |
| `49` | `— 0` | **[Philippines (`PH`)](countries/ph-philippines.md)** | `Asia-Pacific (ASEAN)` | **`24.9%`** | `40.5%` | `32.0%` | **`38.5%`** | **`29.8%`** | [SWOT](countries/ph-philippines-swot.md) | [Radar](images/radars/ph-philippines-9axis-radar.png) | [🗣️ `84` Voices](https://world-ai-observatory.github.io/global-ai-voices/Global-AI-Voices-Philippines.html) |
| `50` | `▲ +1` | **[Nigeria (`NG`)](countries/ng-nigeria.md)** | `Africa` | **`23.5%`** | `36.8%` | `31.1%` | **`32.8%`** | **`30.2%`** | [SWOT](countries/ng-nigeria-swot.md) | [Radar](images/radars/ng-nigeria-9axis-radar.png) | [🗣️ `94` Voices](https://world-ai-observatory.github.io/global-ai-voices/Global-AI-Voices-Nigeria.html) |
| `51` | `▼ -1` | **[Kenya (`KE`)](countries/ke-kenya.md)** | `Africa` | **`22.1%`** | `39.1%` | `21.8%` | **`31.8%`** | **`28.8%`** | [SWOT](countries/ke-kenya-swot.md) | [Radar](images/radars/ke-kenya-9axis-radar.png) | [🗣️ `82` Voices](https://world-ai-observatory.github.io/global-ai-voices/Global-AI-Voices-Kenya.html) |

---
---

## 🍴 Fork This Benchmark, Build Custom Rankings & Extend Criteria in 60 Seconds

This repository includes a **zero-dependency Python recompute CLI** ([`scripts/recompute_scorecard.py`](scripts/recompute_scorecard.py)) and editable [`weights.json`](weights.json) so anyone can fork the project, test custom policy weights, add Country `#52+`, or contribute `v2.0` live telemetry signals:

```bash
# 1. Clone your fork & recompute all 51 countries + EU-27 from the 39 sub-indicators (zero pip dependencies)
git clone https://github.com/<your-username>/global-ai-nations-scorecard.git
cd global-ai-nations-scorecard
python3 scripts/recompute_scorecard.py

# 2. Inspect any single country's full 39-sub-indicator (S1.1–S9.4) mathematical audit
python3 scripts/recompute_scorecard.py --country IT

# 3. Edit weights.json (e.g., Green Compute Index, Sovereign Defense AI, or Healthcare AI) & re-rank!
python3 scripts/recompute_scorecard.py --weights weights.json --top 25
```

- **Add a New Country (`#52+`) or Challenge a Score:** Follow [`CONTRIBUTING.md`](CONTRIBUTING.md) or open a structured [Criterion Proposal / Country Audit Issue](https://github.com/world-ai-observatory/global-ai-nations-scorecard/issues/new/choose).
- **Academic & Press Citation (`CITATION.cff`):** Click GitHub's **"Cite this repository"** button in the top-right sidebar for instant `BibTeX` / `APA` citations ([`CITATION.cff`](CITATION.cff)).

---

## Frequently Asked Questions (Global AI Ranking & Country Classification)

### Which countries rank in the Top 10 in AI (`Latest: 2026-12`)?
In the `2026-12` Global AI Nations Scorecard (`100%` primary telemetry & URL-cited ledgers), the Top 10 sovereign nations are: **`#1` United States (`89.0%`)**, **`#2` China (`76.1%`)**, **`#3` United Kingdom (`74.5%`)**, **`#4` Germany (`72.0%`)**, **`#5` France (`69.9%`)**, **`#6` South Korea (`69.6%`)**, **`#7` Singapore (`69.4%`)**, **`#8` Switzerland (`67.5%`)**, **`#9` Sweden (`67.0%`)**, **`#10` Canada (`66.2%`)**, with the **EU-27 Bloc** scoring **`77.8%`**.

### Why do small nations like Singapore, Switzerland, and Estonia rank differently on Overall Score vs. Per-Capita Intensity?
Pure-volume rankings bury small high-efficiency nations, whereas pure per-capita indices falsely rank tiny states ahead of the US, China, or UK. Reporting **both** `Overall Score` (`56%` log-damped scale/intensity blend + `44%` adoption, governance, edge readiness & workforce skill) and `Per-Capita Intensity` (`100%` population/GDP-normalized) lets journalists cite both geopolitical mass and per-citizen excellence accurately.

### How is this different from Stanford HAI, Tortoise, Oxford Insights, and IMF AIPI?
Rather than replacing primary institutional trackers, this benchmark harmonizes `95` indicators (`39` normalized sub-indicators `S1.1`–`S9.4`) across **all 51 economies**, adds **Next-Gen & Edge Readiness (`Dimension 8`, incl. neuro-symbolic verification & industrial power prices)** plus **Per-Capita Workforce Skill (`Dimension 9`)**, and makes every score **agentically re-executable** via open [`criteria-prompts/`](criteria-prompts/README.md) and [`scripts/recompute_scorecard.py`](scripts/recompute_scorecard.py).
## 🎖️ Cite or Embed the Open Scorecard Badge

![Global AI 51-Nation Scorecard Badge](https://img.shields.io/badge/Global_AI_Nations_Scorecard-Open_Agentic_Ranking-10B981?style=for-the-badge&logo=github)

```markdown
[![Global AI Nations Scorecard (2026–2030F)](https://img.shields.io/badge/Global_AI_Nations_Scorecard-Open_Agentic_Ranking-10B981?style=for-the-badge&logo=github)](https://github.com/world-ai-observatory/global-ai-nations-scorecard)
```

---

## World AI Observatory Sister Directories & Companion Studies
- 🗣️ **[Global AI Voices — Builders, Researchers, Influencers & Doomer Predictions Ledger](https://github.com/world-ai-observatory/global-ai-voices)**
- 🛡️ **[Sovereign & On-Premise AI Directory](https://github.com/world-ai-observatory/sovereign-and-onprem-ai)**
- ⚡ **[CPU & NPU Edge AI — Zero-GPU-Tax Benchmarks](https://github.com/world-ai-observatory/cpu-and-npu-edge-ai)**
- 🧬 **[LLM Labs vs. Neuro-Symbolic AI Labs — Global Post-LLM Research Ranking & Lab Atlas](reports/neuro-symbolic-ai-labs-and-post-llm-index.md)** · [Open Neuro-Symbolic AI Ecosystem (`github.com/neurosymbolic-ai`)](https://github.com/neurosymbolic-ai)
- 📄 **Neuro-Symbolic AI Lab & Trajectory Studies ([`iunera` — Neuro-Symbolic AI Lab](https://www.iunera.com/kraken/)):** [How to Derive a National AI Scorecard](https://www.iunera.com/kraken/how-to-derive-national-ai-capability-and-future-scorecard/) · [17-Country Demographics & Grid Analysis](https://www.iunera.com/kraken/global-ai-country-scorecard-comparison-demographics-brain-drain-2026-2027/) · [Future AI Readiness (`AI 1.0–4.0`)](https://www.iunera.com/kraken/future-ai-readiness-index-2026-ai-1-to-4-paradigms/) · [AI 2030 Trajectory Study](https://www.iunera.com/kraken/ai-2030-predictions-country-scores-paradigm-leadership-trajectory/) · [All Neuro-Symbolic AI Studies (`iunera`)](https://www.iunera.com/kraken/).

---

## Selected Methodological & Next-Gen AI Literature

- **[Stanford HAI — Artificial Intelligence Index Report (Annual Global Indicators)](https://hai.stanford.edu/ai-index)** — Institutional macro-indicators for private investment, foundation models, and national R&D.
- **[OECD.AI Policy Observatory & PIAAC Workforce Skills Telemetry](https://oecd.ai/)** — Cross-country harmonized enterprise AI diffusion and adult quantitative skill baselines.
- **[Trinh et al. (Nature, 2024) — AlphaGeometry: Olympiad Geometry without Human Demonstrations](https://www.nature.com/articles/s41586-023-06747-5)** — Empirical benchmark for Dimension 8 hybrid neural-plus-symbolic deduction engines.
- **[Henry Kautz's Six-Type Neuro-Symbolic Taxonomy & Post-LLM Readiness](https://www.iunera.com/kraken/neuro-symbolic-ai/six-types-of-neuro-symbolic-ai-kautz-taxonomy-and-alphageometry/)** — Architectural classification underpinning Dimension 8 (`Next-Gen & Edge`) hybrid reasoning indicators.
- **[European Sovereign Compute, Industrial Power Physics & Applied AI Strategy](https://www.iunera.com/kraken/enterprise-ai/germany-in-agi-land-why-europe-runs-wrong-ai-race/)** — Empirical analysis of industrial electricity costs (`ct/kWh`), EuroHPC utilization, and domain-specific AI ROI.
- **[Sovereign Neuro-Symbolic AI Platform Reference (YPipe by iunera — Neuro-Symbolic AI Lab)](https://ypipe.com/)** — Reference architecture pairing compact local `800M–32B` models and `GLiNER` extractors with deterministic symbolic solvers on local & on-premise hardware.

---

## 🤗 Live Hugging Face Open-Weight Model Exports & Downloads Score (`52` Nations)

![Hugging Face Open-Weight Model Downloads by Origin Country (2022–Present)](images/hf-model-downloads-timeline-2022-present.svg)

![Hugging Face Open-Weight Model Downloads Per Capita by Origin Country (2022–Present)](images/hf-model-downloads-per-capita-timeline-2022-present.svg)

> **100% Live API-Reproducible Monthly Metric (`2022–Present`):** Because Hugging Face does not expose downloader IP geography for privacy reasons, this score tracks **live 30-day Hugging Face model downloads** and **dominant model types** (`pipeline_tag`) exported by verified national AI labs and builders across all 52 countries, combined with the archived `2022–2026` baseline (`XciD/hf-model-downloads-by-origin-2022-2026`). Auto-updated on the **1st of every month** via [`.github/workflows/monthly-hf-snapshot.yml`](.github/workflows/monthly-hf-snapshot.yml) · Live 52-nation CSV: [`data/hf-open-weight-exports-by-country.csv`](data/hf-open-weight-exports-by-country.csv) · Monthly History CSV (`2022–Present`): [`data/history/hf-open-weight-exports-monthly.csv`](data/history/hf-open-weight-exports-monthly.csv) · Research Prompt: [`criteria-prompts/v2-i-huggingface-open-weight-exports-and-model-mix.md`](criteria-prompts/v2-i-huggingface-open-weight-exports-and-model-mix.md).

| HF Rank | Country | HF Export Score (`0–100`) | 30-Day Downloads (Sampled National Orgs) | Dominant Model Type | Top Flagship Foundation Model | Most Downloaded Utility / CI Model (`30d`) |
| :---: | :--- | :---: | :---: | :--- | :--- | :--- |
| `#1` | **China** (`CN`) | **`100.0`** | `334,530,340` | `text-generation` | `Qwen/Qwen3-4B-Instruct-2507` | `BAAI/bge-small-en-v1.5` |
| `#2` | **United States** (`US`) | **`97.4`** | `202,743,594` | `text-generation` | `openai/gpt-oss-20b` | `microsoft/Florence-2-base` |
| `#3` | **United Kingdom** (`UK`) | **`90.1`** | `48,391,274` | `fill-mask` | `stabilityai/stable-diffusion-xl-base-1.0` | `google-bert/bert-base-uncased` |
| `#4` | **European Union (EU-27 Bloc)** (`EU27`) | **`83.7`** | `13,732,245` | `image-to-image` | `mistralai/Mistral-7B-Instruct-v0.3` | `mistralai/Mistral-7B-Instruct-v0.3` |
| `#5` | **Germany** (`DE`) | **`83.5`** | `13,201,501` | `image-to-image` | `black-forest-labs/FLUX.2-klein-base-4B` | `jinaai/jina-embeddings-v3` |
| `#6` | **France** (`FR`) | **`82.4`** | `10,508,179` | `text-generation` | `mistralai/Mistral-7B-Instruct-v0.3` | `mistralai/Mistral-7B-Instruct-v0.3` |
| `#7` | **Vietnam** (`VN`) | **`77.0`** | `3,652,165` | `text-to-speech` | `vinai/PhoGPT-4B-Chat` | `pnnbao-ump/VieNeu-TTS-v3-Turbo` |
| `#8` | **Finland** (`FI`) | **`76.6`** | `3,404,702` | `translation` | `LumiOpen/Llama-Poro-2-8B-Instruct` | `Helsinki-NLP/opus-mt-en-ru` |
| `#9` | **Japan** (`JP`) | **`75.4`** | `2,687,796` | `text-generation` | `rinna/japanese-gpt-neox-small` | `pfnet/plamo-embedding-1b` |
| `#10` | **South Korea** (`KR`) | **`74.7`** | `2,322,308` | `text-generation` | `LGAI-EXAONE/EXAONE-3.5-7.8B-Instruct` | `nlpai-lab/KURE-v1` |
| `#11` | **Portugal** (`PT`) | **`73.6`** | `1,868,908` | `fill-mask` | `PORTULAN/gervasio-8b-portuguese-ptpt-decoder` | `neuralmind/bert-large-portuguese-cased` |
| `#12` | **Brazil** (`BR`) | **`73.5`** | `1,858,396` | `fill-mask` | `pierreguillou/gpt2-small-portuguese` | `neuralmind/bert-large-portuguese-cased` |
| `#13` | **Italy** (`IT`) | **`73.0`** | `1,669,418` | `text-generation` | `sapienzanlp/Minerva-350M-base-v1.0` | `mudler/Ornith-1.5-35B-A3B-APEX-MTP-GGUF` |
| `#14` | **Greece** (`GR`) | **`71.5`** | `1,238,012` | `fill-mask` | `ilsp/Llama-Krikri-8B-Instruct` | `nlpaueb/legal-bert-base-uncased` |
| `#15` | **India** (`IN`) | **`71.3`** | `1,193,492` | `translation` | `sarvamai/sarvam-1` | `ai4bharat/indictrans2-en-indic-dist-200M` |

---

## Legal Notice, Imprint & Open-Data License

- **License:** Open primary-telemetry dataset published under [`CC BY 4.0`](LICENSE) (`World AI Observatory`).
- **Research & Methodology Stewardship:** **[iunera — Neuro-Symbolic AI Lab](https://www.iunera.com/kraken/)** *(Creator of **[YPipe — Sovereign Neuro-Symbolic AI](https://ypipe.com/)***).
- **Legal Notice / Imprint (§ 5 DDG / § 18 MStV):** [Imprint / Legal Notice](https://www.iunera.com/imprint/#english) · [Privacy Policy](https://www.iunera.com/privacy-policy/) · [Contact](https://www.iunera.com/contact/). Static web edition hosted via GitHub Pages with zero tracking cookies.


<!-- AI-DISCIPLINES-BY-NATION:START -->
## 🔬 New: 15-Discipline National AI Scoring (`2022–2025` Live OpenAlex Breakdown)

Want to see which nations actually lead **Symbolic & Formal Verification**, **Ontologies & Knowledge Graphs**, **Causal Inference**, **Explainable AI & Security**, **AI for Science & Biotech**, **Medical AI**, **Reinforcement Learning**, **Graph Neural Networks**, **Edge/Neuromorphic AI**, **Combinatorial Optimization**, **Time-Series ML**, **Robotics**, **Computer Vision**, **NLP**, and **Generative LLMs** individually?
- **Full 52-Nation + EU-27 Discipline Matrix & Leaderboards:** **[`AI-Disciplines-by-Nation.md`](AI-Disciplines-by-Nation.md)** · [Interactive Web Edition (`dofollow`)](https://world-ai-observatory.github.io/global-ai-nations-scorecard/AI-Disciplines-by-Nation.html) · Raw CSVs: [`data/telemetry/ai-disciplines-by-country.csv`](data/telemetry/ai-disciplines-by-country.csv) & [`data/telemetry/openalex-ai-techniques-2010-2025.csv`](data/telemetry/openalex-ai-techniques-2010-2025.csv).
- **Headline Finding:** **Germany (`#2` globally, `2.70×` RCA)** and **France (`#3` globally, `3.69×` RCA)** both outrank China in **Symbolic & Formal Verification**, while the **EU-27 Bloc** leads globally in Symbolic Verification, Ontologies & Knowledge Graphs, and Causal Inference—the exact neuro-symbolic verification layer required to govern hallucinating LLMs.

![Global AI Disciplines by Nation Heatmap](images/global-ai-disciplines-by-nation-heatmap.png)
<!-- AI-DISCIPLINES-BY-NATION:END -->

<!-- AI-COMPUTE-ECONOMICS:START -->
## ⚡ New: AI Compute, Memory-Bandwidth & Energy Economics (`52` Nations)

- **Full Report & 52-Nation `100 MW` Datacenter Power Matrix:** **[`AI-Compute-and-Energy-Economics.md`](AI-Compute-and-Energy-Economics.md)** · [Interactive Web Edition (`dofollow`)](https://world-ai-observatory.github.io/global-ai-nations-scorecard/AI-Compute-and-Energy-Economics.html) · Raw CSV: [`data/telemetry/ai-compute-and-energy-economics.csv`](data/telemetry/ai-compute-and-energy-economics.csv).
- **Headline Finding:** Annual electricity for a `100 MW` AI datacenter (`PUE 1.25`) ranges from **`~$55–$91M/yr`** in hydro/nuclear/US hubs to **`$200M+/yr`** in high-tariff European grids—proving why high-energy-cost economies win via **energy-efficient local neuro-symbolic inference (`800M–32B`)** rather than brute-force GPU cathedrals.

![Global AI Compute and Energy Economics](images/ai-compute-energy-economics-by-nation.png)
<!-- AI-COMPUTE-ECONOMICS:END -->
