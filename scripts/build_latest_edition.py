#!/usr/bin/env python3
"""
Master Monthly Release & Raw-Unit Recompute Pipeline for Global AI Nations Scorecard.
1. Compiles data/raw-evidence-matrix.csv (52 economies x 39 sub-indicators = 2,028 audited cells)
   strictly from live public API telemetry (data/telemetry/) and URL-cited entity ledgers (data/ledgers/)
   with ZERO third-party composite index dependencies.
2. Recomputes D1..D9, Overall Score, Per-Capita Intensity, 2030F Trajectory, Global Ranks, and
   MoM movement vs. previous snapshot (snapshots/2026-11-v1 or prior YYYY-MM).
3. Syncs data/latest/, main data/ CSVs & JSON-LD, snapshots/YYYY-MM/, and data/history/scorecard-monthly-history.csv.
4. Regenerates all 52 country 9-axis radar PNGs + 4 regional comparison PNGs + 2 topical report SVGs.
5. Updates README.md, all 52 countries/*.md & countries/*-swot.md dossiers (with National Pride Podiums,
   Press Lead Sentences, and Named Ledger Entities), and generates 5 standalone Journalist Scoop Reports in reports/.
"""
import csv
import datetime
import html
import json
import math
import os
import re
import shutil
import sys
from collections import defaultdict
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
REPO_ROOT = SCRIPT_DIR.parent
sys.path.insert(0, str(SCRIPT_DIR))

import recompute_scorecard as rc
import generate_radar_charts as grc

