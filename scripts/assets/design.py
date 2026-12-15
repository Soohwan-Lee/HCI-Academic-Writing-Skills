"""Shared visual system for every code-authored SVG in this repository.

Standard library only (Python 3.9+). Each builder imports the palette, type
scale and primitives from here so the README diagrams, the contribution-guide
figures and the analysis figures read as one family.

Locales: figure text lives in per-locale string tables inside each builder
(``{"en": ..., "ko": ...}``). Adding a locale means adding one table and, if the
script needs it, a glyph-width rule below; nothing else changes.
"""
from __future__ import annotations

from html import escape
from unicodedata import east_asian_width

# ---------------------------------------------------------------- tokens --
FONT = ("Inter, 'Pretendard Variable', Pretendard, 'Segoe UI Variable Text', "
        "'Segoe UI', 'Apple SD Gothic Neo', 'Malgun Gothic', 'Noto Sans KR', "
        "'Noto Sans CJK KR', system-ui, -apple-system, sans-serif")
MONO = "'JetBrains Mono', 'SF Mono', Consolas, 'D2Coding', monospace"

INK = "#0f172a"        # titles
TEXT = "#334155"       # body
MUTED = "#64748b"      # secondary
FAINT = "#94a3b8"      # tertiary, rules
LINE = "#e2e8f0"       # hairlines
SURFACE = "#ffffff"    # cards
CANVAS = "#f8fafc"     # figure background
WASH = "#f1f5f9"       # subtle panels

# Functional roles of a section in an argument (shared with the analysis figures).
ROLES = {
    "opening":    {"c": "#64748b", "tint": "#f1f5f9", "ink": "#334155", "en": "Opening",          "ko": "도입"},
    "literature": {"c": "#0284c7", "tint": "#e0f2fe", "ink": "#075985", "en": "Literature",       "ko": "관련 연구"},
    "method":     {"c": "#0d9488", "tint": "#ccfbf1", "ink": "#115e59", "en": "Method",           "ko": "방법"},
    "artifact":   {"c": "#4f46e5", "tint": "#e0e7ff", "ink": "#3730a3", "en": "Artifact / concept", "ko": "아티팩트·개념"},
    "findings":   {"c": "#d97706", "tint": "#fef3c7", "ink": "#92400e", "en": "Findings",         "ko": "결과"},
    "discussion": {"c": "#db2777", "tint": "#fce7f3", "ink": "#9d174d", "en": "Discussion",       "ko": "논의"},
}

# Identity colour for each contribution route.
ROUTES = {
    "artifact":               {"c": "#4f46e5", "tint": "#eef2ff"},
    "empirical-quantitative": {"c": "#0284c7", "tint": "#e0f2fe"},
    "empirical-qualitative":  {"c": "#0d9488", "tint": "#ccfbf1"},
    "design":                 {"c": "#ea580c", "tint": "#ffedd5"},
    "conceptual":             {"c": "#7c3aed", "tint": "#ede9fe"},
    "method":                 {"c": "#059669", "tint": "#d1fae5"},
    "resource":               {"c": "#ca8a04", "tint": "#fef9c3"},
    "review":                 {"c": "#db2777", "tint": "#fce7f3"},
    "hybrids":                {"c": "#475569", "tint": "#f1f5f9"},
}

ACCENT = "#4f46e5"
WARN = "#e11d48"
WARN_TINT = "#fff1f2"
OK = "#059669"

# ------------------------------------------------------------- text tools --


def glyph_em(ch: str) -> float:
    """Approximate advance width in em for the fallback stacks above."""
    if east_asian_width(ch) in "WF":
        return 0.98
    if ch == " ":
        return 0.28
    if ch in "il.,:;'!|":
        return 0.28
    if ch in "fjrt()[]-":
        return 0.38
    if ch in "mwMW":
        return 0.86
    if ch.isupper() or ch.isdigit():
        return 0.66 if ch.isupper() else 0.58
    if ch in "→←↔·…—–":
        return 0.9 if ch in "→←↔—" else 0.55
    return 0.54


