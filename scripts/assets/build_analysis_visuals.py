#!/usr/bin/env python3
"""Render archival-palette editorial SVG visualizations from nlp-analysis.json.

Outputs:
- assets/corpus-landscape-en.svg
- assets/corpus-landscape-ko.svg
- assets/rhetorical-map-en.svg
- assets/route-distinctive-terms-en.svg
- assets/section-profiles-en.svg
- assets/paper-structuring-flow-{en,ko}.svg
- assets/robustness-checks-en.svg
- assets/structure-spines-en.svg (from structure-spines.json)
- assets/evidence-usage-en.svg (from evidence-usage.json)

All figures share the repository's `#f7f5ef` archival paper canvas, `#dedad0` border,
subtle `#dfd9cd` dot grid, accessible `<title>`/`<desc>` elements, and explicit
epistemic scope disclaimers. Supports `--check` for CI/reproducibility verification.
"""

from __future__ import annotations

import argparse
import html
import json
import math
import pathlib
import sys
import xml.etree.ElementTree as ET

ROOT = pathlib.Path(__file__).resolve().parents[2]
NLP_JSON = ROOT / "research" / "measurements" / "nlp-analysis.json"
SPINES_JSON = ROOT / "research" / "measurements" / "structure-spines.json"
USAGE_JSON = ROOT / "research" / "measurements" / "evidence-usage.json"
ASSETS_DIR = ROOT / "assets"

FONT_STACK = "-apple-system,BlinkMacSystemFont,Segoe UI,Arial,Apple SD Gothic Neo,Malgun Gothic,sans-serif"

INK_DARK = "#1c2128"
INK_SEC = "#4d5562"
INK_MUTED = "#68707d"
BG_OUTER = "#f7f5ef"
BORDER_OUTER = "#dedad0"
CARD_FILL = "#fcfbf7"
CARD_ALT = "#f2eee4"
BORDER_CARD = "#dfd9cd"

ROUTE_COLORS = {
    "artifact": "#1d4ed8",
    "qualitative": "#0f766e",
    "quantitative": "#b45309",
    "conceptual": "#6d28d9",
    "review": "#be185d",
    "design": "#15803d",
    "method": "#0369a1",
    "resource": "#7c5238",
}

VENUE_COLORS = {
    "CHI": "#1d4ed8",
    "CSCW": "#0f766e",
    "DIS": "#15803d",
    "IUI": "#b45309",
    "UIST": "#6d28d9",
    "Other": "#64748b",
}

ROLE_COLORS = {
    "Opening / Framing": "#64748b",
    "Literature / Background": "#0369a1",
    "Methods / Formative": "#0f766e",
    "Artifact / Concept Development": "#1d4ed8",
    "Findings / Evaluation": "#b45309",
    "Discussion / Closing": "#6d28d9",
}

ROUTE_LABELS_EN = {
    "artifact": "Artifact & System",
    "qualitative": "Qualitative & Field",
    "quantitative": "Quantitative & Exp.",
    "conceptual": "Conceptual & Essay",
    "review": "Literature Review",
    "design": "Design / RtD",
    "method": "Method & Metric",
    "resource": "Dataset & Resource",
}

ROUTE_LABELS_KO = {
    "artifact": "아티팩트 · 시스템 (Artifact)",
    "qualitative": "질적 · 현장 연구 (Qualitative)",
    "quantitative": "양적 · 실험 연구 (Quantitative)",
    "conceptual": "개념 · 이론 에세이 (Conceptual)",
    "review": "문헌 종합 · 리뷰 (Review)",
    "design": "디자인 · RtD (Design)",
    "method": "방법 · 측정 도구 (Method)",
    "resource": "데이터셋 · 자원 (Resource)",
}


def esc(s: str) -> str:
    return html.escape(str(s), quote=True)


def svg_shell(width: int, height: int, title: str, desc: str, body: list[str]) -> str:
    header = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}" role="img" aria-labelledby="title desc">',
        f"  <title id=\"title\">{esc(title)}</title>",
        f"  <desc id=\"desc\">{esc(desc)}</desc>",
        "  <defs>",
        '    <pattern id="dots" width="24" height="24" patternUnits="userSpaceOnUse">',
        '      <circle cx="12" cy="12" r="1.1" fill="#dfd9cd"/>',
        "    </pattern>",
        "  </defs>",
        f'  <rect x="0" y="0" width="{width}" height="{height}" rx="20" fill="{BG_OUTER}" stroke="{BORDER_OUTER}" stroke-width="1.5"/>',
        f'  <rect x="16" y="16" width="{width - 32}" height="{height - 32}" rx="14" fill="url(#dots)" opacity="0.55"/>',
    ]
    return "\n".join(header + body + ["</svg>", ""])


def text_el(
    x: float,
    y: float,
    txt: str,
    size: int = 13,
    weight: str = "400",
    fill: str = INK_DARK,
    anchor: str = "start",
    extra: str = "",
) -> str:
    ex = f" {extra}" if extra else ""
    return (
        f'  <text x="{x:.1f}" y="{y:.1f}" font-family="{FONT_STACK}" '
        f'font-size="{size}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}"{ex}>{esc(txt)}</text>'
    )


