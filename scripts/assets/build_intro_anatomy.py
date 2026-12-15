#!/usr/bin/env python3
"""Render the introduction-anatomy figure from research/measurements/intro-moves.json.

Outputs assets/intro-anatomy-en.svg and assets/intro-anatomy-ko.svg (deterministic; verify
with --check). Panel A draws collapsed move transitions with nodes placed at each move's mean
relative position; panel B shades move prevalence by route group; panel C shows five coded
introductions from different contribution kinds.
"""

from __future__ import annotations

import argparse
import json
import math
import pathlib
import sys
import xml.etree.ElementTree as ET

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from design import (  # noqa: E402
    FAINT,
    INK,
    LINE,
    MUTED,
    TEXT,
    WARN,
    WASH,
    card,
    document,
    fit,
    header,
    t,
    text_width,
    wrap,
)

ROOT = pathlib.Path(__file__).resolve().parents[2]
DATA = ROOT / "research" / "measurements" / "intro-moves.json"
OUT = {lang: ROOT / "assets" / f"intro-anatomy-{lang}.svg" for lang in ("en", "ko")}

# Introduction moves are not section roles, but they reuse the design-system hues; P (prior
# work), R (response), M (method preview) and F (findings preview) share the colour of the
# matching functional role in design.ROLES.
MOVE_COLORS = {
    "H": "#64748b", "P": "#0284c7", "G": "#e11d48", "Q": "#ea580c", "R": "#4f46e5",
    "S": "#65a30d", "M": "#0d9488", "F": "#d97706", "C": "#7c3aed", "O": "#db2777",
}
MOVE_ORDER = "HPGQRSMFCO"
LANE = {"H": 1, "G": 1, "R": 1, "C": 1, "P": 0, "Q": 0, "O": 0, "S": 2, "M": 2, "F": 2}

