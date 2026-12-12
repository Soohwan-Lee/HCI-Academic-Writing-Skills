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
from build_analysis_visuals import BORDER_CARD, CARD_FILL, INK_MUTED, INK_SEC, svg_shell, text_el  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parents[2]
DATA = ROOT / "research" / "measurements" / "intro-moves.json"
OUT = {lang: ROOT / "assets" / f"intro-anatomy-{lang}.svg" for lang in ("en", "ko")}

MOVE_COLORS = {
    "H": "#64748b", "P": "#0369a1", "G": "#b91c1c", "Q": "#a16207", "R": "#1d4ed8",
    "S": "#0f766e", "M": "#15803d", "F": "#c2410c", "C": "#7e22ce", "O": "#9d174d",
}
MOVE_LABELS = {
    "en": {"H": "Territory / stakes", "P": "Prior work", "G": "Gap / problem", "Q": "Question / aim",
           "R": "Response", "S": "Stance / scope", "M": "Method preview", "F": "Findings preview",
           "C": "Contributions", "O": "Roadmap"},
    "ko": {"H": "영역 · 중요성", "P": "선행 연구", "G": "공백 · 문제", "Q": "질문 · 목표",
           "R": "이 논문의 응답", "S": "입장 · 범위", "M": "방법 예고", "F": "결과 예고",
           "C": "기여 진술", "O": "로드맵"},
}
LANE = {"H": 1, "G": 1, "R": 1, "C": 1, "P": 0, "Q": 0, "O": 0, "S": 2, "M": 2, "F": 2}
GROUP_LABELS = {
    "en": {"systems_resources": "Systems & resources", "empirical": "Empirical (qual + quant)",
           "design_conceptual": "Design & conceptual", "review_method": "Reviews & methods"},
    "ko": {"systems_resources": "시스템 · 자원", "empirical": "실증 (질적 + 양적)",
           "design_conceptual": "디자인 · 개념", "review_method": "리뷰 · 방법론"},
}
EXAMPLES = [
    ("P20-omnitouch", "OmniTouch", "시스템"),
    ("P103-devils-advocate", "Devil's Advocate", "양적 실험"),
    ("P129-porous-design", "Porous by Design", "질적 연구"),
    ("P122-queer-review", "Queer HCI review", "문헌 리뷰"),
    ("P44-morse-things", "Morse Things", "디자인"),
]
EXAMPLE_KIND_EN = {"P20-omnitouch": "system", "P103-devils-advocate": "experiment", "P129-porous-design": "qualitative",
                   "P122-queer-review": "review", "P44-morse-things": "design"}


