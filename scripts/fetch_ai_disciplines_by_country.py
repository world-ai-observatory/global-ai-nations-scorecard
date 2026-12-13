#!/usr/bin/env python3
"""
Fetches 100% live OpenAlex Computer Science (fields/17, 2022–2025) publication counts
grouped by country (authorships.institutions.country_code) across 9 canonical AI disciplines
using indexed OpenAlex Topic/Concept IDs (fast, unbiased, zero keyword-gaming), computes
0–100 log-normalized discipline scores and Revealed Comparative Advantage (RCA) specialization
indices for all 52 tracked nations + EU-27, and outputs:
  - data/telemetry/ai-disciplines-by-country.csv
  - data/telemetry/ai-disciplines-global-leaders.csv
"""
import csv
import json
import math
import os
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
SCORECARD_CSV = REPO_ROOT / "data" / "global-ai-nations-scorecard.csv"
OUT_COUNTRY_CSV = REPO_ROOT / "data" / "telemetry" / "ai-disciplines-by-country.csv"
OUT_LEADERS_CSV = REPO_ROOT / "data" / "telemetry" / "ai-disciplines-global-leaders.csv"
CACHE_JSON = REPO_ROOT / "data" / "telemetry" / ".openalex-disciplines-cache.json"

EU27_ISO2 = {
    "AT", "BE", "BG", "HR", "CY", "CZ", "DK", "EE", "FI", "FR", "DE", "GR", "HU",
    "IE", "IT", "LV", "LT", "LU", "MT", "NL", "PL", "PT", "RO", "SK", "SI", "ES", "SE",
}

API_KEY = os.environ.get("OPENALEX_API_KEY", "").strip()
HEADERS = {
    "User-Agent": "WorldAIObservatory-Disciplines/1.0 (https://github.com/world-ai-observatory/global-ai-nations-scorecard; mailto:research@iunera.com)",
    "Accept": "application/json",
}

# Indexed canonical OpenAlex Topic & Concept IDs across 15 distinct AI disciplines (fast, unbiased taxonomy queries)
DISCIPLINES = [
    ("llms", "Generative LLMs", "primary_topic.field.id:fields/17,keywords.id:keywords/large-language-models"),
    ("nlp", "Natural Language Processing", "primary_topic.field.id:fields/17,topics.id:T10181|T10028"),
    ("cv", "Computer Vision", "primary_topic.field.id:fields/17,concepts.id:C31972630"),
    ("robotics", "Robotics & Control", "primary_topic.field.id:fields/17,topics.id:T10462|T10653|T10571|T10191"),
    ("symbolic", "Symbolic & Formal Verification", "primary_topic.field.id:fields/17,topics.id:T10126"),
    ("ontologies", "Ontologies & Knowledge Graphs", "primary_topic.field.id:fields/17,concepts.id:C25810664|C2129575"),
    ("timeseries", "Time-Series & Forecasting", "primary_topic.field.id:fields/17,topics.id:T12205|T11918"),
    ("optimization", "Combinatorial Optimization", "primary_topic.field.id:fields/17,concepts.id:C126255220"),
    ("causal", "Causal Inference", "primary_topic.field.id:fields/17,topics.id:T10845|T11303"),
    ("rl", "Reinforcement Learning", "primary_topic.field.id:fields/17,concepts.id:C97541855"),
    ("gnn", "Graph Neural Networks", "primary_topic.field.id:fields/17,topics.id:T11273"),
    ("science_bio", "AI for Science & Biotech", "concepts.id:C154945302,topics.id:T10211|T10044"),
    ("medical_ai", "Medical & Clinical AI", "topics.id:T10052|T12422"),
    ("xai_security", "Explainable AI & Security", "primary_topic.field.id:fields/17,topics.id:T12026|T11689"),
    ("edge_neuro", "Edge & Neuromorphic AI", "concepts.id:C154945302,topics.id:T10502|T10273|T12611"),
]


def oa_group_by_country(filter_expr: str) -> tuple[dict[str, int], int]:
    params = {
        "filter": f"{filter_expr},publication_year:2022-2025",
        "group_by": "authorships.institutions.country_code",
        "mailto": "research@iunera.com",
    }
    if API_KEY:
        params["api_key"] = API_KEY
    url = "https://api.openalex.org/works?" + urllib.parse.urlencode(params)
    for attempt in range(5):
        try:
            req = urllib.request.Request(url, headers=HEADERS)
            with urllib.request.urlopen(req, timeout=30) as resp:
                data = json.loads(resp.read().decode("utf-8"))
            counts: dict[str, int] = {}
            for g in data.get("group_by", []):
                k = str(g.get("key", "")).split("/")[-1].upper()
                if len(k) == 2:
                    counts[k] = int(g["count"])
            total = int(data.get("meta", {}).get("count", sum(counts.values())))
            return counts, total
        except urllib.error.HTTPError as e:
            if e.code in (429, 500, 502, 503, 504) and attempt < 4:
                ra = e.headers.get("Retry-After")
                wait = float(ra) if (ra and ra.isdigit()) else 3.0 * (attempt + 1)
                print(f"    [OpenAlex HTTP {e.code}] backing off {wait:.1f}s (attempt {attempt + 1}/5)...")
                time.sleep(wait)
                continue
            raise
    return {}, 0


def map_iso_to_oa(iso: str) -> str:
    return "GB" if iso == "UK" else iso


def log_score(val: int, max_val: int) -> float:
    if val <= 0 or max_val <= 0:
        return 0.0
    return round(100.0 * math.log1p(val) / math.log1p(max_val), 1)


