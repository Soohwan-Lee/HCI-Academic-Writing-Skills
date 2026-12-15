"""Build the session-workflow SVGs (desktop + mobile, every locale). Python 3.9+, stdlib only."""
from __future__ import annotations

from pathlib import Path
import sys
import xml.etree.ElementTree as ET

sys.path.insert(0, str(Path(__file__).resolve().parent))
from design import (INK, MUTED, TEXT, LINE, SURFACE, arrow, badge, card, document,  # noqa: E402
                    gradient, header, icon, marker, t, tblock, text_width, wrap)

ROOT = Path(__file__).resolve().parents[2]

# step colour, icon; text per locale
STEPS = (("#64748b", "user"), ("#4f46e5", "bot"), ("#0d9488", "edit"), ("#d97706", "search"), ("#db2777", "check"))
SPEC = {
    "en": {
        "eyebrow": "HOW A SESSION WORKS",
        "title": "Your evidence in, a reviewed .tex edit out",
        "steps": (
            ("You supply", "notes, draft, scope", "AUTHOR"),
            ("Agent + skill", "routes by contribution, loads only the guides it needs", "AGENT"),
            ("Edits .tex", "unknown facts stay as % HCI-TODO", "AGENT"),
            ("Check", "latex_audit.py --todos lists what remains", "SCRIPT"),
            ("You review", "every claim, as the author", "AUTHOR"),
        ),
    },
    "ko": {
        "eyebrow": "작업 흐름",
        "title": "연구 근거를 넣으면, 바로 검토할 수 있는 .tex 수정본이 나옵니다",
        "steps": (
            ("저자가 제공", "연구 노트·초안·작업 범위", "저자"),
            ("에이전트 + 스킬", "기여 유형을 판단하고 필요한 가이드만 불러옴", "에이전트"),
            (".tex 수정", "모르는 사실은 % HCI-TODO로 남김", "에이전트"),
            ("점검", "latex_audit.py --todos로 남은 항목 확인", "스크립트"),
            ("저자 검토", "모든 주장을 저자가 직접 확인", "저자"),
        ),
    },
}


def build(cfg: dict, lang: str, mobile: bool) -> str:
    W = 400 if mobile else 1120
    m = 24 if mobile else 36
    head, y = header(m, m, W - 2 * m, cfg["eyebrow"], cfg["title"], title_size=22 if mobile else 26)
    body = [head]
    steps = cfg["steps"]
    defs = gradient("flow", [(0, STEPS[0][0]), (0.5, STEPS[2][0]), (1, STEPS[4][0])])
    defs += "".join(marker(f"a{i}", c) for i, (c, _) in enumerate(STEPS))
    if not mobile:
        top = y + 34
        gap = 18
        cw = (W - 2 * m - gap * 4) / 5
        # rail behind the badges
        body.append(f'<rect x="{m + cw / 2:.1f}" y="{top + 21:.1f}" width="{W - 2 * m - cw:.1f}" height="3" rx="1.5" fill="url(#flow)" opacity="0.35"/>')
        ch = 150
        for i, ((color, ic), (label, caption, actor)) in enumerate(zip(STEPS, steps)):
            x = m + i * (cw + gap)
            cy = top + 22
            body.append(badge(x + cw / 2, cy, f"{i + 1}", color, 17, 14))
            cardy = top + 58
            last = i == 4
            body.append(card(x, cardy, cw, ch, stroke=color if last else LINE, sw=1.6 if last else 1))
            body.append(f'<rect x="{x + 16:.1f}" y="{cardy + 18:.1f}" width="30" height="30" rx="9" fill="{color}" fill-opacity="0.1"/>')
            body.append(icon(ic, x + 23, cardy + 25, color))
            body.append(t(x + cw - 16, cardy + 37, actor, 10.5, color, 700, "end", 1.0))
            body.append(t(x + 16, cardy + 80, label, 18, INK, 720))
            lines = wrap(caption, cw - 32, 13.5)
            assert len(lines) <= 3, caption
            svg, _ = tblock(x + 16, cardy + 106, lines, 13.5, fill=MUTED)
            body.append(svg)
            if i < 4:
                body.append(arrow(x + cw + 3, cardy + ch / 2, x + cw + gap - 3, cardy + ch / 2, color, 2, f"a{i}"))
        H = top + 58 + ch + m
    else:
        y += 22
        ch = 92
        gap = 22
        for i, ((color, ic), (label, caption, actor)) in enumerate(zip(STEPS, steps)):
            last = i == 4
            body.append(card(m, y, W - 2 * m, ch, stroke=color if last else LINE, sw=1.6 if last else 1))
            body.append(badge(m + 30, y + ch / 2, f"{i + 1}", color, 14, 13))
            body.append(t(m + 62, y + 34, label, 17, INK, 720))
            body.append(t(W - m - 16, y + 32, actor, 10, color, 700, "end", 1.0))
            lines = wrap(caption, W - 2 * m - 80, 13)
            assert len(lines) <= 2, caption
            svg, _ = tblock(m + 62, y + 57, lines, 13, fill=MUTED)
            body.append(svg)
            if i < 4:
                body.append(arrow(m + 30, y + ch + 3, m + 30, y + ch + gap - 3, color, 2, f"a{i}"))
            y += ch + gap
        H = y - gap + m
    desc = " → ".join(f"{i + 1}. {a}: {b}" for i, (a, b, _) in enumerate(steps))
    return document(W, H, cfg["title"], desc, "".join(body), lang, defs)


def main() -> None:
    for lang, cfg in SPEC.items():
        for mobile in (False, True):
            path = ROOT / f"assets/workflow-{lang}{'-mobile' if mobile else ''}.svg"
            svg = build(cfg, lang, mobile)
            ET.fromstring(svg)
            path.write_text(svg, encoding="utf-8", newline="\n")
            print(path.relative_to(ROOT))


if __name__ == "__main__":
    main()