def build_landscape(data: dict, lang: str) -> str:
    is_ko = lang == "ko"
    W, H = 1200, 680
    comp = data["corpus_composition"]
    routes = list(comp["routes"].keys())
    route_totals = comp["routes"]
    vbr = comp["venue_by_route"]
    venues_main = ["CHI", "CSCW", "DIS", "IUI", "UIST"]
    motifs = data["guardrail_motifs"]["motifs"]

    if is_ko:
        eyebrow = "의도적 표본 근거 아카이브 · 학회 전체 분포 아님"
        title = "HCI 논문 작성 지식 맵: 128편 분석, 8개 기여 경로, 11개 구조 패밀리"
        subtitle = "128편 전문 수사학 분석 · 20개 4단계 심층 구조 맵(S01–S20) · 4개 추출 프로토콜 기반 12편 본문 섹션 계측"
        left_title = "기여 경로별 × 학회별 아카이브 구성 (n = 128)"
        left_sub = "각 막대는 분석 노트의 일차 기여 경로와 게재 학회를 함께 표시함 (총량 내림차순)"
        right_top_title = "11개 구조 패밀리 커버리지 (S01–S20, 20개 심층 맵)"
        right_top_sub = "패밀리 내 변형 확장(S13–S20) · 단일 맵 개방 패밀리(S09, S10) 강조"
        right_bot_title = "128편 분석 노트 내 주요 인식론적 · 구조적 가드레일 모티프"
        award_pill = "수상 확인 42편 · 미확인 86편 · 연도 1992–2026 · 섹션 계측 12편"
        footer = "범위 한정: 의도적으로 선정한 공개 전문 논문의 수사학 코딩 노트 분석이며, SIGCHI/ACM 전체 출판 비율이나 고정 분량 규범이 아닙니다."
        other_label = "기타 (2)"
    else:
        eyebrow = "PURPOSIVE EVIDENCE ARCHIVE · NOT VENUE FREQUENCIES"
        title = "HCI Writing Knowledge Map: 128 Papers, 8 Routes & 11 Structural Families"
        subtitle = "128 full-text rhetorical analyses · 20 four-level structure maps (S01–S20) · 12 body-section profiles across 4 disclosed protocols"
        left_title = "Archive Composition by Primary Route & Venue (n = 128)"
        left_sub = "Each bar shows papers assigned to that primary writing route stacked by venue"
        right_top_title = "11 Structural Families Covered by S01–S20 (20 Deep Maps)"
        right_top_sub = "Contrasts added across RtD, empirical, synthesis, conceptual & method; single-map gaps flagged"
        right_bot_title = "Recurring Epistemic & Structural Guardrails Coded in 128 Notes"
        award_pill = "42 verified awards · 86 unverified · spans 1992–2026 · 12 body-measured PDFs"
        footer = "Scope boundary: Counts reflect purposively sampled full-text analytical notes in this repository, not unbiased SIGCHI/ACM frequencies or target word budgets."
        other_label = "Other (2)"

    body: list[str] = []
    # Eyebrow badge + Title + Subtitle
    pill_w = 345 if not is_ko else 356
    award_w = 450
    body.append(f'  <rect x="40" y="30" width="{pill_w}" height="24" rx="12" fill="#e6efe9" stroke="#9fc3ad" stroke-width="1"/>')
    body.append(text_el(40 + pill_w / 2, 46, eyebrow, size=11, weight="700", fill="#14532d", anchor="middle"))
    body.append(f'  <rect x="{W - 40 - award_w}" y="30" width="{award_w}" height="24" rx="12" fill="{CARD_ALT}" stroke="{BORDER_CARD}" stroke-width="1"/>')
    body.append(text_el(W - 40 - award_w / 2, 46, award_pill, size=11, weight="600", fill=INK_SEC, anchor="middle"))

    body.append(text_el(40, 82, title, size=22, weight="700", fill=INK_DARK))
    body.append(text_el(40, 104, subtitle, size=13, weight="400", fill=INK_SEC))

    # Left Card
    lx, ly, lw, lh = 40, 122, 536, 502
    body.append(f'  <rect x="{lx}" y="{ly}" width="{lw}" height="{lh}" rx="14" fill="{CARD_FILL}" stroke="{BORDER_CARD}" stroke-width="1.2"/>')
    body.append(text_el(lx + 20, ly + 28, left_title, size=15, weight="700", fill=INK_DARK))
    body.append(text_el(lx + 20, ly + 47, left_sub, size=11.5, weight="400", fill=INK_MUTED))

    # Bars: 8 routes
    max_n = 30
    bar_x = lx + (222 if is_ko else 192)
    bar_max_w = 228 if is_ko else 258
    row_y0 = ly + 74
    row_h = 47

    r_labels_ko = {
        "artifact": "아티팩트 · 시스템 (Artifact)",
        "qualitative": "질적 · 현장 (Qualitative)",
        "quantitative": "양적 · 실험 (Quantitative)",
        "conceptual": "개념 · 이론 (Conceptual)",
        "review": "문헌 종합 (Review)",
        "design": "디자인 · RtD (Design)",
        "method": "방법 · 측정 (Method)",
        "resource": "데이터셋 · 자원 (Resource)",
    }
    r_labels = r_labels_ko if is_ko else ROUTE_LABELS_EN
    for idx, r in enumerate(routes):
        ry = row_y0 + idx * row_h
        n_r = route_totals[r]
        # subtle alternating row band
        if idx % 2 == 0:
            body.append(f'  <rect x="{lx + 12}" y="{ry - 6}" width="{lw - 24}" height="38" rx="6" fill="#f7f4ec" opacity="0.75"/>')
        body.append(f'  <circle cx="{lx + 24}" cy="{ry + 13}" r="5" fill="{ROUTE_COLORS[r]}"/>')
        body.append(text_el(lx + 36, ry + 17, r_labels[r], size=12, weight="600", fill=INK_DARK))

        # Stacked venue segments
        cur_x = bar_x
        counts_by_v = [(v, vbr[v][r]) for v in venues_main]
        other_cnt = vbr["COMPASS"][r] + vbr["Findings of EMNLP"][r]
        if other_cnt:
            counts_by_v.append(("Other", other_cnt))
        for v_name, cnt in counts_by_v:
            if cnt <= 0:
                continue
            seg_w = (cnt / max_n) * bar_max_w
            body.append(f'  <rect x="{cur_x:.1f}" y="{ry + 1}" width="{seg_w:.1f}" height="24" rx="2" fill="{VENUE_COLORS[v_name]}" stroke="{CARD_FILL}" stroke-width="0.8"/>')
            if seg_w >= 17:
                body.append(text_el(cur_x + seg_w / 2, ry + 17, str(cnt), size=10.5, weight="700", fill="#ffffff", anchor="middle"))
            cur_x += seg_w
        pct = round(100.0 * n_r / 128)
        body.append(text_el(cur_x + 8, ry + 17, f"{n_r} ({pct}%)", size=12, weight="700", fill=INK_DARK))

    # Venue Legend at bottom of Left Card
    leg_y = ly + lh - 40
    body.append(f'  <line x1="{lx + 18}" y1="{leg_y - 12}" x2="{lx + lw - 18}" y2="{leg_y - 12}" stroke="{BORDER_CARD}" stroke-width="1"/>')
    leg_items = [
        ("CHI", f"CHI ({comp['venues']['CHI']})"),
        ("CSCW", f"CSCW ({comp['venues']['CSCW']})"),
        ("DIS", f"DIS ({comp['venues']['DIS']})"),
        ("IUI", f"IUI ({comp['venues']['IUI']})"),
        ("UIST", f"UIST ({comp['venues']['UIST']})"),
        ("Other", other_label),
    ]
    vx = lx + 20
    for key, txt in leg_items:
        body.append(f'  <rect x="{vx}" y="{leg_y}" width="11" height="11" rx="2" fill="{VENUE_COLORS[key]}"/>')
        body.append(text_el(vx + 15, leg_y + 10, txt, size=11, weight="600", fill=INK_SEC))
        vx += 82 if key != "Other" else 76

    # Right Top Card: 11 Structural Families
    rx, ry1, rw, rh1 = 590, 122, 570, 314
    body.append(f'  <rect x="{rx}" y="{ry1}" width="{rw}" height="{rh1}" rx="14" fill="{CARD_FILL}" stroke="{BORDER_CARD}" stroke-width="1.2"/>')
    body.append(text_el(rx + 20, ry1 + 28, right_top_title, size=15, weight="700", fill=INK_DARK))
    body.append(text_el(rx + 20, ry1 + 47, right_top_sub, size=11.5, weight="400", fill=INK_MUTED))

    fam_labels_ko = {
        "artifact_capability": "아티팩트 · 역량 (2)",
        "empirical_comparison": "실증 비교 · 순차 (2)",
        "situated_sociotechnical": "사회기술 · 문헌기록 (2)",
        "design_rtd": "디자인 · RtD (3)",
        "participatory_action": "참여 · 실행연구 (1: 단일맵)",
        "conceptual_theoretical": "개념 · 이론 비교 (2)",
        "critical_normative_historical": "비판 · 계보학 (2)",
        "method_measurement": "방법 · 평가 틀 (2)",
        "resource_benchmark": "데이터셋 · 자원 (1: 단일맵)",
        "literature_synthesis": "문헌 종합 · 메타분석 (3)",
        "hybrids_multi_study": "다중연구 하이브리드 (S15 공유)",
    }
    fam_labels_en = {
        "artifact_capability": "Artifact / capability",
        "empirical_comparison": "Empirical / sequential",
        "situated_sociotechnical": "Situated / documentary",
        "design_rtd": "Design / RtD portfolio+prose",
        "participatory_action": "Participatory (single-map open)",
        "conceptual_theoretical": "Conceptual / comparative",
        "critical_normative_historical": "Critical / historical genealogy",
        "method_measurement": "Method / evaluation rubric",
        "resource_benchmark": "Resource (single-map open)",
        "literature_synthesis": "Literature synthesis",
        "hybrids_multi_study": "Multi-study hybrid (S15 overlap)",
    }

    fams = comp["structure_maps_by_family"]
    col_w = 260
    fx0 = rx + 20
    fy0 = ry1 + 66
    for idx, fam in enumerate(fams):
        col = idx // 6
        row_i = idx % 6
        cx = fx0 + col * 274
        cy = fy0 + row_i * 39
        is_single = fam["count"] == 1 and fam["family_id"] != "hybrids_multi_study"
        is_hybrid = fam["family_id"] == "hybrids_multi_study"
        box_fill = "#fef3c7" if is_single else ("#ede9fe" if is_hybrid else "#eef5f2")
        box_stroke = "#d97706" if is_single else ("#8b5cf6" if is_hybrid else "#86b9a6")
        lbl = (fam_labels_ko if is_ko else fam_labels_en)[fam["family_id"]]
        maps_str = ", ".join(fam["maps"])
        body.append(f'  <rect x="{cx}" y="{cy}" width="{col_w}" height="31" rx="7" fill="{box_fill}" stroke="{box_stroke}" stroke-width="1"/>')
        body.append(text_el(cx + 10, cy + 20, lbl, size=11, weight="600", fill=INK_DARK))
        body.append(text_el(cx + col_w - 10, cy + 20, maps_str, size=11, weight="700", fill="#0f766e" if not is_single else "#92400e", anchor="end"))

    # Right Bottom Card: Top 4 Epistemic / Structural Guardrails
    ry2, rh2 = 450, 174
    body.append(f'  <rect x="{rx}" y="{ry2}" width="{rw}" height="{rh2}" rx="14" fill="{CARD_FILL}" stroke="{BORDER_CARD}" stroke-width="1.2"/>')
    body.append(text_el(rx + 20, ry2 + 26, right_bot_title, size=14.5, weight="700", fill=INK_DARK))

    motif_ko = {
        "claim_evidence_calibration": "주장–근거–보증 범위 보정",
        "paragraph_micro_handoff": "문단·문장 간 연결(handoff) 점검",
        "dependency_first_order": "독자 이해 의존성 순서 배열",
        "power_harm_accountability": "권력 · 피해 · 책임 관련 어휘",
        "positionality_reflexivity": "위치성 · 성찰성 명시",
        "negative_tension_disclosure": "부정 사례 · 긴장 공개",
        "anti_ceremony_formative": "형식적 형성연구 · 사용성 지양",
        "sample_version_boundary": "출처 버전 · 표본 범위 한정",
        "non_prescription_guard": "비처방 · 레시피 지양",
    }
    motif_en = {
        "claim_evidence_calibration": "Claim–evidence–warrant calibration",
        "paragraph_micro_handoff": "Paragraph / sentence handoff analysis",
        "dependency_first_order": "Reader-dependency section order",
        "power_harm_accountability": "Power, harm & accountability terms",
        "positionality_reflexivity": "Positionality / reflexivity named",
        "negative_tension_disclosure": "Negative case & tension disclosure",
        "anti_ceremony_formative": "Anti-ceremony (formative / usability)",
        "sample_version_boundary": "Source-version / sample scope bound",
        "non_prescription_guard": "Non-prescription / anti-recipe guard",
    }
    top4 = motifs[:4]
    for idx, m in enumerate(top4):
        my = ry2 + 44 + idx * 30
        mlbl = (motif_ko if is_ko else motif_en)[m["id"]]
        pct = m["pct_of_128_notes"]
        cnt = m["note_count"]
        track_x = rx + 258
        track_w = 200
        fill_w = (pct / 100.0) * track_w
        body.append(text_el(rx + 20, my + 14, mlbl, size=11.5, weight="600", fill=INK_DARK))
        body.append(f'  <rect x="{track_x}" y="{my + 3}" width="{track_w}" height="14" rx="4" fill="#ece8dc"/>')
        body.append(f'  <rect x="{track_x}" y="{my + 3}" width="{fill_w:.1f}" height="14" rx="4" fill="#0f766e"/>')
        body.append(text_el(track_x + track_w + 10, my + 14, f"{pct:.1f}% ({cnt}/128)", size=11.5, weight="700", fill=INK_SEC))

    # Footer
    body.append(text_el(40, H - 28, footer, size=11.5, weight="500", fill=INK_MUTED))
    return svg_shell(W, H, title, footer, body)


def lerp_color(hex1: str, hex2: str, t: float) -> str:
    t = max(0.0, min(1.0, t))
    r1, g1, b1 = int(hex1[1:3], 16), int(hex1[3:5], 16), int(hex1[5:7], 16)
    r2, g2, b2 = int(hex2[1:3], 16), int(hex2[3:5], 16), int(hex2[5:7], 16)
    r = round(r1 + (r2 - r1) * t)
    g = round(g1 + (g2 - g1) * t)
    b = round(b1 + (b2 - b1) * t)
    return f"#{r:02x}{g:02x}{b:02x}"


