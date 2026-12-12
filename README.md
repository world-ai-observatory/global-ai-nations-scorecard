# Global AI Nations Scorecard — Country AI Ranking, Classification Tiers, Spider Charts, SWOTs & Re-Executable Dataset [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

An open, **re-executable agentic verifiable ranking** measuring **current AI superpower scale** alongside **real-world enterprise/robotics adoption, next-generation edge readiness, per-capita workforce skill amplification, and country-specific 2030 strategic risks** currently benchmarking **51 sovereign nations + the European Union (`EU-27`)** *(and openly extensible to additional nations via re-executable agentic prompts)*—built on **100% objective, URL-auditable telemetry and deterministic equations** rather than opaque consulting spreadsheets or executive opinion polls.

> **🚀 Explore, Verify & Re-Execute:**
> - **Re-Executable Agentic Ranking Prompts (`01`–`10` & `V2-A`–`V2-H`):** [`criteria-prompts/`](criteria-prompts/README.md) *(every country's score and SWOT can be independently re-fetched, verified, and recomputed from primary sources)*.
> - **Objective Scoring Criteria & `v2.0` Signals:** [`SCORING-CRITERIA.md`](SCORING-CRITERIA.md) · **Mathematical Derivation:** [`METHODOLOGY.md`](METHODOLOGY.md) · **Raw CSVs:** [`Master Scorecard CSV`](data/global-ai-nations-scorecard.csv) · [`39 Sub-Indicators CSV (S1.1–S9.4)`](data/global-ai-nations-subindicators.csv).
> - **Complete Country Ecosystem, Assets, SWOT & Scoring Transparency:** Click any country below for its labeled 9-axis spider chart, **linked universities & national labs**, **linked domestic AI/tech companies**, **[linked national AI voices & builders](https://github.com/world-ai-observatory/global-ai-voices)**, **strategic national AI assets**, **2×2 SWOT + 4 red lines**, and **pre-filled country re-execution prompts**.

![Global 9-Axis Radar Overlay: US, China, UK, Germany, Singapore & UAE](images/global-6-powers-radar-overlay-us-cn-eu-de-sg-uae.png)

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

| Capability Tier (`2026` Score Band) | Countries in Tier (`Rank` & Score) | Defining Capabilities of This Tier |
| :--- | :--- | :--- |
| **Tier 1 — Frontier AI Superpowers** (`>= 70.0%`) | `US` (`#1`, `80.4%`), `CN` (`#2`, `73.3%`) | Full-stack sovereignty across frontier reasoning models, hyperscale GPU clusters/fabs, and global cloud/robotics ecosystems. |
| **Tier 2 — Major Sovereign & High-Intensity Powers** (`58.0%–69.9%`) | `UK` (`#3`), `SG` (`#4`), `KR` (`#5`), `FR` (`#6`), `DE` (`#7`), `CA` (`#8`), `CH` (`#9`), `JP` (`#10`), `IL` (`#11`), `AE` (`#12`) + `EU-27 Bloc` (`58.2%`) | Global Tier-2 powers commanding either top-tier research/compute mass (`UK`, `FR`, `DE`, `CA`, `JP`), `HBM` memory (`KR`), sovereign capital (`AE`), or `#1–#3` world per-capita skill density (`SG`, `CH`, `IL`). |
| **Tier 3 — Specialized Silicon, Compute & Adoption Challengers** (`48.0%–57.9%`) | `TW` (`#13`), `NL` (`#14`), `IN` (`#15`), `FI` (`#16`), `SE` (`#17`), `DK` (`#18`), `AU` (`#19`), `NO` (`#20`), `IE` (`#21`), `IT` (`#22`), `SA` (`#23`), `ES` (`#24`), `EE` (`#25`), `AT` (`#26`), `BE` (`#27`), `LU` (`#28`) | Indispensable semiconductor chokepoints (`TW` TSMC, `NL` ASML, `BE` IMEC), developer superpowers (`IN`), green EuroHPC/hydropower leaders (`FI`, `SE`, `DK`, `NO`, `IT`, `ES`, `LU`), and post-Transformer R&D hubs (`AT`). |
| **Tier 4 — Rising Regional Engineering & Industrial Hubs** (`38.0%–47.9%`) | `PL` (`#29`), `QA` (`#30`), `CZ` (`#31`), `NZ` (`#32`), `PT` (`#33`), `BR` (`#34`), `MY` (`#35`), `UA` (`#36`), `CL` (`#37`), `GR` (`#38`), `TR` (`#39`), `RO` (`#40`), `VN` (`#41`), `AR` (`#42`) | Deep algorithmic/Olympiad talent (`PL`, `CZ`, `RO`, `VN`, `UA`, `AR`), gigawatt data-center/ATP corridors (`MY`, `QA`), clean-hydro/solar hubs (`BR`, `CL`, `NZ`), and regulated AI unicorns (`PT`). |
| **Tier 5 — High-Growth Young-Demographic & Frugal-Edge Adopters** (`< 38.0%`) | `TH` (`#43`), `MX` (`#44`), `ID` (`#45`), `ZA` (`#46`), `EG` (`#47`), `CO` (`#48`), `PH` (`#49`), `KE` (`#50`), `NG` (`#51`) | Fastest-growing young workforces (`19–32y` median age), AI server manufacturing (`MX`), `90%`-geothermal green compute (`KE`), `1.7M` HITL operations (`PH`), and sub-1B frugal African/regional SLMs (`ZA`, `NG`, `ID`, `TH`). |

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
| **2. Startup Capital** *(VC & Unicorns)* | **`15%`** | Private AI venture funding in `$B` and `% of GDP` (`Stanford HAI`), newly funded AI startups (`Dealroom`), and scaleup velocity. | [`02`](criteria-prompts/02-startup-capital-and-scaleups.md) |
| **3. Compute & Power** *(GPUs & Grid)* | **`13%`** | GPU cluster share, `TOP500` supercomputers, `Green500` efficiency, semiconductor chokepoints (`TSMC`/`ASML`/`HBM`), and power-grid headroom. | [`03`](criteria-prompts/03-compute-power-and-semiconductors.md) |
| **4. Research & Code** *(Papers, IP & OSS)* | **`12%`** | High-impact AI publications (`OECD.AI`), granted `WIPO` patents, `GitHub` developer contributions, and national R&D `% GDP`. | [`04`](criteria-prompts/04-research-patents-and-open-source.md) |
| **5. AI Talent** *(Researchers & Flow)* | **`8%`** | Elite ML researcher retention (`MacroPolo`), LinkedIn AI talent share, net cross-border brain gain/drain, and median age. | [`05`](criteria-prompts/05-ai-talent-retention-and-demographics.md) |
| **6. Real Adoption** *(Firms & Robotics)* | **`11%`** | Enterprise AI uptake (`Eurostat`/`IMDA`/`ONS`/`Census`), citizen GenAI diffusion (`Microsoft Q2 2026`), and `IFR` factory robots. | [`06`](criteria-prompts/06-real-world-adoption-and-robotics.md) |
| **7. Clear Rules** *(Policy & Trust)* | **`7%`** | Government AI readiness (`Oxford Insights`), regulatory clarity *minus* legal uncertainty friction, open data, and public trust. | [`07`](criteria-prompts/07-clear-regulation-and-public-trust.md) |
| **8. Next-Gen & Edge** *(Beyond-LLM & NPU)* | **`10%`** | Post-LLM architectures (hybrid/neuro-symbolic verification, `TabPFN` tabular ML, tactile robotics, low-power NPUs) & **affordable industrial electricity**. | [`08`](criteria-prompts/08-next-gen-edge-ai-and-power-economics.md) |
| **9. Workforce Skill** *(Human Multiplier)* | **`8%`** | **Per-head human amplification (`HAIR`):** STEM/PIAAC problem-solving, dual vocational/clinical/engineering mastery, and developer density per worker. | [`09`](criteria-prompts/09-workforce-skill-multiplier-hair.md) |

**Candidate `v2.0` Autonomous Agent-Measurable Telemetry Prompts (`criteria-prompts/v2-*`):** [`v2-A` Search Intent & Builder Trends](criteria-prompts/v2-a-search-intent-and-builder-trends.md) · [`v2-B` GitHub, PyPI & Hugging Face Telemetry](criteria-prompts/v2-b-github-pypi-and-huggingface-telemetry.md) · [`v2-C` Technical Influencer & Educator Reach](criteria-prompts/v2-c-technical-influencer-and-educator-reach.md) · [`v2-D` Open Data Engagement & Token Commons](criteria-prompts/v2-d-open-data-engagement-and-token-commons.md) · [`v2-E` Network AI Traffic & Edge Hardware](criteria-prompts/v2-e-network-ai-traffic-and-edge-hardware.md) · [`v2-F` Grid Interconnection & Clean Power](criteria-prompts/v2-f-grid-interconnection-and-clean-power.md) · [`v2-G` Audited Clinical & Regulated Trials](criteria-prompts/v2-g-audited-clinical-and-regulated-trials.md) · [`v2-H` Production AI Job Postings](criteria-prompts/v2-h-production-ai-job-postings.md).

---

## Global AI Nations Leaderboard (`2026` & `2030F` · Current Edition: `51` Nations + `EU-27`)

*Click any **Country Name** for its full dossier (**9-axis spider chart**, **key universities & labs**, **key companies**, **verified national AI voices**, **strategic AI assets**, **2×2 SWOT + 4 red lines**, and **bottom `<details>` scoring breakdown**).*

| Rank | Country / Bloc *(Scorecard + SWOT)* | Region | **Overall 2026** | Per-Capita Intensity | Next-Gen & Edge | **Workforce Skill** | **2030F** | Standalone SWOT | Spider Chart | Country AI Voices |
| :---: | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `1` | **[United States (`US`)](countries/us-united-states.md)** | `North America` | **`80.4%`** | `79.8%` | `58.0%` | **`79.5%`** | **`87.2%`** | [SWOT & Red Lines](countries/us-united-states-swot.md) | [Spider Chart](images/radars/us-united-states-9axis-radar.png) | [🗣️ `99` Voices](https://github.com/world-ai-observatory/global-ai-voices/blob/main/Global-AI-Voices-United-States.md) |
| `2` | **[China (`CN`)](countries/cn-china.md)** | `Asia-Pacific` | **`73.3%`** | `64.2%` | `54.0%` | **`68.0%`** | **`81.7%`** | [SWOT & Red Lines](countries/cn-china-swot.md) | [Spider Chart](images/radars/cn-china-9axis-radar.png) | [🗣️ `52` Voices](https://github.com/world-ai-observatory/global-ai-voices/blob/main/Global-AI-Voices-China.md) |
| `3` | **[United Kingdom (`UK`)](countries/uk-united-kingdom.md)** | `Europe (G10)` | **`64.8%`** | `76.5%` | `49.5%` | **`77.5%`** | **`68.8%`** | [SWOT & Red Lines](countries/uk-united-kingdom-swot.md) | [Spider Chart](images/radars/uk-united-kingdom-9axis-radar.png) | [🗣️ `92` Voices](https://github.com/world-ai-observatory/global-ai-voices/blob/main/Global-AI-Voices-United-Kingdom.md) |
| `4` | **[Singapore (`SG`)](countries/sg-singapore.md)** | `Asia-Pacific` | **`62.8%`** | `89.6%` | `52.5%` | **`91.5%`** | **`68.4%`** | [SWOT & Red Lines](countries/sg-singapore-swot.md) | [Spider Chart](images/radars/sg-singapore-9axis-radar.png) | [🗣️ `94` Voices](https://github.com/world-ai-observatory/global-ai-voices/blob/main/Global-AI-Voices-Singapore.md) |
| `5` | **[South Korea (`KR`)](countries/kr-south-korea.md)** | `Asia-Pacific` | **`62.3%`** | `78.4%` | `52.0%` | **`82.5%`** | **`68.5%`** | [SWOT & Red Lines](countries/kr-south-korea-swot.md) | [Spider Chart](images/radars/kr-south-korea-9axis-radar.png) | [🗣️ `81` Voices](https://github.com/world-ai-observatory/global-ai-voices/blob/main/Global-AI-Voices-South-Korea.md) |
| `6` | **[France (`FR`)](countries/fr-france.md)** | `Europe (G10)` | **`61.9%`** | `72.4%` | `49.0%` | **`75.5%`** | **`66.8%`** | [SWOT & Red Lines](countries/fr-france-swot.md) | [Spider Chart](images/radars/fr-france-9axis-radar.png) | [🗣️ `94` Voices](https://github.com/world-ai-observatory/global-ai-voices/blob/main/Global-AI-Voices-France.md) |
| `7` | **[Germany (`DE`)](countries/de-germany.md)** | `Europe (G10)` | **`61.6%`** | `72.0%` | `53.5%` | **`80.5%`** | **`66.4%`** | [SWOT & Red Lines](countries/de-germany-swot.md) | [Spider Chart](images/radars/de-germany-9axis-radar.png) | [🗣️ `91` Voices](https://github.com/world-ai-observatory/global-ai-voices/blob/main/Global-AI-Voices-Germany.md) |
| `8` | **[Canada (`CA`)](countries/ca-canada.md)** | `North America (G10)` | **`61.0%`** | `74.2%` | `47.5%` | **`79.0%`** | **`65.1%`** | [SWOT & Red Lines](countries/ca-canada-swot.md) | [Spider Chart](images/radars/ca-canada-9axis-radar.png) | [🗣️ `91` Voices](https://github.com/world-ai-observatory/global-ai-voices/blob/main/Global-AI-Voices-Canada.md) |
| `9` | **[Switzerland (`CH`)](countries/ch-switzerland.md)** | `Europe (G10)` | **`60.6%`** | `86.4%` | `52.5%` | **`90.2%`** | **`65.0%`** | [SWOT & Red Lines](countries/ch-switzerland-swot.md) | [Spider Chart](images/radars/ch-switzerland-9axis-radar.png) | [🗣️ `72` Voices](https://github.com/world-ai-observatory/global-ai-voices/blob/main/Global-AI-Voices-Switzerland.md) |
| `10` | **[Japan (`JP`)](countries/jp-japan.md)** | `Asia-Pacific (G10)` | **`60.2%`** | `71.4%` | `53.0%` | **`81.0%`** | **`65.4%`** | [SWOT & Red Lines](countries/jp-japan-swot.md) | [Spider Chart](images/radars/jp-japan-9axis-radar.png) | [🗣️ `88` Voices](https://github.com/world-ai-observatory/global-ai-voices/blob/main/Global-AI-Voices-Japan.md) |
| `11` | **[Israel (`IL`)](countries/il-israel.md)** | `Middle East` | **`59.7%`** | `86.0%` | `49.5%` | **`88.5%`** | **`63.7%`** | [SWOT & Red Lines](countries/il-israel-swot.md) | [Spider Chart](images/radars/il-israel-9axis-radar.png) | [🗣️ `75` Voices](https://github.com/world-ai-observatory/global-ai-voices/blob/main/Global-AI-Voices-Israel.md) |
| `12` | **[United Arab Emirates (`AE`)](countries/ae-united-arab-emirates.md)** | `Middle East` | **`59.3%`** | `84.8%` | `44.5%` | **`74.5%`** | **`65.1%`** | [SWOT & Red Lines](countries/ae-united-arab-emirates-swot.md) | [Spider Chart](images/radars/ae-united-arab-emirates-9axis-radar.png) | [🗣️ `87` Voices](https://github.com/world-ai-observatory/global-ai-voices/blob/main/Global-AI-Voices-United-Arab-Emirates.md) |
| `Bloc` | **[European Union (EU-27 Bloc) (`EU27`)](countries/eu27-european-union-eu27.md)** | `Europe (Bloc)` | **`58.2%`** | `60.8%` | `47.0%` | **`72.5%`** | **`62.8%`** | [SWOT & Red Lines](countries/eu27-european-union-eu27-swot.md) | [Spider Chart](images/radars/eu27-european-union-eu27-9axis-radar.png) | [🗣️ `52` Voices](https://github.com/world-ai-observatory/global-ai-voices/blob/main/Global-AI-Voices-European-Union.md) |
| `13` | **[Taiwan (`TW`)](countries/tw-taiwan.md)** | `Asia-Pacific` | **`57.1%`** | `82.0%` | `51.5%` | **`80.2%`** | **`62.1%`** | [SWOT & Red Lines](countries/tw-taiwan-swot.md) | [Spider Chart](images/radars/tw-taiwan-9axis-radar.png) | [🗣️ `74` Voices](https://github.com/world-ai-observatory/global-ai-voices/blob/main/Global-AI-Voices-Taiwan.md) |
| `14` | **[Netherlands (`NL`)](countries/nl-netherlands.md)** | `Europe (G10)` | **`56.8%`** | `79.5%` | `47.5%` | **`84.2%`** | **`61.0%`** | [SWOT & Red Lines](countries/nl-netherlands-swot.md) | [Spider Chart](images/radars/nl-netherlands-9axis-radar.png) | [🗣️ `95` Voices](https://github.com/world-ai-observatory/global-ai-voices/blob/main/Global-AI-Voices-Netherlands.md) |
| `15` | **[India (`IN`)](countries/in-india.md)** | `Asia-Pacific` | **`56.6%`** | `52.8%` | `43.5%` | **`49.5%`** | **`65.4%`** | [SWOT & Red Lines](countries/in-india-swot.md) | [Spider Chart](images/radars/in-india-9axis-radar.png) | [🗣️ `98` Voices](https://github.com/world-ai-observatory/global-ai-voices/blob/main/Global-AI-Voices-India.md) |
| `16` | **[Finland (`FI`)](countries/fi-finland.md)** | `Europe (Nordics)` | **`56.1%`** | `81.8%` | `45.5%` | **`86.4%`** | **`60.1%`** | [SWOT & Red Lines](countries/fi-finland-swot.md) | [Spider Chart](images/radars/fi-finland-9axis-radar.png) | [🗣️ `81` Voices](https://github.com/world-ai-observatory/global-ai-voices/blob/main/Global-AI-Voices-Finland.md) |
| `17` | **[Sweden (`SE`)](countries/se-sweden.md)** | `Europe (G10)` | **`56.0%`** | `79.0%` | `46.5%` | **`84.0%`** | **`60.3%`** | [SWOT & Red Lines](countries/se-sweden-swot.md) | [Spider Chart](images/radars/se-sweden-9axis-radar.png) | [🗣️ `79` Voices](https://github.com/world-ai-observatory/global-ai-voices/blob/main/Global-AI-Voices-Sweden.md) |
| `18` | **[Denmark (`DK`)](countries/dk-denmark.md)** | `Europe (Nordics)` | **`55.6%`** | `82.4%` | `45.5%` | **`86.0%`** | **`59.7%`** | [SWOT & Red Lines](countries/dk-denmark-swot.md) | [Spider Chart](images/radars/dk-denmark-9axis-radar.png) | [🗣️ `94` Voices](https://github.com/world-ai-observatory/global-ai-voices/blob/main/Global-AI-Voices-Denmark.md) |
| `19` | **[Australia (`AU`)](countries/au-australia.md)** | `Asia-Pacific` | **`53.3%`** | `73.8%` | `44.5%` | **`77.2%`** | **`57.2%`** | [SWOT & Red Lines](countries/au-australia-swot.md) | [Spider Chart](images/radars/au-australia-9axis-radar.png) | [🗣️ `94` Voices](https://github.com/world-ai-observatory/global-ai-voices/blob/main/Global-AI-Voices-Australia.md) |
| `20` | **[Norway (`NO`)](countries/no-norway.md)** | `Europe (Nordics)` | **`52.5%`** | `79.2%` | `43.5%` | **`81.8%`** | **`56.3%`** | [SWOT & Red Lines](countries/no-norway-swot.md) | [Spider Chart](images/radars/no-norway-9axis-radar.png) | [🗣️ `76` Voices](https://github.com/world-ai-observatory/global-ai-voices/blob/main/Global-AI-Voices-Norway.md) |
| `21` | **[Ireland (`IE`)](countries/ie-ireland.md)** | `Europe` | **`51.1%`** | `79.8%` | `41.0%` | **`78.6%`** | **`54.7%`** | [SWOT & Red Lines](countries/ie-ireland-swot.md) | [Spider Chart](images/radars/ie-ireland-9axis-radar.png) | [🗣️ `95` Voices](https://github.com/world-ai-observatory/global-ai-voices/blob/main/Global-AI-Voices-Ireland.md) |
| `22` | **[Italy (`IT`)](countries/it-italy.md)** | `Europe (G10)` | **`51.1%`** | `60.2%` | `43.5%` | **`64.5%`** | **`55.3%`** | [SWOT & Red Lines](countries/it-italy-swot.md) | [Spider Chart](images/radars/it-italy-9axis-radar.png) | [🗣️ `81` Voices](https://github.com/world-ai-observatory/global-ai-voices/blob/main/Global-AI-Voices-Italy.md) |
| `23` | **[Saudi Arabia (`SA`)](countries/sa-saudi-arabia.md)** | `Middle East` | **`50.8%`** | `65.5%` | `39.5%` | **`58.5%`** | **`57.2%`** | [SWOT & Red Lines](countries/sa-saudi-arabia-swot.md) | [Spider Chart](images/radars/sa-saudi-arabia-9axis-radar.png) | [🗣️ `82` Voices](https://github.com/world-ai-observatory/global-ai-voices/blob/main/Global-AI-Voices-Saudi-Arabia.md) |
| `24` | **[Spain (`ES`)](countries/es-spain.md)** | `Europe` | **`50.6%`** | `65.8%` | `42.5%` | **`68.5%`** | **`55.1%`** | [SWOT & Red Lines](countries/es-spain-swot.md) | [Spider Chart](images/radars/es-spain-9axis-radar.png) | [🗣️ `82` Voices](https://github.com/world-ai-observatory/global-ai-voices/blob/main/Global-AI-Voices-Spain.md) |
| `25` | **[Estonia (`EE`)](countries/ee-estonia.md)** | `Europe (Baltics)` | **`50.1%`** | `83.8%` | `43.0%` | **`85.5%`** | **`54.0%`** | [SWOT & Red Lines](countries/ee-estonia-swot.md) | [Spider Chart](images/radars/ee-estonia-9axis-radar.png) | [🗣️ `93` Voices](https://github.com/world-ai-observatory/global-ai-voices/blob/main/Global-AI-Voices-Estonia.md) |
| `26` | **[Austria (`AT`)](countries/at-austria.md)** | `Europe` | **`49.8%`** | `71.5%` | `46.0%` | **`77.8%`** | **`53.6%`** | [SWOT & Red Lines](countries/at-austria-swot.md) | [Spider Chart](images/radars/at-austria-9axis-radar.png) | [🗣️ `92` Voices](https://github.com/world-ai-observatory/global-ai-voices/blob/main/Global-AI-Voices-Austria.md) |
| `27` | **[Belgium (`BE`)](countries/be-belgium.md)** | `Europe (G10)` | **`49.8%`** | `69.5%` | `44.5%` | **`75.5%`** | **`53.5%`** | [SWOT & Red Lines](countries/be-belgium-swot.md) | [Spider Chart](images/radars/be-belgium-9axis-radar.png) | [🗣️ `100` Voices](https://github.com/world-ai-observatory/global-ai-voices/blob/main/Global-AI-Voices-Belgium.md) |
| `28` | **[Luxembourg (`LU`)](countries/lu-luxembourg.md)** | `Europe` | **`48.2%`** | `80.5%` | `41.0%` | **`78.0%`** | **`51.4%`** | [SWOT & Red Lines](countries/lu-luxembourg-swot.md) | [Spider Chart](images/radars/lu-luxembourg-9axis-radar.png) | [🗣️ `94` Voices](https://github.com/world-ai-observatory/global-ai-voices/blob/main/Global-AI-Voices-Luxembourg.md) |
| `29` | **[Poland (`PL`)](countries/pl-poland.md)** | `Europe (CEE)` | **`47.0%`** | `63.0%` | `41.5%` | **`73.0%`** | **`52.1%`** | [SWOT & Red Lines](countries/pl-poland-swot.md) | [Spider Chart](images/radars/pl-poland-9axis-radar.png) | [🗣️ `97` Voices](https://github.com/world-ai-observatory/global-ai-voices/blob/main/Global-AI-Voices-Poland.md) |
| `30` | **[Qatar (`QA`)](countries/qa-qatar.md)** | `Middle East` | **`46.4%`** | `73.5%` | `37.0%` | **`61.0%`** | **`50.9%`** | [SWOT & Red Lines](countries/qa-qatar-swot.md) | [Spider Chart](images/radars/qa-qatar-9axis-radar.png) | [🗣️ `93` Voices](https://github.com/world-ai-observatory/global-ai-voices/blob/main/Global-AI-Voices-Qatar.md) |
| `31` | **[Czechia (`CZ`)](countries/cz-czechia.md)** | `Europe (CEE)` | **`45.5%`** | `64.8%` | `41.0%` | **`73.5%`** | **`49.4%`** | [SWOT & Red Lines](countries/cz-czechia-swot.md) | [Spider Chart](images/radars/cz-czechia-9axis-radar.png) | [🗣️ `81` Voices](https://github.com/world-ai-observatory/global-ai-voices/blob/main/Global-AI-Voices-Czechia.md) |
| `32` | **[New Zealand (`NZ`)](countries/nz-new-zealand.md)** | `Asia-Pacific` | **`45.4%`** | `72.0%` | `39.5%` | **`74.8%`** | **`48.8%`** | [SWOT & Red Lines](countries/nz-new-zealand-swot.md) | [Spider Chart](images/radars/nz-new-zealand-9axis-radar.png) | [🗣️ `76` Voices](https://github.com/world-ai-observatory/global-ai-voices/blob/main/Global-AI-Voices-New-Zealand.md) |
| `33` | **[Portugal (`PT`)](countries/pt-portugal.md)** | `Europe` | **`44.4%`** | `63.2%` | `38.5%` | **`67.8%`** | **`48.2%`** | [SWOT & Red Lines](countries/pt-portugal-swot.md) | [Spider Chart](images/radars/pt-portugal-9axis-radar.png) | [🗣️ `82` Voices](https://github.com/world-ai-observatory/global-ai-voices/blob/main/Global-AI-Voices-Portugal.md) |
| `34` | **[Brazil (`BR`)](countries/br-brazil.md)** | `Latin America` | **`43.9%`** | `50.8%` | `36.0%` | **`51.5%`** | **`49.3%`** | [SWOT & Red Lines](countries/br-brazil-swot.md) | [Spider Chart](images/radars/br-brazil-9axis-radar.png) | [🗣️ `96` Voices](https://github.com/world-ai-observatory/global-ai-voices/blob/main/Global-AI-Voices-Brazil.md) |
| `35` | **[Malaysia (`MY`)](countries/my-malaysia.md)** | `Asia-Pacific (ASEAN)` | **`43.8%`** | `60.5%` | `36.5%` | **`59.5%`** | **`49.4%`** | [SWOT & Red Lines](countries/my-malaysia-swot.md) | [Spider Chart](images/radars/my-malaysia-9axis-radar.png) | [🗣️ `97` Voices](https://github.com/world-ai-observatory/global-ai-voices/blob/main/Global-AI-Voices-Malaysia.md) |
| `36` | **[Ukraine (`UA`)](countries/ua-ukraine.md)** | `Europe` | **`41.8%`** | `58.5%` | `44.0%` | **`67.5%`** | **`46.6%`** | [SWOT & Red Lines](countries/ua-ukraine-swot.md) | [Spider Chart](images/radars/ua-ukraine-9axis-radar.png) | [🗣️ `75` Voices](https://github.com/world-ai-observatory/global-ai-voices/blob/main/Global-AI-Voices-Ukraine.md) |
| `37` | **[Chile (`CL`)](countries/cl-chile.md)** | `Latin America` | **`41.7%`** | `61.5%` | `35.5%` | **`63.5%`** | **`45.7%`** | [SWOT & Red Lines](countries/cl-chile-swot.md) | [Spider Chart](images/radars/cl-chile-9axis-radar.png) | [🗣️ `83` Voices](https://github.com/world-ai-observatory/global-ai-voices/blob/main/Global-AI-Voices-Chile.md) |
| `38` | **[Greece (`GR`)](countries/gr-greece.md)** | `Europe` | **`41.7%`** | `57.0%` | `36.5%` | **`62.8%`** | **`45.4%`** | [SWOT & Red Lines](countries/gr-greece-swot.md) | [Spider Chart](images/radars/gr-greece-9axis-radar.png) | [🗣️ `73` Voices](https://github.com/world-ai-observatory/global-ai-voices/blob/main/Global-AI-Voices-Greece.md) |
| `39` | **[Turkey (`TR`)](countries/tr-turkey.md)** | `Europe / Middle East` | **`41.6%`** | `52.0%` | `37.0%` | **`55.5%`** | **`46.2%`** | [SWOT & Red Lines](countries/tr-turkey-swot.md) | [Spider Chart](images/radars/tr-turkey-9axis-radar.png) | [🗣️ `95` Voices](https://github.com/world-ai-observatory/global-ai-voices/blob/main/Global-AI-Voices-Turkey.md) |
| `40` | **[Romania (`RO`)](countries/ro-romania.md)** | `Europe (CEE)` | **`40.8%`** | `57.6%` | `37.5%` | **`65.5%`** | **`44.6%`** | [SWOT & Red Lines](countries/ro-romania-swot.md) | [Spider Chart](images/radars/ro-romania-9axis-radar.png) | [🗣️ `76` Voices](https://github.com/world-ai-observatory/global-ai-voices/blob/main/Global-AI-Voices-Romania.md) |
| `41` | **[Vietnam (`VN`)](countries/vn-vietnam.md)** | `Asia-Pacific (ASEAN)` | **`40.0%`** | `50.2%` | `34.5%` | **`55.0%`** | **`46.2%`** | [SWOT & Red Lines](countries/vn-vietnam-swot.md) | [Spider Chart](images/radars/vn-vietnam-9axis-radar.png) | [🗣️ `75` Voices](https://github.com/world-ai-observatory/global-ai-voices/blob/main/Global-AI-Voices-Vietnam.md) |
| `42` | **[Argentina (`AR`)](countries/ar-argentina.md)** | `Latin America` | **`38.1%`** | `54.2%` | `33.0%` | **`58.0%`** | **`42.0%`** | [SWOT & Red Lines](countries/ar-argentina-swot.md) | [Spider Chart](images/radars/ar-argentina-9axis-radar.png) | [🗣️ `92` Voices](https://github.com/world-ai-observatory/global-ai-voices/blob/main/Global-AI-Voices-Argentina.md) |
| `43` | **[Thailand (`TH`)](countries/th-thailand.md)** | `Asia-Pacific (ASEAN)` | **`37.6%`** | `47.0%` | `31.0%` | **`48.5%`** | **`42.5%`** | [SWOT & Red Lines](countries/th-thailand-swot.md) | [Spider Chart](images/radars/th-thailand-9axis-radar.png) | [🗣️ `70` Voices](https://github.com/world-ai-observatory/global-ai-voices/blob/main/Global-AI-Voices-Thailand.md) |
| `44` | **[Mexico (`MX`)](countries/mx-mexico.md)** | `North America / LATAM` | **`37.0%`** | `47.2%` | `32.5%` | **`48.0%`** | **`41.5%`** | [SWOT & Red Lines](countries/mx-mexico-swot.md) | [Spider Chart](images/radars/mx-mexico-9axis-radar.png) | [🗣️ `91` Voices](https://github.com/world-ai-observatory/global-ai-voices/blob/main/Global-AI-Voices-Mexico.md) |
| `45` | **[Indonesia (`ID`)](countries/id-indonesia.md)** | `Asia-Pacific (ASEAN)` | **`37.0%`** | `44.5%` | `30.5%` | **`43.0%`** | **`42.5%`** | [SWOT & Red Lines](countries/id-indonesia-swot.md) | [Spider Chart](images/radars/id-indonesia-9axis-radar.png) | [🗣️ `90` Voices](https://github.com/world-ai-observatory/global-ai-voices/blob/main/Global-AI-Voices-Indonesia.md) |
| `46` | **[South Africa (`ZA`)](countries/za-south-africa.md)** | `Africa` | **`36.6%`** | `47.8%` | `31.5%` | **`44.5%`** | **`40.4%`** | [SWOT & Red Lines](countries/za-south-africa-swot.md) | [Spider Chart](images/radars/za-south-africa-9axis-radar.png) | [🗣️ `82` Voices](https://github.com/world-ai-observatory/global-ai-voices/blob/main/Global-AI-Voices-South-Africa.md) |
| `47` | **[Egypt (`EG`)](countries/eg-egypt.md)** | `Africa / MENA` | **`35.2%`** | `45.2%` | `28.5%` | **`42.5%`** | **`39.5%`** | [SWOT & Red Lines](countries/eg-egypt-swot.md) | [Spider Chart](images/radars/eg-egypt-9axis-radar.png) | [🗣️ `68` Voices](https://github.com/world-ai-observatory/global-ai-voices/blob/main/Global-AI-Voices-Egypt.md) |
| `48` | **[Colombia (`CO`)](countries/co-colombia.md)** | `Latin America` | **`35.1%`** | `48.8%` | `29.5%` | **`47.5%`** | **`39.3%`** | [SWOT & Red Lines](countries/co-colombia-swot.md) | [Spider Chart](images/radars/co-colombia-9axis-radar.png) | [🗣️ `82` Voices](https://github.com/world-ai-observatory/global-ai-voices/blob/main/Global-AI-Voices-Colombia.md) |
| `49` | **[Philippines (`PH`)](countries/ph-philippines.md)** | `Asia-Pacific (ASEAN)` | **`35.1%`** | `47.0%` | `29.0%` | **`47.0%`** | **`39.7%`** | [SWOT & Red Lines](countries/ph-philippines-swot.md) | [Spider Chart](images/radars/ph-philippines-9axis-radar.png) | [🗣️ `84` Voices](https://github.com/world-ai-observatory/global-ai-voices/blob/main/Global-AI-Voices-Philippines.md) |
| `50` | **[Kenya (`KE`)](countries/ke-kenya.md)** | `Africa` | **`34.0%`** | `45.8%` | `29.0%` | **`41.5%`** | **`38.8%`** | [SWOT & Red Lines](countries/ke-kenya-swot.md) | [Spider Chart](images/radars/ke-kenya-9axis-radar.png) | [🗣️ `82` Voices](https://github.com/world-ai-observatory/global-ai-voices/blob/main/Global-AI-Voices-Kenya.md) |
| `51` | **[Nigeria (`NG`)](countries/ng-nigeria.md)** | `Africa` | **`33.3%`** | `41.8%` | `28.0%` | **`39.5%`** | **`38.5%`** | [SWOT & Red Lines](countries/ng-nigeria-swot.md) | [Spider Chart](images/radars/ng-nigeria-9axis-radar.png) | [🗣️ `94` Voices](https://github.com/world-ai-observatory/global-ai-voices/blob/main/Global-AI-Voices-Nigeria.md) |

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

### Which countries rank in the Top 10 in AI in 2026?
In the 2026 Global AI Nations Scorecard, the Top 10 sovereign nations are: **`#1` United States (`80.4%`, Tier 1)**, **`#2` China (`73.3%`, Tier 1)**, **`#3` United Kingdom (`64.8%`, Tier 2)**, **`#4` Singapore (`62.8%` overall; `#1` world Per-Capita Intensity `89.6%`)**, **`#5` South Korea (`62.3%`)**, **`#6` France (`61.9%`)**, **`#7` Germany (`61.6%`)**, **`#8` Canada (`61.0%`)**, **`#9` Switzerland (`60.6%`; `#2` Per-Capita Intensity `86.4%`)**, and **`#10` Japan (`60.2%`)**, with the **EU-27 Bloc** scoring **`58.2%`**.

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
- 📄 **Methodology & Trajectory Studies:** [How to Derive a National AI Scorecard](https://www.iunera.com/kraken/how-to-derive-national-ai-capability-and-future-scorecard/) · [17-Country Demographics & Grid Analysis](https://www.iunera.com/kraken/global-ai-country-scorecard-comparison-demographics-brain-drain-2026-2027/) · [Future AI Readiness (`AI 1.0–4.0`)](https://www.iunera.com/kraken/future-ai-readiness-index-2026-ai-1-to-4-paradigms/) · [AI 2030 Trajectory Study](https://www.iunera.com/kraken/ai-2030-predictions-country-scores-paradigm-leadership-trajectory/) · [Kraken Research Hub (`iunera.com`)](https://www.iunera.com/kraken/).

---

## Selected Methodological & Next-Gen AI Literature

- **[Stanford HAI — Artificial Intelligence Index Report (Annual Global Indicators)](https://hai.stanford.edu/ai-index)** — Institutional macro-indicators for private investment, foundation models, and national R&D.
- **[OECD.AI Policy Observatory & PIAAC Workforce Skills Telemetry](https://oecd.ai/)** — Cross-country harmonized enterprise AI diffusion and adult quantitative skill baselines.
- **[Trinh et al. (Nature, 2024) — AlphaGeometry: Olympiad Geometry without Human Demonstrations](https://www.nature.com/articles/s41586-023-06747-5)** — Empirical benchmark for Dimension 8 hybrid neural-plus-symbolic deduction engines.
- **[Henry Kautz's Six-Type Neuro-Symbolic Taxonomy & Post-LLM Readiness](https://www.iunera.com/kraken/neuro-symbolic-ai/six-types-of-neuro-symbolic-ai-kautz-taxonomy-and-alphageometry/)** — Architectural classification underpinning Dimension 8 (`Next-Gen & Edge`) hybrid reasoning indicators.
- **[European Sovereign Compute, Industrial Power Physics & Applied AI Strategy](https://www.iunera.com/kraken/enterprise-ai/germany-in-agi-land-why-europe-runs-wrong-ai-race/)** — Empirical analysis of industrial electricity costs (`ct/kWh`), EuroHPC utilization, and domain-specific AI ROI.
- **[Local CPU/NPU Neuro-Symbolic Runtime Reference (YPipe)](https://ypipe.com/)** — Reference architecture pairing compact local models with deterministic symbolic solvers and air-gapped data pipelines.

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
