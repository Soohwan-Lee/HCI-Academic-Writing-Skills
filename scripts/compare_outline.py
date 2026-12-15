#!/usr/bin/env python3
"""Compare a LaTeX manuscript's top-level outline with the S01-S20 structure maps.

Usage:
    python3 scripts/compare_outline.py path/to/main.tex
    python3 scripts/compare_outline.py sub/MAIN.tex --project-dir .
    python3 scripts/compare_outline.py main.tex --roles OLAMFDC   # override inferred roles
    python3 scripts/compare_outline.py main.tex --json

The script reads \\section and IEEE VGTC \\firstsection headings (following \\input and
\\include inside the project), stops at \\appendix, \\backmatter or bibliography commands,
infers a functional role for each from its title (O opening, L literature, M method,
A contribution object, F findings/evaluation, D discussion, C conclusion), collapses repeats
and ranks the S01-S20 maps by normalized edit distance to that spine. For the closest maps
it prints their argument flow and where the orders differ.

The result is a conversation starter, not a verdict: role inference is keyword-based, the
maps are twenty purposively chosen papers, and a nearby map shows one possible arrangement,
not a required one. Pure stdlib; Python 3.9+.
"""

from __future__ import annotations

import argparse
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
SPINES_JSON = ROOT / "research" / "structure-maps" / "spines.json"
FLOWS_JSON = ROOT / "research" / "structure-maps" / "flows.json"
ROLE_NAMES = {
    "O": "opening", "L": "literature", "M": "method", "A": "contribution object",
    "F": "findings/evaluation", "D": "discussion", "C": "conclusion",
}
SKIP = re.compile(
    r"acknowledg|references|bibliograph|appendix|appendices|supplementa"
    r"|disclosure|\b(?:ai|genai|generative ai|llm)\b.*\b(?:use|usage)\b|ethics.*statement|ethics and data"
    r"|author contributions?|^funding$|data availability|conflicts? of interest|competing interests",
    re.I,
)
ROLE_RULES = [
    ("O", re.compile(r"\bintroduction\b|^motivation$", re.I)),
    ("C", re.compile(r"\bconclu|closing remarks|final remarks", re.I)),
    ("D", re.compile(r"discussion|implication|limitation|future work|lessons|reflection|recommendation|provocation|design consideration", re.I)),
    ("L", re.compile(r"related work|related research|background|literature|prior work|theoretical|foundation|research site|context", re.I)),
    ("M", re.compile(r"method|(?:study|experiment(?:al)?|evaluation)\s+(?:design|setup|overview)|estimands?|procedure|participants|data collection|formative|need[- ]finding|research design|positionality|corpus|protocol|ideation|co-?design|design process|design workshop", re.I)),
    ("F", re.compile(r"result|finding|evaluation|\bexperiments?\b|\bstud(?:y|ies)\b|validation|performance|benchmark|analysis|statistic", re.I)),
    ("A", re.compile(r"system|design|implementation|architecture|interface|toolkit|prototype|dataset|framework|model|technique|algorithm|concept|overview|pipeline|scenario|walkthrough", re.I)),
]
SECTION = re.compile(r"\\(?:first)?section\*?\s*(?:\[[^\]]*\])?\s*\{")
INCLUDE = re.compile(r"\\(?:input|include)\s*\{([^}]+)\}")
BACKMATTER_START = re.compile(
    r"\\(?:appendix|backmatter|printbibliography)\b"
    r"|\\begin\s*\{(?:appendices|thebibliography)\}"
    r"|\\bibliography\s*\{"
)
BARE_STUDY = re.compile(
    r"^(?:user\s+|empirical\s+|experimental\s+|pilot\s+|controlled\s+)?(?:stud(?:y|ies)|experiments?)$",
    re.I,
)
RESULTS_HEADING = re.compile(r"\b(?:results?|findings?)\b", re.I)


def strip_comments(text: str) -> str:
    return "\n".join(re.sub(r"(?<!\\)%.*", "", line) for line in text.splitlines())


def read_braced(text: str, start: int) -> str:
    depth, i = 1, start
    while i < len(text) and depth:
        if text[i] == "{" and text[i - 1] != "\\":
            depth += 1
        elif text[i] == "}" and text[i - 1] != "\\":
            depth -= 1
        i += 1
    return text[start:i - 1]


