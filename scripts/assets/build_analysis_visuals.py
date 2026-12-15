#!/usr/bin/env python3
"""Render the corpus-analysis SVG figures (EN + KO) with the shared design system.

Outputs (all in assets/, every figure in both locales):
- corpus-landscape-{en,ko}.svg          archive composition, families, guardrail motifs
- rhetorical-map-{en,ko}.svg            TF-IDF route centroids: classical MDS + cosine matrix
- route-distinctive-terms-{en,ko}.svg   Monroe log-odds terms per route
- section-profiles-{en,ko}.svg          12 measured body allocations, grouped by protocol
- paper-structuring-flow-{en,ko}.svg    schematic structuring blueprint
- robustness-checks-{en,ko}.svg         recall, permutation, size effects, label ablation
- structure-spines-{en,ko}.svg          coded spines of S01-S20 (from structure-spines.json)
- evidence-usage-{en,ko}.svg            which analyzed papers the skill cites (from evidence-usage.json)

Data come from research/measurements/*.json; this script only changes presentation.
Figure text lives in per-locale tables (``{"en": ..., "ko": ...}``); adding a locale
means adding one entry to each table and to LOCALES. ``--check`` verifies that the
committed SVGs equal freshly generated output and parse as XML.
"""

from __future__ import annotations

import argparse
import html
import json
import math
import pathlib
import sys
import xml.etree.ElementTree as ET

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from design import (ACCENT, FAINT, INK, LINE, MONO, MUTED, ROLES, ROUTES, SURFACE, TEXT,  # noqa: E402
                    WARN, WARN_TINT, WASH, arrow, badge, card, document, fit, footer, header,
                    icon, marker, t, text_width, wrap)

ROOT = pathlib.Path(__file__).resolve().parents[2]
NLP_JSON = ROOT / "research" / "measurements" / "nlp-analysis.json"
SPINES_JSON = ROOT / "research" / "measurements" / "structure-spines.json"
USAGE_JSON = ROOT / "research" / "measurements" / "evidence-usage.json"
ASSETS_DIR = ROOT / "assets"
LOCALES = ("en", "ko")
W = 1200
M = 40

# Structural families in display order (ids match spines.json).
SPINE_FAMILY_ORDER = [
    ("artifact_capability", "Artifact / capability"),
    ("empirical_comparison", "Empirical / sequential"),
    ("situated_sociotechnical", "Situated / documentary"),
    ("design_rtd", "Design / RtD"),
    ("participatory_action", "Participatory / action"),
    ("conceptual_theoretical", "Conceptual"),
    ("critical_normative_historical", "Critical / historical"),
    ("method_measurement", "Method / framework"),
    ("resource_benchmark", "Resource"),
    ("literature_synthesis", "Literature synthesis"),
]


def esc(s: str) -> str:
    return html.escape(str(s), quote=True)


# --------------------------------------------------------------------------
# Colours and shared labels
# --------------------------------------------------------------------------
ROUTE_KEY = {"artifact": "artifact", "qualitative": "empirical-qualitative",
             "quantitative": "empirical-quantitative", "conceptual": "conceptual", "review": "review",
             "design": "design", "method": "method", "resource": "resource"}
RC = {r: ROUTES[k]["c"] for r, k in ROUTE_KEY.items()}
RT = {r: ROUTES[k]["tint"] for r, k in ROUTE_KEY.items()}

ROUTE_LONG = {
    "en": {"artifact": "Artifact & System", "qualitative": "Qualitative & Field",
           "quantitative": "Quantitative & Exp.", "conceptual": "Conceptual & Essay",
           "review": "Literature Review", "design": "Design / RtD", "method": "Method & Metric",
           "resource": "Dataset & Resource"},
    "ko": {"artifact": "아티팩트·시스템", "qualitative": "질적·현장 연구", "quantitative": "양적·실험 연구",
           "conceptual": "개념·이론 에세이", "review": "문헌 리뷰", "design": "디자인·RtD",
           "method": "방법·측정 도구", "resource": "데이터셋·자원"},
}
ROUTE_SHORT = {
    "en": {r: r for r in ROUTE_KEY},
    "ko": {"artifact": "아티팩트", "qualitative": "질적", "quantitative": "양적", "conceptual": "개념",
           "review": "리뷰", "design": "디자인", "method": "방법", "resource": "자원"},
}

VENUE_COLORS = {"CHI": "#6366f1", "CSCW": "#14b8a6", "DIS": "#f59e0b", "IUI": "#f43f5e",
                "UIST": "#8b5cf6", "Other": "#94a3b8"}

# Section-profile role names in nlp-analysis.json -> shared ROLES keys.
PROFILE_ROLE = {"Opening / Framing": "opening", "Literature / Background": "literature",
                "Methods / Formative": "method", "Artifact / Concept Development": "artifact",
                "Findings / Evaluation": "findings", "Discussion / Closing": "discussion"}
PROFILE_ROLE_LABEL = {
    "en": {"opening": "Opening / Framing", "literature": "Literature / Background",
           "method": "Methods / Formative", "artifact": "Artifact / Concept Dev.",
           "findings": "Findings / Evaluation", "discussion": "Discussion / Closing"},
    "ko": {"opening": "도입·프레이밍", "literature": "관련 연구·배경", "method": "방법·형성 연구",
           "artifact": "아티팩트·개념 개발", "findings": "결과·평가", "discussion": "논의·마무리"},
}

# Spine codes -> role colours. C (conclusion) gets a neutral swatch.
SPINE_CODE = {"O": "opening", "L": "literature", "M": "method", "A": "artifact", "F": "findings", "D": "discussion"}
CONCLUSION = {"c": "#cbd5e1", "ink": "#475569"}

FAMILY_LABEL = {
    "en": dict(SPINE_FAMILY_ORDER),
    "ko": {"artifact_capability": "아티팩트·역량", "empirical_comparison": "실증·순차 비교",
           "situated_sociotechnical": "상황적·문헌기록", "design_rtd": "디자인·RtD",
           "participatory_action": "참여·실행 연구", "conceptual_theoretical": "개념",
           "critical_normative_historical": "비판·역사", "method_measurement": "방법·평가 틀",
           "resource_benchmark": "자원", "literature_synthesis": "문헌 종합"},
}


# --------------------------------------------------------------------------
# Small drawing helpers (local; design.py stays untouched)
# --------------------------------------------------------------------------
def rect(x: float, y: float, w: float, h: float, fill: str, rx: float = 0, extra: str = "") -> str:
    return (f'<rect x="{x:.1f}" y="{y:.1f}" width="{max(w, 0):.1f}" height="{h:.1f}" rx="{rx}" '
            f'fill="{fill}"{extra}/>')


def line(x1: float, y1: float, x2: float, y2: float, color: str = LINE, w: float = 1, dash: str = "") -> str:
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{color}" '
            f'stroke-width="{w}"{d}/>')


def caps(x: float, y: float, s: str, color: str = MUTED, size: float = 11, anchor: str = "start") -> str:
    """Small panel label: uppercase + tracking for Latin text, plain semibold for Hangul."""
    if not any("\uac00" <= ch <= "\ud7a3" for ch in s):
        return t(x, y, s.upper(), size, color, 700, anchor, spacing=1.1)
    return t(x, y, s, size + 0.5, color, 700, anchor, spacing=0.2)


def card_head(x: float, y: float, w: float, label: str, title: str, sub: str = "",
              color: str = ACCENT, title_size: float = 16.5, sub_size: float = 12.5) -> tuple[str, float]:
    """Panel label, title and wrapped subtitle inside a card. Returns (svg, bottom y)."""
    out = []
    cy = y + 30
    if label:
        out.append(caps(x, cy, label, color))
        cy += 25
    for i, ln in enumerate(wrap(title, w, title_size)):
        if i:
            cy += title_size * 1.32
        out.append(t(x, cy, ln, title_size, INK, 700, spacing=-0.1))
    if sub:
        for ln in wrap(sub, w, sub_size):
            cy += sub_size * 1.5
            out.append(t(x, cy, ln, sub_size, MUTED))
    return "".join(out), cy + 8


def chip(x: float, y: float, s: str, size: float = 12, fg: str = TEXT, fill: str = SURFACE,
         stroke: str = LINE, dot: str | None = None, h: float = 26) -> tuple[str, float]:
    pad = 12
    dw = 14 if dot else 0
    w = text_width(s, size) + 2 * pad + dw
    out = [rect(x, y, w, h, fill, h / 2, f' stroke="{stroke}"')]
    if dot:
        out.append(f'<circle cx="{x + pad + 3.5:.1f}" cy="{y + h / 2:.1f}" r="3.5" fill="{dot}"/>')
    out.append(t(x + pad + dw, y + h / 2 + size * 0.36, s, size, fg, 600))
    return "".join(out), w


def swatch_legend(x: float, y: float, items: list[tuple[str, str]], size: float = 12,
                  gap: float = 22, max_x: float | None = None) -> tuple[str, float]:
    """Inline legend of rounded swatches. Wraps if ``max_x`` is given. Returns (svg, bottom y)."""
    out = []
    cx, cy = x, y
    for color, label in items:
        w = 12 + 7 + text_width(label, size)
        if max_x and cx > x and cx + w > max_x:
            cx = x
            cy += size + 12
        out.append(rect(cx, cy - size * 0.78, 12, 12, color, 3.5))
        out.append(t(cx + 19, cy + 0.5, label, size, TEXT, 500))
        cx += w + gap
    return "".join(out), cy + 6


def clip_bar(cid: str, x: float, y: float, w: float, h: float, segs: list[tuple[float, str]],
             gap_color: str = SURFACE) -> str:
    """Horizontal stacked bar with rounded ends: segs = [(width, color), ...]."""
    out = [f'<clipPath id="{cid}"><rect x="{x:.1f}" y="{y:.1f}" width="{max(w, 0.1):.1f}" height="{h}" rx="{min(h / 2, 6)}"/></clipPath>',
           f'<g clip-path="url(#{cid})">']
    cx = x
    for sw, color in segs:
        out.append(rect(cx, y, sw, h, color))
        cx += sw
    cx = x
    for sw, _ in segs[:-1]:
        cx += sw
        out.append(line(cx, y, cx, y + h, gap_color, 1.5))
    out.append("</g>")
    return "".join(out)


def lerp_color(hex1: str, hex2: str, k: float) -> str:
    k = max(0.0, min(1.0, k))
    a = [int(hex1[i:i + 2], 16) for i in (1, 3, 5)]
    b = [int(hex2[i:i + 2], 16) for i in (1, 3, 5)]
    return "#" + "".join(f"{round(p + (q - p) * k):02x}" for p, q in zip(a, b))


def finish(body: list[str], y: float, note: str, title: str, desc: str, lang: str,
           glow: tuple[str, str] = ("#6366f1", "#14b8a6")) -> str:
    svg, h = footer(M, y, W - 2 * M, note, 12)
    body.append(svg)
    return document(W, y + h + 18, title, desc, "".join(body), lang, glow=glow)


def collections_counter(items: list[str]) -> dict[str, int]:
    out: dict[str, int] = {}
    for it in items:
        out[it] = out.get(it, 0) + 1
    return out


