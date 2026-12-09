#!/usr/bin/env python3
"""
Reproducible Hugging Face Open-Weight Model Exports & 30-Day Downloads Scorer
for the World AI Observatory (Global AI Nations Scorecard).

Methodology & Privacy Note:
  Hugging Face does not publicly expose downloader IP geography for privacy reasons.
  Therefore, this script measures verifiable *Open-Weight Model Exports by Country of Origin*:
  1. Extracts verified `huggingface.co/<org>` accounts per country from `global-ai-voices/data/global-ai-voices.csv`,
     augmented with canonical flagship national AI organizations.
  2. Queries the public Hugging Face Hub REST API (`https://huggingface.co/api/models?author=<org>&sort=downloads&direction=-1&limit=50`)
     for live 30-day model downloads and `pipeline_tag` model-type distributions.
  3. Computes a log-scaled `hf_open_weight_export_score` (0.0 - 100.0) and writes
     `data/hf-open-weight-exports-by-country.csv`.
"""
import concurrent.futures
import csv
import json
import math
import re
import ssl
import urllib.parse
import urllib.request
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

SCORECARD_REPO = Path("/data/gits/ypipesrc/githubmarketingrepos/global-ai-nations-scorecard")
VOICES_CSV = Path("/data/gits/ypipesrc/githubmarketingrepos/global-ai-voices/data/global-ai-voices.csv")
OUT_CSV = SCORECARD_REPO / "data" / "hf-open-weight-exports-by-country.csv"

ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE
UA = "WorldAIObservatory-HF-Scorer/1.0 (https://github.com/world-ai-observatory/global-ai-nations-scorecard)"

# Canonical flagship national HF orgs (ensuring major sovereign/open-weight labs are always included)
FLAGSHIP_ORGS = {
    "US": ["meta-llama", "google", "openai", "nvidia", "microsoft", "allenai", "EleutherAI", "apple", "ibm-granite"],
    "CN": ["Qwen", "deepseek-ai", "THUDM", "baichuan-inc", "01-ai", "internlm", "BAAI", "MiniMaxAI", "moonshotai"],
    "FR": ["mistralai", "kyutai", "PleIAs", "bigscience", "huggingface", "Helsinki-NLP"],
    "DE": ["black-forest-labs", "deepset", "jinaai", "PriorLabs", "occiglot", "openGPT-X", "Aleph-Alpha"],
    "UK": ["stabilityai", "google-bert", "deepmind", "Oxford-NLP", "edinburgh-nlp"],
    "CA": ["CohereLabs", "ServiceNow-AI", "mila-iqia"],
    "IN": ["sarvamai", "ai4bharat", "krutrim-ai-labs"],
    "SG": ["aisingapore", "sail", "SeaLLMs"],
    "KR": ["upstage", "LGAI-EXAONE", "naver-hyperclovax", "kakaocorp", "NCSOFT", "skt"],
    "JP": ["SakanaAI", "llm-jp", "tokyotech-llm", "rinna", "elyza", "sbintuitions", "cyberagent"],
    "AE": ["tiiuae", "MBZUAI", "inceptionai"],
    "CH": ["swiss-ai", "eth-sri", "epfl-llm"],
    "TW": ["taide", "yentinglin", "MediaTek-Research"],
    "IL": ["ai21labs", "dicta-il", "BriaAI"],
    "SE": ["AI-Sweden-Models", "KBLab"],
    "FI": ["LumiOpen", "TurkuNLP"],
    "NL": ["BramVanroy", "yhavinga", "Rijgersberg"],
    "ES": ["BSC-LT", "PlanTL-GOB-ES"],
    "IT": ["sapienzanlp", "mii-llm", "dbmdz"],
    "PL": ["speakleash", "sdadas", "allegro"],
    "ID": ["indobenchmark", "indolem", "Sahabat-AI"],
    "VN": ["vinai", "bkai-foundation-models", "Viet-Mistral"],
    "MY": ["mesolitica", "malaysia-ai"],
    "TH": ["scb10x", "openthaigpt", "airesearch"],
    "BR": ["maritaca-ai", "neuralmind", "pierreguillou"],
    "AU": ["AnswerDotAI", "maincode"],
    "SA": ["SDAIA", "KAUST-AI"],
    "QA": ["QCRI"],
    "ZA": ["lelapa", "masakhane"],
    "NG": ["masakhane", "NCAIR1"],
    "TR": ["ytu-ce-cosmos", "Trendyol"],
    "NO": ["NbAiLab", "norallm"],
    "DK": ["alexandrainst", "KennethEnevoldsen"],
    "CZ": ["ufal", "Seznam"],
    "RO": ["dumitrescustefan", "racai"],
    "UA": ["lang-uk"],
    "BE": ["pdelobelle", "KULeuvenNLP"],
    "AT": ["austrian-ai"],
    "PT": ["PORTULAN", "neuralmind"],
    "IE": ["ADAPT-Centre"],
    "GR": ["ilsp", "nlpaueb"],
    "EE": ["tartuNLP"],
    "NZ": ["Waikato"],
    "EU27": ["EuroBERT", "OpenEuroLLM"],
}

