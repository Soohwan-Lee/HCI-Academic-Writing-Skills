#!/usr/bin/env python3
"""Render five archival-palette editorial SVG visualizations from nlp-analysis.json.

Outputs:
- assets/corpus-landscape-en.svg
- assets/corpus-landscape-ko.svg
- assets/rhetorical-map.svg
- assets/route-distinctive-terms.svg
- assets/section-profiles.svg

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
        "positionality_power_ethics": "위치성 · 권력 · 연구윤리 성찰",
    }
    motif_en = {
        "claim_evidence_calibration": "Claim–evidence–warrant calibration",
        "paragraph_micro_handoff": "Paragraph / sentence handoff analysis",
        "dependency_first_order": "Reader-dependency section order",
        "positionality_power_ethics": "Positionality, power & ethics check",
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
            "Interpretation note: High Kruskal stress-1 (0.492) shows 2D coordinates flatten real multi-dimensional nuance; read 2D positions alongside the exact matrix.",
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
            "Note: Terms reflect what both source papers and coding notes emphasize in each route; small routes (method n=9, resource n=6) naturally show larger variance.",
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


def render_all(data: dict) -> dict[str, str]:
    return {
        "corpus-landscape-en.svg": build_landscape(data, "en"),
        "corpus-landscape-ko.svg": build_landscape(data, "ko"),
        "rhetorical-map.svg": build_rhetorical_map(data),
        "route-distinctive-terms.svg": build_distinctive_terms(data),
        "section-profiles.svg": build_section_profiles(data),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Build or check the 5 editorial SVG assets.")
    parser.add_argument("--check", action="store_true", help="Verify committed SVGs match generated output and parse as valid XML.")
    args = parser.parse_args()

    data = json.loads(NLP_JSON.read_text(encoding="utf-8"))
    rendered = render_all(data)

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
