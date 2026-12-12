# Transparent Scoring Methodology: 9 Plain-English Dimensions, 95 Empirical Indicators & Mathematical Derivation

This document specifies **all measurement domains, primary institutional data sources, normalization formulas, and weights** behind the Global AI Nations Scorecard (`CC BY 4.0`).

> **📖 Re-Executable Agentic Verifiable Ranking (`SCORING-CRITERIA.md` & `criteria-prompts/`):** Unlike static consulting spreadsheets or subjective *"LLM-as-a-Judge"* ratings, every criterion in this scorecard is designed for **re-executable agentic verification**—agents retrieve URL-cited `(raw_value, unit, year, source_url)` facts via **[`criteria-prompts/`](criteria-prompts/README.md)** while the closed-form equations below compute all `0–100%` scores deterministically. For the full indicator critique and candidate `v2.0` telemetry signals, read **[`SCORING-CRITERIA.md`](SCORING-CRITERIA.md)** · [← Master Leaderboard (`README.md`)](README.md).

---

## 1. Master Weighted Formula (`Sum of Weights = 100.0%`)

For each country $c$ and year $t$, the **Overall National AI Score** ($S_{c,t} \in [0, 100\%]$) is the weighted linear sum of nine standardized `0–100%` dimensions, balancing **Strategic Scale (`56%`)** with **Adoption, Governance, Next-Gen Efficiency & Per-Capita Workforce Skill (`44%`)**:

$$S_{c,t} = \sum_{s=1}^{9} W_s \cdot D_{c,s,t}, \qquad \sum_{s=1}^{9} W_s = 1.00$$

