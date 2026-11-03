"""Build bilingual session workflow SVGs with Python 3.9+ standard library."""
from html import escape
from pathlib import Path
from unicodedata import east_asian_width
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[2]
FONT_STACK = (
    "-apple-system,BlinkMacSystemFont,Segoe UI,Arial,"
    "Apple SD Gothic Neo,Malgun Gothic,sans-serif"
)
PAPER, TEAL, GREY, VERMILION = "#f7f5ef", "#173f3c", "#65736d", "#b75b3e"
SPEC = {
    "en": {
        "kicker": "HOW A SESSION WORKS",
        "title": "Your evidence in, a reviewed .tex edit out",
        "steps": (
            ("You supply", "notes, draft, scope"),
            ("Agent + skill", "routes by contribution"),
            ("Edits .tex", "unknowns stay %\u00a0HCI-TODO"),
            ("Check", "latex_audit.py --todos"),
            ("You review", "every claim, as author"),
        ),
    },
    "ko": {
        "kicker": "작업 흐름",
        "title": "근거를 넣으면, 검토할 수 있는 .tex 수정이 나옵니다",
        "steps": (
            ("내가 제공", "연구 노트·초안·작업 범위"),
            ("에이전트 + 스킬", "기여 유형에 맞는 지침"),
            (".tex 수정", "모르는 사실은 %\u00a0HCI-TODO"),
            ("점검", "latex_audit.py --todos"),
            ("저자 검토", "모든 주장을 직접 확인"),
        ),
    },
}


def estimated_width(value: str, size: float, spacing: float = 0) -> float:
    """Allow 1em for Korean/wide glyphs and 0.6em for Latin glyphs."""
    return sum(1.0 if east_asian_width(c) in "WF" else 0.6 for c in value) * size + max(0, len(value) - 1) * spacing


def text(value: str, x: float, y: float, width: float, size: float,
         color: str = TEAL, weight: int = 400, spacing: float = 0) -> str:
    # Reserve a little extra room beyond the requested glyph estimate.
    available = width - 2
    while estimated_width(value, size, spacing) > available:
        size = round(size - 0.1, 1)
        if size <= 0:
            raise ValueError("Text cannot fit its allocated width")
    return (
        f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" '
        f'letter-spacing="{spacing}" fill="{color}">{escape(value)}</text>'
    )


def wrap(value: str, width: float, size: float) -> list[str]:
    lines: list[str] = []
    for word in value.split(" "):  # keep non-breaking spaces together
        candidate = f"{lines[-1]} {word}" if lines else word
        if lines and estimated_width(candidate, size) <= width - 2:
            lines[-1] = candidate
        else:
            lines.append(word)
    return lines


def build(cfg: dict, mobile: bool) -> str:
    width, height = (390, 706) if mobile else (1000, 260)
    margin = 20 if mobile else 28
    title_lines = wrap(cfg["title"], width - 2 * margin, 22) if mobile else [cfg["title"]]
    desc = " → ".join(f"{i + 1}. {label}: {caption}" for i, (label, caption) in enumerate(cfg["steps"]))
    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}" role="img" aria-labelledby="title desc">',
        f'<title id="title">{escape(cfg["title"])}</title>',
        f'<desc id="desc">{escape(desc)}</desc>',
        '<defs><pattern id="dots" width="20" height="20" patternUnits="userSpaceOnUse">'
        '<circle cx="1" cy="1" r="0.65" fill="#dfd9cd"/></pattern></defs>',
        f'<rect x="0.75" y="0.75" width="{width - 1.5}" height="{height - 1.5}" '
        f'rx="20" fill="{PAPER}" stroke="#dedad0" stroke-width="1.5"/>',
        f'<rect x="1.5" y="1.5" width="{width - 3}" height="{height - 3}" '
        'rx="19" fill="url(#dots)"/>',
        f'<g font-family="{FONT_STACK}">',
        text(cfg["kicker"], margin, 34, width - 2 * margin, 11, GREY, 700, 1.8),
    ]
    for i, line in enumerate(title_lines):
        out.append(text(line, margin, 66 + 28 * i, width - 2 * margin, 22 if mobile else 25, weight=700))

    card_w, card_h, gap = (350, 92, 22) if mobile else (176, 132, 16)
    start_y = 138 if mobile else 100
    assert 66 + 28 * (len(title_lines) - 1) + 12 < start_y
    for i, (label, caption) in enumerate(cfg["steps"]):
        x = margin if mobile else margin + i * (card_w + gap)
        y = start_y + i * (card_h + gap) if mobile else start_y
        accent = VERMILION if i == 4 else TEAL
        if i:
            if mobile:
                cx = x + card_w / 2
                out.append(f'<path d="M{cx} {y - gap} V{y - 5}" stroke="{accent}" stroke-width="1.8"/>')
                points = f"{cx},{y} {cx - 4},{y - 7} {cx + 4},{y - 7}"
            else:
                cy = y + card_h / 2
                out.append(f'<path d="M{x - gap} {cy} H{x - 5}" stroke="{accent}" stroke-width="1.8"/>')
                points = f"{x},{cy} {x - 6},{cy - 4} {x - 6},{cy + 4}"
            out.append(f'<polygon points="{points}" fill="{accent}"/>')
        out += [
            f'<g transform="translate({x},{y})">',
            f'<rect width="{card_w}" height="{card_h}" rx="10" fill="#ffffff" '
            f'stroke="{VERMILION if i == 4 else "#dcd9cf"}" stroke-width="{2 if i == 4 else 1}"/>',
            f'<rect x="14" y="16" width="30" height="24" rx="6" fill="{accent}"/>',
            text(f"0{i + 1}", 21, 32, 19, 11.5, "#ffffff", 700),
        ]
        if mobile:
            out.append(text(label, 56, 34, card_w - 70, 19, accent, 700))
            out.append(text(caption, 14, 69, card_w - 28, 14, GREY))
        else:
            out.append(text(label, 14, 72, card_w - 28, 18, accent, 700))
            # Wrap at a readable size; the README scales this 1000px SVG down.
            lines = wrap(caption, card_w - 28, 14)
            assert len(lines) <= 2, caption
            for j, line in enumerate(lines):
                out.append(text(line, 14, 100 + 18 * j, card_w - 28, 14, GREY))
        out.append("</g>")
        assert x + card_w <= width - margin
        assert y + card_h <= height - 20
    out.append("</g></svg>")
    return "\n".join(out) + "\n"


def main() -> None:
    for lang, cfg in SPEC.items():
        for mobile in (False, True):
            suffix = "-mobile" if mobile else ""
            path = ROOT / f"assets/workflow-{lang}{suffix}.svg"
            svg = build(cfg, mobile)
            ET.fromstring(svg)
            path.write_text(svg, encoding="utf-8")
            ET.parse(path)
            print(path.relative_to(ROOT))


if __name__ == "__main__":
    main()
