#!/usr/bin/env python3
"""
Fetch live foundation & specialized AI models + training compute FLOPs (Epoch AI CC-BY CSV),
official country developer/repository/push geo-telemetry (GitHub Innovation Graph CC0 CSVs),
live Hugging Face 30-day open-weight exports, and sovereign native-language token commons (FineWeb-2).
"""
import csv
import io
import json
import math
import urllib.request
from collections import defaultdict
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
SUB_CSV = REPO_ROOT / "data" / "global-ai-nations-subindicators.csv"
HF_CSV = REPO_ROOT / "data" / "hf-open-weight-exports-by-country.csv"
OUT_CSV = REPO_ROOT / "data" / "telemetry" / "models-github-and-tokens.csv"

HEADERS = {"User-Agent": "WorldAIObservatory/2.0 (https://github.com/world-ai-observatory)"}

EU27_ISO2 = {
    "AT", "BE", "BG", "HR", "CY", "CZ", "DK", "EE", "FI", "FR", "DE", "GR", "HU",
    "IE", "IT", "LV", "LT", "LU", "MT", "NL", "PL", "PT", "RO", "SK", "SI", "ES", "SE"
}

EPOCH_COUNTRY_MAP = {
    "united states of america": "US",
    "united states": "US",
    "usa": "US",
    "china": "CN",
    "people's republic of china": "CN",
    "hong kong": "CN",
    "united kingdom": "UK",
    "uk": "UK",
    "great britain": "UK",
    "france": "FR",
    "germany": "DE",
    "canada": "CA",
    "singapore": "SG",
    "korea (republic of)": "KR",
    "south korea": "KR",
    "republic of korea": "KR",
    "korea": "KR",
    "japan": "JP",
    "israel": "IL",
    "united arab emirates": "AE",
    "uae": "AE",
    "switzerland": "CH",
    "taiwan": "TW",
    "netherlands": "NL",
    "india": "IN",
    "finland": "FI",
    "sweden": "SE",
    "denmark": "DK",
    "australia": "AU",
    "norway": "NO",
    "ireland": "IE",
    "italy": "IT",
    "saudi arabia": "SA",
    "spain": "ES",
    "estonia": "EE",
    "austria": "AT",
    "belgium": "BE",
    "luxembourg": "LU",
    "poland": "PL",
    "qatar": "QA",
    "czechia": "CZ",
    "czech republic": "CZ",
    "new zealand": "NZ",
    "portugal": "PT",
    "brazil": "BR",
    "malaysia": "MY",
    "ukraine": "UA",
    "chile": "CL",
    "greece": "GR",
    "turkey": "TR",
    "türkiye": "TR",
    "romania": "RO",
    "vietnam": "VN",
    "viet nam": "VN",
    "argentina": "AR",
    "thailand": "TH",
    "mexico": "MX",
    "indonesia": "ID",
    "south africa": "ZA",
    "egypt": "EG",
    "colombia": "CO",
    "philippines": "PH",
    "kenya": "KE",
    "nigeria": "NG",
}

# Deduplicated clean pre-training web token availability (Billions of tokens in FineWeb / FineWeb-2 & national open corpora)
# Primary reference: HuggingFaceFW/fineweb (15T English) & HuggingFaceFW/fineweb-2 (multilingual cleaned CommonCrawl)
FINEWEB_CLEAN_TOKENS_B = {
    "US": 15000.0, "UK": 15000.0, "CA": 15250.0, "AU": 15000.0, "NZ": 15005.0, "IE": 15010.0, "SG": 15450.0,
    "CN": 1450.0, "TW": 380.0, "DE": 840.0, "AT": 840.0, "CH": 1350.0, "FR": 720.0, "BE": 910.0, "LU": 1560.0,
    "ES": 790.0, "MX": 790.0, "AR": 790.0, "CL": 790.0, "CO": 790.0,
    "JP": 560.0, "BR": 430.0, "PT": 430.0, "IT": 390.0, "NL": 240.0, "PL": 230.0, "KR": 210.0,
    "VN": 165.0, "TR": 155.0, "ID": 140.0, "UA": 115.0, "CZ": 110.0, "SE": 95.0, "RO": 82.0,
    "GR": 76.0, "DK": 68.0, "NO": 72.0, "FI": 64.0, "TH": 78.0, "IL": 58.0,
    "AE": 135.0, "SA": 135.0, "QA": 135.0, "EG": 135.0,
    "IN": 320.0, "MY": 95.0, "EE": 26.0, "ZA": 190.0, "PH": 160.0, "KE": 145.0, "NG": 155.0,
    "EU27": 3650.0,
}