def text_width(value: str, size: float, spacing: float = 0.0) -> float:
    return sum(glyph_em(c) for c in value) * size + max(0, len(value) - 1) * spacing


def wrap(value: str, width: float, size: float, spacing: float = 0.0) -> list[str]:
    """Greedy word wrap; also breaks inside long CJK runs if a word overflows."""
    lines: list[str] = []
    for word in value.split(" "):
        candidate = f"{lines[-1]} {word}" if lines else word
        if lines and text_width(candidate, size, spacing) <= width:
            lines[-1] = candidate
            continue
        if text_width(word, size, spacing) <= width:
            lines.append(word)
            continue
        chunk = ""
        for ch in word:
            if chunk and text_width(chunk + ch, size, spacing) > width:
                lines.append(chunk)
                chunk = ch
            else:
                chunk += ch
        lines.append(chunk)
    return lines or [""]


def t(x: float, y: float, value: str, size: float = 14, fill: str = TEXT,
      weight: int = 400, anchor: str = "start", spacing: float = 0.0,
      family: str | None = None, italic: bool = False, opacity: float | None = None) -> str:
    attrs = [f'x="{x:.1f}"', f'y="{y:.1f}"', f'font-size="{size}"', f'fill="{fill}"']
    if weight != 400:
        attrs.append(f'font-weight="{weight}"')
    if anchor != "start":
        attrs.append(f'text-anchor="{anchor}"')
    if spacing:
        attrs.append(f'letter-spacing="{spacing}"')
    if family:
        attrs.append(f'font-family="{family}"')
    if italic:
        attrs.append('font-style="italic"')
    if opacity is not None:
        attrs.append(f'opacity="{opacity}"')
    return f'<text {" ".join(attrs)}>{escape(value)}</text>'


def tblock(x: float, y: float, lines: list[str], size: float = 14, lh: float | None = None,
           **kw) -> tuple[str, float]:
    """Multi-line text; returns (svg, height consumed). ``y`` is the first baseline."""
    lh = lh or round(size * 1.45, 1)
    out = [t(x, y + i * lh, line, size, **kw) for i, line in enumerate(lines)]
    return "".join(out), lh * len(lines)


def fit(value: str, width: float, size: float, minimum: float = 9.0, spacing: float = 0.0) -> float:
    """Largest size <= ``size`` at which ``value`` fits on one line."""
    while text_width(value, size, spacing) > width and size > minimum:
        size = round(size - 0.25, 2)
    return size

# ------------------------------------------------------------- primitives --


def defs(extra: str = "") -> str:
    return (
        "<defs>"
        '<filter id="sh" x="-10%" y="-10%" width="120%" height="140%">'
        '<feDropShadow dx="0" dy="1.5" stdDeviation="2" flood-color="#0f172a" flood-opacity="0.06"/>'
        '<feDropShadow dx="0" dy="8" stdDeviation="12" flood-color="#0f172a" flood-opacity="0.07"/>'
        "</filter>"
        '<filter id="shs" x="-10%" y="-10%" width="120%" height="140%">'
        '<feDropShadow dx="0" dy="1" stdDeviation="1.5" flood-color="#0f172a" flood-opacity="0.08"/>'
        "</filter>"
        '<marker id="ah" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
        f'<path d="M1.5 1.5 L8.5 5 L1.5 8.5" fill="none" stroke="{FAINT}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></marker>'
        '<pattern id="grid" width="24" height="24" patternUnits="userSpaceOnUse">'
        '<circle cx="1" cy="1" r="0.9" fill="#e2e8f0"/></pattern>'
        f"{extra}</defs>"
    )


def marker(mid: str, color: str) -> str:
    return (f'<marker id="{mid}" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
            f'<path d="M1.5 1.5 L8.5 5 L1.5 8.5" fill="none" stroke="{color}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></marker>')


def gradient(gid: str, stops: list[tuple[float, str]], x2: str = "100%", y2: str = "0%") -> str:
    s = "".join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in stops)
    return f'<linearGradient id="{gid}" x1="0%" y1="0%" x2="{x2}" y2="{y2}">{s}</linearGradient>'


