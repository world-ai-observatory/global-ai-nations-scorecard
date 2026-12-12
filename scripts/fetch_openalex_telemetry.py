#!/usr/bin/env python3
"""
Fetch 100% live primary research, neuro-symbolic/robotics R&D, and longitudinal
AI scientist migration (Brain Gain vs. Brain Drain) telemetry from OpenAlex REST API.
Replaces Scopus and the discontinued MacroPolo Global AI Talent Tracker.
"""
import csv
import json
import os
import time
import urllib.error
import urllib.parse
import urllib.request
from collections import Counter, defaultdict
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
SUB_CSV = REPO_ROOT / "data" / "global-ai-nations-subindicators.csv"
OUT_CSV = REPO_ROOT / "data" / "telemetry" / "openalex-research-and-migration.csv"

EU27_ISO2 = {
    "AT", "BE", "BG", "HR", "CY", "CZ", "DK", "EE", "FI", "FR", "DE", "GR", "HU",
    "IE", "IT", "LV", "LT", "LU", "MT", "NL", "PL", "PT", "RO", "SK", "SI", "ES", "SE"
}

API_KEY = os.environ.get("OPENALEX_API_KEY", "").strip()
HEADERS = {
    "User-Agent": "WorldAIObservatory/2.0 (https://github.com/world-ai-observatory/global-ai-nations-scorecard; mailto:research@iunera.com)",
    "Accept": "application/json",
}


def oa_get(path_and_query: str, retries: int = 4) -> dict:
    sep = "&" if "?" in path_and_query else "?"
    extra = f"{sep}mailto=research@iunera.com"
    if API_KEY:
        extra += f"&api_key={urllib.parse.quote(API_KEY)}"
    url = f"https://api.openalex.org{path_and_query}{extra}"
    for attempt in range(retries):
        try:
            req = urllib.request.Request(url, headers=HEADERS)
            with urllib.request.urlopen(req, timeout=30) as resp:
                return json.loads(resp.read().decode("utf-8"))
        except urllib.error.HTTPError as e:
            if e.code in (429, 500, 502, 503, 504) and attempt < retries - 1:
                wait = 2.5 * (attempt + 1)
                time.sleep(wait)
                continue
            raise
        except Exception:
            if attempt < retries - 1:
                time.sleep(2.0 * (attempt + 1))
                continue
            raise
    return {}


def parse_group_by_country(data: dict) -> dict[str, int]:
    counts: dict[str, int] = defaultdict(int)
    for item in data.get("group_by", []):
        key = str(item.get("key") or "").strip().upper()
        # OpenAlex key can be "US" or "https://openalex.org/countries/US"
        if "/" in key:
            key = key.rsplit("/", 1)[-1].upper()
        if len(key) == 2:
            iso = "UK" if key == "GB" else key
            counts[iso] += int(item.get("count") or 0)
    # Compute EU27 aggregate across all 27 member states
    eu_sum = 0
    for cc in EU27_ISO2:
        mapped = "UK" if cc == "GB" else cc
        eu_sum += counts.get(mapped, 0)
    counts["EU27"] = eu_sum
    return counts


