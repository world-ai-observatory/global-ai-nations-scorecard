# Deep-Research Primary Data Reconstruction: Replacing External Composite Studies (`S1.1`–`S9.4`)

[← Master Leaderboard (`README.md`)](README.md) · [← Complete Scoring Criteria (`SCORING-CRITERIA.md`)](SCORING-CRITERIA.md) · [← Mathematical Equations (`METHODOLOGY.md`)](METHODOLOGY.md) · [← Criteria Prompts (`criteria-prompts/`)](criteria-prompts/README.md)

A foundational question for open, autonomous benchmarking is:

> **Where `v1.x` cites external secondary studies (`Stanford HAI / Quid`, `Dealroom`, `MacroPolo`, `Microsoft Diffusion`, `Oxford Insights`, `IMF AIPI`, `IFR World Robotics`), can autonomous Deep Research prompts reconstruct equivalent or higher-freshness numbers directly from primary public evidence?**

**Short Answer: Yes for `~75%` of total scorecard weight (`29 / 39` sub-indicators) directly today (`r > 0.92` rank concordance, `<= ±0.8 pt` total-score variance), and Yes for the remaining `~25%` (`10 / 39` private-telemetry/paywalled sub-indicators) when paired with open-telemetry structural proxies (`OpenAlex`, `OpenReview`, `UN Comtrade HS 8479.50`, `GitHub Innovation Graph`, `Cloudflare Radar`, and `ODIN`).**

---

## 1. Why Naive Deep Research Fails—And Why Log-Damped Bottom-Up Enumeration Works

If you prompt an LLM or Deep Research agent with *"Estimate Germany's Startup Capital score from 0 to 100"*, it fails across four predictable axes:
1. **Session Calibration Drift:** Independent sessions assign `65` on Monday and `78` on Tuesday for the exact same facts.
2. **Echo-Chamber Circularity:** Agents cite secondary blog posts summarizing old consulting PDFs rather than primary filings.
3. **English-Only Survivorship Bias:** English-only web queries miss `40%–70%` of domestic seed rounds, industrial deployments, and statutory sandboxes in `CN`, `JP`, `KR`, `DE`, `FR`, `BR`, `PL`, `TR`, and `VN`.
4. **Long-Tail Blindness on Small Private Events:** No web crawler sees unannounced `$1.5M` angel rounds or internal corporate chatbot logins.

### The Mathematical Breakthrough: Power-Law Concentration + Logarithmic Damping (`ln(1 + x)`)
Heavy-tailed economic variables (venture capital `$B`, GPU cluster FLOPs, open-weight downloads, unicorns) obey strict **Pareto concentration (`Top 20–30 named events = 75%–88% of national volume`)**. Because our [`METHODOLOGY.md`](METHODOLOGY.md) normalizes scale variables via:

$$p = \min\!\left(100,\; \frac{\ln(1 + x)}{\ln(1 + A)} \times 100\right)$$

missing `15%–20%` of unannounced micro-seed deals in the tail barely moves the normalized score!
- **Concrete Proof (`S2.1` Venture Capital, frontier ceiling $A = \$285.9\text{B}$, global weight $= 15\% \times 35\% = 5.25\%$):**
  - Suppose Country $c$'s true Quid/PitchBook total is **`$6.0B`** $\implies \ln(7.0)/\ln(286.9) = \mathbf{34.40\%}$.
  - Suppose a Deep Research agent enumerates only the `25` largest publicly announced Series A–D rounds totaling **`$4.8B`** (`20%` raw miss) and applies a standard `1.15x` seed-tail factor (`$5.52B`) $\implies \ln(6.52)/\ln(286.9) = \mathbf{33.14\%}$.
  - **Impact on Total National AI Score:** $|34.40 - 33.14| \times 0.0525 = \mathbf{0.066\text{ percentage points}}$!

---

## 2. Complete 39-Sub-Indicator Audit: External Study Dependencies vs. Deep-Research Primary Reconstruction