def build(data: dict, lang: str) -> str:
    ko = lang == "ko"
    L = MOVE_LABELS[lang]
    W, H = 1200, 1060
    n = data["papers_coded"]
    gb = data["gap_before_response"]
    cc = data["contribution_closes"]
    title = ("도입부는 어떻게 짜이는가: 분석 노트 75편의 Move 순서" if ko
             else "How Introductions Are Built: Move Order in 75 Analysed Papers")
    sub = ("공통 문법은 있지만 템플릿은 없습니다. 75편에서 서로 다른 순서가 59가지 나왔고, 기여 유형에 따라 무엇을 미리 보여 주는지가 달라집니다."
           if ko else
           "A shared grammar, not a template: 75 introductions follow 59 distinct orders, and contribution type changes what gets previewed.")
    body: list[str] = []
    body.append('  <rect x="40" y="28" width="330" height="24" rx="12" fill="#e7f3ef" stroke="#9cc9bb" stroke-width="1"/>')
    body.append(text_el(205, 44, "노트 기술 기반 · 단일 분석자 코딩" if ko else "FROM NOTE DESCRIPTIONS · SINGLE-ANALYST CODING",
                        size=11, weight="700", fill="#0f5f53", anchor="middle"))
    body.append(text_el(40, 84, title, size=23, weight="700"))
    body.append(text_el(40, 108, sub, size=12.5, fill=INK_SEC))

    # Panel A: flow
    ax, ay, aw, ah = 40, 128, 1120, 420
    body.append(f'  <rect x="{ax}" y="{ay}" width="{aw}" height="{ah}" rx="14" fill="{CARD_FILL}" stroke="{BORDER_CARD}" stroke-width="1.2"/>')
    body.append(text_el(ax + 20, ay + 28, "A  공통 흐름: 앞에서 뒤로" if ko else "A  The shared flow, front to back", size=14, weight="700"))
    body.append(text_el(ax + 20, ay + 47, ("노드 위치 = 도입부 안의 평균 상대 위치, 크기 = 해당 Move를 쓴 논문 비율, 선 굵기 = 연속 전이 횟수(4회 이상)"
                                          if ko else "Node x = mean relative position in the introduction · size = share of papers using the move · line = consecutive transitions (≥4)"),
                        size=11, fill=INK_MUTED))
    x0, x1 = ax + 90, ax + aw - 90
    lane_y = {0: ay + 170, 1: ay + 263, 2: ay + 356}
    pos = data["mean_relative_position"]
    prev = data["prevalence"]["all"]
    xy = {m: (x0 + pos[m] * (x1 - x0), lane_y[LANE[m]]) for m in pos}
    # spread nodes that collide in a lane
    for lane in (0, 1, 2):
        ms = sorted([m for m in xy if LANE[m] == lane], key=lambda m: xy[m][0])
        for a, b in zip(ms, ms[1:]):
            if xy[b][0] - xy[a][0] < 92:
                xy[b] = (xy[a][0] + 92, xy[b][1])
    body.append(f'  <line x1="{x0}" y1="{ay + 396}" x2="{x1}" y2="{ay + 396}" stroke="{BORDER_CARD}" stroke-width="1"/>')
    body.append(text_el(x0, ay + 410, "도입부 시작" if ko else "start of introduction", size=10, fill=INK_MUTED))
    body.append(text_el(x1, ay + 410, "도입부 끝" if ko else "end of introduction", size=10, fill=INK_MUTED, anchor="end"))
    for key, count in data["transitions"].items():
        if count < 4:
            continue
        a, b = key[0], key[1]
        (xa, ya), (xb, yb) = xy[a], xy[b]
        mx, my = (xa + xb) / 2, (ya + yb) / 2 - (38 if xb >= xa else -38)
        width = 1 + count * 0.28
        color = "#9aa1ab" if xb >= xa else "#d6a08f"
        body.append(f'  <path d="M{xa:.1f} {ya:.1f} Q{mx:.1f} {my:.1f} {xb:.1f} {yb:.1f}" fill="none" stroke="{color}" stroke-width="{width:.1f}" opacity="0.75"/>')
    for m, (x, y) in xy.items():
        r = 10 + 22 * math.sqrt(prev[m])
        body.append(f'  <circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{MOVE_COLORS[m]}" opacity="0.93"/>')
        body.append(text_el(x, y + 4.5, f"{round(prev[m] * 100)}%", size=11, weight="700", fill="#ffffff", anchor="middle"))
        body.append(text_el(x, y - r - 6, L[m], size=11.5, weight="700", fill=MOVE_COLORS[m], anchor="middle"))
    # callouts
    calls = [
        (f"{gb['gap_first']}/{gb['papers_with_both']}", "공백이 응답보다 먼저 옴" if ko else "gap comes before response"),
        (f"{cc['closing']}/{cc['papers_with_contribution']}", "기여 진술이 도입부를 닫음" if ko else "contribution statement closes"),
        (f"{data['distinct_sequences']}/{n}", "서로 다른 Move 순서" if ko else "distinct move orders"),
    ]
    for i, (big, small) in enumerate(calls):
        bx = ax + 20 + i * 290
        body.append(f'  <rect x="{bx}" y="{ay + 62}" width="276" height="40" rx="8" fill="#ffffff" stroke="{BORDER_CARD}"/>')
        body.append(text_el(bx + 14, ay + 88, big, size=17, weight="700"))
        body.append(text_el(bx + 84, ay + 87, small, size=11.5, weight="600", fill=INK_SEC))

    # Panel B: heatmap
    bx, by, bw, bh = 40, 564, 560, 330
    body.append(f'  <rect x="{bx}" y="{by}" width="{bw}" height="{bh}" rx="14" fill="{CARD_FILL}" stroke="{BORDER_CARD}" stroke-width="1.2"/>')
    body.append(text_el(bx + 20, by + 28, "B  기여 유형별로 달라지는 Move" if ko else "B  What changes with contribution type", size=14, weight="700"))
    body.append(text_el(bx + 20, by + 47, "셀 = 해당 Move를 쓴 논문 비율 · ● = 집단 간 차이 순열 p < 0.05(보정 전)" if ko
                        else "Cell = share of papers using the move · ● = group difference, permutation p < 0.05 (unadjusted)",
                        size=10.5, fill=INK_MUTED))
    order = "HPGQRSMFCO"
    cell_w, cell_h = 36, 46
    gx, gy = bx + 176, by + 92
    perm = data["group_permutation"]["moves"]
    for j, m in enumerate(order):
        body.append(f'  <rect x="{gx + j * cell_w + 8}" y="{gy - 30}" width="20" height="14" rx="3" fill="{MOVE_COLORS[m]}"/>')
        body.append(text_el(gx + j * cell_w + 18, gy - 19, m, size=10, weight="700", fill="#ffffff", anchor="middle"))
        if perm[m]["p"] < 0.05:
            body.append(text_el(gx + j * cell_w + 18, gy - 36, "●", size=10, fill=INK_SEC, anchor="middle"))
    groups = list(data["by_group_n"].keys())
    for i, g in enumerate(groups):
        y = gy + i * cell_h
        body.append(text_el(bx + 20, y + 22, GROUP_LABELS[lang][g], size=11.5, weight="700"))
        body.append(text_el(bx + 20, y + 37, f"n = {data['by_group_n'][g]}", size=10, fill=INK_MUTED))
        for j, m in enumerate(order):
            v = data["prevalence"][g][m]
            body.append(f'  <rect x="{gx + j * cell_w}" y="{y}" width="{cell_w - 3}" height="{cell_h - 4}" rx="4" fill="{MOVE_COLORS[m]}" opacity="{0.08 + 0.85 * v:.2f}"/>')
            body.append(text_el(gx + j * cell_w + (cell_w - 3) / 2, y + 26, f"{round(v * 100)}", size=10.5, weight="700",
                                fill="#ffffff" if v >= 0.5 else INK_SEC, anchor="middle"))
    pr = data["method_or_findings_preview_by_group"]
    note = (f"방법·결과 예고: 실증 {round(pr['empirical'] * 100)}% vs 시스템 {round(pr['systems_resources'] * 100)}% · 시스템은 '응답'(R)을 {round(data['prevalence']['systems_resources']['R'] * 100)}% 명시"
            if ko else
            f"Method or findings preview: empirical {round(pr['empirical'] * 100)}% vs systems {round(pr['systems_resources'] * 100)}%; systems name a response (R) in {round(data['prevalence']['systems_resources']['R'] * 100)}%")
    body.append(text_el(bx + 20, by + bh - 22, note, size=10.5, weight="600", fill=INK_SEC))

    # Panel C: examples
    cx0, cy0, cw, ch = 616, 564, 544, 330
    body.append(f'  <rect x="{cx0}" y="{cy0}" width="{cw}" height="{ch}" rx="14" fill="{CARD_FILL}" stroke="{BORDER_CARD}" stroke-width="1.2"/>')
    body.append(text_el(cx0 + 20, cy0 + 28, "C  같은 문법, 다른 순서" if ko else "C  Same grammar, different orders", size=14, weight="700"))
    body.append(text_el(cx0 + 20, cy0 + 47, "노트에 기록된 순서를 그대로 옮긴 다섯 사례" if ko else "Five introductions as their notes record them",
                        size=10.5, fill=INK_MUTED))
    papers = {p["id"]: p for p in data["papers"]}
    for i, (pid, name, kind_ko) in enumerate(EXAMPLES):
        p = papers[pid]
        y = cy0 + 74 + i * 50
        kind = kind_ko if ko else EXAMPLE_KIND_EN[pid]
        body.append(text_el(cx0 + 20, y + 14, f"{pid.split('-')[0]} {name}", size=11.5, weight="700"))
        body.append(text_el(cx0 + 20, y + 29, kind, size=10, fill=INK_MUTED))
        for k, m in enumerate(p["collapsed"]):
            x = cx0 + 170 + k * 52
            body.append(f'  <rect x="{x}" y="{y}" width="44" height="26" rx="6" fill="{MOVE_COLORS[m]}"/>')
            body.append(text_el(x + 22, y + 17.5, m, size=12, weight="700", fill="#ffffff", anchor="middle"))
            if k + 1 < len(p["collapsed"]):
                body.append(f'  <path d="M{x + 45} {y + 13} L{x + 51} {y + 13}" stroke="#8a8f98" stroke-width="1.4"/>')

    # legend
    for k, m in enumerate("HPGQRSMFCO"):
        lx, ly = 40 + (k % 5) * 224, 914 + (k // 5) * 22
        body.append(f'  <rect x="{lx}" y="{ly}" width="13" height="13" rx="3" fill="{MOVE_COLORS[m]}"/>')
        body.append(text_el(lx + 18, ly + 11, f"{m}  {L[m]}", size=10.5, weight="600", fill=INK_SEC))
    footer1 = ("Swales의 CARS Move를 HCI용으로 나눈 코딩입니다. 노트가 도입부 순서를 3단계 이상 기술한 75편만 포함하며, 학회 규범이나 따라야 할 템플릿이 아닙니다."
               if ko else
               "Coding adapts Swales's CARS moves. Only the 75 notes that describe at least three ordered introduction moves are included; not venue norms or a template.")
    footer2 = ("데이터: research/structure-maps/intro-moves.json → scripts/analyze_intro_moves.py → research/measurements/intro-moves.json"
               if ko else
               "Data: research/structure-maps/intro-moves.json → scripts/analyze_intro_moves.py → research/measurements/intro-moves.json")
    body.append(text_el(40, H - 70, footer1, size=11, weight="500", fill=INK_MUTED))
    body.append(text_el(40, H - 50, footer2, size=10.5, fill=INK_MUTED))
    return svg_shell(W, H, title, sub, body)


def main() -> int:
    parser = argparse.ArgumentParser(description="Build or check the introduction anatomy figure.")
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    data = json.loads(DATA.read_text(encoding="utf-8"))
    rendered = {path: build(data, lang) for lang, path in OUT.items()}
    for text in rendered.values():
        ET.fromstring(text)
    if args.check:
        bad = [str(p.relative_to(ROOT)) for p, t in rendered.items() if not p.is_file() or p.read_text(encoding="utf-8") != t]
        if bad:
            print(json.dumps({"status": "fail", "mismatches": bad}), file=sys.stderr)
            return 1
        print(json.dumps({"status": "pass", "svgs": len(rendered)}))
        return 0
    for path, text in rendered.items():
        path.write_text(text, encoding="utf-8")
    print(json.dumps({"status": "wrote", "svgs": len(rendered)}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
