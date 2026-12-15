"""Build the "writing levels" README diagrams (desktop + mobile, every locale). Stdlib only."""
from __future__ import annotations

from pathlib import Path
import sys
import xml.etree.ElementTree as ET

sys.path.insert(0, str(Path(__file__).resolve().parent))
from design import (INK, MUTED, LINE, arrow, card, document, gradient, header,  # noqa: E402
                    marker, pill, t, tblock, text_width, wrap)

ROOT = Path(__file__).resolve().parents[2]
LEVEL_COLORS = ("#4f46e5", "#0284c7", "#0d9488", "#d97706")

SPEC = {
    "en": {
        "kicker": "HOW THE SKILL PLANS A MANUSCRIPT",
        "title_desktop": "Separate the contribution, then connect four levels of prose",
        "title_mobile": "From contribution to connected prose",
        "anchor_tag": "ANCHOR",
        "anchor_title": "Contribution first",
        "anchor_lead": "Name what the paper adds to knowledge, kept apart from four independent choices:",
        "axes": ("Method", "Topic", "Venue", "Format"),
        "anchor_note": "The same method or venue can need a different structure.",
        "desc_prefix": "Separate contribution from method, topic, venue and format; then plan ",
        "levels": [
            ("Section", "Give the argument a purpose.", "What must the reader understand here?"),
            ("Subsection", "Order the questions.", "What needs to be explained first?"),
            ("Paragraph", "Develop one meaningful step.", "What claim, evidence or interpretation advances?"),
            ("Sentence", "Connect each inference.", "What carries forward, and what is new?"),
        ],
    },
    "ko": {
        "kicker": "논문을 설계하는 방식",
        "title_desktop": "기여를 먼저 구분하고, 네 수준을 연결해 설계합니다",
        "title_mobile": "기여 구분부터 문장 연결까지",
        "anchor_tag": "출발점",
        "anchor_title": "기여를 먼저",
        "anchor_lead": "논문이 더하는 새로운 지식을 네 가지 독립된 선택과 분리해 파악합니다.",
        "axes": ("연구 방법", "주제", "제출 학회", "원고 형식"),
        "anchor_note": "같은 방법·학회라도 기여가 다르면 논증 구조가 달라집니다.",
        "desc_prefix": "기여를 연구 방법·주제·학회·원고 형식과 구분한 뒤 연결해 설계: ",
        "levels": [
            ("섹션", "논증에서 맡을 역할을 정합니다.", "독자가 여기서 무엇을 이해해야 할까요?"),
            ("하위섹션", "질문의 순서를 설계합니다.", "무엇을 먼저 설명해야 할까요?"),
            ("문단", "논증을 한 단계 발전시킵니다.", "어떤 주장·근거·해석을 더할까요?"),
            ("문장", "추론과 추론을 연결합니다.", "무엇을 이어받고, 무엇을 새로 더할까요?"),
        ],
    },
}

ANCHOR_DEFS = gradient("anc", [(0, "#1e1b4b"), (1, "#312e81")], "100%", "100%")
ANCHOR_DEFS += "".join(marker(f"l{i}", c) for i, c in enumerate(LEVEL_COLORS))


