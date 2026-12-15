#!/usr/bin/env python3
"""Run reproducible pure-stdlib NLP and corpus analytics across the 128-paper archive.

Inputs (all committed repository artifacts):
- research/corpus.json (128 curated paper metadata rows)
- research/analyses/P*.md (128 full-text rhetorical analytical notes)
- research/structure-maps/S*.md (20 deep 4-level structure maps across 11 families)
- research/measurements/{counts,empirical-sections,additional-sections,single-column-sections}.json (12 measured papers across 4 disclosed extraction protocols)

Outputs:
- research/measurements/nlp-analysis.json (deterministic, byte-reproducible with --check)

Analytical scope:
- Computes corpus composition, Monroe-style Informative Dirichlet Log-Odds distinctive
  terms over cleaned analytical-note prose, TF-IDF route centroids with cosine similarity
  and classical 2D MDS projection, 8 regex-documented rhetorical/epistemic guardrail motifs,
  and non-pooled 6-role section allocation profiles for the 12 measured papers.
- Measurements reflect the purposively sampled corpus and analytical coding notes, not
  unbiased venue frequencies or universal IMRaD word budgets.
"""

from __future__ import annotations

import argparse
import collections
import json
import math
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
CORPUS_JSON = ROOT / "research" / "corpus.json"
ANALYSES_DIR = ROOT / "research" / "analyses"
STRUCTURE_MAPS_DIR = ROOT / "research" / "structure-maps"
MEASUREMENTS_DIR = ROOT / "research" / "measurements"
DEFAULT_OUT = MEASUREMENTS_DIR / "nlp-analysis.json"

ROUTE_ORDER = [
    "artifact",
    "qualitative",
    "quantitative",
    "conceptual",
    "review",
    "design",
    "method",
    "resource",
]

VENUE_ORDER = ["CHI", "CSCW", "DIS", "IUI", "UIST", "COMPASS", "Findings of EMNLP"]

STRUCTURE_FAMILY_MAP: list[tuple[str, str, list[str]]] = [
    ("artifact_capability", "Artifact / capability contribution", ["S01", "S03"]),
    ("empirical_comparison", "Empirical explanation / comparison", ["S04", "S15"]),
    ("situated_sociotechnical", "Situated / sociotechnical work", ["S05", "S16"]),
    ("design_rtd", "Design / Research through Design", ["S02", "S13", "S14"]),
    ("participatory_action", "Participatory / action research", ["S09"]),
    ("conceptual_theoretical", "Conceptual / theoretical argument", ["S12", "S19"]),
    ("critical_normative_historical", "Critical / normative / historical", ["S08", "S11"]),
    ("method_measurement", "Method / measurement / framework", ["S07", "S20"]),
    ("resource_benchmark", "Resource / benchmark / corpus", ["S10"]),
    ("literature_synthesis", "Literature synthesis / review", ["S06", "S17", "S18"]),
    ("hybrids_multi_study", "Hybrids / multiple studies (overlap with S15)", ["S15"]),
]

PROVENANCE_HEADING_KW = (
    "provenance",
    "source and",
    "award verification",
    "root integration review",
    "bibliographic",
)

STOPWORDS = {
    # Standard English function words
    "about", "above", "across", "after", "again", "against", "all", "almost", "alone", "along",
    "already", "also", "although", "always", "among", "and", "another", "any", "are", "around",
    "because", "been", "before", "being", "below", "between", "both", "but", "can", "cannot",
    "could", "did", "does", "doing", "done", "down", "during", "each", "either", "else", "enough",
    "even", "every", "few", "first", "for", "from", "further", "had", "has", "have", "having",
    "her", "here", "hers", "herself", "him", "himself", "his", "how", "however", "into", "its",
    "itself", "just", "keep", "keeps", "last", "less", "like", "likely", "made", "make", "makes",
    "making", "many", "may", "more", "most", "mostly", "much", "must", "neither", "never", "new",
    "next", "none", "nor", "not", "now", "often", "one", "only", "onto", "other", "others",
    "our", "ours", "out", "over", "own", "part", "per", "perhaps", "put", "quite", "rather",
    "same", "second", "see", "seem", "seems", "several", "she", "should", "show", "shows",
    "since", "some", "someone", "something", "still", "such", "take", "taken", "taking", "than",
    "that", "the", "their", "theirs", "them", "themselves", "then", "there", "these", "they",
    "third", "this", "those", "though", "three", "through", "thus", "together", "too", "toward",
    "towards", "two", "under", "unless", "until", "upon", "use", "used", "uses", "using", "very",
    "via", "was", "way", "ways", "well", "were", "what", "when", "where", "whether", "which",
    "while", "who", "whom", "whose", "why", "will", "with", "within", "without", "work", "works",
    "would", "yet", "you", "your",
    # Analytical-note scaffolding & repository meta-terms
    "acm", "abstract", "analysis", "analyses", "analyst", "analyzed", "appendix", "appendices",
    "argument", "arguments", "article", "arxiv", "author", "authors", "award", "awards", "background",
    "body", "checked", "cited", "claim", "claims", "coding", "comment", "compared", "comparison",
    "conclusion", "conclusions", "contribution", "contributions", "copy", "corpus", "count", "counts",
    "crossref", "cscw", "dis", "discussion", "doi", "downloaded", "early", "end", "enough",
    "estimate", "estimates", "evidence", "example", "examples", "exception", "exceptions",
    "extract", "extracted", "figure", "figures", "findings", "first", "flow", "follows", "form",
    "frame", "framing", "full", "future", "gap", "gives", "goal", "goals", "group", "groups",
    "guidance", "hci", "heading", "headings", "here", "hosted", "html", "http", "https", "identified",
    "identifies", "identify", "impact", "implication", "implications", "include", "includes",
    "including", "indicate", "inferred", "instead", "intro", "introduction", "issue", "issues",
    "iui", "joint", "keep", "key", "kind", "label", "later", "layout", "length", "level",
    "levels", "limit", "limitation", "limitations", "limits", "line", "lines", "list", "lists",
    "local", "located", "locator", "locators", "long", "main", "manuscript", "manuscripts", "map",
    "mapped", "matter", "meaning", "method", "methods", "micro", "move", "moves", "multiple",
    "name", "named", "near", "need", "needs", "note", "notes", "number", "numbers", "object",
    "open", "opening", "order", "organization", "overall", "pacmhci", "page", "pages", "paper",
    "papers", "paragraph", "paragraphs", "pattern", "patterns", "pdf", "pdfs", "per", "point",
    "points", "portion", "position", "possible", "presents", "previous", "primary", "prior",
    "problem", "problems", "proceedings", "proportion", "provenance", "provided", "provides",
    "publication", "published", "purpose", "purposive", "question", "questions", "reader", "readers",
    "reading", "real", "record", "records", "referenced", "references", "related", "relation",
    "relations", "relationship", "relationships", "report", "reported", "reports", "research",
    "researcher", "researchers", "result", "results", "reviewed", "reviewer", "reviewers", "role",
    "roles", "route", "sample", "sampled", "scope", "second", "secondary", "section", "sections",
    "selected", "sentence", "sentences", "separate", "separates", "sequence", "showed", "shown",
    "single", "small", "source", "sources", "specific", "standalone", "start", "starts", "state",
    "states", "status", "structure", "structured", "studies", "study", "sub", "subsection",
    "subsections", "subset", "summary", "support", "supported", "supports", "table", "tables",
    "target", "template", "text", "theme", "themes", "therefore", "three", "time", "title", "topic",
    "total", "transfer", "transferable", "transition", "transitions", "treat", "treated", "turning",
    "two", "uist", "unverified", "use", "useful", "verifiable", "verification", "verified",
    "version", "versions", "visual", "visually", "warrant", "whole", "word", "words", "worked",
    "working", "writer", "writers", "writing", "written", "year", "years",
    "chi", "comp", "compass", "emnlp", "sigchi", "acm", "ieee",
}

