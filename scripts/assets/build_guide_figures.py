"""Build the cross-cutting guide figures shipped inside the skill bundle.

Writes six SVGs (EN + KO) to ``skills/hci-academic-writing/references/figures/`` using
the shared visual system in ``design.py``:

- ``section-matrix-{en,ko}.svg``      how section jobs and structures shift across contributions
- ``section-essentials-{en,ko}.svg``  what belongs in each core manuscript section (and traps)
- ``prose-craft-{en,ko}.svg``         plain academic prose vs. verbose AI/Claude default style

Standard library only (Python 3.9+).

    python3 scripts/assets/build_guide_figures.py          # write
    python3 scripts/assets/build_guide_figures.py --check  # verify files are current
"""
from __future__ import annotations

from pathlib import Path
import sys
import xml.etree.ElementTree as ET
from xml.sax.saxutils import escape

sys.path.insert(0, str(Path(__file__).resolve().parent))
from design import (ACCENT, FAINT, INK, LINE, MUTED, OK, ROLES, ROUTES, SURFACE,  # noqa: E402
                    TEXT, WARN, WARN_TINT, WASH, arrow, badge, card, document,
                    fit, footer, header, icon, marker, pill, t, tblock,
                    text_width, wrap)

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "skills" / "hci-academic-writing" / "references" / "figures"
LOCALES = ("en", "ko")
W = 1200
M = 40


def rich_lines(lines: list[str], x: float, y: float, size: float, lh: float, base: str, hi: str,
               weight: int = 400, hi_weight: int = 680) -> str:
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


# ========================================================= 1. Section Matrix ==