def main() -> None:
    OUT_CSV.parent.mkdir(parents=True, exist_ok=True)
    base_rows = list(csv.DictReader(SUB_CSV.open(encoding="utf-8")))
    economies = [(r["iso"], r["country"], float(r["population_millions"]), float(r["labor_force_millions"])) for r in base_rows]

    print("1/6 Fetching OpenAlex total AI publications (2022-2026)...")
    total_ai = parse_group_by_country(
        oa_get("/works?filter=concepts.id:C154945302,publication_year:2022-2026&group_by=authorships.institutions.country_code")
    )

    print("2/6 Fetching OpenAlex high-impact AI publications (cited_by_count:>25, 2022-2026)...")
    high_cited = parse_group_by_country(
        oa_get("/works?filter=concepts.id:C154945302,publication_year:2022-2026,cited_by_count:>25&group_by=authorships.institutions.country_code")
    )

    print("3/6 Fetching OpenAlex top-cited breakthrough AI publications (cited_by_count:>100, 2022-2026)...")
    top_cited = parse_group_by_country(
        oa_get("/works?filter=concepts.id:C154945302,publication_year:2022-2026,cited_by_count:>100&group_by=authorships.institutions.country_code")
    )

    print("4/6 Fetching OpenAlex neuro-symbolic, formal verification & causal AI works (2022-2026)...")
    ns_q = urllib.parse.quote('"neuro-symbolic" OR "neurosymbolic" OR "formal verification" OR "theorem proving" OR "SMT solver" OR "causal inference" OR "spiking neural"')
    neuro_sym = parse_group_by_country(
        oa_get(f"/works?filter=concepts.id:C154945302,publication_year:2022-2026,default.search:{ns_q}&group_by=authorships.institutions.country_code")
    )

    print("5/6 Fetching OpenAlex embodied robotics & physical AI works (2022-2026)...")
    rob_q = urllib.parse.quote('"robotics" OR "embodied AI" OR "sim-to-real" OR "robotic manipulation" OR "humanoid robot"')
    robotics_ai = parse_group_by_country(
        oa_get(f"/works?filter=concepts.id:C154945302,publication_year:2022-2026,default.search:{rob_q}&group_by=authorships.institutions.country_code")
    )

    print("6/6 Fetching OpenAlex active AI scientist counts & 3,200-researcher longitudinal migration cohort...")
    active_authors = parse_group_by_country(
        oa_get("/authors?filter=x_concepts.id:C154945302,works_count:>10&group_by=last_known_institutions.country_code")
    )

    origin_cnt = Counter()
    current_cnt = Counter()
    retained_cnt = Counter()
    inbound_cnt = Counter()
    outbound_cnt = Counter()
    corridors: dict[str, Counter] = defaultdict(Counter)

    max_pages = 16  # 16 * 200 = 3,200 top-cited active AI researchers globally (offset pagination works without API key)
    for page_num in range(1, max_pages + 1):
        q = (
            f"/authors?filter=x_concepts.id:C154945302,works_count:>15"
            f"&sort=cited_by_count:desc&per-page=200&page={page_num}"
            f"&select=id,display_name,cited_by_count,works_count,last_known_institutions,affiliations"
        )
        page = oa_get(q)
        results = page.get("results", [])
        if not results:
            break
        for auth in results:
            last_insts = auth.get("last_known_institutions") or []
            affs = auth.get("affiliations") or []

            # Determine current country (2024-2026 or last_known_institutions)
            curr_cc = None
            for inst in last_insts:
                cc = (inst.get("country_code") or "").upper()
                if len(cc) == 2:
                    curr_cc = "UK" if cc == "GB" else cc
                    break
            if not curr_cc:
                best_yr = -1
                for af in affs:
                    cc = ((af.get("institution") or {}).get("country_code") or "").upper()
                    yrs = af.get("years") or []
                    if len(cc) == 2 and yrs and max(yrs) > best_yr:
                        best_yr = max(yrs)
                        curr_cc = "UK" if cc == "GB" else cc

            # Determine baseline/origin country (earliest affiliation <= 2021, else earliest overall)
            orig_cc = None
            earliest_yr = 9999
            for af in affs:
                cc = ((af.get("institution") or {}).get("country_code") or "").upper()
                yrs = [y for y in (af.get("years") or []) if isinstance(y, int)]
                if len(cc) == 2 and yrs:
                    min_y = min(yrs)
                    if min_y <= 2021 and min_y < earliest_yr:
                        earliest_yr = min_y
                        orig_cc = "UK" if cc == "GB" else cc
            if not orig_cc:
                for af in affs:
                    cc = ((af.get("institution") or {}).get("country_code") or "").upper()
                    yrs = [y for y in (af.get("years") or []) if isinstance(y, int)]
                    if len(cc) == 2 and yrs and min(yrs) < earliest_yr:
                        earliest_yr = min(yrs)
                        orig_cc = "UK" if cc == "GB" else cc
            if not orig_cc:
                orig_cc = curr_cc

            if not curr_cc or not orig_cc:
                continue

            origin_cnt[orig_cc] += 1
            current_cnt[curr_cc] += 1
            if orig_cc == curr_cc:
                retained_cnt[orig_cc] += 1
            else:
                outbound_cnt[orig_cc] += 1
                inbound_cnt[curr_cc] += 1
                corridors[orig_cc][f"->{curr_cc}"] += 1
                corridors[curr_cc][f"<-{orig_cc}"] += 1

            # EU27 bloc accounting (treating extra-EU moves as bloc inbound/outbound)
            orig_raw = "GB" if orig_cc == "UK" else orig_cc
            curr_raw = "GB" if curr_cc == "UK" else curr_cc
            orig_in_eu = orig_raw in EU27_ISO2
            curr_in_eu = curr_raw in EU27_ISO2
            if orig_in_eu:
                origin_cnt["EU27"] += 1
            if curr_in_eu:
                current_cnt["EU27"] += 1
            if orig_in_eu and curr_in_eu:
                retained_cnt["EU27"] += 1
            elif orig_in_eu and not curr_in_eu:
                outbound_cnt["EU27"] += 1
                corridors["EU27"][f"->{curr_cc}"] += 1
            elif not orig_in_eu and curr_in_eu:
                inbound_cnt["EU27"] += 1
                corridors["EU27"][f"<-{orig_cc}"] += 1

        time.sleep(0.25)

    pages_fetched = page_num

    fieldnames = [
        "iso", "country", "ai_works_2022_2026", "ai_high_cited_25plus", "ai_top_cited_100plus",
        "high_cited_share_pct", "neuro_symbolic_formal_works", "neuro_symbolic_share_pct",
        "robotics_embodied_ai_works", "active_ai_researchers", "ai_researchers_per_million_workers",
        "elite_cohort_origin", "elite_cohort_current", "elite_retained", "elite_inbound",
        "elite_outbound", "elite_net_flow", "elite_retention_pct", "elite_net_brain_gain_index",
        "top_migration_corridors", "source_url"
    ]

    with OUT_CSV.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames)
        w.writeheader()
        for iso, country, pop_m, lf_m in economies:
            works = total_ai.get(iso, 0)
            hc = high_cited.get(iso, 0)
            tc = top_cited.get(iso, 0)
            ns = neuro_sym.get(iso, 0)
            rb = robotics_ai.get(iso, 0)
            act = active_authors.get(iso, 0)

            hc_pct = round((hc / works * 100.0), 2) if works > 0 else 0.0
            ns_pct = round((ns / works * 100.0), 2) if works > 0 else 0.0
            res_per_m_lf = round(act / max(lf_m, 0.05), 1)

            orig = origin_cnt[iso]
            curr = current_cnt[iso]
            ret = retained_cnt[iso]
            inb = inbound_cnt[iso]
            outb = outbound_cnt[iso]
            net = inb - outb

            # Smoothed Bayesian retention & net brain gain index (Laplace prior of 4 researchers so small cohorts don't swing to 0%/100%)
            ret_pct = round(((ret + 2.8) / (orig + 4.0)) * 100.0, 1)
            # Net brain gain ratio: (current + 3) / (origin + 3), mapped so 1.0 = balanced, >1.0 = net magnet, <1.0 = net exporter
            brain_gain_ratio = round((curr + 3.0) / (orig + 3.0), 3)

            top_corr = "; ".join(f"{k} ({v})" for k, v in corridors[iso].most_common(3)) or "Balanced / domestic cohort"
            oa_cc = "GB" if iso == "UK" else ("AT|BE|DE|FR|IT|ES|NL|PL|SE|FI|DK" if iso == "EU27" else iso)
            src_url = f"https://api.openalex.org/works?filter=concepts.id:C154945302,publication_year:2022-2026,authorships.institutions.country_code:{oa_cc}"

            w.writerow({
                "iso": iso,
                "country": country,
                "ai_works_2022_2026": works,
                "ai_high_cited_25plus": hc,
                "ai_top_cited_100plus": tc,
                "high_cited_share_pct": hc_pct,
                "neuro_symbolic_formal_works": ns,
                "neuro_symbolic_share_pct": ns_pct,
                "robotics_embodied_ai_works": rb,
                "active_ai_researchers": act,
                "ai_researchers_per_million_workers": res_per_m_lf,
                "elite_cohort_origin": orig,
                "elite_cohort_current": curr,
                "elite_retained": ret,
                "elite_inbound": inb,
                "elite_outbound": outb,
                "elite_net_flow": net,
                "elite_retention_pct": ret_pct,
                "elite_net_brain_gain_index": brain_gain_ratio,
                "top_migration_corridors": top_corr,
                "source_url": src_url,
            })

    print(f"Wrote {OUT_CSV} ({len(economies)} economies, {pages_fetched * 200} elite researchers audited)")


if __name__ == "__main__":
    main()
