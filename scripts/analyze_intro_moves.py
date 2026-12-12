#!/usr/bin/env python3
"""Describe introduction move order in the analysis notes (pure stdlib).

Input:  research/structure-maps/intro-moves.json (single-analyst move coding of notes that
        describe at least three ordered introduction moves) and research/corpus.json routes.
Output: research/measurements/intro-moves.json (deterministic; verify with --check)

Reported: move prevalence overall and by route group, opening and closing moves, the order
of gap and response, collapsed transitions, mean relative position of each move, the most
common collapsed sequences, and a label-permutation test of whether route groups differ in
each move's prevalence. Results describe what the notes record about 75 purposively chosen
papers; they are neither venue norms nor a template.
"""

from __future__ import annotations

import argparse
import collections
import json
import pathlib
import random
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
MOVES_JSON = ROOT / "research" / "structure-maps" / "intro-moves.json"
CORPUS_JSON = ROOT / "research" / "corpus.json"
DEFAULT_OUT = ROOT / "research" / "measurements" / "intro-moves.json"
ORDER = "HPGQRSMFCO"
SEED = 20261212
N_PERMUTATIONS = 9999
ROUTE_GROUPS = {
    "artifact": "systems_resources",
    "resource": "systems_resources",
    "quantitative": "empirical",
    "qualitative": "empirical",
    "design": "design_conceptual",
    "conceptual": "design_conceptual",
    "review": "review_method",
    "method": "review_method",
}
GROUP_ORDER = ["systems_resources", "empirical", "design_conceptual", "review_method"]


def collapse(seq: str) -> str:
    return "".join(ch for i, ch in enumerate(seq) if i == 0 or seq[i - 1] != ch)


def load() -> list[dict]:
    coded = json.loads(MOVES_JSON.read_text(encoding="utf-8"))
    routes = {}
    for entry in json.loads(CORPUS_JSON.read_text(encoding="utf-8")):
        routes[entry["id"].split("-", 1)[0]] = (entry["id"], entry["primary_writing_route"])
    papers = []
    seen = set()
    for item in coded["papers"]:
        pid = item["id"]
        if pid in seen:
            raise ValueError(f"Duplicate paper {pid}")
        seen.add(pid)
        if pid not in routes:
            raise ValueError(f"Unknown paper {pid}")
        bad = set(item["moves"]) - set(ORDER)
        if bad or len(item["moves"]) < 3:
            raise ValueError(f"Invalid moves for {pid}: {item['moves']}")
        full_id, route = routes[pid]
        papers.append({
            "id": full_id,
            "route": route,
            "group": ROUTE_GROUPS[route],
            "raw": item["moves"],
            "collapsed": collapse(item["moves"]),
            "source": item["source"],
        })
    return papers


def share(n: int, d: int) -> float:
    return round(n / d, 4) if d else 0.0


def prevalence(papers: list[dict]) -> dict[str, float]:
    return {m: share(sum(m in p["raw"] for p in papers), len(papers)) for m in ORDER}


def group_spread(papers: list[dict], groups: list[str], move: str) -> float:
    by = collections.defaultdict(list)
    for p, g in zip(papers, groups):
        by[g].append(move in p["raw"])
    rates = [sum(v) / len(v) for v in by.values()]
    return max(rates) - min(rates)


def permutation_tests(papers: list[dict]) -> dict:
    rng = random.Random(SEED)
    labels = [p["group"] for p in papers]
    observed = {m: group_spread(papers, labels, m) for m in ORDER}
    exceed = {m: 0 for m in ORDER}
    for _ in range(N_PERMUTATIONS):
        shuffled = labels[:]
        rng.shuffle(shuffled)
        for m in ORDER:
            if group_spread(papers, shuffled, m) >= observed[m] - 1e-12:
                exceed[m] += 1
    return {
        "statistic": "max minus min prevalence across the four route groups",
        "permutations": N_PERMUTATIONS,
        "seed": SEED,
        "moves": {m: {"spread": round(observed[m], 4), "p": round((exceed[m] + 1) / (N_PERMUTATIONS + 1), 4)} for m in ORDER},
        "caution": "Ten unadjusted tests on small groups; read p-values as screening, not confirmation.",
    }