GUARDRAIL_MOTIFS: list[dict[str, str]] = [
    {
        "id": "non_prescription_guard",
        "label": "Non-prescription / anti-recipe guard",
        "description": "Explicitly blocks treating one source paper as a universal venue formula or rigid word budget.",
        "regex": r"\b(?:not a universal|not a general norm|not a fixed recipe|not an exhaustive|not a prescription|not a checklist|no universal|not a formula|no single template|not a venue rule|not a template|not normative|not prescriptive|not frequency|no length generalization|not validated|not a required|do not generalize|cannot generalize|do not copy)\b",
    },
    {
        "id": "claim_evidence_calibration",
        "label": "Claim–evidence–warrant calibration",
        "description": "Distinguishes what evidence actually warrants from broader causal, deployability, or adoption claims.",
        "regex": r"\b(?:warrant(?:s|ed)?|epistemic|causal claim|overclaim|claim[- ]evidence|inference limit|bounded by|cannot conclude|does not establish|does not prove|supported claim)\b",
    },
    {
        "id": "sample_version_boundary",
        "label": "Source-version / sample scope bound",
        "description": "Records preprint vs. proceedings equivalence uncertainty or purposive/convenience sample bounds.",
        "regex": r"\b(?:author[- ]hosted|preprint|arXiv|version[- ]specific|byte identity|publisher version|small sample|convenience sample|non-representative|unverified award|single[- ]analyst)\b",
    },
    {
        "id": "anti_ceremony_formative",
        "label": "Anti-ceremony (formative / usability)",
        "description": "Counters rote Section expectations such as invented formative interviews or compulsory usability tests.",
        "regex": r"\b(?:obligatory|do not invent|need not|without inventing|formative study is not|generic usability|rote usability|usability test is not|no mandatory|not required to)\b",
    },
    {
        "id": "dependency_first_order",
        "label": "Reader-dependency ordering",
        "description": "Explains section sequence via conceptual dependencies (what readers must know before the next move).",
        # Generic "before the/introducing/..." phrases were removed after review: they matched
        # 21 of 57 notes without any statement about dependency.
        "regex": r"\b(?:dependency|dependencies|intelligib(?:le|ility)|reader needs|depends on|argument spine|conceptual order)\b",
    },
    {
        "id": "paragraph_micro_handoff",
        "label": "Paragraph / sentence-level handoff",
        "description": "Analyzes sentence-to-sentence cohesion, argument-last structure, or paragraph transitions explicitly.",
        "regex": r"\b(?:handoff|sentence[- ]level|micro-analysis|argument[- ]last|topic[- ]last|paragraph flow|adjacent paragraph|given[-–]new|sentence sequence)\b",
    },
    {
        "id": "positionality_reflexivity",
        "label": "Positionality / reflexivity",
        "description": "Names author positionality or reflexivity explicitly (narrow reflexive vocabulary only).",
        "regex": r"\b(?:positionalit\w+|reflexiv\w+)\b",
    },
    {
        "id": "power_harm_accountability",
        "label": "Power, harm & accountability vocabulary",
        "description": "Mentions institutions, accountability, harm, consent or marginalization; mixes ethics checks with CSCW subject matter, so it is topic-sensitive.",
        "regex": r"\b(?:institutional|accountab\w+|power asymmetr\w+|marginaliz\w+|consent|ethical\w*|participant labor|harm)\b",
    },
    {
        "id": "negative_tension_disclosure",
        "label": "Negative case & tension disclosure",
        "description": "Keeps failures, ambivalent outcomes, trade-offs, or counterexamples integrated inside substantive argument.",
        "regex": r"\b(?:negative case|failure mode|ambivalen\w+|trade-off|counterargument|counterexample|unresolved tension|boundary case|competing interpretation)\b",
    },
]


ROLE_NAMES = [
    "Opening / Framing",
    "Literature / Background",
    "Methods / Formative",
    "Artifact / Concept Development",
    "Findings / Evaluation",
    "Discussion / Closing",
]