def anchor(cfg: dict, x: float, y: float, w: float, compact: bool, minh: float = 0) -> tuple[str, float]:
    pad = 22
    out = []
    inner = []
    yy = y + pad
    s, pw = pill(x + pad, yy, cfg["anchor_tag"], "#a5b4fc", "#312e81", 10.5, 700)
    inner.append(s)
    yy += 22 + 30
    inner.append(t(x + pad, yy, cfg["anchor_title"], 22, "#ffffff", 760, spacing=-0.3))
    yy += 12
    lines = wrap(cfg["anchor_lead"], w - 2 * pad, 13.5)
    svg, h = tblock(x + pad, yy + 16, lines, 13.5, fill="#c7d2fe")
    inner.append(svg)
    yy += h + 16
    cols = 4 if compact else 2
    gw = (w - 2 * pad - (cols - 1) * 8) / cols
    for i, axis in enumerate(cfg["axes"]):
        cx = x + pad + (i % cols) * (gw + 8)
        cy = yy + (i // cols) * 40
        inner.append(f'<rect x="{cx:.1f}" y="{cy:.1f}" width="{gw:.1f}" height="32" rx="9" fill="#ffffff" fill-opacity="0.07" stroke="#818cf8" stroke-opacity="0.35" stroke-dasharray="3 3"/>')
        inner.append(t(cx + gw / 2, cy + 20.5, axis, 12.5, "#e0e7ff", 600, "middle"))
    yy += ((len(cfg["axes"]) - 1) // cols + 1) * 40 + 10
    inner.append(f'<line x1="{x + pad}" y1="{yy:.1f}" x2="{x + w - pad}" y2="{yy:.1f}" stroke="#818cf8" stroke-opacity="0.3"/>')
    lines = wrap(cfg["anchor_note"], w - 2 * pad - 16, 12.5)
    inner.append(f'<circle cx="{x + pad + 4}" cy="{yy + 19:.1f}" r="3.5" fill="#fbbf24"/>')
    svg, h = tblock(x + pad + 16, yy + 23, lines, 12.5, fill="#fde68a")
    inner.append(svg)
    yy += 23 + h + pad - 10
    hgt = max(yy - y, minh)
    out.append(card(x, y, w, hgt, fill="url(#anc)", stroke="#312e81"))
    out += inner
    return "".join(out), hgt


def levels(cfg: dict, x: float, y: float, w: float, mobile: bool) -> tuple[str, float]:
    out = []
    step = 16 if mobile else 26
    rh = 96 if mobile else 74
    gap = 12
    for i, (label, lead, question) in enumerate(cfg["levels"]):
        c = LEVEL_COLORS[i]
        rx = x + i * step
        ry = y + i * (rh + gap)
        rw = w - i * step
        out.append(card(rx, ry, rw, rh))
        out.append(f'<rect x="{rx:.1f}" y="{ry + 14:.1f}" width="4" height="{rh - 28}" rx="2" fill="{c}"/>')
        num = f"0{i + 1}"
        if mobile:
            out.append(t(rx + 20, ry + 30, num, 12, c, 760, spacing=0.6))
            out.append(t(rx + 46, ry + 30, label, 17, INK, 740))
            out.append(t(rx + 20, ry + 57, lead, 14, "#1e293b", 600))
            out.append(t(rx + 20, ry + 79, question, 12.5, MUTED))
        else:
            out.append(t(rx + 22, ry + 44, num, 13, c, 760, spacing=0.6))
            out.append(t(rx + 52, ry + 45, label, 19, INK, 740))
            div = rx + 190
            out.append(f'<line x1="{div}" y1="{ry + 18}" x2="{div}" y2="{ry + rh - 18}" stroke="{LINE}"/>')
            out.append(t(div + 20, ry + 32, lead, 15.5, "#1e293b", 620))
            out.append(t(div + 20, ry + 54, question, 13.5, MUTED))
        if i:
            px = x + (i - 1) * step + 12
            out.append(f'<path d="M{px:.1f} {ry - gap - 4:.1f} V{ry + rh / 2:.1f} H{rx - 4:.1f}" fill="none" stroke="{c}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" marker-end="url(#l{i})" opacity="0.9"/>')
    return "".join(out), 4 * rh + 3 * gap


def build(cfg: dict, lang: str, mobile: bool) -> str:
    W = 440 if mobile else 1120
    m = 24 if mobile else 36
    title = cfg["title_mobile" if mobile else "title_desktop"]
    head, y = header(m, m, W - 2 * m, cfg["kicker"], title, title_size=22 if mobile else 26)
    body = [head]
    y += 26
    if mobile:
        svg, ah = anchor(cfg, m, y, W - 2 * m, True)
        body.append(svg)
        y += ah
        body.append(arrow(m + 12, y + 4, m + 12, y + 26, LEVEL_COLORS[0], 2, "l0"))
        y += 30
        svg, lh = levels(cfg, m, y, W - 2 * m, True)
        body.append(svg)
        H = y + lh + m
    else:
        aw = 300
        _, lh = levels(cfg, 0, 0, 600, False)
        svg, ah = anchor(cfg, m, y, aw, False, lh)
        body.append(svg)
        lx = m + aw + 56
        svg, lh = levels(cfg, lx, y, W - m - lx, False)
        body.append(svg)
        body.append(arrow(m + aw + 6, y + 37, lx - 6, y + 37, LEVEL_COLORS[0], 2, "l0"))
        H = y + max(ah, lh) + m
    desc = cfg["desc_prefix"] + " → ".join(f"{a}: {q}" for a, _, q in cfg["levels"])
    return document(W, H, title, desc, "".join(body), lang, ANCHOR_DEFS)


def main() -> None:
    for lang, cfg in SPEC.items():
        for mobile in (False, True):
            path = ROOT / f"assets/writing-levels-{lang}{'-mobile' if mobile else ''}.svg"
            svg = build(cfg, lang, mobile)
            ET.fromstring(svg)
            path.write_text(svg, encoding="utf-8", newline="\n")
            print(path.relative_to(ROOT))


if __name__ == "__main__":
    main()
