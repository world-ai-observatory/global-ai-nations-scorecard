# Forking, Extending Criteria & Adding Countries (`CONTRIBUTING.md`)

Welcome! This repository is explicitly engineered to be **forked, challenged, extended, and re-executed** by journalists, economists, ministries, open-source developers, and AI research agents (`CC BY 4.0`).

> **🎯 Core Governance Principle — 100% Autonomous Agent-Measurable AI Readiness:**
> Our goal is to measure a country's **complete AI readiness score exclusively via autonomous AI agents** backed by deterministic math—**never adding manual analyst ratings, subjective rubrics, or closed opinion surveys**. Pull requests that **(a) introduce new agent-measurable KPIs** or **(b) replace slow/manual institutional "hard KPIs"** with live, API-verifiable agent telemetry are our highest-priority contributions!

---

## 🍴 3 Popular Ways to Fork & Customize This Benchmark

### Option 1 — Build a Custom Sector or Policy Ranking in 60 Seconds
Want to publish a **Green Compute Index**, **Sovereign Defense AI Index**, **Healthcare AI Readiness Ranking**, or **ASEAN / LATAM / EU-27 Regional Scorecard**?
1. Fork this repository on GitHub.
2. Edit the dimension or sub-indicator weights in [`weights.json`](weights.json) (making sure the 9 dimension weights sum to `1.00`).
3. Run the zero-dependency Python recompute script:
   ```bash
   python3 scripts/recompute_scorecard.py --weights weights.json
   ```
4. Inspect any individual country's full 39-sub-indicator trace:
   ```bash
   python3 scripts/recompute_scorecard.py --country IT
   ```

### Option 2 — Add Additional Nations Using the Re-Executable Prompts
Want to add **Iceland, Slovenia, Hungary, Serbia, Morocco, Uruguay, Costa Rica, Kazakhstan, Bangladesh, or Pakistan**?
1. Open [`criteria-prompts/README.md`](criteria-prompts/README.md) and run **Prompts `01`–`09`** for your target country (`{{COUNTRY_NAME}}`, `{{ISO_CODE}}`), requiring a primary institutional `source_url` and reference year for every sub-indicator (`S1.1`–`S9.4`).
2. Run **[`Prompt 10`](criteria-prompts/10-full-country-synthesis-swot-and-trajectory.md)** to generate `countries/<iso>-<slug>.md` (including linked universities, linked domestic companies, 4 strategic assets, `2×2` SWOT, and `4` red lines).
3. Append the country's 39 sub-indicator row to [`data/global-ai-nations-subindicators.csv`](data/global-ai-nations-subindicators.csv), run `python3 scripts/recompute_scorecard.py`, and open a Pull Request!

### Option 3 — Introduce New Agent-Measurable KPIs (`v2.0` Live Telemetry)
In [`SCORING-CRITERIA.md` (Part II)](SCORING-CRITERIA.md#3-part-ii--candidate-objective-criteria-for-future-editions-v20-open-discussion) and [`criteria-prompts/v2-a..v2-h`](criteria-prompts/README.md), we specify **8 zero-survey, agent-queryable telemetry criteria** (`Google Trends` builder-to-buzz search volume, `PyPI` BigQuery geo-downloads, `GitHub Innovation Graph`, verified technical AI educator reach, active open-data API engagement, `Cloudflare Radar`, grid interconnection wait months, and `ClinicalTrials.gov` AI trials).
- Fork the repo, add a reproducible Python fetcher in `scripts/` that outputs a multi-country CSV column with full URL/API provenance, and submit a PR!

### Option 4 — Replace Legacy Slow/Manual "Hard KPIs" with Live Agentic Proxies
Several `v1.x` sub-indicators (`S1.1`–`S9.4`) currently depend on slow institutional releases (e.g., 18–24-month-lagged national enterprise AI adoption surveys, decennial `PIAAC` adult-skill assessments, or static annual PDF tables).
- If you discover a **publicly queryable API, package registry, network measurement, or machine-readable dataset** that an AI agent can fetch autonomously on demand to replace a lagged/manual "hard KPI":
  1. Document the empirical correlation and confounder controls against the legacy sub-indicator (`S1.1`–`S9.4`).
  2. Provide an agent prompt in `criteria-prompts/` + deterministic normalization anchors (`L`, `U`, `A`).
  3. Open a Pull Request—helping move the scorecard toward **100% zero-lag autonomous agentic measurement**!