def expand(path: pathlib.Path, project: pathlib.Path, seen: set[pathlib.Path], warnings: list[str]) -> str:
    resolved = path.resolve()
    if resolved in seen:
        warnings.append(f"skipped repeated include: {path.name}")
        return ""
    seen.add(resolved)
    text = strip_comments(path.read_text(encoding="utf-8", errors="replace"))

    def substitute(match: re.Match) -> str:
        name = match.group(1).strip()
        for candidate in (project / f"{name}.tex", project / name):
            candidate = candidate.resolve()
            if not candidate.is_relative_to(project):
                warnings.append(f"ignored include outside project: {name}")
                return ""
            if candidate.is_file():
                return expand(candidate, project, seen, warnings)
        warnings.append(f"include not found: {name}")
        return ""

    return INCLUDE.sub(substitute, text)


def clean_title(raw: str) -> str:
    title = re.sub(r"\\([&%$#_])", r"\1", raw)
    title = re.sub(r"\\[a-zA-Z]+\*?\s*(\[[^\]]*\])?", " ", title)
    title = re.sub(r"[{}~]", " ", title)
    return re.sub(r"\s+", " ", title).strip()


def infer_role(title: str) -> str:
    for role, pattern in ROLE_RULES:
        if pattern.search(title):
            return role
    return "?"


def read_outline(tex: pathlib.Path, project_dir: pathlib.Path | None = None) -> tuple[list[dict], list[str]]:
    resolved_tex = tex.resolve()
    project = project_dir.resolve() if project_dir else resolved_tex.parent
    warnings: list[str] = []
    if not resolved_tex.is_relative_to(project):
        warnings.append(f"main file lies outside project root: {tex}")
        return [], warnings
    text = expand(resolved_tex, project, set(), warnings)
    body = text.split("\\begin{document}", 1)[-1].split("\\end{document}", 1)[0]
    body = BACKMATTER_START.split(body, maxsplit=1)[0]
    sections = []
    for match in SECTION.finditer(body):
        title = clean_title(read_braced(body, match.end()))
        if not title or SKIP.search(title):
            continue
        sections.append({"title": title, "role": infer_role(title)})
    for i in range(len(sections) - 1):
        if (
            sections[i]["role"] == "F"
            and BARE_STUDY.match(sections[i]["title"])
            and RESULTS_HEADING.search(sections[i + 1]["title"])
        ):
            sections[i]["role"] = "M"
    closing = next((i for i, sec in enumerate(sections) if sec["role"] == "C"), None)
    if closing is not None and closing + 1 < len(sections):
        dropped = sections[closing + 1:]
        sections = sections[:closing + 1]
        warnings.append(f"treated {len(dropped)} section(s) after the conclusion as back matter: "
                        + ", ".join(sec["title"] for sec in dropped))
    return sections, warnings


def collapse(seq: str) -> str:
    return "".join(ch for i, ch in enumerate(seq) if i == 0 or seq[i - 1] != ch)


def alignment(a: str, b: str) -> tuple[int, list[tuple[str, str, str]]]:
    """Levenshtein distance and an edit script from spine a (manuscript) to b (map)."""
    n, m = len(a), len(b)
    d = [[0] * (m + 1) for _ in range(n + 1)]
    for i in range(n + 1):
        d[i][0] = i
    for j in range(m + 1):
        d[0][j] = j
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            d[i][j] = min(d[i - 1][j] + 1, d[i][j - 1] + 1, d[i - 1][j - 1] + (a[i - 1] != b[j - 1]))
    ops = []
    i, j = n, m
    while i or j:
        if i and j and d[i][j] == d[i - 1][j - 1] + (a[i - 1] != b[j - 1]):
            if a[i - 1] != b[j - 1]:
                ops.append(("replace", a[i - 1], b[j - 1]))
            i, j = i - 1, j - 1
        elif i and d[i][j] == d[i - 1][j] + 1:
            ops.append(("only_manuscript", a[i - 1], ""))
            i -= 1
        else:
            ops.append(("only_map", "", b[j - 1]))
            j -= 1
    return d[n][m], list(reversed(ops))