def document(width: float, height: float, title: str, desc: str, body: str,
             lang: str = "en", extra_defs: str = "", glow: tuple[str, str] = ("#6366f1", "#14b8a6")) -> str:
    """Wrap ``body`` in an accessible SVG with the shared canvas."""
    w, h = int(round(width)), int(round(height))
    glow_defs = (
        f'<radialGradient id="g1" cx="0" cy="0" r="1" gradientUnits="userSpaceOnUse" gradientTransform="translate({w * 0.04:.0f} 0) scale({w * 0.42:.0f} {h * 0.9:.0f})">'
        f'<stop offset="0" stop-color="{glow[0]}" stop-opacity="0.10"/><stop offset="1" stop-color="{glow[0]}" stop-opacity="0"/></radialGradient>'
        f'<radialGradient id="g2" cx="0" cy="0" r="1" gradientUnits="userSpaceOnUse" gradientTransform="translate({w:.0f} {h:.0f}) scale({w * 0.45:.0f} {h * 0.9:.0f})">'
        f'<stop offset="0" stop-color="{glow[1]}" stop-opacity="0.09"/><stop offset="1" stop-color="{glow[1]}" stop-opacity="0"/></radialGradient>'
    )
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
        f'role="img" aria-labelledby="title desc" lang="{lang}">'
        f'<title id="title">{escape(title)}</title><desc id="desc">{escape(desc)}</desc>'
        + defs(glow_defs + extra_defs)
        + f'<rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="22" fill="{CANVAS}" stroke="{LINE}"/>'
        + f'<rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="22" fill="url(#grid)" opacity="0.55"/>'
        + f'<rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="22" fill="url(#g1)"/>'
        + f'<rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="22" fill="url(#g2)"/>'
        + f'<g font-family="{FONT}">{body}</g></svg>\n'
    )


def header(x: float, y: float, width: float, eyebrow: str, title: str, subtitle: str = "",
           color: str = ACCENT, title_size: float = 27) -> tuple[str, float]:
    """Eyebrow chip, title and optional subtitle. Returns (svg, bottom y)."""
    out = []
    sp = 1.4 if eyebrow.isascii() else 0.2
    ew = text_width(eyebrow, 11, sp) + 32
    out.append(f'<rect x="{x}" y="{y}" width="{ew:.1f}" height="24" rx="12" fill="{color}" fill-opacity="0.09"/>')
    out.append(f'<circle cx="{x + 12}" cy="{y + 12}" r="3.5" fill="{color}"/>')
    out.append(t(x + 22, y + 16.2, eyebrow, 11, color, 700, spacing=sp))
    y += 24 + 14
    lines = wrap(title, width, title_size)
    for line in lines:
        y += title_size * 1.12
        out.append(t(x, y, line, title_size, INK, 760, spacing=-0.4))
    y += 6
    if subtitle:
        for line in wrap(subtitle, width, 15):
            y += 22
            out.append(t(x, y, line, 15, MUTED))
    return "".join(out), y


def card(x: float, y: float, w: float, h: float, fill: str = SURFACE, stroke: str = LINE,
         r: float = 14, shadow: str = "sh", sw: float = 1.0, extra: str = "") -> str:
    f = f' filter="url(#{shadow})"' if shadow else ""
    return (f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{r}" '
            f'fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{f}{extra}/>')


def pill(x: float, y: float, label: str, color: str, tint: str | None = None, size: float = 11.5,
         weight: int = 650, solid: bool = False, pad: float = 10, h: float = 22) -> tuple[str, float]:
    w = text_width(label, size) + 2 * pad
    fill = color if solid else (tint or color)
    fo = "" if solid or tint else ' fill-opacity="0.1"'
    fg = "#ffffff" if solid else color
    svg = (f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h}" rx="{h / 2}" fill="{fill}"{fo}/>'
           + t(x + pad, y + h / 2 + size * 0.36, label, size, fg, weight))
    return svg, w


def badge(cx: float, cy: float, label: str, color: str, r: float = 15, size: float = 13) -> str:
    return (f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r + 4}" fill="{color}" fill-opacity="0.12"/>'
            f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r}" fill="{color}"/>'
            + t(cx, cy + size * 0.36, label, size, "#ffffff", 750, "middle"))