MATRIX_STRINGS = {
    "en": {
        "eyebrow": "CONTRIBUTION × SECTION MAP",
        "title": "How Sections Shift Across Eight HCI Contributions",
        "subtitle": ("The same venue publishes different section spines. See what each zone must deliver "
                     "(and where sections merge, move or drop) depending on the knowledge claim."),
        "route_hdr": "Contribution route",
        "cols": [
            ("opening", "Opening & Intro"),
            ("literature", "Related Work"),
            ("artifact", "Core Development"),
            ("findings", "Evidence / Eval"),
            ("discussion", "Discussion & Limits"),
        ],
        "rule_label": "Core rule",
        "rule": ("Order sections by what readers must grasp [before] the next claim makes sense, not IMRaD habit. "
                 "Run the [Swap Test]: if swapping two adjacent sections breaks nothing, merge or reorder them."),
        "footer": ("Distilled from references/architectures.md and references/sections.md (S01–S20). "
                   "Dashed badges flag common structural departures; adapt to your paper's actual evidence."),
        "rows": [
            ("artifact", "Artifact / System", "S01 · S03", [
                ("Concrete limit + capability preview", None),
                ("Compare on capability axes", "late RW OK"),
                ("Walkthrough, rationale & implementation", None),
                ("Eval per claimed property, not default usability", None),
                ("Trade-offs, scope & untested prospects", None),
            ]),
            ("empirical-quantitative", "Quantitative", "S04 · S15", [
                ("Unresolved contrast or mechanism", None),
                ("Competing accounts & operational defs", None),
                ("Design, conditions, measures & RQs/H", None),
                ("Estimates, uncertainty, nulls & costs", None),
                ("Bounded answer + competing explanations", None),
            ]),
            ("empirical-qualitative", "Qualitative", "S05 · S11 · S16", [
                ("Interpretive need & site access", None),
                ("Context, lenses & scholarly dialogue", None),
                ("Setting, access, stance & analysis", None),
                ("Situated accounts, variation & countercases", None),
                ("Explanatory gain & transfer bounds", "features optional"),
            ]),
            ("design", "Design / RtD", "S02 · S13 · S14", [
                ("Design concern & framing gap", None),
                ("Traditions & reinterpretation", "often distributed"),
                ("Making process & annotated artifacts", "merged / interleaved"),
                ("Encounters, reflections & visual cases", "no lab study needed"),
                ("Cross-case qualities & open ambiguity", None),
            ]),
            ("conceptual", "Conceptual / Critical", "S08 · S12 · S19", [
                ("Conceptual tension or convention critique", None),
                ("Lineage & strongest opposing view", "often distributed"),
                ("Stepwise argument & derived distinctions", None),
                ("Worked cases, history & counterexamples", "no Methods section"),
                ("Objections, concessions & bounded stance", None),
            ]),
            ("method", "Method / Instrument", "S07 · S20", [
                ("Practice bottleneck & output type", None),
                ("Like-for-like prior methods", None),
                ("Derivation, assumptions & worked steps", None),
                ("Claim-matched validation (≠ generic study)", None),
                ("When to apply & when not to apply", None),
            ]),
            ("resource", "Dataset / Resource", "S10", [
                ("Research bottleneck (not just scale)", None),
                ("Source, unit & schema comparison", None),
                ("Collection, exclusions & representation", None),
                ("Quality checks, skew & example tasks", None),
                ("Access, license, versions & reuse limits", None),
            ]),
            ("review", "Review / Synthesis", "S06 · S17 · S18", [
                ("Review question & synthesis form", None),
                ("Prior reviews & analytical lens", "apart from corpus"),
                ("Search, screening & extraction rules", None),
                ("Thematic map, counts & synthesis", None),
                ("Synthesis model or agenda (corpus ≠ HCI)", None),
            ]),
        ],
    },
    "ko": {
        "eyebrow": "기여 유형 × 섹션 구성 지도",
        "title": "기여 유형마다 섹션 구성과 역할이 어떻게 달라지나",
        "subtitle": ("같은 학회라도 핵심 기여에 따라 논증 골격이 달라집니다. 여덟 가지 기여 유형별로 각 구간이 맡는 역할과 "
                     "섹션이 합쳐지거나 이동·생략되는 지점을 한눈에 비교합니다."),
        "route_hdr": "기여 유형",
        "cols": [
            ("opening", "도입 · 서론"),
            ("literature", "관련 연구"),
            ("artifact", "핵심 전개"),
            ("findings", "근거 · 평가"),
            ("discussion", "논의 · 한계"),
        ],
        "rule_label": "핵심 원칙",
        "rule": ("관성적인 IMRaD 순서가 아니라, 다음 주장을 이해하기 위해 독자가 [먼저 알아야 할 순서]로 배치하세요. "
                 "인접한 두 섹션을 바꿔도 논리가 안 무너지면 [맞바꾸기 시험]으로 통합이나 재배치를 검토하세요."),
        "footer": ("references/architectures.ko.md와 sections.ko.md(S01–S20)를 종합한 참고 도식입니다. "
                   "점선 배지는 흔한 구조 변형을 뜻하며, 실제 연구 근거에 맞게 조정하세요."),
        "rows": [
            ("artifact", "아티팩트 · 시스템", "S01 · S03", [
                ("구체적 한계와 핵심 기능 미리보기", None),
                ("핵심 기능 축 중심 비교", "후반부 배치 가능"),
                ("사용 흐름, 설계 근거, 구현 원리", None),
                ("주장한 속성별 평가 (사용성 고정 아님)", None),
                ("트레이드오프, 작동 범위, 향후 전망", None),
            ]),
            ("empirical-quantitative", "정량 실증 연구", "S04 · S15", [
                ("풀어야 할 비교·메커니즘 공백", None),
                ("경쟁 가설과 조작적 정의 정리", None),
                ("실험 설계, 조건, 지표, 가설·질문", None),
                ("추정치, 불확실성, 비유의 결과, 비용", None),
                ("근거 범위 안의 답과 대안 설명 검토", None),
            ]),
            ("empirical-qualitative", "정성 · 해석 연구", "S05 · S11 · S16", [
                ("해석이 필요한 문제와 현장 접근성", None),
                ("배경 맥락, 이론 렌즈, 선행 논의", None),
                ("현장 조건, 위치성, 질적 분석 절차", None),
                ("현장 근거, 사례 변이, 반례 포함", None),
                ("새로 열린 이해와 전이 한계", "기능 제안 선택"),
            ]),
            ("design", "디자인 · RtD", "S02 · S13 · S14", [
                ("디자인 문제의식과 관점의 공백", None),
                ("선행 디자인 전통과 재해석", "사례 곳곳 분산 가능"),
                ("제작 과정과 주석 달린 아티팩트", "결과와 교차 전개"),
                ("현장 경험, 성찰, 시각 사례 분석", "실험실 평가 불필요"),
                ("사례 간 특질과 탐구적 모호함 유지", None),
            ]),
            ("conceptual", "개념 · 비판 논증", "S08 · S12 · S19", [
                ("개념적 긴장 또는 학계 관행 비판", None),
                ("이론 계보와 가장 강한 반대 입장", "본문 전반 분산 가능"),
                ("단계적 논증과 분석으로 도출한 구분", None),
                ("적용 사례, 역사 기록, 반례 검증", "방법 섹션 생략 가능"),
                ("예상 반론, 수용 한계, 적용 범위", None),
            ]),
            ("method", "방법론 · 측정", "S07 · S20", [
                ("기존 관행의 병목과 산출물 유형", None),
                ("같은 목표를 가진 기존 방법 비교", None),
                ("도출 근거, 전제 조건, 적용 예시", None),
                ("주장에 맞춘 검증 (관성적 사용성 지양)", None),
                ("적합한 사용 조건과 쓰면 안 되는 경우", None),
            ]),
            ("resource", "데이터셋 · 자원", "S10", [
                ("단순 규모가 아닌 실제 연구 병목", None),
                ("출처, 단위, 스키마 중심 비교", None),
                ("수집·제외 기준, 주석 출처, 스키마", None),
                ("품질 점검, 편향 분포, 활용 과업", None),
                ("라이선스, 버전, 재사용 한계 명시", None),
            ]),
            ("review", "문헌 리뷰 · 종합", "S06 · S17 · S18", [
                ("리뷰 질문과 선택한 종합 형식", None),
                ("선행 리뷰 차별점과 분석 관점", "분석 코퍼스와 분리"),
                ("검색식, 선별 기준, 추출·코딩 절차", None),
                ("주제별 분류, 분포와 의미 해석", None),
                ("종합 모델·연구 의제 (코퍼스 ≠ 전체)", None),
            ]),
        ],
    },
}