def build_rhetorical_map(data: dict) -> str:
    W, H = 1200, 686
    sim_data = data["route_similarity"]
    routes = sim_data["routes"]
    coords = sim_data["mds_coordinates"]
    mat = sim_data["cosine_similarity_matrix"]
    ve = sim_data["variance_explained_pct"]
    stress = sim_data["kruskal_stress_1"]

    title = "Rhetorical Similarity Across 8 Routes: 2D Classical MDS & TF-IDF Cosine Matrix"
    desc = "Left panel shows 2D classical MDS projection of TF-IDF route centroids; right panel shows the full 8x8 cosine similarity matrix."

    body: list[str] = []
    body.append('  <rect x="40" y="28" width="356" height="24" rx="12" fill="#e6eff6" stroke="#9fc1d9" stroke-width="1"/>')
    body.append(text_el(218, 44, "STDLIB NLP · TF-IDF CENTROIDS + CLASSICAL MDS", size=11, weight="700", fill="#075985", anchor="middle"))
    body.append(text_el(40, 80, title, size=22, weight="700", fill=INK_DARK))
    body.append(
        text_el(
            40,
            102,
            f"Sublinear L2 TF-IDF route centroids over cleaned analytical-note prose · Dim 1: {ve['dim1']}% · Dim 2: {ve['dim2']}% · Total 2D variance: {ve['total_2d']}% · Kruskal stress-1: {stress:.3f}",
            size=12.5,
            weight="400",
            fill=INK_SEC,
        )
    )

    # Left panel: MDS scatter
    lx, ly, lw, lh = 40, 120, 560, 518
    body.append(f'  <rect x="{lx}" y="{ly}" width="{lw}" height="{lh}" rx="14" fill="{CARD_FILL}" stroke="{BORDER_CARD}" stroke-width="1.2"/>')
    body.append(text_el(lx + 20, ly + 28, "2D Classical MDS Projection of Route Vocabulary Centroids", size=15, weight="700", fill=INK_DARK))
    body.append(text_el(lx + 20, ly + 46, "Node area scales with paper count (n = 6 to 30); edges mark pairs with cosine >= 0.54", size=11.5, weight="400", fill=INK_MUTED))

    # Plot box inside left card
    px0, py0, pw, ph = lx + 64, ly + 72, 450, 380
    xmin, xmax = -0.82, 0.56
    ymin, ymax = -0.44, 0.68

    def map_x(x: float) -> float:
        return px0 + (x - xmin) / (xmax - xmin) * pw

    def map_y(y: float) -> float:
        return py0 + (ymax - y) / (ymax - ymin) * ph

    # Plot frame and zero crosshairs
    body.append(f'  <rect x="{px0}" y="{py0}" width="{pw}" height="{ph}" rx="8" fill="#f8f6ef" stroke="{BORDER_CARD}" stroke-width="1"/>')
    zx, zy = map_x(0.0), map_y(0.0)
    body.append(f'  <line x1="{zx:.1f}" y1="{py0}" x2="{zx:.1f}" y2="{py0 + ph}" stroke="#c2baa8" stroke-dasharray="4 4" stroke-width="1"/>')
    body.append(f'  <line x1="{px0}" y1="{zy:.1f}" x2="{px0 + pw}" y2="{zy:.1f}" stroke="#c2baa8" stroke-dasharray="4 4" stroke-width="1"/>')
    body.append(text_el(px0 + pw / 2, py0 + ph + 26, f"MDS Dimension 1 ({ve['dim1']}% variance)  ← Systems/Resources | Interpretive/Inquiry →", size=11, weight="600", fill=INK_SEC, anchor="middle"))
    body.append(f'  <text x="{px0 - 22}" y="{py0 + ph / 2:.1f}" font-family="{FONT_STACK}" font-size="11" font-weight="600" fill="{INK_SEC}" text-anchor="middle" transform="rotate(-90 {px0 - 22} {py0 + ph / 2:.1f})">MDS Dim 2 ({ve["dim2"]}% variance explained)</text>')

    coord_by_r = {c["route"]: c for c in coords}
    for i in range(len(routes)):
        for j in range(i + 1, len(routes)):
            c = mat[i][j]
            if c >= 0.54:
                c1 = coord_by_r[routes[i]]
                c2 = coord_by_r[routes[j]]
                x1, y1 = map_x(c1["x"]), map_y(c1["y"])
                x2, y2 = map_x(c2["x"]), map_y(c2["y"])
                body.append(f'  <line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="#9ca3af" stroke-width="{1.0 + (c - 0.53) * 18:.1f}" stroke-dasharray="3 3" opacity="0.65"/>')

    label_offsets = {
        "artifact": (-10, -26, "end"),
        "quantitative": (4, 32, "middle"),
        "qualitative": (-18, -22, "end"),
        "conceptual": (22, 8, "start"),
        "review": (0, -24, "middle"),
        "design": (18, 16, "start"),
        "method": (14, 24, "start"),
        "resource": (18, 5, "start"),
    }
    for c in coords:
        r = c["route"]
        cx, cy = map_x(c["x"]), map_y(c["y"])
        rad = 6.5 + math.sqrt(c["count"]) * 2.1
        body.append(f'  <circle cx="{cx:.1f}" cy="{cy:.1f}" r="{rad:.1f}" fill="{ROUTE_COLORS[r]}" fill-opacity="0.86" stroke="#ffffff" stroke-width="2"/>')
        dx, dy, anch = label_offsets[r]
        body.append(text_el(cx + dx, cy + dy, f"{r} (n={c['count']})", size=12, weight="700", fill=INK_DARK, anchor=anch))

    # Right panel: 8x8 Cosine Similarity Matrix (sized to fit inside card comfortably!)
    rx, ry, rw, rh = 620, 120, 540, 518
    body.append(f'  <rect x="{rx}" y="{ry}" width="{rw}" height="{rh}" rx="14" fill="{CARD_FILL}" stroke="{BORDER_CARD}" stroke-width="1.2"/>')
    body.append(text_el(rx + 20, ry + 28, "Pairwise Cosine Similarity Matrix (Full Vector Space)", size=15, weight="700", fill=INK_DARK))
    body.append(text_el(rx + 20, ry + 46, "Inspects exact full-space proximity alongside 2D projection residuals", size=11.5, weight="400", fill=INK_MUTED))

    gx0, gy0, cell = rx + 122, ry + 112, 44
    min_off, max_off = 0.30, 0.61
    for j, rj in enumerate(routes):
        tx = gx0 + j * cell + cell / 2
        ty = gy0 - 10
        body.append(f'  <text x="{tx:.1f}" y="{ty:.1f}" font-family="{FONT_STACK}" font-size="11.5" font-weight="700" fill="{INK_DARK}" text-anchor="start" transform="rotate(-38 {tx:.1f} {ty:.1f})">{esc(rj)}</text>')

    for i, ri in enumerate(routes):
        y = gy0 + i * cell
        body.append(text_el(gx0 - 10, y + cell / 2 + 4, ri, size=11.5, weight="700", fill=INK_DARK, anchor="end"))
        for j, rj in enumerate(routes):
            x = gx0 + j * cell
            val = mat[i][j]
            if i == j:
                cfill = "#2d3748"
                tfill = "#ffffff"
            else:
                t = (val - min_off) / (max_off - min_off)
                cfill = lerp_color("#f3efe4", "#0f766e", t)
                tfill = "#ffffff" if t > 0.56 else INK_DARK
            body.append(f'  <rect x="{x}" y="{y}" width="{cell - 2}" height="{cell - 2}" rx="4" fill="{cfill}" stroke="{CARD_FILL}" stroke-width="1"/>')
            body.append(text_el(x + (cell - 2) / 2, y + (cell - 2) / 2 + 4, f"{val:.2f}" if i != j else "1.00", size=10.5, weight="700", fill=tfill, anchor="middle"))

    cb_y = gy0 + 8 * cell + 22
    for s in range(5):
        sw = 42
        sx = gx0 + 70 + s * sw
        col = lerp_color("#f3efe4", "#0f766e", s / 4.0)
        body.append(f'  <rect x="{sx}" y="{cb_y}" width="{sw}" height="12" fill="{col}" stroke="{BORDER_CARD}" stroke-width="0.6"/>')
    body.append(text_el(gx0 + 62, cb_y + 10, "0.31 (low)", size=10.5, weight="600", fill=INK_MUTED, anchor="end"))
    body.append(text_el(gx0 + 70 + 5 * 42 + 8, cb_y + 10, "0.60 (high off-diag)", size=10.5, weight="600", fill=INK_SEC))

    body.append(
        text_el(
            40,
            H - 20,
            f"Caveats: stress-1 {stress:.3f} (2D flattens the space); centroid cosine rises with route size (Spearman {data['robustness']['bootstrap_similarity']['spearman_route_size_vs_mean_centroid_similarity']:.2f}), so small routes look far. See robustness-checks-en.svg.",
            size=11.5,
            weight="500",
            fill=INK_MUTED,
        )
    )
    return svg_shell(W, H, title, desc, body)