def analyze() -> dict:
    papers = load()
    n = len(papers)
    by_group = {g: [p for p in papers if p["group"] == g] for g in GROUP_ORDER}
    first = collections.Counter(p["collapsed"][0] for p in papers)
    last = collections.Counter(p["collapsed"][-1] for p in papers)
    transitions = collections.Counter()
    for p in papers:
        for a, b in zip(p["collapsed"], p["collapsed"][1:]):
            transitions[a + b] += 1
    positions = collections.defaultdict(list)
    for p in papers:
        seq = p["collapsed"]
        for i, m in enumerate(seq):
            positions[m].append(i / (len(seq) - 1) if len(seq) > 1 else 0.0)
    both = [p for p in papers if "G" in p["raw"] and "R" in p["raw"]]
    gap_first = [p for p in both if p["raw"].index("G") < p["raw"].index("R")]
    with_c = [p for p in papers if "C" in p["raw"]]
    c_last = [p for p in with_c if p["collapsed"].rstrip("O").endswith("C")]
    evidence_preview = {g: share(sum(("M" in p["raw"]) or ("F" in p["raw"]) for p in v), len(v)) for g, v in by_group.items()}
    funnel = [p for p in papers if p["collapsed"].startswith("HG")]
    sequences = collections.Counter(p["collapsed"] for p in papers)
    return {
        "input": {
            "coding": "research/structure-maps/intro-moves.json",
            "routes": "research/corpus.json primary_writing_route",
            "note": "Single-analyst AI coding of note descriptions; not independently validated.",
        },
        "papers_coded": n,
        "by_group_n": {g: len(v) for g, v in by_group.items()},
        "by_route_n": dict(sorted(collections.Counter(p["route"] for p in papers).items())),
        "prevalence": {"all": prevalence(papers), **{g: prevalence(v) for g, v in by_group.items()}},
        "opening_move": {m: first[m] for m in ORDER if first[m]},
        "closing_move": {m: last[m] for m in ORDER if last[m]},
        "opens_with_territory_then_gap": {"n": len(funnel), "share": share(len(funnel), n)},
        "gap_before_response": {"papers_with_both": len(both), "gap_first": len(gap_first), "share": share(len(gap_first), len(both))},
        "contribution_closes": {"papers_with_contribution": len(with_c), "closing": len(c_last), "share": share(len(c_last), len(with_c))},
        "method_or_findings_preview_by_group": evidence_preview,
        "mean_relative_position": {m: round(sum(v) / len(v), 4) for m, v in sorted(positions.items(), key=lambda kv: ORDER.index(kv[0]))},
        "transitions": {k: v for k, v in sorted(transitions.items(), key=lambda kv: (-kv[1], kv[0]))},
        "top_sequences": [{"sequence": s, "papers": c} for s, c in sorted(sequences.items(), key=lambda kv: (-kv[1], kv[0]))[:8]],
        "distinct_sequences": len(sequences),
        "group_permutation": permutation_tests(papers),
        "papers": [{k: p[k] for k in ("id", "route", "group", "raw", "collapsed", "source")} for p in papers],
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Describe coded introduction moves.")
    parser.add_argument("--out", type=pathlib.Path, default=DEFAULT_OUT)
    parser.add_argument("--check", type=pathlib.Path, help="Verify a saved JSON file matches recomputation.")
    args = parser.parse_args()
    result = analyze()
    if args.check:
        if json.loads(args.check.read_text(encoding="utf-8")) != result:
            print(json.dumps({"status": "fail", "reason": "Recomputed intro-move analysis differs"}), file=sys.stderr)
            return 1
        print(json.dumps({"status": "pass", "papers": result["papers_coded"]}))
        return 0
    args.out.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({"status": "wrote", "papers": result["papers_coded"], "out": str(args.out)}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