# ==========================================================================
# 1. Corpus landscape
# ==========================================================================
LANDSCAPE = {
    "en": {
        "eyebrow": "PURPOSIVE EVIDENCE ARCHIVE · NOT VENUE FREQUENCIES",
        "title": "HCI Writing Knowledge Map: 128 Papers, 8 Routes & 11 Structural Families",
        "subtitle": "128 full-text rhetorical analyses · 20 four-level structure maps (S01–S20) · 12 body-section profiles across 4 disclosed protocols",
        "stats": ["42 verified awards", "86 unverified", "spans 1992–2026", "12 body-measured PDFs"],
        "a": "A · Archive", "left_title": "Archive Composition by Primary Route & Venue (n = 128)",
        "left_sub": "Each bar shows papers assigned to that primary writing route stacked by venue",
        "b": "B · Structure maps", "rt_title": "11 Structural Families Covered by S01–S20 (20 Deep Maps)",
        "rt_sub": "Contrasts added across RtD, empirical, synthesis, conceptual & method; single-map gaps flagged",
        "c": "C · Guardrails", "rb_title": "Recurring Epistemic & Structural Guardrails Coded in 128 Notes",
        "other": "Other (2)", "single": "single-map open", "overlap": "shared with S15",
        "footer": "Scope boundary: Counts reflect purposively sampled full-text analytical notes in this repository, not unbiased SIGCHI/ACM frequencies or target word budgets.",
        "fam": {"artifact_capability": "Artifact / capability", "empirical_comparison": "Empirical / sequential",
                "situated_sociotechnical": "Situated / documentary", "design_rtd": "Design / RtD portfolio+prose",
                "participatory_action": "Participatory (single-map open)", "conceptual_theoretical": "Conceptual / comparative",
                "critical_normative_historical": "Critical / historical genealogy", "method_measurement": "Method / evaluation rubric",
                "resource_benchmark": "Resource (single-map open)", "literature_synthesis": "Literature synthesis",
                "hybrids_multi_study": "Multi-study hybrid (S15 overlap)"},
        "motif": {"claim_evidence_calibration": "Claim–evidence–warrant calibration",
                  "paragraph_micro_handoff": "Paragraph / sentence handoff analysis",
                  "dependency_first_order": "Reader-dependency section order",
                  "power_harm_accountability": "Power, harm & accountability terms",
                  "positionality_reflexivity": "Positionality / reflexivity named",
                  "negative_tension_disclosure": "Negative case & tension disclosure",
                  "anti_ceremony_formative": "Anti-ceremony (formative / usability)",
                  "sample_version_boundary": "Source-version / sample scope bound",
                  "non_prescription_guard": "Non-prescription / anti-recipe guard"},
    },
    "ko": {
        "eyebrow": "의도적 표본 근거 아카이브 · 학회 전체 분포 아님",
        "title": "HCI 논문 작성 지식 맵: 128편 분석, 8개 기여 경로, 11개 구조 패밀리",
        "subtitle": "128편 전문 수사학 분석 · 20개 4단계 심층 구조 지도(S01–S20) · 4개 추출 프로토콜 기반 12편 본문 섹션 계측",
        "stats": ["수상 확인 42편", "미확인 86편", "연도 1992–2026", "섹션 계측 12편"],
        "a": "A · 아카이브", "left_title": "기여 경로별 × 학회별 아카이브 구성 (n = 128)",
        "left_sub": "각 막대는 분석 노트의 일차 기여 경로와 게재 학회를 함께 표시함 (총량 내림차순)",
        "b": "B · 구조 지도", "rt_title": "11개 구조 패밀리 커버리지 (S01–S20, 20개 심층 지도)",
        "rt_sub": "패밀리 내 변형 확장(S13–S20) · 단일 지도 개방 패밀리(S09, S10) 강조",
        "c": "C · 가드레일", "rb_title": "128편 분석 노트 내 주요 인식론적·구조적 가드레일 모티프",
        "other": "기타 (2)", "single": "단일 지도 개방", "overlap": "S15 공유",
        "footer": "범위 한정: 의도적으로 선정한 공개 전문 논문의 수사학 코딩 노트 분석이며, SIGCHI/ACM 전체 출판 비율이나 고정 분량 규범이 아닙니다.",
        "fam": {"artifact_capability": "아티팩트·역량 (2)", "empirical_comparison": "실증 비교·순차 (2)",
                "situated_sociotechnical": "사회기술·문헌기록 (2)", "design_rtd": "디자인·RtD (3)",
                "participatory_action": "참여·실행 연구 (1: 단일 지도)", "conceptual_theoretical": "개념·이론 비교 (2)",
                "critical_normative_historical": "비판·계보학 (2)", "method_measurement": "방법·평가 틀 (2)",
                "resource_benchmark": "데이터셋·자원 (1: 단일 지도)", "literature_synthesis": "문헌 종합·메타분석 (3)",
                "hybrids_multi_study": "다중 연구 하이브리드 (S15 공유)"},
        "motif": {"claim_evidence_calibration": "주장–근거–보증 범위 보정",
                  "paragraph_micro_handoff": "문단·문장 간 연결(handoff) 점검",
                  "dependency_first_order": "독자 이해 의존성 순서 배열",
                  "power_harm_accountability": "권력·피해·책임 관련 어휘",
                  "positionality_reflexivity": "위치성·성찰성 명시",
                  "negative_tension_disclosure": "부정 사례·긴장 공개",
                  "anti_ceremony_formative": "형식적 형성 연구·사용성 지양",
                  "sample_version_boundary": "출처 버전·표본 범위 한정",
                  "non_prescription_guard": "비처방·레시피 지양"},
    },
}


def build_landscape(data: dict, lang: str) -> str:
    S = LANDSCAPE[lang]
    comp = data["corpus_composition"]
    routes = list(comp["routes"].keys())
    totals = comp["routes"]
    vbr = comp["venue_by_route"]
    venues_main = ["CHI", "CSCW", "DIS", "IUI", "UIST"]
    motifs = data["guardrail_motifs"]["motifs"]

    body: list[str] = []
    hs, y = header(M, 36, W - 2 * M, S["eyebrow"], S["title"], S["subtitle"], ACCENT, 26)
    body.append(hs)
    y += 16
    cx = M
    for s in S["stats"]:
        svg, w = chip(cx, y, s, 12)
        body.append(svg)
        cx += w + 8
    top = y + 26 + 22

    lx, lw = M, 548
    rx, rw = M + lw + 16, W - 2 * M - lw - 16
    pad = 24

    # -- right top: structural families
    fams = comp["structure_maps_by_family"]
    rt_head, rt_y = card_head(rx + pad, top, rw - 2 * pad, S["b"], S["rt_title"], S["rt_sub"], ROUTES["design"]["c"])
    col_w = (rw - 2 * pad - 12) / 2
    ch_h, ch_g = 34, 8
    fam_y0 = rt_y + 10
    rt_h = fam_y0 - top + 6 * (ch_h + ch_g) - ch_g + 22
    # -- right bottom: guardrail motifs
    rb_top = top + rt_h + 16
    rb_head, rb_y = card_head(rx + pad, rb_top, rw - 2 * pad, S["c"], S["rb_title"], "", "#0d9488")
    m_row = 44
    rb_h = rb_y - rb_top + 4 * m_row + 12
    total_h = rt_h + 16 + rb_h

    # -- left card
    l_head, l_y = card_head(lx + pad, top, lw - 2 * pad, S["a"], S["left_title"], S["left_sub"], ACCENT)
    legend_h = 58
    row_y0 = l_y + 16
    row_h = (top + total_h - legend_h - row_y0) / len(routes)
    body.append(card(lx, top, lw, total_h))
    body.append(l_head)
    labels = ROUTE_LONG[lang]
    bar_x = lx + pad + 186
    bar_max_w = 236
    max_n = 30
    for i, r in enumerate(routes):
        ry = row_y0 + i * row_h
        mid = ry + row_h / 2
        body.append(f'<circle cx="{lx + pad + 5:.1f}" cy="{mid:.1f}" r="5" fill="{RC[r]}"/>')
        body.append(t(lx + pad + 18, mid + 4.5, labels[r], fit(labels[r], 160, 13, 11), INK, 600))
        segs = [(vbr[v][r], v) for v in venues_main]
        other = vbr["COMPASS"][r] + vbr["Findings of EMNLP"][r]
        if other:
            segs.append((other, "Other"))
        segs = [(c, v) for c, v in segs if c > 0]
        bh = 22
        widths = [(c / max_n) * bar_max_w for c, _ in segs]
        body.append(clip_bar(f"lsb{lang}{i}", bar_x, mid - bh / 2, sum(widths), bh,
                             [(w, VENUE_COLORS[v]) for w, (_, v) in zip(widths, segs)]))
        sx = bar_x
        for w, (c, _) in zip(widths, segs):
            if w >= 17:
                body.append(t(sx + w / 2, mid + 4, str(c), 11, "#ffffff", 700, "middle"))
            sx += w
        n_r = totals[r]
        pct = round(100.0 * n_r / 128)
        body.append(t(sx + 10, mid + 4.5, str(n_r), 13.5, INK, 750))
        body.append(t(sx + 10 + text_width(str(n_r), 13.5) + 5, mid + 4.5, f"({pct}%)", 12, MUTED, 500))
    leg_y = top + total_h - legend_h
    body.append(line(lx + pad, leg_y + 6, lx + lw - pad, leg_y + 6))
    items = [(VENUE_COLORS[v], f"{v} ({comp['venues'][v]})") for v in venues_main] + [(VENUE_COLORS["Other"], S["other"])]
    svg, _ = swatch_legend(lx + pad, leg_y + 34, items, 11.5, 15)
    body.append(svg)

    # -- right top render
    body.append(card(rx, top, rw, rt_h))
    body.append(rt_head)
    for idx, fam in enumerate(fams):
        col, row_i = idx // 6, idx % 6
        fx = rx + pad + col * (col_w + 12)
        fy = fam_y0 + row_i * (ch_h + ch_g)
        is_single = fam["count"] == 1 and fam["family_id"] != "hybrids_multi_study"
        is_hybrid = fam["family_id"] == "hybrids_multi_study"
        if is_single:
            fill, stroke, ink, dot = "#fffbeb", "#fcd34d", "#92400e", "#d97706"
        elif is_hybrid:
            fill, stroke, ink, dot = "#f5f3ff", "#c4b5fd", "#5b21b6", "#7c3aed"
        else:
            fill, stroke, ink, dot = SURFACE, LINE, MUTED, "#0d9488"
        body.append(rect(fx, fy, col_w, ch_h, fill, 9, f' stroke="{stroke}"'))
        body.append(f'<circle cx="{fx + 13:.1f}" cy="{fy + ch_h / 2:.1f}" r="3.5" fill="{dot}"/>')
        maps_str = ", ".join(fam["maps"])
        mw = text_width(maps_str, 11.5) + 12
        lbl = S["fam"][fam["family_id"]]
        body.append(t(fx + 24, fy + ch_h / 2 + 4.3, lbl, fit(lbl, col_w - 36 - mw, 12, 10), TEXT, 600))
        body.append(t(fx + col_w - 11, fy + ch_h / 2 + 4.2, maps_str, 11.5, ink, 700, "end"))

    # -- right bottom render
    body.append(card(rx, rb_top, rw, rb_h))
    body.append(rb_head)
    track_w = rw - 2 * pad
    for i, m in enumerate(motifs[:4]):
        my = rb_y + 10 + i * m_row
        pct, cnt = m["pct_of_128_notes"], m["note_count"]
        body.append(t(rx + pad, my + 12, S["motif"][m["id"]], 12.5, TEXT, 600))
        body.append(t(rx + rw - pad, my + 12, f"{pct:.1f}%", 12.5, INK, 750, "end"))
        body.append(t(rx + rw - pad - text_width(f"{pct:.1f}%", 12.5) - 6, my + 12, f"{cnt}/128", 11.5, MUTED, 500, "end"))
        body.append(rect(rx + pad, my + 20, track_w, 8, WASH, 4))
        body.append(rect(rx + pad, my + 20, track_w * pct / 100.0, 8, "#0d9488", 4))

    return finish(body, top + total_h + 30, S["footer"], S["title"], S["footer"], lang)