def describe(op: tuple[str, str, str], map_id: str) -> str:
    kind, mine, theirs = op
    if kind == "replace":
        return f"where your outline has {ROLE_NAMES[mine]}, {map_id} has {ROLE_NAMES[theirs]}"
    if kind == "only_map":
        return f"{map_id} has a {ROLE_NAMES[theirs]} section your outline lacks"
    return f"your outline has a {ROLE_NAMES[mine]} section {map_id} lacks"


def compare(spine: str, top: int = 3) -> list[dict]:
    spines = json.loads(SPINES_JSON.read_text(encoding="utf-8"))["maps"]
    flows = {f["id"]: f for f in json.loads(FLOWS_JSON.read_text(encoding="utf-8"))["maps"]}
    ranked = []
    for entry in spines:
        theirs = collapse("".join(role for _, role in entry["sections"]))
        dist, ops = alignment(spine, theirs)
        norm = dist / max(len(spine), len(theirs), 1)
        flow = flows.get(entry["id"], {})
        ranked.append({
            "map": entry["id"],
            "paper": flow.get("paper", entry["paper"]),
            "family": entry["family"],
            "map_spine": theirs,
            "distance": round(norm, 4),
            "flow": [node[0] for node in flow.get("nodes", [])],
            "differences": [describe(op, entry["id"]) for op in ops],
            "map_file": next((f.relative_to(ROOT).as_posix() for f in sorted(p for p in SPINES_JSON.parent.glob(f"{entry['id']}-*.md") if len(p.suffixes) == 1)), ""),
        })
    ranked.sort(key=lambda r: (r["distance"], r["map"]))
    return ranked[:top]


def report(sections: list[dict], spine: str, matches: list[dict], warnings: list[str]) -> str:
    lines = ["Top-level outline", ""]
    for i, s in enumerate(sections, 1):
        lines.append(f"  {i:>2}. [{s['role']}] {s['title']}")
    unknown = [s["title"] for s in sections if s["role"] == "?"]
    lines += ["", f"Collapsed role spine: {spine or '(empty)'}"]
    if unknown:
        lines.append(f"Unrecognized titles (left out of the spine; set --roles to code them): {', '.join(unknown)}")
    lines += ["", "Closest structure maps (normalized edit distance; 0 = same order)", ""]
    for r in matches:
        lines.append(f"  {r['map']} {r['paper']} · {r['family']} · spine {r['map_spine']} · distance {r['distance']}")
        if r["flow"]:
            lines.append(f"      flow: {' → '.join(r['flow'])}")
        for diff in r["differences"] or ["same top-level order"]:
            lines.append(f"      - {diff}")
        lines.append(f"      map: {r['map_file']}")
    lines += [
        "",
        "Heading spines often coincide across very different papers; compare subsection and",
        "paragraph work in the matching map before treating a difference as a problem.",
    ]
    for w in warnings:
        lines.append(f"warning: {w}")
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Compare a manuscript outline with the S01-S20 structure maps.")
    parser.add_argument("tex", type=pathlib.Path, help="Main .tex file")
    parser.add_argument("--project-dir", type=pathlib.Path, help="Project root for \\input/\\include (defaults to main .tex parent)")
    parser.add_argument("--roles", help="Role code per top-level section (O/L/M/A/F/D/C), overriding inference")
    parser.add_argument("--top", type=int, default=3)
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)
    if not args.tex.is_file():
        parser.error(f"not a file: {args.tex}")
    if args.project_dir and not args.project_dir.is_dir():
        parser.error(f"not a directory: {args.project_dir}")
    sections, warnings = read_outline(args.tex, args.project_dir)
    if args.roles:
        roles = args.roles.upper()
        if len(roles) != len(sections) or set(roles) - set(ROLE_NAMES):
            parser.error(f"--roles needs one of O/L/M/A/F/D/C for each of the {len(sections)} sections")
        for s, r in zip(sections, roles):
            s["role"] = r
    spine = collapse("".join(s["role"] for s in sections if s["role"] != "?"))
    matches = compare(spine, args.top) if spine else []
    if args.json:
        print(json.dumps({"sections": sections, "spine": spine, "matches": matches, "warnings": warnings}, indent=2, ensure_ascii=False))
    else:
        print(report(sections, spine, matches, warnings))
    return 0 if sections else 1


if __name__ == "__main__":
    raise SystemExit(main())