def build_section_matrix(lang: str) -> str:
    s = MATRIX_STRINGS[lang]
    head, y = header(M, M, W - 2 * M, s["eyebrow"], s["title"], s["subtitle"], ACCENT, title_size=26)
    body = [head]
    y += 24

    inner_w = W - 2 * M
    route_w = 176
    col_gap = 10
    col_w = (inner_w - route_w - col_gap * 5) / 5

    # Column header strip
    hdr_h = 38
    body.append(card(M, y, inner_w, hdr_h, fill=SURFACE, stroke=LINE, r=11, shadow="shs"))
    body.append(t(M + 16, y + 23.5, s["route_hdr"], 12, MUTED, 720))
    for j, (rkey, clabel) in enumerate(s["cols"]):
        cx = M + route_w + col_gap + j * (col_w + col_gap)
        rc = ROLES[rkey]["c"]
        rt = ROLES[rkey]["tint"]
        sp, _ = pill(cx + 4, y + 8, clabel, rc, rt, size=11.5, weight=720, pad=10, h=22)
        body.append(sp)
    y += hdr_h + 10

    # Rows
    for rkey, rname, maps_txt, cells in s["rows"]:
        rc = ROUTES[rkey]["c"]
        rt = ROUTES[rkey]["tint"]
        wrapped_cells = []
        max_h = 54
        for txt, badge_txt in cells:
            lines = wrap(txt, col_w - 20, 11.8)
            ch = len(lines) * 16.5 + 16 + (20 if badge_txt else 0)
            max_h = max(max_h, ch)
            wrapped_cells.append((lines, badge_txt))
        rh = max_h

        body.append(card(M, y, inner_w, rh, fill=SURFACE, stroke=LINE, r=12, shadow="shs"))
        # Left route pill block
        body.append(f'<rect x="{M:.1f}" y="{y:.1f}" width="{route_w:.1f}" height="{rh:.1f}" rx="12" fill="{rt}" fill-opacity="0.72"/>')
        body.append(f'<rect x="{M + route_w - 12:.1f}" y="{y:.1f}" width="12" height="{rh:.1f}" fill="{rt}" fill-opacity="0.72"/>')
        body.append(f'<rect x="{M:.1f}" y="{y + 10:.1f}" width="4" height="{rh - 20:.1f}" rx="2" fill="{rc}"/>')
        rn_size = fit(rname, route_w - 28, 13.5)
        body.append(t(M + 16, y + rh / 2 - 2, rname, rn_size, INK, 730))
        body.append(t(M + 16, y + rh / 2 + 15, maps_txt, 10.5, rc, 650))

        # 5 section cells
        for j, (lines, badge_txt) in enumerate(wrapped_cells):
            cx = M + route_w + col_gap + j * (col_w + col_gap)
            if j > 0:
                body.append(f'<line x1="{cx - col_gap / 2:.1f}" y1="{y + 10:.1f}" x2="{cx - col_gap / 2:.1f}" y2="{y + rh - 10:.1f}" stroke="{LINE}" stroke-dasharray="2 3"/>')
            role_k = s["cols"][j][0]
            col_c = ROLES[role_k]["c"]
            col_t = ROLES[role_k]["tint"]
            content_h = len(lines) * 16.5 + (20 if badge_txt else 0)
            ty = y + (rh - content_h) / 2 + 12.5
            svg_t, _ = tblock(cx + 8, ty, lines, 11.8, 16.5, fill=TEXT, weight=500)
            body.append(svg_t)
            if badge_txt:
                by = ty + len(lines) * 16.5 - 2
                bw = min(col_w - 16, text_width(badge_txt, 9.8) + 14)
                body.append(f'<rect x="{cx + 8:.1f}" y="{by:.1f}" width="{bw:.1f}" height="17" rx="8.5" '
                            f'fill="{col_t}" stroke="{col_c}" stroke-opacity="0.45" stroke-dasharray="3 2"/>')
                body.append(t(cx + 15, by + 11.8, badge_txt, 9.8, ROLES[role_k]["ink"], 680))
        y += rh + 8

    # Bottom dark rule banner
    y += 10
    rl = wrap(s["rule"], inner_w - 185, 13.5)
    bh = len(rl) * 20.5 + 26
    body.append(card(M, y, inner_w, bh, fill=INK, stroke=INK, r=14))
    body.append(icon("spark", M + 20, y + bh / 2 - 8, "#fbbf24", 16))
    body.append(t(M + 46, y + bh / 2 + 4.5, s["rule_label"], 13, "#fbbf24", 720))
    body.append(rich_lines(rl, M + 158, y + bh / 2 - (len(rl) - 1) * 10.25 + 5, 13.5, 20.5, "#e2e8f0", "#fde68a"))
    y += bh + 18

    fsvg, fh = footer(M, y + 6, inner_w, s["footer"])
    body.append(fsvg)
    H = y + fh + M - 10
    return document(W, H, s["title"], s["subtitle"], "".join(body), lang=lang, glow=("#4f46e5", "#0d9488"))