def build_distinctive_terms(data: dict) -> str:
    W, H = 1200, 780
    dt = data["distinctive_terms_by_route"]
    routes = list(dt["routes"].keys())
    max_z = 13.0

    title = "Distinctive Rhetorical Terms by Route (Monroe Informative Dirichlet Log-Odds)"
    desc = "8 small-multiple panels displaying the top 6 positive log-odds z-score terms per writing route across 128 cleaned analytical notes."

    body: list[str] = []
    body.append(f'  <rect x="40" y="28" width="445" height="24" rx="12" fill="#fef3c7" stroke="#f59e0b" stroke-width="1"/>')
    body.append(text_el(262.5, 44, "LEXICAL SIGNATURE · MONROE LOG-ODDS (DF >= 3, ROUTE DF >= 2)", size=11, weight="700", fill="#92400e", anchor="middle"))
    body.append(text_el(40, 80, title, size=22, weight="700", fill=INK_DARK))
    body.append(
        text_el(
            40,
            102,
            f"Over-represented terms in each route's cleaned analytical prose (prior alpha = {int(dt['prior_strength_tokens'])} tokens, vocab = {dt['filtered_vocab_size']} terms); boilerplate & IDs stripped.",
            size=12.5,
            weight="400",
            fill=INK_SEC,
        )
    )

    # 4 rows x 2 cols grid of cards
    cw, ch = 550, 146
    gx, gy = 20, 14
    x0, y0 = 40, 120

    for idx, r in enumerate(routes):
        col = idx % 2
        row_i = idx // 2
        cx = x0 + col * (cw + gx)
        cy = y0 + row_i * (ch + gy)
        r_info = dt["routes"][r]
        n_papers = data["corpus_composition"]["routes"][r]
        color = ROUTE_COLORS[r]

        body.append(f'  <rect x="{cx}" y="{cy}" width="{cw}" height="{ch}" rx="12" fill="{CARD_FILL}" stroke="{BORDER_CARD}" stroke-width="1.2"/>')
        body.append(f'  <rect x="{cx}" y="{cy}" width="6" height="{ch}" rx="3" fill="{color}"/>')
        body.append(text_el(cx + 18, cy + 23, f"{ROUTE_LABELS_EN[r]} ({r})", size=13.5, weight="700", fill=INK_DARK))
        body.append(text_el(cx + cw - 16, cy + 23, f"n = {n_papers} notes · {r_info['route_tokens']:,} filtered tokens", size=11, weight="600", fill=INK_MUTED, anchor="end"))

        terms = r_info["top_terms"][:6]
        bar_x = cx + 132
        bar_w = 278
        for ti, item in enumerate(terms):
            ty = cy + 38 + ti * 17
            z = item["z_score"]
            tw = (min(z, max_z) / max_z) * bar_w
            body.append(text_el(cx + 124, ty + 9, item["term"], size=11.5, weight="600", fill=INK_DARK, anchor="end"))
            body.append(f'  <rect x="{bar_x}" y="{ty + 1}" width="{bar_w}" height="10" rx="3" fill="#efeae0"/>')
            body.append(f'  <rect x="{bar_x}" y="{ty + 1}" width="{tw:.1f}" height="10" rx="3" fill="{color}" opacity="0.88"/>')
            body.append(text_el(bar_x + bar_w + 8, ty + 9, f"z={z:.2f} ({item['route_df']}/{n_papers} notes)", size=10.5, weight="600", fill=INK_SEC))

    body.append(
        text_el(
            40,
            H - 18,
            "Note: terms describe the analysis notes; some restate route labels (review, resource, conceptual) or paper topics. Label-ablated lists: robustness-checks-en.svg.",
            size=11.5,
            weight="500",
            fill=INK_MUTED,
        )
    )
    return svg_shell(W, H, title, desc, body)


def build_section_profiles(data: dict) -> str:
    W, H = 1200, 690
    sp = data["section_profiles_12"]
    roles = sp["role_names"]
    papers = sp["papers"]

    title = "Extracted Body Allocations Across 12 Papers (Four Protocols — Never Pooled)"
    desc = "Normalized six-role stacked bar chart grouped strictly by disclosure protocol A, B, C, and D across 12 measured corpus PDFs."

    body: list[str] = []
    body.append(f'  <rect x="40" y="28" width="474" height="24" rx="12" fill="#fee2e2" stroke="#fca5a5" stroke-width="1"/>')
    body.append(text_el(277, 44, "INTERNAL SECTION SHARES BY PAPER · DO NOT POOL ACROSS PROTOCOLS", size=11, weight="700", fill="#991b1b", anchor="middle"))
    body.append(text_el(40, 80, title, size=22, weight="700", fill=INK_DARK))
    body.append(
        text_el(
            40,
            102,
            "Grouped by extraction protocol (A pilot · B bbox · C dual-col spans · D single-col spans). Asterisk (*) marks spans merged by PDF reading order.",
            size=12.5,
            weight="400",
            fill=INK_SEC,
        )
    )

    # Top Legend for 6 roles
    leg_x = 40
    leg_y = 118
    for role in roles:
        short_r = role.replace("Development", "Dev.")
        body.append(f'  <rect x="{leg_x}" y="{leg_y}" width="12" height="12" rx="3" fill="{ROLE_COLORS[role]}"/>')
        body.append(text_el(leg_x + 17, leg_y + 10, short_r, size=11.5, weight="600", fill=INK_DARK))
        leg_x += 192 if "Artifact" in role or "Literature" in role else 172

    # Main panel card
    px, py, pw, ph = 40, 142, 1120, 496
    body.append(f'  <rect x="{px}" y="{py}" width="{pw}" height="{ph}" rx="14" fill="{CARD_FILL}" stroke="{BORDER_CARD}" stroke-width="1.2"/>')

    bar_x = px + 362
    bar_w = 730
    cur_y = py + 18
    prev_proto = None

    for p in papers:
        proto = p["protocol"]
        if proto != prev_proto:
            if prev_proto is not None:
                body.append(f'  <line x1="{px + 18}" y1="{cur_y - 2}" x2="{px + pw - 18}" y2="{cur_y - 2}" stroke="{BORDER_CARD}" stroke-dasharray="4 3" stroke-width="1"/>')
                cur_y += 8
            proto_tag = {
                "Protocol A": "PROTOCOL A — Pilot (counts.json)",
                "Protocol B": "PROTOCOL B — Bounding-box extraction (empirical-sections.json)",
                "Protocol C": "PROTOCOL C — Multi-column character spans (additional-sections.json)",
                "Protocol D": "PROTOCOL D — Single-column disjoint spans (single-column-sections.json)",
            }[proto]
            body.append(text_el(px + 20, cur_y + 11, proto_tag, size=10.5, weight="700", fill="#475569"))
            cur_y += 18
            prev_proto = proto

        star = " *" if p["has_aggregated_sections"] else ""
        label_left = f"{p['short_label']} · {p['venue']} · {p['primary_writing_route']}{star}"
        label_sub = f"{p['extracted_body_tokens']:,} tok · {p['section_count']} sec"
        body.append(text_el(px + 20, cur_y + 15, label_left, size=12, weight="700", fill=INK_DARK))
        body.append(text_el(bar_x - 10, cur_y + 15, label_sub, size=11, weight="500", fill=INK_MUTED, anchor="end"))

        sx = bar_x
        shares = p["role_shares_pct"]
        for role in roles:
            pct = shares[role]
            if pct <= 0.0:
                continue
            seg_w = (pct / 100.0) * bar_w
            body.append(f'  <rect x="{sx:.1f}" y="{cur_y + 2}" width="{seg_w:.1f}" height="20" rx="2" fill="{ROLE_COLORS[role]}" stroke="{CARD_FILL}" stroke-width="0.7"/>')
            if seg_w >= 34:
                body.append(text_el(sx + seg_w / 2, cur_y + 16, f"{pct:.0f}%", size=10.5, weight="700", fill="#ffffff", anchor="middle"))
            sx += seg_w
        cur_y += 30

    body.append(
        text_el(
            40,
            H - 18,
            "* Aggregated extraction spans: P07 merges Concept + Conclusion (72.1%); P64 pairs Analysis & Results/Summary; P80 merges Intro+Contributions+RW (26.6%).",
            size=11.5,
            weight="500",
            fill=INK_MUTED,
        )
    )
    return svg_shell(W, H, title, desc, body)


def arrow_h(x1: float, y: float, x2: float, color: str = "#64748b", w: float = 1.6) -> list[str]:
    tip = 6.0 if x2 > x1 else -6.0
    return [
        f'  <line x1="{x1:.1f}" y1="{y:.1f}" x2="{x2 - tip:.1f}" y2="{y:.1f}" stroke="{color}" stroke-width="{w}"/>',
        f'  <polygon points="{x2:.1f},{y:.1f} {x2 - tip:.1f},{y - 3.6:.1f} {x2 - tip:.1f},{y + 3.6:.1f}" fill="{color}"/>',
    ]


def arrow_v(x: float, y1: float, y2: float, color: str = "#64748b", w: float = 1.6) -> list[str]:
    tip = 6.0 if y2 > y1 else -6.0
    return [
        f'  <line x1="{x:.1f}" y1="{y1:.1f}" x2="{x:.1f}" y2="{y2 - tip:.1f}" stroke="{color}" stroke-width="{w}"/>',
        f'  <polygon points="{x:.1f},{y2:.1f} {x - 3.6:.1f},{y2 - tip:.1f} {x + 3.6:.1f},{y2 - tip:.1f}" fill="{color}"/>',
    ]


