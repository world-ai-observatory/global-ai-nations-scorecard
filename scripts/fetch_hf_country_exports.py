#!/usr/bin/env python3
"""
Reproducible Hugging Face Open-Weight Model Exports & 30-Day Downloads Scorer
for the World AI Observatory (Global AI Nations Scorecard).

Methodology & Privacy Note:
  Hugging Face does not publicly expose downloader IP geography for privacy reasons.
  Therefore, this script measures verifiable *Open-Weight Model Exports by Country of Origin*:
  1. Aggregates canonical flagship national AI organizations (`FLAGSHIP_ORGS`), optionally
     augmented with verified `huggingface.co/<account>` links from `global-ai-voices`.
  2. Queries the public Hugging Face Hub REST API (`https://huggingface.co/api/models?author=<org>&sort=downloads&direction=-1&limit=40`)
     for live 30-day model downloads and `pipeline_tag` model-type distributions.
  3. Separates:
     - `top_flagship_model_id`: Top generative / foundation model (LLM, VLM, diffusion, tabular, or sovereign speech/translation),
       filtering out compact CI-pulled embedding/encoder/reranker/adapter utility models.
     - `top_model_id`: Most-downloaded model overall (30d), including high-volume CI/RAG utility & embedding models.
  4. Computes a log-scaled `hf_open_weight_export_score` (0.0 - 100.0) and writes
     `data/hf-open-weight-exports-by-country.csv`.
"""
import concurrent.futures
import csv
import json
import math
import re
import ssl
import time
import urllib.error
import urllib.parse
import urllib.request
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

SCORECARD_REPO = Path(__file__).resolve().parents[1]
VOICES_CSV = SCORECARD_REPO.parent / "global-ai-voices" / "data" / "global-ai-voices.csv"
OUT_CSV = SCORECARD_REPO / "data" / "hf-open-weight-exports-by-country.csv"

ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE
UA = "WorldAIObservatory-HF-Scorer/1.1 (https://github.com/world-ai-observatory/global-ai-nations-scorecard)"