# ==========================================================================
# 2. Rhetorical map
# ==========================================================================
RHET = {
    "en": {
        "eyebrow": "STDLIB NLP · TF-IDF CENTROIDS + CLASSICAL MDS",
        "title": "Rhetorical Similarity Across 8 Routes: 2D Classical MDS & TF-IDF Cosine Matrix",
        "subtitle": "Sublinear L2 TF-IDF route centroids over cleaned analytical-note prose · Dim 1: {d1}% · Dim 2: {d2}% · Total 2D variance: {tot}% · Kruskal stress-1: {stress:.3f}",
        "desc": "Left panel shows 2D classical MDS projection of TF-IDF route centroids; right panel shows the full 8x8 cosine similarity matrix.",
        "a": "A · Projection", "l_title": "2D Classical MDS Projection of Route Vocabulary Centroids",
        "l_sub": "Node area scales with paper count (n = 6 to 30); edges mark pairs with cosine >= 0.54",
        "x": "MDS Dimension 1 ({d1}% variance)  ← Systems/Resources | Interpretive/Inquiry →",
        "y": "MDS Dim 2 ({d2}% variance explained)",
        "b": "B · Full space", "r_title": "Pairwise Cosine Similarity Matrix (Full Vector Space)",
        "r_sub": "Inspects exact full-space proximity alongside 2D projection residuals",
        "low": "0.31 (low)", "high": "0.60 (high off-diag)",
        "footer": "Caveats: stress-1 {stress:.3f} (2D flattens the space); centroid cosine rises with route size (Spearman {sp:.2f}), so small routes look far. See robustness-checks-en.svg.",
    },
    "ko": {
        "eyebrow": "표준 라이브러리 NLP · TF-IDF 중심 + 고전적 MDS",
        "title": "8개 기여 경로의 수사적 유사도: 2D 고전적 MDS와 TF-IDF 코사인 행렬",
        "subtitle": "정제된 분석 노트 산문의 sublinear L2 TF-IDF 경로 중심 · 차원 1: {d1}% · 차원 2: {d2}% · 2D 누적 분산: {tot}% · Kruskal stress-1: {stress:.3f}",
        "desc": "왼쪽은 TF-IDF 기여 경로 중심을 2D 고전적 MDS로 투영한 그림, 오른쪽은 8x8 전체 코사인 유사도 행렬입니다.",
        "a": "A · 투영", "l_title": "기여 경로 어휘 중심의 2D 고전적 MDS 투영",
        "l_sub": "노드 면적은 논문 수에 비례 (n = 6–30) · 선은 코사인 ≥ 0.54인 쌍",
        "x": "MDS 차원 1 (분산 {d1}%)  ← 시스템·자원 | 해석·탐구 →",
        "y": "MDS 차원 2 (설명 분산 {d2}%)",
        "b": "B · 전체 공간", "r_title": "쌍별 코사인 유사도 행렬 (전체 벡터 공간)",
        "r_sub": "2D 투영의 잔차와 함께 전체 공간의 실제 근접도를 확인",
        "low": "0.31 (낮음)", "high": "0.60 (비대각 최고)",
        "footer": "주의: stress-1 {stress:.3f} (2D가 공간을 평탄화함). 중심 코사인은 기여 경로 크기와 함께 커지므로(Spearman {sp:.2f}) 작은 경로가 멀어 보입니다. robustness-checks-ko.svg 참고.",
    },
}
HEAT_LO, HEAT_HI = "#f1f5f9", "#4338ca"


def build_rhetorical_map(data: dict, lang: str) -> str:
    S = RHET[lang]
    sim = data["route_similarity"]
    routes = sim["routes"]
    coords = sim["mds_coordinates"]
    mat = sim["cosine_similarity_matrix"]
    ve = sim["variance_explained_pct"]
    stress = sim["kruskal_stress_1"]
    sp = data["robustness"]["bootstrap_similarity"]["spearman_route_size_vs_mean_centroid_similarity"]
    short = ROUTE_SHORT[lang]

    body: list[str] = []
    sub = S["subtitle"].format(d1=ve["dim1"], d2=ve["dim2"], tot=ve["total_2d"], stress=stress)
    hs, y = header(M, 36, W - 2 * M, S["eyebrow"], S["title"], sub, "#0284c7", 26)
    body.append(hs)
    top = y + 24
    pad = 24
    ch = 548

    # ---- left: MDS scatter
    lx, lw = M, 572
    body.append(card(lx, top, lw, ch))
    svg, hy = card_head(lx + pad, top, lw - 2 * pad, S["a"], S["l_title"], S["l_sub"], "#0284c7")
    body.append(svg)
    px0, py0 = lx + 56, hy + 14
    pw, ph = lw - 56 - pad, top + ch - 46 - py0
    xmin, xmax = -0.82, 0.56
    ymin, ymax = -0.44, 0.68

    def mx(v: float) -> float:
        return px0 + (v - xmin) / (xmax - xmin) * pw

    def my(v: float) -> float:
        return py0 + (ymax - v) / (ymax - ymin) * ph

    body.append(rect(px0, py0, pw, ph, "#fbfcfe", 10, f' stroke="{LINE}"'))
    for gx in (-0.6, -0.4, -0.2, 0.2, 0.4):
        body.append(line(mx(gx), py0, mx(gx), py0 + ph, "#eef2f6"))
    for gy in (-0.2, 0.2, 0.4, 0.6):
        body.append(line(px0, my(gy), px0 + pw, my(gy), "#eef2f6"))
    body.append(line(mx(0), py0, mx(0), py0 + ph, "#cbd5e1", 1, "4 4"))
    body.append(line(px0, my(0), px0 + pw, my(0), "#cbd5e1", 1, "4 4"))
    body.append(t(px0 + pw / 2, py0 + ph + 26, S["x"].format(d1=ve["dim1"]), 11.5, MUTED, 600, "middle"))
    yl = S["y"].format(d2=ve["dim2"])
    body.append(f'<g transform="translate({px0 - 20:.1f} {py0 + ph / 2:.1f}) rotate(-90)">'
                + t(0, 0, yl, 11.5, MUTED, 600, "middle") + "</g>")

    cbr = {c["route"]: c for c in coords}
    for i in range(len(routes)):
        for j in range(i + 1, len(routes)):
            c = mat[i][j]
            if c >= 0.54:
                a, b = cbr[routes[i]], cbr[routes[j]]
                body.append(f'<line x1="{mx(a["x"]):.1f}" y1="{my(a["y"]):.1f}" x2="{mx(b["x"]):.1f}" y2="{my(b["y"]):.1f}" '
                            f'stroke="#94a3b8" stroke-width="{1.0 + (c - 0.53) * 18:.1f}" stroke-dasharray="3 3" '
                            f'stroke-linecap="round" opacity="0.7"/>')
    offs = {"artifact": (-10, -26, "end"), "quantitative": (4, 32, "middle"), "qualitative": (-18, -22, "end"),
            "conceptual": (22, 8, "start"), "review": (0, -24, "middle"), "design": (18, 16, "start"),
            "method": (14, 24, "start"), "resource": (18, 5, "start")}
    for c in coords:
        r = c["route"]
        cx, cy = mx(c["x"]), my(c["y"])
        rad = 6.5 + math.sqrt(c["count"]) * 2.1
        body.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{rad + 5:.1f}" fill="{RC[r]}" fill-opacity="0.12"/>')
        body.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{rad:.1f}" fill="{RC[r]}" fill-opacity="0.92" stroke="#ffffff" stroke-width="2"/>')
        dx, dy, anch = offs[r]
        lab = f"{short[r]}"
        nlab = f" (n={c['count']})"
        body.append(f'<text x="{cx + dx:.1f}" y="{cy + dy:.1f}" font-size="12.5" text-anchor="{anch}">'
                        f'<tspan fill="{INK}" font-weight="700">{esc(lab)}</tspan><tspan fill="{MUTED}" font-weight="500">{esc(nlab)}</tspan></text>')

    # ---- right: cosine matrix
    rx = lx + lw + 16
    rw = W - M - rx
    body.append(card(rx, top, rw, ch))
    svg, hy = card_head(rx + pad, top, rw - 2 * pad, S["b"], S["r_title"], S["r_sub"], ACCENT)
    body.append(svg)
    cell = 44
    lab_w = max(text_width(short[r], 12) for r in routes) + 14
    gx0 = rx + max(pad + lab_w, (rw - 8 * cell) / 2 + lab_w / 2)
    gx0 = min(gx0, rx + rw - pad - 8 * cell)
    gy0 = hy + 70
    lo_off, hi_off = 0.30, 0.61
    for j, rj in enumerate(routes):
        tx, ty = gx0 + j * cell + cell / 2 - 2, gy0 - 10
        body.append(f'<g transform="translate({tx:.1f} {ty:.1f}) rotate(-38)">' + t(0, 0, short[rj], 12, TEXT, 650) + "</g>")
    for i, ri in enumerate(routes):
        yy = gy0 + i * cell
        body.append(t(gx0 - 10, yy + cell / 2 + 3, short[ri], 12, TEXT, 650, "end"))
        for j in range(len(routes)):
            xx = gx0 + j * cell
            val = mat[i][j]
            if i == j:
                cf, tf = INK, "#ffffff"
            else:
                k = (val - lo_off) / (hi_off - lo_off)
                cf = lerp_color(HEAT_LO, HEAT_HI, k)
                tf = "#ffffff" if k > 0.56 else TEXT
            body.append(rect(xx, yy, cell - 3, cell - 3, cf, 7))
            body.append(t(xx + (cell - 3) / 2, yy + (cell - 3) / 2 + 4, f"{val:.2f}" if i != j else "1.00", 11, tf, 650, "middle"))
    cb_y = gy0 + 8 * cell + 22
    cb_w = 200
    cb_x = gx0 + (8 * cell - cb_w) / 2
    body.append(f'<defs><linearGradient id="heat{lang}" x1="0" x2="1" y1="0" y2="0">'
                f'<stop offset="0" stop-color="{HEAT_LO}"/><stop offset="1" stop-color="{HEAT_HI}"/></linearGradient></defs>')
    body.append(rect(cb_x, cb_y, cb_w, 10, f"url(#heat{lang})", 5, f' stroke="{LINE}"'))
    body.append(t(cb_x - 8, cb_y + 9, S["low"], 11, MUTED, 600, "end"))
    body.append(t(cb_x + cb_w + 8, cb_y + 9, S["high"], 11, MUTED, 600))

    note = S["footer"].format(stress=stress, sp=sp)
    return finish(body, top + ch + 30, note, S["title"], S["desc"], lang, ("#0ea5e9", "#6366f1"))


# ==========================================================================
# 3. Distinctive terms
# ==========================================================================
TERMS = {
    "en": {
        "eyebrow": "LEXICAL SIGNATURE · MONROE LOG-ODDS (DF ≥ 3, ROUTE DF ≥ 2)",
        "title": "Distinctive Rhetorical Terms by Route (Monroe Informative Dirichlet Log-Odds)",
        "subtitle": "Over-represented terms in each route's cleaned analytical prose (prior alpha = {a} tokens, vocab = {v} terms); boilerplate & IDs stripped.",
        "desc": "8 small-multiple panels displaying the top 6 positive log-odds z-score terms per writing route across 128 cleaned analytical notes.",
        "meta": "n = {n} notes · {tok:,} filtered tokens", "z": "z={z:.2f}", "df": "({d}/{n} notes)",
        "footer": "Note: terms describe the analysis notes; some restate route labels (review, resource, conceptual) or paper topics. Label-ablated lists: robustness-checks-en.svg.",
    },
    "ko": {
        "eyebrow": "어휘 서명 · Monroe log-odds (DF ≥ 3, 경로 DF ≥ 2)",
        "title": "기여 경로별 특징 어휘 (Monroe informative Dirichlet log-odds)",
        "subtitle": "각 기여 경로의 정제된 분석 노트 산문에서 과대 출현한 용어 (사전 alpha = {a} 토큰, 어휘 {v}개). 상투 문구와 ID는 제거했습니다.",
        "desc": "128편의 정제된 분석 노트에서 기여 경로마다 양의 log-odds z 점수 상위 6개 용어를 보여 주는 8개 소형 다중 패널입니다.",
        "meta": "노트 {n}편 · 필터 토큰 {tok:,}개", "z": "z={z:.2f}", "df": "({d}/{n}편)",
        "footer": "참고: 용어는 분석 노트를 묘사합니다. 일부는 경로 레이블(review, resource, conceptual)이나 논문 주제를 되풀이합니다. 레이블 제거 목록: robustness-checks-ko.svg.",
    },
}


