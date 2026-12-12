#!/usr/bin/env python3
"""Compare the coded section spines of the S01-S20 structure maps (pure stdlib).

Input:  research/structure-maps/spines.json (single-analyst functional role coding)
Output: research/measurements/structure-spines.json (deterministic; verify with --check)

Each map's top-level sections are coded O/L/M/A/F/D/C. Consecutive repeats are collapsed
so that, for example, three findings sections and one findings section share a spine. The
script reports normalized edit distances between collapsed spines, distance to a plain
O-L-M-F-D-C sequence, nearest neighbours, a within- vs between-family permutation test and
simple structural features. The results describe 20 purposively chosen maps and the coding
choices in spines.json; they are not venue frequencies or recommended templates.
"""

from __future__ import annotations

import argparse
import itertools
import json
import pathlib
import random
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
SPINES_JSON = ROOT / "research" / "structure-maps" / "spines.json"
DEFAULT_OUT = ROOT / "research" / "measurements" / "structure-spines.json"
TEMPLATE = "OLMFDC"
SEED = 20261212
N_PERMUTATIONS = 9999


def collapse(seq: str) -> str:
    return "".join(ch for i, ch in enumerate(seq) if i == 0 or seq[i - 1] != ch)


def levenshtein(a: str, b: str) -> int:
    prev = list(range(len(b) + 1))
    for i, ca in enumerate(a, 1):
        cur = [i]
        for j, cb in enumerate(b, 1):
            cur.append(min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + (ca != cb)))
        prev = cur
    return prev[-1]


def norm_dist(a: str, b: str) -> float:
    return levenshtein(a, b) / max(len(a), len(b))


def family_test(ids: list[str], families: list[str], dist: dict) -> dict:
    """Mean distance for same-family vs different-family pairs; labels permuted among maps."""
    pairs = list(itertools.combinations(range(len(ids)), 2))

    def stat(labels: list[str]) -> tuple[float, float]:
        within = [dist[ids[i]][ids[j]] for i, j in pairs if labels[i] == labels[j]]
        between = [dist[ids[i]][ids[j]] for i, j in pairs if labels[i] != labels[j]]
        return sum(within) / len(within), sum(between) / len(between)

    w_obs, b_obs = stat(families)
    diff_obs = b_obs - w_obs
    rng = random.Random(SEED)
    perm = families[:]
    hits = 0
    for _ in range(N_PERMUTATIONS):
        rng.shuffle(perm)
        w, b = stat(perm)
        if b - w >= diff_obs - 1e-12:
            hits += 1
    return {
        "family_assignment": "primary family per map (S15 counted under empirical_comparison only)",
        "mean_within_family_distance": round(w_obs, 4),
        "mean_between_family_distance": round(b_obs, 4),
        "difference": round(diff_obs, 4),
        "n_permutations": N_PERMUTATIONS,
        "permutation_p_value": round((1 + hits) / (1 + N_PERMUTATIONS), 4),
    }


def analyze() -> dict:
    data = json.loads(SPINES_JSON.read_text(encoding="utf-8"))
    roles = data["roles"]
    maps = data["maps"]
    if len(maps) != 20:
        raise ValueError(f"Expected 20 coded maps, found {len(maps)}")
    for m in maps:
        for name, role in m["sections"]:
            if role not in roles:
                raise ValueError(f"{m['id']}: unknown role {role!r} for {name!r}")

    ids = [m["id"] for m in maps]
    seq = {m["id"]: "".join(r for _, r in m["sections"]) for m in maps}
    spine = {k: collapse(v) for k, v in seq.items()}
    dist = {a: {b: round(norm_dist(spine[a], spine[b]), 4) for b in ids} for a in ids}

    per_map = []
    for m in maps:
        k = m["id"]
        others = sorted((dist[k][o], o) for o in ids if o != k)
        best = others[0][0]
        s = spine[k]
        first_m = s.find("M")
        first_a = s.find("A")
        per_map.append({
            "id": k,
            "paper": m["paper"],
            "family": m["family"],
            "sections": len(m["sections"]),
            "sequence": seq[k],
            "collapsed_spine": s,
            "distance_to_OLMFDC": round(norm_dist(s, TEMPLATE), 4),
            "nearest": [o for d, o in others if d == best],
            "nearest_distance": best,
            "features": {
                "standalone_literature": "L" in s,
                "method_section": "M" in s,
                "findings_section": "F" in s,
                "artifact_or_concept_section": "A" in s,
                "contribution_object_before_method_or_no_method": first_a >= 0 and (first_m < 0 or first_a < first_m),
                "multiple_findings_sections": seq[k].count("F") > 1,
                "discussion_sections": seq[k].count("D"),
            },
        })

    summary = {
        "maps_matching_OLMFDC_exactly": [p["id"] for p in per_map if p["collapsed_spine"] == TEMPLATE],
        "maps_without_standalone_literature": [p["id"] for p in per_map if not p["features"]["standalone_literature"]],
        "maps_without_method_section": [p["id"] for p in per_map if not p["features"]["method_section"]],
        "maps_without_findings_section": [p["id"] for p in per_map if not p["features"]["findings_section"]],
        "maps_with_contribution_object_before_method_or_no_method": [
            p["id"] for p in per_map if p["features"]["contribution_object_before_method_or_no_method"]
        ],
        "maps_with_multiple_findings_sections": [p["id"] for p in per_map if p["features"]["multiple_findings_sections"]],
        "maps_with_two_or_more_discussion_sections": [p["id"] for p in per_map if p["features"]["discussion_sections"] >= 2],
        "mean_distance_to_OLMFDC": round(sum(p["distance_to_OLMFDC"] for p in per_map) / len(per_map), 4),
        "role_presence_counts": {r: sum(r in p["collapsed_spine"] for p in per_map) for r in roles},
    }
    return {
        "status": (
            "Comparison of 20 coded section spines from purposively selected structure maps. Distances depend on the "
            "single-analyst role coding in research/structure-maps/spines.json; they are not venue frequencies or templates."
        ),
        "roles": roles,
        "template": TEMPLATE,
        "distance": "Levenshtein distance between collapsed spines divided by the longer spine length",
        "maps": per_map,
        "distance_matrix": {"ids": ids, "values": [[dist[a][b] for b in ids] for a in ids]},
        "family_test": family_test(ids, [m["family"] for m in maps], dist),
        "summary": summary,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Compare coded S01-S20 section spines.")
    parser.add_argument("--out", type=pathlib.Path, default=DEFAULT_OUT)
    parser.add_argument("--check", type=pathlib.Path, help="Verify a saved JSON file matches recomputation.")
    args = parser.parse_args()
    result = analyze()
    if args.check:
        if json.loads(args.check.read_text(encoding="utf-8")) != result:
            print(json.dumps({"status": "fail", "reason": "Recomputed spine analysis differs"}), file=sys.stderr)
            return 1
        print(json.dumps({"status": "pass", "maps": len(result["maps"])}))
        return 0
    args.out.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({"status": "wrote", "maps": len(result["maps"]), "out": str(args.out)}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
