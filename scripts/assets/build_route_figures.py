"""Build the contribution-guide figures shipped inside the skill bundle.

For each route spec in ``scripts/assets/route_figures/<route>.json`` this writes,
for every locale in ``LOCALES``:

- ``<route>-arc-<lang>.svg``     the argument arc: the reader's path through the paper
- ``<route>-ledger-<lang>.svg``  the claim-evidence ledger: what each evidence type can carry

plus ``route-chooser-<lang>.svg`` from ``route_figures/_chooser.json``. Output goes to
``skills/hci-academic-writing/references/figures/``. Standard library only.

    python3 scripts/assets/build_route_figures.py          # write
    python3 scripts/assets/build_route_figures.py --check  # verify files are current
"""
from __future__ import annotations

import json
from pathlib import Path
import sys
import xml.etree.ElementTree as ET

sys.path.insert(0, str(Path(__file__).resolve().parent))
from design import (FAINT, INK, LINE, MUTED, ROLES, ROUTES, TEXT, WARN, WARN_TINT,  # noqa: E402
                    arrow, badge, card, document, footer, gradient, header, icon,
                    marker, pill, t, tblock, text_width, wrap)
from xml.sax.saxutils import escape  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
SPECS = Path(__file__).resolve().parent / "route_figures"
OUT = ROOT / "skills" / "hci-academic-writing" / "references" / "figures"
LOCALES = ("en", "ko")
W = 1200
M = 40

UI = {
    "en": {
        "arc": "ARGUMENT ARC", "ledger": "CLAIM–EVIDENCE LEDGER", "contract": "WORKING CONTRACT",
        "asks": "Reader asks", "deliver": "Deliver", "variants": "Adapt the arc", "caution": "Watch out",
        "evidence": "Evidence you have", "claim": "Claim it can carry", "trap": "Trap to avoid",
        "rule": "Rule of thumb",
        "source": "Distilled from references/routes/{route}.md. A conditional starting point, not a venue template or required section list.",
        "chooser": "WHICH CONTRIBUTION GUIDE?",
    },
    "ko": {
        "arc": "논증 흐름", "ledger": "주장–근거 대응표", "contract": "핵심 기여 문장",
        "asks": "독자의 질문", "deliver": "채울 내용", "variants": "구조 변형 예시", "caution": "주의",
        "evidence": "확보한 근거", "claim": "뒷받침할 수 있는 주장", "trap": "피해야 할 과잉 주장",
        "rule": "핵심 원칙",
        "source": "references/routes/{route}.ko.md의 핵심을 정리한 그림입니다. 학회 고정 양식이나 필수 목차가 아닌 조건부 출발점입니다.",
        "chooser": "어떤 기여 가이드를 열까요?",
    },
}

ROUTE_NAMES = {
    "artifact": {"en": "Artifact · system · technique", "ko": "아티팩트 · 시스템 · 기법"},
    "empirical-quantitative": {"en": "Quantitative empirical", "ko": "정량 실증 연구"},
    "empirical-qualitative": {"en": "Qualitative · interpretive", "ko": "정성 · 해석적 실증 연구"},
    "design": {"en": "Design · RtD", "ko": "디자인 · RtD"},
    "conceptual": {"en": "Conceptual · critical", "ko": "개념 · 이론 · 비판"},
    "method": {"en": "Method · instrument", "ko": "방법론 · 측정 · 평가"},
    "resource": {"en": "Dataset · resource", "ko": "데이터셋 · 연구 자원"},
    "review": {"en": "Review · synthesis", "ko": "문헌 리뷰 · 연구 종합"},
    "hybrids": {"en": "Hybrid contribution", "ko": "복합 기여 (Hybrid)"},
}


def L(value, lang):
    """Pick a locale from a {"en": .., "ko": ..} value (falls back to English)."""
    if isinstance(value, dict):
        return value.get(lang) or value["en"]
    return value


def rich_lines(lines: list[str], x: float, y: float, size: float, lh: float, base: str, hi: str,
               weight: int = 400, hi_weight: int = 650) -> str:
    """Render wrapped lines where [bracketed] slots are highlighted; brackets are dropped."""
    out = []
    on = False
    for i, line in enumerate(lines):
        parts, buf = [], ""
        for ch in line:
            if ch in "[]":
                if buf:
                    parts.append((buf, on))
                buf = ""
                on = ch == "["
            else:
                buf += ch
        if buf:
            parts.append((buf, on))
        spans = "".join(
            f'<tspan fill="{hi if h else base}" font-weight="{hi_weight if h else weight}">{escape(s)}</tspan>'
            for s, h in parts)
        out.append(f'<text x="{x:.1f}" y="{y + i * lh:.1f}" font-size="{size}" xml:space="preserve">{spans}</text>')
    return "".join(out)