# Exact per-section mapping across the 12 measured papers across 4 disclosed protocols.
SECTION_ROLE_OVERRIDES: dict[tuple[str, str], str] = {
    # Protocol A: counts.json
    ("P03-trust-think", "Introduction"): "Opening / Framing",
    ("P03-trust-think", "Related work"): "Literature / Background",
    ("P03-trust-think", "Experiment"): "Methods / Formative",
    ("P03-trust-think", "Results"): "Findings / Evaluation",
    ("P03-trust-think", "Individual-differences analysis"): "Findings / Evaluation",
    ("P03-trust-think", "Discussion"): "Discussion / Closing",
    ("P03-trust-think", "Conclusion"): "Discussion / Closing",
    ("P07-reexamining", "Introduction"): "Opening / Framing",
    ("P07-reexamining", "Related work"): "Literature / Background",
    ("P07-reexamining", "Remaining argument including conclusion"): "Artifact / Concept Development",
    # Protocol B: empirical-sections.json
    ("P98-accessible-collaboration", "Introduction"): "Opening / Framing",
    ("P98-accessible-collaboration", "Related work"): "Literature / Background",
    ("P98-accessible-collaboration", "Method"): "Methods / Formative",
    ("P98-accessible-collaboration", "Findings"): "Findings / Evaluation",
    ("P98-accessible-collaboration", "Discussion"): "Discussion / Closing",
    ("P98-accessible-collaboration", "Conclusion"): "Discussion / Closing",
    ("P102-dance-physicalisations", "Introduction"): "Opening / Framing",
    ("P102-dance-physicalisations", "The origin of the project"): "Opening / Framing",
    ("P102-dance-physicalisations", "Related work"): "Literature / Background",
    ("P102-dance-physicalisations", "Methods"): "Methods / Formative",
    ("P102-dance-physicalisations", "Learning the Duncan dance repertoire and collecting data"): "Methods / Formative",
    ("P102-dance-physicalisations", "Designing the artefacts"): "Artifact / Concept Development",
    ("P102-dance-physicalisations", "Interacting with the data"): "Findings / Evaluation",
    ("P102-dance-physicalisations", "Discussion"): "Discussion / Closing",
    ("P102-dance-physicalisations", "Conclusion"): "Discussion / Closing",
    # Protocol C: additional-sections.json
    ("P61-accessibility-review", "Introduction"): "Opening / Framing",
    ("P61-accessibility-review", "Background and Related Work"): "Literature / Background",
    ("P61-accessibility-review", "Method"): "Methods / Formative",
    ("P61-accessibility-review", "Results"): "Findings / Evaluation",
    ("P61-accessibility-review", "Discussion"): "Discussion / Closing",
    ("P61-accessibility-review", "Conclusion"): "Discussion / Closing",
    ("P64-typing", "Introduction"): "Opening / Framing",
    ("P64-typing", "Background and Related Work"): "Literature / Background",
    ("P64-typing", "Data Collection + Preprocessing and Data Analysis"): "Methods / Formative",
    ("P64-typing", "Results + Keystroke-Level Clustering + Summary"): "Findings / Evaluation",
    ("P64-typing", "The 136M Keystrokes Dataset"): "Discussion / Closing",
    ("P80-inform", "Introduction + Contributions + Related Work"): "Opening / Framing",
    ("P80-inform", "Dynamic Affordances and Constraints"): "Artifact / Concept Development",
    ("P80-inform", "Demonstration Applications"): "Artifact / Concept Development",
    ("P80-inform", "Implementation"): "Artifact / Concept Development",
    ("P80-inform", "Discussion and Future Work"): "Discussion / Closing",
    ("P80-inform", "Conclusions"): "Discussion / Closing",
    # Protocol D: single-column-sections.json
    ("P09-historicism", "1 Introduction"): "Opening / Framing",
    ("P09-historicism", "2 The Risks of Presentism"): "Literature / Background",
    ("P09-historicism", "3 Touchpoints for an Historicist Sensibility in CSCW"): "Literature / Background",
    ("P09-historicism", "4 An Historicist Sensibility for CSCW"): "Artifact / Concept Development",
    ("P09-historicism", "5 Conclusion"): "Discussion / Closing",
    ("P118-plant-care", "1 Introduction"): "Opening / Framing",
    ("P118-plant-care", "2 Background [3 BACKGROUND in PDF default reading order]"): "Literature / Background",
    ("P118-plant-care", "3 Method"): "Methods / Formative",
    ("P118-plant-care", "4 Findings"): "Findings / Evaluation",
    ("P118-plant-care", "5 Discussion"): "Discussion / Closing",
    ("P118-plant-care", "6 Conclusion"): "Discussion / Closing",
    ("P123-digital-legacy", "Introduction"): "Opening / Framing",
    ("P123-digital-legacy", "Methods"): "Methods / Formative",
    ("P123-digital-legacy", "Findings"): "Findings / Evaluation",
    ("P123-digital-legacy", "Discussion"): "Discussion / Closing",
    ("P123-digital-legacy", "Limitations"): "Discussion / Closing",
    ("P123-digital-legacy", "Conclusion"): "Discussion / Closing",
    ("P134-chart4blind", "1 Introduction"): "Opening / Framing",
    ("P134-chart4blind", "2 Related Work"): "Literature / Background",
    ("P134-chart4blind", "3 Need-Finding Interviews"): "Methods / Formative",
    ("P134-chart4blind", "4 The Chart4Blind System"): "Artifact / Concept Development",
    ("P134-chart4blind", "5 Usability Study"): "Findings / Evaluation",
    ("P134-chart4blind", "6 Exploratory Evaluation of Output Accessibility"): "Findings / Evaluation",
    ("P134-chart4blind", "7 Limitations and Future Work"): "Discussion / Closing",
    ("P134-chart4blind", "8 Conclusion"): "Discussion / Closing",
    ("P135-invisible-labor", "1 Introduction"): "Opening / Framing",
    ("P135-invisible-labor", "2 Related Work"): "Literature / Background",
    ("P135-invisible-labor", "3 Methods"): "Methods / Formative",
    ("P135-invisible-labor", "4 Results"): "Findings / Evaluation",
    ("P135-invisible-labor", "5 Discussion"): "Discussion / Closing",
    ("P135-invisible-labor", "6 Conclusion"): "Discussion / Closing",
}


def extract_rhetorical_body(raw_md: str) -> str:
    """Strip H1/provenance preamble, pure provenance/award H2 sections, links, URLs, and paper IDs."""
    # Split off H1 and any preamble before first `## ` heading.
    first_h2 = re.search(r"^##\s+", raw_md, re.M)
    body = raw_md[first_h2.start():] if first_h2 else raw_md

    # Keep non-provenance H2 blocks cleanly.
    kept_blocks: list[str] = []
    sections = re.split(r"(?=^##\s+)", body, flags=re.M)
    for sec in sections:
        sec_s = sec.strip()
        if not sec_s:
            continue
        m = re.match(r"^##\s+(.+)", sec_s)
        if m:
            head = m.group(1).strip().lower()
            if any(kw in head for kw in PROVENANCE_HEADING_KW):
                continue
        kept_blocks.append(sec_s)

    cleaned = "\n\n".join(kept_blocks)
    # Strip Markdown links keeping anchor words; strip bare URLs, DOIs, paper IDs, section/page refs.
    cleaned = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", cleaned)
    cleaned = re.sub(r"https?://\S+", " ", cleaned)
    cleaned = re.sub(r"\b10\.\d{4,9}/\S+", " ", cleaned)
    cleaned = re.sub(r"\bP\d{2,3}(?:-[a-z0-9-]+)?\b", " ", cleaned)
    cleaned = re.sub(r"\bpp?\.\s*\d+(?:[–-]\d+)?", " ", cleaned)
    cleaned = re.sub(r"§§?\s*\d+(?:\.\d+)*", " ", cleaned)
    cleaned = re.sub(r"`[^`]+`", " ", cleaned)
    cleaned = re.sub(r"[#*_>|`]", " ", cleaned)
    return cleaned


