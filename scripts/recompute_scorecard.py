#!/usr/bin/env python3
"""
Re-Executable Agentic Verifiable Ranking — Standalone Recompute & Raw-Evidence Audit CLI
Zero external dependencies (Python 3.9+ standard library only).

Usage examples after forking this repository:
  python3 scripts/recompute_scorecard.py
  python3 scripts/recompute_scorecard.py --from-raw
  python3 scripts/recompute_scorecard.py --country DE --from-raw
  python3 scripts/recompute_scorecard.py --weights weights.json --top 25
"""
import argparse
import csv
import json
import math
from collections import defaultdict
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
DEFAULT_WEIGHTS = REPO_ROOT / "weights.json"
DEFAULT_SUB_CSV = REPO_ROOT / "data" / "global-ai-nations-subindicators.csv"
DEFAULT_RAW_CSV = REPO_ROOT / "data" / "raw-evidence-matrix.csv"


def normalize_raw_cell(raw_val: float, formula: str, low: float, high: float) -> float:
    if formula == "log":
        if raw_val <= 0 or high <= 0:
            return 0.0
        val = (math.log(1.0 + raw_val) / math.log(1.0 + high)) * 100.0
        return round(max(0.0, min(100.0, val)), 1)
    if formula == "inverted_linear":
        if high <= low:
            return 50.0
        pct = ((raw_val - low) / (high - low)) * 100.0
        val = 100.0 - max(0.0, min(100.0, pct))
        return round(max(5.0, min(98.0, val)), 1)
    # Default: bounded linear
    if high <= low:
        return 50.0
    val = ((raw_val - low) / (high - low)) * 100.0
    return round(max(0.0, min(100.0, val)), 1)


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
    ap = argparse.ArgumentParser(description="Recompute Global AI Nations Scorecard from raw physical evidence or 39 normalized sub-indicators.")
    ap.add_argument("--weights", type=Path, default=DEFAULT_WEIGHTS, help="Path to weights.json")
    ap.add_argument("--data", type=Path, default=DEFAULT_SUB_CSV, help="Path to 39-sub-indicator CSV")
    ap.add_argument("--raw", type=Path, default=DEFAULT_RAW_CSV, help="Path to raw-evidence-matrix.csv")
    ap.add_argument("--from-raw", action="store_true", help="Recompute 0-100%% sub-indicators directly from physical units in raw-evidence-matrix.csv")
    ap.add_argument("--country", type=str, default="", help="Optional ISO code (e.g. IT, DE, US, SG) for detailed raw-to-score audit")
    ap.add_argument("--top", type=int, default=200, help="Number of leaderboard rows to print")
    args = ap.parse_args()

    cfg = json.loads(args.weights.read_text(encoding="utf-8"))
    dims = cfg["dimensions"]
    w_sum = sum(d["weight"] for d in dims)
    if abs(w_sum - 1.0) > 1e-6:
        raise SystemExit(f"ERROR: Dimension weights sum to {w_sum:.4f}, expected 1.0000")

    raw_lookup: dict[tuple[str, str], dict] = {}
    if args.raw.exists():
        for rr in csv.DictReader(args.raw.open(encoding="utf-8")):
            raw_lookup[(rr["iso"], rr["sub_indicator"])] = rr

    rows = list(csv.DictReader(args.data.open(encoding="utf-8")))
    computed = []
    for r in rows:
        iso = r["iso"]
        sub_vals = {}
        for d in dims:
            for sc in d["sub_weights"]:
                if args.from_raw and (iso, sc) in raw_lookup:
                    cell = raw_lookup[(iso, sc)]
                    sub_vals[sc] = normalize_raw_cell(
                        float(cell["raw_value"]),
                        cell["formula_type"],
                        float(cell["anchor_low"]),
                        float(cell["anchor_high"]),
                    )
                else:
                    sub_vals[sc] = float(r[sc])

        d_scores = []
        for d in dims:
            sw = d["sub_weights"]
            d_val = round(sum(sub_vals[sc] * w for sc, w in sw.items()), 1)
            d_scores.append(d_val)
        tot = round(sum(d_scores[i] * dims[i]["weight"] for i in range(len(dims))), 1)
        computed.append({
            "iso": iso,
            "country": r["country"],
            "orig_rank": r["rank_2026"],
            "orig_score": float(r["total_score_2026"]),
            "intensity": float(r["per_capita_intensity_2026"]),
            "total": tot,
            "dims": d_scores,
            "subs": sub_vals,
            "tier": classify_tier(tot, iso, cfg["tier_thresholds"]),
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
        iso = target["iso"]
        print(f"=== {target['country']} ({iso}) — Re-Executed Primary-Evidence Score Audit ===")
        print(f"Rank: #{target['new_rank']} | Total Score: {target['total']:.1f}% | {target['tier']} | Per-Capita Intensity: {target['intensity']:.1f}%\n")
        for i, d in enumerate(dims):
            pts = target["dims"][i] * d["weight"]
            subs = ", ".join(f"{sc}={target['subs'][sc]:.1f}%" for sc in d["sub_weights"])
            print(f"  {d['id']} {d['name']:56s} : {target['dims'][i]:5.1f}% (x {d['weight']:.2f} = {pts:5.2f} pts) [{subs}]")
            if raw_lookup:
                for sc in d["sub_weights"]:
                    cell = raw_lookup.get((iso, sc))
                    if cell:
                        print(f"      - {sc} ({cell['indicator_name']}): raw={cell['raw_value']} {cell['unit']} -> {target['subs'][sc]:.1f}% | {cell['source_url']}")
        return

    print(f"{'NewRk':>5s} {'Orig':>5s} {'ISO':>4s}  {'Country':28s} {'Recomp':>7s} {'Stored':>7s} {'Delta':>6s}  {'Tier'}")
    print("-" * 88)
    max_delta = 0.0
    for c in computed[: args.top]:
        delta = c["total"] - c["orig_score"]
        max_delta = max(max_delta, abs(delta))
        print(f"{c['new_rank']:>5s} {c['orig_rank']:>5s} {c['iso']:>4s}  {c['country'][:28]:28s} {c['total']:6.1f}% {c['orig_score']:6.1f}% {delta:+5.1f}%  {c['tier']}")
    print("-" * 88)
    print(f"Verified {len(computed)} economies | Max absolute rounding delta: {max_delta:.2f} percentage points.")


if __name__ == "__main__":
    main()