HF_RE = re.compile(r"huggingface\.co/([A-Za-z0-9._\-]+)", re.I)
SKIP_SLUGS = {"models", "datasets", "spaces", "docs", "blog", "papers", "organizations", "collections"}


def fetch_org_stats(org: str) -> tuple[str, int, int, str, int, Counter]:
    url = f"https://huggingface.co/api/models?author={urllib.parse.quote(org)}&sort=downloads&direction=-1&limit=40"
    try:
        req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/json"})
        with urllib.request.urlopen(req, timeout=12, context=ctx) as r:
            models = json.loads(r.read().decode("utf-8", errors="ignore"))
        if not isinstance(models, list):
            return org, 0, 0, "", 0, Counter()
        total_dl = 0
        top_id = ""
        top_dl = 0
        tags = Counter()
        for m in models:
            dl = int(m.get("downloads") or 0)
            total_dl += dl
            if dl > top_dl:
                top_dl = dl
                top_id = m.get("id", "")
            pt = m.get("pipeline_tag")
            if pt:
                tags[pt] += max(dl, 1)
        return org, len(models), total_dl, top_id, top_dl, tags
    except Exception:
        return org, 0, 0, "", 0, Counter()


def main():
    # 1. Load country metadata from scorecard CSV
    sc_rows = list(csv.DictReader((SCORECARD_REPO / "data" / "global-ai-nations-scorecard.csv").open(encoding="utf-8")))
    countries = [(r["iso"], r["country"]) for r in sc_rows]

    # 2. Extract verified HF orgs per country from global-ai-voices.csv
    orgs_by_iso: dict[str, set[str]] = {iso: set(FLAGSHIP_ORGS.get(iso, [])) for iso, _ in countries}
    if VOICES_CSV.exists():
        for r in csv.DictReader(VOICES_CSV.open(encoding="utf-8")):
            iso = r.get("iso", "")
            if iso not in orgs_by_iso:
                continue
            for m in HF_RE.findall(r.get("platforms_markdown", "")):
                if m.lower() not in SKIP_SLUGS:
                    orgs_by_iso[iso].add(m)

    # Deduplicate all unique orgs to query once
    all_orgs = sorted({o for s in orgs_by_iso.values() for o in s})
    print(f"Querying Hugging Face Hub API for {len(all_orgs)} verified national orgs across {len(countries)} countries...")

    org_cache = {}
    with concurrent.futures.ThreadPoolExecutor(max_workers=12) as ex:
        for res in ex.map(fetch_org_stats, all_orgs):
            org_cache[res[0]] = res

    raw_rows = []
    for iso, cname in countries:
        total_dl = 0
        active_orgs = 0
        total_models = 0
        top_id = ""
        top_dl = 0
        agg_tags = Counter()
        for o in sorted(orgs_by_iso.get(iso, set())):
            _, mcnt, dl, tid, tdl, tags = org_cache.get(o, (o, 0, 0, "", 0, Counter()))
            if mcnt > 0:
                active_orgs += 1
                total_models += mcnt
                total_dl += dl
                agg_tags.update(tags)
                if tdl > top_dl:
                    top_dl = tdl
                    top_id = tid
        dom_tag = agg_tags.most_common(1)[0][0] if agg_tags else "n/a"
        raw_rows.append({
            "iso": iso,
            "country": cname,
            "tracked_hf_orgs": active_orgs,
            "sampled_models": total_models,
            "downloads_30d": total_dl,
            "top_model_id": top_id or "n/a",
            "top_model_downloads_30d": top_dl,
            "dominant_model_type": dom_tag,
        })

    # Log-normalize score 0..100 against max country downloads
    max_log = max((math.log10(r["downloads_30d"] + 1) for r in raw_rows), default=1.0)
    ts = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    for r in raw_rows:
        score = round(100.0 * (math.log10(r["downloads_30d"] + 1) / max_log), 1) if r["downloads_30d"] > 0 else 0.0
        r["hf_open_weight_export_score"] = score
        r["measured_date_utc"] = ts

    raw_rows.sort(key=lambda x: (-x["downloads_30d"], x["country"]))
    for idx, r in enumerate(raw_rows, start=1):
        r["hf_export_rank"] = idx

    fieldnames = [
        "hf_export_rank", "iso", "country", "hf_open_weight_export_score",
        "downloads_30d", "tracked_hf_orgs", "sampled_models",
        "dominant_model_type", "top_model_id", "top_model_downloads_30d", "measured_date_utc",
    ]
    with OUT_CSV.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames)
        w.writeheader()
        w.writerows(raw_rows)

    print(f"Saved {OUT_CSV} ({len(raw_rows)} countries). Top 12:")
    for r in raw_rows[:12]:
        print(f"  #{r['hf_export_rank']:2d} {r['iso']} ({r['country']}): score={r['hf_open_weight_export_score']:5.1f} | 30d_dl={r['downloads_30d']:>12,} | type={r['dominant_model_type']} | top={r['top_model_id']}")


if __name__ == "__main__":
    main()
