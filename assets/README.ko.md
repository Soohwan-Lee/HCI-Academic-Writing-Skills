<sub>[English](README.md) · **한국어**</sub>

# 시각 정체성과 피규어

이 저장소의 모든 도식은 Python 표준 라이브러리로 직접 코드로 그린 원본 SVG입니다.
원 논문의 그림을 옮긴 것은 없으며, 템플릿도 아닙니다. 가이드와 분석을 읽기 쉽게 돕는
보조 자료입니다.

## 로고와 표지

`logo.svg`는 코드로 그린 원본 벡터 이미지로, 세 갈래의 근거가 원고 한 장으로 모이는
모습을 표현합니다. 차콜/틸, 따뜻한 종이색, 차분한 주홍색을 씁니다. ACM이나 학회의
마크가 아니며, SVG에 접근성 제목과 설명이 들어 있습니다.

`editorial-cover.png`는 2026-10-30에 OpenAI 내장 이미지 생성 도구(새 이미지 모드,
불투명 배경)로 만든 AI 생성 장식용 표지입니다. 원본 너비에서 육안으로 검수했습니다.
과학적 그림이나 데이터 시각화가 아니며 실제 연구 근거를 묘사하지 않습니다. 제3자
참조 이미지는 사용하지 않았습니다. 생성에 쓴 프롬프트 원문은 다음과 같습니다.

> Create a refined editorial illustration for the README cover of an open-source academic writing toolkit called HCI Academic Writing Skills. Wide landscape composition, sophisticated academic journal visual identity. Off-white archival paper background, charcoal ink, restrained deep teal and muted vermilion accents. A beautifully composed abstract arrangement of manuscript pages: some have fine typographic rule-like lines, others show small branching argument diagrams, a miniature human interaction schematic, annotations and linking threads. The visual metaphor is diverse research evidence becoming a coherent scholarly argument. Precise geometry combined with subtle printed-paper texture, generous whitespace, professional understated design, no futuristic robots, no circuit-brain imagery, no gradients, no glossy 3D. Do not render any readable text, letters, numbers, labels, publisher logos or fake charts. This is a decorative editorial cover, not a scientific data figure. Make the composition work at GitHub README width.

## 공통 디자인 시스템

[`scripts/assets/design.py`](../scripts/assets/design.py)에 모든 피규어가 쓰는 토큰과
기본 요소가 모여 있어, README 도식·기여별 가이드 피규어·분석 피규어가 한 가족처럼
보입니다.

- **캔버스:** 은은한 슬레이트 배경에 옅은 점 격자와 투명도가 낮은 색 번짐 두 개,
  얇은 테두리와 부드러운 그림자를 가진 흰 카드.
- **서체:** Inter / Pretendard / Segoe UI / Apple SD Gothic Neo / 맑은 고딕 /
  Noto Sans KR 순의 대체 글꼴. 모든 피규어에 아이브로 칩, 굵은 제목, 차분한 부제가
  있습니다.
- **기능 역할 색:** 섹션을 역할로 코딩하는 모든 피규어에서 동일합니다. 도입 슬레이트,
  관련 연구 하늘색, 방법 틸, 아티팩트·개념 인디고, 결과 앰버, 논의 핑크(결론은 중립 회색).
- **기여 경로 색:** 9개 기여별 가이드에 하나씩(아티팩트 인디고, 정량 하늘색, 정성 틸,
  디자인 주황, 개념 보라, 방법론 에메랄드, 자원 금색, 리뷰 핑크, 복합 기여 슬레이트).
- **언어:** 피규어 문구는 언어별 문자열 표(`{"en": ..., "ko": ...}`)에 있고 파일명은
  `-en.svg` / `-ko.svg`로 끝납니다. 언어를 추가하려면 빌더마다 표 하나만 더하면 되며,
  레이아웃 코드는 바뀌지 않습니다.

각 SVG에는 언어별 `<title>`과 `<desc>`가 있고, README의 이미지에는 대체 텍스트도
있습니다.

## 피규어 목록