def tokenize_rhetorical(text: str) -> list[str]:
    result = []
    for raw in re.findall(r"[a-z]{3,}(?:-[a-z]{2,})*", text.lower()):
        if raw in STOPWORDS:
            continue
        if "-" in raw:
            parts = raw.split("-")
            if all(p in STOPWORDS for p in parts):
                continue
        result.append(raw)
    return result


def monroe_log_odds(
    docs_by_id: dict[str, list[str]],
    id_to_route: dict[str, str],
    df_counts: collections.Counter[str],
    min_df: int = 3,
    min_route_df: int = 2,
    prior_strength: float = 500.0,
    top_k: int = 12,
    exclude: frozenset[str] = frozenset(),
    min_route_df_share: float = 0.0,
) -> dict:
    """Informative Dirichlet Log-Odds (Monroe et al., 2008) per route against rest of corpus.

    `exclude` drops terms before scoring (used for the route-label ablation) and
    `min_route_df_share` requires a term to occur in at least that share of the route's
    notes, which suppresses topic words carried by one or two papers.
    """
    route_docs = collections.Counter(id_to_route.values())
    bg_counts: collections.Counter[str] = collections.Counter()
    route_counts: dict[str, collections.Counter[str]] = {r: collections.Counter() for r in ROUTE_ORDER}
    route_df: dict[str, collections.Counter[str]] = {r: collections.Counter() for r in ROUTE_ORDER}

    vocab = {w for w, df in df_counts.items() if df >= min_df and w not in exclude}
    for pid, toks in docs_by_id.items():
        r = id_to_route[pid]
        filtered = [t for t in toks if t in vocab]
        bg_counts.update(filtered)
        route_counts[r].update(filtered)
        route_df[r].update(set(filtered))

    total_bg = sum(bg_counts.values())
    alphas = {w: prior_strength * (bg_counts[w] / total_bg) for w in vocab}
    alpha_0 = sum(alphas.values())

    out_routes = {}
    for r in ROUTE_ORDER:
        rc = route_counts[r]
        rdf = route_df[r]
        n_r = sum(rc.values())
        n_other = total_bg - n_r
        df_floor = max(min_route_df, math.ceil(min_route_df_share * route_docs[r] - 1e-9))
        scored = []
        for w in vocab:
            y_r = rc[w]
            if y_r < 3 or rdf[w] < df_floor:
                continue
            y_o = bg_counts[w] - y_r
            a_w = alphas[w]
            p_r = (y_r + a_w) / (n_r + alpha_0 - y_r - a_w)
            p_o = (y_o + a_w) / (n_other + alpha_0 - y_o - a_w)
            delta = math.log(p_r) - math.log(p_o)
            var = (1.0 / (y_r + a_w)) + (1.0 / (y_o + a_w))
            z = delta / math.sqrt(var)
            if z > 0:
                scored.append(
                    {
                        "term": w,
                        "z_score": round(z, 3),
                        "log_odds_delta": round(delta, 4),
                        "route_count": y_r,
                        "route_df": rdf[w],
                        "corpus_df": df_counts[w],
                    }
                )
        scored.sort(key=lambda x: (-x["z_score"], -x["route_count"], x["term"]))
        out_routes[r] = {
            "route_tokens": n_r,
            "top_terms": scored[:top_k],
        }

    return {
        "method": "Monroe et al. (2008) Informative Dirichlet Log-Odds z-score",
        "min_doc_freq": min_df,
        "min_route_df": min_route_df,
        "min_route_df_share": min_route_df_share,
        "excluded_terms": sorted(exclude),
        "min_route_count": 3,
        "prior_strength_tokens": prior_strength,
        "filtered_vocab_size": len(vocab),
        "total_filtered_tokens": total_bg,
        "routes": out_routes,
    }


def jacobi_eigen(matrix: list[list[float]], max_iter: int = 200) -> tuple[list[float], list[list[float]]]:
    """Deterministic classical Jacobi eigenvalue solver for small real symmetric matrices."""
    n = len(matrix)
    a = [row[:] for row in matrix]
    v = [[1.0 if i == j else 0.0 for j in range(n)] for i in range(n)]

    for _ in range(max_iter * n * n):
        max_val = 0.0
        p, q = 0, 1
        for i in range(n):
            for j in range(i + 1, n):
                val = abs(a[i][j])
                if val > max_val:
                    max_val = val
                    p, q = i, j
        if max_val < 1e-12:
            break

        app, aqq, apq = a[p][p], a[q][q], a[p][q]
        tau = (aqq - app) / (2.0 * apq)
        t = (1.0 if tau >= 0 else -1.0) / (abs(tau) + math.sqrt(1.0 + tau * tau))
        c = 1.0 / math.sqrt(1.0 + t * t)
        s = t * c

        a[p][p] = app - t * apq
        a[q][q] = aqq + t * apq
        a[p][q] = a[q][p] = 0.0

        for k in range(n):
            if k != p and k != q:
                akp, akq = a[k][p], a[k][q]
                a[k][p] = a[p][k] = c * akp - s * akq
                a[k][q] = a[q][k] = s * akp + c * akq

        for k in range(n):
            vkp, vkq = v[k][p], v[k][q]
            v[k][p] = c * vkp - s * vkq
            v[k][q] = s * vkp + c * vkq

    evals = [a[i][i] for i in range(n)]
    order = sorted(range(n), key=lambda i: -evals[i])
    sorted_vals = [evals[i] for i in order]
    sorted_vecs = [[v[row][i] for i in order] for row in range(n)]
    return sorted_vals, sorted_vecs