def build_distinctive_terms(data: dict, lang: str) -> str:
    S = TERMS[lang]
    dt = data["distinctive_terms_by_route"]
    routes = list(dt["routes"].keys())
    max_z = 13.0
    body: list[str] = []
    sub = S["subtitle"].format(a=int(dt["prior_strength_tokens"]), v=dt["filtered_vocab_size"])
    hs, y = header(M, 36, W - 2 * M, S["eyebrow"], S["title"], sub, "#d97706", 26)
    body.append(hs)
    top = y + 24
    gx, gy = 16, 16
    cw = (W - 2 * M - gx) / 2
    ch = 176
    for idx, r in enumerate(routes):
        col, row = idx % 2, idx // 2
        cx, cy = M + col * (cw + gx), top + row * (ch + gy)
        info = dt["routes"][r]
        n = data["corpus_composition"]["routes"][r]
        color = RC[r]
        body.append(card(cx, cy, cw, ch))
        body.append(rect(cx + 20, cy + 18, 4, 18, color, 2))
        name = ROUTE_LONG[lang][r]
        body.append(t(cx + 32, cy + 32, name, 14.5, INK, 700))
        body.append(t(cx + 32 + text_width(name, 14.5) * 1.1 + 10, cy + 32, r, 11.5, MUTED, 500, family=MONO))
        body.append(t(cx + cw - 20, cy + 32, S["meta"].format(n=n, tok=info["route_tokens"]), 11.5, MUTED, 500, "end"))
        bar_x, bar_w = cx + 148, cw - 148 - 150
        for ti, item in enumerate(info["top_terms"][:6]):
            ty = cy + 54 + ti * 19.5
            z = item["z_score"]
            tw = (min(z, max_z) / max_z) * bar_w
            body.append(t(cx + 136, ty + 9.5, item["term"], 12.5, TEXT, 600, "end"))
            body.append(rect(bar_x, ty, bar_w, 12, WASH, 6))
            body.append(rect(bar_x, ty, tw, 12, color, 6, ' fill-opacity="0.9"'))
            zt = S["z"].format(z=z)
            body.append(t(bar_x + bar_w + 10, ty + 10, zt, 11.5, INK, 700))
            body.append(t(bar_x + bar_w + 10 + text_width(zt, 11.5) + 5, ty + 10,
                          S["df"].format(d=item["route_df"], n=n), 11, MUTED, 500))
    yb = top + 4 * (ch + gy) - gy + 30
    return finish(body, yb, S["footer"], S["title"], S["desc"], lang, ("#f59e0b", "#6366f1"))


# ==========================================================================
# 4. Section profiles
# ==========================================================================
PROFILES = {
    "en": {
        "eyebrow": "INTERNAL SECTION SHARES BY PAPER · DO NOT POOL ACROSS PROTOCOLS",
        "title": "Extracted Body Allocations Across 12 Papers (Four Protocols — Never Pooled)",
        "subtitle": "Grouped by extraction protocol (A pilot · B bbox · C dual-col spans · D single-col spans). Asterisk (*) marks spans merged by PDF reading order.",
        "desc": "Normalized six-role stacked bar chart grouped strictly by disclosure protocol A, B, C, and D across 12 measured corpus PDFs.",
        "proto": {"Protocol A": ("A", "Pilot", "counts.json"),
                  "Protocol B": ("B", "Bounding-box extraction", "empirical-sections.json"),
                  "Protocol C": ("C", "Multi-column character spans", "additional-sections.json"),
                  "Protocol D": ("D", "Single-column disjoint spans", "single-column-sections.json")},
        "proto_word": "Protocol", "sub": "{tok:,} tok · {n} sec",
        "footer": "* Aggregated extraction spans: P07 merges Concept + Conclusion (72.1%); P64 pairs Analysis & Results/Summary; P80 merges Intro+Contributions+RW (26.6%).",
    },
    "ko": {
        "eyebrow": "논문별 내부 섹션 비중 · 프로토콜 간 합산 금지",
        "title": "12편 논문의 추출 본문 배분 (4개 프로토콜, 서로 합산하지 않음)",
        "subtitle": "추출 프로토콜별로 묶음 (A 파일럿 · B 경계 상자 · C 다단 스팬 · D 1단 스팬). 별표(*)는 PDF 읽기 순서상 병합된 스팬입니다.",
        "desc": "계측한 코퍼스 PDF 12편의 본문을 6개 기능 역할 비중으로 정규화한 누적 막대 그래프이며, 공개한 추출 프로토콜 A·B·C·D별로 엄격히 나누어 묶었습니다.",
        "proto": {"Protocol A": ("A", "파일럿", "counts.json"),
                  "Protocol B": ("B", "경계 상자 추출", "empirical-sections.json"),
                  "Protocol C": ("C", "다단 문자 스팬", "additional-sections.json"),
                  "Protocol D": ("D", "1단 비중첩 스팬", "single-column-sections.json")},
        "proto_word": "프로토콜", "sub": "{tok:,} 토큰 · {n}개 섹션",
        "footer": "* 병합된 추출 스팬: P07은 개념 + 결론 병합 (72.1%), P64는 분석과 결과/요약을 한 쌍으로 묶음, P80은 서론+기여+관련 연구 병합 (26.6%).",
    },
}


def build_section_profiles(data: dict, lang: str) -> str:
    S = PROFILES[lang]
    sp = data["section_profiles_12"]
    roles = sp["role_names"]
    papers = sp["papers"]
    body: list[str] = []
    hs, y = header(M, 36, W - 2 * M, S["eyebrow"], S["title"], S["subtitle"], WARN, 26)
    body.append(hs)
    y += 30
    items = [(ROLES[PROFILE_ROLE[r]]["c"], PROFILE_ROLE_LABEL[lang][PROFILE_ROLE[r]]) for r in roles]
    svg, y = swatch_legend(M, y, items, 12.5, 26, W - M)
    body.append(svg)
    top = y + 14
    pad = 24
    bar_x = M + 392
    bar_w = W - M - pad - bar_x
    rows: list[str] = []
    cy = top + 22
    prev = None
    k = 0
    for p in papers:
        proto = p["protocol"]
        if proto != prev:
            if prev is not None:
                rows.append(line(M + pad, cy + 2, W - M - pad, cy + 2, LINE))
                cy += 18
            letter, name, src = S["proto"][proto]
            rows.append(rect(M + pad, cy, 22, 22, "#334155", 6))
            rows.append(t(M + pad + 11, cy + 15.5, letter, 12, "#ffffff", 750, "middle"))
            lab = f"{S['proto_word']} {letter} · {name}"
            rows.append(t(M + pad + 32, cy + 15.5, lab, 12.5, INK, 700))
            rows.append(t(M + pad + 32 + text_width(lab, 12.5) + 10, cy + 15.5, src, 11, MUTED, 500, family=MONO))
            cy += 34
            prev = proto
        star = " *" if p["has_aggregated_sections"] else ""
        route = ROUTE_SHORT[lang][p["primary_writing_route"]]
        rows.append(f'<text x="{M + pad:.1f}" y="{cy + 15:.1f}" font-size="12.5">'
                    f'<tspan fill="{INK}" font-weight="750">{esc(p["short_label"])}</tspan>'
                    f'<tspan fill="{TEXT}" font-weight="500">{esc(" · " + p["venue"] + " · " + route)}</tspan>'
                    f'<tspan fill="{WARN}" font-weight="750">{esc(star)}</tspan></text>')
        rows.append(t(bar_x - 14, cy + 15, S["sub"].format(tok=p["extracted_body_tokens"], n=p["section_count"]),
                      11.5, MUTED, 500, "end"))
        segs = []
        for role in roles:
            pct = p["role_shares_pct"][role]
            if pct > 0.0:
                segs.append(((pct / 100.0) * bar_w, ROLES[PROFILE_ROLE[role]]["c"], pct))
        rows.append(clip_bar(f"sp{lang}{k}", bar_x, cy + 1, sum(s[0] for s in segs), 20, [(w, c) for w, c, _ in segs]))
        sx = bar_x
        for w, _, pct in segs:
            if w >= 34:
                rows.append(t(sx + w / 2, cy + 15, f"{pct:.0f}%", 11, "#ffffff", 700, "middle"))
            sx += w
        k += 1
        cy += 32
    ch = cy - top + 6
    body.append(card(M, top, W - 2 * M, ch))
    body.extend(rows)
    return finish(body, top + ch + 30, S["footer"], S["title"], S["desc"], lang, ("#f43f5e", "#6366f1"))