def arrow(x1: float, y1: float, x2: float, y2: float, color: str = FAINT, width: float = 1.8,
          mid: str = "ah", curve: float = 0.0, dash: str | None = None) -> str:
    """Straight or gently curved connector with a rounded chevron head."""
    if curve:
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2
        d = f"M{x1:.1f} {y1:.1f} Q{mx + curve:.1f} {my - curve:.1f} {x2:.1f} {y2:.1f}"
    elif abs(y1 - y2) > 1 and abs(x1 - x2) > 1:
        cx = (x1 + x2) / 2
        d = f"M{x1:.1f} {y1:.1f} C{cx:.1f} {y1:.1f} {cx:.1f} {y2:.1f} {x2:.1f} {y2:.1f}"
    else:
        d = f"M{x1:.1f} {y1:.1f} L{x2:.1f} {y2:.1f}"
    ds = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}" '
            f'stroke-linecap="round"{ds} marker-end="url(#{mid})"/>')


def footer(x: float, y: float, width: float, note: str, size: float = 11.5) -> tuple[str, float]:
    lines = wrap(note, width, size)
    svg, h = tblock(x, y, lines, size, fill=FAINT)
    return svg, h


def icon(kind: str, x: float, y: float, color: str, s: float = 16) -> str:
    """Tiny line icons drawn in a 16x16 box at (x, y)."""
    k = s / 16
    g = f'<g transform="translate({x:.1f} {y:.1f}) scale({k:.3f})" fill="none" stroke="{color}" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round">'
    paths = {
        "warn": '<path d="M8 2.2 L14.5 13.5 H1.5 Z"/><path d="M8 6.5 V9.4"/><circle cx="8" cy="11.6" r="0.4" fill="currentColor"/>',
        "check": '<circle cx="8" cy="8" r="6.3"/><path d="M5.2 8.2 L7.2 10.1 L10.9 6.1"/>',
        "q": '<circle cx="8" cy="8" r="6.3"/><path d="M6.2 6.3 C6.2 4.2 9.9 4.2 9.9 6.3 C9.9 7.6 8 7.8 8 9.3"/><circle cx="8" cy="11.6" r="0.4"/>',
        "doc": '<path d="M4 1.8 H9.6 L12.6 4.8 V14.2 H4 Z"/><path d="M9.4 1.8 V5 H12.6"/><path d="M6 8 H10.5 M6 10.6 H10.5"/>',
        "spark": '<path d="M8 1.6 V4.4 M8 11.6 V14.4 M1.6 8 H4.4 M11.6 8 H14.4 M3.5 3.5 L5.3 5.3 M10.7 10.7 L12.5 12.5 M3.5 12.5 L5.3 10.7 M10.7 5.3 L12.5 3.5"/>',
        "target": '<circle cx="8" cy="8" r="6.3"/><circle cx="8" cy="8" r="3.3"/><circle cx="8" cy="8" r="0.6"/>',
        "user": '<circle cx="8" cy="5.4" r="2.9"/><path d="M2.6 14.2 C3.4 10.6 12.6 10.6 13.4 14.2"/>',
        "bot": '<rect x="2.4" y="4.6" width="11.2" height="8.6" rx="2.6"/><path d="M8 4.6 V2.2"/><circle cx="5.8" cy="8.9" r="0.5"/><circle cx="10.2" cy="8.9" r="0.5"/>',
        "edit": '<path d="M2.4 13.6 L3 10.6 L10.8 2.8 L13.2 5.2 L5.4 13 Z"/><path d="M9.4 4.2 L11.8 6.6"/>',
        "search": '<circle cx="7" cy="7" r="4.6"/><path d="M10.4 10.4 L14 14"/>',
        "layers": '<path d="M8 2 L14.4 5.4 L8 8.8 L1.6 5.4 Z"/><path d="M1.6 8.4 L8 11.8 L14.4 8.4"/><path d="M1.6 11.2 L8 14.6 L14.4 11.2" opacity="0.6"/>',
    }
    body = paths[kind].replace("currentColor", color)
    return g + body + "</g>"