# ===================================================== 2. Section Essentials ==

ESSENTIALS_STRINGS = {
    "en": {
        "eyebrow": "SECTION-BY-SECTION ESSENTIALS",
        "title": "What Belongs in Each Section—and What to Leave Out",
        "subtitle": ("Each section answers a distinct reader question. Check the core ingredients before expanding prose, "
                     "and watch for the habit that most often weakens each part."),
        "must": "MUST DELIVER",
        "avoid": "AVOID",
        "rule_label": "Key check",
        "rule": ("Sections are [argumentative jobs], not a mandatory table of contents. Merge or omit sections when the "
                 "contribution calls for it, and always reconcile Abstract and Introduction [after] evidence is fixed."),
        "footer": ("Distilled from references/sections.md and references/architectures.md. "
                   "See section-matrix-en.svg for how these six jobs shift across contributions."),
        "cards": [
            ("01", "opening", "Abstract", "Compressed contribution contract",
             "What did you study, find or build, and how far does it reach?",
             ["Problem/tension and specific scope",
              "Approach and decisive result or argument",
              "Key boundary, cost or null beside the headline"],
             "Positive headlines repaired only in Limitations; unverified numbers."),
            ("02", "artifact", "Introduction", "Reasons that earn the research",
             "Why does this gap matter, and what will readers gain?",
             ["Concrete stakes; gap stated before paper's response",
              "Preview tuned to route (method/findings vs. system)",
              "Closing contributions: what readers learn, not tasks done"],
             "Cosmic preambles; listing activities (“we interviewed, built, evaluated”)."),
            ("03", "literature", "Related Work", "Warrant for this exact paper",
             "What do prior strands establish, and where do they diverge?",
             ["Clustered by intellectual job, tension or axis",
              "Fair credit to the nearest predecessor",
              "Explicit inheritance vs. difference for this study"],
             "Author-by-author lists; “no prior work” gaps; repeating “little work…” endings."),
            ("04", "method", "Method / System / Process", "Inspectable knowledge production",
             "How was the evidence, system or design insight produced?",
             ["Actual recruitment, design origins or apparatus choices",
              "Operational definitions, units and analysis steps",
              "Manual steps, assumptions and researcher stance where relevant"],
             "Invented defaults (“semi-structured”); hiding formative origins or manual steps."),
            ("05", "findings", "Findings / Evaluation", "Evidence before interpretation",
             "What did the study or evaluation actually establish?",
             ["Organized by question or claimed property",
              "Attribution, estimates and uncertainty kept intact",
              "Variation, countercases, nulls and failure modes included"],
             "Software-output order; dropping negative cases; quotes left uninterpreted."),
            ("06", "discussion", "Discussion & Limitations", "Explanatory gain and boundaries",
             "What changes for readers now, and where does it stop?",
             ["New analytical synthesis, not repeated theme headings",
              "Connection to prior accounts and competing readings",
              "Consequential limits placed beside the claims they bound"],
             "Forced product-feature lists; generic “small sample” lines; untested promises."),
        ],
    },
    "ko": {
        "eyebrow": "섹션별 핵심 구성 요소",
        "title": "섹션마다 꼭 들어가야 할 것과 피해야 할 것",
        "subtitle": ("각 섹션은 독자의 서로 다른 질문에 답합니다. 문장을 늘리기 전에 꼭 담아야 할 핵심 요소와 "
                     "가장 자주 논증을 약화시키는 습관을 함께 점검하세요."),
        "must": "꼭 넣을 내용",
        "avoid": "피해야 할 습관",
        "rule_label": "핵심 점검",
        "rule": ("섹션은 고정 목차가 아니라 [논증에서 맡은 역할]입니다. 기여에 따라 합치거나 생략할 수 있으며, "
                 "초록과 서론은 근거와 결과가 확정된 [뒤]에 다시 맞추세요."),
        "footer": ("references/sections.ko.md와 architectures.ko.md의 핵심을 정리한 그림입니다. "
                   "기여별 섹션 변화는 section-matrix-ko.svg를 함께 보세요."),
        "cards": [
            ("01", "opening", "초록 (Abstract)", "압축된 기여 계약",
             "무엇을 연구·구현했고, 핵심 결과와 한계 범위는 어디까지인가?",
             ["구체적 문제·긴장과 연구 대상 범위",
              "접근 방법과 결정적 결과 또는 핵심 논증",
              "긍정적 헤드라인 옆에 핵심 비용·경계 포함"],
             "한계 문단에서야 수습해야 하는 과장 요약, 확인되지 않은 수치 나열."),
            ("02", "artifact", "서론 (Introduction)", "연구의 필요성을 설득하는 구간",
             "왜 이 공백이 중요하며, 독자는 무엇을 새로 얻는가?",
             ["구체적 맥락과 공백(논문의 대응보다 먼저 제시)",
              "기여에 맞는 예고(실증은 방법·결과, 시스템은 기능)",
              "마지막 기여 목록: 한 일이 아니라 독자가 얻는 지식"],
             "거창한 시대 선언, “인터뷰했다·만들었다·평가했다” 식 작업 나열."),
            ("03", "literature", "관련 연구 (Related Work)", "이 논문만의 논거를 세우는 구간",
             "기존 연구들은 무엇을 밝혔고, 어디서 갈라지는가?",
             ["저자 순이 아니라 논증 역할·비교 축별로 묶기",
              "가장 가까운 선행 연구의 공로를 공정하게 인정",
              "계승하는 점과 이 연구의 차이점을 분명히 대비"],
             "논문 요약 나열, “선행 연구가 없다”는 공백, 매 문단 “little work” 반복."),
            ("04", "method", "방법 · 시스템 · 과정", "지식 생산 과정을 투명하게 보이기",
             "근거, 시스템, 디자인 통찰이 어떻게 만들어졌는가?",
             ["실제 표집 논리, 설계 목표 출처, 구현 원리",
              "조작적 정의, 분석 단위, 실제 수행한 분석 절차",
              "수작업 단계, 전제 조건, 필요한 경우 연구자 위치성"],
             "없는 기본값 지어내기(“반구조화”), 수작업 단계 숨기기, 단순 작업 일지."),
            ("05", "findings", "결과 · 평가 (Findings / Eval)", "해석에 앞서 근거를 확립하기",
             "수집한 자료나 평가가 실제로 무엇을 보여 주는가?",
             ["분석 프로그램 출력 순이 아니라 질문·속성별 구성",
              "발화 주체, 추정치, 불확실성을 빠짐없이 유지",
              "사례 변이, 반례, 비유의 결과, 실패 조건도 보고"],
             "반례 생략, 해석 없이 인용문만 던져 두기, 평균 성능처럼 보이는 최선 사례."),
            ("06", "discussion", "논의 · 한계 (Discussion)", "새롭게 열린 이해와 멈추는 지점",
             "이제 무엇이 달라지며, 이 결론은 어디까지 유효한가?",
             ["결과 제목 반복 대신 한 단계 높은 이론·개념 해석",
              "기존 설명·대안 해석과의 체계적 대조",
              "해석을 좌우하는 한계를 해당 주장 바로 옆에 배치"],
             "억지 디자인 기능 목록, 뻔한 “표본이 작다” 문구, 미검증 효과 약속."),
        ],
    },
}