def build_structuring_flow(lang: str) -> str:
    """Schematic 4-stage visual blueprint showing how corpus claims organize manuscript spines."""
    is_ko = lang == "ko"
    W, H = 1200, 730

    if is_ko:
        eyebrow = "논문 구조화 도식도 · 학회 고정 틀이 아닌 조건부 출발점"
        badge_r = "128편 분석 · S01–S20 11개 패밀리 기반"
        title = "기여 중심 HCI 논문 구조화 청사진: 근거 입력에서 4단계 개요·검증까지"
        subtitle = "고정 IMRaD 대신 독자가 다음 논증을 이해하기 위해 먼저 알아야 할 의존성 순서로 섹션 척추를 선택·점검합니다"
        s1_tag = "1 · 입력 및 기여 분리"
        s1_title = "자료 · 주장 입력"
        c1_t, c1_s1, c1_s2 = "원자료 & 연구 노트", "코드 · 관찰 기록 · 인터뷰 · 수치", "(있는 근거와 빈틈을 먼저 구분)"
        c2_t, c2_s1, c2_s2 = "지식 객체 분리", "방법 · 주제 · 학회 형식과 분리해", "핵심 기여(질문·해석·시스템) 특정"
        c3_t, c3_s1, c3_s2 = "근거 계약 가드레일", "미확인 수치는 지어내지 않고", "% HCI-TODO[evidence]로 보류"
        s1_bot1 = "8개 기여 경로 · 11개 패밀리 중"
        s1_bot2 = "적합한 출발 경로 후보 선택"

        s2_tag = "2 · 의존성 질문 관문 (Dependency Gate)"
        s2_q = "핵심 질문: \"다음 장을 이해하기 위해 독자가 지금 반드시 먼저 알아야 할 것은 무엇인가?\""
        s2_sub = "IMRaD 관습이 아니라 뒤의 주장이 필요로 하는 선행 지식 순서로 배치 (S01–S20 참고)"

        s3_tag = "3 · 조건부 논증 척추 (S01–S20 대표 대조 6유형)"
        s3_sub = "노드 색상은 6대 기능 역할(서론 · 문헌 · 방법 · 아티팩트/개념 · 결과 · 논의)을 뜻하며 필요에 따라 조합·생략"

        s4_tag = "4 · 4단계 개요 및 검증 루프"
        s4_title = "세부 설계 & 점검"
        lvl_hdr = "4단계 계층 동시 설계"
        lvls = [
            "① 섹션: 독자가 얻는 지식",
            "② 하위섹션: 답하는 핵심 질문",
            "③ 문단: 주장 1개 + 로컬 근거",
            "④ 문장: 연결 · 결론 후치 배치",
        ]
        vis_note = "+ 선택적 도식 개요 (Mermaid/화살표)로"
        vis_note2 = "집필 전 작업 노트에 의존성 시각화"
        gate_hdr = "필수 검증 관문 3단계"
        gates = [
            ("맞바꾸기 시험 (Swap Test)", "인접 섹션 순서를 바꿔도 논지가", "안 무너지면 통합·재배치"),
            ("주장–근거 대조표", "초록·결론에서 측정 대상과", "한계 경계를 끝까지 유지"),
            ("latex_audit.py --todos", "참조 키·레이블·미해결 TODO를", "자동 점검 후 저자가 최종 확정"),
        ]
        footer = "범위 한정: S01–S20 심층 구조 지도에서 도출한 조건부 출발 도식이며, 고정 학회 양식이나 분량 비율을 강제하지 않습니다."

        archetypes = [
            ("시스템 · 역량 선행형 (S01 P125)", "#1d4ed8", [
                ("상호작용 모드 개요", "#64748b"),
                ("생태 · 설계 근거", "#0369a1"),
                ("계층적 구현", "#1d4ed8"),
                ("역량별 평가", "#b45309"),
            ]),
            ("시스템 · 형성탐구 선행형 (S03 P134)", "#1d4ed8", [
                ("형성적 인터뷰 · 문제", "#0f766e"),
                ("근거 기반 설계 원칙", "#0369a1"),
                ("시스템 워크스루", "#1d4ed8"),
                ("역할 분리 평가", "#b45309"),
            ]),
            ("실증/하이브리드 · 순차 소거형 (S15 P55)", "#b45309", [
                ("오류 인터뷰 (단계 1)", "#0f766e"),
                ("대안 모델 대조 (단계 2)", "#0369a1"),
                ("순차 가설 소거 (단계 3)", "#1d4ed8"),
                ("신규 장치 검증 (단계 4)", "#b45309"),
            ]),
            ("디자인 · 산문/사변 RtD (S13, S14)", "#15803d", [
                ("제작 사례 · 사변 객체", "#1d4ed8"),
                ("배치(프라이밍) vs 워크숍", "#0f766e"),
                ("관계적 성질 · 변증법", "#b45309"),
                ("수평적 사례 맥락화", "#6d28d9"),
            ]),
            ("개념 · 비교 분석형 (S19 P68, S11)", "#6d28d9", [
                ("정의 공백 · 시대 구분", "#64748b"),
                ("7대 개념 비교표 / 차원", "#0369a1"),
                ("효용 및 메타 기준 렌즈", "#1d4ed8"),
                ("공통 맹점 · 딜레마", "#6d28d9"),
            ]),
            ("리뷰 · 방법론 정렬형 (S18 P62, S20 P12)", "#be185d", [
                ("수식 · 툴킷 목표(G1–G5)", "#64748b"),
                ("선별 · 개념 병합 규칙", "#0f766e"),
                ("요인별 분포 / 4박자 해부", "#b45309"),
                ("보고 체크리스트 · 제거 시험", "#6d28d9"),
            ]),
        ]
    else:
        eyebrow = "SCHEMATIC STRUCTURING BLUEPRINT · CONDITIONAL STARTING SPINES"
        badge_r = "Grounded in 128 notes & S01–S20 (11 families)"
        title = "Contribution-First HCI Structuring Blueprint: From Raw Evidence to Audited Outline"
        subtitle = "Instead of habit-driven IMRaD headings, select the section spine from what readers must understand BEFORE the next claim makes sense"
        s1_tag = "1 · INTAKE & TRIAGE"
        s1_title = "Evidence & Claim Intake"
        c1_t, c1_s1, c1_s2 = "Author Notes & Artifacts", "Code, transcripts, logs, figures", "(map real vs. missing inputs)"
        c2_t, c2_s1, c2_s2 = "Isolate Knowledge Object", "Split contribution from method,", "venue label & format track"
        c3_t, c3_s1, c3_s2 = "Evidence Contract Guard", "Never fabricate missing metrics;", "emit % HCI-TODO[evidence]"
        s1_bot1 = "Route candidate from 8 routes"
        s1_bot2 = "& 11 structural families"

        s2_tag = "2 · DEPENDENCY GATE"
        s2_q = "Organizing Test: \"What must readers grasp BEFORE the next section holds?\""
        s2_sub = "Order sections by what later claims need first, not by IMRaD habit (see S01–S20)"

        s3_tag = "3 · CONDITIONAL SPINE ARCHETYPES (CONTRASTED ACROSS S01–S20)"
        s3_sub = "Colors follow the 6 functional roles (Opening, Literature, Methods, Artifact/Concept, Findings, Discussion)"

        s4_tag = "4 · OUTLINE & VERIFY"
        s4_title = "4-Level Plan & Checks"
        lvl_hdr = "Plan All 4 Levels Together"
        lvls = [
            "1. Section: knowledge gained",
            "2. Subsection: question answered",
            "3. Paragraph: claim + evidence",
            "4. Sentence: handoff & tail-claim",
        ]
        vis_note = "+ Optional schematic blueprint"
        vis_note2 = "(Mermaid / arrows in working notes)"
        gate_hdr = "Three Verification Gates"
        gates = [
            ("Swap Test (architectures.md)", "If reordering two sections changes", "nothing, consolidate or re-order"),
            ("Claim–Evidence Ledger", "Keep construct & scope boundaries", "consistent Abstract → Conclusion"),
            ("latex_audit.py --todos", "Verify cites, labels & HCI-TODOs", "with author review before submit"),
        ]
        footer = "Scope boundary: Schematic blueprint synthesized from S01–S20 and architectures.md; conditional starting spines, not fixed venue formulas or budgets."

        archetypes = [
            ("Artifact · Capability-First (S01 P125)", "#1d4ed8", [
                ("Modes Preview", "#64748b"),
                ("Design Rationale", "#0369a1"),
                ("Implementation", "#1d4ed8"),
                ("Capability Evals", "#b45309"),
            ]),
            ("Artifact · Formative-First (S03 P134)", "#1d4ed8", [
                ("Formative Inquiry", "#0f766e"),
                ("Design Commitments", "#0369a1"),
                ("System Walkthrough", "#1d4ed8"),
                ("Split-Role Eval", "#b45309"),
            ]),
            ("Empirical / Hybrid · Funnel (S15 P55)", "#b45309", [
                ("Error Interviews (1)", "#0f766e"),
                ("Competing Models (2)", "#0369a1"),
                ("Elimination Tests (3)", "#1d4ed8"),
                ("Fresh Validation (4)", "#b45309"),
            ]),
            ("Design / RtD · Prose & Speculative (S13, S14)", "#15803d", [
                ("Craft Case / Object", "#1d4ed8"),
                ("Priming vs. Workshop", "#0f766e"),
                ("Qualities / Dialectics", "#b45309"),
                ("Horizontal Grounding", "#6d28d9"),
            ]),
            ("Conceptual · Comparative Audit (S19 P68)", "#6d28d9", [
                ("Gap / Eras", "#64748b"),
                ("Unified Matrix (Tbl 1)", "#0369a1"),
                ("Utility & Meta-Lens", "#1d4ed8"),
                ("Blind Spots / Dilemma", "#6d28d9"),
            ]),
            ("Review / Method · Harmonized (S18, S20)", "#be185d", [
                ("Equations / Goals", "#64748b"),
                ("Screening & Rules", "#0f766e"),
                ("Facet / 4-Beat Flow", "#b45309"),
                ("Checklist / Removal", "#6d28d9"),
            ]),
        ]

    body: list[str] = []
    # Eyebrows & Titles
    pill_l_w = 446 if not is_ko else 390
    pill_r_w = 344 if not is_ko else 306
    body.append(f'  <rect x="40" y="28" width="{pill_l_w}" height="24" rx="12" fill="#e6eff6" stroke="#9fc1d9" stroke-width="1"/>')
    body.append(text_el(40 + pill_l_w / 2, 44, eyebrow, size=11, weight="700", fill="#075985", anchor="middle"))
    body.append(f'  <rect x="{W - 40 - pill_r_w}" y="28" width="{pill_r_w}" height="24" rx="12" fill="{CARD_ALT}" stroke="{BORDER_CARD}" stroke-width="1"/>')
    body.append(text_el(W - 40 - pill_r_w / 2, 44, badge_r, size=11, weight="600", fill=INK_SEC, anchor="middle"))

    body.append(text_el(40, 80, title, size=22, weight="700", fill=INK_DARK))
    body.append(text_el(40, 102, subtitle, size=12.5, weight="400", fill=INK_SEC))

    # --- STAGE 1 CARD (LEFT) ---
    s1x, s1y, s1w, s1h = 40, 122, 222, 558
    body.append(f'  <rect x="{s1x}" y="{s1y}" width="{s1w}" height="{s1h}" rx="14" fill="{CARD_FILL}" stroke="{BORDER_CARD}" stroke-width="1.2"/>')
    body.append(f'  <rect x="{s1x + 14}" y="{s1y + 14}" width="134" height="22" rx="11" fill="#edf2f7" stroke="#cbd5e1" stroke-width="1"/>')
    body.append(text_el(s1x + 81, s1y + 29, s1_tag, size=10.5, weight="700", fill="#334155", anchor="middle"))
    body.append(text_el(s1x + 16, s1y + 58, s1_title, size=15, weight="700", fill=INK_DARK))

    sub_cards = [
        (s1y + 76, "#f8fafc", "#cbd5e1", c1_t, c1_s1, c1_s2),
        (s1y + 194, "#eef5f2", "#86b9a6", c2_t, c2_s1, c2_s2),
        (s1y + 312, "#fef2f2", "#fca5a5", c3_t, c3_s1, c3_s2),
    ]
    for i, (cy, bg, st, ct, cs1, cs2) in enumerate(sub_cards):
        body.append(f'  <rect x="{s1x + 14}" y="{cy}" width="{s1w - 28}" height="92" rx="10" fill="{bg}" stroke="{st}" stroke-width="1.1"/>')
        body.append(text_el(s1x + 24, cy + 24, ct, size=12.5, weight="700", fill=INK_DARK))
        body.append(text_el(s1x + 24, cy + 47, cs1, size=11, weight="500", fill=INK_SEC))
        body.append(text_el(s1x + 24, cy + 65, cs2, size=11, weight="600", fill="#991b1b" if i == 2 else INK_MUTED))
        if i < 2:
            body.extend(arrow_v(s1x + s1w / 2, cy + 92, cy + 118, "#64748b", 1.5))

    # Bottom route pill in Stage 1
    body.extend(arrow_v(s1x + s1w / 2, s1y + 404, s1y + 430, "#64748b", 1.5))
    body.append(f'  <rect x="{s1x + 14}" y="{s1y + 430}" width="{s1w - 28}" height="106" rx="10" fill="{CARD_ALT}" stroke="#b8af9e" stroke-width="1.1"/>')
    body.append(text_el(s1x + s1w / 2, s1y + 474, s1_bot1, size=11.5, weight="700", fill=INK_DARK, anchor="middle"))
    body.append(text_el(s1x + s1w / 2, s1y + 494, s1_bot2, size=11.5, weight="700", fill="#0f766e", anchor="middle"))

    # Arrow Stage 1 -> Stage 2/3
    body.extend(arrow_h(s1x + s1w, 160, 286, "#475569", 1.8))
    body.extend(arrow_h(s1x + s1w, 444, 286, "#475569", 1.8))

    # --- STAGE 2 BANNER (TOP CENTER) ---
    s2x, s2y, s2w, s2h = 286, 122, 608, 76
    s2_pill_w = 240 if is_ko else 174
    body.append(f'  <rect x="{s2x}" y="{s2y}" width="{s2w}" height="{s2h}" rx="12" fill="#fffbeb" stroke="#f59e0b" stroke-width="1.3"/>')
    body.append(f'  <rect x="{s2x + 16}" y="{s2y + 10}" width="{s2_pill_w}" height="20" rx="10" fill="#fef3c7" stroke="#d97706" stroke-width="0.9"/>')
    body.append(text_el(s2x + 16 + s2_pill_w / 2, s2y + 24, s2_tag, size=10.5, weight="700", fill="#92400e", anchor="middle"))
    body.append(text_el(s2x + 16, s2y + 48, s2_q, size=12.5, weight="700", fill=INK_DARK))
    body.append(text_el(s2x + 16, s2y + 66, s2_sub, size=11, weight="400", fill=INK_SEC))

    # Downward arrow Stage 2 -> Stage 3
    body.extend(arrow_v(s2x + s2w / 2, s2y + s2h, 218, "#d97706", 1.8))

    # --- STAGE 3 CENTER CARD (6 SPINES) ---
    s3x, s3y, s3w, s3h = 286, 218, 608, 462
    body.append(f'  <rect x="{s3x}" y="{s3y}" width="{s3w}" height="{s3h}" rx="14" fill="{CARD_FILL}" stroke="{BORDER_CARD}" stroke-width="1.2"/>')
    body.append(text_el(s3x + 18, s3y + 26, s3_tag, size=14, weight="700", fill=INK_DARK))
    body.append(text_el(s3x + 18, s3y + 44, s3_sub, size=10.8, weight="400", fill=INK_MUTED))

    lane_y0 = s3y + 58
    lane_h = 66
    node_w = 129
    node_h = 30
    gap = 18
    nx0 = s3x + 18

    for idx, (arch_lbl, accent, nodes) in enumerate(archetypes):
        ly = lane_y0 + idx * lane_h
        body.append(f'  <rect x="{s3x + 12}" y="{ly}" width="{s3w - 24}" height="58" rx="8" fill="#f7f4ec" stroke="#e5dfd2" stroke-width="0.9"/>')
        body.append(f'  <circle cx="{s3x + 24}" cy="{ly + 12}" r="4" fill="{accent}"/>')
        body.append(text_el(s3x + 34, ly + 16, arch_lbl, size=11, weight="700", fill=INK_DARK))

        for ni, (ntxt, ncol) in enumerate(nodes):
            bx = nx0 + ni * (node_w + gap)
            by = ly + 22
            body.append(f'  <rect x="{bx}" y="{by}" width="{node_w}" height="{node_h}" rx="6" fill="#ffffff" stroke="{ncol}" stroke-width="1.4"/>')
            body.append(f'  <rect x="{bx}" y="{by}" width="5" height="{node_h}" rx="2" fill="{ncol}"/>')
            body.append(text_el(bx + node_w / 2 + 2, by + 19, ntxt, size=10.5, weight="600", fill=INK_DARK, anchor="middle"))
            if ni < 3:
                body.extend(arrow_h(bx + node_w, by + node_h / 2, bx + node_w + gap, "#64748b", 1.4))

    # Arrow Stage 3 -> Stage 4
    body.extend(arrow_h(s3x + s3w, 444, 918, "#475569", 1.8))

    # --- STAGE 4 CARD (RIGHT) ---
    s4x, s4y, s4w, s4h = 918, 122, 242, 558
    body.append(f'  <rect x="{s4x}" y="{s4y}" width="{s4w}" height="{s4h}" rx="14" fill="{CARD_FILL}" stroke="{BORDER_CARD}" stroke-width="1.2"/>')
    body.append(f'  <rect x="{s4x + 14}" y="{s4y + 14}" width="140" height="22" rx="11" fill="#f3e8ff" stroke="#c084fc" stroke-width="1"/>')
    body.append(text_el(s4x + 84, s4y + 29, s4_tag, size=10.5, weight="700", fill="#6b21a8", anchor="middle"))
    body.append(text_el(s4x + 16, s4y + 58, s4_title, size=15, weight="700", fill=INK_DARK))

    # Top block in Stage 4: 4-level cascade + optional visual blueprint
    b4_y = s4y + 72
    body.append(f'  <rect x="{s4x + 14}" y="{b4_y}" width="{s4w - 28}" height="184" rx="10" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.1"/>')
    body.append(text_el(s4x + 24, b4_y + 22, lvl_hdr, size=12, weight="700", fill=INK_DARK))
    for li, lt in enumerate(lvls):
        ly_i = b4_y + 34 + li * 26
        body.append(f'  <rect x="{s4x + 22}" y="{ly_i}" width="{s4w - 44}" height="21" rx="5" fill="#ffffff" stroke="#d8dee6" stroke-width="0.9"/>')
        body.append(text_el(s4x + 30, ly_i + 14, lt, size=10.5, weight="600", fill=INK_DARK))
    body.append(text_el(s4x + 24, b4_y + 153, vis_note, size=10.2, weight="600", fill="#0369a1"))
    body.append(text_el(s4x + 24, b4_y + 169, vis_note2, size=10.2, weight="500", fill=INK_MUTED))

    body.extend(arrow_v(s4x + s4w / 2, b4_y + 184, b4_y + 206, "#64748b", 1.5))

    # Verification Gates block in Stage 4
    g_y0 = b4_y + 206
    body.append(text_el(s4x + 16, g_y0 + 16, gate_hdr, size=12.5, weight="700", fill=INK_DARK))
    for gi, (gt, gs1, gs2) in enumerate(gates):
        gy = g_y0 + 26 + gi * 82
        bg_g = "#ecfdf5" if gi == 0 else ("#f0f9ff" if gi == 1 else "#fefce8")
        st_g = "#6ee7b7" if gi == 0 else ("#7dd3fc" if gi == 1 else "#fde047")
        body.append(f'  <rect x="{s4x + 14}" y="{gy}" width="{s4w - 28}" height="72" rx="9" fill="{bg_g}" stroke="{st_g}" stroke-width="1.1"/>')
        body.append(text_el(s4x + 24, gy + 21, gt, size=11.5, weight="700", fill=INK_DARK))
        body.append(text_el(s4x + 24, gy + 41, gs1, size=10.3, weight="500", fill=INK_SEC))
        body.append(text_el(s4x + 24, gy + 57, gs2, size=10.3, weight="600", fill=INK_SEC))

    body.append(text_el(40, H - 20, footer, size=11.5, weight="500", fill=INK_MUTED))
    return svg_shell(W, H, title, footer, body)