def main() -> None:
    sc_rows = list(csv.DictReader(SCORECARD_CSV.open(encoding="utf-8")))
    print(f"Loaded {len(sc_rows)} tracked entities from {SCORECARD_CSV.name}")

    cache = json.loads(CACHE_JSON.read_text(encoding="utf-8")) if CACHE_JSON.exists() else {}

    if "cs_baseline" not in cache:
        print("Querying OpenAlex baseline: Total CS papers (2022–2025) by country...")
        cs_by_cc, cs_world_total = oa_group_by_country("primary_topic.field.id:fields/17")
        cache["cs_baseline"] = {"counts": cs_by_cc, "total": cs_world_total}
        CACHE_JSON.write_text(json.dumps(cache), encoding="utf-8")
        time.sleep(0.5)
    cs_by_cc = cache["cs_baseline"]["counts"]
    cs_world_total = cache["cs_baseline"]["total"]
    print(f"  World CS total (2022–2025): {cs_world_total:,} across {len(cs_by_cc)} countries")

    disc_counts: dict[str, dict[str, int]] = {}
    disc_world_totals: dict[str, int] = {}
    for key, label, fexpr in DISCIPLINES:
        if key not in cache:
            c_map, w_tot = oa_group_by_country(fexpr)
            cache[key] = {"counts": c_map, "total": w_tot}
            CACHE_JSON.write_text(json.dumps(cache), encoding="utf-8")
            time.sleep(0.5)
        disc_counts[key] = cache[key]["counts"]
        disc_world_totals[key] = cache[key]["total"]
        top5 = sorted(disc_counts[key].items(), key=lambda x: -x[1])[:5]
        print(f"  {label:<32} world={disc_world_totals[key]:>7,}  top5={top5}")

    single_isos = [r["iso"] for r in sc_rows if r["iso"] != "EU27"]
    max_per_disc: dict[str, int] = {}
    for key, _, _ in DISCIPLINES:
        max_per_disc[key] = max((disc_counts[key].get(map_iso_to_oa(iso), 0) for iso in single_isos), default=1)

    fieldnames = ["rank_2026", "iso", "country", "region", "cs_works_2022_2025"]
    for key, _, _ in DISCIPLINES:
        fieldnames.extend([f"{key}_works", f"{key}_score", f"{key}_rca"])
    fieldnames.extend(["avg_discipline_score", "top_strength_discipline", "top_rca_discipline", "top_rca_value"])

    out_rows = []
    for r in sc_rows:
        iso = r["iso"]
        cs_n = sum(cs_by_cc.get(cc, 0) for cc in EU27_ISO2) if iso == "EU27" else cs_by_cc.get(map_iso_to_oa(iso), 0)
        row = {
            "rank_2026": r["rank_2026"],
            "iso": iso,
            "country": r["country"],
            "region": r["region"],
            "cs_works_2022_2025": cs_n,
        }

        scores = {}
        rcas = {}
        for key, label, _ in DISCIPLINES:
            cnt = sum(disc_counts[key].get(cc, 0) for cc in EU27_ISO2) if iso == "EU27" else disc_counts[key].get(map_iso_to_oa(iso), 0)
            sc_val = min(100.0, log_score(cnt, max_per_disc[key]))
            world_share = disc_world_totals[key] / max(1, cs_world_total)
            country_share = cnt / max(1, cs_n)
            rca = round(country_share / world_share, 2) if (cs_n >= 200 and world_share > 0) else 0.0

            row[f"{key}_works"] = cnt
            row[f"{key}_score"] = sc_val
            row[f"{key}_rca"] = rca
            scores[label] = sc_val
            rcas[label] = rca

        row["avg_discipline_score"] = round(sum(scores.values()) / len(scores), 1)
        best_sc = max(scores.items(), key=lambda x: x[1])
        best_rca = max(rcas.items(), key=lambda x: x[1])
        row["top_strength_discipline"] = best_sc[0]
        row["top_rca_discipline"] = best_rca[0]
        row["top_rca_value"] = best_rca[1]
        out_rows.append(row)

    with OUT_COUNTRY_CSV.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames)
        w.writeheader()
        w.writerows(out_rows)
    print(f"\nWrote {OUT_COUNTRY_CSV} ({len(out_rows)} rows)")

    leader_rows = []
    single_rows = [r for r in out_rows if r["iso"] != "EU27"]
    eu_row = next((r for r in out_rows if r["iso"] == "EU27"), None)
    for key, label, _ in DISCIPLINES:
        ranked = sorted(single_rows, key=lambda x: (-x[f"{key}_works"], -x[f"{key}_rca"]))[:10]
        for rk, rr in enumerate(ranked, 1):
            leader_rows.append({
                "discipline_key": key,
                "discipline_name": label,
                "rank": rk,
                "iso": rr["iso"],
                "country": rr["country"],
                "works_2022_2025": rr[f"{key}_works"],
                "score_0_100": rr[f"{key}_score"],
                "rca_specialization": rr[f"{key}_rca"],
            })
        if eu_row:
            leader_rows.append({
                "discipline_key": key,
                "discipline_name": label,
                "rank": "EU-27",
                "iso": "EU27",
                "country": "European Union (EU-27 Bloc)",
                "works_2022_2025": eu_row[f"{key}_works"],
                "score_0_100": eu_row[f"{key}_score"],
                "rca_specialization": eu_row[f"{key}_rca"],
            })

    with OUT_LEADERS_CSV.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(
            f,
            fieldnames=["discipline_key", "discipline_name", "rank", "iso", "country", "works_2022_2025", "score_0_100", "rca_specialization"],
        )
        w.writeheader()
        w.writerows(leader_rows)
    print(f"Wrote {OUT_LEADERS_CSV} ({len(leader_rows)} rows)")

    # Remove temporary cache file after clean completion
    if CACHE_JSON.exists():
        CACHE_JSON.unlink()


if __name__ == "__main__":
    main()