| 피규어 (각각 `-en`, `-ko`) | 보여 주는 것 | 빌드 스크립트 |
|---|---|---|
| `workflow` (+ `-mobile`) | 한 세션의 흐름: 자료 제공 → 에이전트와 스킬이 기여 유형 판단 → `% HCI-TODO`를 남기며 `.tex` 수정 → `latex_audit.py --todos` → 저자 검토 | `build_workflow_diagram.py` |
| `writing-levels` (+ `-mobile`) | 기여를 방법·주제·학회·형식과 분리한 뒤 섹션·하위섹션·문단·문장을 함께 설계 | `build_readme_diagrams.py` |
| `skills/…/references/figures/route-chooser` | 독자에게 무엇이 새로운지에서 출발해 9개 기여별 가이드 중 하나를 고르는 선택도 | `build_route_figures.py` |
| `skills/…/references/figures/<route>-arc` | 가이드별 논증 흐름: 핵심 기여 문장, 독자의 질문과 채울 내용을 담은 4–6단계, 구조 변형 예시, 주의 사항 | `build_route_figures.py` |
| `skills/…/references/figures/<route>-ledger` | 가이드별 주장–근거 대응표: 확보한 근거 → 뒷받침할 수 있는 주장 → 피해야 할 과잉 주장, 핵심 원칙 | `build_route_figures.py` |
| `skills/…/references/figures/section-matrix` | 기여 유형 × 섹션 구성 지도: 8개 HCI 기여 유형별로 도입, 관련 연구, 핵심 전개, 근거·평가, 논의가 어떻게 달라지는지 비교 | `build_guide_figures.py` |
| `skills/…/references/figures/section-essentials` | 섹션별 핵심 구성 요소: 초록부터 논의까지 각 섹션의 독자 질문, 꼭 넣을 내용, 피해야 할 습관 | `build_guide_figures.py` |
| `skills/…/references/figures/prose-craft` | 담백한 학술 문장 대 AI·Claude 기본 말투: 피해야 할 5가지 패턴, 직접적 학술 표현 대안, 5단계 문체 점검 | `build_guide_figures.py` |
| `contribution-flows` | `S01–S20` 각 지도의 논증 경로를 역할 색 4–6단계로 압축해 구조 패밀리별로 묶은 그림(`research/structure-maps/flows.json`; 각 지도의 Mermaid 블록도 생성) | `build_flow_atlas.py` |
| `intro-anatomy` | 분석 노트 75편의 서론 무브 순서: 평균 위치에 따른 전이, 기여 그룹별 빈도와 순열 검정 표시, 코딩된 서론 5편(`research/measurements/intro-moves.json`) | `build_intro_anatomy.py` |
| `corpus-landscape` | 128편의 기여 경로 × 학회 구성, 11개 패밀리의 `S01–S20` 커버리지, 주요 가드레일 모티프 | `build_analysis_visuals.py` |
| `rhetorical-map` | 기여 경로 간 2D 고전 MDS 투영과 8×8 준선형 TF-IDF 코사인 행렬 | `build_analysis_visuals.py` |
| `route-distinctive-terms` | Monroe informative-Dirichlet 로그 오즈 특징어(`DF >= 3`, `route DF >= 2`) | `build_analysis_visuals.py` |
| `section-profiles` | 프로토콜 A–D별로 묶은 12편 본문의 6개 역할 분량 배분(통합하지 않음) | `build_analysis_visuals.py` |
| `paper-structuring-flow` | 4단계 구조화 청사진: 입력, 의존성 관문, 조건부 구조 골격 6유형, 4수준 개요와 검증 | `build_analysis_visuals.py` |
| `robustness-checks` | 레이블 단어 포함/제거 시 리브-원-아웃 경로 복원과 순열 기준선, 경로 크기 효과, 레이블 제거 후 로그 오즈 유지 | `build_analysis_visuals.py` |
| `structure-spines` | `S01–S20`의 최상위 섹션 역할 코딩, 기본 O-L-M-F-D-C 골격과의 거리, 최근접 지도, 패밀리 순열 검정 | `build_analysis_visuals.py` |
| `evidence-usage` | 기여 경로별로 스킬이 인용하는 분석 노트 비율, 가장 많이 인용된 논문, 인용되지 않은 노트 | `build_analysis_visuals.py` |

가이드 피규어는 스킬 번들 안에 있어 설치 후에도 가이드의 링크가 번들 밖으로 나가지
않습니다. 데이터 피규어는 [`nlp-analysis.json`](../research/measurements/nlp-analysis.json)
등 측정 파일을 읽고, 표본·아카이브 범위 고지를 그대로 유지하며, 서로 다른 추출
프로토콜을 합치지 않습니다. 기여별 가이드 피규어는 측정 결과가 아니라 가이드를 편집해
요약한 것입니다(`scripts/assets/route_figures/<route>.json`).

## 다시 만들고 점검하기

```sh
python3 scripts/assets/build_workflow_diagram.py
python3 scripts/assets/build_readme_diagrams.py
python3 scripts/assets/build_route_figures.py      # --check로 최신 여부 확인
python3 scripts/assets/build_guide_figures.py      # --check로 최신 여부 확인
python3 scripts/assets/build_flow_atlas.py         # --check로 최신 여부 확인
python3 scripts/assets/build_intro_anatomy.py      # --check로 최신 여부 확인
python3 scripts/assets/build_analysis_visuals.py   # --check로 최신 여부 확인
python3 scripts/assets/build_interactive_atlas.py  # --check로 최신 여부 확인 (docs/atlas.html)
```

모든 피규어는 2026-12-15에 다시 그렸고, 두 언어 모두 헤드리스 Chrome에서 원래
viewBox 크기의 PNG로 렌더링해 검수했습니다. README 상단 배지는 Shields.io로 만든 스킬,
테스트 수, Python 버전, 라이선스 설명용 라벨이며 CI 상태나 보증을 뜻하지 않습니다.