# Canonical flagship national HF orgs (self-contained for GitHub Actions + local runs)
FLAGSHIP_ORGS = {
    "US": ["meta-llama", "google", "openai", "nvidia", "microsoft", "allenai", "EleutherAI", "apple", "ibm-granite"],
    "CN": [
        "Qwen", "deepseek-ai", "THUDM", "zai-org", "baichuan-inc", "01-ai", "internlm", "BAAI",
        "MiniMaxAI", "moonshotai", "ByteDance-Seed", "stepfun-ai", "OpenGVLab", "openbmb",
        "tencent", "PaddlePaddle", "inclusionAI", "XiaomiMiMo", "SkyworkAI", "huawei-noah",
        "Kwai-Kolors", "InstantX", "iFlytekOpenSource", "openmmlab", "opendatalab", "opencompass",
        "modelscope", "thunlp", "Xorbits", "deeproboticslab", "deepmodelingcommunity",
    ],
    "FR": ["mistralai", "kyutai", "PleIAs", "bigscience", "huggingface"],
    "DE": ["black-forest-labs", "deepset", "jinaai", "PriorLabs", "occiglot", "openGPT-X", "Aleph-Alpha", "dbmdz"],
    "UK": ["stabilityai", "google-bert", "deepmind", "Oxford-NLP", "edinburgh-nlp"],
    "CA": ["CohereLabs", "ServiceNow-AI", "mila-iqia"],
    "IN": ["sarvamai", "ai4bharat", "krutrim-ai-labs"],
    "SG": ["aisingapore", "sail", "SeaLLMs", "MERaLiON", "govtech"],
    "KR": [
        "upstage", "LGAI-EXAONE", "naver-hyperclovax", "kakaocorp", "NCSOFT", "skt",
        "Motif-Technologies", "trillionlabs", "nota-ai", "yanolja", "OpenLLM-Korea", "nlpai-lab",
    ],
    "JP": ["SakanaAI", "llm-jp", "tokyotech-llm", "rinna", "elyza", "sbintuitions", "cyberagent", "pfnet", "Rakuten", "weblab-GENIAC"],
    "AE": ["tiiuae", "MBZUAI", "inceptionai"],
    "CH": ["swiss-ai", "eth-sri", "epfl-llm"],
    "TW": ["taide", "yentinglin", "MediaTek-Research", "FoxconnAI", "twinkle-ai"],
    "IL": ["ai21labs", "dicta-il", "BriaAI", "ivrit-ai"],
    "SE": ["AI-Sweden-Models", "KBLab"],
    "FI": ["LumiOpen", "TurkuNLP", "Helsinki-NLP"],
    "NL": ["BramVanroy", "yhavinga", "Rijgersberg", "desert-ant-labs"],
    "ES": ["BSC-LT", "PlanTL-GOB-ES"],
    "IT": ["sapienzanlp", "iGeniusAI", "mii-llm"],
    "PL": ["speakleash", "sdadas", "allegro"],
    "ID": ["indobenchmark", "indolem", "Sahabat-AI", "GoToCompany", "LazarusNLP", "prosa-text"],
    "VN": ["vinai", "bkai-foundation-models", "Viet-Mistral", "pnnbao-ump", "protonx-models"],
    "MY": ["mesolitica", "malaysia-ai"],
    "TH": ["scb10x", "typhoon-ai", "openthaigpt", "airesearch", "ThaiLLM", "nectec", "KBTG-Labs", "pythainlp"],
    "BR": ["maritaca-ai", "neuralmind", "pierreguillou", "CEIA-UFG", "recogna-nlp", "unicamp-dl"],
    "AU": ["AnswerDotAI", "maincode", "JoeyLLM"],
    "SA": ["SDAIA", "KAUST-AI", "humain-ai", "KFUPM-JRCAI", "THIQAH", "arbml", "aiastrolabe", "tawkeed-sa"],
    "QA": ["QCRI"],
    "ZA": ["lelapa", "masakhane"],
    "NG": ["masakhane", "NCAIR1", "Davlan"],
    "TR": ["ytu-ce-cosmos", "Trendyol", "t3ai-org", "t3aile"],
    "NO": ["NbAiLab", "norallm", "ltg"],
    "DK": ["alexandrainst", "KennethEnevoldsen"],
    "CZ": ["ufal", "Seznam", "BUT-FIT"],
    "RO": ["dumitrescustefan", "racai", "OpenLLM-Ro"],
    "UA": ["lang-uk", "lapa-llm", "grammarly"],
    "BE": ["pdelobelle", "KULeuvenNLP"],
    "AT": ["austrian-ai", "ml-jku"],
    "PT": ["PORTULAN", "neuralmind"],
    "IE": ["ADAPT-Centre"],
    "GR": ["ilsp", "nlpaueb"],
    "EE": ["tartuNLP"],
    "NZ": ["Waikato"],
    "PH": ["thinkingmachines", "cair-ph", "NLPinas"],
    "EG": ["NAMAA-Space", "MendelAI"],
    "KE": ["Jacaranda", "msingiai", "JengaAI", "Kencorpus"],
    "EU27": ["EuroBERT", "OpenEuroLLM", "mistralai", "black-forest-labs", "kyutai", "Aleph-Alpha", "SiloAI"],
}

HF_RE = re.compile(r"huggingface\.co/([A-Za-z0-9._\-]+)", re.I)
SKIP_SLUGS = {"models", "datasets", "spaces", "docs", "blog", "papers", "organizations", "collections"}