def build_section_essentials(lang: str) -> str:
    s = ESSENTIALS_STRINGS[lang]
    # Remove em-dash in EN title cleanly to practice our own prose-style guide!
    title_txt = "What Belongs in Each Section (and What to Leave Out)" if lang == "en" else s["title"]
    head, y = header(M, M, W - 2 * M, s["eyebrow"], title_txt, s["subtitle"], "#0284c7", title_size=26)
    body = [head]
    y += 24

    inner_w = W - 2 * M
    cols, gap = 3, 18
    tw = (inner_w - gap * (cols - 1)) / cols
    inner = tw - 36

    prepared = []
    for num, rkey, stitle, role_sub, ask, musts, avoid in s["cards"]:
        ql = wrap(ask, inner - 12, 12.5)
        ml = [wrap(m, inner - 16, 12.5) for m in musts]
        al = wrap(avoid, inner - 16, 12)
        qh = len(ql) * 18 + 14
        mh = sum(len(x) * 17.5 + 6 for x in ml)
        ah = len(al) * 17 + 34
        prepared.append((num, rkey, stitle, role_sub, ql, ml, al, qh, mh, ah))

    row_qh = [max(p[7] for p in prepared[:3]), max(p[7] for p in prepared[3:])]
    row_heights = [
        max(88 + row_qh[0] + 30 + p[8] + 14 + p[9] + 14 for p in prepared[:3]),
        max(88 + row_qh[1] + 30 + p[8] + 14 + p[9] + 14 for p in prepared[3:]),
    ]

    row_y = [y, y + row_heights[0] + gap]
    for i, (num, rkey, stitle, role_sub, ql, ml, al, _, _, ah) in enumerate(prepared):
        row_idx = i // cols
        col_idx = i % cols
        x = M + col_idx * (tw + gap)
        yy = row_y[row_idx]
        ch = row_heights[row_idx]
        qh = row_qh[row_idx]
        role = ROLES[rkey]
        rc, rt, rink = role["c"], role["tint"], role["ink"]

        body.append(card(x, yy, tw, ch, fill=SURFACE, stroke=LINE, r=14, shadow="sh"))
        body.append(f'<rect x="{x + 18:.1f}" y="{yy:.1f}" width="{tw - 36:.1f}" height="3.5" rx="1.75" fill="{rc}"/>')
        # Number box + title + role subtitle
        body.append(f'<rect x="{x + 18:.1f}" y="{yy + 18:.1f}" width="32" height="32" rx="9" fill="{rt}"/>')
        body.append(t(x + 34, yy + 39, num, 13, rc, 760, "middle"))
        tsize = fit(stitle, tw - 76, 16.5)
        body.append(t(x + 60, yy + 33, stitle, tsize, INK, 740))
        body.append(t(x + 60, yy + 50, role_sub, fit(role_sub, tw - 76, 11.5), MUTED, 550))

        # Reader question box (aligned height per row, vertically centered text)
        qy = yy + 66
        body.append(f'<rect x="{x + 16:.1f}" y="{qy:.1f}" width="{tw - 32:.1f}" height="{qh:.1f}" rx="9" fill="{rt}" fill-opacity="0.58"/>')
        q_base = qy + qh / 2 - (len(ql) - 1) * 9 + 4.5
        svg_q, _ = tblock(x + 24, q_base, ql, 12.5, 18, fill=rink, italic=(lang == "en"))
        body.append(svg_q)

        # Must deliver bullets
        my = qy + qh + 20
        sp = 0.8 if lang == "en" else 0
        body.append(t(x + 18, my, s["must"], 10, rc, 740, spacing=sp))
        my += 20
        for mlines in ml:
            body.append(f'<circle cx="{x + 22:.1f}" cy="{my - 4:.1f}" r="2.4" fill="{rc}"/>')
            svg_m, hm = tblock(x + 32, my, mlines, 12.5, 17.5, fill=TEXT)
            body.append(svg_m)
            my += hm + 6

        # Bottom avoid strip anchored cleanly to card bottom
        ay = yy + ch - ah - 12
        body.append(f'<rect x="{x + 14:.1f}" y="{ay:.1f}" width="{tw - 28:.1f}" height="{ah:.1f}" rx="10" fill="{WARN_TINT}" stroke="#fecdd3"/>')
        body.append(icon("warn", x + 24, ay + 9, WARN, 13))
        body.append(t(x + 42, ay + 19.5, s["avoid"], 10, WARN, 740, spacing=sp))
        svg_a, _ = tblock(x + 24, ay + 36, al, 12, 17, fill="#9f1239")
        body.append(svg_a)

    y = row_y[1] + row_heights[1] + 22
    rl = wrap(s["rule"], inner_w - 185, 13.5)
    bh = len(rl) * 20.5 + 26
    body.append(card(M, y, inner_w, bh, fill=INK, stroke=INK, r=14))
    body.append(icon("spark", M + 20, y + bh / 2 - 8, "#fbbf24", 16))
    body.append(t(M + 46, y + bh / 2 + 4.5, s["rule_label"], 13, "#fbbf24", 720))
    body.append(rich_lines(rl, M + 158, y + bh / 2 - (len(rl) - 1) * 10.25 + 5, 13.5, 20.5, "#e2e8f0", "#fde68a"))
    y += bh + 18

    fsvg, fh = footer(M, y + 6, inner_w, s["footer"])
    body.append(fsvg)
    H = y + fh + M - 10
    return document(W, H, title_txt, s["subtitle"], "".join(body), lang=lang, glow=("#0284c7", "#db2777"))


