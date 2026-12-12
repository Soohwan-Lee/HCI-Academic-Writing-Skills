#!/usr/bin/env python3
"""Reproducibly measure extracted body/section token counts for 5 single-column papers.

Follows the Protocol A/C text-normalization rules (`pdftotext SOURCE.pdf -`, NFKC,
soft-hyphen removal, ASCII lowercase line-break dehyphenation, whitespace collapse)
and stores disjoint half-open character selectors per normalized PDF page along with
SHA-256 verification digests against `research/corpus.json` and the local PDFs in
`.local/papers/`. Never writes source prose to disk or stdout.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import pathlib
import re
import subprocess
import sys
import unicodedata

ROOT = pathlib.Path(__file__).resolve().parents[2] if pathlib.Path(__file__).resolve().parent.name == "assets" else pathlib.Path(__file__).resolve().parents[1]
CORPUS_JSON = ROOT / "research" / "corpus.json"
DEFAULT_OUT = ROOT / "research" / "measurements" / "single-column-sections.json"

TOKEN_RE = re.compile(r"[A-Za-z0-9]+(?:[’'-][A-Za-z0-9]+)*")
DEHYPHEN_RE = re.compile(r"(?<=[A-Za-z])-\s*\n\s*(?=[a-z])")


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha256_text(text: str) -> str:
    return sha256_bytes(text.encode("utf-8"))


def normalize_page(raw_page: str) -> str:
    text = unicodedata.normalize("NFKC", raw_page).replace("\u00ad", "")
    text = DEHYPHEN_RE.sub("", text)
    return re.sub(r"\s+", " ", text).strip()


def extract_pages(pdf_path: pathlib.Path) -> list[str]:
    raw = subprocess.check_output(["pdftotext", str(pdf_path), "-"]).decode("utf-8", "replace")
    pages = raw.split("\f")
    if pages and not pages[-1].strip():
        pages = pages[:-1]
    return [normalize_page(p) for p in pages]


def body_slices_p09(pno: int, np: str) -> list[tuple[int, int]]:
    if pno == 1:
        return [(np.index("1 INTRODUCTION"), np.index(" Permission to make digital"))]
    m = re.match(rf"^(?:459:{pno} Robert Soden et al\.|Time for Historicism in CSCW 459:{pno}) ", np)
    if not m:
        raise ValueError(f"P09 p.{pno} running header mismatch")
    a = m.end()
    foot = " PACM on Human-Computer Interaction, Vol. 5, No. CSCW2, Article 459, Publication date: October 2021."
    if not np.endswith(foot):
        raise ValueError(f"P09 p.{pno} running footer mismatch")
    b = len(np) - len(foot)
    if pno == 13:
        b = min(b, np.index(" ACKNOWLEDGEMENTS"))
    return [(a, b)]


def body_slices_p118(pno: int, np: str) -> list[tuple[int, int]]:
    if pno == 1:
        return [(np.index("1 INTRODUCTION"), np.index(" Authors’ addresses:"))]
    if pno == 3:
        prefix = "Domestic Cultures of Plant Care: A Moss Terrarium Probe "
        if not np.startswith(prefix + "2 3 BACKGROUND"):
            raise ValueError("P118 p.3 expected swapped header sequence")
        return [(len(prefix), len(prefix) + 1), (len(prefix) + 4, len(np))]
    if pno == 21:
        prefix = "Domestic Cultures of Plant Care: A Moss Terrarium Probe "
        if not np.startswith(prefix + "5.4 21 Limitations"):
            raise ValueError("P118 p.21 expected split subsection sequence")
        idx_21 = np.index(" 21 Limitations")
        return [(len(prefix), idx_21), (idx_21 + 4, len(np))]
    m = re.match(
        rf"^(?:{pno} Nirit Binyamini Ben-Meir, Patrick G\.T\. Healey, and Sebastian Deterding|"
        rf"Domestic Cultures of Plant Care: A Moss Terrarium Probe {pno}) ",
        np,
    )
    if not m:
        raise ValueError(f"P118 p.{pno} running header mismatch")
    return [(m.end(), len(np))]


def body_slices_p123(pno: int, np: str) -> list[tuple[int, int]]:
    if pno == 1:
        return [(np.index("INTRODUCTION "), np.index(" Authors’ addresses:"))]
    m = re.match(rf"^(?:268:{pno} Dylan Thomas Doyle & Jed R\. Brubaker|Digital Legacy: A Systematic Literature Review 268:{pno}) ", np)
    if not m:
        raise ValueError(f"P123 p.{pno} running header mismatch")
    foot = " Proc. ACM Hum.-Comput. Interact., Vol. 7, No. CSCW2, Article 268. Publication date: October 2023."
    b = np.index(foot)
    if pno == 23:
        b = min(b, np.index(" ACKNOWLEDGMENTS"))
    return [(m.end(), b)]


def body_slices_p134(pno: int, np: str) -> list[tuple[int, int]]:
    if pno == 1:
        return []
    if pno == 2:
        if not np.endswith(" 2"):
            raise ValueError("P134 p.2 expected trailing page number")
        return [(np.index("1 INTRODUCTION"), len(np) - 2)]
    suffix = f" {pno}"
    if not np.endswith(suffix):
        raise ValueError(f"P134 p.{pno} expected trailing page number")
    b = len(np) - len(suffix)
    if pno == 16:
        b = min(b, np.index(" ACKNOWLEDGMENTS"))
    if pno == 15:
        h1 = "Chart4Blind: An Intelligent Interface for Chart Accessibility Conversion "
        h2 = "IUI ’24, March 18–21, 2024, Greenville, SC, USA "
        if not np.startswith(h1):
            raise ValueError("P134 p.15 expected header prefix")
        idx2 = np.index(h2)
        return [(len(h1), idx2 - 1), (idx2 + len(h2), b)]
    even = "IUI ’24, March 18–21, 2024, Greenville, SC, USA Moured and Baumgarten-Egemole et al. "
    odd = "Chart4Blind: An Intelligent Interface for Chart Accessibility Conversion IUI ’24, March 18–21, 2024, Greenville, SC, USA "
    pref = even if pno % 2 == 0 else odd
    if not np.startswith(pref):
        raise ValueError(f"P134 p.{pno} running header mismatch")
    return [(len(pref), b)]


def body_slices_p135(pno: int, np: str) -> list[tuple[int, int]]:
    foot = " , Vol. 1, No. 1, Article . Publication date: October 2021."
    if not np.endswith(foot):
        raise ValueError(f"P135 p.{pno} running footer mismatch")
    b = len(np) - len(foot)
    if pno == 1:
        return [(np.index("1 INTRODUCTION"), min(b, np.index(" Authors’ addresses:")))]
    if pno == 8:
        hdr = "8 3.2 Carlos Toxtli, Siddharth Suri, & Saiph Savage "
        if not np.startswith(hdr + "Field Study"):
            raise ValueError("P135 p.8 expected split header sequence")
        return [(2, 5), (len(hdr), b)]
    pref = (
        f"{pno} Carlos Toxtli, Siddharth Suri, & Saiph Savage "
        if pno % 2 == 0
        else f"Quantifying the Invisible Labor in Crowd Work {pno} "
    )
    if not np.startswith(pref):
        raise ValueError(f"P135 p.{pno} running header mismatch")
    a = len(pref)
    if pno == 21:
        b = min(b, np.index(" Acknowledgments."))
    return [(a, b)]


SPECS = [
    {
        "id": "P09-historicism",
        "filename": "P09-historicism.pdf",
        "analyzed_version": "author-hosted PACMHCI 5 CSCW2 article 459 (18 pages; main text pp. 1–13); final publisher byte identity unverified",
        "max_body_page": 13,
        "slice_fn": body_slices_p09,
        "boundary_note": (
            "Excludes p. 1 title/abstract/keywords/ACM Reference Format/permission block, running article headers and PACMHCI footers on pp. 1–13, "
            "and Acknowledgements/References from p. 13 onward. Contains zero figures or tables."
        ),
        "sections": [
            ("1 INTRODUCTION", "1 Introduction"),
            ("2 THE RISKS OF PRESENTISM", "2 The Risks of Presentism"),
            ("3 TOUCHPOINTS FOR AN HISTORICIST SENSIBILITY IN CSCW", "3 Touchpoints for an Historicist Sensibility in CSCW"),
            ("4 AN HISTORICIST SENSIBILITY FOR CSCW", "4 An Historicist Sensibility for CSCW"),
            ("5 CONCLUSION", "5 Conclusion"),
        ],
    },
    {
        "id": "P118-plant-care",
        "filename": "P118-plant-care.pdf",
        "analyzed_version": "OSF preprint v1 (24 pages; main text pp. 1–21, Acknowledgements/References pp. 22–24); not the 19-page proceedings version",
        "max_body_page": 21,
        "slice_fn": body_slices_p118,
        "boundary_note": (
            "Excludes p. 1 front matter/teaser Figure 1/abstract/author addresses, p. 22 Acknowledgments/References, and running headers/page numbers on pp. 2–21. "
            "On p. 3, default pdftotext reorders '2 BACKGROUND' and page number '3'; disjoint selectors recover '2 BACKGROUND' while dropping '3'. "
            "On p. 21, disjoint selectors split around interleaved page number '21' in '5.4 Limitations'. Includes Table 1–2, Fig. 2–7 captions, and p. 8 footnote."
        ),
        "sections": [
            ("1 INTRODUCTION", "1 Introduction"),
            ("2 BACKGROUND", "2 Background [3 BACKGROUND in PDF default reading order]"),
            ("3 METHOD", "3 Method"),
            ("4 FINDINGS", "4 Findings"),
            ("5 DISCUSSION", "5 Discussion"),
            ("6 CONCLUSION", "6 Conclusion"),
        ],
    },
    {
        "id": "P123-digital-legacy",
        "filename": "P123-digital-legacy.pdf",
        "analyzed_version": "Author-lab PDF (26 pages; main text pp. 1–23, Acknowledgments/References pp. 23–26); publisher byte identity unverified",
        "max_body_page": 23,
        "slice_fn": body_slices_p123,
        "boundary_note": (
            "Excludes p. 1 title/abstract/CCS/author addresses/rights block, running headers/PACMHCI footers on pp. 1–23, and Acknowledgments/References on pp. 23–26. "
            "Includes Table 1 (p. 8) inside Findings and Fig. 1–3 diagram text (pp. 16, 19–20) inside Discussion; retains top-level Limitations heading separate from Discussion."
        ),
        "sections": [
            ("INTRODUCTION", "Introduction"),
            ("METHODS", "Methods"),
            ("FINDINGS", "Findings"),
            ("DISCUSSION", "Discussion"),
            ("LIMITATIONS", "Limitations"),
            ("CONCLUSION", "Conclusion"),
        ],
    },
    {
        "id": "P134-chart4blind",
        "filename": "P134-chart4blind.pdf",
        "analyzed_version": "arXiv 2403.06693v2 (19 pages; main text pp. 2–16, Acknowledgments/References pp. 16–19)",
        "max_body_page": 16,
        "slice_fn": body_slices_p134,
        "boundary_note": (
            "Excludes p. 1 title/abstract/teaser Figure 1/permission notice, p. 2 CCS/Reference Format before '1 INTRODUCTION', running headers/page numbers on pp. 2–16, "
            "and Acknowledgments/References from p. 16 onward. On p. 15, disjoint slices keep subfigure label '(a)' while dropping the interleaved 'IUI ’24...' header. "
            "Includes Table 1–2, Fig. 2–7 captions, and URL footnotes on pp. 5–6."
        ),
        "sections": [
            ("1 INTRODUCTION", "1 Introduction"),
            ("2 RELATED WORK", "2 Related Work"),
            ("3 NEED-FINDING INTERVIEWS", "3 Need-Finding Interviews"),
            ("4 THE CHART4BLIND SYSTEM", "4 The Chart4Blind System"),
            ("5 USABILITY STUDY", "5 Usability Study"),
            ("6 EXPLORATORY EVALUATION OF OUTPUT ACCESSIBILITY", "6 Exploratory Evaluation of Output Accessibility"),
            ("7 LIMITATIONS AND FUTURE WORK", "7 Limitations and Future Work"),
            ("8 CONCLUSION", "8 Conclusion"),
        ],
    },
    {
        "id": "P135-invisible-labor",
        "filename": "P135-invisible-labor.pdf",
        "analyzed_version": "arXiv 2110.00169v1 (26 pages; main text pp. 1–21, Acknowledgments/References pp. 21–26)",
        "max_body_page": 21,
        "slice_fn": body_slices_p135,
        "boundary_note": (
            "Excludes p. 1 arXiv stamp/title/abstract/author addresses, p. 21 Acknowledgments/grant sentence and References, and running headers/footers on pp. 1–21. "
            "On p. 8, disjoint slices preserve '3.2' + 'Field Study' while excluding the interleaved author running header. Includes Table 1–5 and Fig. 1–6 captions/cells inside Results."
        ),
        "sections": [
            ("1 INTRODUCTION", "1 Introduction"),
            ("2 RELATED WORK", "2 Related Work"),
            ("3 METHODS", "3 Methods"),
            ("4 RESULTS", "4 Results"),
            ("5 DISCUSSION", "5 Discussion"),
            ("6 CONCLUSION", "6 Conclusion"),
        ],
    },
]


def load_corpus_index() -> dict[str, dict]:
    rows = json.loads(CORPUS_JSON.read_text(encoding="utf-8"))
    return {r["id"]: r for r in rows}


def split_page_slices_into_sections(
    pages: list[str],
    spec: dict,
) -> list[tuple[str, list[tuple[int, int, int]]]]:
    """Map marker boundaries to exact per-page half-open character ranges."""
    raw_slices: list[tuple[int, int, int]] = []
    for pno in range(1, spec["max_body_page"] + 1):
        np = pages[pno - 1]
        for a, b in spec["slice_fn"](pno, np):
            if not (0 <= a < b <= len(np)):
                raise ValueError(f"{spec['id']} p.{pno} invalid body slice ({a}, {b}) vs {len(np)}")
            raw_slices.append((pno, a, b))

    # Concatenate slice strings with single-space separators while tracking exact origin coordinates.
    parts: list[str] = []
    coord_map: list[tuple[int, int, int, int, int]] = []  # (joined_start, joined_end, pno, orig_a, orig_b)
    cursor = 0
    for idx, (pno, a, b) in enumerate(raw_slices):
        if idx > 0:
            parts.append(" ")
            cursor += 1
        frag = pages[pno - 1][a:b]
        parts.append(frag)
        coord_map.append((cursor, cursor + len(frag), pno, a, b))
        cursor += len(frag)
    joined = "".join(parts)

    # Locate section headings strictly in source order inside `joined`.
    sec_starts: list[tuple[int, str]] = []
    search_from = 0
    for marker, label in spec["sections"]:
        pos = joined.find(marker, search_from)
        if pos == -1:
            raise ValueError(f"{spec['id']}: heading {marker!r} not found from offset {search_from}")
        # Require clean boundary before heading (either start of joined text or whitespace)
        if pos > 0 and joined[pos - 1] != " ":
            raise ValueError(f"{spec['id']}: heading {marker!r} not space-aligned at {pos}")
        sec_starts.append((pos, label))
        search_from = pos + len(marker)

    results: list[tuple[str, list[tuple[int, int, int]]]] = []
    for k, (start_j, label) in enumerate(sec_starts):
        end_j = sec_starts[k + 1][0] if k + 1 < len(sec_starts) else len(joined)
        sels: list[tuple[int, int, int]] = []
        for j0, j1, pno, orig_a, orig_b in coord_map:
            ov0 = max(start_j, j0)
            ov1 = min(end_j, j1)
            if ov0 < ov1:
                sa = orig_a + (ov0 - j0)
                sb = orig_a + (ov1 - j0)
                seg = pages[pno - 1][sa:sb]
                ltrim = len(seg) - len(seg.lstrip())
                rtrim = len(seg) - len(seg.rstrip())
                sa += ltrim
                sb -= rtrim
                if sa < sb:
                    sels.append((pno, sa, sb))
        results.append((label, sels))
    return results


def build_measurements(papers_dir: pathlib.Path) -> dict:
    corpus = load_corpus_index()
    papers_out = []

    for spec in SPECS:
        pid = spec["id"]
        pdf_path = papers_dir / spec["filename"]
        if not pdf_path.is_file():
            raise FileNotFoundError(f"Missing PDF for replay: {pdf_path}")
        pdf_sha = sha256_bytes(pdf_path.read_bytes())
        expected_sha = corpus[pid]["sha256"]
        if pdf_sha != expected_sha:
            raise ValueError(f"{pid}: PDF sha256 {pdf_sha} != research/corpus.json {expected_sha}")

        pages = extract_pages(pdf_path)
        section_allocs = split_page_slices_into_sections(pages, spec)

        # Verify strict non-overlap across all selectors on every page.
        used_by_page: dict[int, list[tuple[int, int]]] = {}
        raw_sections = []
        total_tokens = 0

        for label, sels in section_allocs:
            frag_texts = []
            sel_records = []
            for pno, a, b in sels:
                np = pages[pno - 1]
                if not (0 <= a < b <= len(np)):
                    raise ValueError(f"{pid} {label} p.{pno} bad range {(a, b)}")
                for ua, ub in used_by_page.setdefault(pno, []):
                    if not (b <= ua or a >= ub):
                        raise ValueError(f"{pid} p.{pno} overlapping selectors {(a, b)} and {(ua, ub)}")
                used_by_page[pno].append((a, b))
                selected = np[a:b]
                frag_texts.append(selected)
                sel_records.append(
                    {
                        "pdf_page": pno,
                        "normalized_page_sha256": sha256_text(np),
                        "start_character_inclusive": a,
                        "end_character_exclusive": b,
                        "selected_text_sha256": sha256_text(selected),
                    }
                )
            sec_text = " ".join(frag_texts)
            toks = len(TOKEN_RE.findall(sec_text))
            total_tokens += toks
            raw_sections.append(
                {
                    "section": label,
                    "tokens": toks,
                    "selectors": sel_records,
                    "normalized_section_sha256": sha256_text(sec_text),
                }
            )

        for sec in raw_sections:
            sec["percent_of_extracted_body"] = round(100.0 * sec["tokens"] / total_tokens, 2)

        papers_out.append(
            {
                "id": pid,
                "doi": corpus[pid]["doi"],
                "venue": f"{corpus[pid]['venue']} {corpus[pid]['presentation_year']}",
                "primary_writing_route": corpus[pid]["primary_writing_route"],
                "pdf_sha256": pdf_sha,
                "analyzed_version": spec["analyzed_version"],
                "boundary_note": spec["boundary_note"],
                "extracted_body_tokens": total_tokens,
                "sections": raw_sections,
            }
        )

    return {
        "status": (
            "Five purposively selected single-column extracted-body examples (P09, P118, P123, P134, P135); "
            "descriptive extraction estimates, not prose-only counts, ACM counts, target allocations, or venue norms."
        ),
        "extraction": {
            "tool": subprocess.check_output(["pdftotext", "-v"], stderr=subprocess.STDOUT)
            .decode("utf-8", "replace")
            .splitlines()[0]
            .strip(),
            "command": "pdftotext SOURCE.pdf -",
            "page_split": "form feed, one-based pages",
            "normalization": [
                "Unicode NFKC",
                "remove soft hyphens (U+00AD)",
                "join hyphen + line break between ASCII letter and lowercase ASCII letter",
                "collapse whitespace and strip each page",
            ],
            "dehyphenation_regex": r"(?<=[A-Za-z])-\s*\n\s*(?=[a-z])",
            "token_regex": TOKEN_RE.pattern,
            "includes": "top-level section headings, prose, block quotations, numeric citations, footnotes, and extractable figure/table captions and labels inside body page ranges",
            "excludes": "title/authors/affiliations, abstract, keywords, CCS concepts, Reference Format, permission notices, running headers/footers/page numbers, acknowledgments, references, appendices, and front-page teasers",
            "offsets": "disjoint half-open Python Unicode character offsets [start, end) in normalized page text",
        },
        "papers": papers_out,
    }


def check_existing(json_path: pathlib.Path, papers_dir: pathlib.Path) -> int:
    recorded = json.loads(json_path.read_text(encoding="utf-8"))
    rebuilt = build_measurements(papers_dir)
    if recorded != rebuilt:
        print(json.dumps({"status": "fail", "reason": "Recomputed measurements differ from recorded JSON"}), file=sys.stderr)
        return 1

    # Independent low-level replay from recorded selectors without using section splitter logic
    for rec_paper in recorded["papers"]:
        spec = next(s for s in SPECS if s["id"] == rec_paper["id"])
        pages = extract_pages(papers_dir / spec["filename"])
        seen_pages: dict[int, list[tuple[int, int]]] = {}
        token_sum = 0
        for sec in rec_paper["sections"]:
            parts = []
            for sel in sec["selectors"]:
                pno = sel["pdf_page"]
                np = pages[pno - 1]
                assert sha256_text(np) == sel["normalized_page_sha256"]
                a, b = sel["start_character_inclusive"], sel["end_character_exclusive"]
                assert 0 <= a < b <= len(np)
                for ua, ub in seen_pages.setdefault(pno, []):
                    assert b <= ua or a >= ub
                seen_pages[pno].append((a, b))
                frag = np[a:b]
                assert sha256_text(frag) == sel["selected_text_sha256"]
                parts.append(frag)
            sec_text = " ".join(parts)
            assert sha256_text(sec_text) == sec["normalized_section_sha256"]
            toks = len(TOKEN_RE.findall(sec_text))
            assert toks == sec["tokens"]
            token_sum += toks
        assert token_sum == rec_paper["extracted_body_tokens"]

    print(json.dumps({"status": "pass", "papers": len(recorded["papers"])}))
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Measure or verify 5 single-column corpus papers.")
    parser.add_argument("--papers-dir", type=pathlib.Path, default=ROOT / ".local" / "papers")
    parser.add_argument("--out", type=pathlib.Path, default=DEFAULT_OUT)
    parser.add_argument("--check", type=pathlib.Path, help="Verify an existing JSON measurement file against PDFs.")
    args = parser.parse_args()

    if args.check:
        return check_existing(args.check, args.papers_dir)

    data = build_measurements(args.papers_dir)
    args.out.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({"status": "wrote", "papers": len(data["papers"]), "out": str(args.out.resolve().relative_to(ROOT) if args.out.resolve().is_relative_to(ROOT) else args.out)}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