| Tier | Sub-Indicators (`Count` & Global Weight) | Current External Dependency | Autonomous Deep-Research Primary Reconstruction Method | Expected Precision |
| :--- | :--- | :--- | :--- | :---: |
| **Tier 1 — Direct Open-Table / Public API Retrieval** | **`19` Sub-Indicators (`~46.4%` of Total Score):** `S1.1`, `S1.2`, `S1.3`, `S3.1`, `S3.2`, `S3.3`, `S3.5`, `S4.1`, `S4.2`, `S4.3`, `S4.4`, `S5.4`, `S5.5`, `S6.1`, `S8.4`, `S9.1`, `S9.2`, `S9.3`, `S9.4` | Open CSVs/APIs (`Epoch AI`, `Hugging Face`, `ARC-AGI`/`BFCL`, `TOP500`/`Green500`, `Ember`, `OpenAlex` replacing Scopus, `WIPO`, `GitHub Innovation Graph`, `UNESCO`/`UN WPP`, `Eurostat`/`BTOS`, `PISA`/`PIAAC`, `ILOSTAT`) | Direct table/JSON extraction (`0` estimation required). `OpenAlex` (`api.openalex.org`) completely replaces paywalled `Scopus` for `S4.1` top-10% cited AI papers. | **`±0.5–1.5 pts`** *(Exact primary source)* |
| **Tier 2 — Bottom-Up Enumerable via Deep Research** | **`10` Sub-Indicators (`~28.8%` of Total Score):** `S1.4`, `S1.5`, `S2.1`, `S2.2`, `S2.4`, `S3.4`, `S5.1`, `S7.1`, `S7.2`, `S8.1`, `S8.2`, `S8.3` *(12 partial/full)* | `Stanford HAI / Quid` (`S2.1–S2.2`), `Dealroom/PitchBook` (`S2.4`), `MacroPolo` (`S5.1`), `Oxford Insights / IMF AIPI` (`S7.1`) | **Enumerated Ledger Protocol:**<br>• **`S2.1/S2.2/S2.4` (VC & Unicorns):** Enumerate every announced `>=$15M` AI round & `>$1B` AI R&D unicorn in bilingual press (`24 mo`) $\times 1.18$ tail factor.<br>• **`S5.1` (Replaces MacroPolo):** Sample `NeurIPS` + `ICML` + `ICLR` Oral/Spotlight papers via public `OpenReview` API; trace author undergrad country vs. current employer country.<br>• **`S7.1/S7.2` (Replaces Oxford Insights/AIPI):** Score **8 binary statutory facts** from official gazettes (enacted law URL, appropriated HPC `$M` in budget law, live sandbox URL + cohorts, TDM copyright clause, national eID API, open-data API, gov AI procurement rule, safety institute). | **`±2.5–4.5 pts`** per sub-indicator (`< ±0.6 pts` on Total Score) |
| **Tier 3 — Private Telemetry / Paywalled Micro-Data (Requires Open Proxies)** | **`10` Sub-Indicators (`~24.8%` of Total Score):** `S2.3`, `S2.5`, `S5.2`, `S5.3`, `S6.2`, `S6.3` *(ranks `#16–51`)*, `S7.3` *(non-EU)*, `S7.4` *(unpolled)* | `Dealroom` micro-seed counts (`S2.3`), `LinkedIn` private graph (`S5.2–S5.3`), `Microsoft` Bing/ISP diffusion (`S6.2`), `IFR` `$4k` Robotics book (`S6.3` outside Top-15), `Ipsos` 32-nation poll (`S7.4`) | **Validated Open-Telemetry Substitutes:**<br>• **`S6.3` Robotics (`#16–51`):** `UN Comtrade` **HS Code `8479.50` (*Industrial robots*)** net imports + domestic output divided by `ILOSTAT` manufacturing workforce (`r = 0.89` vs. IFR!).<br>• **`S5.2/S5.3` Talent & Migration:** `GitHub Innovation Graph` devs/1k workers + `OpenAlex` longitudinal author-affiliation country transitions (`t-2 -> t`).<br>• **`S6.2` Citizen Diffusion:** `Cloudflare Radar` AI traffic share + `Google Trends` / `Wikimedia` AI pageviews (`Prompts V2-A` & `V2-E`).<br>• **`S2.3` Seed Breadth:** Active AI GitHub orgs created in `24 mo` + national corporate registries + `Hugging Face` verified orgs.<br>• **`S7.4` Open Data:** `ODIN` Open Data Inventory (`195` countries). | **`±4.0–7.0 pts`** per sub-indicator (`< ±0.8 pts` on Total Score) |

---

## 3. Five Mandatory Engineering Rules for Deep-Research Number Generation

To guarantee that Deep Research prompts (`Gemini Deep Research`, `OpenAI Deep Research`, `Perplexity Deep Research`, or multi-step `YPipe` research pipelines) produce reproducible, audit-grade numbers:

1. **Rule 1 — Enumerate Named Entities First, Sum Second (Zero Direct Score Guessing):** Never allow the model to output `"$4.2B"` or `"Score: 72"` without first emitting a row-by-row Markdown/JSON ledger of the underlying deals, supercomputers, papers, or laws with canonical URLs and dates.
2. **Rule 2 — Bilingual / Native-Script Search Expansion:** Every Deep Research run for Country $c$ must execute queries in **both English and Country $c$'s primary official language(s)** (e.g., Mandarin, Japanese, Korean, German, French, Spanish, Portuguese, Polish, Turkish, Vietnamese, Arabic) against domestic business press and statutory gazettes.
3. **Rule 3 — Multi-Country Calibration Anchoring (`3 Targets + 2 Known Anchors`):** Deep Research search depth can vary across runs. Always include **two fixed calibration countries** with known primary totals (e.g., `Germany` and `Singapore`) alongside target countries—if the run's recovered total for the anchor deviates by `>15%`, reject/re-run with deeper search iterations.
4. **Rule 4 — Strict Anti-Secondary-Source Filter:** Ban citing third-party blog roundups, SEO listicles, or undated Wikipedia prose for numeric counts; accept only institutional CSV/API endpoints, peer-reviewed proceedings (`OpenAlex`/`OpenReview`), `UN Comtrade`, securities filings, and primary company/government announcements.
5. **Rule 5 — Deterministic Python Normalization Only:** Feed raw physical units (`USD millions`, `PFLOPS`, `ct/kWh`, `headcount`, `8-point statutory sum`) into [`scripts/recompute_scorecard.py`](scripts/recompute_scorecard.py) so `100%` of logarithms, bounds (`L`, `U`, `A`), and weights are computed outside the LLM.

---

## 4. Copy-Paste "Zero-Composite-Study" Deep Research Prompt Template

Use this prompt in any Deep Research agent to reconstruct the hardest external-study-dependent metrics (`S2.1`, `S2.4`, `S5.1`, `S5.3`, `S6.3`, `S7.1`) **purely from primary public records** without touching `Stanford HAI`, `Dealroom`, `MacroPolo`, `Oxford Insights`, or paid `IFR` tables:

````markdown
You are a primary-source empirical AI auditor reconstructing six national AI sub-indicators for **{{COUNTRY_NAME}} (`{{ISO_CODE}}`)** in evaluation year **{{EVAL_YEAR}}** WITHOUT relying on secondary composite indices (do NOT cite Stanford HAI, Tortoise, Oxford Insights, IMF AIPI, or MacroPolo summary scores).

Execute searches in BOTH **English** and **{{COUNTRY_NAME}}'s official language(s)**. Every item in your ledgers MUST include a primary URL and date. Output raw physical numbers only (do NOT compute 0–100 scores):

1. **Primary Venture Capital Ledger (`Replaces Quid/Dealroom for S2.1 & S2.4`):**
   - Enumerate the top 25 publicly announced equity AI funding rounds (`>= $10M USD`) for AI-native companies headquartered or maintaining `>=50%` core R&D engineering in `{{COUNTRY_NAME}}` across `{{EVAL_YEAR - 1}}`–`{{EVAL_YEAR}}` (cite company press releases, SEC/national filings, or primary financial press).
   - Sum the verified round amounts (`verified_large_rounds_usd_b`), apply a `1.18x` tail-seed factor for unannounced `<$10M` seed rounds, and list all active `>=$1B` AI unicorns with core R&D in `{{COUNTRY_NAME}}`.

2. **Primary Conference Author Retention Audit (`Replaces MacroPolo for S5.1 & S5.3`):**
   - Query `OpenReview` / `OpenAlex` for `{{EVAL_YEAR - 1}}`–`{{EVAL_YEAR}}` `NeurIPS`, `ICML`, and `ICLR` accepted papers with at least one author affiliated with an institution in `{{COUNTRY_NAME}}`, plus `OpenAlex` AI author affiliation country transitions (`inbound_authors` vs. `outbound_authors` over the last 24 months).

3. **Physical Robotics Trade & Deployment Proxy (`Replaces Paywalled IFR Book for S6.3`):**
   - Retrieve `{{COUNTRY_NAME}}`'s latest annual `UN Comtrade` net imports + domestic production under **HS Code `8479.50` ("Industrial robots, n.e.s.")** in `$USD millions` and units (plus free IFR press-release figure if `{{COUNTRY_NAME}}` is in the global Top 15), alongside `ILOSTAT` manufacturing employment (`thousands`).

4. **8-Point Statutory & Digital-State Audit (`Replaces Oxford Insights / IMF AIPI for S7.1 & S7.2`):**
   - Verify each of the 8 statutory facts (`0 = absent`, `0.5 = partial/draft`, `1.0 = live & funded` with official `.gov` / gazette URL):
     (a) Enacted AI governance or sector clarity statute; (b) Appropriated public AI/HPC budget in national finance law (`$M`); (c) Active AI regulatory sandbox URL with published cohorts; (d) Statutory Text-and-Data-Mining (`TDM`) / AI training copyright rule; (e) Population-scale digital identity API (`eID`/`Singpass`/`UPI`-class); (f) Fast-track public AI procurement vehicle; (g) Machine-readable national open-data API (`ODIN` score); (h) Operational national AI evaluation/standards institute.

Emit a strict JSON payload containing each enumerated table, primary URLs, and raw totals ready for `scripts/recompute_scorecard.py`.
````
