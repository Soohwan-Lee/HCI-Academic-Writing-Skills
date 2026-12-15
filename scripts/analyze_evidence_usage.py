#!/usr/bin/env python3
"""Map which corpus papers the installed skill actually cites (pure stdlib).

Scans skills/hci-academic-writing/**/*.md for paper IDs (P01-P135), excluding
references/corpus-index.md because it lists every paper by construction. Reports, per paper,
how many skill files cite it; per route, how many notes are cited at all; concentration of
citations; papers analyzed but never cited; and IDs that do not exist in research/corpus.json.

Output: research/measurements/evidence-usage.json (deterministic; verify with --check).
Counts describe the skill bundle's internal links, not paper quality or importance.
"""

from __future__ import annotations

import argparse
import collections
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
SKILL_DIR = ROOT / "skills" / "hci-academic-writing"
CORPUS_JSON = ROOT / "research" / "corpus.json"
DEFAULT_OUT = ROOT / "research" / "measurements" / "evidence-usage.json"
EXCLUDED = {"references/corpus-index.md"}
ID_RE = re.compile(r"\bP(\d{2,3})\b")
ROUTE_ORDER = ["artifact", "qualitative", "quantitative", "conceptual", "review", "design", "method", "resource"]


def gini(values: list[int]) -> float:
    xs = sorted(values)
    n = len(xs)
    total = sum(xs)
    if not n or not total:
        return 0.0
    return sum((2 * (i + 1) - n - 1) * x for i, x in enumerate(xs)) / (n * total)


def analyze() -> dict:
    rows = json.loads(CORPUS_JSON.read_text(encoding="utf-8"))
    by_short = {r["id"].split("-", 1)[0]: r for r in rows}

    files = sorted(p for p in SKILL_DIR.rglob("*.md") if len(p.suffixes) == 1 and p.relative_to(SKILL_DIR).as_posix() not in EXCLUDED)  # translations (*.ko.md) mirror the English files
    file_ids: dict[str, set[str]] = {}
    unknown: dict[str, list[str]] = collections.defaultdict(list)
    for path in files:
        rel = path.relative_to(SKILL_DIR).as_posix()
        found = set()
        for m in ID_RE.finditer(path.read_text(encoding="utf-8")):
            short = "P" + m.group(1)
            if short in by_short:
                found.add(short)
            elif short not in unknown[rel]:
                unknown[rel].append(short)
        file_ids[rel] = found

    cited_in: dict[str, list[str]] = collections.defaultdict(list)
    for rel, ids in file_ids.items():
        for short in ids:
            cited_in[short].append(rel)

    papers = []
    for short, r in sorted(by_short.items(), key=lambda kv: int(kv[0][1:])):
        papers.append({
            "id": r["id"],
            "route": r["primary_writing_route"],
            "venue": r["venue"],
            "award_verified": r["award"]["status"] != "unverified",
            "skill_files_citing": len(cited_in.get(short, [])),
            "files": sorted(cited_in.get(short, [])),
        })

    by_route = {}
    for route in ROUTE_ORDER:
        rp = [p for p in papers if p["route"] == route]
        cited = [p for p in rp if p["skill_files_citing"]]
        by_route[route] = {
            "notes": len(rp),
            "cited_in_skill": len(cited),
            "share_cited": round(len(cited) / len(rp), 4),
            "file_citations": sum(p["skill_files_citing"] for p in rp),
        }

    counts = [p["skill_files_citing"] for p in papers]
    cited = [p for p in papers if p["skill_files_citing"]]
    total_cites = sum(counts)
    top = sorted(papers, key=lambda p: (-p["skill_files_citing"], p["id"]))
    top10_share = sum(p["skill_files_citing"] for p in top[:10]) / total_cites if total_cites else 0.0

    def rate(flag: bool) -> dict:
        group = [p for p in papers if p["award_verified"] == flag]
        c = [p for p in group if p["skill_files_citing"]]
        return {"notes": len(group), "cited": len(c), "share_cited": round(len(c) / len(group), 4)}

    return {
        "status": (
            "Internal citation map of the skill bundle (corpus-index.md excluded). Describes which analyzed papers the "
            "skill relies on, not paper quality; a cited ID may appear briefly or as a central example."
        ),
        "files_scanned": sorted(file_ids),
        "papers_total": len(papers),
        "papers_cited": len(cited),
        "papers_never_cited": [p["id"] for p in papers if not p["skill_files_citing"]],
        "file_citations_total": total_cites,
        "top10_share_of_file_citations": round(top10_share, 4),
        "gini_file_citations": round(gini(counts), 4),
        "most_cited": [{"id": p["id"], "route": p["route"], "skill_files_citing": p["skill_files_citing"]} for p in top[:12]],
        "by_route": by_route,
        "by_award_status": {"verified_award": rate(True), "unverified": rate(False)},
        "per_file_distinct_papers": {rel: len(ids) for rel, ids in sorted(file_ids.items())},
        "unknown_ids": dict(sorted(unknown.items())),
        "papers": papers,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Map corpus papers cited by the skill bundle.")
    parser.add_argument("--out", type=pathlib.Path, default=DEFAULT_OUT)
    parser.add_argument("--check", type=pathlib.Path, help="Verify a saved JSON file matches recomputation.")
    args = parser.parse_args()
    result = analyze()
    if args.check:
        if json.loads(args.check.read_text(encoding="utf-8")) != result:
            print(json.dumps({"status": "fail", "reason": "Recomputed evidence usage differs"}), file=sys.stderr)
            return 1
        print(json.dumps({"status": "pass", "papers_cited": result["papers_cited"]}))
        return 0
    args.out.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({"status": "wrote", "papers_cited": result["papers_cited"], "out": str(args.out)}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
