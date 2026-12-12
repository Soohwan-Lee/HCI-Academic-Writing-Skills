#!/usr/bin/env python3
"""Compute AI-to-AI inter-coder reliability (Cohen's kappa) for structure-map and intro codings.

Primary coder (existing files, left untouched):
- research/structure-maps/spines.json
- research/structure-maps/flows.json
- research/structure-maps/intro-moves.json

Independent blind second coder (coded from stripped raw S01-S20 maps and P01-P135 notes):
- research/structure-maps/second-coder.json

Output:
- research/measurements/intercoder-reliability.json (deterministic; verify with --check)

Important epistemic boundary:
This compares two independent AI coders (Claude Opus 5.5 vs. Gemini 4 Carbon High) applying
the written codebooks without cross-file leakage. It tests codebook operationalizability and
exposes selection/condensation sensitivity; it is NOT human inter-rater validation.
Pure Python 3.9+ stdlib.
"""

from __future__ import annotations

import argparse
import collections
import itertools
import json
import math
import pathlib
import random
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
MAPS_DIR = ROOT / "research" / "structure-maps"
CORPUS_JSON = ROOT / "research" / "corpus.json"
SPINES_JSON = MAPS_DIR / "spines.json"
FLOWS_JSON = MAPS_DIR / "flows.json"
MOVES_JSON = MAPS_DIR / "intro-moves.json"
SECOND_JSON = MAPS_DIR / "second-coder.json"
DEFAULT_OUT = ROOT / "research" / "measurements" / "intercoder-reliability.json"

ROLES = ["O", "L", "M", "A", "F", "D", "C"]
MOVES = ["H", "P", "G", "Q", "R", "S", "M", "F", "C", "O"]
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
    return levenshtein(a, b) / max(len(a), len(b), 1)


def cohens_kappa(y1: list, y2: list, labels: list) -> dict:
    """Exact unweighted multi-class or binary Cohen's kappa with Fleiss-Cohen-Everitt SE."""
    if len(y1) != len(y2) or not y1:
        raise ValueError("Paired sequences must be non-empty and equal length")
    n = len(y1)
    idx = {lab: i for i, lab in enumerate(labels)}
    k = len(labels)
    mat = [[0] * k for _ in range(k)]
    for a, b in zip(y1, y2):
        mat[idx[a]][idx[b]] += 1

    p = [[mat[i][j] / n for j in range(k)] for i in range(k)]
    p_row = [sum(p[i]) for i in range(k)]
    p_col = [sum(p[i][j] for i in range(k)) for j in range(k)]
    po = sum(p[i][i] for i in range(k))
    pe = sum(p_row[i] * p_col[i] for i in range(k))

    if abs(1.0 - pe) < 1e-12:
        kappa = 1.0
        se = 0.0
    else:
        kappa = (po - pe) / (1.0 - pe)
        # Fleiss, Cohen & Everitt (1969) large-sample variance of unweighted kappa
        term1 = sum(p[i][i] * ((1.0 - pe) - (p_row[i] + p_col[i]) * (1.0 - po)) ** 2 for i in range(k))
        term2 = ((1.0 - po) ** 2) * sum(
            p[i][j] * (p_col[i] + p_row[j]) ** 2
            for i in range(k)
            for j in range(k)
            if i != j
        )
        term3 = (po * pe - 2.0 * pe + po) ** 2
        var = max(0.0, (term1 + term2 - term3) / (n * (1.0 - pe) ** 4))
        se = math.sqrt(var)

    return {
        "n": n,
        "observed_agreement": round(po, 4),
        "expected_agreement": round(pe, 4),
        "kappa": round(kappa, 4),
        "se": round(se, 4),
        "ci95": [round(max(-1.0, kappa - 1.96 * se), 4), round(min(1.0, kappa + 1.96 * se), 4)],
        "exact_matches": sum(a == b for a, b in zip(y1, y2)),
    }


def confusion_dict(y1: list[str], y2: list[str], labels: list[str]) -> dict:
    idx = {lab: i for i, lab in enumerate(labels)}
    mat = [[0] * len(labels) for _ in labels]
    for a, b in zip(y1, y2):
        mat[idx[a]][idx[b]] += 1
    return {"labels": labels, "rows_primary_cols_second": mat}


