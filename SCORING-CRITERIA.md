# National AI Scorecard — Complete Scoring Criteria, Critical Discussion & Candidate `v2.0` Signals

[← Global AI Nations Leaderboard (`README.md`)](README.md) · [🧪 Reproducible Criteria Prompts (`criteria-prompts/`)](criteria-prompts/README.md) · [Mathematical Formula Sheet (`METHODOLOGY.md`)](METHODOLOGY.md) · [🔬 Deep-Research Primary Reconstruction (`DEEP-RESEARCH-RECONSTRUCTION.md`)](DEEP-RESEARCH-RECONSTRUCTION.md) · [Raw Dataset (`CSV`)](data/global-ai-nations-scorecard.csv) · [Interactive Multi-Country Radar](https://world-ai-observatory.github.io/global-ai-nations-scorecard/)

This document provides an exhaustive, transparent audit of **every scoring dimension in the Global AI Nations Scorecard (`v1.x`, 95 empirical indicators)**—explaining **what each criterion measures, why it is weighted as it is, where its empirical blind spots lie**, and **which objective, publicly queryable new signals (`Google Trends`, `GitHub/PyPI` telemetry, technical influencer reach, open-data engagement, `Cloudflare Radar`, and grid queues)** are strong candidates for future `v2.0` editions.

> **🧪 Recreate or Refine Any Country Score & SWOT From Scratch:** Every criterion below links directly to its standardized, anti-hallucination data-acquisition and scoring prompt in **[`criteria-prompts/`](criteria-prompts/README.md)** (`01`–`09` for individual dimensions, **[`10-full-country-synthesis-swot-and-trajectory.md`](criteria-prompts/10-full-country-synthesis-swot-and-trajectory.md)** for full-country ecosystem/SWOT synthesis, and `v2-a`–`v2-h` for candidate objective telemetry).

---

## Table of Contents

0. [Architectural Principle: Re-Executable Agentic Verifiable Ranking & Objective Criteria Gate](#0-architectural-principle-re-executable-agentic-verifiable-ranking--objective-criteria-gate)
1. [Core Design Philosophy: Solving the "Superpower vs. Small-State" Paradox](#1-core-design-philosophy-solving-the-superpower-vs-small-state-paradox)
2. [Part I — Deep Dive & Critical Discussion of the 9 Current Scoring Dimensions (`Sum = 100%`)](#2-part-i--deep-dive--critical-discussion-of-the-9-current-scoring-dimensions-sum--100)
   - [Dimension 1: AI Models (`16%`) — LLMs, Specialized Models & Audited Benchmarks](#dimension-1-ai-models-16--llms-specialized-models--audited-benchmarks)
   - [Dimension 2: Startup Capital (`15%`) — Venture Funding, GDP Intensity & Scaleups](#dimension-2-startup-capital-15--venture-funding-gdp-intensity--scaleups)
   - [Dimension 3: Compute & Power (`13%`) — GPUs, Supercomputers, Silicon Chokepoints & Grid](#dimension-3-compute--power-13--gpus-supercomputers-silicon-chokepoints--grid)
   - [Dimension 4: Research & Code (`12%`) — High-Impact Papers, WIPO Patents & Open Source](#dimension-4-research--code-12--high-impact-papers-wipo-patents--open-source)
   - [Dimension 5: AI Talent (`8%`) — Elite Researchers, Net Migration & Demographics](#dimension-5-ai-talent-8--elite-researchers-net-migration--demographics)
   - [Dimension 6: Real-World Adoption (`11%`) — Enterprises, Citizens & Physical Robotics](#dimension-6-real-world-adoption-11--enterprises-citizens--physical-robotics)
   - [Dimension 7: Clear Regulation (`7%`) — Institutional Readiness Minus Legal Friction](#dimension-7-clear-regulation-7--institutional-readiness-minus-legal-friction)
   - [Dimension 8: Next-Gen & Edge AI (`10%`) — Post-LLM Verification, NPUs & Power Prices](#dimension-8-next-gen--edge-ai-10--post-llm-verification-npus--power-prices)
   - [Dimension 9: Workforce Skill Multiplier (`8%`) — Per-Capita Human Amplification (`HAIR`)](#dimension-9-workforce-skill-multiplier-8--per-capita-human-amplification-hair)
   - [Headline Companion Metrics: `Per-Capita Intensity` & `2023–2030F Trajectory`](#headline-companion-metrics-per-capita-intensity--20232030f-trajectory)
3. [Part II — Candidate Objective Criteria for Future Editions (`v2.0` Open Discussion)](#3-part-ii--candidate-objective-criteria-for-future-editions-v20-open-discussion)
   - [Candidate A: Search-Intent & Builder Topic Velocity (`Google Trends`, Search Volume & `Wikipedia` APIs)](#candidate-a-search-intent--builder-topic-velocity-google-trends-search-volume--wikipedia-apis)
   - [Candidate B: Live Open-Source Builder & Package Execution (`GitHub`, `Hugging Face` & `PyPI` BigQuery)](#candidate-b-live-open-source-builder--package-execution-github-hugging-face--pypi-bigquery)
   - [Candidate C: Technical AI Influencer & Educator Reach (`YouTube API`, `GitHub`, `OpenAlex`)](#candidate-c-technical-ai-influencer--educator-reach-youtube-api-github-openalex)
   - [Candidate D: Active Open-Data Engagement & Sovereign Token Commons (`OURdata`, Portal APIs, `FineWeb-2`)](#candidate-d-active-open-data-engagement--sovereign-token-commons-ourdata-portal-apis-fineweb-2)
   - [Candidate E: Network-Layer AI Traffic & Citizen Edge Hardware (`Cloudflare Radar` & `Steam Survey`)](#candidate-e-network-layer-ai-traffic--citizen-edge-hardware-cloudflare-radar--steam-survey)
   - [Candidate F: Grid Interconnection Queue Speed & Hourly Clean Megawatts (`Ember`, `ENTSO-E`, `EIA`)](#candidate-f-grid-interconnection-queue-speed--hourly-clean-megawatts-ember-entso-e-eia)
   - [Candidate G: Audited Regulated Deployments (`ClinicalTrials.gov` API & Medical/Industrial Clearances)](#candidate-g-audited-regulated-deployments-clinicaltrialsgov-api--medicalindustrial-clearances)
   - [Candidate H: Production AI Labor Demand (`Indeed Hiring Lab` & `OECD.AI` Job Telemetry)](#candidate-h-production-ai-labor-demand-indeed-hiring-lab--oecdai-job-telemetry)
4. [Part III — Comparative Feasibility & Gaming-Resistance Matrix of Candidate Signals](#4-part-iii--comparative-feasibility--gaming-resistance-matrix-of-candidate-signals)

---

## 0. Architectural Principle: Re-Executable Agentic Verifiable Ranking & Objective Criteria Gate

A ranking is only scientific if **independent observers—human analysts or autonomous research agents—can re-execute the exact same procedure from primary data and arrive at the same result**.

Both legacy consulting indices (which mix hard data with closed *Executive Opinion Surveys*) and naive *"LLM-as-a-Judge"* prompts (*"Rate Italy's AI ecosystem from 0 to 100"*) violate reproducibility. To make this benchmark a **Re-Executable Agentic Verifiable Ranking**, every current (`v1.x`) and candidate (`v2.0`) criterion in this repository must pass **four strict objectivity gates**:

1. **Publicly Auditable Primary Telemetry Only (Zero Opinion Polls):** Every sub-indicator (`S1.1`–`S9.4`) must originate in a published institutional statistical table, peer-reviewed registry, or queryable public API (`Epoch AI`, `TOP500`, `WIPO`, `Eurostat`, `GitHub Innovation Graph`, `PyPI` BigQuery, `Cloudflare Radar`, `ClinicalTrials.gov`). Subjective sentiment polls of executives or pundits are excluded as capability measures.
2. **Mandatory Provenance Tuple `(raw_value, unit, year, source_url)`:** When executing [`criteria-prompts/`](criteria-prompts/README.md), an AI agent is **never allowed to invent or subjectively judge a score**. Its sole task is retrieving verifiable raw numerators and denominators accompanied by canonical URLs and reference years.
3. **Closed-Form Deterministic Scoring (Agents Retrieve, Math Scores):** Converting raw empirical figures into `0–100%` scores and aggregating `D1..D9 -> Total Unified Score` is performed exclusively by fixed, closed-form equations (`Bounded Linear`, `Log Power-Law`, and `Inverted Cost/Friction` with explicit anchors `L`, `U`, `A`).
4. **Inter-Agent Re-Execution Convergence:** Because subjective LLM judgment is removed from the scoring math, two independent agents (`Claude`, `Gemini`, `GPT`, or local neuro-symbolic pipelines) executing [`Prompts 01–10`](criteria-prompts/README.md) against the same data vintage converge deterministically—turning every country file in [`countries/`](countries/) into a **living, self-auditing specification** rather than a static PDF snapshot.
5. **100% Autonomous Agent-Measurable Readiness Mandate (Replacing Legacy "Hard KPIs"):** No non-agent-queryable, manual, or subjective human scoring will ever be added to this benchmark. Where `v1.x` still relies on periodic institutional "hard KPIs" (such as 18-month-delayed statistical agency PDFs or decennial skill assessments), our `v2.0` engineering roadmap invites Pull Requests that **introduce new agent-measurable KPIs** or **replace slow/manual hard KPIs** with continuous, API-verifiable telemetry (`Part II` below).

---

## 1. Core Design Philosophy: Solving the "Superpower vs. Small-State" Paradox

Most existing national AI rankings suffer from one of two structural distortions:

1. **Pure Volume Trackers** count raw totals (papers, total developers, total GDP, total electricity). As a result, a country of `1.4B` people automatically outranks `9M`-person Switzerland or `6M`-person Singapore—even when the smaller nation leads the world in per-worker productivity, researcher retention, or precision robotics.
2. **Pure Readiness / Per-Capita Indices** measure policy documents, broadband penetration, and per-capita averages. As a result, small high-income states (`Luxembourg`, `Estonia`, `Denmark`, `Finland`) routinely outrank the **United Kingdom**, **France**, **China**, or **Japan**—implying that a nation without frontier labs, chip fabs, or gigawatt compute has more sovereign AI power than G7 industrial powers.

**How This Scorecard Resolves Both Distortions:**
- **Strategic Scale (`56%` of Weight — Dimensions 1–4):** Blends **logarithmically damped absolute volume (`60%`)** with **GDP/per-capita intensity & benchmark quality (`40%`)**. Logarithmically damping extreme power-law variables (`$285.9B` US VC vs. `$5.9B` UK VC) preserves clear superpower separation (`US #1`, `CN #2`) without crushing Tier-2 powers toward `0%`.
- **Adoption, Governance, Post-LLM Efficiency & Human Skill (`44%` of Weight — Dimensions 5–9):** Evaluates whether AI actually reaches factories and citizens, whether rules are clear, whether post-LLM/edge architectures can run at affordable electricity prices, and how strongly **skilled workers per head** amplify AI tools.
- **Dual Reporting (`Overall Score` + `Per-Capita Intensity`):** Publishing both numbers side-by-side in every country header makes the difference between **total geopolitical/industrial mass** and **per-citizen density** 100% explicit.

---

## 2. Part I — Deep Dive & Critical Discussion of the 9 Current Scoring Dimensions (`Sum = 100%`)

### Dimension 1: AI Models (`16%`) — LLMs, Specialized Models & Audited Benchmarks
- **🧪 Reproducible Acquisition & Scoring Prompt:** [`criteria-prompts/01-ai-models-and-benchmarks.md`](criteria-prompts/01-ai-models-and-benchmarks.md)
- **What It Represents:** A nation's sovereign ability to train, fine-tune, or architect competitive foundation models—across language (`LLMs`/`SLMs`), multimodal vision/audio, code, biology, and structured tabular data (`TabPFN`).
- **Underlying Empirical Indicators & Sources:**
  - Annual count of notable machine-learning models attributed by institutional HQ and author affiliation ([Epoch AI Notable Models](https://epoch.ai/data/notable-ai-models)).
  - Contamination-audited reasoning, math, and coding performance ([ARC-AGI](https://arcprize.org/), [LiveCodeBench](https://livecodebench.github.io/), [Artificial Analysis](https://artificialanalysis.ai/), `BFCL` function-calling reliability).
  - Open-weight ecosystem adoption and derivative fine-tunes ([Hugging Face Hub](https://huggingface.co/)).
  - Inference cost-efficiency (`$/million tokens` or compute per solved task).
- **Normalization:** `60%` log-scale model volume + `40%` frontier/domain benchmark quality (`0–100%`).
- **Critical Discussion & Known Limitations:**
  - *Why `16%` weight:* Domestic model capability determines whether a nation controls its own reasoning weights or rents intelligence over foreign APIs.
  - *Benchmark gaming & contamination:* Static academic benchmarks (`MMLU`, `GSM8K`) saturate quickly due to pre-training contamination. Emphasizing dynamically refreshed benchmarks (`LiveCodeBench`, `ARC-AGI`) prevents memorization from masquerading as reasoning.
  - *Beyond text-only LLMs:* Counting *only* 100B+ chat LLMs unfairly penalizes nations like **Germany** (`Black Forest Labs FLUX`, `Prior Labs TabPFN`, `nnU-Net`) or **South Africa** (`Lelapa AI` sub-1B African SLMs) that build world-leading non-LLM or ultra-compact domain architectures.

---

### Dimension 2: Startup Capital (`15%`) — Venture Funding, GDP Intensity & Scaleups
- **🧪 Reproducible Acquisition & Scoring Prompt:** [`criteria-prompts/02-startup-capital-and-scaleups.md`](criteria-prompts/02-startup-capital-and-scaleups.md)
- **What It Represents:** The depth and velocity of risk capital converting academic prototypes into globally competitive commercial AI companies.
- **Underlying Empirical Indicators & Sources:**
  - Annual private AI venture investment in `$B` and as `% of GDP` ([Stanford HAI AI Index / Quid](https://hai.stanford.edu/ai-index)).
  - Newly funded AI startups, Series B+ scaleup graduation rate, and AI unicorn formation ([Dealroom](https://dealroom.co/), [Atomico State of European Tech](https://stateofeuropeantech.com/), `LAVCA`, `AVCA`).
  - Domestic institutional pension-fund & sovereign-fund allocation to domestic venture equity.
- **Normalization:** `55%` log-damped absolute `$B` + `45%` `% of GDP` and per-capita deal density.
- **Critical Discussion & Known Limitations:**
  - *Capex burn vs. value creation:* A `$6B` round spent `90%` on imported GPUs inflates raw VC totals without guaranteeing durable software margins. Logarithmic damping (`ln(1 + $B)`) prevents giant compute-capex rounds from distorting the entire index.
  - *Delaware flip & HQ attribution:* Founders from **Poland**, **Argentina**, **Israel**, **Estonia**, or **India** frequently incorporate parent holding companies in Delaware or London while keeping core R&D teams at home. Cross-referencing founder/engineering R&D footprint alongside legal HQ reduces pure tax-domicile distortion, though residual upward bias toward the **US** and **UK** remains inherent in global venture datasets.

---

### Dimension 3: Compute & Power (`13%`) — GPUs, Supercomputers, Silicon Chokepoints & Grid
- **🧪 Reproducible Acquisition & Scoring Prompt:** [`criteria-prompts/03-compute-power-and-semiconductors.md`](criteria-prompts/03-compute-power-and-semiconductors.md)
- **What It Represents:** Physical sovereign control over training/inference FLOPs, energy-grid megawatts, cooling, connectivity, and indispensable upstream semiconductor supply chains.
- **Underlying Empirical Indicators & Sources:**
  - National share of deployed AI accelerator FLOPs ([Epoch AI](https://epoch.ai/)) and public scientific/AI supercomputing `Rmax` & `Green500` efficiency ([TOP500](https://www.top500.org/)).
  - Live data-center gigawatts vs. national electricity grid reserve margins and low-carbon baseload share ([IEA](https://www.iea.org/), `IDCA`).
  - Strategic upstream hardware chokepoint score: EUV lithography (`ASML` in **NL**), sub-2nm R&D (`IMEC` in **BE**), advanced foundry & `CoWoS` packaging (`TSMC` in **TW**), `HBM` memory (`SK Hynix`/`Samsung` in **KR**), electron metrology (`Brno` in **CZ**), wafer tools (`JP`), and back-end `ATP` packaging (**MY**).
- **Normalization:** Composite of log-scale compute capacity, grid headroom, and strategic supply-chain leverage (`0–100%`).
- **Critical Discussion & Known Limitations:**
  - *Why silicon chokepoints must sit inside Compute:* A country like **Taiwan** (`82.0%`) or the **Netherlands** (`64.0%`) may host fewer domestic hyperscale GPU clusters than the US, yet holds physical veto/leverage over global compute manufacturing. Ignoring upstream semiconductor equipment and packaging misrepresents physical AI geopolitics.
  - *`TOP500` FP64 blind spot:* Many commercial hyperscale AI clusters (`OpenAI`, `Meta`, `xAI`, `ByteDance`) do not submit `HPL` FP64 runs to `TOP500`. Blending `TOP500` with `Epoch AI` GPU cluster tracking and data-center megawatt telemetry closes this gap.

---

### Dimension 4: Research & Code (`12%`) — High-Impact Papers, WIPO Patents & Open Source
- **🧪 Reproducible Acquisition & Scoring Prompt:** [`criteria-prompts/04-research-patents-and-open-source.md`](criteria-prompts/04-research-patents-and-open-source.md)
- **What It Represents:** Scientific knowledge creation, industrial IP protection, and open-source software engineering output.
- **Underlying Empirical Indicators & Sources:**
  - Peer-reviewed AI publications and **field-weighted top-10% citation share** ([OECD.AI](https://oecd.ai/) / `Scopus`).
  - Granted AI & machine-learning patents—both absolute and per 100k inhabitants ([WIPO](https://www.wipo.int/)).
  - Developer population, public repository creation, and open-source AI contributions ([GitHub Octoverse / Innovation Graph](https://innovationgraph.github.com/)).
  - Gross Domestic Expenditure on R&D (`GERD % of GDP`, [UNESCO](https://uis.unesco.org/) / `OECD`).
- **Normalization:** `55%` log-scale scientific/code output + `45%` citation quality & per-capita R&D intensity.
- **Critical Discussion & Known Limitations:**
  - *Paper mills & domestic patent subsidies:* Raw publication counts and subsidized domestic utility patents can be gamed via institutional quotas. Weighting **top-10% internationally cited venues (`NeurIPS`, `ICML`, `ICLR`, `CVPR`, `ACL`, `AAAI`)** and **triadic/PCT patent families** alongside executable **GitHub code** filters out low-impact volume.

---

### Dimension 5: AI Talent (`8%`) — Elite Researchers, Net Migration & Demographics
- **🧪 Reproducible Acquisition & Scoring Prompt:** [`criteria-prompts/05-ai-talent-retention-and-demographics.md`](criteria-prompts/05-ai-talent-retention-and-demographics.md)
- **What It Represents:** Whether a country educates, attracts, **and retains** the researchers and engineers who build AI systems, plus whether its demographic pyramid expands or shrinks through 2030.
- **Underlying Empirical Indicators & Sources:**
  - Top-tier AI researcher undergraduate origin vs. current working country ([MacroPolo Global AI Talent Tracker](https://macropolo.org/digital-projects/the-global-ai-talent-tracker/)).
  - AI talent concentration (`% of LinkedIn workforce`) and net cross-border AI talent migration per 10,000 members (`OECD.AI` / `LinkedIn Economic Graph`).
  - Annual STEM graduate share (`UNESCO`) and national **demographic median age** (`UN World Population Prospects`).
- **Normalization:** Bounded linear concentration + net brain-gain/drain adjustment + demographic trajectory (`0–100%`).
- **Critical Discussion & Known Limitations:**
  - *Graduation != Retention:* Countries like **India**, **Greece**, **Italy**, **Egypt**, and **Iran/Turkey** educate extraordinary undergraduate mathematicians and engineers, yet lose a high fraction of senior architects (`5+` years experience) to higher-paying hubs (`US`, `Switzerland`, `UK`, `Singapore`, `UAE`). Measuring *net retention* rather than graduation alone exposes brain drain honestly.
  - *LinkedIn coverage bias:* LinkedIn penetration is lower in **China**, **Japan**, and rural emerging markets; combining LinkedIn flows with UNESCO STEM cohorts and GitHub activity prevents Western platform bias.

---

### Dimension 6: Real-World Adoption (`11%`) — Enterprises, Citizens & Physical Robotics
- **🧪 Reproducible Acquisition & Scoring Prompt:** [`criteria-prompts/06-real-world-adoption-and-robotics.md`](criteria-prompts/06-real-world-adoption-and-robotics.md)
- **What It Represents:** Actual productive deployment of AI inside operating businesses, daily citizen workflows, and physical factory floors—separating slideware from economic diffusion.
- **Underlying Empirical Indicators & Sources:**
  - Harmonized formal enterprise AI adoption among `10+` employee firms ([Eurostat `isoc_eb_ai`](https://ec.europa.eu/eurostat), `US Census BTOS`, `UK ONS`, `Singapore IMDA`, `OECD ICT Access & Usage`).
  - Working-age population generative AI diffusion ([Microsoft AI Economy Institute Global AI Diffusion Report](https://www.microsoft.com/en-us/research/group/ai-economy-institute/)).
  - Operational industrial robot stock and annual installations per `10,000` manufacturing workers ([International Federation of Robotics — IFR](https://ifr.org/)).
- **Normalization:** Bounded linear composite across firms (`40%`), citizens (`30%`), and physical robotics (`30%`).
- **Critical Discussion & Known Limitations:**
  - *Why the US (`52.0%`) does not score `90%+` here:* While the US dominates frontier model creation (`91.0%`), US Census `BTOS` surveys show formal production AI adoption across brick-and-mortar US enterprises remains far more gradual than Silicon Valley headlines suggest—whereas **Denmark (`42.0%` Eurostat)**, **Finland (`37.8%`)**, **Singapore**, **UAE (`73.3%` citizen diffusion)**, and **South Korea / China / Japan (physical factory robots)** post higher broad-based diffusion in specific sub-tracks!
  - *Shallow "chatbot login" vs. deep workflow integration:* Survey respondents ticking "uses AI" may simply paste emails into a browser chatbot rather than running deterministic ERP/manufacturing automation. (See Candidate Criteria `G` and `H` below for deeper objective signals.)

---

### Dimension 7: Clear Regulation (`7%`) — Institutional Readiness Minus Legal Friction
- **🧪 Reproducible Acquisition & Scoring Prompt:** [`criteria-prompts/07-clear-regulation-and-public-trust.md`](criteria-prompts/07-clear-regulation-and-public-trust.md)
- **What It Represents:** Whether public institutions provide predictable, innovation-compatible rules, open public datasets, digital identity rails, and societal trust—**penalized** whenever overlapping rules create paralyzing legal uncertainty for SMEs.
- **Underlying Empirical Indicators & Sources:**
  - Funded national AI strategy & public-sector delivery capacity ([Oxford Insights Government AI Readiness Index](https://oxfordinsights.com/), [IMF AIPI](https://www.imf.org/en/Topics/imf-and-covid19/AI-Preparedness-Index)).
  - Statutory clarity & operational regulatory sandboxes (`IMDA AI Verify`, `Spain AESIA`, `Japan Copyright Art. 30-4`) **minus** enterprise survey share citing "legal/compliance uncertainty" as a primary blocker (`Eurostat` / `EIB`).
  - Government open-data availability and reuse ([OECD OURdata Index](https://www.oecd.org/en/topics/digital-government-and-data.html)) and citizen AI trust (`Ipsos Global AI Monitor`).
- **Normalization:** Bounded linear readiness score minus inverted compliance-friction penalty (`0–100%`).
- **Critical Discussion & Known Limitations:**
  - *The "PDF Strategy" trap:* Dozens of governments publish glossy 150-page National AI Strategies with `$0` in appropriated compute or procurement budgets. Deducting **measured enterprise compliance uncertainty** ensures heavy, ambiguous bureaucracy lowers a nation's score rather than raising it.

---

### Dimension 8: Next-Gen & Edge AI (`10%`) — Post-LLM Verification, NPUs & Power Prices
- **🧪 Reproducible Acquisition & Scoring Prompt:** [`criteria-prompts/08-next-gen-edge-ai-and-power-economics.md`](criteria-prompts/08-next-gen-edge-ai-and-power-economics.md)
- **What It Represents:** Readiness for **post-pure-LLM paradigms (`AI 3.0 / AI 4.0`)**—where reliability comes from neuro-symbolic verification, formal methods, tabular foundation models, embodied Sim-to-Real robotics, low-wattage CPU/NPU inference (`<15W`), and affordable industrial electricity.
- **Underlying Empirical Indicators & Sources:**
  - Neuro-symbolic AI, formal verification (`Lean 4`, `SMT`/`Z3`, constrained decoding), causal ML, and structured tabular foundation model output (`FAIRI` indicator suite).
  - Domestic edge AI / NPU / neuromorphic / photonic chip design (`Arm`, `Hailo`, `Rebellions`, `FuriosaAI`, `Axelera AI`, `STMicroelectronics`, `Infineon`, `NXP`, `MediaTek`, `IMEC`).
  - Embodied robotics & edge autonomy under power/comms constraints.
  - **Inverted Industrial Electricity Tariff (`ct/kWh`):** Lower, cleaner industrial power enables continuous local inference and electrified robotics without margin destruction.
- **Normalization:** Weighted `FAIRI` 16-indicator composite (`0–100%`).
- **Critical Discussion & Known Limitations:**
  - *Why global scores cluster between `28%` and `58%` today:* Even `#1` **United States (`58.0%`)** and `#2` **China (`54.0%`)** remain mid-transition—because `>85%` of global venture capital in `2023–2026` chased brute-force autoregressive Transformer scaling rather than verified hybrid reasoning or sub-10W edge intelligence. Leaving headroom up to `100%` prevents premature ceiling compression as `AI 3.0` matures through `2030`.

---

### Dimension 9: Workforce Skill Multiplier (`8%`) — Per-Capita Human Amplification (`HAIR`)
- **🧪 Reproducible Acquisition & Scoring Prompt:** [`criteria-prompts/09-workforce-skill-multiplier-hair.md`](criteria-prompts/09-workforce-skill-multiplier-hair.md)
- **What It Represents:** **Human-AI Reinforcement (`HAIR`) per worker:** when you hand AI tools to an average enterprise team, clinic, or factory floor in Country $X$, how strongly does the workforce's underlying quantitative, engineering, and domain mastery multiply—and audit—the output?
- **Underlying Empirical Indicators & Sources (`Equal 4 × 25% Per-Capita Composite`):**
  1. **Quantitative & Problem-Solving Literacy (`25%`):** [OECD PIAAC](https://www.oecd.org/en/about/programmes/piaac.html) adult numeracy/adaptive problem-solving and [OECD PISA](https://www.oecd.org/en/about/programmes/pisa.html) math/science scores.
  2. **Vocational, Clinical & Shop-Floor Domain Mastery (`25%`):** Share of workforce with certified dual-vocational (`Meister`/`Facharbeiter` in `DE`/`CH`/`AT`, `Monozukuri` in `JP`), clinical, or precision-engineering qualifications (`UNESCO`/`ILO`/`Cedefop`).
  3. **Per-Capita Software & Data Builder Density (`25%`):** Active GitHub developers and ICT specialists **per `1,000` labor-force participants** (purely per-capita!).
  4. **Human-in-the-Loop Organizational Autonomy (`25%`):** Continuing enterprise training rates and decentralized worker problem-solving autonomy (`OECD` / `World Bank HCI`).
- **Normalization:** `100%` per-worker bounded linear scale (`0–100%`).
- **Critical Discussion & Known Limitations:**
  - *Why per-worker normalization matters:* On raw developer headcount, **India (`32M` GitHub devs)** is `#2` on Earth; per `1,000` workers across a `1.4B` population, its average workforce skill score (`49.5%`) reflects rural educational inequality—whereas **Singapore (`91.5%`)**, **Switzerland (`90.2%`)**, **Israel (`88.5%`)**, **Finland (`86.4%`)**, **Denmark (`86.0%`)**, **Estonia (`85.5%`)**, **Netherlands (`84.2%`)**, **Sweden (`84.0%`)**, **South Korea (`82.5%`)**, **Norway (`81.8%`)**, **Japan (`81.0%`)**, and **Germany (`80.5%`)** achieve massive per-worker amplification because domain experts catch AI hallucinations before they hit production.

---

### Headline Companion Metrics: `Per-Capita Intensity` & `2023–2030F Trajectory`
- **🧪 End-to-End Country Synthesis, Trajectory & SWOT Prompt:** [`criteria-prompts/10-full-country-synthesis-swot-and-trajectory.md`](criteria-prompts/10-full-country-synthesis-swot-and-trajectory.md)
- **`Per-Capita Intensity (0–100%)`:** Re-computes national capability after dividing volume metrics (VC, FLOPs, papers, patents, developers, robots) by population or GDP. Comparing a country's `Overall Rank` vs. `Per-Capita Rank` immediately reveals whether it leads via **continental mass** (`US`, `CN`, `IN`, `BR`) or **high-efficiency density** (`SG`, `CH`, `IL`, `AE`, `EE`, `DK`, `TW`, `FI`, `LU`).
- **`2023 -> 2026 -> 2027F -> 2030F Trajectory`:** Projects structural momentum by combining observed `2023–2026` velocity (`damped 3-year delta`) with three hard physical constraints through `2030`: (a) contracted gigawatt power/HPC buildouts, (b) working-age demographic growth vs. shrinkage (`Median Age`), and (c) `Next-Gen × Workforce Skill` compounding.

---

## 3. Part II — Candidate Objective Criteria for Future Editions (`v2.0` Open Discussion)

Annual institutional surveys (`Eurostat`, `Stanford HAI`, `OECD`, `WIPO`) are rigorous, but suffer from **12-to-24-month publication lags** and **executive self-reporting bias**. Below we evaluate **eight strictly objective, non-survey candidate criteria** where open APIs or public datasets already exist—assessing what each signal reveals, where to retrieve the exact data, and what confounders must be controlled before adding them to `v2.0`.

---

### Candidate A: Search-Intent & Builder Topic Velocity (`Google Trends`, Search Volume & `Wikipedia` APIs)
- **🧪 Reproducible Telemetry Prompt:** [`criteria-prompts/v2-a-search-intent-and-builder-trends.md`](criteria-prompts/v2-a-search-intent-and-builder-trends.md)
- **Core Idea:** Measure real-time bottom-up public and developer engagement by tracking **normalized search interest and absolute monthly search volume per 100k internet users** across curated semantic topic IDs (Knowledge Graph entities, which work *across languages*!).
- **How to Structure It Without Hype Bias (`The Builder-to-Buzz Ratio`):**
  - **Track 1 — Consumer AI Buzz:** Search volume for general assistant queries (`ChatGPT`, `Gemini`, `Claude`, `AI image generator`).
  - **Track 2 — Production Builder Intent:** Language-agnostic Knowledge Graph / technical queries (`PyTorch`, `ONNX`, `CUDA`, `Retrieval-augmented generation`, `Model Context Protocol`, `llama.cpp`, `Docker`, `Hugging Face`, `Lean theorem prover`).
  - **Track 3 — Zero-Ad-Bias Cross-Check (`Wikipedia Technical Pageviews`):** Daily country-attributed views on technical AI/CS articles via Wikimedia's public analytics dumps.
- **Where the Data Actually Exists:**
  - [Google Trends Official Research API](https://trends.google.com/trends/) (Knowledge Graph Topic MIDs normalize `"Künstliche Intelligenz"`, `"Intelligence artificielle"`, and `"Artificial intelligence"` into a single cross-lingual entity!).
  - **Google Ads Keyword Planner Historical Metrics** (absolute monthly search-volume buckets per country, normalized by ITU internet-using population).
  - [Wikimedia REST Analytics API & Country Pageview Dumps](https://doc.wikimedia.org/generated-data-platform/aqs/analytics-api/).
- **Critical Evaluation & Confounders:**
  - *Strengths:* Zero lag (updated daily/weekly); exposes stealth adoption in emerging hubs (`Vietnam`, `Nigeria`, `Ukraine`, `Turkey`, `Poland`) months before official GDP or VC statistics register it.
  - *Pitfalls to Control:* Google Search has `<5%` share in **China** (`Baidu` Index required) and shares search volume with `Naver` in **South Korea** (`Naver DataLab` API) and `Yahoo! Japan`. Corporate VPN concentrators in **Singapore**, **Netherlands**, **Ireland**, and **Switzerland** can also artificially inflate per-capita technical queries unless cross-checked against residential ASN traffic.

---

### Candidate B: Live Open-Source Builder & Package Execution (`GitHub`, `Hugging Face` & `PyPI` BigQuery)
- **🧪 Reproducible Telemetry Prompt:** [`criteria-prompts/v2-b-github-pypi-and-huggingface-telemetry.md`](criteria-prompts/v2-b-github-pypi-and-huggingface-telemetry.md)
- **Core Idea:** Move beyond counting registered GitHub accounts (many dormant) to measuring **verified code execution, impactful AI repositories, and actual ML library downloads by country**.
- **Concrete Measurable Sub-Signals:**
  1. **Quality-Filtered AI Repositories per Million People:** Count of public repos created by developers in Country $c$ tagged with ML/AI/robotics topics achieving **`>= 25` stars or `>= 5` external forks** (filtering out empty tutorial clones).
  2. **Quarterly Git Push Velocity (`GitHub Innovation Graph`):** Economy-level git pushes, active developers, and dependency imports.
  3. **Actual Python AI Package Downloads by Country (`PyPI` Public BigQuery Dataset):** Every `pip install` / `uv pip install` of `torch`, `transformers`, `vllm`, `llama-cpp-python`, `onnxruntime`, `scikit-learn`, or `z3-solver` logs an anonymized `country_code` and installer metadata in **Google BigQuery (`bigquery-public-data.pypi.file_downloads`)**!
  4. **Hugging Face Sovereign Model & Dataset Activity:** Public models, `GGUF`/`Safetensors` weights, and `Spaces` published by verified university/company orgs in each country via the [Hugging Face Hub API](https://huggingface.co/docs/hub/api).
- **Where the Data Actually Exists:**
  - [GitHub Innovation Graph Open CSVs](https://github.com/github/innovationgraph) (`CC0-1.0` quarterly country tables!).
  - [GH Archive](https://www.gharchive.org/) + `bigquery-public-data.pypi.file_downloads` on Google BigQuery.
  - [Hugging Face Hub REST API](https://huggingface.co/api/models).
- **Critical Evaluation & Confounders:**
  - *Strengths:* `PyPI` downloads and quality-gated GitHub repos measure *hands-on keyboards building AI*, which cannot be faked by government press releases.
  - *Pitfalls to Control:* **Cloud CI/CD Region Skew!** Automated GitHub Actions and AWS/GCP Docker builds in `us-east-1` (Virginia), `eu-west-1` (Dublin), `eu-central-1` (Frankfurt), and `ap-southeast-1` (Singapore) generate billions of automated `pip` downloads. Filtering `details.installer.name` / `system.name` (e.g., separating interactive macOS/Windows/workstation `uv`/`pip` installs from ephemeral cloud CI Linux containers) is mandatory to avoid over-crediting data-center host regions like **Ireland** or **US-Virginia**.

---

### Candidate C: Technical AI Influencer & Educator Reach (`YouTube API`, `GitHub`, `OpenAlex`)
- **🧪 Reproducible Telemetry Prompt:** [`criteria-prompts/v2-c-technical-influencer-and-educator-reach.md`](criteria-prompts/v2-c-technical-influencer-and-educator-reach.md)
- **Core Idea:** Measure a nation's **peer-to-peer technical knowledge-diffusion bandwidth** through the verified follower reach, tutorial output, and code/paper engagement of its top domestic AI educators, open-source maintainers, and engineering communicators across open code, paper, and technical-video registries (such as [`world-ai-observatory/global-ai-voices`](https://github.com/world-ai-observatory/global-ai-voices)).
- **Why This Matters Economically:**
  - Formal university curricula take `2–4 years` to update. In countries with strong local-language or bilingual technical creators (e.g., `Andrej Karpathy` / `Sebastian Raschka` in the US, `Yannic Kilcher` in Switzerland, `Two Minute Papers` in Hungary/CEE, `DotCSV` in Spain/LATAM, `AI4Bharat`/IIT educators in India, `Data Science Nigeria` mentors), new architectures reach tens of thousands of local SME developers within **48 hours**.
- **Concrete Measurable Sub-Signals:**
  - Combined verified subscriber/follower reach (`log-scaled` and per million citizens) of each country's **top `25` technical AI voices** who pass a strict **Technical Substance Gate** (must maintain public GitHub repos, peer-reviewed `OpenAlex` publications, university courses, or deep architectural breakdowns—excluding generic "10 AI side-hustles" influencers).
  - Median views-per-tutorial and local-language technical education reach.
- **Where the Data Actually Exists:**
  - [YouTube Data API v3](https://developers.google.com/youtube/v3) (`channels.list` statistics + `country` attribute), **GitHub User REST API** (`followers`, public repos), and [OpenAlex API](https://openalex.org/) (`works_count`, `cited_by_count`, institutional country ISO).
- **Critical Evaluation & Confounders:**
  - *Strengths:* Captures informal developer ecosystems, diaspora mentorship bridges, and grass-roots momentum completely invisible to `Scopus` or `WIPO`.
  - *Pitfalls to Control:* Social algorithms reward outrage and hype over engineering rigor; without the **Technical Substance Gate** (`GitHub` / `arXiv` / `OpenAlex` link requirement) and bot-follower auditing, engagement-farming accounts would pollute the metric. Platform bans (`YouTube`/`X` blocked in China, where `Bilibili` and `Zhihu` APIs must be used as domestic equivalents) also require platform normalization.

---

### Candidate D: Active Open-Data Engagement & Sovereign Token Commons (`OURdata`, Portal APIs, `FineWeb-2`)
- **🧪 Reproducible Telemetry Prompt:** [`criteria-prompts/v2-d-open-data-engagement-and-token-commons.md`](criteria-prompts/v2-d-open-data-engagement-and-token-commons.md)
- **Core Idea:** Upgrade open-data scoring from *"Did the government launch a portal?"* to *"Do developers and AI pipelines actually download, join, and train on clean domestic datasets?"*
- **Concrete Measurable Sub-Signals:**
  1. **National Open-Data Portal Telemetry:** Dataset count in machine-readable formats (`Parquet`/`JSON`/`CSV` vs. non-machine-readable PDF), broken-link rate, permissive `CC0`/`CC-BY` share, and **API/download engagement per dataset** via `CKAN` / `DCAT-AP` APIs ([data.europa.eu MQA](https://data.europa.eu/mqa/), [data.gov](https://catalog.data.gov/api/3/)).
  2. **Open Data Inventory (`ODIN`) Coverage & Openness Score:** Audited assessment of `22` official statistical categories across `195` countries ([Open Data Watch — ODIN](https://odin.opendatawatch.com/)).
  3. **Sovereign Clean Pre-Training Token Commons:** Volume of deduplicated, high-quality native-language tokens per speaker in open corpora such as [Hugging Face FineWeb-2](https://huggingface.co/datasets/HuggingFaceFW/fineweb-2) (`1,000+` languages), [CulturaX](https://huggingface.co/datasets/uonlp/CulturaX), and national library releases (e.g., Norway's `NB AI-Lab`, Spain's `ALIA` corpora, Poland's `SpeakLeash` `1TB+` Polish dataset).
- **Critical Evaluation & Confounders:**
  - *Strengths:* Directly predicts whether local models will hallucinate on domestic laws, medical codes, and dialects! Fully auditable via HTTP metadata and open Hugging Face dataset statistics.
  - *Pitfalls to Control:* Pluricentric languages (`English`, `Spanish`, `Arabic`, `French`, `Portuguese`) share language token pools across borders; combining **domain-TLD filtered corpora (`.de`, `.it`, `.br`, `.mx`, `.ng`, `.jp`)** with national portal `DCAT` metrics isolates each country's specific contribution.

---

### Candidate E: Network-Layer AI Traffic & Citizen Edge Hardware (`Cloudflare Radar` & `Steam Survey`)
- **🧪 Reproducible Telemetry Prompt:** [`criteria-prompts/v2-e-network-ai-traffic-and-edge-hardware.md`](criteria-prompts/v2-e-network-ai-traffic-and-edge-hardware.md)
- **Core Idea:** Measure physical internet traffic to AI endpoints and the actual local GPU/NPU hardware sitting on citizens' desks.
- **Where the Data Actually Exists:**
  - **[Cloudflare Radar AI Insights API](https://radar.cloudflare.com/ai-insights):** Free, public, authenticated REST API tracking AI bot crawl volume, `crawl-to-refer` ratios for publishers, and anonymised DNS/TLS category traffic to generative AI services by `ISO-3166` country code.
  - **[Steam Hardware & Software Survey](https://store.steampowered.com/hwsurvey/) + PassMark / Geekbench ML Baselines:** Objective hardware telemetry on the share of consumer PCs equipped with `>=12 GB` VRAM discrete GPUs or dedicated neural processing units (`NPUs`) by language/region.
- **Critical Evaluation & Confounders:**
  - *Strengths:* Network packets and PCIe device IDs do not lie on questionnaires.
  - *Pitfalls to Control:* Cloudflare DNS resolver (`1.1.1.1`) market share varies by country ISP defaults, and Steam skews toward gaming demographics (though gaming GPUs are precisely the consumer hardware running local `Ollama` / `llama.cpp` models!).

---

### Candidate F: Grid Interconnection Queue Speed & Hourly Clean Megawatts (`Ember`, `ENTSO-E`, `EIA`)
- **🧪 Reproducible Telemetry Prompt:** [`criteria-prompts/v2-f-grid-interconnection-and-clean-power.md`](criteria-prompts/v2-f-grid-interconnection-and-clean-power.md)
- **Core Idea:** Replace static electricity totals with **the actual speed and hourly carbon/cost physics of plugging in a new `100 MW` AI cluster**.
- **Where the Data Actually Exists:**
  - **[Ember Open Electricity Data API](https://ember-climate.org/data/):** Monthly and hourly generation mix + wholesale prices across `80+` countries (`CC-BY-4.0`).
  - **[ENTSO-E Transparency Platform](https://transparency.entsoe.eu/) (Europe) & [US EIA / LBNL Queued Up](https://emp.lbl.gov/queues):** Median interconnection queue wait time (months from grid request to commercial operation) and industrial all-in power tariff (`Eurostat nrg_pc_205`).
- **Critical Evaluation & Confounders:**
  - *Strengths:* Captures the `#1` physical bottleneck of `2026–2030` (e.g., `7–10 year` grid wait times in Dublin, Amsterdam, Frankfurt, or Northern Virginia vs. `<18 month` energization in Johor, Abu Dhabi, Northern Sweden/Norway, or Texas/inland China).
  - *Pitfalls to Control:* Not all emerging economies publish granular TSO queue wait-time logs, requiring World Bank `Doing Business / B-READY` electricity-connection time proxies for smaller grids.

---

### Candidate G: Audited Regulated Deployments (`ClinicalTrials.gov` API & Medical/Industrial Clearances)
- **🧪 Reproducible Telemetry Prompt:** [`criteria-prompts/v2-g-audited-clinical-and-regulated-trials.md`](criteria-prompts/v2-g-audited-clinical-and-regulated-trials.md)
- **Core Idea:** Measure **legally audited, high-stakes AI deployments** where hallucinations are unacceptable, rather than self-reported corporate chat pilots.
- **Where the Data Actually Exists:**
  - **[ClinicalTrials.gov REST API v2](https://clinicaltrials.gov/data-api/api) & [WHO ICTRP](https://www.who.int/clinical-trials-registry-platform):** Queryable JSON endpoint of every registered clinical trial worldwide using AI, machine learning, computer vision, or clinical decision support, geo-tagged by hospital facility country and city!
  - **[FDA AI/ML-Enabled Medical Devices List](https://www.fda.gov/medical-devices/software-medical-device-samd/artificial-intelligence-and-machine-learning-aiml-enabled-medical-devices)** (applicant HQ country) + European `EUDAMED` / national aviation & rail safety certifications.
- **Critical Evaluation & Confounders:**
  - *Strengths:* Zero marketing fluff—registering a hospital clinical trial or securing an FDA `510(k)` / CE-MDR clearance requires IRB approval, real patient cohorts, and audited engineering (`Israel`, `South Korea`, `Australia`, `Netherlands`, `UK`, `France`, `US`, and `China` shine brightly on this metric).
  - *Pitfalls to Control:* Reflects healthcare strength more than manufacturing or fintech; best used as a `20–25%` sub-indicator inside `Real-World Adoption` (`Dimension 6`).

---

### Candidate H: Production AI Labor Demand (`Indeed Hiring Lab` & `OECD.AI` Job Telemetry)
- **🧪 Reproducible Telemetry Prompt:** [`criteria-prompts/v2-h-production-ai-job-postings.md`](criteria-prompts/v2-h-production-ai-job-postings.md)
- **Core Idea:** Track the **exact percentage of live employer job postings** offering paid roles that require concrete production AI skills (`PyTorch`, `CUDA`, `MLOps`, `RAG`, `computer vision`, `robotics control`).
- **Where the Data Actually Exists:**
  - **[Indeed Hiring Lab Open AI Tracker (`GitHub` CSVs)](https://github.com/hiring-lab/ai-tracker)** and **[OECD.AI Live Job Postings (`Lightcast`)](https://oecd.ai/en/data)**, plus World Bank / LinkedIn Hiring Rate indicators for emerging economies.
- **Critical Evaluation & Confounders:**
  - *Strengths:* Reveals real corporate budget commitment (payroll > press releases) with monthly granularity.
  - *Pitfalls to Control:* Online job-board coverage covers `25–35` OECD/major economies cleanly via Lightcast/Indeed, requiring LinkedIn Economic Graph harmonization to cover all `51` nations uniformly.

---

## 4. Part III — Comparative Feasibility & Gaming-Resistance Matrix of Candidate Signals

| Candidate `v2.0` Criterion | Primary Open Data / API Source | Update Cadence | `51`-Country Coverage | Gaming / Confounder Risk | Recommended `v2.0` Target | Acquisition Prompt |
| :--- | :--- | :---: | :---: | :--- | :--- | :---: |
| **A. Search-Intent & Builder Topic Velocity** | `Google Trends API` (Topic MIDs) + `Wikimedia Pageviews API` + `Baidu`/`Naver` | Daily / Weekly | **`51/51`** *(with CN/KR search-share weights)* | **Medium** *(VPN hubs; fix via Wikipedia cross-check)* | `Real-World Adoption` (`P6`) or **Momentum Signal** | [`Prompt V2-A`](criteria-prompts/v2-a-search-intent-and-builder-trends.md) |
| **B. Open-Source Repos & `PyPI` Geo-Downloads** | `GitHub Innovation Graph` (`CC0`) + `PyPI` BigQuery + `HF Hub API` | Daily / Quarterly | **`51/51`** | **Low–Medium** *(must strip cloud CI runner ASNs)* | `Research & Code` (`P4`) & `Workforce Skill` (`P9`) | [`Prompt V2-B`](criteria-prompts/v2-b-github-pypi-and-huggingface-telemetry.md) |
| **C. Technical AI Influencer & Educator Reach** | `YouTube Data API v3` + `GitHub REST API` + `OpenAlex` | Monthly | **`51/51`** *(incl. Bilibili for CN)* | **Medium** *(requires strict code/paper substance gate)* | `AI Talent` (`P5`) & `Workforce Skill` (`P9` diffusion) | [`Prompt V2-C`](criteria-prompts/v2-c-technical-influencer-and-educator-reach.md) |
| **D. Active Open-Data Engagement & Token Commons** | `ODIN` + `OECD OURdata` + `data.europa.eu` API + `FineWeb-2` token stats | Quarterly / Annual | **`51/51`** | **Low** *(hard to fake terabytes of clean `CC0` data)* | `Clear Regulation` (`P7`) & `AI Models` (`P1` data moat) | [`Prompt V2-D`](criteria-prompts/v2-d-open-data-engagement-and-token-commons.md) |
| **E. Network AI Traffic & Edge VRAM/NPU Share** | `Cloudflare Radar API` + `Steam Hardware Survey` | Weekly / Monthly | **`49–51/51`** | **Medium** *(DNS resolver market-share variance)* | `Real-World Adoption` (`P6`) & `Next-Gen & Edge` (`P8`) | [`Prompt V2-E`](criteria-prompts/v2-e-network-ai-traffic-and-edge-hardware.md) |
| **F. Grid Queue Speed & Hourly Clean Power** | `Ember API` + `ENTSO-E` + `LBNL/EIA` + `World Bank B-READY` | Monthly / Annual | **`51/51`** | **Very Low** *(governed by physical megawatts & meters)* | `Compute & Power` (`P3`) & `Next-Gen & Edge` (`P8`) | [`Prompt V2-F`](criteria-prompts/v2-f-grid-interconnection-and-clean-power.md) |
| **G. Audited Clinical & Regulated AI Trials** | `ClinicalTrials.gov API v2` + `WHO ICTRP` + `FDA SaMD` list | Weekly | **`51/51`** | **Very Low** *(legally audited hospital/regulator filings)* | `Real-World Adoption` (`P6` high-stakes verification) | [`Prompt V2-G`](criteria-prompts/v2-g-audited-clinical-and-regulated-trials.md) |
| **H. Production AI Job-Posting Share** | `Indeed Hiring Lab` (`GitHub`) + `OECD.AI / Lightcast` + `LinkedIn` | Monthly | **`~38/51` direct** *(51 with LinkedIn imputation)* | **Low** *(employers pay to post real engineering roles)* | `Real-World Adoption` (`P6`) & `AI Talent` (`P5`) | [`Prompt V2-H`](criteria-prompts/v2-h-production-ai-job-postings.md) |

---

## Contributing & Proposing Indicator Refinements

Because every weight and raw country vector in this repository is published openly under `CC BY 4.0` ([`data/global-ai-nations-scorecard.csv`](data/global-ai-nations-scorecard.csv)), researchers, statistical offices, and open-source contributors are invited to submit pull requests testing sensitivity under alternative weights or adding reproducible scripts for Candidate Signals **A–H**.
---

## Companion Long-Form Empirical Studies & Country Essays (`iunera.com/kraken`)

While this GitHub repository provides the **open CSV dataset, 52 country spider charts, linked ecosystem directories, SWOT matrices, and copy-paste `criteria-prompts/`**, the companion long-form research articles below provide **narrative economic history, the 8 Methodological Dispute Registers (with sensitivity tornado charts), `W3C PROV-O` decision tables, and sector-specific policy analysis**:

- **Framework & Trajectory Studies:**
  - [How to Derive a Complete National AI Capability & Future Readiness Scorecard (`UNAS-91`): 9-Dimension Methodology & 8 Dispute Registers](https://www.iunera.com/kraken/how-to-derive-national-ai-capability-and-future-scorecard/)
  - [Global AI Country Comparison (`2023–2030F`): Why Demographics, Brain Drain, Grid Physics & Workforce Skill Decide Who Wins](https://www.iunera.com/kraken/global-ai-country-scorecard-comparison-demographics-brain-drain-2026-2027/)
  - [Future AI Readiness Index (`FAIRI = 36.7 / 100`): Measuring Transition From `AI 2.0` LLMs to `AI 3.0` & `AI 4.0`](https://www.iunera.com/kraken/future-ai-readiness-index-2026-ai-1-to-4-paradigms/)
  - [AI 2030 Predictions: Projecting National Scores, Paradigm Crossovers & Layer-by-Layer Leadership](https://www.iunera.com/kraken/ai-2030-predictions-country-scores-paradigm-leadership-trajectory/)
- **In-Depth Country & G10 Narrative Essays:**
  - [United States (`#1` · `80.4%`)](https://www.iunera.com/kraken/national-ai-scorecard-united-states-2026-2027/) · [China (`#2` · `73.3%`)](https://www.iunera.com/kraken/national-ai-scorecard-china-2026-2027/) · [United Kingdom (`#3` · `64.8%`)](https://www.iunera.com/kraken/national-ai-scorecard-uk-england-2026-2027/) · [Singapore (`#4` · `62.8%` / `89.6%` Intensity)](https://www.iunera.com/kraken/national-ai-scorecard-singapore-2026-2027/) · [France (`#6` · `61.9%`)](https://www.iunera.com/kraken/national-ai-scorecard-france-2026-2027/) · [Germany (`#7` · `61.6%`)](https://www.iunera.com/kraken/national-ai-scorecard-germany-2026-2027/) · [G10 Peers: Canada, Switzerland, Netherlands, Sweden & Belgium](https://www.iunera.com/kraken/national-ai-scorecard-g10-canada-switzerland-sweden-netherlands-2026-2027/) · [Japan (`#10` · `60.2%`)](https://www.iunera.com/kraken/national-ai-scorecard-japan-2026-2027/) · [European Union `EU-27` (`58.2%`)](https://www.iunera.com/kraken/national-ai-scorecard-european-union-2026-2027/) · [Italy (`#22` · `51.1%`)](https://www.iunera.com/kraken/national-ai-scorecard-italy-2026-2027/)