# ============================================================ 3. Prose Craft ==

PROSE_STRINGS = {
    "en": {
        "eyebrow": "PLAIN ACADEMIC PROSE · ANTI-AI / CLAUDE STYLE",
        "title": "Write Plain, Direct HCI Prose Instead of AI-Sounding Padding",
        "subtitle": ("Cut inflated LLM vocabulary, Claude's essayistic tics and dense nominalizations "
                     "so multidisciplinary reviewers grasp your argument on a first read."),
        "col1": "Pattern to catch",
        "col2": "AI / Claude or dense default",
        "col3": "Plain academic rewrite",
        "rows": [
            ("Cosmic opening & puffery",
             "“In today's rapidly evolving landscape of X, transparency plays a pivotal role in fostering trust.”",
             "Start with the actual problem: “Moderators wrote removal reasons, yet posters saw them only during appeals.”"),
            ("Claude contrastive binaries",
             "“It is not merely an interface issue; it is a quietly load-bearing shift in governance.”",
             "State what differs directly: “The breakdown stemmed from handoff timing rather than interface layout.”"),
            ("Wind-ups & colon reveals",
             "“It is worth noting that… Crucially… That said… The takeaway: platforms must reimagine…”",
             "Cut the wrapper and state the claim or trade-off: “Speed improved, while reported effort rose.”"),
            ("Trailing -ing & buzzwords",
             "“…thereby underscoring a profound need to leverage nuanced, seamless, holistic solutions.”",
             "Stop after the fact; put warranted implications in a new sentence with plain verbs (show, use, examine)."),
            ("Zombie nouns & disclaimers",
             "50-word abstract noun stacks or apologetic paragraphs reciting every unperformed study.",
             "Put real actors in the subject and actions in the verb; lead with the finding, then state one clean boundary."),
        ],
        "pass_label": "5-step prose pass",
        "steps": [
            ("1", "Cut preambles & wrap-ups"),
            ("2", "Scrub Claude/AI tics"),
            ("3", "Swap buzzwords for exact verbs"),
            ("4", "Unpack heavy noun stacks"),
            ("5", "Lead positive, bound cleanly"),
        ],
        "footer": ("Distilled from references/prose-style.md and references/paragraphs.md. "
                   "Not a mechanical word blacklist: judge every phrase by clarity, specificity and warrant."),
    },
    "ko": {
        "eyebrow": "담백한 학술 문장 · AI·Claude 특유 말투 교정",
        "title": "장황하고 그럴싸한 AI 말투 대신, 담백하고 쉽게 풀어 쓴 학술 문장",
        "subtitle": ("부풀린 LLM 어휘, Claude 특유의 사색적 구문 습관, 답답한 추상명사 나열을 덜어내어 "
                     "타 세부 분야 심사자도 첫 읽기에 논증을 바로 파악하게 합니다."),
        "col1": "점검할 문체 패턴",
        "col2": "피해야 할 AI·Claude / 난해한 말투",
        "col3": "담백하고 명료한 학술 문장",
        "rows": [
            ("거창한 서두와 과장",
             "“In today's rapidly evolving landscape of X, transparency plays a pivotal role in fostering trust.”",
             "실제 문제로 곧장 시작: “운영자는 삭제 사유를 썼지만, 작성자는 이의신청을 열어야만 그 글을 보았다.”"),
            ("Claude식 부정 대구",
             "“It is not merely an interface issue; it is a quietly load-bearing shift in governance.”",
             "차이점을 직접 서술: “문제의 원인은 화면 배치가 아니라 인수인계 시점에 있었다.”"),
            ("빈 앞머리·극적 콜론",
             "“It is worth noting… Crucially… That said… The takeaway: platforms must reimagine…”",
             "포장 문구를 덜어내고 주장과 조건만 서술: “과업 시간은 줄었지만, 보고된 노력은 늘었다.”"),
            ("분사 꼬리·빈 유행어",
             "“…thereby underscoring a profound need to leverage nuanced, seamless, holistic solutions.”",
             "사실이 끝나면 문장을 닫고, 근거 있는 함의는 평이한 동사(show, use, examine)로 새 문장에 분리."),
            ("명사화·방어적 나열",
             "50단어 추상명사 연쇄나 안 한 실험을 줄줄이 사과하는 방어적 단서 문단.",
             "실제 주체를 주어에, 동작을 동사에 두고, 뒷받침되는 발견을 먼저 쓴 뒤 핵심 경계 하나만 깔끔히 배치."),
        ],
        "pass_label": "제출 전 5단계 문체 점검",
        "steps": [
            ("1", "거창한 서두·요약 제거"),
            ("2", "Claude·AI 구문 습관 정리"),
            ("3", "유행어를 정확한 동사로"),
            ("4", "무거운 명사 덩어리 풀기"),
            ("5", "긍정 결과 우선 + 깔끔한 경계"),
        ],
        "footer": ("references/prose-style.ko.md와 paragraphs.ko.md의 핵심을 정리한 그림입니다. "
                   "기계적 금지어 목록이 아니라, 추론의 명료성과 근거 일치 여부를 기준으로 판단하세요."),
    },
}