def strip_brackets(s: str) -> str:
    return s.replace("[", "").replace("]", "")

# ------------------------------------------------------------------ arc --


def build_arc(spec: dict, lang: str) -> str:
    route = spec["route"]
    rc = ROUTES[route]["c"]
    ui = UI[lang]
    arc = spec["arc"]
    eyebrow = f"{ROUTE_NAMES[route][lang].upper() if lang == 'en' else ROUTE_NAMES[route][lang]}  ·  {ui['arc']}"
    head, y = header(M, M, W - 2 * M, eyebrow, L(arc["title"], lang), L(arc.get("subtitle", ""), lang), rc)
    body = [head]
    defs = gradient("rail", [(0, rc), (1, ROLES[arc["stages"][-1]["role"]]["c"])])
    defs += marker("arw", rc)

    # contract banner
    y += 22
    contract = L(arc["contract"], lang)
    cw = W - 2 * M
    lines = wrap(contract, cw - 220, 15.5)
    ch = max(64, 30 + len(lines) * 23)
    body.append(card(M, y, cw, ch, fill="#ffffff", stroke=LINE))
    body.append(f'<rect x="{M}" y="{y}" width="190" height="{ch}" rx="14" fill="{rc}" fill-opacity="0.08"/>')
    body.append(f'<rect x="{M + 176}" y="{y}" width="14" height="{ch}" fill="{rc}" fill-opacity="0.08"/>')
    body.append(icon("doc", M + 20, y + ch / 2 - 9, rc, 18))
    sp = 1.1 if ui["contract"].isascii() else 0
    body.append(t(M + 46, y + ch / 2 + 4, ui["contract"], 10.5, rc, 750, spacing=sp))
    body.append(rich_lines(lines, M + 214, y + ch / 2 - (len(lines) - 1) * 23 / 2 + 5.5, 15.5, 23, TEXT, rc))
    y += ch + 34

    # stages
    stages = arc["stages"]
    n = len(stages)
    gap = 16
    sw = (W - 2 * M - gap * (n - 1)) / n
    inner = sw - 32
    prepared = []
    for st in stages:
        tl = wrap(L(st["title"], lang), inner, 16.5)
        ql = wrap(L(st["ask"], lang), inner - 4, 13)
        dl = [wrap(d, inner - 14, 12.5) for d in L(st["deliver"], lang)]
        prepared.append((tl, ql, dl))
    def stage_h(p):
        tl, ql, dl = p
        return 50 + len(tl) * 21 + 12 + len(ql) * 18.5 + 22 + sum(len(d) * 17.5 + 6 for d in dl) + 12
    sh = max(stage_h(p) for p in prepared)
    rail_y = y + 18
    body.append(f'<rect x="{M + sw / 2:.1f}" y="{rail_y - 1.5:.1f}" width="{W - 2 * M - sw:.1f}" height="3" rx="1.5" fill="url(#rail)" opacity="0.3"/>')
    top = y + 50
    for i, (st, (tl, ql, dl)) in enumerate(zip(stages, prepared)):
        role = ROLES[st["role"]]
        x = M + i * (sw + gap)
        body.append(badge(x + sw / 2, rail_y, str(i + 1), role["c"], 15, 13))
        body.append(card(x, top, sw, sh))
        body.append(f'<rect x="{x + 16:.1f}" y="{top:.1f}" width="{sw - 32:.1f}" height="3" rx="1.5" fill="{role["c"]}"/>')
        s, _ = pill(x + 16, top + 16, role[lang], role["c"], role["tint"], 10.5, 700, pad=8, h=20)
        body.append(s)
        yy = top + 16 + 20 + 22
        svg, h = tblock(x + 16, yy, tl, 16.5, 21, fill=INK, weight=720)
        body.append(svg)
        yy += h - 4
        # reader question
        qh = len(ql) * 18.5 + 12
        body.append(f'<rect x="{x + 12:.1f}" y="{yy:.1f}" width="{sw - 24:.1f}" height="{qh:.1f}" rx="9" fill="{role["tint"]}" fill-opacity="0.55"/>')
        svg, _ = tblock(x + 20, yy + 18.5, ql, 13, 18.5, fill=role["ink"], italic=(lang == "en"))
        body.append(svg)
        yy += qh + 22
        for d in dl:
            body.append(f'<circle cx="{x + 20:.1f}" cy="{yy - 4:.1f}" r="2.4" fill="{role["c"]}"/>')
            svg, h = tblock(x + 30, yy, d, 12.5, 17.5, fill=TEXT)
            body.append(svg)
            yy += h + 6
        if i < n - 1:
            body.append(arrow(x + sw + 2, top + sh / 2, x + sw + gap - 2, top + sh / 2, FAINT, 1.8))
    y = top + sh + 30

    # variants + caution side by side
    variants = arc.get("variants", [])
    caution = L(arc.get("caution", ""), lang)
    vw = (W - 2 * M) * 0.62
    cwid = W - 2 * M - vw - 16
    vlines = []
    labw = min(vw * 0.4, max([text_width(L(v["label"], lang), 12.5, ) for v in variants] or [0]) + 18)
    for v in variants:
        lab = L(v["label"], lang)
        txt = L(v["text"], lang)
        ll = wrap(txt, vw - 40 - labw, 12.5)
        vlines.append((lab, labw, ll))
    vh = 44 + sum(max(1, len(ll)) * 18 + 10 for _, _, ll in vlines) + 6
    clines = wrap(caution, cwid - 40, 13)
    chh = 44 + len(clines) * 19 + 10
    bh = max(vh, chh)
    body.append(card(M, y, vw, bh, shadow="shs"))
    body.append(icon("layers", M + 18, y + 16, rc, 16))
    body.append(t(M + 42, y + 29, ui["variants"], 13, INK, 720))
    yy = y + 56
    for lab, labw, ll in vlines:
        body.append(t(M + 20, yy, lab, 12.5, rc, 700))
        svg, h = tblock(M + 20 + labw, yy, ll, 12.5, 18, fill=MUTED)
        body.append(svg)
        yy += max(1, len(ll)) * 18 + 10
    cx = M + vw + 16
    body.append(card(cx, y, cwid, bh, fill=WARN_TINT, stroke="#fecdd3", shadow="shs"))
    body.append(icon("warn", cx + 18, y + 15, WARN, 17))
    body.append(t(cx + 44, y + 29, ui["caution"], 13, WARN, 720))
    svg, _ = tblock(cx + 20, y + 56, clines, 13, 19, fill="#9f1239")
    body.append(svg)
    y += bh + 20
    svg, h = footer(M, y + 8, W - 2 * M, ui["source"].format(route=route))
    body.append(svg)
    H = y + h + M - 8
    desc = L(arc["title"], lang) + ". " + strip_brackets(contract) + " " + " → ".join(
        f"{i + 1}. {L(s['title'], lang)} ({L(s['ask'], lang)})" for i, s in enumerate(stages))
    return document(W, H, L(arc["title"], lang), desc, "".join(body), lang, defs, (rc, ROLES[stages[-1]["role"]]["c"]))