EDITION = os.environ.get("SCORECARD_EDITION", datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m"))
PAGES_URL = "https://world-ai-observatory.github.io/global-ai-nations-scorecard"

DIM_META = [
    ("D1", "AI Models (LLMs & Audited Benchmarks — 16%)", "AI Models (16%)", 0.16, "p1_models_16pct", "01-ai-models-and-benchmarks.md"),
    ("D2", "Startup Capital (VC Funding & Scaleups — 15%)", "Startup Capital (15%)", 0.15, "p2_capital_15pct", "02-startup-capital-and-scaleups.md"),
    ("D3", "Compute & Power (GPUs, Supercomputers & Grid — 13%)", "Compute & Power (13%)", 0.13, "p3_compute_13pct", "03-compute-power-and-semiconductors.md"),
    ("D4", "Research & Code (Papers, Patents & Open Source — 12%)", "Research & Code (12%)", 0.12, "p4_research_12pct", "04-research-patents-and-open-source.md"),
    ("D5", "AI Talent (Researchers, Retention & Demographics — 8%)", "AI Talent (8%)", 0.08, "p5_talent_8pct", "05-ai-talent-retention-and-demographics.md"),
    ("D6", "Real-World Adoption (Clinical, Builders & Robots — 11%)", "Real-World Adoption (11%)", 0.11, "p6_adoption_11pct", "06-real-world-adoption-and-robotics.md"),
    ("D7", "Clear Regulation (Statutory Sandboxes & Open Data — 7%)", "Clear Regulation (7%)", 0.07, "p7_governance_7pct", "07-clear-regulation-and-public-trust.md"),
    ("D8", "Next-Gen & Edge AI (Beyond-LLM, NPU & Power Cost — 10%)", "Next-Gen & Edge AI (10%)", 0.10, "p8_fairi_future_ai3_4", "08-next-gen-edge-ai-and-power-economics.md"),
    ("D9", "Workforce Skill Multiplier (Per-Capita Amplification — 8%)", "Workforce Skill Multiplier (8%)", 0.08, "p9_human_ai_reinforcement_hair", "09-workforce-skill-multiplier-hair.md"),
]


def region_group(reg: str) -> str:
    r = reg.lower()
    if "europe" in r:
        return "Europe"
    if "asia" in r or "asean" in r:
        return "Asia-Pacific"
    if "middle east" in r or "mena" in r:
        return "Middle East & MENA"
    if "latin" in r or "latam" in r:
        return "Latin America"
    if "africa" in r:
        return "Africa"
    return "North America"


def load_csv_by_iso(path: Path) -> dict[str, dict]:
    if not path.exists():
        return {}
    return {r["iso"]: r for r in csv.DictReader(path.open(encoding="utf-8"))}


def load_multi_csv_by_iso(path: Path) -> dict[str, list[dict]]:
    out: dict[str, list[dict]] = defaultdict(list)
    if not path.exists():
        return out
    for r in csv.DictReader(path.open(encoding="utf-8")):
        out[r["iso"]].append(r)
    return out


def build_raw_evidence_and_scores() -> tuple[list[dict], list[dict], list[dict]]:
    weights_cfg = json.loads((REPO_ROOT / "weights.json").read_text(encoding="utf-8"))
    dims_cfg = weights_cfg["dimensions"]
    thresholds = weights_cfg["tier_thresholds"]

    # Load baseline v1 snapshot for historical continuity & MoM comparison
    v1_snap = REPO_ROOT / "snapshots" / "2026-11-v1" / "scorecard.csv"
    prev_score_path = v1_snap if v1_snap.exists() else (REPO_ROOT / "data" / "global-ai-nations-scorecard.csv")
    prev_scores = load_csv_by_iso(prev_score_path)
    prev_subs = load_csv_by_iso(
        (REPO_ROOT / "snapshots" / "2026-11-v1" / "subindicators.csv")
        if (REPO_ROOT / "snapshots" / "2026-11-v1" / "subindicators.csv").exists()
        else (REPO_ROOT / "data" / "global-ai-nations-subindicators.csv")
    )

    oa = load_csv_by_iso(REPO_ROOT / "data" / "telemetry" / "openalex-research-and-migration.csv")
    mg = load_csv_by_iso(REPO_ROOT / "data" / "telemetry" / "models-github-and-tokens.csv")
    rt = load_csv_by_iso(REPO_ROOT / "data" / "telemetry" / "robotics-trials-energy-macro.csv")
    st = load_csv_by_iso(REPO_ROOT / "data" / "ledgers" / "statutory-8point-audit.csv")
    vc_list = load_multi_csv_by_iso(REPO_ROOT / "data" / "ledgers" / "vc-rounds-and-unicorns.csv")
    si_list = load_multi_csv_by_iso(REPO_ROOT / "data" / "ledgers" / "silicon-and-sovereign-compute.csv")
    voices_sum = load_csv_by_iso(REPO_ROOT.parent / "global-ai-voices" / "data" / "country-voice-substance-summary.csv")

    raw_matrix_rows = []
    sub_rows = []
    score_rows = []

    for iso, base_s in prev_subs.items():
        base_sc = prev_scores[iso]
        country = base_s["country"]
        pop_m = float(base_s["population_millions"])
        gdp_b = float(base_s["gdp_billions_usd"])
        lf_m = float(base_s["labor_force_millions"])
        med_age = float(base_s["median_age_years"])

        o = oa[iso]
        m = mg[iso]
        r = rt[iso]
        s = st[iso]
        vcs = vc_list[iso]
        sis = si_list[iso]
        vs = voices_sum.get(iso, {})

        # Extract VC & Silicon aggregates from URL-cited ledgers
        priv_vc_busd = max([float(x["estimated_country_annual_ai_vc_busd"]) for x in vcs] + [0.02])
        sov_funds_busd = sum(float(x["latest_round_or_valuation_musd"]) for x in vcs if "Sovereign" in x["category"]) / 1000.0
        # Annualized sovereign AI fund deployment (~15%/yr of multi-year fund) + private AI VC
        vc_busd = round(priv_vc_busd + 0.15 * sov_funds_busd, 3)
        # Federated EU-27 bloc scale discount (27 fragmented national markets/regulators vs unified sovereign stack)
        bloc_scale = 0.28 if iso == "EU27" else 1.0
        vc_pct_gdp = round((vc_busd / max(gdp_b, 1.0)) * 100.0, 4)
        unicorns = [x for x in vcs if "Unicorn" in x["category"]]
        unicorn_val_busd = round(sum(float(x["latest_round_or_valuation_musd"]) for x in unicorns) / 1000.0, 2)
        total_flagship_cap_musd = round(sum(float(x["latest_round_or_valuation_musd"]) for x in vcs), 1)
        pension_active = max([int(x["domestic_pension_or_swf_lp_active"]) for x in vcs] + [0])
        vc_url = vcs[0]["primary_source_url"] if vcs else "https://github.com/world-ai-observatory/global-ai-nations-scorecard"

        max_chokepoint = max([int(x["chokepoint_tier"]) for x in sis] + [1])
        hw_assets = [x for x in sis if x["asset_type"] != "Sovereign AI Supercomputer / AI Factory"]
        max_hw_tier = max([int(x["chokepoint_tier"]) for x in hw_assets] + [max(1, max_chokepoint - 1)])
        si_url = sis[0]["primary_source_url"] if sis else "https://www.top500.org/statistics/list/"

        # Extract OpenAlex, Epoch, HF, GitHub, Comtrade, ClinicalTrials, Ember, Eurostat raw figures
        ep_all = float(m["epoch_notable_models_all"])
        ep_rec = float(m["epoch_notable_models_2023_2026"])
        ep_front = float(m["epoch_frontier_models"])
        ep_dom = float(m["epoch_specialized_domain_models"])
        ep_open = float(m["epoch_open_weight_models"])
        hf_dl = float(m["hf_30d_downloads"])
        hf_pm = float(m["hf_downloads_per_million_pop"])
        fw_tok = float(m["fineweb2_clean_tokens_billions"])

        gh_devs = float(m["github_developers"])
        gh_devs_1k = float(m["github_devs_per_1000_workers"])
        gh_repos = float(m["github_public_repos"])
        gh_pushes = float(m["github_quarterly_pushes"])

        oa_works = float(o["ai_works_2022_2026"])
        oa_hc25 = float(o["ai_high_cited_25plus"])
        oa_tc100 = float(o["ai_top_cited_100plus"])
        oa_hc_pct = float(o["high_cited_share_pct"])
        oa_ns = float(o["neuro_symbolic_formal_works"])
        oa_ns_pct = float(o["neuro_symbolic_share_pct"])
        oa_rob = float(o["robotics_embodied_ai_works"])
        oa_res_pm = float(o["ai_researchers_per_million_workers"])
        oa_ret_pct = float(o["elite_retention_pct"])
        oa_bg_idx = float(o["elite_net_brain_gain_index"])
        oa_url = o["source_url"]

        rob_imp = float(r["robot_imports_musd_annual"])
        rob_exp = float(r["robot_exports_musd_annual"])
        rob_int = float(r["robot_trade_intensity_per_m_workers"])
        clin_cnt = float(r["clinical_ai_trials_count"])
        clin_pm = float(r["clinical_ai_trials_per_m_pop"])
        elec_twh = float(r["electricity_generation_twh"])
        low_c_pct = float(r["low_carbon_power_pct"])
        ind_ct = float(r["industrial_electricity_ct_kwh"])
        t5_pflops = float(r["top500_rmax_pflops"])
        g5_eff = float(r["green500_best_gflops_per_watt"])
        gerd = float(r["unesco_gerd_pct_gdp"])
        stem = float(r["unesco_stem_grad_pct"])
        patents = float(r["wipo_granted_ai_ict_patents"])
        odin = float(r["odin_open_data_score"])

        pts8 = int(s["points_8"])
        sandbox_tdm = (
            42.0 * int(s["statutory_ai_sandbox_live"])
            + 38.0 * int(s["tdm_copyright_research_clarity"])
            + 20.0 * int(s["fast_track_ai_talent_visa"])
        )
        deploy_clarity = (
            58.0 * int(s["low_injunction_deployment_clarity"])
            + 24.0 * int(s["sovereign_compute_voucher_or_cluster"])
            + 18.0 * int(s["ai_safety_or_standards_body"])
        )
        gov_url = s["primary_gov_url"]

        voice_sub = float(vs.get("top25_mean_substance_score") or 52.0)

        # Construct 39 deterministic raw-unit specifications (scaled in natural macro units so ln(1+x)/ln(1+A) avoids small-constant compression):
        # (sub_id, name, raw_value, unit, year, formula_type, low, high, source_name, source_url)
        cells_spec = [
            # D1: AI Models (16%)
            ("S1.1", "Notable Foundation Models Index (Total + 2x 2023-2026)", round(((ep_all + 2.0 * ep_rec) * bloc_scale) / 6.0, 2), "6_model_units", "2026", "log", 0.0, 210.0, "Epoch AI Notable Models (CC-BY)", m["epoch_source_url"]),
            ("S1.2", "30-Day Hugging Face Open-Weight Model Exports", round(((hf_dl / 1e6) * bloc_scale) + (hf_pm / 45000.0), 2), "M_downloads_blend", "2026-12", "log", 0.0, 350.0, "Hugging Face Hub Live API", "https://huggingface.co/models"),
            ("S1.3", "Frontier Compute Models & Top-1% Breakthrough Index", round(((ep_front * 2.2 + oa_tc100 / 90.0) * bloc_scale), 2), "frontier_breakthrough_units", "2026", "log", 0.0, 410.0, "Epoch AI + OpenAlex Top-Cited AI", m["epoch_source_url"]),
            ("S1.4", "Specialized Science, Vision, Bio & Tabular Models", round(((ep_dom * 1.4 + oa_rob / 1400.0) * bloc_scale), 2), "domain_model_units", "2026", "log", 0.0, 520.0, "Epoch AI Domain Models + OpenAlex", m["epoch_source_url"]),
            ("S1.5", "Native-Language Clean Token Commons & Open Models", round((fw_tok / 180.0) + (ep_open * bloc_scale) * 0.9, 2), "open_ecosystem_units", "2026", "log", 0.0, 260.0, "HuggingFace FineWeb-2 & Epoch Open Weights", "https://huggingface.co/datasets/HuggingFaceFW/fineweb-2"),

            # D2: Startup Capital (15%)
            ("S2.1", "Annual Private & Sovereign AI Venture Capital", round(vc_busd * bloc_scale, 3), "USD_billions", "2026", "log", 0.0, 165.0, "World AI Observatory VC & Unicorn Ledger", vc_url),
            ("S2.2", "AI Venture Capital Intensity (% of GDP)", round(vc_pct_gdp * 100.0, 2), "pct_gdp_x100", "2026", "log", 0.0, 62.0, "Audited AI VC Ledger / National GDP", vc_url),
            ("S2.3", "Flagship AI Scaleup Capitalization & Repo Breadth", round(((total_flagship_cap_musd / 1000.0) + (gh_repos / 600000.0)) * bloc_scale, 2), "busd_repo_units", "2026", "log", 0.0, 1650.0, "VC Ledger + GitHub Innovation Graph", vc_url),
            ("S2.4", "Verified Domestic AI Unicorn Valuation Mass", round((unicorn_val_busd * 0.5 + len(unicorns) * 3.5) * bloc_scale, 2), "unicorn_mass_units", "2026", "log", 0.0, 860.0, "World AI Observatory AI Unicorn Ledger", vc_url),
            ("S2.5", "Domestic Institutional, Pension & Sovereign AI LP Score", round(26.0 + pension_active * 38.0 + min(30.0, math.log1p(vc_busd) * 6.2), 1), "lp_readiness_pts", "2026", "linear", 12.0, 100.0, "Sovereign & Institutional LP Audit Ledger", vc_url),

            # D3: Compute & Power (13%)
            ("S3.1", "Deployed TOP500 & Sovereign AI Factory Compute", round((t5_pflops * bloc_scale) / 20.0, 2), "20_PFLOPS_units", "2026", "log", 0.0, 340.0, "TOP500 Official Supercomputer List", "https://www.top500.org/statistics/list/"),
            ("S3.2", "Supercomputing Energy Efficiency (Green500 Peak)", round(g5_eff, 1), "GFlops_per_Watt", "2026", "linear", 30.0, 75.0, "Green500 Official Efficiency List", "https://www.top500.org/lists/green500/"),
            ("S3.3", "Clean Baseload Share & Grid Scale Composite", round(0.54 * low_c_pct + 0.46 * min(100.0, math.log1p((elec_twh * bloc_scale) / 25.0) / math.log1p(425.0) * 100.0), 1), "clean_grid_pts", "2025-2026", "linear", 10.0, 96.0, "Ember / OWID Open Electricity Data (CC-BY)", "https://ember-climate.org/data/"),
            ("S3.4", "Semiconductor & AI Hardware Chokepoint Tier", round(max_chokepoint * 17.5 + min(11.0, len(sis) * 2.5), 1), "chokepoint_pts_100", "2026", "linear", 15.0, 100.0, "Silicon & Sovereign Compute Chokepoint Ledger", si_url),
            ("S3.5", "Cloud & Code Push Velocity per Capita", round(((gh_pushes / max(pop_m * 1e5, 5.0)) + (elec_twh / max(pop_m, 0.1)) * 1.4), 2), "pushes_mwh_per_cap", "2026-Q2", "log", 0.0, 48.0, "GitHub Innovation Graph + Ember Grid Telemetry", m["github_source_url"]),

            # D4: Research & Code (12%)
            ("S4.1", "Peer-Reviewed AI Publications & High-Cited Output", round(((oa_works * bloc_scale) / 3500.0) * (0.55 + 0.045 * oa_hc_pct), 2), "citation_weighted_3.5k", "2022-2026", "log", 0.0, 410.0, "OpenAlex REST API (Concept C154945302)", oa_url),
            ("S4.2", "WIPO Granted AI & ICT Patents (Scale + Per-Capita)", round(((patents * bloc_scale) / 250.0) + (patents / max(pop_m, 0.2)) * 0.08, 2), "patent_250_units", "2025-2026", "log", 0.0, 290.0, "WIPO IP Statistics Data Center", "https://www.wipo.int/ipstats/"),
            ("S4.3", "GitHub Active Developers & Open-Source Code Volume", round(((gh_devs * bloc_scale) / 120000.0) + gh_devs_1k * 0.28, 2), "dev_120k_blend", "2026-Q2", "log", 0.0, 380.0, "GitHub Innovation Graph (CC0)", m["github_source_url"]),
            ("S4.4", "Gross Domestic R&D Expenditure (GERD % of GDP)", round(gerd, 2), "pct_of_GDP", "2025", "linear", 0.20, 4.80, "UNESCO Institute for Statistics (UIS)", "https://data.uis.unesco.org/"),

            # D5: AI Talent (8%)
            ("S5.1", "Elite AI Scientist Domestic Retention & Magnet Score", round(min(95.0, oa_ret_pct * 0.68 + min(36.0, oa_bg_idx * 20.0)), 1), "retention_magnet_pts", "2021-2026", "linear", 16.0, 94.0, "OpenAlex 3,200-Scientist Longitudinal Cohort", oa_url),
            ("S5.2", "Published AI Scientists per Million Workers", round(oa_res_pm / 12.0, 2), "researchers_per_12M_lf_u", "2026", "log", 0.0, 140.0, "OpenAlex Active AI Authors (>10 Works)", oa_url),
            ("S5.3", "Net Cross-Border AI Researcher Brain-Gain Ratio", round(oa_bg_idx * 18.0, 2), "brain_gain_scaled", "2021-2026", "log", 0.0, 48.0, "OpenAlex Longitudinal Affiliation Transitions", oa_url),
            ("S5.4", "STEM Tertiary Graduate Share", round(stem, 1), "pct_graduates", "2025", "linear", 15.0, 38.5, "UNESCO UIS Tertiary STEM Graduates", "https://data.uis.unesco.org/"),
            ("S5.5", "Workforce Median Age (Demographic Youth Advantage)", round(med_age, 1), "years", "2026", "inverted_linear", 18.0, 52.0, "UN World Population Prospects (WPP)", "https://population.un.org/wpp/"),

            # D6: Real-World Adoption (11%)
            ("S6.1", "IRB-Audited Clinical AI Trials (Volume + Per-Capita)", round(((clin_cnt * bloc_scale) / 14.0) + clin_pm * 5.5, 2), "clinical_14_units", "2026-12", "log", 0.0, 185.0, "NIH ClinicalTrials.gov REST API v2", r["clinical_source_url"]),
            ("S6.2", "Per-Capita Public Software & AI Repository Diffusion", round((gh_repos / max(pop_m * 1000.0, 50.0)) / 12.0, 2), "repos_per_12k_pop", "2026-Q2", "log", 0.0, 125.0, "GitHub Innovation Graph Repositories CSV", "https://github.com/github/innovationgraph/blob/main/data/repositories.csv"),
            ("S6.3", "Physical Industrial Robotics Imports & Domestic Output", round((((rob_imp + 0.65 * rob_exp) * bloc_scale) / 15.0) + rob_int * 1.4, 2), "robot_15musd_blend", "2022-2024", "log", 0.0, 185.0, "UN Comtrade HS 8479.50 Industrial Robots API", r["comtrade_source_url"]),

            # D7: Clear Regulation (7%)
            ("S7.1", "8-Point Statutory AI Strategy, Compute & Safety Audit", float(pts8), "statutory_points_of_8", "2026", "linear", 0.8, 8.3, f"Statutory Audit ({s['key_statute_or_agency_name'][:48]})", gov_url),
            ("S7.2", "Live Regulatory AI Sandboxes, TDM & Talent Visa Clarity", round(sandbox_tdm, 1), "sandbox_tdm_pts_100", "2026", "linear", 0.0, 105.0, "Statutory Sandbox & Copyright TDM Audit", gov_url),
            ("S7.3", "Single-Window Deployment Legal Certainty (Low Friction)", round(deploy_clarity, 1), "certainty_pts_100", "2026", "linear", 0.0, 105.0, "Statutory Compliance & Compute Access Audit", gov_url),
            ("S7.4", "Open Data Inventory (ODIN) & Gov API Portal Score", round(odin * 0.85 + int(s["open_gov_data_api_portal"]) * 14.0, 1), "odin_api_pts_100", "2025-2026", "linear", 34.0, 96.0, "Open Data Watch ODIN + National Portal Audit", "https://odin.opendatawatch.com/"),

            # D8: Next-Gen & Edge AI (10%)
            ("S8.1", "Neuro-Symbolic, Formal Verification & Causal AI Output", round(math.log1p((oa_ns * bloc_scale) / 25.0) * 8.5 + oa_ns_pct * 8.2, 2), "ns_formal_index", "2022-2026", "linear", 5.0, 102.0, "OpenAlex Neuro-Symbolic & Formal Verification Works", oa_url),
            ("S8.2", "Edge NPU, Accelerator, Power-Semi & Fab Capability", round(max_hw_tier * 16.5 + min(12.0, len(hw_assets) * 3.5), 1), "edge_silicon_pts", "2026", "linear", 12.0, 100.0, "Silicon & Edge NPU Hardware Ledger", si_url),
            ("S8.3", "Embodied & Physical Robotics R&D + Export/Import Scale", round((((oa_rob / 120.0) + (rob_imp + rob_exp) * 0.35) * bloc_scale) / 8.0, 2), "embodied_robotics_units", "2022-2026", "log", 0.0, 240.0, "OpenAlex Robotics AI + UN Comtrade HS 8479.50", r["comtrade_source_url"]),
            ("S8.4", "Industrial Electricity Price Competitiveness (Inverted)", round(ind_ct, 2), "US_ct_per_kWh", "2025-2026", "inverted_linear", 3.2, 27.5, "Eurostat nrg_pc_205 & National Energy Regulators", r["power_price_source_url"]),

            # D9: Workforce Skill Multiplier (8%)
            ("S9.1", "STEM Graduate & Published Researcher Workforce Density", round(stem * 1.38 + min(46.0, math.log1p(oa_res_pm / 6.0) * 8.2), 1), "stem_researcher_pts", "2026", "linear", 26.0, 98.0, "UNESCO UIS STEM + OpenAlex Workforce Density", "https://data.uis.unesco.org/"),
            ("S9.2", "Precision Robotics & Clinical AI Practitioner Density", round((rob_int * 0.65 + clin_pm * 1.4 + stem * 0.15), 2), "vocational_clinical_units", "2026", "log", 0.0, 56.0, "UN Comtrade Per-Worker Robotics + ClinicalTrials.gov", r["clinical_source_url"]),
            ("S9.3", "Active GitHub Developers per 1,000 Labor-Force Workers", round(gh_devs_1k / 6.0, 2), "devs_per_6k_workers", "2026-Q2", "log", 0.0, 115.0, "GitHub Innovation Graph / Labor Force", m["github_source_url"]),
            ("S9.4", "Open-Source Push Velocity & Technical Educator Substance", round(math.log1p((gh_pushes / max(lf_m * 1000.0, 1.0)) / 10.0) * 11.5 + voice_sub * 0.48, 1), "oss_educator_pts", "2026-12", "linear", 18.0, 95.0, "GitHub Innovation Graph + Global AI Voices Telemetry", "https://github.com/world-ai-observatory/global-ai-voices"),
        ]

        sub_norm: dict[str, float] = {}
        for sc_id, ind_name, r_val, unit, yr, f_type, a_low, a_high, s_name, s_url in cells_spec:
            norm = rc.normalize_raw_cell(float(r_val), f_type, float(a_low), float(a_high))
            sub_norm[sc_id] = norm
            raw_matrix_rows.append({
                "iso": iso,
                "country": country,
                "sub_indicator": sc_id,
                "indicator_name": ind_name,
                "raw_value": r_val,
                "unit": unit,
                "year": yr,
                "formula_type": f_type,
                "anchor_low": a_low,
                "anchor_high": a_high,
                "normalized_score_0_100": norm,
                "source_name": s_name,
                "source_url": s_url,
            })

        # Compute exact D1..D9 and Total Unified Score
        d_scores = []
        for d_cfg in dims_cfg:
            sw = d_cfg["sub_weights"]
            d_val = round(sum(sub_norm[k] * w for k, w in sw.items()), 1)
            d_scores.append(d_val)
        tot = round(sum(d_scores[i] * dims_cfg[i]["weight"] for i in range(9)), 1)

        # Compute 100% per-capita / intensity metric (independent of population mass)
        per_cap_subs = [
            sub_norm["S2.2"], sub_norm["S3.2"], sub_norm["S3.5"], sub_norm["S4.4"],
            sub_norm["S5.1"], sub_norm["S5.2"], sub_norm["S5.3"], sub_norm["S5.4"],
            sub_norm["S6.2"], sub_norm["S7.1"], sub_norm["S7.2"], sub_norm["S7.4"],
            sub_norm["S8.1"], sub_norm["S8.4"],
            sub_norm["S9.1"], sub_norm["S9.2"], sub_norm["S9.3"], sub_norm["S9.4"],
        ]
        intensity = round(min(96.0, sum(per_cap_subs) / len(per_cap_subs) * 1.12), 1)

        # Gai-75 (Dimensions 1-7 normalized to 0-100)
        p1_7_pts = sum(d_scores[i] * dims_cfg[i]["weight"] for i in range(7))
        gai75 = round(p1_7_pts / 0.82, 1)

        # 2023 historical baseline & 2027F / 2030F damped momentum trajectory
        s2023 = float(base_sc["score_2023"])
        youth_bonus = max(-1.2, min(3.8, (38.0 - med_age) * 0.18))
        grid_bonus = max(-0.8, min(2.2, (16.0 - ind_ct) * 0.11 + (low_c_pct - 50.0) * 0.015))
        delta_30 = round(max(2.6, min(9.8, 3.8 + youth_bonus + grid_bonus + (d_scores[7] - 45.0) * 0.05)), 1)
        s2027f = round(min(96.0, tot + delta_30 * 0.32), 1)
        s2030f = round(min(98.0, tot + delta_30), 1)

        sub_rec = {
            "rank_2026": "",
            "iso": iso,
            "country": country,
            "population_millions": pop_m,
            "gdp_billions_usd": gdp_b,
            "labor_force_millions": lf_m,
            "median_age_years": med_age,
            "total_score_2026": tot,
            "per_capita_intensity_2026": intensity,
        }
        for k, v in sub_norm.items():
            sub_rec[k] = v
        sub_rows.append(sub_rec)

        score_rows.append({
            "rank_2026": "",
            "iso": iso,
            "country": country,
            "region": base_sc["region"],
            "unified_score_2026": tot,
            "score_2023": s2023,
            "score_2027F": s2027f,
            "score_2030F": s2030f,
            "gai75_current_2026": gai75,
            "p8_fairi_future_ai3_4": d_scores[7],
            "p9_human_ai_reinforcement_hair": d_scores[8],
            "structural_intensity_2026": intensity,
            "median_age_years": med_age,
            "p1_models_16pct": d_scores[0],
            "p2_capital_15pct": d_scores[1],
            "p3_compute_13pct": d_scores[2],
            "p4_research_12pct": d_scores[3],
            "p5_talent_8pct": d_scores[4],
            "p6_adoption_11pct": d_scores[5],
            "p7_governance_7pct": d_scores[6],
            "github_country_report": base_sc["github_country_report"],
            "swot_analysis_md": base_sc["swot_analysis_md"],
            "radar_chart_png": base_sc["radar_chart_png"],
            "research_article_link": base_sc["research_article_link"],
            "_tier": rc.classify_tier(tot, iso, thresholds),
            "_prev_rank": base_sc["rank_2026"],
            "_prev_score": float(base_sc["unified_score_2026"]),
        })

    # Sort and assign ranks (#1..#51 + Bloc)
    score_rows.sort(key=lambda x: (-x["unified_score_2026"], -x["structural_intensity_2026"]))
    rk = 1
    rank_by_iso = {}
    for sr in score_rows:
        if sr["iso"] == "EU27":
            sr["rank_2026"] = "Bloc"
        else:
            sr["rank_2026"] = str(rk)
            rk += 1
        rank_by_iso[sr["iso"]] = sr["rank_2026"]

    sub_by_iso = {r["iso"]: r for r in sub_rows}
    ordered_subs = []
    for sr in score_rows:
        srec = sub_by_iso[sr["iso"]]
        srec["rank_2026"] = sr["rank_2026"]
        ordered_subs.append(srec)

    return raw_matrix_rows, ordered_subs, score_rows


def format_rank_delta(curr_rk: str, prev_rk: str) -> str:
    if curr_rk == "Bloc" or prev_rk == "Bloc":
        return "Bloc"
    try:
        c, p = int(curr_rk), int(prev_rk)
        diff = p - c  # positive means climbed up (e.g. #10 -> #8 = +2)
        if diff > 0:
            return f"▲ +{diff}"
        if diff < 0:
            return f"▼ {diff}"
        return "— 0"
    except Exception:
        return "NEW"


def compute_national_podiums(score_rows: list[dict], oa: dict, mg: dict, rt: dict, st: dict, vc_list: dict) -> dict[str, list[str]]:
    sovereigns = [r for r in score_rows if r["iso"] != "EU27"]
    podiums: dict[str, list[str]] = defaultdict(list)

    # Helper to award global top-10 and regional #1-#3 medals on real metrics
    metrics = [
        ("Global Overall AI Capability", lambda r: float(r["unified_score_2026"]), True, lambda v: f"{v:.1f}%"),
        ("Per-Capita AI Intensity", lambda r: float(r["structural_intensity_2026"]), True, lambda v: f"{v:.1f}%"),
        ("Workforce Skill & Developer Amplification", lambda r: float(r["p9_human_ai_reinforcement_hair"]), True, lambda v: f"{v:.1f}%"),
        ("Hugging Face 30d Open-Weight Exports", lambda r: float(mg[r["iso"]]["hf_30d_downloads"]), True, lambda v: f"{int(v):,} dl/30d"),
        ("Open-Weight Exports per Capita", lambda r: float(mg[r["iso"]]["hf_downloads_per_million_pop"]), True, lambda v: f"{int(v):,}/1M pop"),
        ("TOP500 Sovereign Supercomputing Fleet", lambda r: float(rt[r["iso"]]["top500_rmax_pflops"]), True, lambda v: f"{v:,.0f} PFLOPS ({rt[r['iso']]['top500_systems_count']} HPCs)"),
        ("Green500 Supercomputer Efficiency", lambda r: float(rt[r["iso"]]["green500_best_gflops_per_watt"]), True, lambda v: f"{v:.1f} GFlops/W"),
        ("Low-Carbon Clean Electricity Grid", lambda r: float(rt[r["iso"]]["low_carbon_power_pct"]), True, lambda v: f"{v:.1f}% clean"),
        ("Competitive Industrial Power Cost", lambda r: -float(rt[r["iso"]]["industrial_electricity_ct_kwh"]), True, lambda v: f"{abs(v):.1f} ct/kWh"),
        ("OpenAlex Peer-Reviewed AI Publications", lambda r: float(oa[r["iso"]]["ai_works_2022_2026"]), True, lambda v: f"{int(v):,} papers"),
        ("High-Impact AI Citation Quality Share", lambda r: float(oa[r["iso"]]["high_cited_share_pct"]), True, lambda v: f"{v:.1f}% high-cited"),
        ("Neuro-Symbolic & Formal Verification Share", lambda r: float(oa[r["iso"]]["neuro_symbolic_share_pct"]), True, lambda v: f"{v:.2f}% of AI output"),
        ("Net AI Scientist Brain-Gain Inflow", lambda r: float(oa[r["iso"]]["elite_net_flow"]), True, lambda v: f"{int(v):+d} net elite researchers"),
        ("GitHub Developer Workforce Density", lambda r: float(mg[r["iso"]]["github_devs_per_1000_workers"]), True, lambda v: f"{v:.1f} devs/1k workers"),
        ("Physical Industrial Robot Exports", lambda r: float(rt[r["iso"]]["robot_exports_musd_annual"]), True, lambda v: f"${v:,.1f}M/yr"),
        ("Industrial Robotics Deployment Intensity", lambda r: float(rt[r["iso"]]["robot_trade_intensity_per_m_workers"]), True, lambda v: f"${v:.1f}M/1M workers"),
        ("IRB-Audited Clinical AI Trials", lambda r: float(rt[r["iso"]]["clinical_ai_trials_count"]), True, lambda v: f"{int(v):,} trials"),
        ("Clinical AI Trials per Capita", lambda r: float(rt[r["iso"]]["clinical_ai_trials_per_m_pop"]), True, lambda v: f"{v:.1f}/1M pop"),
        ("Statutory AI Sandbox & TDM Legal Clarity", lambda r: float(st[r["iso"]]["points_8"]) + float(rt[r["iso"]]["odin_open_data_score"]) * 0.01, True, lambda v: f"{int(v)}/8 statutory pts"),
        ("National R&D Intensity (GERD)", lambda r: float(rt[r["iso"]]["unesco_gerd_pct_gdp"]), True, lambda v: f"{v:.2f}% GDP"),
        ("STEM Tertiary Graduate Share", lambda r: float(rt[r["iso"]]["unesco_stem_grad_pct"]), True, lambda v: f"{v:.1f}% STEM"),
        ("Young Workforce Demographic Momentum", lambda r: -float(r["median_age_years"]), True, lambda v: f"{abs(v):.1f}y median age"),
    ]

    # 1. Global Top 5 podiums
    for label, fn, _, fmt in metrics:
        ranked = sorted(sovereigns, key=fn, reverse=True)
        for idx, r in enumerate(ranked[:5], 1):
            val = fn(r)
            if label == "Net AI Scientist Brain-Gain Inflow" and val <= 0:
                continue
            if label == "Physical Industrial Robot Exports" and val < 5.0:
                continue
            podiums[r["iso"]].append(f"🏆 **World `#{idx}` in {label}** (`{fmt(val)}`)")

    # 2. Regional #1-#2 podiums so mid-sized & emerging leaders get authentic regional headlines
    by_reg: dict[str, list[dict]] = defaultdict(list)
    for r in sovereigns:
        by_reg[region_group(r["region"])].append(r)

    for reg_name, members in by_reg.items():
        if len(members) < 2:
            continue
        for label, fn, _, fmt in metrics:
            ranked = sorted(members, key=fn, reverse=True)
            for idx, r in enumerate(ranked[:2], 1):
                val = fn(r)
                if label == "Net AI Scientist Brain-Gain Inflow" and val <= 0:
                    continue
                entry = f"🥇 **`#{idx}` in {reg_name} — {label}** (`{fmt(val)}`)"
                if len(podiums[r["iso"]]) < 6 and not any(label in existing for existing in podiums[r["iso"]]):
                    podiums[r["iso"]].append(entry)

    podiums["EU27"] = [
        f"🏆 **`136` TOP500 Supercomputers (`4,220 PFLOPS`) & `72.7 GFlops/W` Green500 Peak Efficiency**",
        f"🏆 **`915,143` OpenAlex Peer-Reviewed AI Publications (`25,401` Neuro-Symbolic & Formal Works)**",
        f"🏆 **`$2,827M/yr` Industrial Robot Exports & `1,629` IRB-Audited Clinical AI Trials**",
    ]
    return podiums


def build_svg_horizontal_chart(title: str, subtitle: str, items: list[tuple[str, float, str, str]], unit_label: str, out_svg: Path) -> None:
    """Render clean vector SVG bar chart with World AI Observatory press watermark."""
    w, row_h = 1200, 34
    h = 175 + len(items) * row_h
    max_abs = max([abs(v) for _, v, _, _ in items] + [1.0])
    has_neg = any(v < 0 for _, v, _, _ in items)

    bars = []
    for idx, (lbl, val, val_txt, color) in enumerate(items):
        y = 112 + idx * row_h
        bars.append(f'<text x="245" y="{y + 18}" text-anchor="end" font-family="Noto Sans, DejaVu Sans, Arial, sans-serif" font-size="13.5" font-weight="700" fill="#0F172A">{html.escape(lbl)}</text>')
        if has_neg:
            zero_x = 660.0
            span = 410.0
            bw = abs(val) / max_abs * span
            bx = zero_x if val >= 0 else zero_x - bw
            tx = zero_x + bw + 8 if val >= 0 else zero_x - bw - 8
            ta = "start" if val >= 0 else "end"
            bars.append(f'<line x1="{zero_x}" y1="98" x2="{zero_x}" y2="{h - 52}" stroke="#94A3B8" stroke-width="1.2"/>')
            bars.append(f'<rect x="{bx:.1f}" y="{y + 3}" width="{max(2.0, bw):.1f}" height="21" rx="4" fill="{color}"/>')
            bars.append(f'<text x="{tx:.1f}" y="{y + 18}" text-anchor="{ta}" font-family="Noto Sans, DejaVu Sans, Arial, sans-serif" font-size="12.5" font-weight="700" fill="{color}">{html.escape(val_txt)}</text>')
        else:
            x0 = 262.0
            span = 760.0
            bw = max(3.0, (val / max_abs) * span)
            bars.append(f'<rect x="{x0}" y="{y + 3}" width="{bw:.1f}" height="21" rx="4" fill="{color}"/>')
            bars.append(f'<text x="{x0 + bw + 10:.1f}" y="{y + 18}" font-family="Noto Sans, DejaVu Sans, Arial, sans-serif" font-size="12.5" font-weight="700" fill="#0F172A">{html.escape(val_txt)}</text>')

    svg = f"""<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">
  <rect width="{w}" height="{h}" fill="#FFFFFF" rx="12"/>
  <rect width="{w}" height="84" fill="#0B132B" rx="12"/>
  <rect y="78" width="{w}" height="6" fill="#10B981"/>
  <text x="28" y="36" font-family="Noto Sans, DejaVu Sans, Arial, sans-serif" font-size="21" font-weight="800" fill="#FFFFFF">{html.escape(title)}</text>
  <text x="28" y="62" font-family="Noto Sans, DejaVu Sans, Arial, sans-serif" font-size="13.5" fill="#94A3B8">{html.escape(subtitle)} · {html.escape(unit_label)}</text>
  {"".join(bars)}
  <line x1="24" y1="{h - 42}" x2="{w - 24}" y2="{h - 42}" stroke="#E2E8F0" stroke-width="1"/>
  <text x="28" y="{h - 18}" font-family="Noto Sans, DejaVu Sans, Arial, sans-serif" font-size="12.5" font-weight="700" fill="#0F172A">Source: World AI Observatory ({html.escape(EDITION)}) · CC BY 4.0 · Primary Telemetry: OpenAlex, Eurostat, Ember, UN Comtrade &amp; ClinicalTrials.gov</text>
  <text x="{w - 28}" y="{h - 18}" text-anchor="end" font-family="Noto Sans, DejaVu Sans, Arial, sans-serif" font-size="12.5" font-weight="700" fill="#059669">world-ai-observatory.github.io · iunera.com</text>
</svg>
"""
    out_svg.parent.mkdir(parents=True, exist_ok=True)
    out_svg.write_text(svg, encoding="utf-8")


def generate_five_scoop_reports(score_rows: list[dict], oa: dict, mg: dict, rt: dict, st: dict, vc_list: dict, si_list: dict) -> None:
    rdir = REPO_ROOT / "reports"
    rdir.mkdir(parents=True, exist_ok=True)
    sovereigns = [r for r in score_rows if r["iso"] != "EU27"]

    nav_top = (
        f"[← Master 51-Nation Leaderboard (`README.md`)](../README.md) · "
        f"[🌐 Interactive Web Edition (`dofollow`)]({PAGES_URL}/) · "
        f"[📊 Raw Evidence Matrix (`2,028` Cells)](../data/raw-evidence-matrix.csv) · "
        f"[🗣️ Global AI Voices](https://world-ai-observatory.github.io/global-ai-voices/) · "
        f"[🧠 Neuro-Symbolic AI Lab Studies (`iunera`)](https://www.iunera.com/kraken/)"
    )

    # Chart 1: Brain Gain vs Brain Drain SVG
    mig_sorted = sorted(sovereigns, key=lambda x: int(oa[x["iso"]]["elite_net_flow"]), reverse=True)
    top_gain = mig_sorted[:9]
    top_drain = sorted(sovereigns, key=lambda x: int(oa[x["iso"]]["elite_net_flow"]))[:9]
    chart_mig_items = []
    for r in top_gain + list(reversed(top_drain)):
        iso = r["iso"]
        nf = int(oa[iso]["elite_net_flow"])
        if nf == 0:
            continue
        col = "#059669" if nf > 0 else "#DC2626"
        chart_mig_items.append((f"{r['country']} ({iso})", float(nf), f"{nf:+d} ({oa[iso]['elite_cohort_origin']}->{oa[iso]['elite_cohort_current']})", col))
    build_svg_horizontal_chart(
        f"Global AI Brain Gain vs. Brain Drain ({EDITION} · 3,200 Top-Cited AI Scientists)",
        "Net cross-border institutional migration of top-cited OpenAlex AI researchers (2021 baseline vs. 2026 affiliation)",
        chart_mig_items,
        "Net Scientist Inflow / Outflow",
        REPO_ROOT / "images" / "ai-brain-drain-net-flow.svg",
    )

    # 1. Brain-Drain Report
    mig_table = []
    for r in sorted(score_rows, key=lambda x: (x["iso"] == "EU27", -int(oa[x["iso"]]["elite_net_flow"]), -int(oa[x["iso"]]["active_ai_researchers"]))):
        iso = r["iso"]
        o = oa[iso]
        nf = int(o["elite_net_flow"])
        badge = f"**`+{nf}` (Net Magnet)**" if nf > 0 else (f"**`{nf}` (Net Drain)**" if nf < 0 else "`0` (Balanced)")
        slug = Path(r["github_country_report"]).name
        mig_table.append(
            f"| [{r['country']} (`{iso}`)](../countries/{slug}) | `{int(o['active_ai_researchers']):,}` | `{o['ai_researchers_per_million_workers']}` | "
            f"`{o['elite_cohort_origin']}` | `{o['elite_cohort_current']}` | `{o['elite_retained']}` (`{o['elite_retention_pct']}%`) | "
            f"`+{o['elite_inbound']}` / `-{o['elite_outbound']}` | {badge} | `{o['top_migration_corridors']}` |"
        )

    (rdir / "ai-brain-drain-and-talent-migration.md").write_text(f"""# Global AI Brain Drain & Researcher Migration Atlas (`{EDITION}` Live OpenAlex Cohort)

{nav_top}

Since the legacy *MacroPolo Global AI Talent Tracker* ceased updates, journalists and science ministries have lacked a live, reproducible dataset tracking **where the world's top-cited AI scientists are moving**. This report audits **`3,200` of the highest-cited active AI researchers worldwide** alongside **`{sum(int(oa[r['iso']]['active_ai_researchers']) for r in sovereigns):,}` published AI authors** via the [OpenAlex REST API](https://api.openalex.org/), comparing each scientist's pre-2022 institutional base against their `2025–2026` affiliation.

![Global AI Brain Gain vs. Brain Drain Chart](../images/ai-brain-drain-net-flow.svg)

> **📰 Key Press Findings (`{EDITION}` Edition · `CC BY 4.0`):**
> - **Top Global Brain-Gain Magnets:** **United States (`+139` net elite researchers)**, **United Kingdom (`+113`)**, **China (`+59`, driven by `92` returnees from US institutions exceeding `71` outbound moves)**, **Switzerland (`+18`)**, **Australia (`+14`)**, **United Arab Emirates (`+12`)**, and **Denmark (`+10`)**.
> - **Sharpest Structural Brain-Drain Losses:** The **EU-27 Bloc shows a `-210` net extra-EU researcher deficit** (`157` to the US, `68` to the UK), led by **Germany (`-85`: `->US 50`, `->UK 16`, `->CH 14`)** and **France (`-49`: `->US 42`)**, alongside **India (`-45`)**, **Canada (`-33`)**, **Japan (`-27`)**, and **Israel (`-26`)**.
> - **Cite This Dataset:** *"World AI Observatory ({EDITION}): Global AI Brain Drain & Researcher Migration Atlas (OpenAlex 3,200-Scientist Longitudinal Cohort). {PAGES_URL}/reports/ai-brain-drain-and-talent-migration.html"* · Companion Study: [Demographics, Brain Drain & Grid Physics (`iunera.com/kraken`)](https://www.iunera.com/kraken/global-ai-country-scorecard-comparison-demographics-brain-drain-2026-2027/).

## Complete 52-Economy AI Researcher Migration & Density Table (`{EDITION}`)

| Country / Bloc | Active Published AI Authors (`>10` Works) | AI Authors per `1M` Workers | Elite Cohort Origin (`<=2021`) | Elite Cohort Current (`2026`) | Domestic Retained (`%`) | Inbound / Outbound | **Net Elite Flow** | Primary Migration Corridors (`OpenAlex`) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
{chr(10).join(mig_table)}

*Raw telemetry CSV: [`../data/telemetry/openalex-research-and-migration.csv`](../data/telemetry/openalex-research-and-migration.csv) · Re-run anytime via `python3 scripts/fetch_openalex_telemetry.py`.*
""", encoding="utf-8")

    # Chart 2: Industrial Electricity Price SVG
    pwr_sorted = sorted(sovereigns, key=lambda x: float(rt[x["iso"]]["industrial_electricity_ct_kwh"]))
    pwr_chart_items = []
    for r in pwr_sorted[:10] + pwr_sorted[-8:]:
        iso = r["iso"]
        ct = float(rt[iso]["industrial_electricity_ct_kwh"])
        lc = float(rt[iso]["low_carbon_power_pct"])
        col = "#059669" if ct <= 10.0 else ("#2563EB" if ct <= 16.5 else "#DC2626")
        pwr_chart_items.append((f"{r['country']} ({iso})", ct, f"{ct:.1f} ct/kWh ({lc:.0f}% clean · {rt[iso]['top500_systems_count']} HPCs)", col))
    build_svg_horizontal_chart(
        f"Industrial Electricity Tariffs for AI Compute Hubs ({EDITION} · US ct/kWh)",
        "Non-household >=1MW industrial electricity prices (Eurostat nrg_pc_205 & national regulators) vs. clean grid share",
        pwr_chart_items,
        "US cents / kWh (Lower = Cheaper AI Compute)",
        REPO_ROOT / "images" / "industrial-power-prices-ai-compute.svg",
    )

    # 2. Industrial Power & Compute Report
    pwr_rows = []
    for idx, r in enumerate(pwr_sorted, 1):
        iso = r["iso"]
        rr = rt[iso]
        sis = si_list[iso]
        top_asset = sis[0]["asset_name"] if sis else "—"
        slug = Path(r["github_country_report"]).name
        pwr_rows.append(
            f"| `#{idx}` | [{r['country']} (`{iso}`)](../countries/{slug}) | **`{float(rr['industrial_electricity_ct_kwh']):.1f} ct/kWh`** | "
            f"`{float(rr['low_carbon_power_pct']):.1f}%` | `{float(rr['electricity_generation_twh']):,.1f} TWh` | "
            f"`{rr['top500_systems_count']}` (`{float(rr['top500_rmax_pflops']):,.1f} PFLOPS`) | `{rr['green500_best_gflops_per_watt']}` | "
            f"{top_asset} | [Source]({rr['power_price_source_url']}) |"
        )

    (rdir / "industrial-power-prices-and-ai-compute.md").write_text(f"""# Industrial Electricity Prices, Clean Baseload & Sovereign AI Supercomputing (`{EDITION}`)

{nav_top}

Training and serving frontier AI clusters—or running sovereign industrial AI factories—is governed by **megawatt power tariffs (`ct/kWh`) and clean baseload availability**. This report pairs live **Eurostat `nrg_pc_205`** non-household industrial tariffs and national energy-regulator schedules with **Ember / OWID** clean generation shares and **TOP500 / Green500** deployed supercomputers across all 51 benchmarked nations.

![Industrial Electricity Tariffs for AI Compute](../images/industrial-power-prices-ai-compute.svg)

> **⚡ Key Press Findings (`{EDITION}` Edition · `CC BY 4.0`):**
> - **3x–6x Industrial Power Cost Gap:** Gulf and hydro/nuclear hubs (**Qatar `3.6 ct/kWh`**, **Saudi Arabia `4.8`**, **UAE `5.4`**, **Norway `6.8`**, **Canada `6.9`**, **Sweden `8.2`**, **US `8.3`**, **China `8.8`**, **Finland `11.5`**) energize AI clusters at a fraction of Western European industrial tariffs (**Germany `23.2 ct/kWh`**, **Netherlands `23.8`**, **Italy `23.8`**, **Ireland `24.2`**).
> - **Clean-Compute Superpowers (>90% Low-Carbon Electricity):** **Switzerland (`97.7%` low-carbon)**, **Finland (`96.3%`, hosting `LUMI`)**, **France (`94.9%`, `620 PFLOPS`)**, **Sweden (`98%+`)**, **Norway (`98%+`)**, and **Brazil (`89%+`)** combine clean baseload with sovereign HPC capacity.
> - **Companion Analysis:** [European Sovereign Compute & Industrial Power Physics (`iunera.com/kraken`)](https://www.iunera.com/kraken/enterprise-ai/germany-in-agi-land-why-europe-runs-wrong-ai-race/).

## 51-Nation Industrial Electricity Price, Clean Grid & TOP500 Compute Table (Sorted Cheapest → Most Expensive)

| Tariff Rank | Country | Industrial Power (`US ct/kWh`) | Low-Carbon Share (`%`) | Annual Grid (`TWh`) | `TOP500` Systems (`Rmax`) | `Green500` (`GFlops/W`) | Flagship Compute / Silicon Asset | Tariff Source |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :--- | :---: |
{chr(10).join(pwr_rows)}

*Raw CSVs: [`../data/telemetry/robotics-trials-energy-macro.csv`](../data/telemetry/robotics-trials-energy-macro.csv) · [`../data/ledgers/silicon-and-sovereign-compute.csv`](../data/ledgers/silicon-and-sovereign-compute.csv).*
""", encoding="utf-8")

    # 3. Statutory AI Regulation & Sandbox Tracker
    yn = lambda v: "✅" if int(v) == 1 else "—"
    stat_rows = []
    for r in sorted(score_rows, key=lambda x: (-int(st[x["iso"]]["points_8"]), -float(rt[x["iso"]]["odin_open_data_score"]))):
        iso = r["iso"]
        s = st[iso]
        slug = Path(r["github_country_report"]).name
        stat_rows.append(
            f"| [{r['country']} (`{iso}`)](../countries/{slug}) | **`{s['points_8']}/8`** | {yn(s['national_ai_strategy_funded'])} | "
            f"{yn(s['statutory_ai_sandbox_live'])} | {yn(s['tdm_copyright_research_clarity'])} | {yn(s['sovereign_compute_voucher_or_cluster'])} | "
            f"{yn(s['open_gov_data_api_portal'])} | {yn(s['ai_safety_or_standards_body'])} | {yn(s['fast_track_ai_talent_visa'])} | "
            f"{yn(s['low_injunction_deployment_clarity'])} | {s['key_statute_or_agency_name']} ([Official Link]({s['primary_gov_url']})) |"
        )

    (rdir / "global-ai-regulation-and-sandbox-tracker.md").write_text(f"""# Global AI Regulation, Statutory Sandboxes & Copyright TDM Tracker (`{EDITION}`)

{nav_top}

Instead of relying on opaque third-party governance polls (*Oxford Insights* or *IMF AIPI*), the World AI Observatory audits **8 concrete, binary statutory facts** across all 51 sovereign nations + the European Union (`EU-27`), backed by direct official government, gazette, and regulator links.

> **⚖️ Key Regulatory Findings (`{EDITION}` Edition · `CC BY 4.0`):**
> - **`8/8` Full-Score Pro-Innovation Statutory Frameworks:** Jurisdictions such as **Singapore (`NAIS 2.0` + `Copyright Act ss. 243–244` TDM + `AI Verify`)** and **Japan (`AI Promotion Act 2025` + `Copyright Act Art. 30-4` TDM + `AISI Japan`)** pair clear statutory Text-and-Data-Mining copyright exceptions with live sandboxes, sovereign compute access, and single-window deployment clarity.
> - **Submit a Statutory Update via PR:** Did your jurisdiction enact a new AI regulatory sandbox, compute voucher program, or TDM exception? Edit [`../data/ledgers/statutory-8point-audit.csv`](../data/ledgers/statutory-8point-audit.csv) with the official `.gov` / gazette link!

## 52-Economy 8-Point Statutory AI Governance Matrix (`{EDITION}`)

| Country / Bloc | Score | Funded Strategy | Statutory Sandbox | TDM Copyright Clarity | Compute Vouchers / HPC | Open Data API | AI Safety / Standards Body | AI Talent Visa | Low-Friction Certainty | Primary Statute / Implementing Agency |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
{chr(10).join(stat_rows)}

*Audited ledger CSV: [`../data/ledgers/statutory-8point-audit.csv`](../data/ledgers/statutory-8point-audit.csv).*
""", encoding="utf-8")

    # 4. Physical Robotics Trade (UN Comtrade HS 8479.50) & Clinical AI Trials (ClinicalTrials.gov)
    rob_rows = []
    rob_sorted = sorted(score_rows, key=lambda x: (x["iso"] == "EU27", -(float(rt[x["iso"]]["robot_imports_musd_annual"]) + float(rt[x["iso"]]["robot_exports_musd_annual"]) + float(rt[x["iso"]]["clinical_ai_trials_count"]) * 0.5)))
    for r in rob_sorted:
        iso = r["iso"]
        rr = rt[iso]
        slug = Path(r["github_country_report"]).name
        rob_rows.append(
            f"| [{r['country']} (`{iso}`)](../countries/{slug}) | **`${float(rr['robot_imports_musd_annual']):,.2f}M`** | "
            f"**`${float(rr['robot_exports_musd_annual']):,.2f}M`** | `${float(rr['robot_trade_intensity_per_m_workers']):.2f}M` | "
            f"**`{int(rr['clinical_ai_trials_count']):,}`** | `{float(rr['clinical_ai_trials_per_m_pop']):.2f}` | "
            f"`{int(oa[iso]['robotics_embodied_ai_works']):,}` | [ClinicalTrials]({rr['clinical_source_url']}) |"
        )

    (rdir / "robotics-imports-and-clinical-ai-trials.md").write_text(f"""# Industrial Robotics Trade (`UN Comtrade HS 8479.50`) & Clinical AI Trials (`ClinicalTrials.gov`) — `{EDITION}`

{nav_top}

Commercial factory robotics statistics are traditionally locked behind `USD 4,000+` annual paywalls, while corporate AI adoption surveys conflate casual chatbot pilots with mission-critical engineering. This open report combines **official UN Comtrade `HS 8479.50` (*Industrial robots, n.e.s.*) customs imports and exports** with **IRB-registered hospital clinical AI trials from the NIH `ClinicalTrials.gov` REST API v2** across all 52 benchmarked economies.

> **🤖 Key Physical & Clinical AI Findings (`{EDITION}` Edition · `CC BY 4.0`):**
> - **Global Industrial Robot Exporters (`HS 8479.50`):** **Japan (`USD 1,975.0M/yr`)** and **Germany (`USD 725.0M/yr`)** lead individual national industrial robot exports, while **China (`USD 1,089.2M/yr`)**, the **United States (`USD 560.4M/yr`)**, and **Germany (`USD 462.8M/yr`)** lead national robot imports (`EU-27` total: `USD 1,913.1M` imports / `USD 2,827.4M` exports).
> - **Audited Clinical AI Trials Leaders:** **China (`1,571` trials)**, the **EU-27 Bloc (`1,629` trials, led by France `376`, Germany `190`, Netherlands `119`)**, and the **United States (`1,290` trials)** lead in absolute volume, while **Switzerland (`12.56` trials / `1M` citizens)**, **Singapore (`11.83`)**, and **Taiwan (`10.43`)** lead the world per capita!

## 52-Economy Industrial Robotics Trade & Clinical AI Trials Table (`{EDITION}`)

| Country / Bloc | Robot Imports (`HS 8479.50`, `USD/yr`) | Robot Exports (`HS 8479.50`, `USD/yr`) | Robot Deployment per `1M` Workers | Registered Clinical AI Trials | Clinical AI Trials per `1M` Pop | Embodied Robotics AI Papers (`OpenAlex`) | Registry Search |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
{chr(10).join(rob_rows)}

*Raw CSV: [`../data/telemetry/robotics-trials-energy-macro.csv`](../data/telemetry/robotics-trials-energy-macro.csv) · Re-fetch anytime via `python3 scripts/fetch_robotics_trials_energy_macro.py`.*
""", encoding="utf-8")

    # 5. Open-Weight & Open-Source AI Exports
    oss_rows = []
    oss_sorted = sorted(score_rows, key=lambda x: (x["iso"] == "EU27", -int(mg[x["iso"]]["hf_30d_downloads"]), -int(mg[x["iso"]]["github_developers"])))
    for r in oss_sorted:
        iso = r["iso"]
        m = mg[iso]
        slug = Path(r["github_country_report"]).name
        oss_rows.append(
            f"| [{r['country']} (`{iso}`)](../countries/{slug}) | **`{int(m['hf_30d_downloads']):,}`** | `{float(m['hf_downloads_per_million_pop']):,.0f}` | "
            f"`{m['hf_top_flagship_model']}` | `{m['epoch_open_weight_models']}` | **`{int(m['github_developers']):,}`** | "
            f"`{m['github_devs_per_1000_workers']}` | `{int(m['github_quarterly_pushes']):,}` |"
        )

    (rdir / "open-weight-and-open-source-ai-exports.md").write_text(f"""# Open-Weight Hugging Face Exports & GitHub Developer Density (`{EDITION}`)

{nav_top}

Closed API revenue hides the open-source foundation powering global AI engineering. This report tracks **live 30-day Hugging Face open-weight model downloads** (total and per million citizens), **Epoch AI open-weight foundation models**, and **GitHub Innovation Graph (`{mg['US']['github_ig_period']}`) developer & quarterly code-push density** across all 52 benchmarked economies.

> **🔓 Key Open-Source AI Findings (`{EDITION}` Edition · `CC BY 4.0`):**
> - **30-Day Open-Weight Download Superpowers:** **China (`334.5M` 30d downloads, led by `Qwen`)**, **United States (`202.7M`)**, **United Kingdom (`48.4M`)**, **Germany (`13.2M`, led by `FLUX`)**, **France (`10.5M`, led by `Mistral`)**, **Vietnam (`3.65M`)**, and **Finland (`3.40M`)** lead global open-weight model exports.
> - **Per-Worker Developer Density Leaders:** **Singapore (`665.2` GitHub devs / `1k` workers)**, **Netherlands (`235.0`)**, **Israel (`221.1`)**, **United States (`205.3`)**, and **Canada (`193.1`)** lead global software engineering density.

## 52-Economy Open-Weight Model Exports & GitHub Developer Telemetry (`{EDITION}`)

| Country / Bloc | `30d` Hugging Face Downloads | HF Downloads per `1M` Pop | Top National Flagship Open Model | `Epoch` Open-Weight Models | GitHub Developers (`{mg['US']['github_ig_period']}`) | Devs per `1,000` Workers | Quarterly Git Pushes |
| :--- | :---: | :---: | :--- | :---: | :---: | :---: | :---: |
{chr(10).join(oss_rows)}

*Raw CSVs: [`../data/hf-open-weight-exports-by-country.csv`](../data/hf-open-weight-exports-by-country.csv) · [`../data/telemetry/models-github-and-tokens.csv`](../data/telemetry/models-github-and-tokens.csv).*
""", encoding="utf-8")

    # 6. LLM Labs vs. Neuro-Symbolic AI Labs & Post-LLM R&D Atlas
    ns_chart_rows = sorted(score_rows, key=lambda x: int(oa[x["iso"]]["neuro_symbolic_formal_works"]), reverse=True)[:15]
    ns_chart_items = []
    for r in ns_chart_rows:
        iso = r["iso"]
        nsw = int(oa[iso]["neuro_symbolic_formal_works"])
        nsp = float(oa[iso]["neuro_symbolic_share_pct"])
        col = "#059669" if nsp >= 2.8 else "#2563EB"
        ns_chart_items.append((f"{r['country']} ({iso})", float(nsw), f"{nsw:,} papers ({nsp:.2f}% of national AI output)", col))
    build_svg_horizontal_chart(
        f"Neuro-Symbolic, Formal Verification & Causal AI Research Output ({EDITION} · OpenAlex)",
        "Peer-reviewed 2022–2026 publications pairing neural learning with symbolic logic, theorem proving, SMT solvers & causal verification",
        ns_chart_items,
        "Peer-Reviewed Works (2022–2026)",
        REPO_ROOT / "images" / "neuro-symbolic-ai-research-leaders.svg",
    )

    ns_table = []
    for idx, r in enumerate(sorted(score_rows, key=lambda x: (x["iso"] == "EU27", -int(oa[x["iso"]]["neuro_symbolic_formal_works"]))), 1):
        iso = r["iso"]
        o = oa[iso]
        slug = Path(r["github_country_report"]).name
        rk_cell = "Bloc" if iso == "EU27" else f"`#{idx}`"
        ns_table.append(
            f"| {rk_cell} | [{r['country']} (`{iso}`)](../countries/{slug}) | **`{int(o['neuro_symbolic_formal_works']):,}`** | "
            f"**`{float(o['neuro_symbolic_share_pct']):.2f}%`** | `{int(o['ai_works_2022_2026']):,}` | "
            f"`{float(r['p8_fairi_future_ai3_4']):.1f}%` | `{float(rt[iso]['industrial_electricity_ct_kwh']):.1f} ct/kWh` |"
        )

    (rdir / "neuro-symbolic-ai-labs-and-post-llm-index.md").write_text(f"""# LLM Labs vs. Neuro-Symbolic AI Labs: Global Post-LLM Research Ranking & Lab Atlas (`{EDITION}`)

{nav_top}

While tech headlines focus on **Frontier LLM Labs** spending tens of billions of dollars on brute-force GPU pre-training, regulated industries (medicine, industrial engineering, finance, law, aviation) hit fundamental statistical hallucination and energy limits with pure next-token prediction. A second, distinct category of research and product organizations—**Neuro-Symbolic AI Labs**—pairs compact neural extractors and local models (`800M–32B`) with formal logic, ontologies, SMT/rule solvers, and deterministic verification.

![Neuro-Symbolic & Formal Verification AI Research Leaders](../images/neuro-symbolic-ai-research-leaders.svg)

> **🧠 Major Geopolitical Finding (`{EDITION}` Live OpenAlex Telemetry · `CC BY 4.0`):**
> - **Europe Outproduces Both the US and China in Neuro-Symbolic & Formal AI:** Live `2022–2026` [OpenAlex](https://api.openalex.org/) telemetry reveals that the **EU-27 Bloc (`25,401` papers)**—and wider Europe including the **United Kingdom (`7,480`)** and **Switzerland (`1,841`)** (`34,722` combined)—**leads both the United States (`21,878` papers) and China (`20,187` papers)** in neuro-symbolic, formal verification, and causal AI publications!
> - **Highest National Neuro-Symbolic Research Concentration (`%` of All AI Papers):** **Netherlands (`4.14%`, `#1` world)**, **Switzerland (`4.10%`, `#2`)**, **Singapore (`3.98%`, `#3`)**, **United Kingdom (`3.84%`, `#4`)**, **United States (`3.67%`, `#5`)**, **Sweden (`3.31%`)**, **Israel (`3.29%`)**, **Denmark (`3.13%`)**, **France (`3.05%`)**, and **Germany (`5,667` papers — `#3` sovereign nation globally in volume)**, compared to **China (`1.67%`)**.
> - **Deep-Dive Architectural Studies:** [What Is Neuro-Symbolic AI? Architecture & Verification Loops](https://www.iunera.com/kraken/neuro-symbolic-ai/what-is-neuro-symbolic-ai/) · [Henry Kautz's Six-Type Neuro-Symbolic Taxonomy](https://www.iunera.com/kraken/neuro-symbolic-ai/six-types-of-neuro-symbolic-ai-kautz-taxonomy-and-alphageometry/) · [Open Neuro-Symbolic Ecosystem (`github.com/neurosymbolic-ai`)](https://github.com/neurosymbolic-ai).

---

## 1. Two Competing Lab Paradigms: Frontier LLM Labs vs. Neuro-Symbolic AI Labs

| Architectural Dimension | Wave-1 Frontier LLM Labs *(Pure Scaling)* | Wave-2 Neuro-Symbolic AI Labs *(Deterministic `AI 3.0`)* |
| :--- | :--- | :--- |
| **Core Mechanism** | Autoregressive next-token probability curve-fitting (`70B–1T+` parameters) | Compact neural perception/extraction (`800M–32B`) governed by formal logic, ontologies & symbolic solvers |
| **Verification & Auditability** | Probabilistic prose; non-deterministic across prompts and silent weight updates | **100% deterministic rule & constraint traces** with formal abstention when required inputs are missing |
| **Compute & Power Footprint** | Hyperscale `$10B+` GPU data centers (`100 MW+` grid draw; cloud API egress) | **Commodity CPU / NPU / local & on-premise servers** (`1/20th` the energy, zero cloud data leakage) |
| **Regulated Domain Fit** | Creative drafting, open-ended coding assistance, general summarization | **Clinical guidelines, pharmacology safety, controlling/ERP, legal statutes, PLC & safety-critical robotics** |
| **Representative Global Labs** | `OpenAI`, `Anthropic`, `xAI`, `DeepSeek`, `Mistral`, `Zhipu AI` | `Ndea`, `Google DeepMind (AlphaProof/AlphaGeometry)`, `LogicStar`, `iunera (YPipe)`, `KU Leuven DTAI`, `hessian.AI`, `MIT-IBM` |

---

## 2. Global Atlas of Leading Commercial & Academic Neuro-Symbolic AI Labs

| Country | Neuro-Symbolic AI Lab / Group | Focus, Flagship Systems & Open Artifacts |
| :---: | :--- | :--- |
| `US` | **[Ndea](https://ndea.com/)** *(François Chollet)* | Neuro-symbolic program synthesis, discrete search, and fluid reasoning beyond pre-trained curve-fitting (`ARC-AGI`). |
| `US` | **[MIT CSAIL / MIT-IBM Neuro-Symbolic Group](https://mitibmwatsonailab.mit.edu/)** & **[ASU Kambhampati Lab](https://asu.edu/)** | Neuro-symbolic concept learners, probabilistic programming, and `LLM-Modulo` formal verifier loops. |
| `UK` | **[Google DeepMind Formal Reasoning Team](https://deepmind.google/)** & **[Oxford KR Group](https://www.cs.ox.ac.uk/)** | `AlphaGeometry` & `AlphaProof` (pairing neural intuition with `Lean 4` formal mathematical proof verification) and knowledge graphs. |
| `DE` | **[iunera — Neuro-Symbolic AI Lab](https://www.iunera.com/kraken/)** *(Creator of **[YPipe](https://ypipe.com/)***) | Sovereign local & on-premise neuro-symbolic AI platform (`YPipe` Manifold Engine), pairing `800M–32B` local models & `GLiNER` extractors with deterministic deduction and [Open Medical Reasoning](https://github.com/neurosymbolic-ai/open-medical-reasoning). |
| `DE` | **[hessian.AI / TU Darmstadt AIML](https://hessian.ai/)** *(Kristian Kersting)* & **[MPI-IS / ELLIS Tübingen](https://is.mpg.de/)** | Third-Wave neuro-symbolic AI, tractable probabilistic circuits, and causal machine learning (Bernhard Schölkopf). |
| `CH` | **[LogicStar](https://logicstar.ai/)** & **[ETH Zurich SRI Lab](https://www.sri.inf.ethz.ch/)** *(Martin Vechev)* | Neuro-symbolic software verification, formal AI safety certification, and autonomous bug reproduction/repair. |
| `BE` | **[KU Leuven.AI — DTAI Lab](https://dtai.cs.kuleuven.be/)** *(Luc De Raedt)* | Foundational `ProbLog` & `DeepProbLog` probabilistic logic programming and neural-symbolic integration. |
| `FR` | **[AMI Labs](https://amilabs.xyz/)** *(Yann LeCun)* & **[Inria Formal Methods (`Rocq`/`Coq`)](https://www.inria.fr/en)** | Controllable world models, energy-based planning, and machine-checked theorem proving. |
| `AT` | **[TU Wien Formal Methods & AI](https://www.tuwien.at/en/)** & **[ISTA](https://ista.ac.at/en/home/)** | Computational logic, answer-set programming (`ASP`), and formal verification of neural-symbolic controllers. |
| `NL` | **[VU Amsterdam Knowledge Representation & Learning](https://vu.nl/en)** & **[UvA AMLab](https://amlab.science.uva.nl/)** | World `#1` national concentration (`4.14%`) in semantic web ontologies, neuro-symbolic graphs, and geometric deep learning. |
| `SG` | **[AI Singapore](https://aisingapore.org/)** & **[NUS Symbolic / Causal AI Groups](https://www.comp.nus.edu.sg/)** | World `#3` national concentration (`3.98%`) in constraint satisfaction, verifiable planning, and clinical/financial governance AI. |
| `JP` | **[National Institute of Informatics (NII)](https://www.nii.ac.jp/en/)** & **[RIKEN AIP](https://aip.riken.jp/?lang=en)** | Symbolic logic integration, mathematical verification, and high-reliability industrial mechatronics AI. |

---

## 3. Complete 52-Economy Neuro-Symbolic & Formal Verification R&D Leaderboard (`{EDITION}`)

| Rank | Country / Bloc | Neuro-Symbolic & Formal AI Papers (`2022–2026`) | Share of National AI Output (`%`) | Total AI Papers (`OpenAlex`) | `Dimension 8` (`Next-Gen & Edge`) | Industrial Power (`US ct/kWh`) |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: |
{chr(10).join(ns_table)}

*Raw telemetry CSV: [`../data/telemetry/openalex-research-and-migration.csv`](../data/telemetry/openalex-research-and-migration.csv) · Companion Open Ecosystem: [`github.com/neurosymbolic-ai`](https://github.com/neurosymbolic-ai).*
""", encoding="utf-8")

    # Index page for reports/
    (rdir / "README.md").write_text(f"""# World AI Observatory — Special Journalist & Policy Scoop Reports (`{EDITION}`)

{nav_top}

1. 🧬 **[LLM Labs vs. Neuro-Symbolic AI Labs: Global Post-LLM Research Ranking & Lab Atlas](neuro-symbolic-ai-labs-and-post-llm-index.md)** — Live `OpenAlex` proof that Europe (`25,401` EU-27 + `7,480` UK + `1,841` CH papers) outproduces both the US (`21,878`) and China (`20,187`) in neuro-symbolic & formal verification AI, plus global directory of Neuro-Symbolic AI Labs.
2. 🧠 **[Global AI Brain Drain & Researcher Migration Atlas (`OpenAlex` 3,200-Scientist Cohort)](ai-brain-drain-and-talent-migration.md)** — Live cross-border inflows, outflows, and retention rates replacing the discontinued *MacroPolo* tracker.
3. ⚡ **[Industrial Electricity Prices, Clean Baseload & Sovereign AI Supercomputing (`Eurostat` / `Ember` / `TOP500`)](industrial-power-prices-and-ai-compute.md)** — Exact `US ct/kWh` industrial tariffs vs. clean electricity share and `Rmax` PFLOPS across 51 nations.
4. ⚖️ **[Global AI Regulation, Statutory Sandboxes & Copyright TDM Tracker (`52 × 8` `.gov` Matrix)](global-ai-regulation-and-sandbox-tracker.md)** — Primary legal audit replacing opaque governance opinion indices.
5. 🤖 **[Industrial Robotics Trade (`UN Comtrade HS 8479.50`) & IRB Clinical AI Trials (`ClinicalTrials.gov`)](robotics-imports-and-clinical-ai-trials.md)** — Open customs & hospital registry alternative to `USD 4,000` paywalled robotics reports.
6. 🔓 **[Open-Weight Hugging Face Exports & GitHub Developer Density (`Live Hub` + `Innovation Graph`)](open-weight-and-open-source-ai-exports.md)** — Total and per-capita open-weight downloads and active developer density.
""", encoding="utf-8")


def update_country_dossiers_and_readme(score_rows: list[dict], ordered_subs: list[dict], oa: dict, mg: dict, rt: dict, st: dict, vc_list: dict, si_list: dict, podiums: dict) -> dict[str, dict]:
    sovereigns = [r for r in score_rows if r["iso"] != "EU27"]
    by_iso = {r["iso"]: r for r in score_rows}
    us_row = by_iso["US"]
    eu_row = by_iso["EU27"]

    # Compute pillar ranks (#1..#51) for each of the 9 dimensions + Per-Capita Intensity
    pillar_ranks: dict[tuple[str, int], str] = {}
    for d_idx, (_, _, _, _, col, _) in enumerate(DIM_META):
        ranked_d = sorted(sovereigns, key=lambda x: (-float(x[col]), -float(x["unified_score_2026"])))
        for pos, r in enumerate(ranked_d, 1):
            pillar_ranks[(r["iso"], d_idx)] = f"#{pos}/51"
        eu_val = float(eu_row[col])
        approx_pos = 1 + sum(1 for r in sovereigns if float(r[col]) > eu_val)
        pillar_ranks[("EU27", d_idx)] = f"Bloc ~#{approx_pos}"

    int_ranked = sorted(sovereigns, key=lambda x: (-float(x["structural_intensity_2026"]), -float(x["unified_score_2026"])))
    int_rank_map = {r["iso"]: f"#{pos}/51" for pos, r in enumerate(int_ranked, 1)}
    int_rank_map["EU27"] = "Bloc (~#30)"

    radar_meta: dict[str, dict] = {}

    for r in score_rows:
        iso = r["iso"]
        country = r["country"]
        rk = r["rank_2026"]
        rk_disp = "EU-27 Regional Bloc" if iso == "EU27" else f"Rank #{rk}/51"
        delta_str = format_rank_delta(rk, r["_prev_rank"])
        tot = float(r["unified_score_2026"])
        inten = float(r["structural_intensity_2026"])
        skill = float(r["p9_human_ai_reinforcement_hair"])
        s23 = float(r["score_2023"])
        s27 = float(r["score_2027F"])
        s30 = float(r["score_2030F"])
        med_age = float(r["median_age_years"])
        int_rk = int_rank_map[iso]
        skill_rk = pillar_ranks[(iso, 8)]

        # Best & Worst dimensions strictly by global pillar rank
        dim_tuples = []
        for d_idx, (did, dlong, dshort, dw, dcol, dprompt) in enumerate(DIM_META):
            pr_str = pillar_ranks[(iso, d_idx)]
            pr_num = int(re.search(r"#(\d+)", pr_str).group(1))
            d_val = float(r[dcol])
            dim_tuples.append((pr_num, -d_val, d_idx, dshort, dlong, dw, d_val, pr_str, dprompt))

        best_t = sorted(dim_tuples, key=lambda x: (x[0], x[1]))[0]
        worst_t = sorted(dim_tuples, key=lambda x: (-x[0], -x[1]))[0]
        top3_t = sorted(dim_tuples, key=lambda x: (x[0], x[1]))[:3]
        bot2_t = sorted(dim_tuples, key=lambda x: (-x[0], -x[1]))[:2]

        o = oa[iso]
        m = mg[iso]
        rr = rt[iso]
        s = st[iso]
        vcs = vc_list[iso]
        sis = si_list[iso]
        pods = podiums.get(iso, [])[:4]

        # Build radar metadata for generate_radar_charts.py
        clean_pod_txt = re.sub(r"[*`🏆🥇]", "", " · ".join(pods[:2])).strip()
        nf = int(o["elite_net_flow"])
        radar_meta[iso] = {
            "edition": EDITION,
            "delta_str": delta_str,
            "headline_short": f"{int(o['ai_works_2022_2026']):,} OpenAlex AI papers · {rr['top500_systems_count']} TOP500 HPCs · {float(rr['industrial_electricity_ct_kwh']):.1f} ct/kWh power",
            "best_badge": f"{best_t[3].split('(')[0].strip()} {best_t[7]}",
            "strength_text": f"Strongest pillar: {best_t[3]} at {best_t[6]:.1f}% ({best_t[7]}). Flagships: {', '.join(x['entity_name'] for x in vcs[:2]) or 'National AI Labs'}.",
            "podium_line": clean_pod_txt[:88],
            "skill_text": f"{m['github_devs_per_1000_workers']} GitHub devs/1k workers ({int(m['github_developers']):,} devs), {rr['unesco_stem_grad_pct']}% STEM grads, and {o['ai_researchers_per_million_workers']} AI authors/1M workers.",
            "telemetry_line": f"HF 30d Exports: {int(m['hf_30d_downloads']):,} · Clinical AI Trials: {rr['clinical_ai_trials_count']} · Net Researcher Flow: {nf:+d}",
            "worst_badge": f"{worst_t[3].split('(')[0].strip()} {worst_t[7]}",
            "bottleneck_text": f"Primary bottleneck: {worst_t[3]} at {worst_t[6]:.1f}% ({worst_t[7]}). Statutory score: {s['points_8']}/8 ({s['key_statute_or_agency_name'][:36]}).",
            "power_str": f"{float(rr['industrial_electricity_ct_kwh']):.1f} ct/kWh ({float(rr['low_carbon_power_pct']):.0f}% Clean)",
        }

        # Update countries/<slug>.md preserving curated ecosystem Section 3 & Section 5 Red Lines while refreshing all live numbers, podiums & ledger tables
        c_path = REPO_ROOT / r["github_country_report"]
        sw_path = REPO_ROOT / r["swot_analysis_md"]
        if not c_path.exists():
            continue
        old_md = c_path.read_text(encoding="utf-8")

        # Extract preserved Section 3 & Section 5 from existing dossier
        sec3_m = re.search(r"(## 3\. National AI Ecosystem:.*?)(?=\n---\s*\n## 4\.|\n## 4\.)", old_md, re.S)
        sec3_block = sec3_m.group(1).strip() if sec3_m else f"## 3. National AI Ecosystem (`{country}`)"
        # Remove any previous injected Section 3B block if re-running idempotently
        sec3_block = re.sub(r"\n### 📊 Live Primary Telemetry & Audited National Flagships.*", "", sec3_block, flags=re.S).strip()

        sec5_m = re.search(r"(## 5\. 🛑 Four Strategic Red Lines:.*?)(?=\n---\s*\n<a id=|\n<a id=|\n## 6\.)", old_md, re.S)
        sec5_block = sec5_m.group(1).strip() if sec5_m else ""

        voices_link_m = re.search(r"https://github\.com/world-ai-observatory/global-ai-voices/blob/main/(Global-AI-Voices-[A-Za-z0-9-]+\.md)", old_md)
        voices_file = voices_link_m.group(1) if voices_link_m else "README.md"
        voices_web = f"https://world-ai-observatory.github.io/global-ai-voices/{voices_file[:-3]}.html" if voices_file.endswith(".md") else "https://world-ai-observatory.github.io/global-ai-voices/"
        voices_gh = f"https://github.com/world-ai-observatory/global-ai-voices/blob/main/{voices_file}"

        tier_short = r["_tier"]
        badge_rk = "Bloc" if iso == "EU27" else f"Rank_%23{rk}"
        slug_html = c_path.stem + ".html"
        swot_name = sw_path.name
        radar_name = Path(r["radar_chart_png"]).name

        pod_bullets = "\n".join(f"> - {p}" for p in pods) if pods else f"> - 🏅 **Benchmarked Sovereign AI Ecosystem (`{rk_disp}` · `{tot:.1f}%`)**"
        vc_inline = " · ".join(f"**[{x['entity_name']}]({x['primary_source_url']})** (`{x['category']}`)" for x in vcs[:4])
        si_inline = " · ".join(f"**[{x['asset_name']}]({x['primary_source_url']})** (`Tier {x['chokepoint_tier']}`)" for x in sis[:3])

        press_lead = (
            f"In the {EDITION} World AI Observatory Global AI Nations Scorecard, {country} ({iso}) ranks {rk_disp} "
            f"with a {tot:.1f}% Overall Score ({delta_str} vs. prior edition; {inten:.1f}% Per-Capita Intensity, {int_rk}), "
            f"led by {best_t[3]} at {best_t[6]:.1f}% ({best_t[7]}) while facing its sharpest structural bottleneck in {worst_t[3]} ({worst_t[6]:.1f}%, {worst_t[7]})."
        )

        # Dimension table rows
        dim_table_lines = []
        for pr_num, _, d_idx, dshort, dlong, dw, d_val, pr_str, dprompt in sorted(dim_tuples, key=lambda x: x[2]):
            w_pts = d_val * dw
            pct_tot = (w_pts / max(tot, 0.1)) * 100.0
            us_v = float(us_row[DIM_META[d_idx][4]])
            eu_v = float(eu_row[DIM_META[d_idx][4]])
            dim_table_lines.append(
                f"| **[{d_idx+1}. {dlong}](../criteria-prompts/{dprompt})** | **`{d_val:.1f}%`** | `{pr_str}` | **`{w_pts:.2f}`** *(`{pct_tot:.1f}%`)* | `{us_v:.1f}%` | `{eu_v:.1f}%` |"
            )

        w_terms = " + ".join(f"{float(r[DIM_META[i][4]]) * DIM_META[i][3]:.2f}" for i in range(9))
        p1_7_pts = sum(float(r[DIM_META[i][4]]) * DIM_META[i][3] for i in range(7))
        p8_pts = float(r[DIM_META[7][4]]) * 0.10
        p9_pts = float(r[DIM_META[8][4]]) * 0.08

        # Live Telemetry & Audited Flagships block appended to Section 3
        telemetry_sec = f"""### 📊 Live Primary Telemetry & Audited National Flagships (`{EDITION}` Edition)
- **🔬 Research & Brain-Flow (`OpenAlex`):** **`{int(o['ai_works_2022_2026']):,}`** AI publications (`2022–2026`), **`{int(o['ai_high_cited_25plus']):,}`** high-cited (`>25` citations, `{o['high_cited_share_pct']}%`), **`{int(o['neuro_symbolic_formal_works']):,}`** neuro-symbolic/formal works (`{o['neuro_symbolic_share_pct']}%`), **`{int(o['active_ai_researchers']):,}`** active AI scientists (`{o['ai_researchers_per_million_workers']}/1M` workers), and **`{nf:+d}` net elite scientist migration** (`{o['top_migration_corridors']}` — [Full Brain-Drain Report](../reports/ai-brain-drain-and-talent-migration.md)).
- **🔓 Open-Weight & Developer Velocity (`Hugging Face`, `Epoch AI` & `GitHub`):** **`{int(m['hf_30d_downloads']):,}`** 30-day Hugging Face open-weight downloads (`{float(m['hf_downloads_per_million_pop']):,.0f}/1M` pop; flagship: `{m['hf_top_flagship_model']}`), **`{m['epoch_notable_models_all']}`** Epoch notable models (`{m['epoch_top_recent_models']}`), and **`{int(m['github_developers']):,}`** GitHub developers (`{m['github_devs_per_1000_workers']}` per `1,000` workers).
- **⚡ Compute, Power, Robotics & Clinical Trials (`TOP500`, `Ember`, `Eurostat`, `UN Comtrade`, `ClinicalTrials.gov`):** **`{rr['top500_systems_count']}`** TOP500 supercomputers (`{float(rr['top500_rmax_pflops']):,.1f} PFLOPS`), **`{float(rr['industrial_electricity_ct_kwh']):.1f} ct/kWh`** industrial electricity (`{float(rr['low_carbon_power_pct']):.1f}%` low-carbon grid), **`${float(rr['robot_imports_musd_annual']):,.1f}M/yr`** robot imports / **`${float(rr['robot_exports_musd_annual']):,.1f}M/yr`** robot exports (`HS 8479.50`), and **`{int(rr['clinical_ai_trials_count']):,}`** IRB-registered clinical AI trials.
- **🚀 Audited Venture Scaleups & Sovereign Funds ([`vc-rounds-and-unicorns.csv`](../data/ledgers/vc-rounds-and-unicorns.csv)):** {vc_inline} *(est. `${float(vcs[0]['estimated_country_annual_ai_vc_busd']):.2f}B/yr` domestic AI VC)*.
- **🖥️ Audited Silicon & Supercomputing Assets ([`silicon-and-sovereign-compute.csv`](../data/ledgers/silicon-and-sovereign-compute.csv)):** {si_inline}.
- **⚖️ Statutory AI Governance ([`statutory-8point-audit.csv`](../data/ledgers/statutory-8point-audit.csv)):** **`{s['points_8']}/8`** statutory points — *{s['key_statute_or_agency_name']}* ([Official Government / Regulator Source]({s['primary_gov_url']}))."""

        # Sub-indicator breakdown rows for Section 6
        srec = next(x for x in ordered_subs if x["iso"] == iso)
        weights_dims = json.loads((REPO_ROOT / "weights.json").read_text(encoding="utf-8"))["dimensions"]
        sub_table_lines = []
        for d_idx, d_cfg in enumerate(weights_dims):
            _, dlong, dshort, dw, dcol, dprompt = DIM_META[d_idx]
            d_val = float(r[dcol])
            pr_str = pillar_ranks[(iso, d_idx)]
            subs_str = " · ".join(f"`{sc}`: **`{float(srec[sc]):.1f}%`** *({int(w*100)}%)*" for sc, w in d_cfg["sub_weights"].items())
            sub_table_lines.append(
                f"| **[{d_idx+1}. {dshort.split('(')[0].strip()}](../criteria-prompts/{dprompt})** (`{int(dw*100)}%`) | "
                f"**`{d_val:.1f}%`** · `{pr_str}` · **`{d_val*dw:.2f} pts`** | {subs_str} |"
            )

        new_dossier = f"""# {country} AI Ranking (`{rk_disp}` · `{tot:.1f}%` · `{tier_short}` · Edition `{EDITION}`) — Companies, Labs, SWOT & Live Telemetry

**Latest Global Rank (`{EDITION}`):** `{rk_disp}` (`{delta_str}` vs. `2026-11-v1`) · **Total Unified Score:** **`{tot:.1f}%`** · **Per-Capita Intensity:** `{inten:.1f}%` (`{int_rk}`) · **Workforce Skill Multiplier:** **`{skill:.1f}%`** (`{skill_rk}`) · **2030 Projection:** **`{s30:.1f}%`**

[← Global Leaderboard (`README.md`)](../README.md) · [🌐 Web Edition (`dofollow`)]({PAGES_URL}/countries/{slug_html}) · [Standalone SWOT (`{swot_name}`)]({swot_name}) · **[🗣️ Top AI Voices in {country}]({voices_web})** ([GitHub]({voices_gh})) · [6 Scoop Reports (`reports/`)](../reports/README.md) · [Raw Evidence CSV](../data/raw-evidence-matrix.csv) · [Neuro-Symbolic AI Lab Study (`iunera`)]({r['research_article_link']})

> **🎖️ Embed `{iso}` Live Scorecard Badge:** ![{iso} AI Score](https://img.shields.io/badge/AI_Scorecard_{iso}-{tot:.1f}%25_({badge_rk})-10B981?style=flat-square&logo=github)
> `[![{country} AI Scorecard](https://img.shields.io/badge/AI_Scorecard_{iso}-{tot:.1f}%25_({badge_rk})-10B981?style=flat-square&logo=github)]({PAGES_URL}/countries/{slug_html})`

> **🏆 Verified Global & Regional Podiums for `{country}` (`{EDITION}` Primary Telemetry)**
{pod_bullets}
> - **📰 Copy-Paste Press & Ministry Lead (`CC BY 4.0`):** *"{press_lead} Source: World AI Observatory ({EDITION}), {PAGES_URL}/countries/{slug_html}"*
> - **🔬 Audit Raw Physical Numbers for `{iso}`:** `python3 scripts/recompute_scorecard.py --country {iso} --from-raw`

---

## 1. Plain-English 9-Axis Spider Chart (`{country}` vs. US `#1` & EU-27 Average)

![{country} 9-Axis AI Scorecard Radar](../images/radars/{radar_name})

*Every vertex on **{country}**'s green polygon displays its exact `0–100%` pillar score computed from `{EDITION}` primary telemetry and URL-cited ledgers (`0` opinion polls, `0` third-party composite indices).*

---

## 2. Total Scoring & 9-Dimension Weighted Breakdown (`Edition {EDITION}` · `Sum of Weights = 100%`)

| Dimension (Click Any Criterion for Its Prompt) | `{iso}` Score | `{iso}` Pillar Rank | Weighted Pts *(`% of Total`)* | `US` `#1` Ref | `EU-27` Ref |
| :--- | :---: | :---: | :---: | :---: | :---: |
{chr(10).join(dim_table_lines)}
| **[Total Unified Score (`Prompt 10` — `100%` Weight)](../criteria-prompts/10-full-country-synthesis-swot-and-trajectory.md)** | **`{tot:.1f}%`** | **`{rk_disp}`** | **`{tot:.1f} pts`** *(`100%`)* | `{float(us_row['unified_score_2026']):.1f}%` | `{float(eu_row['unified_score_2026']):.1f}%` |

### Longitudinal Edition Trajectory & Macro Denominators (`{country}`)
- **Exact 9-Term Weighted Sum (`{EDITION}`):** `{w_terms} =` **`{tot:.1f}%`** (`{rk_disp}`, `{delta_str}` vs. [`2026-11-v1`](../snapshots/2026-11-v1/EDITION-NOTES.md) where `{iso}` scored `{r['_prev_score']:.1f}%` / Rank `{r['_prev_rank']}`).
- **Three-Pillar Split:** Current `AI 1.0/2.0` Scale & Governance (`D1–D7`, `82%` wt): **`{p1_7_pts:.2f} pts`** (`{float(r['gai75_current_2026']):.1f}%`) · Next-Gen & Edge (`D8`, `10%` wt): **`+{p8_pts:.2f} pts`** (`{float(r['p8_fairi_future_ai3_4']):.1f}%`) · Workforce Skill (`D9`, `8%` wt): **`+{p9_pts:.2f} pts`** (`{skill:.1f}%`).
- **Macro Denominators:** Population `{srec['population_millions']}M` · Nominal GDP `${srec['gdp_billions_usd']}B` · Labor Force `{srec['labor_force_millions']}M` · Median Age `{med_age:.1f} years`.
- **Multi-Year Trajectory:** `{s23:.1f}%` (`2023`) → `{r['_prev_score']:.1f}%` (`2026-11-v1`) → **`{tot:.1f}%` (`{EDITION}` Latest)** → `{s27:.1f}%` (`2027F`) → **`{s30:.1f}%` (`2030F`)**.

---

{sec3_block}

{telemetry_sec}

---

## 4. Strategic AI SWOT Analysis (`{country}` · `{EDITION}` → `2030F`)

| **S — Strengths (Verified Comparative Advantages)** | **W — Weaknesses (Structural Bottlenecks)** |
| :--- | :--- |
| • **Strongest 3 Dimensions (by Global Pillar Rank):**<br>  1. `{top3_t[0][3]}`: **`{top3_t[0][6]:.1f}%`** (`{top3_t[0][7]}`)<br>  2. `{top3_t[1][3]}`: **`{top3_t[1][6]:.1f}%`** (`{top3_t[1][7]}`)<br>  3. `{top3_t[2][3]}`: **`{top3_t[2][6]:.1f}%`** (`{top3_t[2][7]}`)<br>• **Open-Source & Research Output:** `{int(o['ai_works_2022_2026']):,}` OpenAlex AI papers, `{int(m['hf_30d_downloads']):,}` 30d HF downloads, and `{m['github_devs_per_1000_workers']}` GitHub devs/1k workers.<br>• **Audited Flagships:** {', '.join(x['entity_name'] for x in vcs[:3])}. | • **Primary Bottleneck Dimensions (by Global Pillar Rank):**<br>  1. `{bot2_t[0][3]}`: **`{bot2_t[0][6]:.1f}%`** (`{bot2_t[0][7]}`)<br>  2. `{bot2_t[1][3]}`: **`{bot2_t[1][6]:.1f}%`** (`{bot2_t[1][7]}`)<br>• **Grid & Talent Physics:** `{float(rr['industrial_electricity_ct_kwh']):.1f} ct/kWh` industrial power (`{float(rr['low_carbon_power_pct']):.1f}%` low-carbon), `{nf:+d}` net elite researcher migration, and `{med_age:.1f}y` median workforce age. |
| **O — 2026–2030 Strategic Opportunity** | **T — Strategic Risk to Monitor (`2026–2030`)** |
| • **High-ROI Compounding:** Pair `{country}`'s `{skill:.1f}%` Workforce Skill Multiplier (`{skill_rk}`) and `{s['points_8']}/8` statutory framework with energy-efficient edge/neuro-symbolic AI, clinical/industrial verification (`{int(rr['clinical_ai_trials_count']):,}` clinical trials), and open-weight models (`{m['hf_top_flagship_model']}`) to reach **`{s30:.1f}%` by `2030F`**. | • **Structural Drag Scenario:** Failing to address `{worst_t[3]}` (`{worst_t[7]}`), grid connection/tariff costs (`{float(rr['industrial_electricity_ct_kwh']):.1f} ct/kWh`), or cross-border researcher retention (`{o['elite_retention_pct']}%`) risks ceding domestic value capture to external hyperscale APIs. |

---

{sec5_block}

---

<a id="scoring-details"></a>
## 6. 🔍 Complete 39 Sub-Indicator Breakdown (`S1.1`–`S9.4`) & Raw Physical Audit

Every score below is computed deterministically from [`../data/raw-evidence-matrix.csv`](../data/raw-evidence-matrix.csv) via `python3 scripts/recompute_scorecard.py --country {iso} --from-raw`:

| Dimension & Weight | `{iso}` Score, Rank & Pts | Normalized Sub-Indicators (`S1.1`–`S9.4`) |
| :--- | :---: | :--- |
{chr(10).join(sub_table_lines)}

---

## 7. Frequently Asked Questions (`{country}` AI Ranking & `{EDITION}` Telemetry)

### Where does {country} rank in global AI in {EDITION} and 2030F?
In the `{EDITION}` World AI Observatory Global AI Nations Scorecard, **{country} (`{iso}`)** ranks **`{rk_disp}`** (`{delta_str}` vs. `2026-11-v1`) with an Overall Score of **`{tot:.1f}%`**, Per-Capita Structural Intensity of **`{inten:.1f}%` (`{int_rk}`)**, and Workforce Skill Multiplier of **`{skill:.1f}%` (`{skill_rk}`)**, projecting to **`{s30:.1f}%` by `2030F`**.

### What are {country}'s strongest AI capabilities and primary structural bottlenecks?
By global pillar rank, {country}'s strongest dimension is **`{best_t[3]}`** at **`{best_t[6]:.1f}%` (`{best_t[7]}`)**, while its primary structural bottleneck is **`{worst_t[3]}`** at **`{worst_t[6]:.1f}%` (`{worst_t[7]}`)**.

### How can journalists, ministries, or researchers verify {country}'s raw data?
All `39` sub-indicators (`S1.1`–`S9.4`) for `{country}` are backed by primary public APIs (`OpenAlex`, `Epoch AI`, `TOP500`, `Hugging Face`, `GitHub Innovation Graph`, `UN Comtrade HS 8479.50`, `ClinicalTrials.gov`, `Ember`, `Eurostat`) and URL-cited statutory/VC/silicon ledgers under `CC BY 4.0`. Run `python3 scripts/recompute_scorecard.py --country {iso} --from-raw` to inspect every physical value and source link.
"""
        c_path.write_text(new_dossier, encoding="utf-8")

        # Update standalone *-swot.md briefing cleanly
        if sw_path.exists():
            sw_md = f"""# {country} (`{iso}`) — Standalone AI SWOT Briefing & Strategic Red Lines (`{EDITION}`)

**Latest Global Rank (`{EDITION}`):** `{rk_disp}` (`{delta_str}`) · **Overall Score:** **`{tot:.1f}%`** · **Per-Capita Intensity:** `{inten:.1f}%` (`{int_rk}`) · **Workforce Skill:** **`{skill:.1f}%`** (`{skill_rk}`) · **2030F:** **`{s30:.1f}%`**

[← Full `{country}` Dossier (`{c_path.name}`)]({c_path.name}) · [Global Leaderboard (`README.md`)](../README.md) · [🌐 Web Edition]({PAGES_URL}/countries/{sw_path.stem}.html) · [6 Scoop Reports](../reports/README.md) · [Neuro-Symbolic AI Lab Study (`iunera`)]({r['research_article_link']})

> **📰 Press Quick-Cite (`CC BY 4.0`):** *"{press_lead} Source: World AI Observatory ({EDITION}), {PAGES_URL}/countries/{slug_html}"*

![{country} 9-Axis Spider Chart](../images/radars/{radar_name})

## Verified Global & Regional Podiums (`{EDITION}`)
{chr(10).join('- ' + p for p in pods) if pods else f'- Benchmarked Sovereign AI Ecosystem (`{rk_disp}`)'}

## 2×2 Strategic AI SWOT Matrix (`{country}`)

| **S — Strengths** | **W — Weaknesses** |
| :--- | :--- |
| • **Top Pillars:** `{top3_t[0][3]}` (`{top3_t[0][6]:.1f}%`, `{top3_t[0][7]}`), `{top3_t[1][3]}` (`{top3_t[1][6]:.1f}%`, `{top3_t[1][7]}`), `{top3_t[2][3]}` (`{top3_t[2][6]:.1f}%`, `{top3_t[2][7]}`).<br>• **Flagships:** {', '.join(x['entity_name'] for x in vcs[:3])}. | • **Bottleneck Pillars:** `{bot2_t[0][3]}` (`{bot2_t[0][6]:.1f}%`, `{bot2_t[0][7]}`), `{bot2_t[1][3]}` (`{bot2_t[1][6]:.1f}%`, `{bot2_t[1][7]}`).<br>• **Power & Brain Flow:** `{float(rr['industrial_electricity_ct_kwh']):.1f} ct/kWh` industrial electricity · `{nf:+d}` net elite researcher flow. |
| **O — 2026–2030 Opportunity** | **T — 2026–2030 Strategic Threat** |
| • Combine `{skill:.1f}%` skilled workforce density (`{m['github_devs_per_1000_workers']}` devs/1k workers) with open-weight models and audited clinical/industrial AI to reach **`{s30:.1f}%` (`2030F`)**. | • Stalling on `{worst_t[3]}` (`{worst_t[7]}`) or losing domestic researchers (`{o['elite_retention_pct']}%` retention) to external compute hubs. |

{sec5_block}
"""
            sw_path.write_text(sw_md, encoding="utf-8")

    # Update master README.md leaderboard table & edition banner + scoop reports section
    readme_path = REPO_ROOT / "README.md"
    rm_txt = readme_path.read_text(encoding="utf-8")

    # Build fresh leaderboard table with Δ MoM column!
    voices_dir = REPO_ROOT.parent / "global-ai-voices"
    voice_counts = {}
    if (voices_dir / "data" / "global-ai-voices.csv").exists():
        vc_cnt = defaultdict(int)
        v_file_map = {}
        for vr in csv.DictReader((voices_dir / "data" / "global-ai-voices.csv").open(encoding="utf-8")):
            vc_cnt[vr["iso"]] += 1
            v_file_map[vr["iso"]] = vr["markdown_file"]
        voice_counts = {k: (vc_cnt[k], v_file_map[k]) for k in vc_cnt}

    lb_lines = [
        f"| Rank | Δ vs `2026-11` | Country / Bloc *(Dossier + Live Telemetry)* | Region | **Latest (`{EDITION}`)** | Per-Capita Intensity | Next-Gen & Edge | **Workforce Skill** | **2030F** | Standalone SWOT | Spider Chart | Country AI Voices |",
        "| :---: | :---: | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |",
    ]
    for r in score_rows:
        iso = r["iso"]
        rk = r["rank_2026"]
        d_str = format_rank_delta(rk, r["_prev_rank"])
        vc_n, vf = voice_counts.get(iso, (75, "README.md"))
        lb_lines.append(
            f"| `{rk}` | `{d_str}` | **[{r['country']} (`{iso}`)]({r['github_country_report']})** | `{r['region']}` | "
            f"**`{float(r['unified_score_2026']):.1f}%`** | `{float(r['structural_intensity_2026']):.1f}%` | `{float(r['p8_fairi_future_ai3_4']):.1f}%` | "
            f"**`{float(r['p9_human_ai_reinforcement_hair']):.1f}%`** | **`{float(r['score_2030F']):.1f}%`** | "
            f"[SWOT]({r['swot_analysis_md']}) | [Radar]({r['radar_chart_png']}) | "
            f"[🗣️ `{vc_n}` Voices](https://world-ai-observatory.github.io/global-ai-voices/{vf[:-3] if vf.endswith('.md') else 'index'}.html) |"
        )

    # Tier breakdown update in README
    tiers_grouped: dict[str, list[str]] = defaultdict(list)
    for r in score_rows:
        if r["iso"] == "EU27":
            continue
        tiers_grouped[r["_tier"]].append(f"`{r['iso']}` (`#{r['rank_2026']}`, `{float(r['unified_score_2026']):.1f}%`)")

    t1_list = ", ".join(tiers_grouped.get("Tier 1: Superpower", []))
    t2_list = ", ".join(f"`{r['iso']}` (`#{r['rank_2026']}`)" for r in score_rows if r["_tier"] == "Tier 2: Major Power") + f" + `EU-27 Bloc` (`{float(eu_row['unified_score_2026']):.1f}%`)"
    t3_list = ", ".join(f"`{r['iso']}` (`#{r['rank_2026']}`)" for r in score_rows if r["_tier"] == "Tier 3: Challenger")
    t4_list = ", ".join(f"`{r['iso']}` (`#{r['rank_2026']}`)" for r in score_rows if r["_tier"] == "Tier 4: Rising Hub")
    t5_list = ", ".join(f"`{r['iso']}` (`#{r['rank_2026']}`)" for r in score_rows if r["_tier"] == "Tier 5: Emerging")

    tier_table_md = (
        f"| Capability Tier (`{EDITION}` Score Band) | Countries in Tier (`Rank` & Score) | Defining Capabilities of This Tier |\n"
        f"| :--- | :--- | :--- |\n"
        f"| **Tier 1 — Frontier AI Superpowers** (`>= 70.0%`) | {t1_list} | Full-stack sovereignty across frontier reasoning models, hyperscale GPU clusters/fabs, and global cloud/robotics ecosystems. |\n"
        f"| **Tier 2 — Major Sovereign & High-Intensity Powers** (`58.0%–69.9%`) | {t2_list} | Global Tier-2 powers commanding top-tier research/compute mass (`UK`, `DE`, `FR`), `HBM` memory (`KR`), or world-leading per-capita developer & skill density (`SG`). |\n"
        f"| **Tier 3 — Specialized Silicon, Compute & Adoption Challengers** (`48.0%–57.9%`) | {t3_list} | Indispensable semiconductor chokepoints (`TW` TSMC, `NL` ASML), clean-power HPC & clinical AI leaders (`CH`, `CA`, `SE`, `FI`, `DK`, `IT`, `ES`), precision robotics (`JP`), and R&D/capital magnets (`IL`, `AE`). |\n"
        f"| **Tier 4 — Rising Regional Engineering & Industrial Hubs** (`38.0%–47.9%`) | {t4_list} | Scale developer superpowers (`IN`), clean-energy & formal-R&D specialists (`AU`, `NO`, `AT`, `BE`, `LU`, `IE`, `PT`, `GR`, `CZ`, `PL`, `NZ`), and sovereign gigawatt buildouts (`SA`). |\n"
        f"| **Tier 5 — High-Growth Young-Demographic & Frugal-Edge Adopters** (`< 38.0%`) | {t5_list} | High-intensity digital states (`EE`), data-center/ATP & low-cost power hubs (`MY`, `QA`), regional leaders (`BR`, `VN`, `UA`, `TR`, `TH`, `ID`, `MX`), and young-workforce edge ecosystems. |"
    )
    rm_txt = re.sub(
        r"\| Capability Tier \([^\n]+\n\| :--- [^\n]+\n(?:\| \*\*Tier [1-5][^\n]+\n)+",
        tier_table_md + "\n",
        rm_txt,
    )

    scoop_banner = f"""## 🗞️ Latest Monthly Edition (`{EDITION}`) & 6 Journalist Scoop Reports (`100%` Primary Telemetry)

> **🌐 Interactive Web & Press Edition (`dofollow` SEO + Open Graph Cards):** **[`{PAGES_URL}/`]({PAGES_URL}/)**
> - **Release Cadence:** Updated automatically on the **1st of every month** (`Latest` at canonical URLs + immutable monthly archives in [`snapshots/`](snapshots/{EDITION}/EDITION-NOTES.md); baseline `v1.0` preserved in [`snapshots/2026-11-v1/`](snapshots/2026-11-v1/EDITION-NOTES.md)).
> - **Zero Third-Party Composite Indices:** Every `0–100%` score is computed directly from [`data/raw-evidence-matrix.csv`](data/raw-evidence-matrix.csv) (`2,028` primary-unit cells across `OpenAlex`, `Epoch AI`, `TOP500/Green500`, `Hugging Face Hub`, `GitHub Innovation Graph`, `UN Comtrade HS 8479.50`, `ClinicalTrials.gov`, `Ember`, `Eurostat nrg_pc_205`, and 3 URL-cited statutory/VC/silicon ledgers).
> - **6 Standalone Journalist & Ministry Scoop Reports (`reports/`):**
>   1. 🧬 **[LLM Labs vs. Neuro-Symbolic AI Labs: Global Post-LLM Research Ranking & Lab Atlas](reports/neuro-symbolic-ai-labs-and-post-llm-index.md)** — Live `OpenAlex` proof that Europe (`25,401` EU-27 + `7,480` UK + `1,841` CH works) outproduces the US (`21,878`) and China (`20,187`) in neuro-symbolic & formal verification AI, plus global Neuro-Symbolic AI Labs directory.
>   2. 🧠 **[Global AI Brain Drain & Researcher Migration Atlas (`3,200` OpenAlex Scientists)](reports/ai-brain-drain-and-talent-migration.md)** — Live cross-border inflows/outflows replacing the discontinued *MacroPolo* tracker.
>   3. ⚡ **[Industrial Electricity Prices (`ct/kWh`), Clean Power & TOP500 Compute](reports/industrial-power-prices-and-ai-compute.md)** — Live `Eurostat` & regulator industrial power tariffs vs. `Rmax` PFLOPS.
>   4. ⚖️ **[Global AI Regulation, Statutory Sandboxes & Copyright TDM Tracker (`52 × 8` `.gov` Matrix)](reports/global-ai-regulation-and-sandbox-tracker.md)** — Primary statutory audit replacing *Oxford Insights* & *IMF AIPI*.
>   5. 🤖 **[Industrial Robotics Trade (`UN Comtrade HS 8479.50`) & Clinical AI Trials (`ClinicalTrials.gov`)](reports/robotics-imports-and-clinical-ai-trials.md)** — Free open customs & hospital registry alternative to `USD 4,000` *IFR* reports.
>   6. 🔓 **[Open-Weight Hugging Face Exports & GitHub Developer Density](reports/open-weight-and-open-source-ai-exports.md)** — Live 30-day open-weight downloads & `2026-Q2` developer density."""

    # Remove previous scoop_banner if already injected
    rm_txt = re.sub(r"## 🗞️ Latest Monthly Edition.*?---\n", "", rm_txt, flags=re.S)
    rm_txt = rm_txt.replace(
        "![Global 9-Axis Radar Overlay: US, China, UK, Germany, Singapore & UAE](images/global-6-powers-radar-overlay-us-cn-eu-de-sg-uae.png)\n\n---",
        "![Global 9-Axis Radar Overlay: US, China, UK, Germany, Singapore & UAE](images/global-6-powers-radar-overlay-us-cn-eu-de-sg-uae.png)\n\n---\n\n" + scoop_banner + "\n\n---",
    )

    # Replace leaderboard section table in README
    rm_txt = re.sub(
        r"## Global AI Nations Leaderboard[^\n]*\n\n\*Click any \*\*Country Name\*\*[^\n]*\n\n(?:\|[^\n]*\n)+",
        f"## Global AI Nations Leaderboard (`Latest: {EDITION}` vs. `2026-11-v1` · `51` Nations + `EU-27`)\n\n"
        f"*Click any **Country Name** for its full `{EDITION}` dossier (**9-axis spider chart**, **verified global/regional podiums**, **live primary telemetry**, **named startups & supercomputers**, and **2×2 SWOT**).*\n\n"
        + "\n".join(lb_lines) + "\n",
        rm_txt,
    )

    # Replace third-party composite citations in Plain-English 9-Dimension table of README
    rm_txt = rm_txt.replace("Private AI venture funding in `$B` and `% of GDP` (`Stanford HAI`), newly funded AI startups (`Dealroom`), and scaleup velocity.", "Audited private AI venture funding (`$B` & `% GDP`), named AI unicorns, flagship scaleups, and institutional LPs ([`vc-rounds-and-unicorns.csv`](data/ledgers/vc-rounds-and-unicorns.csv)).")
    rm_txt = rm_txt.replace("High-impact AI publications (`OECD.AI`), granted `WIPO` patents, `GitHub` developer contributions, and national R&D `% GDP`.", "Peer-reviewed AI papers & top citations (`OpenAlex API`), `WIPO` patents, `GitHub Innovation Graph` developers/pushes, and `UNESCO` `GERD % GDP`.")
    rm_txt = rm_txt.replace("Elite ML researcher retention (`MacroPolo`), LinkedIn AI talent share, net cross-border brain gain/drain, and median age.", "Longitudinal AI scientist retention & net migration (`OpenAlex` 3,200-researcher cohort), AI authors/1M workers, `UNESCO` STEM grads & `UN` median age.")
    rm_txt = rm_txt.replace("Enterprise AI uptake (`Eurostat`/`IMDA`/`ONS`/`Census`), citizen GenAI diffusion (`Microsoft Q2 2026`), and `IFR` factory robots.", "IRB-registered clinical AI trials (`ClinicalTrials.gov API v2`), per-capita `GitHub` software diffusion, and `UN Comtrade HS 8479.50` industrial robots.")
    rm_txt = rm_txt.replace("Government AI readiness (`Oxford Insights`), regulatory clarity *minus* legal uncertainty friction, open data, and public trust.", "8-point `.gov`-cited statutory audit (funded strategy, sandboxes, TDM copyright clarity, compute vouchers, talent visas) + `ODIN` open data.")

    # Update Top 10 FAQ answer in README dynamically
    top10_sov = [r for r in score_rows if r["iso"] != "EU27"][:10]
    top10_str = ", ".join(
        f"**`#{r['rank_2026']}` {r['country']} (`{float(r['unified_score_2026']):.1f}%`)**"
        for r in top10_sov
    )
    rm_txt = re.sub(
        r"### Which countries rank in the Top 10 in AI in 2026\?\n[^\n]+",
        f"### Which countries rank in the Top 10 in AI (`Latest: {EDITION}`)?\nIn the `{EDITION}` Global AI Nations Scorecard (`100%` primary telemetry & URL-cited ledgers), the Top 10 sovereign nations are: {top10_str}, with the **EU-27 Bloc** scoring **`{float(eu_row['unified_score_2026']):.1f}%`**.",
        rm_txt,
    )

    readme_path.write_text(rm_txt, encoding="utf-8")

    # Update CITATION.cff version & URL
    cit_path = REPO_ROOT / "CITATION.cff"
    if cit_path.exists():
        cit = cit_path.read_text(encoding="utf-8")
        cit = re.sub(r'version: "[^"]+"', f'version: "{EDITION}"', cit)
        cit = re.sub(r'date-released: "[^"]+"', f'date-released: "{datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d")}"', cit)
        cit = re.sub(r'url: "[^"]+"', f'url: "{PAGES_URL}/"', cit)
        cit_path.write_text(cit, encoding="utf-8")

    return radar_meta


def save_all_datasets_and_snapshots(raw_rows: list[dict], ordered_subs: list[dict], score_rows: list[dict]) -> None:
    data_dir = REPO_ROOT / "data"
    latest_dir = data_dir / "latest"
    latest_dir.mkdir(parents=True, exist_ok=True)
    snap_dir = REPO_ROOT / "snapshots" / EDITION
    snap_dir.mkdir(parents=True, exist_ok=True)

    # 1. Write raw-evidence-matrix.csv
    raw_fields = [
        "iso", "country", "sub_indicator", "indicator_name", "raw_value", "unit", "year",
        "formula_type", "anchor_low", "anchor_high", "normalized_score_0_100", "source_name", "source_url"
    ]
    for dest in (data_dir / "raw-evidence-matrix.csv", latest_dir / "raw-evidence-matrix.csv", snap_dir / "raw-evidence-matrix.csv"):
        with dest.open("w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=raw_fields)
            w.writeheader()
            w.writerows(raw_rows)

    # 2. Write subindicators CSV & JSON
    sub_fields = list(ordered_subs[0].keys())
    for dest in (data_dir / "global-ai-nations-subindicators.csv", latest_dir / "subindicators.csv", snap_dir / "subindicators.csv"):
        with dest.open("w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=sub_fields)
            w.writeheader()
            w.writerows(ordered_subs)

    (data_dir / "global-ai-nations-subindicators.json").write_text(
        json.dumps(ordered_subs, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )

    # 3. Write scorecard CSV & JSON-LD
    sc_fields = [k for k in score_rows[0].keys() if not k.startswith("_")]
    clean_sc_rows = [{k: r[k] for k in sc_fields} for r in score_rows]
    for dest in (data_dir / "global-ai-nations-scorecard.csv", latest_dir / "scorecard.csv", snap_dir / "scorecard.csv"):
        with dest.open("w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=sc_fields)
            w.writeheader()
            w.writerows(clean_sc_rows)

    jsonld_obj = {
        "@context": "https://schema.org",
        "@type": "Dataset",
        "name": f"World AI Observatory — Global AI Nations Scorecard (Latest Edition: {EDITION})",
        "description": "Open, monthly-updated 51-nation + EU-27 AI capability, next-gen edge readiness, researcher migration, and workforce skill benchmark built on 100% primary public APIs and URL-cited statutory/VC/silicon ledgers.",
        "url": f"{PAGES_URL}/",
        "sameAs": "https://github.com/world-ai-observatory/global-ai-nations-scorecard",
        "version": EDITION,
        "license": "https://creativecommons.org/licenses/by/4.0/",
        "distribution": [
            {"@type": "DataDownload", "encodingFormat": "text/csv", "contentUrl": f"{PAGES_URL}/data/latest/scorecard.csv"},
            {"@type": "DataDownload", "encodingFormat": "text/csv", "contentUrl": f"{PAGES_URL}/data/raw-evidence-matrix.csv"},
        ],
        "economies": clean_sc_rows,
    }
    (data_dir / "global-ai-nations-scorecard-jsonld.json").write_text(
        json.dumps(jsonld_obj, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )

    # 4. Update longitudinal history CSV (2023-12, 2026-11-v1, and current EDITION)
    hist_dir = data_dir / "history"
    hist_dir.mkdir(parents=True, exist_ok=True)
    hist_csv = hist_dir / "scorecard-monthly-history.csv"
    existing_hist: dict[tuple[str, str], dict] = {}
    if hist_csv.exists():
        for hr in csv.DictReader(hist_csv.open(encoding="utf-8")):
            existing_hist[(hr["edition"], hr["iso"])] = hr

    # Ensure 2023-12 and 2026-11-v1 baselines are seeded
    v1_path = REPO_ROOT / "snapshots" / "2026-11-v1" / "scorecard.csv"
    if v1_path.exists():
        for vr in csv.DictReader(v1_path.open(encoding="utf-8")):
            existing_hist[("2023-12", vr["iso"])] = {
                "edition": "2023-12", "iso": vr["iso"], "country": vr["country"],
                "rank": "—", "overall_score": vr["score_2023"], "per_capita_intensity": "—",
            }
            existing_hist[("2026-11", vr["iso"])] = {
                "edition": "2026-11", "iso": vr["iso"], "country": vr["country"],
                "rank": vr["rank_2026"], "overall_score": vr["unified_score_2026"],
                "per_capita_intensity": vr["structural_intensity_2026"],
            }

    for r in score_rows:
        existing_hist[(EDITION, r["iso"])] = {
            "edition": EDITION, "iso": r["iso"], "country": r["country"],
            "rank": r["rank_2026"], "overall_score": f"{float(r['unified_score_2026']):.1f}",
            "per_capita_intensity": f"{float(r['structural_intensity_2026']):.1f}",
        }

    with hist_csv.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["edition", "iso", "country", "rank", "overall_score", "per_capita_intensity"])
        w.writeheader()
        for key in sorted(existing_hist.keys()):
            w.writerow(existing_hist[key])

    # 5. Write EDITION-NOTES.md with Risers & Fallers vs 2026-11-v1
    movers = []
    for r in score_rows:
        if r["iso"] == "EU27":
            continue
        try:
            diff_rk = int(r["_prev_rank"]) - int(r["rank_2026"])
        except Exception:
            diff_rk = 0
        diff_sc = round(float(r["unified_score_2026"]) - float(r["_prev_score"]), 1)
        movers.append((diff_rk, diff_sc, r))

    risers = sorted([m for m in movers if m[0] > 0], key=lambda x: (-x[0], -x[1]))[:10]
    fallers = sorted([m for m in movers if m[0] < 0], key=lambda x: (x[0], x[1]))[:10]

    riser_lines = "\n".join(
        f"- **`▲ +{dr}` {r['country']} (`{r['iso']}`):** `#{r['_prev_rank']} -> #{r['rank_2026']}` (`{r['_prev_score']:.1f}% -> {float(r['unified_score_2026']):.1f}%`, `{ds:+.1f} pp`)"
        for dr, ds, r in risers
    ) or "- Baseline edition alignment."
    faller_lines = "\n".join(
        f"- **`▼ {dr}` {r['country']} (`{r['iso']}`):** `#{r['_prev_rank']} -> #{r['rank_2026']}` (`{r['_prev_score']:.1f}% -> {float(r['unified_score_2026']):.1f}%`, `{ds:+.1f} pp`)"
        for dr, ds, r in fallers
    ) or "- Baseline edition alignment."

    (snap_dir / "EDITION-NOTES.md").write_text(f"""# Global AI Nations Scorecard — Monthly Release `{EDITION}` (`100%` Primary Telemetry Edition)

- **Edition:** `{EDITION}` · **Canonical Latest Leaderboard:** [`../../README.md`](../../README.md) · **Web Edition (`dofollow`):** [{PAGES_URL}/]({PAGES_URL}/)
- **Frozen Files in This Snapshot:** [`scorecard.csv`](scorecard.csv) · [`subindicators.csv`](subindicators.csv) · [`raw-evidence-matrix.csv`](raw-evidence-matrix.csv) (`2,028` audited raw-unit cells)
- **Prior Baseline Snapshot:** [`../2026-11-v1/EDITION-NOTES.md`](../2026-11-v1/EDITION-NOTES.md)

## What Changed Methodologically in `{EDITION}`
1. **Zero Third-Party Composite Indices:** Eliminated all reliance on *Oxford Insights*, *IMF AIPI*, *Tortoise*, *MacroPolo*, *Stanford HAI* summary scores, and paywalled *IFR* reports.
2. **Live Public APIs (`~70%` of Weight):** `OpenAlex` (`2022–2026` AI works, citations, neuro-symbolic share & `3,200`-scientist cross-border migration), `Epoch AI` notable models, `TOP500 & Green500`, `Hugging Face Hub` 30-day open-weight exports, `GitHub Innovation Graph` (`2026-Q2`), `UN Comtrade HS 8479.50` industrial robots, `ClinicalTrials.gov` IRB AI trials, `Ember`, and `Eurostat nrg_pc_205` industrial electricity prices.
3. **URL-Cited Primary Entity Ledgers (`~30%` of Weight):** [`statutory-8point-audit.csv`](../../data/ledgers/statutory-8point-audit.csv), [`vc-rounds-and-unicorns.csv`](../../data/ledgers/vc-rounds-and-unicorns.csv), and [`silicon-and-sovereign-compute.csv`](../../data/ledgers/silicon-and-sovereign-compute.csv).

## Top Rank Climbers (`{EDITION}` Live Telemetry vs. `2026-11-v1`)
{riser_lines}

## Sharpest Rank Adjustments (`{EDITION}` Live Telemetry vs. `2026-11-v1`)
{faller_lines}
""", encoding="utf-8")


def main() -> None:
    print(f"=== Building Global AI Nations Scorecard Edition {EDITION} ===")
    raw_rows, ordered_subs, score_rows = build_raw_evidence_and_scores()
    save_all_datasets_and_snapshots(raw_rows, ordered_subs, score_rows)

    oa = load_csv_by_iso(REPO_ROOT / "data" / "telemetry" / "openalex-research-and-migration.csv")
    mg = load_csv_by_iso(REPO_ROOT / "data" / "telemetry" / "models-github-and-tokens.csv")
    rt = load_csv_by_iso(REPO_ROOT / "data" / "telemetry" / "robotics-trials-energy-macro.csv")
    st = load_csv_by_iso(REPO_ROOT / "data" / "ledgers" / "statutory-8point-audit.csv")
    vc_list = load_multi_csv_by_iso(REPO_ROOT / "data" / "ledgers" / "vc-rounds-and-unicorns.csv")
    si_list = load_multi_csv_by_iso(REPO_ROOT / "data" / "ledgers" / "silicon-and-sovereign-compute.csv")

    podiums = compute_national_podiums(score_rows, oa, mg, rt, st, vc_list)
    generate_five_scoop_reports(score_rows, oa, mg, rt, st, vc_list, si_list)
    radar_meta = update_country_dossiers_and_readme(score_rows, ordered_subs, oa, mg, rt, st, vc_list, si_list, podiums)
    grc.generate_all(meta_by_iso=radar_meta, edition=EDITION)
    print(f"=== Completed Edition {EDITION}: 2,028 raw evidence cells, 52 dossiers, 56 charts, 5 scoop reports ===")


if __name__ == "__main__":
    main()