def family_perm_p(ids: list[str], families: list[str], spines: dict[str, str]) -> dict:
    pairs = list(itertools.combinations(range(len(ids)), 2))
    dist = {a: {b: norm_dist(spines[a], spines[b]) for b in ids} for a in ids}

    def stat(lbls: list[str]) -> tuple[float, float]:
        within = [dist[ids[i]][ids[j]] for i, j in pairs if lbls[i] == lbls[j]]
        between = [dist[ids[i]][ids[j]] for i, j in pairs if lbls[i] != lbls[j]]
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
        "mean_within_family_distance": round(w_obs, 4),
        "mean_between_family_distance": round(b_obs, 4),
        "permutation_p_value": round((1 + hits) / (1 + N_PERMUTATIONS), 4),
    }


def analyze_spines(sp1_maps: list[dict], sp2_maps: list[dict]) -> dict:
    sp2_by_id = {m["id"]: m for m in sp2_maps}
    seg_matches = 0
    y1, y2 = [], []
    disagreements = []
    collapsed_exact = 0
    collapsed_dists = []
    c2_spines = {}

    for m1 in sp1_maps:
        mid = m1["id"]
        m2 = sp2_by_id[mid]
        if len(m1["sections"]) != len(m2["sections"]):
            raise ValueError(f"{mid}: section count mismatch {len(m1['sections'])} vs {len(m2['sections'])}")
        seg_matches += 1
        s1 = "".join(r for _, r in m1["sections"])
        s2 = "".join(r for _, r in m2["sections"])
        c1, c2 = collapse(s1), collapse(s2)
        c2_spines[mid] = c2
        if c1 == c2:
            collapsed_exact += 1
        collapsed_dists.append(norm_dist(c1, c2))
        for idx, ((h1, r1), (h2, r2)) in enumerate(zip(m1["sections"], m2["sections"]), 1):
            y1.append(r1)
            y2.append(r2)
            if r1 != r2:
                disagreements.append({
                    "map": mid,
                    "section_index": idx,
                    "primary_heading": h1,
                    "second_heading": h2,
                    "primary_role": r1,
                    "second_role": r2,
                })

    ids = [m["id"] for m in sp1_maps]
    families = [m["family"] for m in sp1_maps]
    return {
        "unit": "top-level body sections across S01-S20 (acknowledgments, references and appendices omitted)",
        "maps_with_identical_section_count": seg_matches,
        "maps_total": len(sp1_maps),
        "sections_total": len(y1),
        "multiclass_7role_kappa": cohens_kappa(y1, y2, ROLES),
        "per_role_binary_kappa": {
            r: cohens_kappa([x == r for x in y1], [x == r for x in y2], [True, False])
            for r in ROLES
        },
        "confusion": confusion_dict(y1, y2, ROLES),
        "collapsed_spine_exact_matches": collapsed_exact,
        "mean_collapsed_spine_edit_distance": round(sum(collapsed_dists) / len(collapsed_dists), 4),
        "second_coder_replication": {
            "maps_matching_OLMFDC_exactly": [mid for mid in ids if c2_spines[mid] == "OLMFDC"],
            "family_test_under_second_coder": family_perm_p(ids, families, c2_spines),
        },
        "disagreements": disagreements,
    }