def build_robustness(data: dict) -> str:
    W, H = 1200, 740
    rob = data["robustness"]
    cls_full = rob["classification"]["full_vocabulary"]
    cls_abl = rob["classification"]["route_labels_removed"]
    boot = rob["bootstrap_similarity"]
    ret = rob["log_odds_ablation"]["top6_retention"]
    counts = data["corpus_composition"]["routes"]
    routes = list(counts.keys())

    title = "Robustness Checks: Do Route Vocabularies Survive Chance, Label Removal and Size?"
    desc = (
        "Leave-one-out nearest-centroid recall per route with and without route-label words, a permutation baseline, "
        "route-size effects on centroid similarity, and top-term retention after label ablation."
    )
    body: list[str] = []
    body.append('  <rect x="40" y="28" width="420" height="24" rx="12" fill="#ede9fe" stroke="#c4b5fd" stroke-width="1"/>')
    body.append(text_el(250, 44, "ANALYSIS-NOTE VOCABULARY · NOT SOURCE-PAPER NORMS", size=11, weight="700", fill="#5b21b6", anchor="middle"))
    body.append(text_el(40, 80, title, size=22, weight="700", fill=INK_DARK))
    body.append(text_el(
        40, 102,
        f"Fixed seed {rob['seed']} · {rob['n_permutations']} label permutations · {rob['n_bootstrap']} within-route bootstrap resamples · IDF from all 128 notes",
        size=12.5, fill=INK_SEC,
    ))

    # Panel A: per-route recall
    ax, ay, aw, ah = 40, 120, 560, 410
    body.append(f'  <rect x="{ax}" y="{ay}" width="{aw}" height="{ah}" rx="14" fill="{CARD_FILL}" stroke="{BORDER_CARD}" stroke-width="1.2"/>')
    body.append(text_el(ax + 20, ay + 28, "A · Can a held-out note's route be recovered from its words?", size=14.5, weight="700"))
    body.append(text_el(
        ax + 20, ay + 48,
        f"Balanced acc. {cls_full['balanced_accuracy'] * 100:.1f}% → {cls_abl['balanced_accuracy'] * 100:.1f}% without label words · "
        f"null p95 {cls_full['permutation_null_balanced_accuracy_p95'] * 100:.1f}%, p = {cls_full['permutation_p_value']:.3f}",
        size=11, fill=INK_SEC,
    ))
    bx, bw = ax + 170, 300
    body.append(f'  <rect x="{ax + 20}" y="{ay + 62}" width="12" height="10" rx="2" fill="#94a3b8"/>')
    body.append(text_el(ax + 38, ay + 71, "all words", size=10.5, weight="600", fill=INK_SEC))
    body.append(f'  <rect x="{ax + 110}" y="{ay + 62}" width="12" height="10" rx="2" fill="#5b21b6"/>')
    body.append(text_el(ax + 128, ay + 71, "route-label words removed", size=10.5, weight="600", fill=INK_SEC))
    chance_x = bx + bw * cls_full["chance_balanced_accuracy"]
    for i, r in enumerate(routes):
        ry = ay + 92 + i * 38
        f_val = cls_full["per_route_recall"][r]
        a_val = cls_abl["per_route_recall"][r]
        body.append(text_el(ax + 20, ry + 14, f"{r} (n={counts[r]})", size=11.5, weight="600"))
        body.append(f'  <rect x="{bx}" y="{ry}" width="{bw}" height="11" rx="3" fill="#efeae0"/>')
        body.append(f'  <rect x="{bx}" y="{ry}" width="{bw * f_val:.1f}" height="11" rx="3" fill="#94a3b8"/>')
        body.append(f'  <rect x="{bx}" y="{ry + 13}" width="{bw}" height="11" rx="3" fill="#efeae0"/>')
        body.append(f'  <rect x="{bx}" y="{ry + 13}" width="{bw * a_val:.1f}" height="11" rx="3" fill="#5b21b6"/>')
        body.append(text_el(bx + bw + 8, ry + 10, f"{f_val * 100:.0f}%", size=10.5, weight="600", fill=INK_SEC))
        body.append(text_el(bx + bw + 8, ry + 23, f"{a_val * 100:.0f}%", size=10.5, weight="700", fill="#5b21b6"))
    body.append(f'  <line x1="{chance_x:.1f}" y1="{ay + 86}" x2="{chance_x:.1f}" y2="{ay + 92 + 8 * 38 - 6}" stroke="#b91c1c" stroke-width="1" stroke-dasharray="3 3"/>')
    body.append(text_el(chance_x + 4, ay + 92 + 8 * 38 + 6, "chance 12.5%", size=10, weight="600", fill="#b91c1c"))

    # Panel B: size effect
    bxp, byp, bwp, bhp = 620, 120, 540, 410
    body.append(f'  <rect x="{bxp}" y="{byp}" width="{bwp}" height="{bhp}" rx="14" fill="{CARD_FILL}" stroke="{BORDER_CARD}" stroke-width="1.2"/>')
    body.append(text_el(bxp + 20, byp + 28, "B · Route size shapes centroid similarity", size=14.5, weight="700"))
    body.append(text_el(
        bxp + 20, byp + 48,
        f"Spearman(size, mean centroid cosine) = {boot['spearman_route_size_vs_mean_centroid_similarity']:.2f}; "
        f"size vs mean note-pair cosine = {boot['spearman_route_size_vs_mean_note_similarity']:.2f}",
        size=11, fill=INK_SEC,
    ))
    body.append(text_el(bxp + 20, byp + 66, "Nearest neighbour by mean note-pair cosine, with bootstrap stability:", size=11, weight="600", fill=INK_DARK))
    stab = boot["nearest_neighbor_stability"]
    cent = data["route_similarity"]["nearest_neighbors"]
    body.append(text_el(bxp + 20, byp + 92, "route", size=10.5, weight="700", fill=INK_MUTED))
    body.append(text_el(bxp + 150, byp + 92, "centroid NN", size=10.5, weight="700", fill=INK_MUTED))
    body.append(text_el(bxp + 280, byp + 92, "note-pair NN", size=10.5, weight="700", fill=INK_MUTED))
    body.append(text_el(bxp + 410, byp + 92, "stable in", size=10.5, weight="700", fill=INK_MUTED))
    for i, r in enumerate(routes):
        ry = byp + 116 + i * 34
        if i % 2 == 0:
            body.append(f'  <rect x="{bxp + 12}" y="{ry - 16}" width="{bwp - 24}" height="28" rx="6" fill="{CARD_ALT}"/>')
        st = stab[r]
        same = cent[r][0]["route"] == st["nearest_neighbor"]
        body.append(text_el(bxp + 20, ry + 3, f"{r} (n={counts[r]})", size=11.5, weight="600"))
        body.append(text_el(bxp + 150, ry + 3, cent[r][0]["route"], size=11.5, fill=INK_SEC))
        body.append(text_el(bxp + 280, ry + 3, st["nearest_neighbor"], size=11.5, weight="700", fill=INK_DARK if same else "#b45309"))
        share = st["share_of_resamples_same_neighbor"]
        body.append(f'  <rect x="{bxp + 410}" y="{ry - 7}" width="80" height="10" rx="3" fill="#efeae0"/>')
        body.append(f'  <rect x="{bxp + 410}" y="{ry - 7}" width="{80 * share:.1f}" height="10" rx="3" fill="#0f766e"/>')
        body.append(text_el(bxp + 496, ry + 3, f"{share * 100:.0f}%", size=10.5, weight="600", fill=INK_SEC))

    # Panel C: log-odds retention
    cy, ch = 546, 150
    body.append(f'  <rect x="40" y="{cy}" width="1120" height="{ch}" rx="14" fill="{CARD_FILL}" stroke="{BORDER_CARD}" stroke-width="1.2"/>')
    body.append(text_el(60, cy + 26, "C · Top-6 log-odds terms kept after removing route-label words and requiring route DF ≥ 25%", size=14.5, weight="700"))
    for i, r in enumerate(routes):
        col, row_i = i % 4, i // 4
        tx = 60 + col * 276
        ty = cy + 52 + row_i * 50
        kept = len(ret[r]["retained"])
        new_terms = [t for t in ret[r]["ablated_top6"] if t not in ret[r]["original_top6"]][:3]
        color = ROUTE_COLORS[r]
        body.append(f'  <rect x="{tx}" y="{ty - 12}" width="6" height="34" rx="3" fill="{color}"/>')
        body.append(text_el(tx + 14, ty + 2, f"{r}: {kept}/6 kept", size=12, weight="700", fill=INK_DARK))
        body.append(text_el(tx + 14, ty + 18, ("new: " + ", ".join(new_terms)) if new_terms else "no change", size=10.5, fill=INK_SEC))

    body.append(text_el(
        40, H - 22,
        "Reading: routes are lexically separable well above chance, but method notes are not, resource separation depends on label words, and small-route distances are size-sensitive.",
        size=11.5, weight="500", fill=INK_MUTED,
    ))
    return svg_shell(W, H, title, desc, body)