def route_tfidf_similarity_and_mds(
    docs_by_id: dict[str, list[str]],
    id_to_route: dict[str, str],
    df_counts: collections.Counter[str],
    min_df: int = 2,
) -> dict:
    """Compute sublinear TF-IDF route centroids, cosine similarities, and 2D classical MDS."""
    n_docs = len(docs_by_id)
    vocab = sorted(w for w, df in df_counts.items() if df >= min_df)
    idf = {w: math.log((1.0 + n_docs) / (1.0 + df_counts[w])) + 1.0 for w in vocab}

    route_sums: dict[str, dict[str, float]] = {r: collections.defaultdict(float) for r in ROUTE_ORDER}
    route_counts = collections.Counter(id_to_route.values())

    for pid, toks in docs_by_id.items():
        tf = collections.Counter(t for t in toks if t in idf)
        vec = {w: (1.0 + math.log(cnt)) * idf[w] for w, cnt in tf.items()}
        norm = math.sqrt(sum(v * v for v in vec.values())) or 1.0
        r = id_to_route[pid]
        rs = route_sums[r]
        for w, v in vec.items():
            rs[w] += v / norm

    centroids: dict[str, dict[str, float]] = {}
    for r in ROUTE_ORDER:
        n_r = route_counts[r]
        mean_v = {w: v / n_r for w, v in route_sums[r].items()}
        norm = math.sqrt(sum(v * v for v in mean_v.values())) or 1.0
        centroids[r] = {w: v / norm for w, v in mean_v.items()}

    def cosine(v1: dict[str, float], v2: dict[str, float]) -> float:
        if len(v1) > len(v2):
            v1, v2 = v2, v1
        return sum(val * v2.get(w, 0.0) for w, val in v1.items())

    k = len(ROUTE_ORDER)
    sim_matrix = [[0.0] * k for _ in range(k)]
    d2 = [[0.0] * k for _ in range(k)]
    for i, ri in enumerate(ROUTE_ORDER):
        for j, rj in enumerate(ROUTE_ORDER):
            c = 1.0 if i == j else min(1.0, max(0.0, cosine(centroids[ri], centroids[rj])))
            sim_matrix[i][j] = round(c, 4)
            # Euclidean distance between unit centroids: d^2 = 2 * (1 - cos)
            d2[i][j] = 0.0 if i == j else 2.0 * (1.0 - c)

    # Double centering: B = -0.5 * J * D^2 * J
    row_means = [sum(d2[i]) / k for i in range(k)]
    grand_mean = sum(row_means) / k
    B = [[-0.5 * (d2[i][j] - row_means[i] - row_means[j] + grand_mean) for j in range(k)] for i in range(k)]

    evals, evecs = jacobi_eigen(B)
    pos_sum = sum(ev for ev in evals if ev > 0.0) or 1.0
    var_exp = [round(max(0.0, evals[d]) / pos_sum * 100.0, 2) for d in range(2)]

    x_raw = [evecs[i][0] * math.sqrt(max(0.0, evals[0])) for i in range(k)]
    y_raw = [evecs[i][1] * math.sqrt(max(0.0, evals[1])) for i in range(k)]

    # Deterministic orientation: place 'artifact' left (x < 0) or 'conceptual' right (x > 0), 'method'/'review' top (y > 0)
    idx_art = ROUTE_ORDER.index("artifact")
    idx_rev = ROUTE_ORDER.index("review")
    if x_raw[idx_art] > 0:
        x_raw = [-v for v in x_raw]
    if y_raw[idx_rev] < 0:
        y_raw = [-v for v in y_raw]

    # Compute Kruskal stress-1 between 2D MDS distances and chordal centroid distances
    num_sq = 0.0
    den_sq = 0.0
    for i in range(k):
        for j in range(i + 1, k):
            d_orig = math.sqrt(d2[i][j])
            d_2d = math.hypot(x_raw[i] - x_raw[j], y_raw[i] - y_raw[j])
            num_sq += (d_2d - d_orig) ** 2
            den_sq += d_orig ** 2
    stress_1 = math.sqrt(num_sq / den_sq) if den_sq else 0.0

    # Nearest neighbors per route
    nearest = {}
    for i, ri in enumerate(ROUTE_ORDER):
        peers = sorted(
            [(sim_matrix[i][j], ROUTE_ORDER[j]) for j in range(k) if j != i],
            reverse=True,
        )
        nearest[ri] = [{"route": rj, "cosine": s} for s, rj in peers[:3]]

    return {
        "method": "Sublinear L2-normalized TF-IDF route centroids + Classical 2D MDS via Jacobi eigendecomposition",
        "min_doc_freq": min_df,
        "vocab_size": len(vocab),
        "routes": ROUTE_ORDER,
        "cosine_similarity_matrix": sim_matrix,
        "mds_coordinates": [
            {
                "route": ri,
                "count": route_counts[ri],
                "x": round(x_raw[i], 4),
                "y": round(y_raw[i], 4),
            }
            for i, ri in enumerate(ROUTE_ORDER)
        ],
        "variance_explained_pct": {"dim1": var_exp[0], "dim2": var_exp[1], "total_2d": round(sum(var_exp), 2)},
        "kruskal_stress_1": round(stress_1, 4),
        "nearest_neighbors": nearest,
    }


def analyze_guardrail_motifs(
    cleaned_bodies: dict[str, str],
    id_to_route: dict[str, str],
) -> dict:
    n_notes = len(cleaned_bodies)
    route_totals = collections.Counter(id_to_route.values())
    results = []
    per_paper_hits: dict[str, list[str]] = collections.defaultdict(list)

    for spec in GUARDRAIL_MOTIFS:
        pat = re.compile(spec["regex"], re.IGNORECASE)
        matched_ids = [pid for pid, body in sorted(cleaned_bodies.items()) if pat.search(body)]
        for pid in matched_ids:
            per_paper_hits[pid].append(spec["id"])
        by_route_cnt = collections.Counter(id_to_route[pid] for pid in matched_ids)
        results.append(
            {
                "id": spec["id"],
                "label": spec["label"],
                "description": spec["description"],
                "regex": spec["regex"],
                "note_count": len(matched_ids),
                "pct_of_128_notes": round(100.0 * len(matched_ids) / n_notes, 1),
                "by_route": {
                    r: {
                        "count": by_route_cnt[r],
                        "pct_of_route": round(100.0 * by_route_cnt[r] / route_totals[r], 1),
                    }
                    for r in ROUTE_ORDER
                },
            }
        )

    results.sort(key=lambda x: (-x["note_count"], x["id"]))
    return {
        "scope_note": (
            "Counts document how many of the 128 analytical notes match each explicit regex in cleaned non-provenance body sections. "
            "Because notes reflect analyst coding priorities as well as source paper moves, these shares characterize the repository archive, not venue-wide frequencies."
        ),
        "total_notes": n_notes,
        "mean_motifs_per_note": round(sum(len(per_paper_hits[pid]) for pid in cleaned_bodies) / n_notes, 2),
        "motifs": results,
    }


# Words that restate the label used to sort notes into routes. Removing them tests how much
# route separation is circular (the note says "review" because it was filed under review).
ROUTE_LABEL_LEXEMES = frozenset({
    "artifact", "artifacts", "qualitative", "quantitative", "conceptual", "conceptually",
    "concept", "concepts", "review", "reviews", "design", "designs", "designed", "designing",
    "designer", "designers", "rtd", "methodological", "methodology", "methodologies",
    "resource", "resources", "dataset", "datasets",
})
ROBUSTNESS_SEED = 20261212
N_PERMUTATIONS = 999
N_BOOTSTRAP = 500


