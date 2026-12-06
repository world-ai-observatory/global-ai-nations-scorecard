#!/usr/bin/env python3
"""
Re-Executable Agentic Verifiable Ranking — Standalone Recompute & Custom-Weight CLI
Zero external dependencies (Python 3.9+ standard library only).

Usage examples after forking this repository:
  python3 scripts/recompute_scorecard.py
  python3 scripts/recompute_scorecard.py --country IT
  python3 scripts/recompute_scorecard.py --weights my_custom_weights.json --top 25
"""
import argparse
import csv
import json
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
DEFAULT_WEIGHTS = REPO_ROOT / "weights.json"
DEFAULT_SUB_CSV = REPO_ROOT / "data" / "global-ai-nations-subindicators.csv"


def classify_tier(score: float, iso: str, thresholds: dict) -> str:
    if iso == "EU27":
        return "Bloc (Tier-2)"
    if score >= thresholds["tier_1_superpower"]:
        return "Tier 1: Superpower"
    if score >= thresholds["tier_2_major_power"]:
        return "Tier 2: Major Power"
    if score >= thresholds["tier_3_specialized_challenger"]:
        return "Tier 3: Challenger"
    if score >= thresholds["tier_4_rising_hub"]:
        return "Tier 4: Rising Hub"
    return "Tier 5: Emerging"


def main() -> None:
    ap = argparse.ArgumentParser(description="Recompute Global AI Nations Scorecard from 39 sub-indicators (extensible to any number of countries).")
    ap.add_argument("--weights", type=Path, default=DEFAULT_WEIGHTS, help="Path to weights.json")
    ap.add_argument("--data", type=Path, default=DEFAULT_SUB_CSV, help="Path to 39-sub-indicator CSV")
    ap.add_argument("--country", type=str, default="", help="Optional ISO code (e.g. IT, DE, US, SG) for detailed audit")
    ap.add_argument("--top", type=int, default=200, help="Number of leaderboard rows to print")
    args = ap.parse_args()

    cfg = json.loads(args.weights.read_text(encoding="utf-8"))
    dims = cfg["dimensions"]
    w_sum = sum(d["weight"] for d in dims)
    if abs(w_sum - 1.0) > 1e-6:
        raise SystemExit(f"ERROR: Dimension weights sum to {w_sum:.4f}, expected 1.0000")

    rows = list(csv.DictReader(args.data.open(encoding="utf-8")))
    computed = []
    for r in rows:
        d_scores = []
        for d in dims:
            sw = d["sub_weights"]
            d_val = round(sum(float(r[sc]) * w for sc, w in sw.items()), 1)
            d_scores.append(d_val)
        tot = round(sum(d_scores[i] * dims[i]["weight"] for i in range(len(dims))), 1)
        computed.append({
            "iso": r["iso"],
            "country": r["country"],
            "orig_rank": r["rank_2026"],
            "orig_score": float(r["total_score_2026"]),
            "intensity": float(r["per_capita_intensity_2026"]),
            "total": tot,
            "dims": d_scores,
            "tier": classify_tier(tot, r["iso"], cfg["tier_thresholds"]),
            "raw": r,
        })

    computed.sort(key=lambda x: (-x["total"], -x["intensity"]))
    rk = 1
    for c in computed:
        if c["iso"] == "EU27":
            c["new_rank"] = "Bloc"
        else:
            c["new_rank"] = str(rk)
            rk += 1

    if args.country:
        target = next((x for x in computed if x["iso"].upper() == args.country.upper()), None)
        if not target:
            raise SystemExit(f"ISO '{args.country}' not found.")
        print(f"=== {target['country']} ({target['iso']}) — Re-Executed Score Audit ===")
        print(f"Rank: #{target['new_rank']} | Total Score: {target['total']:.1f}% | {target['tier']} | Per-Capita Intensity: {target['intensity']:.1f}%\n")
        for i, d in enumerate(dims):
            pts = target["dims"][i] * d["weight"]
            subs = ", ".join(f"{sc}={float(target['raw'][sc]):.1f}%" for sc in d["sub_weights"])
            print(f"  {d['id']} {d['name']:56s} : {target['dims'][i]:5.1f}% (x {d['weight']:.2f} = {pts:5.2f} pts) [{subs}]")
        return

    print(f"{'Rank':>4s} | {'ISO':4s} | {'Country':28s} | {'Score':>6s} | {'Delta':>6s} | {'Intensity':>9s} | {'Classification Tier'}")
    print("-" * 92)
    for c in computed[: args.top]:
        delta = c["total"] - c["orig_score"]
        d_str = f"{delta:+.1f}" if abs(delta) >= 0.05 else "  0.0"
        print(f"{c['new_rank']:>4s} | {c['iso']:4s} | {c['country'][:28]:28s} | {c['total']:5.1f}% | {d_str:>6s} | {c['intensity']:8.1f}% | {c['tier']}")


if __name__ == "__main__":
    main()