SPINE_ROLE_COLORS = {
    "O": "#64748b",
    "L": "#0369a1",
    "M": "#0f766e",
    "A": "#1d4ed8",
    "F": "#b45309",
    "D": "#6d28d9",
    "C": "#a8a29e",
}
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


def build_structure_spines(sp: dict) -> str:
    rows = []
    for fam, label in SPINE_FAMILY_ORDER:
        for m in sp["maps"]:
            if m["family"] == fam:
                rows.append((label, m))
    row_h = 27
    top = 168
    W = 1200
    H = top + len(rows) * row_h + 92
    ft = sp["family_test"]
    summ = sp["summary"]

    title = "Coded Section Spines of the 20 Structure Maps (S01–S20)"
    desc = (
        "One row per structure map; each block is a top-level section coded by functional role. "
        "Right columns give the collapsed spine, its distance to a plain O-L-M-F-D-C sequence and its nearest map."
    )
    body: list[str] = []
    body.append('  <rect x="40" y="28" width="380" height="24" rx="12" fill="#e7f3ef" stroke="#9cc9bb" stroke-width="1"/>')
    body.append(text_el(230, 44, "SINGLE-ANALYST ROLE CODING · NOT A TEMPLATE", size=11, weight="700", fill="#0f5f53", anchor="middle"))
    body.append(text_el(40, 80, title, size=22, weight="700"))
    body.append(text_el(
        40, 102,
        f"{len(summ['maps_matching_OLMFDC_exactly'])} of 20 maps collapse to plain O-L-M-F-D-C; family label does not predict the top-level spine "
        f"(within {ft['mean_within_family_distance']:.2f} vs between {ft['mean_between_family_distance']:.2f}, permutation p = {ft['permutation_p_value']:.2f}).",
        size=12.5, fill=INK_SEC,
    ))
    lx = 40
    for code, label in [("O", "Opening"), ("L", "Literature"), ("M", "Method"), ("A", "Artifact / concept"),
                        ("F", "Findings"), ("D", "Discussion"), ("C", "Conclusion")]:
        body.append(f'  <rect x="{lx}" y="118" width="16" height="14" rx="3" fill="{SPINE_ROLE_COLORS[code]}"/>')
        body.append(text_el(lx + 8, 129, code, size=9.5, weight="700", fill="#ffffff", anchor="middle"))
        body.append(text_el(lx + 22, 129, label, size=11, weight="600", fill=INK_SEC))
        lx += 34 + len(label) * 6.6

    card_h = len(rows) * row_h + 40
    body.append(f'  <rect x="40" y="{top - 26}" width="1120" height="{card_h}" rx="14" fill="{CARD_FILL}" stroke="{BORDER_CARD}" stroke-width="1.2"/>')
    body.append(text_el(60, top - 8, "map · family", size=10.5, weight="700", fill=INK_MUTED))
    body.append(text_el(300, top - 8, "top-level sections in source order", size=10.5, weight="700", fill=INK_MUTED))
    body.append(text_el(820, top - 8, "spine", size=10.5, weight="700", fill=INK_MUTED))
    body.append(text_el(910, top - 8, "dist. to OLMFDC", size=10.5, weight="700", fill=INK_MUTED))
    body.append(text_el(1040, top - 8, "nearest", size=10.5, weight="700", fill=INK_MUTED))
    prev_label = None
    for i, (label, m) in enumerate(rows):
        y = top + i * row_h
        if label != prev_label and i:
            body.append(f'  <line x1="56" y1="{y - 2}" x2="1144" y2="{y - 2}" stroke="{BORDER_CARD}" stroke-width="1"/>')
        body.append(text_el(60, y + 15, f"{m['id']} · {m['paper']}", size=11.5, weight="700"))
        if label != prev_label:
            body.append(text_el(150, y + 15, label, size=10.5, weight="600", fill=INK_SEC))
        prev_label = label
        bx = 300
        for role in m["sequence"]:
            body.append(f'  <rect x="{bx}" y="{y + 3}" width="44" height="18" rx="4" fill="{SPINE_ROLE_COLORS[role]}"/>')
            body.append(text_el(bx + 22, y + 16, role, size=10.5, weight="700", fill="#ffffff", anchor="middle"))
            bx += 48
        body.append(text_el(820, y + 16, m["collapsed_spine"], size=11.5, weight="700", fill=INK_DARK,
                            extra='letter-spacing="1"'))
        d = m["distance_to_OLMFDC"]
        body.append(f'  <rect x="910" y="{y + 7}" width="90" height="10" rx="3" fill="#efeae0"/>')
        body.append(f'  <rect x="910" y="{y + 7}" width="{90 * d:.1f}" height="10" rx="3" fill="#0f766e"/>')
        body.append(text_el(1006, y + 16, f"{d:.2f}", size=10.5, weight="600", fill=INK_SEC))
        near = ", ".join(m["nearest"][:3]) + ("…" if len(m["nearest"]) > 3 else "")
        body.append(text_el(1040, y + 16, near, size=10.5, fill=INK_SEC))

    fy = top + len(rows) * row_h + 34
    body.append(text_el(
        40, fy,
        f"No standalone literature: {', '.join(summ['maps_without_standalone_literature'])} · no method section: "
        f"{', '.join(summ['maps_without_method_section'])} · no findings section: {', '.join(summ['maps_without_findings_section'])} · "
        f"contribution object before method (or no method): {len(summ['maps_with_contribution_object_before_method_or_no_method'])}/20",
        size=11.5, weight="600", fill=INK_SEC,
    ))
    body.append(text_el(
        40, fy + 22,
        "Top-level spines hide most within-family contrasts; the differences that matter for drafting sit in subsection and paragraph maps.",
        size=11.5, weight="500", fill=INK_MUTED,
    ))
    return svg_shell(W, H, title, desc, body)