def normalized_doc_vectors(
    docs_by_id: dict[str, list[str]],
    df_counts: collections.Counter[str],
    min_df: int = 2,
    exclude: frozenset[str] = frozenset(),
) -> tuple[list[str], list[dict[str, float]], int]:
    """Sublinear TF-IDF document vectors (same weighting as the route-similarity analysis)."""
    ids = sorted(docs_by_id)
    n_docs = len(ids)
    vocab = {w for w, df in df_counts.items() if df >= min_df and w not in exclude}
    idf = {w: math.log((1.0 + n_docs) / (1.0 + df_counts[w])) + 1.0 for w in vocab}
    vecs = []
    for pid in ids:
        tf = collections.Counter(t for t in docs_by_id[pid] if t in idf)
        vec = {w: (1.0 + math.log(c)) * idf[w] for w, c in tf.items()}
        norm = math.sqrt(sum(v * v for v in vec.values())) or 1.0
        vecs.append({w: v / norm for w, v in vec.items()})
    return ids, vecs, len(vocab)


def gram_matrix(vecs: list[dict[str, float]]) -> list[list[float]]:
    n = len(vecs)
    g = [[0.0] * n for _ in range(n)]
    for i in range(n):
        vi = vecs[i]
        for j in range(i, n):
            vj = vecs[j]
            a, b = (vi, vj) if len(vi) <= len(vj) else (vj, vi)
            d = sum(val * b.get(w, 0.0) for w, val in a.items())
            g[i][j] = g[j][i] = d
    return g


def loo_nearest_centroid(g: list[list[float]], labels: list[int], k: int) -> list[int]:
    """Leave-one-out nearest-centroid predictions computed from the Gram matrix.

    A route centroid is the sum of its unit document vectors with the held-out note removed;
    cosine to a sum equals cosine to the mean, so scale does not matter.
    """
    n = len(labels)
    row = [[0.0] * k for _ in range(n)]
    for i in range(n):
        gi, ri = g[i], row[i]
        for j in range(n):
            ri[labels[j]] += gi[j]
    within = [0.0] * k
    for i in range(n):
        within[labels[i]] += row[i][labels[i]]
    preds = []
    for i in range(n):
        best_r, best_s = -1, -math.inf
        for r in range(k):
            if r == labels[i]:
                dot = row[i][r] - g[i][i]
                norm2 = within[r] - 2.0 * row[i][r] + g[i][i]
            else:
                dot = row[i][r]
                norm2 = within[r]
            if norm2 <= 1e-12:
                continue
            score = dot / math.sqrt(norm2)
            if score > best_s:
                best_r, best_s = r, score
        preds.append(best_r)
    return preds


def _accuracy(preds: list[int], labels: list[int], k: int) -> tuple[float, float, list[float]]:
    recalls = []
    for r in range(k):
        idx = [i for i, y in enumerate(labels) if y == r]
        recalls.append(sum(preds[i] == r for i in idx) / len(idx) if idx else 0.0)
    acc = sum(p == y for p, y in zip(preds, labels)) / len(labels)
    return acc, sum(recalls) / k, recalls


def classification_test(g: list[list[float]], labels: list[int], k: int, rng) -> dict:
    preds = loo_nearest_centroid(g, labels, k)
    acc, bal, recalls = _accuracy(preds, labels, k)
    null_bal = []
    perm = labels[:]
    for _ in range(N_PERMUTATIONS):
        rng.shuffle(perm)
        _, b, _ = _accuracy(loo_nearest_centroid(g, perm, k), perm, k)
        null_bal.append(b)
    null_sorted = sorted(null_bal)
    confusion = [[0] * k for _ in range(k)]
    for p_, y in zip(preds, labels):
        confusion[y][p_] += 1
    return {
        "accuracy": round(acc, 4),
        "balanced_accuracy": round(bal, 4),
        "chance_balanced_accuracy": round(1.0 / k, 4),
        "permutation_null_balanced_accuracy_mean": round(sum(null_bal) / len(null_bal), 4),
        "permutation_null_balanced_accuracy_p95": round(null_sorted[int(0.95 * len(null_sorted))], 4),
        "permutation_p_value": round((1 + sum(b >= bal for b in null_bal)) / (1 + len(null_bal)), 4),
        "per_route_recall": {ROUTE_ORDER[r]: round(recalls[r], 4) for r in range(k)},
        "confusion_rows_true_cols_predicted": confusion,
    }


def _rank(values: list[float]) -> list[float]:
    order = sorted(range(len(values)), key=lambda i: values[i])
    ranks = [0.0] * len(values)
    i = 0
    while i < len(order):
        j = i
        while j + 1 < len(order) and values[order[j + 1]] == values[order[i]]:
            j += 1
        for t in range(i, j + 1):
            ranks[order[t]] = (i + j) / 2.0 + 1.0
        i = j + 1
    return ranks


def spearman(a: list[float], b: list[float]) -> float:
    ra, rb = _rank(a), _rank(b)
    ma, mb = sum(ra) / len(ra), sum(rb) / len(rb)
    cov = sum((x - ma) * (y - mb) for x, y in zip(ra, rb))
    va = math.sqrt(sum((x - ma) ** 2 for x in ra))
    vb = math.sqrt(sum((y - mb) ** 2 for y in rb))
    return cov / (va * vb) if va and vb else 0.0