# ==========================================================================
# 5. Paper-structuring flow (schematic)
# ==========================================================================
FLOW = {
    "en": {
        "eyebrow": "SCHEMATIC STRUCTURING BLUEPRINT · CONDITIONAL STARTING SPINES",
        "badge": "Grounded in 128 notes & S01–S20 (11 families)",
        "title": "Contribution-First HCI Structuring Blueprint: From Raw Evidence to Audited Outline",
        "subtitle": "Instead of habit-driven IMRaD headings, select the section spine from what readers must understand BEFORE the next claim makes sense",
        "s1_tag": "Intake & triage", "s1_title": "Evidence & Claim Intake",
        "s1_cards": [("doc", "Author Notes & Artifacts", "Code, transcripts, logs, figures", "(map real vs. missing inputs)"),
                     ("target", "Isolate Knowledge Object", "Split contribution from method,", "venue label & format track"),
                     ("warn", "Evidence Contract Guard", "Never fabricate missing metrics;", "emit % HCI-TODO[evidence]")],
        "s1_bot": ("Route candidate from 8 routes", "& 11 structural families"),
        "s2_tag": "Dependency gate",
        "s2_q": "Organizing Test: \"What must readers grasp BEFORE the next section holds?\"",
        "s2_sub": "Order sections by what later claims need first, not by IMRaD habit (see S01–S20)",
        "s3_tag": "Conditional spine archetypes (contrasted across S01–S20)",
        "s3_sub": "Colors follow the 6 functional roles (Opening, Literature, Methods, Artifact/Concept, Findings, Discussion)",
        "s4_tag": "Outline & verify", "s4_title": "4-Level Plan & Checks",
        "lvl_hdr": "Plan All 4 Levels Together",
        "lvls": ["Section: knowledge gained", "Subsection: question answered", "Paragraph: claim + evidence", "Sentence: handoff & tail-claim"],
        "vis": ("+ Optional schematic blueprint", "(Mermaid / arrows in working notes)"),
        "gate_hdr": "Three Verification Gates",
        "gates": [("Swap Test (architectures.md)", "If reordering two sections changes nothing, consolidate or re-order"),
                  ("Claim–Evidence Ledger", "Keep construct & scope boundaries consistent Abstract → Conclusion"),
                  ("latex_audit.py --todos", "Verify cites, labels & HCI-TODOs with author review before submit")],
        "footer": "Scope boundary: Schematic blueprint synthesized from S01–S20 and architectures.md; conditional starting spines, not fixed venue formulas or budgets.",
        "arch": [
            ("Artifact · Capability-First (S01 P125)", "artifact", [("Modes Preview", "opening"), ("Design Rationale", "literature"), ("Implementation", "artifact"), ("Capability Evals", "findings")]),
            ("Artifact · Formative-First (S03 P134)", "artifact", [("Formative Inquiry", "method"), ("Design Commitments", "literature"), ("System Walkthrough", "artifact"), ("Split-Role Eval", "findings")]),
            ("Empirical / Hybrid · Funnel (S15 P55)", "quantitative", [("Error Interviews (1)", "method"), ("Competing Models (2)", "literature"), ("Elimination Tests (3)", "artifact"), ("Fresh Validation (4)", "findings")]),
            ("Design / RtD · Prose & Speculative (S13, S14)", "design", [("Craft Case / Object", "artifact"), ("Priming vs. Workshop", "method"), ("Qualities / Dialectics", "findings"), ("Horizontal Grounding", "discussion")]),
            ("Conceptual · Comparative Audit (S19 P68)", "conceptual", [("Gap / Eras", "opening"), ("Unified Matrix (Tbl 1)", "literature"), ("Utility & Meta-Lens", "artifact"), ("Blind Spots / Dilemma", "discussion")]),
            ("Review / Method · Harmonized (S18, S20)", "review", [("Equations / Goals", "opening"), ("Screening & Rules", "method"), ("Facet / 4-Beat Flow", "findings"), ("Checklist / Removal", "discussion")]),
        ],
    },
    "ko": {
        "eyebrow": "논문 구조화 도식 · 고정 학회 틀이 아닌 조건부 출발점",
        "badge": "128편 분석 · S01–S20 11개 구조 패밀리 기반",
        "title": "기여 중심 HCI 논문 구조화 청사진: 근거 입력에서 4단계 개요·검증까지",
        "subtitle": "고정 IMRaD 대신, 독자가 다음 논증을 이해하기 위해 먼저 알아야 할 의존성 순서로 섹션 구조 골격을 고르고 점검합니다",
        "s1_tag": "입력 및 기여 분리", "s1_title": "자료·주장 입력",
        "s1_cards": [("doc", "원자료와 연구 노트", "코드 · 관찰 기록 · 인터뷰 · 수치", "(있는 근거와 빈틈을 먼저 구분)"),
                     ("target", "지식 객체 분리", "방법 · 주제 · 학회 형식과 분리해", "핵심 기여(질문·해석·시스템) 특정"),
                     ("warn", "근거 계약 가드레일", "미확인 수치는 지어내지 않고", "% HCI-TODO[evidence]로 보류")],
        "s1_bot": ("8개 기여 경로 · 11개 패밀리 중", "적합한 출발 경로 후보 선택"),
        "s2_tag": "의존성 질문 관문",
        "s2_q": "핵심 질문: \"다음 장을 이해하려면 독자가 지금 무엇을 먼저 알아야 하는가?\"",
        "s2_sub": "IMRaD 관습이 아니라 뒤의 주장이 필요로 하는 선행 지식 순서로 배치 (S01–S20 참고)",
        "s3_tag": "조건부 구조 골격 (S01–S20 대표 대조 6유형)",
        "s3_sub": "노드 색상은 6대 기능 역할(도입 · 관련 연구 · 방법 · 아티팩트·개념 · 결과 · 논의)을 뜻하며 필요에 따라 조합·생략합니다",
        "s4_tag": "4단계 개요 및 검증", "s4_title": "세부 설계와 점검",
        "lvl_hdr": "4단계 계층을 함께 설계",
        "lvls": ["섹션: 독자가 얻는 지식", "하위섹션: 답하는 핵심 질문", "문단: 주장 1개 + 로컬 근거", "문장: 연결 · 결론 후치 배치"],
        "vis": ("+ 선택적 도식 개요(Mermaid/화살표)로", "집필 전 작업 노트에 의존성 시각화"),
        "gate_hdr": "필수 검증 관문 3단계",
        "gates": [("맞바꾸기 시험 (Swap Test)", "인접 섹션 순서를 바꿔도 논지가 안 무너지면 통합·재배치"),
                  ("주장–근거 대조표", "초록·결론에서 측정 대상과 한계 경계를 끝까지 유지"),
                  ("latex_audit.py --todos", "참조 키·레이블·미해결 TODO를 자동 점검 후 저자가 최종 확정")],
        "footer": "범위 한정: S01–S20 심층 구조 지도에서 도출한 조건부 출발 도식이며, 고정 학회 양식이나 분량 비율을 강제하지 않습니다.",
        "arch": [
            ("시스템 · 역량 선행형 (S01 P125)", "artifact", [("상호작용 모드 개요", "opening"), ("생태 · 설계 근거", "literature"), ("계층적 구현", "artifact"), ("역량별 평가", "findings")]),
            ("시스템 · 형성 탐구 선행형 (S03 P134)", "artifact", [("형성적 인터뷰 · 문제", "method"), ("근거 기반 설계 원칙", "literature"), ("시스템 워크스루", "artifact"), ("역할 분리 평가", "findings")]),
            ("실증/하이브리드 · 순차 소거형 (S15 P55)", "quantitative", [("오류 인터뷰 (단계 1)", "method"), ("대안 모델 대조 (단계 2)", "literature"), ("순차 가설 소거 (단계 3)", "artifact"), ("신규 장치 검증 (단계 4)", "findings")]),
            ("디자인 · 산문/사변 RtD (S13, S14)", "design", [("제작 사례 · 사변 객체", "artifact"), ("배치(프라이밍) vs 워크숍", "method"), ("관계적 성질 · 변증법", "findings"), ("수평적 사례 맥락화", "discussion")]),
            ("개념 · 비교 분석형 (S19 P68, S11)", "conceptual", [("정의 공백 · 시대 구분", "opening"), ("7대 개념 비교표 / 차원", "literature"), ("효용 및 메타 기준 렌즈", "artifact"), ("공통 맹점 · 딜레마", "discussion")]),
            ("리뷰 · 방법론 정렬형 (S18 P62, S20 P12)", "review", [("수식 · 툴킷 목표(G1–G5)", "opening"), ("선별 · 개념 병합 규칙", "method"), ("요인별 분포 / 4박자 해부", "findings"), ("보고 체크리스트 · 제거 시험", "discussion")]),
        ],
    },
}


def stage_tag(x: float, y: float, n: int, label: str, color: str) -> str:
    return badge(x + 11, y + 11, str(n), color, 11, 12) + caps(x + 30, y + 15, label, color, 11)


def node_label(x: float, y: float, w: float, h: float, s: str, color: str) -> str:
    size = fit(s, w - 18, 11.5, 10)
    if text_width(s, size) <= w - 18:
        return t(x + w / 2 + 2, y + h / 2 + size * 0.36, s, size, color, 650, "middle")
    words = s.split(" ")
    best = None
    for i in range(1, len(words)):
        a, b = " ".join(words[:i]), " ".join(words[i:])
        score = max(text_width(a, 10.5), text_width(b, 10.5))
        if words[i] in ("·", "/", "&", "vs", "vs.") or words[i - 1] in ("·", "/", "&"):
            score += 1000  # never start or end a line on a separator
        if best is None or score < best[0]:
            best = (score, [a, b])
    lines = best[1] if best else wrap(s, w - 16, 10.5)[:2]
    y0 = y + h / 2 - 6.5 + 3.8
    return "".join(t(x + w / 2 + 2, y0 + i * 13, ln, 10.5, color, 650, "middle") for i, ln in enumerate(lines))


