#!/usr/bin/env python3
"""
Fetches unbiased year-by-year (2010–2025) peer-reviewed & preprint publication counts
from the public OpenAlex REST API (https://api.openalex.org) across all major AI techniques,
so we can inspect the real empirical growth curves without preconceptions or bias.
"""
import json
import time
import urllib.parse
import urllib.request
from pathlib import Path

OUT_JSON = Path(__file__).resolve().parents[1] / "data" / "telemetry" / "openalex-ai-techniques-2010-2025.json"
HEADERS = {
    "User-Agent": "WorldAIObservatory-EmpiricalAudit/1.0 (mailto:research@iunera.com)",
    "Accept": "application/json",
}


def get_json(url: str) -> dict:
    req = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=25) as resp:
        return json.loads(resp.read().decode("utf-8"))


def query_yearly_counts(filter_expr: str) -> dict[int, int]:
    params = urllib.parse.urlencode(
        {
            "filter": f"{filter_expr},publication_year:2010-2025",
            "group_by": "publication_year",
        }
    )
    url = f"https://api.openalex.org/works?{params}"
    data = get_json(url)
    counts = {yr: 0 for yr in range(2010, 2026)}
    for item in data.get("group_by", []):
        try:
            yr = int(item["key"])
            if 2010 <= yr <= 2025:
                counts[yr] = int(item["count"])
        except (KeyError, ValueError):
            pass
    return counts


def find_topics(query: str) -> list[tuple[str, str, int]]:
    params = urllib.parse.urlencode({"search": query, "per_page": 5})
    data = get_json(f"https://api.openalex.org/topics?{params}")
    out = []
    for r in data.get("results", []):
        out.append((r["id"].split("/")[-1], r["display_name"], r.get("works_count", 0)))
    return out


def main() -> None:
    topic_queries = [
        "natural language processing",
        "large language model",
        "computer vision",
        "robotics",
        "automated theorem proving formal verification",
        "ontology knowledge graph semantic web",
        "time series forecasting",
        "combinatorial optimization integer programming",
        "causal inference",
    ]
    discovered = {}
    print("=== Discovering OpenAlex Canonical Topic IDs ===")
    for q in topic_queries:
        res = find_topics(q)
        discovered[q] = res
        print(f"  {q}: {res[:3]}")
        time.sleep(0.15)

    # Also query exact reproducible title_and_abstract + Computer Science (fields.id:17) curves
    # AND canonical OpenAlex topic curves so we can cross-check both!
    cs_queries = {
        "llms_generative_nlp": 'primary_topic.field.id:fields/17,title_and_abstract.search:"large language model" OR "large language models" OR "LLM" OR "GPT" OR "instruction tuning" OR "chain-of-thought"',
        "traditional_and_all_nlp": 'primary_topic.field.id:fields/17,title_and_abstract.search:"natural language processing" OR "named entity recognition" OR "machine translation" OR "language model" OR "large language model"',
        "computer_vision": 'primary_topic.field.id:fields/17,title_and_abstract.search:"computer vision" OR "object detection" OR "image segmentation" OR "convolutional neural"',
        "robotics_control": 'primary_topic.field.id:fields/17,title_and_abstract.search:"robotic" OR "autonomous robot" OR "motion planning" OR "SLAM"',
        "symbolic_formal_verification": 'primary_topic.field.id:fields/17,title_and_abstract.search:"formal verification" OR "theorem proving" OR "model checking" OR "SAT solver" OR "SMT solver" OR "answer set programming"',
        "ontologies_knowledge_graphs": 'primary_topic.field.id:fields/17,title_and_abstract.search:"ontology" OR "knowledge graph" OR "semantic web" OR "description logic"',
        "timeseries_stream_tabular": 'primary_topic.field.id:fields/17,title_and_abstract.search:"time series forecasting" OR "concept drift" OR "gradient boosting" OR "tabular data"',
        "combinatorial_optimization": 'primary_topic.field.id:fields/17,title_and_abstract.search:"combinatorial optimization" OR "integer linear programming" OR "constraint programming" OR "vehicle routing"',
        "causal_inference": 'primary_topic.field.id:fields/17,title_and_abstract.search:"causal inference" OR "structural causal model" OR "causal discovery"',
    }

    series = {}
    print("\n=== Querying Year-by-Year Counts (2010–2025) ===")
    for key, fexpr in cs_queries.items():
        c = query_yearly_counts(fexpr)
        series[key] = c
        print(f"  {key}: 2010={c[2010]:,}, 2015={c[2015]:,}, 2019={c[2019]:,}, 2022={c[2022]:,}, 2023={c[2023]:,}, 2024={c[2024]:,}, 2025={c[2025]:,}")
        time.sleep(0.2)

    payload = {"discovered_topics": discovered, "yearly_series_cs": series}
    OUT_JSON.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    print(f"\nSaved empirical data to {OUT_JSON}")


if __name__ == "__main__":
    main()