# --------------------------------------------------------------- ledger --


def build_ledger(spec: dict, lang: str) -> str:
    route = spec["route"]
    rc = ROUTES[route]["c"]
    tint = ROUTES[route]["tint"]
    ui = UI[lang]
    led = spec["ledger"]
    eyebrow = f"{ROUTE_NAMES[route][lang].upper() if lang == 'en' else ROUTE_NAMES[route][lang]}  ·  {ui['ledger']}"
    head, y = header(M, M, W - 2 * M, eyebrow, L(led["title"], lang), L(led.get("subtitle", ""), lang), rc)
    body = [head]
    defs = marker("arw", rc) + marker("arx", "#fda4af")
    y += 44
    c1, c2, c3 = 300, 430, W - 2 * M - 300 - 430 - 2 * 44
    x1, x2 = M, M + c1 + 44
    x3 = x2 + c2 + 44
    for x, w, lab, col, ic in ((x1, c1, ui["evidence"], rc, "search"), (x2, c2, ui["claim"], INK, "target"), (x3, c3, ui["trap"], WARN, "warn")):
        body.append(icon(ic, x + 2, y - 13, col, 15))
        sp = 0.2
        body.append(t(x + 24, y, lab, 13, col, 720, spacing=sp))
    y += 14
    body.append(f'<line x1="{M}" y1="{y}" x2="{W - M}" y2="{y}" stroke="{LINE}"/>')
    y += 16
    for i, row in enumerate(led["rows"]):
        el = wrap(L(row["evidence"], lang), c1 - 64, 14.5)
        cl = wrap(L(row["claim"], lang), c2 - 36, 14)
        tl = wrap(L(row["trap"], lang), c3 - 36, 13)
        rh = max(len(el) * 20, len(cl) * 20, len(tl) * 19) + 30
        # evidence chip
        body.append(card(x1, y, c1, rh, fill=tint, stroke=tint, shadow="shs"))
        body.append(f'<circle cx="{x1 + 24}" cy="{y + rh / 2:.1f}" r="12" fill="{rc}"/>')
        body.append(t(x1 + 24, y + rh / 2 + 4.5, str(i + 1), 12, "#ffffff", 750, "middle"))
        svg, h = tblock(x1 + 46, y + rh / 2 - (len(el) - 1) * 10 + 5, el, 14.5, 20, fill=INK, weight=650)
        body.append(svg)
        # claim card
        body.append(card(x2, y, c2, rh, shadow="shs"))
        svg, h = tblock(x2 + 18, y + rh / 2 - (len(cl) - 1) * 10 + 5, cl, 14, 20, fill=TEXT)
        body.append(svg)
        # trap card
        body.append(card(x3, y, c3, rh, fill=WARN_TINT, stroke="#ffe4e6", shadow=""))
        svg, h = tblock(x3 + 18, y + rh / 2 - (len(tl) - 1) * 9.5 + 4.5, tl, 13, 19, fill="#9f1239")
        body.append(svg)
        body.append(arrow(x1 + c1 + 6, y + rh / 2, x2 - 6, y + rh / 2, rc, 2, "arw"))
        body.append(arrow(x2 + c2 + 6, y + rh / 2, x3 - 6, y + rh / 2, "#fda4af", 1.6, "arx", dash="2 4"))
        y += rh + 12
    rule = L(led.get("rule", ""), lang)
    if rule:
        y += 8
        rl = wrap(rule, W - 2 * M - 190, 14)
        rh = len(rl) * 21 + 28
        body.append(card(M, y, W - 2 * M, rh, fill="#0f172a", stroke="#0f172a"))
        body.append(icon("spark", M + 20, y + rh / 2 - 8, "#fbbf24", 16))
        body.append(t(M + 46, y + rh / 2 + 4.5, ui["rule"], 13, "#fbbf24", 720))
        body.append(rich_lines(rl, M + 170, y + rh / 2 - (len(rl) - 1) * 10.5 + 5, 14, 21, "#e2e8f0", "#fde68a", 400, 650))
        y += rh
    y += 20
    svg, h = footer(M, y + 8, W - 2 * M, ui["source"].format(route=route))
    body.append(svg)
    H = y + h + M - 8
    desc = L(led["title"], lang) + ". " + " ".join(
        f"{L(r['evidence'], lang)} → {L(r['claim'], lang)} (≠ {L(r['trap'], lang)})." for r in led["rows"])
    return document(W, H, L(led["title"], lang), desc, "".join(body), lang, defs, (rc, WARN))