TIER1_FOUNDATION_TAGS = {
    "text-generation",
    "image-text-to-text",
    "text-to-image",
    "image-to-image",
    "text-to-video",
    "image-to-video",
    "audio-text-to-text",
    "any-to-any",
    "tabular-classification",
    "tabular-regression",
}
TIER2_SPEECH_TRANSLATION_TAGS = {
    "automatic-speech-recognition",
    "text-to-speech",
    "audio-to-audio",
    "translation",
}
UTILITY_MODEL_RE = re.compile(
    r"(embed|bge-|rerank|minilm|e5-|gte-|bert|roberta|electra|deberta|mpnet|distilbert|"
    r"guard|shield|moderation|safety-checker|florence-2|clip|siglip|dino|sam-|yolo|detr|"
    r"vae|lora|controlnet|adapter|ip-adapter|upscal|inpaint-mask|tokenizer|gguf-imatrix|"
    r"tiny-dev|tiny-random|test-)",
    re.I,
)


REPACK_SUFFIX_RE = re.compile(r"(-gguf|-awq|-gptq|-exl2|-mlx|4bit|8bit|-bnb|-fp8|-int4|-int8|-comfy|-onnx)\b", re.I)


def classify_flagship_tier(model_id: str, pipeline_tag: str) -> int:
    """
    Returns 4/3 for native Tier-1 generative/foundation models (4 = non-repack, 3 = quantized/repack),
    2/1 for Tier-2 speech/translation foundation models, or 0 for utility/embedding/encoder/LoRA models.
    """
    if not model_id or UTILITY_MODEL_RE.search(model_id):
        return 0
    is_native = 0 if REPACK_SUFFIX_RE.search(model_id) else 1
    if pipeline_tag in TIER1_FOUNDATION_TAGS:
        return 3 + is_native
    if pipeline_tag in TIER2_SPEECH_TRANSLATION_TAGS:
        return 1 + is_native
    # Catch foundation LLMs/diffusion models whose HF card omitted pipeline_tag
    if re.search(r"(-Instruct|-Chat|Llama-|Qwen|DeepSeek|Mistral|Mixtral|Gemma|FLUX|Stable-Diffusion|Falcon|Apertus|Salamandra|Fanar|ALLaM|Typhoon|Exaone|HyperCLOVA|Sarashina|TabPFN|Jamba|Minerva)", model_id, re.I):
        return 3 + is_native
    return 0


def fetch_org_stats(org: str) -> tuple[str, int, int, str, int, tuple[int, int, str], Counter]:
    url = f"https://huggingface.co/api/models?author={urllib.parse.quote(org)}&sort=downloads&direction=-1&limit=40"
    time.sleep(0.12)
    for attempt in range(4):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/json"})
            with urllib.request.urlopen(req, timeout=15, context=ctx) as r:
                models = json.loads(r.read().decode("utf-8", errors="ignore"))
            if not isinstance(models, list):
                return org, 0, 0, "", 0, (0, 0, ""), Counter()
            total_dl = 0
            top_id = ""
            top_dl = 0
            best_flagship = (0, 0, "")  # (tier, downloads, model_id)
            tags = Counter()
            for m in models:
                dl = int(m.get("downloads") or 0)
                mid = m.get("id", "")
                pt = m.get("pipeline_tag") or ""
                total_dl += dl
                if dl > top_dl:
                    top_dl = dl
                    top_id = mid
                tier = classify_flagship_tier(mid, pt)
                if tier > 0 and (tier, dl) > (best_flagship[0], best_flagship[1]):
                    best_flagship = (tier, dl, mid)
                if pt:
                    tags[pt] += max(dl, 1)
            return org, len(models), total_dl, top_id, top_dl, best_flagship, tags
        except urllib.error.HTTPError as e:
            if e.code == 429 and attempt < 3:
                retry_after = int(e.headers.get("Retry-After") or (6 * (attempt + 1)))
                time.sleep(min(max(retry_after, 5), 25))
                continue
            if e.code in (401, 403, 404):
                return org, 0, 0, "", 0, (0, 0, ""), Counter()
            if attempt < 3:
                time.sleep(2.0 * (attempt + 1))
        except Exception:
            if attempt < 3:
                time.sleep(2.0 * (attempt + 1))
    return org, 0, 0, "", 0, (0, 0, ""), Counter()