def build_evidence_usage(u: dict) -> str:
    W, H = 1200, 640
    title = "Which Analyzed Papers Does the Skill Actually Cite?"
    desc = "Per-route share of the 128 analysis notes cited by at least one skill file, most-cited papers, and uncited notes."
    body: list[str] = []
    body.append('  <rect x="40" y="28" width="410" height="24" rx="12" fill="#fdf2f8" stroke="#f9a8d4" stroke-width="1"/>')
    body.append(text_el(245, 44, "SKILL-INTERNAL LINKS · NOT A QUALITY RANKING", size=11, weight="700", fill="#9d174d", anchor="middle"))
    body.append(text_el(40, 80, title, size=22, weight="700"))
    aw = u["by_award_status"]
    body.append(text_el(
        40, 102,
        f"{u['papers_cited']} of {u['papers_total']} notes cited across {len(u['files_scanned'])} skill files (corpus-index.md excluded) · "
        f"verified-award {aw['verified_award']['share_cited'] * 100:.0f}% vs unverified {aw['unverified']['share_cited'] * 100:.0f}% cited · "
        f"top-10 papers hold {u['top10_share_of_file_citations'] * 100:.0f}% of file citations",
        size=12.5, fill=INK_SEC,
    ))

    # Left: per-route cited share
    lx, ly, lw, lh = 40, 120, 600, 470
    body.append(f'  <rect x="{lx}" y="{ly}" width="{lw}" height="{lh}" rx="14" fill="{CARD_FILL}" stroke="{BORDER_CARD}" stroke-width="1.2"/>')
    body.append(text_el(lx + 20, ly + 28, "Notes cited by the skill, per primary route", size=14.5, weight="700"))
    body.append(text_el(lx + 20, ly + 48, "Filled = cited in ≥ 1 skill file; outline = analyzed but never cited", size=11, fill=INK_SEC))
    bar_x, bar_w = lx + 170, 300
    routes = list(u["by_route"].keys())
    max_n = max(v["notes"] for v in u["by_route"].values())
    for i, r in enumerate(routes):
        v = u["by_route"][r]
        y = ly + 74 + i * 48
        color = ROUTE_COLORS[r]
        w_total = bar_w * v["notes"] / max_n
        w_cited = bar_w * v["cited_in_skill"] / max_n
        body.append(text_el(lx + 20, y + 15, f"{r}", size=12, weight="700"))
        body.append(text_el(lx + 20, y + 31, f"{v['file_citations']} file citations", size=10.5, fill=INK_MUTED))
        body.append(f'  <rect x="{bar_x}" y="{y + 4}" width="{w_total:.1f}" height="18" rx="4" fill="none" stroke="{color}" stroke-width="1.2"/>')
        body.append(f'  <rect x="{bar_x}" y="{y + 4}" width="{w_cited:.1f}" height="18" rx="4" fill="{color}" opacity="0.9"/>')
        body.append(text_el(bar_x + w_total + 10, y + 18, f"{v['cited_in_skill']}/{v['notes']} ({v['share_cited'] * 100:.0f}%)", size=11.5, weight="700", fill=INK_SEC))

    # Right top: most cited
    rx, ry, rw = 660, 120, 500
    body.append(f'  <rect x="{rx}" y="{ry}" width="{rw}" height="250" rx="14" fill="{CARD_FILL}" stroke="{BORDER_CARD}" stroke-width="1.2"/>')
    body.append(text_el(rx + 20, ry + 28, "Most-cited papers (number of skill files)", size=14.5, weight="700"))
    for i, item in enumerate(u["most_cited"][:12]):
        col, row_i = i // 6, i % 6
        x = rx + 20 + col * 240
        y = ry + 56 + row_i * 30
        body.append(f'  <circle cx="{x + 6}" cy="{y + 6}" r="5" fill="{ROUTE_COLORS[item["route"]]}"/>')
        body.append(text_el(x + 18, y + 10, item["id"], size=11.5, weight="600"))
        body.append(text_el(x + 222, y + 10, str(item["skill_files_citing"]), size=11.5, weight="700", fill=INK_SEC, anchor="end"))

    # Right bottom: uncited
    by = ry + 266
    body.append(f'  <rect x="{rx}" y="{by}" width="{rw}" height="204" rx="14" fill="{CARD_FILL}" stroke="{BORDER_CARD}" stroke-width="1.2"/>')
    body.append(text_el(rx + 20, by + 28, f"{len(u['papers_never_cited'])} analyzed notes never cited by the skill", size=14.5, weight="700"))
    unc = collections_counter([p["route"] for p in u["papers"] if not p["skill_files_citing"]])
    body.append(text_el(rx + 20, by + 50, " · ".join(f"{r} {unc[r]}" for r in routes if unc.get(r)), size=11, weight="600", fill=INK_SEC))
    ids = [pid.split("-", 1)[0] for pid in u["papers_never_cited"]]
    per_line = 13
    for li in range(0, len(ids), per_line):
        body.append(text_el(rx + 20, by + 76 + (li // per_line) * 20, "  ".join(ids[li:li + per_line]), size=11, fill=INK_DARK))
    body.append(text_el(rx + 20, by + 186, "Candidates to integrate as contrasts, or to leave as background notes.", size=11, weight="500", fill=INK_MUTED))

    body.append(text_el(
        40, H - 22,
        "Larger routes (artifact, qualitative) are cited least in proportion; award status does not change citation rate. Unknown IDs found: "
        + (", ".join(f"{k}: {v}" for k, v in u["unknown_ids"].items()) or "none") + ".",
        size=11.5, weight="500", fill=INK_MUTED,
    ))
    return svg_shell(W, H, title, desc, body)


def collections_counter(items: list[str]) -> dict[str, int]:
    out: dict[str, int] = {}
    for it in items:
        out[it] = out.get(it, 0) + 1
    return out


def render_all(data: dict, spines: dict, usage: dict) -> dict[str, str]:
    return {
        "corpus-landscape-en.svg": build_landscape(data, "en"),
        "corpus-landscape-ko.svg": build_landscape(data, "ko"),
        "rhetorical-map-en.svg": build_rhetorical_map(data),
        "route-distinctive-terms-en.svg": build_distinctive_terms(data),
        "section-profiles-en.svg": build_section_profiles(data),
        "paper-structuring-flow-en.svg": build_structuring_flow("en"),
        "paper-structuring-flow-ko.svg": build_structuring_flow("ko"),
        "robustness-checks-en.svg": build_robustness(data),
        "structure-spines-en.svg": build_structure_spines(spines),
        "evidence-usage-en.svg": build_evidence_usage(usage),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Build or check the editorial SVG assets.")
    parser.add_argument("--check", action="store_true", help="Verify committed SVGs match generated output and parse as valid XML.")
    args = parser.parse_args()

    data = json.loads(NLP_JSON.read_text(encoding="utf-8"))
    spines = json.loads(SPINES_JSON.read_text(encoding="utf-8"))
    usage = json.loads(USAGE_JSON.read_text(encoding="utf-8"))
    rendered = render_all(data, spines, usage)

    for fname, svg_text in rendered.items():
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