# -------------------------------------------------------------- chooser --


def build_chooser(spec: dict, lang: str) -> str:
    ui = UI[lang]
    head, y = header(M, M, W - 2 * M, ui["chooser"], L(spec["title"], lang), L(spec["subtitle"], lang), INK)
    body = [head]
    y += 26
    q = L(spec["question"], lang)
    qw = min(W - 2 * M, text_width(q, 17) + 80)
    qx = (W - qw) / 2
    body.append(card(qx, y, qw, 52, fill="#0f172a", stroke="#0f172a", r=26))
    body.append(icon("q", qx + 22, y + 17, "#fbbf24", 18))
    body.append(t(qx + 50, y + 32, q, 17, "#ffffff", 650))
    y += 52
    tiles = spec["tiles"]
    cols, gap = 3, 18
    tw = (W - 2 * M - gap * (cols - 1)) / cols
    prepared = []
    for tile in tiles:
        il = wrap(L(tile["if"], lang), tw - 44, 13.5)
        al = wrap(L(tile["arc"], lang), tw - 44, 12)
        prepared.append((il, al))
    th = max(76 + len(il) * 19.5 + 14 + len(al) * 17 + 40 for il, al in prepared)
    y += 34
    body.append(f'<path d="M{W / 2:.1f} {y - 34:.1f} V{y - 12:.1f}" stroke="{FAINT}" stroke-width="1.8" stroke-linecap="round" marker-end="url(#ah)"/>')
    for i, (tile, (il, al)) in enumerate(zip(tiles, prepared)):
        route = tile["route"]
        rc, rt = ROUTES[route]["c"], ROUTES[route]["tint"]
        x = M + (i % cols) * (tw + gap)
        yy = y + (i // cols) * (th + gap)
        hyb = route == "hybrids"
        body.append(card(x, yy, tw, th, stroke=rc if hyb else LINE, sw=1.4 if hyb else 1,
                         extra=' stroke-dasharray="5 4"' if hyb else ""))
        body.append(f'<rect x="{x:.1f}" y="{yy + 18:.1f}" width="4" height="{th - 36:.1f}" rx="2" fill="{rc}"/>')
        body.append(f'<rect x="{x + 22:.1f}" y="{yy + 18:.1f}" width="30" height="30" rx="9" fill="{rt}"/>')
        body.append(t(x + 37, yy + 38, str(i + 1), 13.5, rc, 760, "middle"))
        body.append(t(x + 62, yy + 39, ROUTE_NAMES[route][lang], 16.5, INK, 740))
        svg, h = tblock(x + 22, yy + 76, il, 13.5, 19.5, fill=TEXT)
        body.append(svg)
        ay = yy + 76 + h + 2
        body.append(f'<line x1="{x + 22:.1f}" y1="{ay:.1f}" x2="{x + tw - 22:.1f}" y2="{ay:.1f}" stroke="{LINE}"/>')
        svg, h2 = tblock(x + 22, ay + 20, al, 12, 17, fill=MUTED)
        body.append(svg)
        body.append(t(x + 22, yy + th - 16, f"routes/{route}{'' if lang == 'en' else '.' + lang}.md", 11.5, rc, 650,
                      family="'JetBrains Mono', Consolas, monospace"))
        if tile.get("maps"):
            body.append(t(x + tw - 20, yy + th - 16, tile["maps"], 11.5, FAINT, 600, "end"))
    rows = (len(tiles) + cols - 1) // cols
    y += rows * th + (rows - 1) * gap + 20
    svg, h = footer(M, y + 8, W - 2 * M, L(spec["note"], lang))
    body.append(svg)
    H = y + h + M - 8
    desc = q + " " + " ".join(f"{ROUTE_NAMES[t_['route']][lang]}: {L(t_['if'], lang)}" for t_ in tiles)
    return document(W, H, L(spec["title"], lang), desc, "".join(body), lang, "", ("#6366f1", "#db2777"))

# ----------------------------------------------------------------- main --


def outputs() -> dict[str, str]:
    files: dict[str, str] = {}
    for path in sorted(SPECS.glob("*.json")):
        spec = json.loads(path.read_text(encoding="utf-8"))
        for lang in LOCALES:
            if path.stem == "_chooser":
                files[f"route-chooser-{lang}.svg"] = build_chooser(spec, lang)
                continue
            if "arc" in spec:
                files[f"{spec['route']}-arc-{lang}.svg"] = build_arc(spec, lang)
            if "ledger" in spec:
                files[f"{spec['route']}-ledger-{lang}.svg"] = build_ledger(spec, lang)
    for name, svg in files.items():
        ET.fromstring(svg)
    return files


def main() -> int:
    check = "--check" in sys.argv[1:]
    only = [a for a in sys.argv[1:] if not a.startswith("--")]
    files = outputs()
    OUT.mkdir(parents=True, exist_ok=True)
    stale = []
    for name, svg in files.items():
        if only and not any(o in name for o in only):
            continue
        path = OUT / name
        if check:
            if not path.exists() or path.read_text(encoding="utf-8") != svg:
                stale.append(name)
        else:
            path.write_text(svg, encoding="utf-8", newline="\n")
            print(path.relative_to(ROOT))
    if check:
        print(f"{len(files) - len(stale)}/{len(files)} route figures current")
        for name in stale:
            print("stale:", name)
        return 1 if stale else 0
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