def analyze_flows(fl1_maps: list[dict], fl2_fixed: list[dict], fl2_e2e: list[dict]) -> dict:
    fix_by_id = {m["id"]: m for m in fl2_fixed}
    e2e_by_id = {m["id"]: m for m in fl2_e2e}

    fy1, fy2 = [], []
    f_dis = []
    for m1 in fl1_maps:
        mid = m1["id"]
        m2 = fix_by_id[mid]
        for idx, ((en1, _, r1), (en2, r2)) in enumerate(zip(m1["nodes"], m2["nodes"]), 1):
            if en1 != en2:
                raise ValueError(f"{mid} node {idx} label mismatch: {en1!r} vs {en2!r}")
            fy1.append(r1)
            fy2.append(r2)
            if r1 != r2:
                f_dis.append({"map": mid, "node_index": idx, "step": en1, "primary_role": r1, "second_role": r2})

    pres1, pres2 = [], []
    open1, open2, close1, close2 = [], [], [], []
    e2e_dists = []
    e2e_no_o_dists = []
    for m1 in fl1_maps:
        mid = m1["id"]
        m2 = e2e_by_id[mid]
        s1 = "".join(n[2] for n in m1["nodes"])
        s2 = "".join(n[1] for n in m2["nodes"])
        c1, c2 = collapse(s1), collapse(s2)
        e2e_dists.append(norm_dist(c1, c2))
        e2e_no_o_dists.append(norm_dist(c1.lstrip("O") or c1, c2.lstrip("O") or c2))
        open1.append(s1[0])
        open2.append(s2[0])
        close1.append(s1[-1])
        close2.append(s2[-1])
        for r in ROLES:
            pres1.append(r in s1)
            pres2.append(r in s2)

    return {
        "fixed_nodes": {
            "unit": "106 unlabeled step descriptions from flows.json coded independently into O/L/M/A/F/D/C",
            "multiclass_7role_kappa": cohens_kappa(fy1, fy2, ROLES),
            "per_role_binary_kappa": {
                r: cohens_kappa([x == r for x in fy1], [x == r for x in fy2], [True, False])
                for r in ROLES
                if any(x == r for x in fy1 + fy2)
            },
            "confusion": confusion_dict(fy1, fy2, ROLES),
            "disagreements": f_dis,
        },
        "end_to_end_condensation": {
            "unit": "independent 4-6 step flow condensation from stripped raw S01-S20 maps (primary 106 nodes vs second 112 nodes)",
            "role_presence_binary_kappa_20x7": cohens_kappa(pres1, pres2, [True, False]),
            "opening_step_role_kappa": cohens_kappa(open1, open2, ROLES),
            "closing_step_role_kappa": cohens_kappa(close1, close2, ROLES),
            "mean_collapsed_flow_edit_distance": round(sum(e2e_dists) / len(e2e_dists), 4),
            "mean_collapsed_flow_edit_distance_after_dropping_leading_O": round(sum(e2e_no_o_dists) / len(e2e_no_o_dists), 4),
            "editorial_convention_note": (
                "Primary coder omitted Opening (O) in 17/20 condensed flows to begin at the distinguishing body move, "
                "whereas blind second coder opened all 20 condensed flows with Opening (O). Stripping leading O lowers "
                "mean collapsed flow edit distance accordingly."
            ),
        },
    }


def intro_regularities(entries: list[dict], routes: dict[str, str]) -> dict:
    both = [p for p in entries if "G" in p["moves"] and "R" in p["moves"]]
    gap_first = [p for p in both if p["moves"].index("G") < p["moves"].index("R")]
    with_c = [p for p in entries if "C" in p["moves"]]
    c_closes = [p for p in with_c if collapse(p["moves"]).rstrip("O").endswith("C")]
    by_group = collections.defaultdict(list)
    for p in entries:
        g = ROUTE_GROUPS[routes[p["id"]]]
        by_group[g].append(("M" in p["moves"]) or ("F" in p["moves"]))
    preview = {g: round(sum(vals) / len(vals), 4) for g, vals in sorted(by_group.items())}
    distinct = len({collapse(p["moves"]) for p in entries})
    return {
        "n": len(entries),
        "distinct_collapsed_orders": distinct,
        "gap_before_response": {
            "papers_with_both": len(both),
            "gap_first": len(gap_first),
            "share": round(len(gap_first) / len(both), 4) if both else 0.0,
        },
        "contribution_closes": {
            "papers_with_contribution": len(with_c),
            "closing": len(c_closes),
            "share": round(len(c_closes) / len(with_c), 4) if with_c else 0.0,
        },
        "method_or_findings_preview_by_group": preview,
    }