def build_structuring_flow(lang: str) -> str:
    S = FLOW[lang]
    body: list[str] = []
    hs, y = header(M, 36, W - 2 * M, S["eyebrow"], S["title"], S["subtitle"], ACCENT, 25)
    body.append(hs)
    svg, bw = chip(0, 0, S["badge"], 12, MUTED)
    body.append(f'<g transform="translate({W - M - bw:.1f} 36)">{svg}</g>')
    top = y + 26
    gap = 36
    s1x, s1w = M, 228
    s4w = 248
    s4x = W - M - s4w
    s3x = s1x + s1w + gap
    s3w = s4x - gap - s3x
    pad = 18
    c_amber = ROLES["findings"]["c"]
    c_ind = ACCENT
    c_teal = ROLES["method"]["c"]
    c_pink = ROLES["discussion"]["c"]

    # ---- stage 2 (dependency gate banner)
    q_lines = wrap(S["s2_q"], s3w - 2 * pad, 14)
    sub_lines = wrap(S["s2_sub"], s3w - 2 * pad, 12)
    s2h = 50 + len(q_lines) * 20 + len(sub_lines) * 17 + 12
    body.append(card(s3x, top, s3w, s2h, "#fffbeb", "#fcd34d"))
    body.append(stage_tag(s3x + pad, top + 14, 2, S["s2_tag"], "#b45309"))
    yy = top + 62
    for ln in q_lines:
        body.append(t(s3x + pad, yy, ln, 14, INK, 700))
        yy += 20
    for ln in sub_lines:
        body.append(t(s3x + pad, yy + 2, ln, 12, "#92400e"))
        yy += 17

    # ---- stage 3 (spines)
    s3y = top + s2h + 30
    body.append(arrow(s3x + s3w / 2, top + s2h + 4, s3x + s3w / 2, s3y - 5, c_amber, 1.8, "amb"))
    s3_inner = s3w - 2 * pad
    sub3 = wrap(S["s3_sub"], s3_inner, 12)
    lane_y0 = s3y + 50 + len(sub3) * 17 + 40
    lane_h = 74
    s3h = lane_y0 - s3y + len(S["arch"]) * lane_h + 6
    body.append(card(s3x, s3y, s3w, s3h))
    body.append(stage_tag(s3x + pad, s3y + 16, 3, S["s3_tag"], c_ind))
    yy = s3y + 62
    for ln in sub3:
        body.append(t(s3x + pad, yy, ln, 12, MUTED))
        yy += 17
    lx = s3x + pad
    for rk in ("opening", "literature", "method", "artifact", "findings", "discussion"):
        lab = ROLES[rk][lang]
        w = text_width(lab, 11) + 20
        body.append(rect(lx, yy - 6, w, 20, ROLES[rk]["tint"], 10))
        body.append(t(lx + 10, yy + 8, lab, 11, ROLES[rk]["ink"], 650))
        lx += w + 6
    ngap = 16
    nw = (s3_inner - 3 * ngap) / 4
    nh = 34
    for i, (lab, rk, nodes) in enumerate(S["arch"]):
        ly = lane_y0 + i * lane_h
        if i:
            body.append(line(s3x + pad, ly - 8, s3x + s3w - pad, ly - 8, "#eef2f6"))
        body.append(f'<circle cx="{s3x + pad + 4:.1f}" cy="{ly + 6:.1f}" r="4" fill="{RC[rk]}"/>')
        body.append(t(s3x + pad + 14, ly + 10.5, lab, 12, INK, 700))
        for ni, (ntxt, role) in enumerate(nodes):
            bx = s3x + pad + ni * (nw + ngap)
            by = ly + 22
            R = ROLES[role]
            body.append(rect(bx, by, nw, nh, R["tint"], 8))
            body.append(rect(bx, by + 7, 3.5, nh - 14, R["c"], 1.75))
            body.append(node_label(bx, by, nw, nh, ntxt, R["ink"]))
            if ni < 3:
                body.append(arrow(bx + nw + 3, by + nh / 2, bx + nw + ngap - 3, by + nh / 2, FAINT, 1.5))

    bottom = s3y + s3h

    # ---- stage 1 column
    s1h = bottom - top
    body.append(card(s1x, top, s1w, s1h))
    body.append(stage_tag(s1x + pad, top + 16, 1, S["s1_tag"], "#475569"))
    body.append(t(s1x + pad, top + 66, S["s1_title"], 16, INK, 700))
    cw = s1w - 2 * pad
    cy = top + 86
    sc_h = 104
    bot_fixed = 132
    s1_gap = (top + s1h - pad - bot_fixed - cy - 3 * sc_h) / 3
    colors = [("#475569", WASH, LINE), (c_teal, "#f0fdfa", "#99f6e4"), (WARN, WARN_TINT, "#fecdd3")]
    for i, (ic, ttl, l1, l2) in enumerate(S["s1_cards"]):
        col, fill, stroke = colors[i]
        body.append(rect(s1x + pad, cy, cw, sc_h, fill, 12, f' stroke="{stroke}"'))
        body.append(icon(ic, s1x + pad + 12, cy + 18, col, 15))
        body.append(t(s1x + pad + 34, cy + 30.5, ttl, fit(ttl, cw - 44, 13, 11), INK, 700))
        body.append(t(s1x + pad + 12, cy + 60, l1, fit(l1, cw - 22, 11.5, 10), TEXT))
        body.append(t(s1x + pad + 12, cy + 79, l2, fit(l2, cw - 22, 11.5, 10),
                      WARN if i == 2 else MUTED, 600 if i == 2 else 400,
                      family=MONO if i == 2 and lang == "en" else None))
        body.append(arrow(s1x + s1w / 2, cy + sc_h + 5, s1x + s1w / 2, cy + sc_h + s1_gap - 5, FAINT, 1.6))
        cy += sc_h + s1_gap
    bot_y = cy
    bot_h = top + s1h - pad - bot_y
    body.append(rect(s1x + pad, bot_y, cw, bot_h, "#eef2ff", 12, ' stroke="#c7d2fe"'))
    body.append(icon("layers", s1x + s1w / 2 - 9, bot_y + bot_h / 2 - 38, c_ind, 18))
    body.append(t(s1x + s1w / 2, bot_y + bot_h / 2 + 4, S["s1_bot"][0], fit(S["s1_bot"][0], cw - 16, 12.5, 10.5), INK, 700, "middle"))
    body.append(t(s1x + s1w / 2, bot_y + bot_h / 2 + 24, S["s1_bot"][1], fit(S["s1_bot"][1], cw - 16, 12.5, 10.5), c_ind, 700, "middle"))

    # stage connectors 1 -> 2/3, 3 -> 4
    body.append(arrow(s1x + s1w + 4, top + s2h / 2, s3x - 4, top + s2h / 2, "#64748b", 1.8, "dk"))
    mid3 = s3y + s3h / 2
    body.append(arrow(s1x + s1w + 4, mid3, s3x - 4, mid3, "#64748b", 1.8, "dk"))
    body.append(arrow(s3x + s3w + 4, mid3, s4x - 4, mid3, "#64748b", 1.8, "dk"))

    # ---- stage 4 column
    body.append(card(s4x, top, s4w, s1h))
    body.append(stage_tag(s4x + pad, top + 16, 4, S["s4_tag"], "#7c3aed"))
    body.append(t(s4x + pad, top + 66, S["s4_title"], 16, INK, 700))
    cw4 = s4w - 2 * pad
    by = top + 86
    blk_h = 200
    body.append(rect(s4x + pad, by, cw4, blk_h, WASH, 12, f' stroke="{LINE}"'))
    body.append(t(s4x + pad + 12, by + 24, S["lvl_hdr"], fit(S["lvl_hdr"], cw4 - 24, 12.5, 10.5), INK, 700))
    for li, lt in enumerate(S["lvls"]):
        ly = by + 38 + li * 28
        body.append(rect(s4x + pad + 10, ly, cw4 - 20, 23, SURFACE, 7, f' stroke="{LINE}"'))
        body.append(f'<circle cx="{s4x + pad + 22:.1f}" cy="{ly + 11.5:.1f}" r="7.5" fill="#7c3aed"/>')
        body.append(t(s4x + pad + 22, ly + 15.3, str(li + 1), 10, "#ffffff", 750, "middle"))
        body.append(t(s4x + pad + 36, ly + 15.5, lt, fit(lt, cw4 - 52, 11.5, 9.5), TEXT, 600))
    body.append(t(s4x + pad + 12, by + 168, S["vis"][0], fit(S["vis"][0], cw4 - 24, 11, 9.5), "#0284c7", 650))
    body.append(t(s4x + pad + 12, by + 185, S["vis"][1], fit(S["vis"][1], cw4 - 24, 11, 9.5), MUTED))
    gy = by + blk_h + 12
    body.append(arrow(s4x + s4w / 2, gy - 8, s4x + s4w / 2, gy + 12, FAINT, 1.6))
    body.append(t(s4x + pad, gy + 36, S["gate_hdr"], 13, INK, 700))
    g_top = gy + 50
    g_gap = 10
    g_h = (top + s1h - pad - g_top - 2 * g_gap) / 3
    gcols = [("#059669", "#ecfdf5", "#a7f3d0"), ("#0284c7", "#f0f9ff", "#bae6fd"), ("#ca8a04", "#fefce8", "#fde68a")]
    for gi, (gt, gs) in enumerate(S["gates"]):
        col, fill, stroke = gcols[gi]
        gy_i = g_top + gi * (g_h + g_gap)
        body.append(rect(s4x + pad, gy_i, cw4, g_h, fill, 12, f' stroke="{stroke}"'))
        g_lines = wrap(gs, cw4 - 24, 11.5)[:3]
        off = (g_h - (26 + len(g_lines) * 17)) / 2
        body.append(icon("check", s4x + pad + 11, gy_i + off + 1, col, 15))
        mono = gi == 2
        body.append(t(s4x + pad + 32, gy_i + off + 13.5, gt, fit(gt, cw4 - 42, 12.5, 10), INK, 700, family=MONO if mono else None))
        for li, ln in enumerate(g_lines):
            body.append(t(s4x + pad + 12, gy_i + off + 38 + li * 17, ln, 11.5, TEXT))

    extra = marker("amb", c_amber) + marker("dk", "#64748b")
    note_svg, nh_ = footer(M, bottom + 30, W - 2 * M, S["footer"], 12)
    body.append(note_svg)
    return document(W, bottom + 30 + nh_ + 18, S["title"], S["footer"], "".join(body), lang, extra_defs=extra)


# ==========================================================================
# 6. Robustness checks
# ==========================================================================
ROBUST = {
    "en": {
        "eyebrow": "ANALYSIS-NOTE VOCABULARY · NOT SOURCE-PAPER NORMS",
        "title": "Robustness Checks: Do Route Vocabularies Survive Chance, Label Removal and Size?",
        "subtitle": "Fixed seed {seed} · {perm} label permutations · {boot} within-route bootstrap resamples · IDF from all 128 notes",
        "desc": ("Leave-one-out nearest-centroid recall per route with and without route-label words, a permutation baseline, "
                 "route-size effects on centroid similarity, and top-term retention after label ablation."),
        "a_lab": "A · Separability", "a_title": "Can a held-out note's route be recovered from its words?",
        "a_sub": "Balanced acc. {full:.1f}% → {abl:.1f}% without label words · null p95 {p95:.1f}%, p = {p:.3f}",
        "all": "all words", "abl": "route-label words removed", "chance": "chance {c:.1f}%",
        "b_lab": "B · Size effect", "b_title": "Route size shapes centroid similarity",
        "b_sub": "Spearman(size, mean centroid cosine) = {a:.2f}; size vs mean note-pair cosine = {b:.2f}",
        "b_sub2": "Nearest neighbour by mean note-pair cosine, with bootstrap stability:",
        "cols": ["route", "centroid NN", "note-pair NN", "stable in"],
        "c_lab": "C · Label ablation",
        "c_title": "Top-6 log-odds terms kept after removing route-label words and requiring route DF ≥ 25%",
        "kept": "{k}/6 kept", "new": "new: ", "nochange": "no change",
        "footer": "Reading: routes are lexically separable well above chance, but method notes are not, resource separation depends on label words, and small-route distances are size-sensitive.",
    },
    "ko": {
        "eyebrow": "분석 노트 어휘 · 원 논문의 규범 아님",
        "title": "견고성 점검: 기여 경로 어휘는 우연·레이블 제거·크기 효과를 견디는가?",
        "subtitle": "고정 시드 {seed} · 레이블 순열 {perm}회 · 경로 내 부트스트랩 재표집 {boot}회 · IDF는 128편 전체 노트 기준",
        "desc": ("기여 경로 레이블 단어 포함·제거 조건별 leave-one-out 최근접 중심 재현율, 순열 기준선, "
                 "경로 크기가 중심 유사도에 미치는 효과, 레이블 제거 후 상위 용어 유지율을 보여 줍니다."),
        "a_lab": "A · 분리 가능성", "a_title": "보류한 노트의 기여 경로를 단어만으로 복원할 수 있는가?",
        "a_sub": "균형 정확도 {full:.1f}% → 레이블 단어 제거 시 {abl:.1f}% · 귀무 분포 p95 {p95:.1f}%, p = {p:.3f}",
        "all": "전체 단어", "abl": "경로 레이블 단어 제거", "chance": "우연 수준 {c:.1f}%",
        "b_lab": "B · 크기 효과", "b_title": "기여 경로 크기가 중심 유사도를 좌우한다",
        "b_sub": "Spearman(크기, 평균 중심 코사인) = {a:.2f} · 크기 대 평균 노트 쌍 코사인 = {b:.2f}",
        "b_sub2": "평균 노트 쌍 코사인 기준 최근접 경로와 부트스트랩 안정성:",
        "cols": ["기여 경로", "중심 최근접", "노트 쌍 최근접", "안정 비율"],
        "c_lab": "C · 레이블 제거",
        "c_title": "경로 레이블 단어를 빼고 경로 DF ≥ 25%를 요구한 뒤 남은 상위 6개 log-odds 용어",
        "kept": "6개 중 {k}개 유지", "new": "새 용어: ", "nochange": "변화 없음",
        "footer": "해석: 기여 경로는 우연보다 훨씬 높게 어휘로 구분되지만 방법 노트는 그렇지 않고, 자원 경로의 구분은 레이블 단어에 의존하며, 작은 경로 간 거리는 크기에 민감합니다.",
    },
}