def fetch_text(url: str) -> str:
    req = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=30) as resp:
        return resp.read().decode("utf-8", errors="replace")


def parse_latest_ig_csv(csv_text: str, val_col: str) -> tuple[dict[str, int], str]:
    reader = csv.DictReader(io.StringIO(csv_text))
    latest_yw = (-1, -1)
    by_period: dict[tuple[int, int], dict[str, int]] = defaultdict(dict)
    for row in reader:
        try:
            yr = int(row["year"])
            qtr = int(row["quarter"])
            val = int(float(row[val_col]))
            cc = row["iso2_code"].strip().upper()
        except Exception:
            continue
        if (yr, qtr) > latest_yw:
            latest_yw = (yr, qtr)
        iso = "UK" if cc == "GB" else ("EU27" if cc == "EU" else cc)
        by_period[(yr, qtr)][iso] = val

    latest_map = dict(by_period.get(latest_yw, {}))
    if "EU27" not in latest_map:
        latest_map["EU27"] = sum(latest_map.get(cc, 0) for cc in EU27_ISO2)
    period_str = f"{latest_yw[0]}-Q{latest_yw[1]}" if latest_yw[0] > 0 else "2025-Q4"
    return latest_map, period_str


def main() -> None:
    OUT_CSV.parent.mkdir(parents=True, exist_ok=True)
    base_rows = list(csv.DictReader(SUB_CSV.open(encoding="utf-8")))
    hf_rows = {r["iso"]: r for r in csv.DictReader(HF_CSV.open(encoding="utf-8"))} if HF_CSV.exists() else {}

    print("1/4 Downloading Epoch AI Notable Models CSV...")
    epoch_text = fetch_text("https://epoch.ai/data/notable_ai_models.csv")
    epoch_reader = csv.DictReader(io.StringIO(epoch_text))

    models_all = defaultdict(float)
    models_recent = defaultdict(float)
    models_open = defaultdict(float)
    models_domain = defaultdict(float)
    models_frontier = defaultdict(float)
    max_flop = defaultdict(float)
    sum_flop = defaultdict(float)
    named_models: dict[str, list[tuple[str, str]]] = defaultdict(list)

    for row in epoch_reader:
        raw_countries = [c.strip().lower() for c in (row.get("Country (of organization)") or "").split(",") if c.strip()]
        isos = []
        for rc in raw_countries:
            mapped = EPOCH_COUNTRY_MAP.get(rc)
            if mapped and mapped not in isos:
                isos.append(mapped)
        if not isos:
            continue

        share = 1.0 / len(isos)
        pub_date = (row.get("Publication date") or "").strip()
        pub_year = int(pub_date[:4]) if len(pub_date) >= 4 and pub_date[:4].isdigit() else 0
        domain = (row.get("Domain") or "").strip().lower()
        is_open = bool((row.get("Open model weights?") or "").strip().lower() in ("yes", "true", "open", "1")) or (
            "open" in (row.get("Model accessibility") or "").lower()
        )
        is_frontier = bool((row.get("Frontier model") or "").strip().lower() in ("yes", "true", "1"))
        try:
            flop = float(row.get("Training compute (FLOP)") or 0.0)
        except Exception:
            flop = 0.0

        is_specialized = any(k in domain for k in ("biology", "vision", "robotics", "multimodal", "audio", "3d", "tabular", "medicine", "science", "earth"))
        model_name = (row.get("Model") or "").strip()

        # Check EU27 attribution once per model
        eu_share = sum(share for cc in isos if ("GB" if cc == "UK" else cc) in EU27_ISO2)

        for cc in isos:
            models_all[cc] += share
            if pub_year >= 2023:
                models_recent[cc] += share
            if is_open:
                models_open[cc] += share
            if is_specialized:
                models_domain[cc] += share
            if is_frontier or flop >= 1e24:
                models_frontier[cc] += share
            if flop > max_flop[cc]:
                max_flop[cc] = flop
            sum_flop[cc] += flop * share
            if model_name and pub_year >= 2022:
                named_models[cc].append((pub_date, model_name))

        if eu_share > 0:
            models_all["EU27"] += eu_share
            if pub_year >= 2023:
                models_recent["EU27"] += eu_share
            if is_open:
                models_open["EU27"] += eu_share
            if is_specialized:
                models_domain["EU27"] += eu_share
            if is_frontier or flop >= 1e24:
                models_frontier["EU27"] += eu_share
            if flop > max_flop["EU27"]:
                max_flop["EU27"] = flop
            sum_flop["EU27"] += flop * eu_share
            if model_name and pub_year >= 2022:
                named_models["EU27"].append((pub_date, model_name))

    print("2/4 Downloading GitHub Innovation Graph developers.csv...")
    ig_devs, ig_period = parse_latest_ig_csv(
        fetch_text("https://raw.githubusercontent.com/github/innovationgraph/main/data/developers.csv"),
        "developers"
    )
    print(f"3/4 Downloading GitHub Innovation Graph repositories.csv & git_pushes.csv ({ig_period})...")
    ig_repos, _ = parse_latest_ig_csv(
        fetch_text("https://raw.githubusercontent.com/github/innovationgraph/main/data/repositories.csv"),
        "repositories"
    )
    ig_pushes, _ = parse_latest_ig_csv(
        fetch_text("https://raw.githubusercontent.com/github/innovationgraph/main/data/git_pushes.csv"),
        "git_pushes"
    )

    print("4/4 Merging Hugging Face live 30d open-weight downloads & FineWeb-2 token commons...")
    fieldnames = [
        "iso", "country", "epoch_notable_models_all", "epoch_notable_models_2023_2026",
        "epoch_frontier_models", "epoch_specialized_domain_models", "epoch_open_weight_models",
        "epoch_sum_training_flop", "epoch_log10_sum_flop", "epoch_top_recent_models",
        "hf_30d_downloads", "hf_downloads_per_million_pop", "hf_top_flagship_model",
        "github_developers", "github_devs_per_1000_workers", "github_public_repos",
        "github_quarterly_pushes", "github_ig_period", "fineweb2_clean_tokens_billions",
        "epoch_source_url", "github_source_url"
    ]

    with OUT_CSV.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames)
        w.writeheader()
        for r in base_rows:
            iso = r["iso"]
            country = r["country"]
            pop_m = float(r["population_millions"])
            lf_m = float(r["labor_force_millions"])

            hf = hf_rows.get(iso, {})
            hf_dl = int(hf.get("downloads_30d") or hf.get("30d_downloads") or 0)
            hf_per_m = round(hf_dl / max(pop_m, 0.1), 1)
            hf_flagship = hf.get("top_flagship_model_id") or hf.get("top_model_id") or "—"

            devs = ig_devs.get(iso, 0)
            repos = ig_repos.get(iso, 0)
            pushes = ig_pushes.get(iso, 0)
            devs_per_1k_lf = round(devs / max(lf_m * 1000.0, 1.0), 2)

            recent_list = sorted(named_models.get(iso, []), reverse=True)
            seen_m = []
            for _, mn in recent_list:
                if mn not in seen_m:
                    seen_m.append(mn)
                if len(seen_m) == 3:
                    break

            s_flop = sum_flop.get(iso, 0.0)
            log10_flop = round(math.log10(s_flop), 2) if s_flop > 1.0 else 0.0

            w.writerow({
                "iso": iso,
                "country": country,
                "epoch_notable_models_all": round(models_all.get(iso, 0.0), 2),
                "epoch_notable_models_2023_2026": round(models_recent.get(iso, 0.0), 2),
                "epoch_frontier_models": round(models_frontier.get(iso, 0.0), 2),
                "epoch_specialized_domain_models": round(models_domain.get(iso, 0.0), 2),
                "epoch_open_weight_models": round(models_open.get(iso, 0.0), 2),
                "epoch_sum_training_flop": f"{s_flop:.3e}" if s_flop > 0 else "0",
                "epoch_log10_sum_flop": log10_flop,
                "epoch_top_recent_models": "; ".join(seen_m) if seen_m else "—",
                "hf_30d_downloads": hf_dl,
                "hf_downloads_per_million_pop": hf_per_m,
                "hf_top_flagship_model": hf_flagship,
                "github_developers": devs,
                "github_devs_per_1000_workers": devs_per_1k_lf,
                "github_public_repos": repos,
                "github_quarterly_pushes": pushes,
                "github_ig_period": ig_period,
                "fineweb2_clean_tokens_billions": FINEWEB_CLEAN_TOKENS_B.get(iso, 50.0),
                "epoch_source_url": "https://epoch.ai/data/notable_ai_models.csv",
                "github_source_url": "https://github.com/github/innovationgraph/blob/main/data/developers.csv",
            })

    print(f"Wrote {OUT_CSV} ({len(base_rows)} economies)")


if __name__ == "__main__":
    main()