def bootstrap_route_similarity(
    g: list[list[float]], labels: list[int], k: int, rng, centroid_matrix: list[list[float]]
) -> dict:
    """Mean between-note cosine per route pair, with within-route bootstrap intervals.

    Centroid cosine rises with the number of notes averaged (a 6-note centroid is noisier
    than a 30-note one), so resampling it is biased. The mean cosine over note pairs does not
    depend on route size; self-pairs are excluded. IDF stays fixed from the full archive.
    """
    n = len(labels)
    members = [[i for i in range(n) if labels[i] == r] for r in range(k)]

    def mean_pairwise(weights: list[float]) -> list[list[float]]:
        num = [[0.0] * k for _ in range(k)]
        den = [[0.0] * k for _ in range(k)]
        active = [i for i in range(n) if weights[i]]
        for i in active:
            wi, gi, li = weights[i], g[i], labels[i]
            for j in active:
                if i == j:
                    continue
                wij = wi * weights[j]
                num[li][labels[j]] += wij * gi[j]
                den[li][labels[j]] += wij
        return [[num[a][b] / den[a][b] if den[a][b] else 0.0 for b in range(k)] for a in range(k)]

    observed = mean_pairwise([1.0] * n)
    samples = []
    for _ in range(N_BOOTSTRAP):
        w = [0.0] * n
        for idx in members:
            for _ in idx:
                w[rng.choice(idx)] += 1.0
        samples.append(mean_pairwise(w))

    def nn(mat: list[list[float]], a: int) -> int:
        return max((b for b in range(k) if b != a), key=lambda b: mat[a][b])

    def ci(vals: list[float]) -> tuple[float, float]:
        vals = sorted(vals)
        return vals[int(0.025 * len(vals))], vals[int(0.975 * len(vals)) - 1]

    pairs, cent_off, pair_off = [], [], []
    for a in range(k):
        for b in range(a + 1, k):
            lo, hi = ci([m[a][b] for m in samples])
            pairs.append({
                "pair": [ROUTE_ORDER[a], ROUTE_ORDER[b]],
                "mean_note_cosine": round(observed[a][b], 4),
                "ci95_low": round(lo, 4),
                "ci95_high": round(hi, 4),
                "centroid_cosine": round(centroid_matrix[a][b], 4),
            })
            cent_off.append(centroid_matrix[a][b])
            pair_off.append(observed[a][b])
    cohesion = {}
    for a in range(k):
        lo, hi = ci([m[a][a] for m in samples])
        cohesion[ROUTE_ORDER[a]] = {
            "mean_within_route_cosine": round(observed[a][a], 4),
            "ci95_low": round(lo, 4),
            "ci95_high": round(hi, 4),
            "notes": len(members[a]),
        }
    stability = {}
    for a in range(k):
        obs_nn = nn(observed, a)
        stability[ROUTE_ORDER[a]] = {
            "nearest_neighbor": ROUTE_ORDER[obs_nn],
            "share_of_resamples_same_neighbor": round(sum(nn(m, a) == obs_nn for m in samples) / len(samples), 4),
        }
    sizes = [len(members[r]) for r in range(k)]
    mean_centroid_sim = [sum(centroid_matrix[a][b] for b in range(k) if b != a) / (k - 1) for a in range(k)]
    mean_pair_sim = [sum(observed[a][b] for b in range(k) if b != a) / (k - 1) for a in range(k)]
    return {
        "statistic": "mean cosine over note pairs (self-pairs excluded), percentile bootstrap within routes",
        "pairs": pairs,
        "within_route_cohesion": cohesion,
        "nearest_neighbor_stability": stability,
        "spearman_centroid_vs_mean_note_cosine": round(spearman(cent_off, pair_off), 4),
        "spearman_route_size_vs_mean_centroid_similarity": round(spearman([float(x) for x in sizes], mean_centroid_sim), 4),
        "spearman_route_size_vs_mean_note_similarity": round(spearman([float(x) for x in sizes], mean_pair_sim), 4),
    }


def robustness_checks(
    docs_by_id: dict[str, list[str]],
    id_to_route: dict[str, str],
    df_counts: collections.Counter[str],
    original_log_odds: dict,
    centroid_matrix: list[list[float]],
) -> dict:
    import random

    k = len(ROUTE_ORDER)
    out: dict = {
        "scope_note": (
            "Tests whether route-level vocabulary differences in the analysis notes exceed chance and survive removing "
            "route-label words. Describes the notes, not the source papers. Fixed seed; IDF from the full archive."
        ),
        "seed": ROBUSTNESS_SEED,
        "n_permutations": N_PERMUTATIONS,
        "n_bootstrap": N_BOOTSTRAP,
        "route_label_lexemes": sorted(ROUTE_LABEL_LEXEMES),
        "classification": {},
    }
    for name, excl in (("full_vocabulary", frozenset()), ("route_labels_removed", ROUTE_LABEL_LEXEMES)):
        ids, vecs, vsize = normalized_doc_vectors(docs_by_id, df_counts, exclude=excl)
        labels = [ROUTE_ORDER.index(id_to_route[pid]) for pid in ids]
        g = gram_matrix(vecs)
        rng = random.Random(ROBUSTNESS_SEED)
        res = classification_test(g, labels, k, rng)
        res["vocab_size"] = vsize
        out["classification"][name] = res
        if name == "full_vocabulary":
            out["bootstrap_similarity"] = bootstrap_route_similarity(
                g, labels, k, random.Random(ROBUSTNESS_SEED), centroid_matrix
            )

    ablated = monroe_log_odds(docs_by_id, id_to_route, df_counts, exclude=ROUTE_LABEL_LEXEMES, min_route_df_share=0.25)
    retention = {}
    for r in ROUTE_ORDER:
        orig6 = [t["term"] for t in original_log_odds["routes"][r]["top_terms"][:6]]
        new6 = [t["term"] for t in ablated["routes"][r]["top_terms"][:6]]
        retention[r] = {
            "original_top6": orig6,
            "ablated_top6": new6,
            "retained": [t for t in orig6 if t in new6],
            "dropped_as_label": [t for t in orig6 if t in ROUTE_LABEL_LEXEMES],
        }
    out["log_odds_ablation"] = {
        "method": "Same Monroe log-odds with route-label lexemes removed and route DF >= 25% of the route's notes",
        "routes": {r: {"top_terms": ablated["routes"][r]["top_terms"][:8]} for r in ROUTE_ORDER},
        "top6_retention": retention,
    }
    return out


def build_section_profiles() -> dict:
    protocol_files = [
        ("Protocol A", "counts.json", "pdftotext default + frontmatter/citation removal (pilot)"),
        ("Protocol B", "empirical-sections.json", "pdftotext -bbox lexicographic coordinates"),
        ("Protocol C", "additional-sections.json", "pdftotext default + normalized page character spans"),
        ("Protocol D", "single-column-sections.json", "pdftotext default + disjoint normalized single-column page spans"),
    ]
    corpus_rows = {r["id"]: r for r in json.loads(CORPUS_JSON.read_text(encoding="utf-8"))}

    profiles = []
    for proto_id, fname, proto_desc in protocol_files:
        data = json.loads((MEASUREMENTS_DIR / fname).read_text(encoding="utf-8"))
        for p in data["papers"]:
            pid = p["id"]
            meta = corpus_rows[pid]
            bt = p["extracted_body_tokens"]
            role_tokens = {role: 0 for role in ROLE_NAMES}
            secs_out = []
            for sec in p["sections"]:
                sname = sec["section"]
                if (pid, sname) not in SECTION_ROLE_OVERRIDES:
                    raise KeyError(f"Unmapped section role for {(pid, sname)}")
                role = SECTION_ROLE_OVERRIDES[(pid, sname)]
                role_tokens[role] += sec["tokens"]
                secs_out.append(
                    {
                        "section": sname,
                        "tokens": sec["tokens"],
                        "percent_of_extracted_body": sec["percent_of_extracted_body"],
                        "functional_role": role,
                    }
                )
            role_pcts = {
                role: round(100.0 * role_tokens[role] / bt, 2)
                for role in ROLE_NAMES
            }
            agg_notes = {
                "P07-reexamining": "Remaining argument + Conclusion are merged in Protocol A extraction (`Remaining argument including conclusion`, 72.11%), mapped here to Artifact / Concept Development.",
                "P64-typing": "Preprocessing/Analysis and Results/Clustering/Summary are paired at extraction boundaries (`additional-sections.json`).",
                "P80-inform": "Introduction + Contributions + Related Work are aggregated (26.55%) because teaser/column layout interleaves them (`additional-sections.json`).",
            }
            profiles.append(
                {
                    "id": pid,
                    "short_label": pid.split("-", 1)[0],
                    "venue": f"{meta['venue']} {meta.get('presentation_year') or meta['publication_year']}",
                    "primary_writing_route": meta["primary_writing_route"],
                    "protocol": proto_id,
                    "source_file": fname,
                    "protocol_summary": proto_desc,
                    "extracted_body_tokens": bt,
                    "section_count": len(secs_out),
                    "has_aggregated_sections": pid in agg_notes,
                    "aggregation_note": agg_notes.get(pid),
                    "role_shares_pct": role_pcts,
                    "sections": secs_out,
                }
            )

    return {
        "scope_note": (
            "12 version-bound extracted-body profiles across 4 distinct extraction protocols. Protocols differ on dehyphenation, "
            "citation brackets, and floating captions/tables; percentages describe internal balance within each single paper and must NOT be pooled into a universal budget."
        ),
        "role_names": ROLE_NAMES,
        "papers": profiles,
    }