def main():
    sc_rows = list(csv.DictReader((SCORECARD_REPO / "data" / "global-ai-nations-scorecard.csv").open(encoding="utf-8")))
    countries = [(r["iso"], r["country"]) for r in sc_rows]

    orgs_by_iso: dict[str, set[str]] = {iso: set(FLAGSHIP_ORGS.get(iso, [])) for iso, _ in countries}
    if VOICES_CSV.exists():
        for r in csv.DictReader(VOICES_CSV.open(encoding="utf-8")):
            iso = r.get("iso", "")
            if iso not in orgs_by_iso:
                continue
            for m in HF_RE.findall(r.get("platforms_markdown", "")):
                if m.lower() not in SKIP_SLUGS:
                    orgs_by_iso[iso].add(m)

    all_orgs = sorted({o for s in orgs_by_iso.values() for o in s})
    print(f"Querying Hugging Face Hub API for {len(all_orgs)} verified national orgs across {len(countries)} countries...")

    org_cache = {}
    with concurrent.futures.ThreadPoolExecutor(max_workers=3) as ex:
        for res in ex.map(fetch_org_stats, all_orgs):
            org_cache[res[0]] = res

    raw_rows = []
    for iso, cname in countries:
        total_dl = 0
        active_orgs = 0
        total_models = 0
        top_id = ""
        top_dl = 0
        best_flagship = (0, 0, 0, "")  # (is_flagship_org, tier, downloads, model_id)
        agg_tags = Counter()
        canon_orgs = {x.lower() for x in FLAGSHIP_ORGS.get(iso, [])}
        for o in sorted(orgs_by_iso.get(iso, set())):
            _, mcnt, dl, tid, tdl, flag, tags = org_cache.get(o, (o, 0, 0, "", 0, (0, 0, ""), Counter()))
            if mcnt > 0:
                active_orgs += 1
                total_models += mcnt
                total_dl += dl
                agg_tags.update(tags)
                if tdl > top_dl:
                    top_dl = tdl
                    top_id = tid
                if flag[0] > 0:
                    is_canon = 1 if o.lower() in canon_orgs else 0
                    cand = (is_canon, flag[0], flag[1], flag[2])
                    if cand[:3] > best_flagship[:3]:
                        best_flagship = cand
        dom_tag = agg_tags.most_common(1)[0][0] if agg_tags else "n/a"
        flag_id = best_flagship[3] or top_id or "n/a"
        flag_dl = best_flagship[2] if best_flagship[3] else top_dl
        raw_rows.append({
            "iso": iso,
            "country": cname,
            "tracked_hf_orgs": active_orgs,
            "sampled_models": total_models,
            "downloads_30d": total_dl,
            "top_flagship_model_id": flag_id,
            "top_flagship_downloads_30d": flag_dl,
            "top_model_id": top_id or "n/a",
            "top_model_downloads_30d": top_dl,
            "dominant_model_type": dom_tag,
        })

    if not any(r["downloads_30d"] > 0 for r in raw_rows):
        raise SystemExit("ERROR: Hugging Face Hub API unreachable (0 downloads returned across all orgs); aborting without overwriting CSV.")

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
        "dominant_model_type", "top_flagship_model_id", "top_flagship_downloads_30d",
        "top_model_id", "top_model_downloads_30d", "measured_date_utc",
    ]
    with OUT_CSV.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames)
        w.writeheader()
        w.writerows(raw_rows)

    print(f"Saved {OUT_CSV} ({len(raw_rows)} countries). Top 15:")
    for r in raw_rows[:15]:
        print(
            f"  #{r['hf_export_rank']:2d} {r['iso']:4s} ({r['country'][:22]:22s}): "
            f"score={r['hf_open_weight_export_score']:5.1f} | 30d_dl={r['downloads_30d']:>12,} | "
            f"flagship={r['top_flagship_model_id']} | most_dl={r['top_model_id']}"
        )


if __name__ == "__main__":
    main()
