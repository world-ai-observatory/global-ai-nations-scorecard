---
license: other
tags:
- huggingface-internal
- analytics
- downloads
pretty_name: HF model downloads by origin country (2022-2026)
---

# HF model downloads by origin country (2022–2026)

Yearly Hugging Face **model** download counts, aggregated by repo and by the **origin country of the model**, to mirror the OpenRouter-style "US vs China share" chart with HF data.

## How downloads are counted

Reproduces HF's official model-download methodology (validated to ~0.4% against the public download badge):

- Source: archived hub access logs (`elastic-cloud-archive-db.all_requests_reports` via Athena), 2022 → 2026.
- A download = a `GET`/`HEAD` resolve request (status 200/302/304/307) for a **trigger file**: `config.json`, `config.yaml`, `hyperparams.yaml`, `params.json`, `meta.yaml`, or any `.gguf` / `.mlmodel` / `.llamafile` / `.tflite` / `.pte`.
- Everything passes through the hub resolve endpoint before the CDN, so the hub logs capture the full picture (no CloudFront needed).

## Origin attribution

Re-hosts / quantizers are credited to the **original model's** country, not the re-hoster:
- `unsloth/Qwen2.5-7B-GGUF` → China, `bartowski/Meta-Llama-3.1-8B-GGUF` → US, etc.
- Rule: trusted first-party org → its country; otherwise detect the model family in the repo name (`qwen`/`glm`/`deepseek` → China, `llama`/`gemma`/`phi` → US, `mistral`/`flux`/`stable-diffusion` → EU…).
- `Community/Independent` = community models with no foundation-model lineage (task classifiers, individual embeddings). Legitimately no origin country.

See `classify.py` for the full, editable ruleset.

## Files

| File | Description |
|------|-------------|
| `summary_by_category_year.csv` | Final aggregate: downloads per category (US/China/EU/Community) per year |
| `repo_classified.csv` | Per-repo (top 5000/year): repo, assigned category, downloads per year |
| `downloads_by_namespace_year.csv` | Raw per-namespace downloads per year (no country attribution) |
| `mapping.csv` | Namespace → category → owner (first-pass org mapping) |
| `classify.py` | Org + model-family classification rules (re-run to re-map) |
| `cat_year_origin.json` | Same as summary, JSON |

## Headline (US vs China only, % of US+China downloads)

| Year | US | China |
|------|----|-------|
| 2023 | 99% | 1% |
| 2024 | 92% | 8% |
| 2025 | 86% | 14% |
| 2026* | 82% | 18% |

\* 2026 = Jan–Jun (partial). Inflection at 2024 (Qwen2/2.5, DeepSeek).

## Caveats

- 2026 is a partial year (Jan–Jun); absolute totals are lower, shares comparable.
- Country/family mapping is best-effort and editable (`classify.py`). Debatable calls: `all-MiniLM`/`mpnet`/`e5` → US (MiniLM/Microsoft lineage); `bge` → China (BAAI); `gte` → China (Alibaba); canonical `bert`/`gpt2`/`roberta` → US.
- Top-N truncation: per-repo table keeps the top 5000 repos per year (~95%+ of volume).