def build_prose_craft(lang: str) -> str:
    s = PROSE_STRINGS[lang]
    head, y = header(M, M, W - 2 * M, s["eyebrow"], s["title"], s["subtitle"], "#0d9488", title_size=25.5)
    body = [head]
    defs = marker("arok", OK)
    y += 38

    inner_w = W - 2 * M
    c1 = 236
    gap1 = 16
    gap2 = 44
    c2 = (inner_w - c1 - gap1 - gap2) / 2
    c3 = c2
    x1 = M
    x2 = x1 + c1 + gap1
    x3 = x2 + c2 + gap2

    for x, lab, col, ic in (
        (x1, s["col1"], INK, "search"),
        (x2, s["col2"], WARN, "warn"),
        (x3, s["col3"], OK, "check"),
    ):
        body.append(icon(ic, x + 2, y - 13, col, 15))
        body.append(t(x + 24, y, lab, 13, col, 730))
    y += 14
    body.append(f'<line x1="{M}" y1="{y}" x2="{W - M}" y2="{y}" stroke="{LINE}"/>')
    y += 16

    for i, (pat, bad, good) in enumerate(s["rows"]):
        pl = wrap(pat, c1 - 58, 13.5)
        bl = wrap(bad, c2 - 32, 12.8)
        gl = wrap(good, c3 - 32, 13)
        rh = max(len(pl) * 19.5, len(bl) * 18.5, len(gl) * 19) + 28

        # Column 1: pattern label card
        body.append(card(x1, y, c1, rh, fill=WASH, stroke=LINE, r=13, shadow="shs"))
        body.append(f'<circle cx="{x1 + 22}" cy="{y + rh / 2:.1f}" r="11.5" fill="{INK}"/>')
        body.append(t(x1 + 22, y + rh / 2 + 4.2, str(i + 1), 11.5, "#ffffff", 750, "middle"))
        svg_p, _ = tblock(x1 + 42, y + rh / 2 - (len(pl) - 1) * 9.75 + 4.8, pl, 13.5, 19.5, fill=INK, weight=700)
        body.append(svg_p)

        # Column 2: rose warning card (AI/Claude tell)
        body.append(card(x2, y, c2, rh, fill=WARN_TINT, stroke="#fecdd3", r=13, shadow=""))
        svg_b, _ = tblock(x2 + 16, y + rh / 2 - (len(bl) - 1) * 9.25 + 4.5, bl, 12.8, 18.5, fill="#9f1239")
        body.append(svg_b)

        # Arrow from bad -> good
        body.append(arrow(x2 + c2 + 6, y + rh / 2, x3 - 6, y + rh / 2, OK, 2.0, "arok"))

        # Column 3: crisp white rewrite card with subtle teal/emerald accent bar
        body.append(card(x3, y, c3, rh, fill=SURFACE, stroke="#a7f3d0", r=13, shadow="shs", sw=1.2))
        body.append(f'<rect x="{x3:.1f}" y="{y + 12:.1f}" width="3.5" height="{rh - 24:.1f}" rx="1.75" fill="{OK}"/>')
        svg_g, _ = tblock(x3 + 18, y + rh / 2 - (len(gl) - 1) * 9.5 + 4.8, gl, 13, 19, fill=TEXT, weight=520)
        body.append(svg_g)

        y += rh + 12

    # Dark navy 5-step strip
    y += 8
    bh = 82
    body.append(card(M, y, inner_w, bh, fill=INK, stroke=INK, r=14))
    body.append(icon("spark", M + 20, y + 15, "#fbbf24", 15))
    body.append(t(M + 42, y + 27, s["pass_label"], 12.5, "#fbbf24", 730))
    step_gap = 10
    sw = (inner_w - 40 - step_gap * 4) / 5
    sy = y + 40
    for k, (num, stxt) in enumerate(s["steps"]):
        sx = M + 20 + k * (sw + step_gap)
        body.append(f'<rect x="{sx:.1f}" y="{sy:.1f}" width="{sw:.1f}" height="28" rx="8" fill="#ffffff" fill-opacity="0.08" stroke="#334155"/>')
        body.append(f'<circle cx="{sx + 15:.1f}" cy="{sy + 14:.1f}" r="8.5" fill="#14b8a6"/>')
        body.append(t(sx + 15, sy + 17.5, num, 10, "#ffffff", 750, "middle"))
        st_size = fit(stxt, sw - 34, 11.5)
        body.append(t(sx + 29, sy + 18, stxt, st_size, "#f1f5f9", 600))
    y += bh + 18

    fsvg, fh = footer(M, y + 6, inner_w, s["footer"])
    body.append(fsvg)
    H = y + fh + M - 10
    return document(W, H, s["title"], s["subtitle"], "".join(body), lang=lang, extra_defs=defs, glow=("#0d9488", "#e11d48"))


def outputs() -> dict[str, str]:
    files: dict[str, str] = {}
    for lang in LOCALES:
        files[f"section-matrix-{lang}.svg"] = build_section_matrix(lang)
        files[f"section-essentials-{lang}.svg"] = build_section_essentials(lang)
        files[f"prose-craft-{lang}.svg"] = build_prose_craft(lang)
    for svg in files.values():
        ET.fromstring(svg)
    return files


def main() -> int:
    check = "--check" in sys.argv[1:]
    files = outputs()
    OUT.mkdir(parents=True, exist_ok=True)
    stale = []
    for name, svg in files.items():
        path = OUT / name
        if check:
            if not path.exists() or path.read_text(encoding="utf-8") != svg:
                stale.append(name)
        else:
            path.write_text(svg, encoding="utf-8", newline="\n")
            print(path.relative_to(ROOT))
    if check:
        print(f"{len(files) - len(stale)}/{len(files)} guide figures current")
        for name in stale:
            print("stale:", name)
        return 1 if stale else 0
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