STRINGS = {
    "en": {
        "moves": {"H": "Territory / stakes", "P": "Prior work", "G": "Gap / problem", "Q": "Question / aim",
                  "R": "Response", "S": "Stance / scope", "M": "Method preview", "F": "Findings preview",
                  "C": "Contributions", "O": "Roadmap"},
        "groups": {"systems_resources": "Systems & resources", "empirical": "Empirical (qual + quant)",
                   "design_conceptual": "Design & conceptual", "review_method": "Reviews & methods"},
        "eyebrow": "FROM NOTE DESCRIPTIONS · SINGLE-ANALYST CODING",
        "title": "How Introductions Are Built: Move Order in 75 Analysed Papers",
        "subtitle": ("A shared grammar, not a template: 75 introductions follow 59 distinct orders, "
                     "and contribution type changes what gets previewed."),
        "a_label": "A · THE SHARED FLOW, FRONT TO BACK",
        "a_caption": ("Node x = mean relative position in the introduction · size = share of papers using the move "
                      "· line = consecutive transitions (≥4)"),
        "start": "start of introduction", "end": "end of introduction",
        "fwd": "forward transition", "back": "backward transition",
        "call": ["gap comes before response", "contribution statement closes", "distinct move orders"],
        "b_label": "B · WHAT CHANGES WITH CONTRIBUTION TYPE",
        "b_caption": "Cell = % of papers using the move · ● = group difference, permutation p < 0.05 (unadjusted)",
        "b_note": lambda e, s, r: (f"Method or findings preview: empirical {e}% vs systems {s}%; "
                                   f"systems name a response (R) in {r}%"),
        "c_label": "C · SAME GRAMMAR, DIFFERENT ORDERS",
        "c_caption": "Five introductions as their notes record them",
        "kinds": {"P20-omnitouch": "system", "P103-devils-advocate": "experiment", "P129-porous-design": "qualitative",
                  "P122-queer-review": "review", "P44-morse-things": "design"},
        "legend": "MOVES",
        "footer1": ("Coding adapts Swales's CARS moves. Only the 75 notes that describe at least three ordered "
                    "introduction moves are included; not venue norms or a template."),
        "footer2": ("Data: research/structure-maps/intro-moves.json → scripts/analyze_intro_moves.py → "
                    "research/measurements/intro-moves.json"),
    },
    "ko": {
        "moves": {"H": "영역 · 중요성", "P": "선행 연구", "G": "공백 · 문제", "Q": "질문 · 목표",
                  "R": "이 논문의 응답", "S": "입장 · 범위", "M": "방법 예고", "F": "결과 예고",
                  "C": "기여 진술", "O": "로드맵"},
        "groups": {"systems_resources": "시스템 · 자원", "empirical": "실증 (질적 + 양적)",
                   "design_conceptual": "디자인 · 개념", "review_method": "리뷰 · 방법론"},
        "eyebrow": "노트 기술 기반 · 단일 분석자 코딩",
        "title": "서론은 어떻게 짜이는가: 분석 노트 75편의 서론 무브 순서",
        "subtitle": ("공통 문법은 있지만 템플릿은 없습니다. 75편에서 서로 다른 순서가 59가지 나왔고, "
                     "기여 유형에 따라 무엇을 미리 보여 주는지가 달라집니다."),
        "a_label": "A · 공통 흐름: 앞에서 뒤로",
        "a_caption": ("노드 위치 = 서론 안의 평균 상대 위치 · 크기 = 해당 무브를 쓴 논문 비율 "
                      "· 선 굵기 = 연속 전이 횟수(4회 이상)"),
        "start": "서론 시작", "end": "서론 끝",
        "fwd": "앞으로 가는 전이", "back": "되돌아가는 전이",
        "call": ["공백이 응답보다 먼저 옴", "기여 진술이 서론을 닫음", "서로 다른 무브 순서"],
        "b_label": "B · 기여 유형별로 달라지는 무브",
        "b_caption": "셀 = 해당 무브를 쓴 논문 비율(%) · ● = 집단 간 차이 순열 p < 0.05(보정 전)",
        "b_note": lambda e, s, r: f"방법·결과 예고: 실증 {e}% vs 시스템 {s}% · 시스템은 '응답'(R)을 {r}% 명시",
        "c_label": "C · 같은 문법, 다른 순서",
        "c_caption": "노트에 기록된 순서를 그대로 옮긴 다섯 사례",
        "kinds": {"P20-omnitouch": "시스템", "P103-devils-advocate": "양적 실험", "P129-porous-design": "질적 연구",
                  "P122-queer-review": "문헌 리뷰", "P44-morse-things": "디자인"},
        "legend": "무브",
        "footer1": ("Swales의 CARS 무브를 HCI용으로 나눈 코딩입니다. 노트가 서론 무브 순서를 3단계 이상 기술한 75편만 "
                    "포함하며, 학회 규범이나 따라야 할 템플릿이 아닙니다."),
        "footer2": ("데이터: research/structure-maps/intro-moves.json → scripts/analyze_intro_moves.py → "
                    "research/measurements/intro-moves.json"),
    },
}
EXAMPLES = [
    ("P20-omnitouch", "OmniTouch"),
    ("P103-devils-advocate", "Devil's Advocate"),
    ("P129-porous-design", "Porous by Design"),
    ("P122-queer-review", "Queer HCI review"),
    ("P44-morse-things", "Morse Things"),
]


def panel_label(x: float, y: float, label: str, lang: str) -> str:
    return t(x, y, label, 12, INK, 720, spacing=0.9 if lang == "en" else 0.1)


def move_chip(x: float, y: float, m: str, w: float = 26, h: float = 22, size: float = 11.5) -> str:
    return (f'<rect x="{x:.1f}" y="{y:.1f}" width="{w}" height="{h}" rx="{min(7, h / 2)}" fill="{MOVE_COLORS[m]}"/>'
            + t(x + w / 2, y + h / 2 + size * 0.36, m, size, "#ffffff", 750, "middle"))