def analyze_intros(im1_papers: list[dict], im2_papers: list[dict], routes: dict[str, str]) -> dict:
    im1 = {p["id"]: p for p in im1_papers}
    im2 = {p["id"]: p for p in im2_papers}
    all_ids = sorted(im2.keys(), key=lambda x: int(x[1:]))

    inc1 = [pid in im1 for pid in all_ids]
    inc2 = [im2[pid]["eligible_ge3_ordered"] for pid in all_ids]
    inc_table = collections.Counter(zip(inc1, inc2))

    shared_ids = sorted(im1.keys(), key=lambda x: int(x[1:]))
    pool1, pool2 = [], []
    per_move = {}
    for mv in MOVES:
        b1 = [mv in im1[pid]["moves"] for pid in shared_ids]
        b2 = [mv in im2[pid]["moves"] for pid in shared_ids]
        pool1.extend(b1)
        pool2.extend(b2)
        per_move[mv] = cohens_kappa(b1, b2, [True, False])

    open1 = [collapse(im1[pid]["moves"])[0] for pid in shared_ids]
    open2 = [collapse(im2[pid]["moves"])[0] for pid in shared_ids]
    close1 = [collapse(im1[pid]["moves"])[-1] for pid in shared_ids]
    close2 = [collapse(im2[pid]["moves"])[-1] for pid in shared_ids]
    seq_dists = [norm_dist(collapse(im1[pid]["moves"]), collapse(im2[pid]["moves"])) for pid in shared_ids]

    return {
        "inclusion_across_128_notes": {
            "binary_kappa": cohens_kappa(inc1, inc2, [True, False]),
            "contingency": {
                "both_included": inc_table[(True, True)],
                "primary_only": inc_table[(True, False)],
                "second_only": inc_table[(False, True)],
                "both_excluded": inc_table[(False, False)],
            },
            "finding": (
                "Blind second coder judged all 75/75 of primary coder's notes eligible plus 50 additional notes "
                "(125/128 total) where >=3 ordered introduction moves are described inside narrative prose paragraphs "
                "rather than standalone step lists (e.g. P01, P05, P08, P09). Low inclusion kappa reflects primary "
                "coder's stricter note-selection threshold rather than disagreement on the 75 coded notes."
            ),
        },
        "shared_75_notes": {
            "pooled_move_presence_binary_kappa_75x10": cohens_kappa(pool1, pool2, [True, False]),
            "per_move_presence_kappa": per_move,
            "opening_move_10class_kappa": cohens_kappa(open1, open2, MOVES),
            "closing_move_10class_kappa": cohens_kappa(close1, close2, MOVES),
            "exact_collapsed_sequence_matches": sum(
                collapse(im1[pid]["moves"]) == collapse(im2[pid]["moves"]) for pid in shared_ids
            ),
            "mean_collapsed_sequence_edit_distance": round(sum(seq_dists) / len(seq_dists), 4),
        },
        "substantive_replication": {
            "primary_coder_75": intro_regularities([im1[pid] for pid in shared_ids], routes),
            "second_coder_on_shared_75": intro_regularities([im2[pid] for pid in shared_ids], routes),
            "second_coder_on_all_125_eligible": intro_regularities(
                [im2[pid] for pid in all_ids if im2[pid]["eligible_ge3_ordered"]], routes
            ),
        },
    }


def analyze() -> dict:
    routes = {
        row["id"].split("-", 1)[0]: row["primary_writing_route"]
        for row in json.loads(CORPUS_JSON.read_text(encoding="utf-8"))
    }
    sp1 = json.loads(SPINES_JSON.read_text(encoding="utf-8"))["maps"]
    fl1 = json.loads(FLOWS_JSON.read_text(encoding="utf-8"))["maps"]
    im1 = json.loads(MOVES_JSON.read_text(encoding="utf-8"))["papers"]
    sec = json.loads(SECOND_JSON.read_text(encoding="utf-8"))

    return {
        "status": (
            "AI-to-AI inter-coder reliability check (Claude Opus 5.5 vs. blind Gemini 4 Carbon High). "
            "Existing primary files (spines.json, flows.json, intro-moves.json) were left unmodified and unseen by "
            "the second coder. This measures codebook consistency between two AI models, NOT human validation."
        ),
        "coders": {
            "primary": sec["primary_coder"],
            "second": sec["second_coder"],
            "human_validated": False,
        },
        "spines": analyze_spines(sp1, sec["spines"]),
        "flows": analyze_flows(fl1, sec["flows_fixed_nodes"], sec["flows_end_to_end"]),
        "intro_moves": analyze_intros(im1, sec["intro_moves"], routes),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Compute AI-to-AI inter-coder reliability (Cohen's kappa).")
    parser.add_argument("--out", type=pathlib.Path, default=DEFAULT_OUT)
    parser.add_argument("--check", type=pathlib.Path, help="Verify saved JSON matches recomputation.")
    args = parser.parse_args()

    result = analyze()
    if args.check:
        if json.loads(args.check.read_text(encoding="utf-8")) != result:
            print(json.dumps({"status": "fail", "reason": "Recomputed inter-coder reliability differs"}), file=sys.stderr)
            return 1
        print(json.dumps({
            "status": "pass",
            "spine_kappa": result["spines"]["multiclass_7role_kappa"]["kappa"],
            "flow_fixed_kappa": result["flows"]["fixed_nodes"]["multiclass_7role_kappa"]["kappa"],
            "intro_move_presence_kappa": result["intro_moves"]["shared_75_notes"]["pooled_move_presence_binary_kappa_75x10"]["kappa"],
        }))
        return 0

    args.out.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    rel = args.out.resolve().relative_to(ROOT) if args.out.resolve().is_relative_to(ROOT) else args.out
    print(json.dumps({"status": "wrote", "out": str(rel)}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