| Radar Label | Weight | What Is Measured & Primary Telemetry / Audited Ledger Sources (`Zero Third-Party Indices`) |
| :--- | :---: | :--- |
| **1. AI Models** *(LLMs & Benchmarks)* | **`16.0%`** | Notable foundation, frontier & specialized models ([Epoch AI Notable Models CSV](https://epoch.ai/data/notable_ai_models.csv)), live 30-day open-weight downloads ([Hugging Face Hub API](https://huggingface.co/models)), top-1% cited AI breakthroughs ([OpenAlex](https://api.openalex.org/)), and `FineWeb-2` clean native-language token commons. |
| **2. Startup Capital** *(VC & Unicorns)* | **`15.0%`** | Audited annual private & sovereign AI venture capital (`$B` & `% of GDP`), named `>=$1B` AI unicorns, flagship `>=$10M` AI scaleups, and domestic institutional/pension LPs ([`data/ledgers/vc-rounds-and-unicorns.csv`](data/ledgers/vc-rounds-and-unicorns.csv)). |
| **3. Compute & Power** *(GPUs & Grid)* | **`13.0%`** | Deployed [TOP500](https://www.top500.org/) `Rmax` PFLOPS & `Green500` `GFlops/W` efficiency, low-carbon electricity share & TWh generation ([Ember / OWID](https://ember-climate.org/data/)), audited semiconductor & sovereign HPC chokepoints ([`data/ledgers/silicon-and-sovereign-compute.csv`](data/ledgers/silicon-and-sovereign-compute.csv)), and per-capita cloud/code velocity. |
| **4. Research & Code** *(Papers, IP & OSS)* | **`12.0%`** | Peer-reviewed AI publications (`2022–2026`) & high-citation share ([OpenAlex REST API](https://api.openalex.org/)), [WIPO](https://www.wipo.int/ipstats/) granted AI/ICT patents, [GitHub Innovation Graph](https://github.com/github/innovationgraph) (`CC0`) developer & push density, and [UNESCO UIS](https://data.uis.unesco.org/) `GERD % GDP`. |
| **5. AI Talent** *(Researchers & Flow)* | **`8.0%`** | Longitudinal cross-border AI researcher retention & net brain-gain/drain across `3,200` top-cited AI scientists ([OpenAlex Authors API](https://api.openalex.org/) — replacing discontinued *MacroPolo*), active AI authors per million workers, `UNESCO` STEM graduate share, and `UN WPP` median age. |
| **6. Real Adoption** *(Clinical, Code & Robots)* | **`11.0%`** | IRB-registered hospital clinical AI trials ([NIH ClinicalTrials.gov REST API v2](https://clinicaltrials.gov/)), per-capita public software repository diffusion (`GitHub Innovation Graph`), and official [UN Comtrade `HS 8479.50`](https://comtradeplus.un.org/) physical industrial robot imports & exports (replacing paywalled *IFR* reports). |
| **7. Clear Rules** *(Statutory & Open Data)* | **`7.0%`** | `.gov`-cited 8-point statutory audit (funded strategy, live sandboxes, statutory TDM copyright clarity, compute vouchers, open data APIs, AI safety body, talent visa, single-window legal certainty in [`data/ledgers/statutory-8point-audit.csv`](data/ledgers/statutory-8point-audit.csv)) + [Open Data Watch ODIN](https://odin.opendatawatch.com/). |
| **8. Next-Gen & Edge** *(Beyond-LLM & NPU)* | **`10.0%`** | Post-LLM readiness (`FAIRI`): `OpenAlex` neuro-symbolic, formal verification & causal AI output, edge NPU/power-semiconductor hardware capability, embodied robotics R&D + `HS 8479.50` trade, and **inverted industrial electricity tariff (`US ct/kWh` via [Eurostat `nrg_pc_205`](https://ec.europa.eu/eurostat) & national energy regulators)**. |
| **9. Workforce Skill** *(Human Multiplier)* | **`8.0%`** | **Per-capita Human-AI Reinforcement (`HAIR`):** `25%` STEM & published researcher density, `25%` per-worker industrial robotics & clinical AI trial practitioner density, `25%` `GitHub` developers per `1,000` labor-force workers, and `25%` open-source push velocity + [Global AI Voices](https://world-ai-observatory.github.io/global-ai-voices/) verified educator substance. |

---

## 2. Why Both Overall Score & Per-Capita Intensity Are Reported

Existing global trackers often confuse readers because pure-volume indices rank India or Germany far above Switzerland and Singapore, while per-capita readiness indices rank small Nordic or Baltic states ahead of Britain, France, and Japan.

Reporting **both** tracks resolves this cleanly:
1. **Overall Score (`Unified 2026`):** Reflects actual global capability combined with structural quality — placing **United States (`#1`)**, **China (`#2`)**, **United Kingdom (`#3`)**, **Singapore (`#4`)**, **South Korea (`#5`)**, **France (`#6`)**, **Germany (`#7`)**, **Canada (`#8`)**, and **Japan (`#10`)** in realistic global tiers.
2. **Per-Capita Intensity & Workforce Skill Multiplier:** Highlights compact, high-density ecosystems (**Singapore `89.6%`**, **Switzerland `86.4%`**, **Israel `86.0%`**, **UAE `84.8%`**, **Estonia `83.8%`**, **Denmark `82.4%`**, **Taiwan `82.0%`**, **Finland `81.8%`**) whose skilled citizens extract maximum leverage per worker.

---

## 3. Normalization & 2030 Projection Equations

- **Bounded Linear Indicators:** $p = \text{clip}_{[0,100]}\!\left(\frac{x - L}{U - L}\times 100\right)$.
- **Power-Law Scale Indicators** (VC `$B`, GPU FLOPs, developer & robot totals against frontier ceiling $A$): $p = \min\!\left(100, \frac{\ln(1+x)}{\ln(1+A)}\times 100\right)$.
- **Inverted Friction / Cost Indicators** (`ct/kWh` industrial power price, $/task, regulatory uncertainty %): $p^{\text{inv}} = 100 - p$.
- **2030 Trajectory (`2030F`):** Damped momentum from `2023–2026` adjusted for demographic workforce trajectory, clean grid headroom, and next-gen/skill compounding.

---

## 4. Next-Gen (`AI 3.0`) & Sovereign Compute Reference Studies

- [Henry Kautz's Six-Type Neuro-Symbolic Taxonomy & Landmark Systems (From AlphaGeometry to Enterprise Agents)](https://www.iunera.com/kraken/neuro-symbolic-ai/six-types-of-neuro-symbolic-ai-kautz-taxonomy-and-alphageometry/)
- [What Is Neuro-Symbolic AI? Architecture, Formal Verification Loops & Design Patterns](https://www.iunera.com/kraken/neuro-symbolic-ai/what-is-neuro-symbolic-ai/)
- [Asymmetric Neuro-Symbolic AI Architecture on Commodity CPUs](https://www.iunera.com/kraken/neuro-symbolic-ai/asymmetric-neuro-symbolic-ai-architecture-cpus/)
- [European Sovereign Compute, Industrial Grid Physics & Applied AI Strategy](https://www.iunera.com/kraken/enterprise-ai/germany-in-agi-land-why-europe-runs-wrong-ai-race/)

---

## 5. Extended Empirical Literature & Next-Gen (`AI 3.0`) Studies (`iunera` — Neuro-Symbolic AI Lab)

While this GitHub repository provides the **open CSV dataset, 52 country spider charts, linked ecosystem directories, SWOT matrices, and copy-paste `criteria-prompts/`**, the companion long-form research articles below provide **narrative economic history, the 8 Methodological Dispute Registers (with sensitivity tornado charts), `W3C PROV-O` decision tables, and sector-specific policy analysis**:

- **Framework & Trajectory Studies:**
  - [How to Derive a Complete National AI Capability & Future Readiness Scorecard (`UNAS-91`): 9-Dimension Methodology & 8 Dispute Registers](https://www.iunera.com/kraken/how-to-derive-national-ai-capability-and-future-scorecard/)
  - [Global AI Country Comparison (`2023–2030F`): Why Demographics, Brain Drain, Grid Physics & Workforce Skill Decide Who Wins](https://www.iunera.com/kraken/global-ai-country-scorecard-comparison-demographics-brain-drain-2026-2027/)
  - [Future AI Readiness Index (`FAIRI = 36.7 / 100`): Measuring Transition From `AI 2.0` LLMs to `AI 3.0` & `AI 4.0`](https://www.iunera.com/kraken/future-ai-readiness-index-2026-ai-1-to-4-paradigms/)
  - [AI 2030 Predictions: Projecting National Scores, Paradigm Crossovers & Layer-by-Layer Leadership](https://www.iunera.com/kraken/ai-2030-predictions-country-scores-paradigm-leadership-trajectory/)
- **In-Depth Country & G10 Narrative Essays:**
  - [United States (`#1` · `80.4%`)](https://www.iunera.com/kraken/national-ai-scorecard-united-states-2026-2027/) · [China (`#2` · `73.3%`)](https://www.iunera.com/kraken/national-ai-scorecard-china-2026-2027/) · [United Kingdom (`#3` · `64.8%`)](https://www.iunera.com/kraken/national-ai-scorecard-uk-england-2026-2027/) · [Singapore (`#4` · `62.8%` / `89.6%` Intensity)](https://www.iunera.com/kraken/national-ai-scorecard-singapore-2026-2027/) · [France (`#6` · `61.9%`)](https://www.iunera.com/kraken/national-ai-scorecard-france-2026-2027/) · [Germany (`#7` · `61.6%`)](https://www.iunera.com/kraken/national-ai-scorecard-germany-2026-2027/) · [G10 Peers: Canada, Switzerland, Netherlands, Sweden & Belgium](https://www.iunera.com/kraken/national-ai-scorecard-g10-canada-switzerland-sweden-netherlands-2026-2027/) · [Japan (`#10` · `60.2%`)](https://www.iunera.com/kraken/national-ai-scorecard-japan-2026-2027/) · [European Union `EU-27` (`58.2%`)](https://www.iunera.com/kraken/national-ai-scorecard-european-union-2026-2027/) · [Italy (`#22` · `51.1%`)](https://www.iunera.com/kraken/national-ai-scorecard-italy-2026-2027/)