def build(data: dict, lang: str) -> str:
    s = STRINGS[lang]
    L = s["moves"]
    W = 1200
    n = data["papers_coded"]
    gb = data["gap_before_response"]
    cc = data["contribution_closes"]
    body: list[str] = []
    head, y = header(40, 34, 1120, s["eyebrow"], s["title"], s["subtitle"], title_size=26)
    body.append(head)

    # ---------------------------------------------------------- Panel A: flow
    ax, ay, aw, ah = 40, y + 24, 1120, 472
    body.append(card(ax, ay, aw, ah, r=18))
    body.append(panel_label(ax + 28, ay + 34, s["a_label"], lang))
    body.append(t(ax + 28, ay + 55, s["a_caption"], 12, MUTED))
    # stat tiles
    calls = [
        (f"{gb['gap_first']}/{gb['papers_with_both']}", s["call"][0], MOVE_COLORS["G"]),
        (f"{cc['closing']}/{cc['papers_with_contribution']}", s["call"][1], MOVE_COLORS["C"]),
        (f"{data['distinct_sequences']}/{n}", s["call"][2], MOVE_COLORS["H"]),
    ]
    tw = (aw - 56 - 2 * 14) / 3
    for i, (big, small, col) in enumerate(calls):
        bx = ax + 28 + i * (tw + 14)
        body.append(f'<rect x="{bx:.1f}" y="{ay + 72}" width="{tw:.1f}" height="50" rx="12" fill="{WASH}"/>')
        body.append(f'<rect x="{bx + 12:.1f}" y="{ay + 84}" width="3" height="26" rx="1.5" fill="{col}"/>')
        body.append(t(bx + 26, ay + 105, big, 22, INK, 760, spacing=-0.3))
        body.append(t(bx + 34 + text_width(big, 22), ay + 103, small, 12.5, TEXT, 600))

    top = ay + 40  # reference used for lane geometry (kept from the original layout)
    x0, x1 = ax + 90, ax + aw - 90
    lane_y = {0: top + 170, 1: top + 263, 2: top + 356}
    pos = data["mean_relative_position"]
    prev = data["prevalence"]["all"]
    xy = {m: (x0 + pos[m] * (x1 - x0), lane_y[LANE[m]]) for m in pos}
    # spread nodes that collide in a lane
    for lane in (0, 1, 2):
        ms = sorted([m for m in xy if LANE[m] == lane], key=lambda m: xy[m][0])
        for a, b in zip(ms, ms[1:]):
            if xy[b][0] - xy[a][0] < 92:
                xy[b] = (xy[a][0] + 92, xy[b][1])
    axis_y = top + 392
    body.append(f'<line x1="{x0}" y1="{axis_y}" x2="{x1}" y2="{axis_y}" stroke="{LINE}" stroke-width="1.2" marker-end="url(#ah)"/>')
    body.append(t(x0, axis_y + 18, s["start"], 11.5, FAINT, 600))
    body.append(t(x1, axis_y + 18, s["end"], 11.5, FAINT, 600, "end"))
    # transition key
    kx = x1 - 260
    body.append(f'<path d="M{kx} {ay + 145} L{kx + 26} {ay + 145}" stroke="#94a3b8" stroke-width="3" stroke-linecap="round"/>')
    body.append(t(kx + 34, ay + 149, s["fwd"], 11, MUTED))
    body.append(f'<path d="M{kx + 140} {ay + 145} L{kx + 166} {ay + 145}" stroke="#fb7185" stroke-width="3" stroke-linecap="round" opacity="0.7"/>')
    body.append(t(kx + 174, ay + 149, s["back"], 11, MUTED))
    for key, count in data["transitions"].items():
        if count < 4:
            continue
        a, b = key[0], key[1]
        (xa, ya), (xb, yb) = xy[a], xy[b]
        mx, my = (xa + xb) / 2, (ya + yb) / 2 - (38 if xb >= xa else -38)
        width = 1 + count * 0.28
        color, op = ("#94a3b8", 0.55) if xb >= xa else ("#fb7185", 0.6)
        body.append(f'<path d="M{xa:.1f} {ya:.1f} Q{mx:.1f} {my:.1f} {xb:.1f} {yb:.1f}" fill="none" stroke="{color}" '
                    f'stroke-width="{width:.1f}" stroke-linecap="round" opacity="{op}"/>')
    for m, (x, yy) in xy.items():
        r = 10 + 22 * math.sqrt(prev[m])
        c = MOVE_COLORS[m]
        body.append(f'<circle cx="{x:.1f}" cy="{yy:.1f}" r="{r + 5:.1f}" fill="{c}" fill-opacity="0.12"/>')
        body.append(f'<circle cx="{x:.1f}" cy="{yy:.1f}" r="{r:.1f}" fill="{c}" stroke="#ffffff" stroke-width="2"/>')
        body.append(t(x, yy + 4.5, f"{round(prev[m] * 100)}%", 12 if r > 16 else 10.5, "#ffffff", 750, "middle"))
        lbl = f"{m} · {L[m]}"
        lw = text_width(lbl, 12) + 16
        body.append(f'<rect x="{x - lw / 2:.1f}" y="{yy - r - 30:.1f}" width="{lw:.1f}" height="21" rx="10.5" '
                    f'fill="#ffffff" fill-opacity="0.92" stroke="{c}" stroke-opacity="0.25"/>')
        body.append(t(x, yy - r - 15.5, lbl, 12, c, 700, "middle"))

    # ---------------------------------------------------- Panel B: heatmap
    bx, by, bw, bh = 40, ay + ah + 20, 600, 354
    body.append(card(bx, by, bw, bh, r=18))
    body.append(panel_label(bx + 28, by + 34, s["b_label"], lang))
    cap = s["b_caption"]
    body.append(t(bx + 28, by + 55, cap, fit(cap, bw - 56, 11.5), MUTED))
    cell_w, cell_h = 38, 46
    gx, gy = bx + 188, by + 104
    perm = data["group_permutation"]["moves"]
    for j, m in enumerate(MOVE_ORDER):
        body.append(move_chip(gx + j * cell_w + 5, gy - 30, m, w=cell_w - 13, h=20, size=11))
        if perm[m]["p"] < 0.05:
            body.append(f'<circle cx="{gx + j * cell_w + (cell_w - 3) / 2:.1f}" cy="{gy - 38}" r="3" fill="{INK}"/>')
    groups = list(data["by_group_n"].keys())
    for i, g in enumerate(groups):
        yy = gy + i * cell_h
        gl = s["groups"][g]
        body.append(t(bx + 28, yy + 20, gl, fit(gl, 150, 12.5), INK, 650))
        body.append(t(bx + 28, yy + 36, f"n = {data['by_group_n'][g]}", 11, FAINT, 600))
        for j, m in enumerate(MOVE_ORDER):
            v = data["prevalence"][g][m]
            cx = gx + j * cell_w
            body.append(f'<rect x="{cx}" y="{yy}" width="{cell_w - 3}" height="{cell_h - 4}" rx="7" fill="{WASH}"/>')
            body.append(f'<rect x="{cx}" y="{yy}" width="{cell_w - 3}" height="{cell_h - 4}" rx="7" fill="{MOVE_COLORS[m]}" opacity="{0.08 + 0.85 * v:.2f}"/>')
            body.append(t(cx + (cell_w - 3) / 2, yy + 26, f"{round(v * 100)}", 12, "#ffffff" if v >= 0.5 else TEXT,
                          700, "middle"))
    pr = data["method_or_findings_preview_by_group"]
    note = s["b_note"](round(pr["empirical"] * 100), round(pr["systems_resources"] * 100),
                       round(data["prevalence"]["systems_resources"]["R"] * 100))
    ny = gy + len(groups) * cell_h + 22
    body.append(f'<line x1="{bx + 28}" y1="{ny - 14}" x2="{bx + bw - 28}" y2="{ny - 14}" stroke="{LINE}"/>')
    for k, line in enumerate(wrap(note, bw - 56, 12)):
        body.append(t(bx + 28, ny + 8 + k * 17, line, 12, TEXT, 600))

    # --------------------------------------------------- Panel C: examples
    cx0, cy0, cw, ch = 656, by, 504, bh
    body.append(card(cx0, cy0, cw, ch, r=18))
    body.append(panel_label(cx0 + 28, cy0 + 34, s["c_label"], lang))
    body.append(t(cx0 + 28, cy0 + 55, s["c_caption"], 11.5, MUTED))
    papers = {p["id"]: p for p in data["papers"]}
    for i, (pid, name) in enumerate(EXAMPLES):
        p = papers[pid]
        yy = cy0 + 82 + i * 56
        if i:
            body.append(f'<line x1="{cx0 + 28}" y1="{yy - 10}" x2="{cx0 + cw - 28}" y2="{yy - 10}" stroke="{LINE}" stroke-dasharray="2 4"/>')
        body.append(t(cx0 + 28, yy + 13, f"{pid.split('-')[0]} {name}", fit(f"{pid.split('-')[0]} {name}", 140, 12.5), INK, 650))
        body.append(t(cx0 + 28, yy + 30, s["kinds"][pid], 11, FAINT, 600))
        seq = p["collapsed"]
        step = 44
        for k, m in enumerate(seq):
            x = cx0 + 178 + k * step
            body.append(move_chip(x, yy + 4, m, w=32, h=26, size=12.5))
            if k + 1 < len(seq):
                body.append(f'<path d="M{x + 35} {yy + 17} L{x + step - 4} {yy + 17}" stroke="{FAINT}" stroke-width="1.5" stroke-linecap="round"/>')

    # ------------------------------------------------------------ legend
    ly = by + bh + 22
    body.append(t(40, ly + 15, s["legend"], 11, MUTED, 700, spacing=1.2 if lang == "en" else 0))
    lx = 40 + text_width(s["legend"], 11, 1.2 if lang == "en" else 0) + 16
    rows = [list(MOVE_ORDER[:5]), list(MOVE_ORDER[5:])]
    col_w = (1160 - lx) / 5
    for ri, row in enumerate(rows):
        for k, m in enumerate(row):
            x = lx + k * col_w
            yy = ly + ri * 28
            body.append(move_chip(x, yy + 1, m, w=22, h=20, size=11))
            body.append(t(x + 30, yy + 15.5, L[m], 12, TEXT, 600))
    y = ly + 2 * 28 + 18
    body.append(f'<line x1="40" y1="{y}" x2="1160" y2="{y}" stroke="{LINE}"/>')
    y += 22
    for line in wrap(s["footer1"], 1120, 11.5):
        body.append(t(40, y, line, 11.5, MUTED))
        y += 17
    body.append(t(40, y, s["footer2"], 11, FAINT))
    H = y + 28
    desc = s["subtitle"] + " " + s["a_caption"]
    return document(W, H, s["title"], desc, "".join(body), lang=lang)


def main() -> int:
    parser = argparse.ArgumentParser(description="Build or check the introduction anatomy figure.")
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    data = json.loads(DATA.read_text(encoding="utf-8"))
    rendered = {path: build(data, lang) for lang, path in OUT.items()}
    for text in rendered.values():
        ET.fromstring(text)
    if args.check:
        bad = [str(p.relative_to(ROOT)) for p, t_ in rendered.items() if not p.is_file() or p.read_text(encoding="utf-8") != t_]
        if bad:
            print(json.dumps({"status": "fail", "mismatches": bad}), file=sys.stderr)
            return 1
        print(json.dumps({"status": "pass", "svgs": len(rendered)}))
        return 0
    for path, text in rendered.items():
        path.write_bytes(text.encode("utf-8"))
    print(json.dumps({"status": "wrote", "svgs": len(rendered)}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