def build_robustness(data: dict, lang: str) -> str:
    S = ROBUST[lang]
    rob = data["robustness"]
    full = rob["classification"]["full_vocabulary"]
    abl = rob["classification"]["route_labels_removed"]
    boot = rob["bootstrap_similarity"]
    ret = rob["log_odds_ablation"]["top6_retention"]
    counts = data["corpus_composition"]["routes"]
    routes = list(counts.keys())
    short = ROUTE_SHORT[lang]
    c_abl = "#7c3aed"
    body: list[str] = []
    sub = S["subtitle"].format(seed=rob["seed"], perm=rob["n_permutations"], boot=rob["n_bootstrap"])
    hs, y = header(M, 36, W - 2 * M, S["eyebrow"], S["title"], sub, c_abl, 26)
    body.append(hs)
    top = y + 24
    pad = 24
    ph = 470

    # ---- A
    ax, aw = M, 572
    body.append(card(ax, top, aw, ph))
    a_sub = S["a_sub"].format(full=full["balanced_accuracy"] * 100, abl=abl["balanced_accuracy"] * 100,
                              p95=full["permutation_null_balanced_accuracy_p95"] * 100, p=full["permutation_p_value"])
    svg, hy = card_head(ax + pad, top, aw - 2 * pad, S["a_lab"], S["a_title"], a_sub, c_abl, 15.5, 12)
    body.append(svg)
    svg, hy = swatch_legend(ax + pad, hy + 14, [("#cbd5e1", S["all"]), (c_abl, S["abl"])], 11.5, 20)
    body.append(svg)
    bx, bw = ax + pad + 140, 300
    chance = full["chance_balanced_accuracy"]
    rows_top = hy + 10
    row_h = (top + ph - 34 - rows_top) / len(routes)
    for i, r in enumerate(routes):
        ry = rows_top + i * row_h + (row_h - 24) / 2
        fv, av = full["per_route_recall"][r], abl["per_route_recall"][r]
        body.append(f'<circle cx="{ax + pad + 4:.1f}" cy="{ry + 12:.1f}" r="4" fill="{RC[r]}"/>')
        body.append(f'<text x="{ax + pad + 14:.1f}" y="{ry + 16:.1f}" font-size="12.5"><tspan fill="{INK}" font-weight="650">{esc(short[r])}</tspan>'
                    f'<tspan fill="{MUTED}" font-weight="400">{esc(f" (n={counts[r]})")}</tspan></text>')
        body.append(rect(bx, ry, bw, 10, WASH, 5))
        body.append(rect(bx, ry, bw * fv, 10, "#cbd5e1", 5))
        body.append(rect(bx, ry + 13, bw, 10, WASH, 5))
        body.append(rect(bx, ry + 13, bw * av, 10, c_abl, 5))
        body.append(t(bx + bw + 10, ry + 9.5, f"{fv * 100:.0f}%", 11, MUTED, 600))
        body.append(t(bx + bw + 10, ry + 22.5, f"{av * 100:.0f}%", 11, c_abl, 750))
    chx = bx + bw * chance
    body.append(line(chx, rows_top - 4, chx, top + ph - 40, WARN, 1.2, "3 3"))
    body.append(t(chx + 5, top + ph - 24, S["chance"].format(c=chance * 100), 11, WARN, 650))

    # ---- B
    bxp = ax + aw + 16
    bwp = W - M - bxp
    body.append(card(bxp, top, bwp, ph))
    b_sub = S["b_sub"].format(a=boot["spearman_route_size_vs_mean_centroid_similarity"],
                              b=boot["spearman_route_size_vs_mean_note_similarity"])
    svg, hy = card_head(bxp + pad, top, bwp - 2 * pad, S["b_lab"], S["b_title"], b_sub, "#0d9488", 15.5, 12)
    body.append(svg)
    body.append(t(bxp + pad, hy + 14, S["b_sub2"], 12, INK, 600))
    stab = boot["nearest_neighbor_stability"]
    cent = data["route_similarity"]["nearest_neighbors"]
    cxs = [bxp + pad, bxp + pad + 140, bxp + pad + 250, bxp + pad + 366]
    hy2 = hy + 44
    for cxx, lab in zip(cxs, S["cols"]):
        body.append(caps(cxx, hy2, lab, MUTED, 10))
    body.append(line(bxp + pad, hy2 + 9, bxp + bwp - pad, hy2 + 9))
    r_top = hy2 + 14
    rh = (top + ph - 16 - r_top) / len(routes)
    for i, r in enumerate(routes):
        ry = r_top + i * rh
        mid = ry + rh / 2
        if i % 2 == 0:
            body.append(rect(bxp + pad - 8, ry + 2, bwp - 2 * pad + 16, rh - 4, "#f8fafc", 8))
        st = stab[r]
        same = cent[r][0]["route"] == st["nearest_neighbor"]
        body.append(f'<circle cx="{cxs[0] + 4:.1f}" cy="{mid:.1f}" r="4" fill="{RC[r]}"/>')
        body.append(f'<text x="{cxs[0] + 14:.1f}" y="{mid + 4.3:.1f}" font-size="12.5"><tspan fill="{INK}" font-weight="650">{esc(short[r])}</tspan>'
                    f'<tspan fill="{MUTED}">{esc(f" (n={counts[r]})")}</tspan></text>')
        body.append(t(cxs[1], mid + 4.3, short[cent[r][0]["route"]], 12.5, MUTED))
        nn = st["nearest_neighbor"]
        body.append(t(cxs[2], mid + 4.3, short[nn], 12.5, INK if same else "#b45309", 750))
        share = st["share_of_resamples_same_neighbor"]
        body.append(rect(cxs[3], mid - 4, 80, 8, WASH, 4))
        body.append(rect(cxs[3], mid - 4, 80 * share, 8, "#0d9488", 4))
        body.append(t(cxs[3] + 90, mid + 4.3, f"{share * 100:.0f}%", 11.5, TEXT, 650))

    # ---- C
    cy0 = top + ph + 16
    c_w = W - 2 * M
    svg, hy = card_head(M + pad, cy0, c_w - 2 * pad, S["c_lab"], S["c_title"], "", "#db2777", 15.5)
    ch_ = hy - cy0 + 2 * 58 + 8
    body.append(card(M, cy0, c_w, ch_))
    body.append(svg)
    colw = (c_w - 2 * pad) / 4
    for i, r in enumerate(routes):
        col, row = i % 4, i // 4
        tx = M + pad + col * colw
        ty = hy + 8 + row * 58
        kept = len(ret[r]["retained"])
        new_terms = [w for w in ret[r]["ablated_top6"] if w not in ret[r]["original_top6"]][:3]
        body.append(rect(tx, ty, 4, 40, RC[r], 2))
        body.append(t(tx + 14, ty + 15, short[r], 13, INK, 700))
        kt = S["kept"].format(k=kept)
        kx = tx + 14 + text_width(short[r], 13) + 8
        kcol = "#059669" if kept == 6 else ("#b45309" if kept >= 4 else WARN)
        body.append(rect(kx, ty + 1, text_width(kt, 11) + 14, 19, kcol, 9.5, ' fill-opacity="0.1"'))
        body.append(t(kx + 7, ty + 14.5, kt, 11, kcol, 700))
        nt = (S["new"] + ", ".join(new_terms)) if new_terms else S["nochange"]
        body.append(t(tx + 14, ty + 35, nt, fit(nt, colw - 24, 11.5, 9.5), MUTED))
    return finish(body, cy0 + ch_ + 30, S["footer"], S["title"], S["desc"], lang, ("#8b5cf6", "#14b8a6"))


# ==========================================================================
# 7. Structure spines
# ==========================================================================
SPINES = {
    "en": {
        "eyebrow": "SINGLE-ANALYST ROLE CODING · NOT A TEMPLATE",
        "title": "Coded Section Spines of the 20 Structure Maps (S01–S20)",
        "subtitle": "{k} of 20 maps collapse to plain O-L-M-F-D-C; family label does not predict the top-level spine (within {w:.2f} vs between {b:.2f}, permutation p = {p:.2f}).",
        "desc": ("One row per structure map; each block is a top-level section coded by functional role. "
                 "Right columns give the collapsed spine, its distance to a plain O-L-M-F-D-C sequence and its nearest map."),
        "conclusion": "Conclusion",
        "cols": ["map · family", "top-level sections in source order", "spine", "dist. to OLMFDC", "nearest"],
        "sum": ("No standalone literature: {a} · no method section: {b} · no findings section: {c} · "
                "contribution object before method (or no method): {d}/20"),
        "read": "Top-level spines hide most within-family contrasts; the differences that matter for drafting sit in subsection and paragraph maps.",
    },
    "ko": {
        "eyebrow": "단일 분석자 역할 코딩 · 템플릿 아님",
        "title": "구조 지도 20개(S01–S20)의 섹션 구조 골격 코딩",
        "subtitle": "20개 중 {k}개가 O-L-M-F-D-C 그대로 축약됩니다. 구조 패밀리 레이블은 최상위 구조 골격을 예측하지 못합니다 (패밀리 내 {w:.2f} vs 패밀리 간 {b:.2f}, 순열 p = {p:.2f}).",
        "desc": ("구조 지도마다 한 행이며, 각 블록은 기능 역할로 코딩한 최상위 섹션입니다. "
                 "오른쪽 열은 축약한 구조 골격, O-L-M-F-D-C 순서와의 거리, 가장 가까운 지도를 보여 줍니다."),
        "conclusion": "결론",
        "cols": ["지도 · 패밀리", "원문 순서의 최상위 섹션", "구조 골격", "OLMFDC와의 거리", "최근접"],
        "sum": ("독립 관련 연구 섹션 없음: {a} · 방법 섹션 없음: {b} · 결과 섹션 없음: {c} · "
                "기여 대상이 방법보다 앞섬(또는 방법 없음): {d}/20"),
        "read": "최상위 구조 골격은 패밀리 내 대조 대부분을 가립니다. 집필에 중요한 차이는 하위섹션·문단 지도에 있습니다.",
    },
}


def spine_style(code: str) -> tuple[str, str]:
    if code in SPINE_CODE:
        return ROLES[SPINE_CODE[code]]["c"], "#ffffff"
    return CONCLUSION["c"], CONCLUSION["ink"]


def build_structure_spines(sp: dict, lang: str) -> str:
    S = SPINES[lang]
    rows = []
    for fam, _ in SPINE_FAMILY_ORDER:
        for m in sp["maps"]:
            if m["family"] == fam:
                rows.append((fam, m))
    ft = sp["family_test"]
    summ = sp["summary"]
    body: list[str] = []
    sub = S["subtitle"].format(k=len(summ["maps_matching_OLMFDC_exactly"]), w=ft["mean_within_family_distance"],
                               b=ft["mean_between_family_distance"], p=ft["permutation_p_value"])
    hs, y = header(M, 36, W - 2 * M, S["eyebrow"], S["title"], sub, "#0d9488", 26)
    body.append(hs)
    y += 30
    lx = M
    for code in "OLMAFDC":
        c, fg = spine_style(code)
        lab = ROLES[SPINE_CODE[code]][lang] if code in SPINE_CODE else S["conclusion"]
        body.append(rect(lx, y - 13, 22, 18, c, 5))
        body.append(t(lx + 11, y + 0.5, code, 10.5, fg, 750, "middle"))
        body.append(t(lx + 29, y + 0.5, lab, 12.5, TEXT, 500))
        lx += 29 + text_width(lab, 12.5) + 24
    top = y + 22
    pad = 24
    row_h = 28
    col_x = [M + pad, M + pad + 96, M + 312, M + 806, M + 900, M + 1018]
    head_y = top + 30
    rows_svg = []
    for cx_, lab in zip([col_x[0], col_x[2], col_x[3], col_x[4], col_x[5]], S["cols"]):
        rows_svg.append(caps(cx_, head_y, lab, MUTED, 10))
    rows_svg.append(line(M + pad, head_y + 10, W - M - pad, head_y + 10))
    r0 = head_y + 20
    prev = None
    for i, (fam, m) in enumerate(rows):
        yy = r0 + i * row_h
        if fam != prev and i:
            rows_svg.append(line(M + pad, yy - 1, W - M - pad, yy - 1, "#eef2f6"))
        rows_svg.append(t(col_x[0], yy + 17, m["id"], 12.5, INK, 750))
        rows_svg.append(t(col_x[0] + 34, yy + 17, m["paper"], 11.5, MUTED, 500))
        if fam != prev:
            fl = FAMILY_LABEL[lang][fam]
            rows_svg.append(t(col_x[1], yy + 17, fl, fit(fl, 196, 12, 10), TEXT, 600))
        prev = fam
        bx = col_x[2]
        for code in m["sequence"]:
            c, fg = spine_style(code)
            rows_svg.append(rect(bx, yy + 4, 44, 19, c, 5))
            rows_svg.append(t(bx + 22, yy + 17.5, code, 11, fg, 750, "middle"))
            bx += 48
        rows_svg.append(t(col_x[3], yy + 18, m["collapsed_spine"], 12, INK, 700, spacing=1, family=MONO))
        d = m["distance_to_OLMFDC"]
        rows_svg.append(rect(col_x[4], yy + 9.5, 76, 8, WASH, 4))
        if d > 0:
            rows_svg.append(rect(col_x[4], yy + 9.5, 76 * d, 8, "#0d9488", 4))
        rows_svg.append(t(col_x[4] + 84, yy + 17.5, f"{d:.2f}", 11.5, TEXT, 600))
        near = ", ".join(m["nearest"][:3]) + ("…" if len(m["nearest"]) > 3 else "")
        rows_svg.append(t(col_x[5], yy + 17.5, near, 11.5, MUTED))
    ch = r0 + len(rows) * row_h + 14 - top
    body.append(card(M, top, W - 2 * M, ch))
    body.extend(rows_svg)
    yb = top + ch + 30
    s1 = S["sum"].format(a=", ".join(summ["maps_without_standalone_literature"]),
                         b=", ".join(summ["maps_without_method_section"]),
                         c=", ".join(summ["maps_without_findings_section"]),
                         d=len(summ["maps_with_contribution_object_before_method_or_no_method"]))
    for ln in wrap(s1, W - 2 * M, 12.5):
        body.append(t(M, yb, ln, 12.5, TEXT, 600))
        yb += 19
    return finish(body, yb + 4, S["read"], S["title"], S["desc"], lang, ("#14b8a6", "#6366f1"))


