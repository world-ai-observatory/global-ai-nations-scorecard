# V2-I Research Prompt: Hugging Face Open-Weight Model Exports, 30-Day Downloads & Model-Type Mix

> **Telemetry Pillar:** Open-Weight Ecosystem Export Velocity (Live API-Reproducible Monthly KPI)  
> **Live Dataset:** [`data/hf-open-weight-exports-by-country.csv`](../data/hf-open-weight-exports-by-country.csv)  
> **Historical Monthly Timeline (`2022–Present`):** [`data/history/hf-open-weight-exports-monthly.csv`](../data/history/hf-open-weight-exports-monthly.csv) · Archived `2022–2026` Baseline: [`data/history/xcid-hf-origin-2022-2026/`](../data/history/xcid-hf-origin-2022-2026/)  
> **Reproducible Scripts & Monthly Automation:** [`scripts/fetch_hf_country_exports.py`](../scripts/fetch_hf_country_exports.py) · [`scripts/build_hf_timeline_chart.py`](../scripts/build_hf_timeline_chart.py) · [`.github/workflows/monthly-hf-snapshot.yml`](../.github/workflows/monthly-hf-snapshot.yml) (runs automatically on the 1st of every month)

---

## Methodological & Privacy Boundary

Hugging Face does **not** publicly expose downloader IP geography (which country downloads a model) via its API for user-privacy reasons. Instead, this indicator measures **Open-Weight Model Exports by Country of Origin**:
1. Aggregate verified `huggingface.co/<org>` and researcher accounts headquartered in `[COUNTRY]` (cross-referenced from `world-ai-observatory/global-ai-voices` + flagship national labs).
2. Query the public Hugging Face Hub REST API (`https://huggingface.co/api/models?author=<org>&sort=downloads&direction=-1`) for **live 30-day downloads** and `pipeline_tag` model-type specialization (`text-generation`, `text-to-image`, `image-to-image`, `automatic-speech-recognition`, `text-to-speech`, `translation`, `feature-extraction`).
3. Compute the log-normalized **`hf_open_weight_export_score`** (`0.0`–`100.0`) relative to the global `#1` exporter.

---

## Copy-Pasteable Deep-Research Prompt

```text
You are an open-source AI ecosystem analyst for the World AI Observatory.
Evaluate [COUNTRY]'s open-weight AI export footprint on Hugging Face using strictly verifiable public API/Hub data (zero guessed numbers):

1. Flagship National Hugging Face Organizations:
   - List the top 5–10 verified Hugging Face organizations or labs headquartered in [COUNTRY] (e.g., sovereign LLM consortia, national research institutes, AI startups, open-weight model labs).
   - Provide exact `https://huggingface.co/<org>` URLs.

2. Live 30-Day Download Volume — Top Flagship Foundation Model vs. Most Downloaded Utility Model:
   - Distinguish clearly between:
     (a) **Top Flagship Foundation Model** (`top_flagship_model_id`): highest-impact generative foundation model (`text-generation`, `image-text-to-text`, `text-to-image`, `tabular-classification`, or sovereign speech/translation foundation model), and
     (b) **Most Downloaded Utility / CI Model (`30d`)** (`top_model_id`): highest raw 30-day downloads overall, which is often an embedding, encoder, or compact vision utility model pulled automatically in CI/RAG pipelines (e.g., `BAAI/bge-small-en-v1.5` or `microsoft/Florence-2-base`).
   - Report the top 3–5 models in each category with exact model IDs (`org/model-name`) and live 30-day download counts.
   - Note whether downloads are concentrated in a single breakout model or diversified across multiple independent labs.

3. Model-Type Specialization Mix (`pipeline_tag`):
   - Classify [COUNTRY]'s dominant open-weight export profile:
     - Foundation LLMs (`text-generation`)
     - Visual / Diffusion (`text-to-image`, `image-to-image`, `image-segmentation`)
     - Speech & Local-Language Audio (`automatic-speech-recognition`, `text-to-speech`, `translation`)
     - Embeddings / Retrieval / Tabular (`feature-extraction`, `fill-mask`, `tabular-classification`)
     - Quantized / Edge-CPU (`GGUF`, `ONNX`, sub-4B SLMs)

4. Score & Strategic Takeaway:
   - Cross-check against `data/hf-open-weight-exports-by-country.csv` (`hf_open_weight_export_score`, `0–100`) and summarize in 3 bullets what [COUNTRY] exports to the global developer ecosystem vs. where it remains a net importer of foreign open-weight models.
```