def analyze_corpus() -> dict:
    rows = json.loads(CORPUS_JSON.read_text(encoding="utf-8"))
    if len(rows) != 128:
        raise ValueError(f"Expected 128 rows in corpus.json, got {len(rows)}")

    id_to_route: dict[str, str] = {}
    cleaned_bodies: dict[str, str] = {}
    docs_by_id: dict[str, list[str]] = {}
    df_counts: collections.Counter[str] = collections.Counter()

    venue_by_route: dict[str, dict[str, int]] = {v: {r: 0 for r in ROUTE_ORDER} for v in VENUE_ORDER}
    venue_totals: collections.Counter[str] = collections.Counter()
    route_totals: collections.Counter[str] = collections.Counter()
    year_bins: collections.Counter[str] = collections.Counter()
    year_bin_by_route: dict[str, dict[str, int]] = {
        b: {r: 0 for r in ROUTE_ORDER} for b in ["<=2010", "2011-2015", "2016-2020", "2021-2026"]
    }
    raw_awards: collections.Counter[str] = collections.Counter()

    for row in rows:
        pid = row["id"]
        route = row["primary_writing_route"]
        venue = row["venue"]
        yr = row.get("presentation_year") or row["publication_year"]
        aw = row["award"]["status"]

        id_to_route[pid] = route
        route_totals[route] += 1
        venue_totals[venue] += 1
        venue_by_route[venue][route] += 1
        raw_awards[aw] += 1

        if yr <= 2010:
            yb = "<=2010"
        elif yr <= 2015:
            yb = "2011-2015"
        elif yr <= 2020:
            yb = "2016-2020"
        else:
            yb = "2021-2026"
        year_bins[yb] += 1
        year_bin_by_route[yb][route] += 1

        note_path = ROOT / "research" / row["analysis"]
        if not note_path.is_file():
            raise FileNotFoundError(f"Missing analysis note: {note_path}")
        body = extract_rhetorical_body(note_path.read_text(encoding="utf-8"))
        cleaned_bodies[pid] = body
        toks = tokenize_rhetorical(body)
        docs_by_id[pid] = toks
        df_counts.update(set(toks))

    # Verify structure maps directory has S01..S20
    s_files = sorted(p for p in STRUCTURE_MAPS_DIR.glob("S[0-9][0-9]-*.md") if len(p.suffixes) == 1)  # skip translations (*.ko.md)
    if len(s_files) != 20:
        raise ValueError(f"Expected 20 structure maps S01-S20, found {len(s_files)}")

    log_odds = monroe_log_odds(docs_by_id, id_to_route, df_counts)
    similarity = route_tfidf_similarity_and_mds(docs_by_id, id_to_route, df_counts)

    return {
        "metadata": {
            "description": "Reproducible stdlib NLP and corpus analytics across HCI-Academic-Writing-Skills repository artifacts",
            "total_papers": len(rows),
            "total_analyses": len(docs_by_id),
            "total_structure_maps": len(s_files),
            "total_measured_body_papers": 12,
            "epistemic_boundary": (
                "Analyzes 128 purposively sampled rhetorical coding notes, 20 deep structure maps, and 12 version-bound extracted PDFs across 4 protocols. "
                "Does NOT represent random venue frequencies or prescriptive IMRaD ratios."
            ),
        },
        "corpus_composition": {
            "routes": {r: route_totals[r] for r in ROUTE_ORDER},
            "venues": {v: venue_totals[v] for v in VENUE_ORDER},
            "venue_by_route": venue_by_route,
            "year_bins": {b: year_bins[b] for b in ["<=2010", "2011-2015", "2016-2020", "2021-2026"]},
            "year_bin_by_route": year_bin_by_route,
            "award_status_raw": dict(sorted(raw_awards.items(), key=lambda kv: (-kv[1], kv[0]))),
            "award_status_grouped": {
                "Verified award / recognition": sum(v for k, v in raw_awards.items() if k != "unverified"),
                "Unverified": raw_awards["unverified"],
            },
            "structure_maps_by_family": [
                {"family_id": fid, "label": label, "maps": maps, "count": len(maps)}
                for fid, label, maps in STRUCTURE_FAMILY_MAP
            ],
        },
        "distinctive_terms_by_route": log_odds,
        "route_similarity": similarity,
        "guardrail_motifs": analyze_guardrail_motifs(cleaned_bodies, id_to_route),
        "section_profiles_12": build_section_profiles(),
        "robustness": robustness_checks(
            docs_by_id, id_to_route, df_counts, log_odds, similarity["cosine_similarity_matrix"]
        ),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Analyze corpus notes, structure maps, and measurements.")
    parser.add_argument("--out", type=pathlib.Path, default=DEFAULT_OUT)
    parser.add_argument("--check", type=pathlib.Path, help="Verify saved JSON matches recomputation.")
    args = parser.parse_args()

    result = analyze_corpus()
    if args.check:
        recorded = json.loads(args.check.read_text(encoding="utf-8"))
        if recorded != result:
            print(json.dumps({"status": "fail", "reason": "Recomputed NLP JSON differs from recorded artifact"}), file=sys.stderr)
            return 1
        print(json.dumps({"status": "pass", "papers": result["metadata"]["total_papers"], "routes": len(ROUTE_ORDER)}))
        return 0

    args.out.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({"status": "wrote", "out": str(args.out.resolve().relative_to(ROOT) if args.out.resolve().is_relative_to(ROOT) else args.out), "papers": result["metadata"]["total_papers"]}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