# ==========================================================================
# 8. Evidence usage
# ==========================================================================
USAGE = {
    "en": {
        "eyebrow": "SKILL-INTERNAL LINKS · NOT A QUALITY RANKING",
        "title": "Which Analyzed Papers Does the Skill Actually Cite?",
        "subtitle": ("{c} of {t} notes cited across {f} skill files (corpus-index.md excluded) · verified-award {va:.0f}% vs "
                     "unverified {vu:.0f}% cited · top-10 papers hold {top:.0f}% of file citations"),
        "desc": "Per-route share of the 128 analysis notes cited by at least one skill file, most-cited papers, and uncited notes.",
        "a_lab": "A · Coverage", "a_title": "Notes cited by the skill, per primary route",
        "a_sub": "Filled = cited in ≥ 1 skill file; outline = analyzed but never cited",
        "fc": "{n} file citations",
        "b_lab": "B · Most cited", "b_title": "Most-cited papers (number of skill files)",
        "c_lab": "C · Gaps", "c_title": "{n} analyzed notes never cited by the skill",
        "cand": "Candidates to integrate as contrasts, or to leave as background notes.",
        "footer": "Larger routes (artifact, qualitative) are cited least in proportion; award status does not change citation rate. Unknown IDs found: {u}.",
        "none": "none",
    },
    "ko": {
        "eyebrow": "스킬 내부 인용 · 품질 순위 아님",
        "title": "스킬은 분석한 논문 중 무엇을 실제로 인용하는가?",
        "subtitle": ("{t}편 중 {c}편이 스킬 파일 {f}개에서 인용됨 (corpus-index.md 제외) · 수상 확인 {va:.0f}% vs "
                     "미확인 {vu:.0f}% 인용 · 상위 10편이 파일 인용의 {top:.0f}% 차지"),
        "desc": "128편 분석 노트 중 스킬 파일이 한 번 이상 인용한 비율(기여 경로별), 가장 많이 인용된 논문, 인용되지 않은 노트를 보여 줍니다.",
        "a_lab": "A · 커버리지", "a_title": "기여 경로별, 스킬이 인용한 노트",
        "a_sub": "채움 = 1개 이상의 스킬 파일에서 인용 · 윤곽선 = 분석했으나 인용되지 않음",
        "fc": "파일 인용 {n}회",
        "b_lab": "B · 최다 인용", "b_title": "가장 많이 인용된 논문 (인용한 스킬 파일 수)",
        "c_lab": "C · 공백", "c_title": "스킬이 한 번도 인용하지 않은 분석 노트 {n}편",
        "cand": "대조 사례로 통합하거나 배경 노트로 둘 후보입니다.",
        "footer": "큰 기여 경로(아티팩트, 질적)는 비율상 가장 적게 인용되며, 수상 여부는 인용률을 바꾸지 않습니다. 확인되지 않은 ID: {u}.",
        "none": "없음",
    },
}


def build_evidence_usage(u: dict, lang: str) -> str:
    S = USAGE[lang]
    short = ROUTE_SHORT[lang]
    aw = u["by_award_status"]
    body: list[str] = []
    sub = S["subtitle"].format(c=u["papers_cited"], t=u["papers_total"], f=len(u["files_scanned"]),
                               va=aw["verified_award"]["share_cited"] * 100, vu=aw["unverified"]["share_cited"] * 100,
                               top=u["top10_share_of_file_citations"] * 100)
    hs, y = header(M, 36, W - 2 * M, S["eyebrow"], S["title"], sub, "#db2777", 26)
    body.append(hs)
    top = y + 24
    pad = 24
    total_h = 530

    # ---- A
    lx, lw = M, 580
    body.append(card(lx, top, lw, total_h))
    svg, hy = card_head(lx + pad, top, lw - 2 * pad, S["a_lab"], S["a_title"], S["a_sub"], "#db2777", 15.5, 12)
    body.append(svg)
    routes = list(u["by_route"].keys())
    max_n = max(v["notes"] for v in u["by_route"].values())
    bar_x, bar_w = lx + pad + 150, 290
    r_top = hy + 8
    rh = (top + total_h - 14 - r_top) / len(routes)
    for i, r in enumerate(routes):
        v = u["by_route"][r]
        mid = r_top + i * rh + rh / 2
        color = RC[r]
        wt = bar_w * v["notes"] / max_n
        wc = bar_w * v["cited_in_skill"] / max_n
        body.append(f'<circle cx="{lx + pad + 4:.1f}" cy="{mid - 6:.1f}" r="4" fill="{color}"/>')
        body.append(t(lx + pad + 14, mid - 2, short[r], 13, INK, 700))
        body.append(t(lx + pad + 14, mid + 14, S["fc"].format(n=v["file_citations"]), 11, MUTED))
        body.append(rect(bar_x, mid - 9, wt, 18, RT[r], 9, f' stroke="{color}" stroke-opacity="0.55" stroke-width="1.2"'))
        body.append(rect(bar_x, mid - 9, wc, 18, color, 9))
        lab = f"{v['cited_in_skill']}/{v['notes']}"
        body.append(t(bar_x + wt + 10, mid + 4.5, lab, 12.5, INK, 750))
        body.append(t(bar_x + wt + 10 + text_width(lab, 12.5) + 5, mid + 4.5, f"({v['share_cited'] * 100:.0f}%)", 11.5, MUTED, 500))

    # ---- B
    rx = lx + lw + 16
    rw = W - M - rx
    bh = 270
    body.append(card(rx, top, rw, bh))
    svg, hy = card_head(rx + pad, top, rw - 2 * pad, S["b_lab"], S["b_title"], "", ACCENT, 15.5)
    body.append(svg)
    colw = (rw - 2 * pad - 20) / 2
    for i, item in enumerate(u["most_cited"][:12]):
        col, row = i // 6, i % 6
        x = rx + pad + col * (colw + 20)
        yy = hy + 22 + row * 29
        body.append(f'<circle cx="{x + 4:.1f}" cy="{yy:.1f}" r="4" fill="{RC[item["route"]]}"/>')
        pid, _, slug = item["id"].partition("-")
        body.append(f'<text x="{x + 14:.1f}" y="{yy + 4.3:.1f}" font-size="12.5"><tspan fill="{INK}" font-weight="700">{esc(pid)}</tspan>'
                    f'<tspan fill="{MUTED}">{esc(" " + slug)}</tspan></text>')
        n = str(item["skill_files_citing"])
        body.append(rect(x + colw - 24, yy - 10, 24, 20, WASH, 10))
        body.append(t(x + colw - 12, yy + 4.2, n, 11.5, INK, 750, "middle"))

    # ---- C
    cy = top + bh + 16
    chh = total_h - bh - 16
    body.append(card(rx, cy, rw, chh, "#fff7fb", "#fbcfe8"))
    svg, hy = card_head(rx + pad, cy, rw - 2 * pad, S["c_lab"], S["c_title"].format(n=len(u["papers_never_cited"])), "", "#db2777", 15.5)
    body.append(svg)
    unc = collections_counter([p["route"] for p in u["papers"] if not p["skill_files_citing"]])
    xx, ry_ = rx + pad, hy + 13
    for r in routes:
        if unc.get(r):
            s = f"{short[r]} {unc[r]}"
            w = 11 + text_width(s, 11.5)
            if xx + w > rx + rw - pad:
                xx, ry_ = rx + pad, ry_ + 20
            body.append(f'<circle cx="{xx + 3.5:.1f}" cy="{ry_ - 4:.1f}" r="3.5" fill="{RC[r]}"/>')
            body.append(t(xx + 11, ry_, s, 11.5, TEXT, 600))
            xx += w + 14
    ids = [pid.split("-", 1)[0] for pid in u["papers_never_cited"]]
    ix, iy = rx + pad, ry_ + 16
    for pid in ids:
        w = text_width(pid, 11) + 12
        if ix + w > rx + rw - pad:
            ix = rx + pad
            iy += 24
        body.append(rect(ix, iy, w, 19, SURFACE, 6, ' stroke="#fbcfe8"'))
        body.append(t(ix + 6, iy + 13.5, pid, 11, TEXT, 500, family=MONO))
        ix += w + 5
    body.append(t(rx + pad, max(iy + 42, cy + chh - 18), S["cand"], 11.5, MUTED, 500, italic=True))

    unknown = ", ".join(f"{k}: {v}" for k, v in u["unknown_ids"].items()) or S["none"]
    return finish(body, top + total_h + 30, S["footer"].format(u=unknown), S["title"], S["desc"], lang, ("#ec4899", "#6366f1"))


# ==========================================================================
def render_all(data: dict, spines: dict, usage: dict) -> dict[str, str]:
    out: dict[str, str] = {}
    for lang in LOCALES:
        out[f"corpus-landscape-{lang}.svg"] = build_landscape(data, lang)
        out[f"rhetorical-map-{lang}.svg"] = build_rhetorical_map(data, lang)
        out[f"route-distinctive-terms-{lang}.svg"] = build_distinctive_terms(data, lang)
        out[f"section-profiles-{lang}.svg"] = build_section_profiles(data, lang)
        out[f"paper-structuring-flow-{lang}.svg"] = build_structuring_flow(lang)
        out[f"robustness-checks-{lang}.svg"] = build_robustness(data, lang)
        out[f"structure-spines-{lang}.svg"] = build_structure_spines(spines, lang)
        out[f"evidence-usage-{lang}.svg"] = build_evidence_usage(usage, lang)
    return out


def main() -> int:
    parser = argparse.ArgumentParser(description="Build or check the corpus-analysis SVG assets.")
    parser.add_argument("--check", action="store_true", help="Verify committed SVGs match generated output and parse as valid XML.")
    args = parser.parse_args()

    data = json.loads(NLP_JSON.read_text(encoding="utf-8"))
    spines = json.loads(SPINES_JSON.read_text(encoding="utf-8"))
    usage = json.loads(USAGE_JSON.read_text(encoding="utf-8"))
    rendered = render_all(data, spines, usage)

    for svg_text in rendered.values():
        ET.fromstring(svg_text)  # Always validate well-formed XML

    if args.check:
        mismatches = []
        for fname, svg_text in rendered.items():
            p = ASSETS_DIR / fname
            if not p.is_file() or p.read_text(encoding="utf-8") != svg_text:
                mismatches.append(fname)
        if mismatches:
            print(json.dumps({"status": "fail", "mismatches": mismatches}), file=sys.stderr)
            return 1
        print(json.dumps({"status": "pass", "svgs": len(rendered)}))
        return 0

    for fname, svg_text in rendered.items():
        (ASSETS_DIR / fname).write_text(svg_text, encoding="utf-8")
    print(json.dumps({"status": "wrote", "svgs": list(rendered.keys())}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
