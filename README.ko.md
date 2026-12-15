<p align="center">
  <img src="assets/logo.svg" width="60" alt="HCI Academic Writing Skills logo">
</p>

<h1 align="center">HCI Academic Writing Skills</h1>

<p align="center">
  <strong>논증을 세우고, 논문을 구성하고, 문장을 다듬습니다.</strong><br>
  Codex, Claude Code, Antigravity가 HCI 논문을 기여 유형에 맞게 쓰도록 돕는 에이전트 스킬<br>
  근거 없는 주장을 피하도록 명시적으로 안내합니다.
</p>

<p align="center">
  <a href="skills/hci-academic-writing/SKILL.ko.md"><img src="https://img.shields.io/badge/Agent_Skill-HCI_Writing-4f46e5?style=flat-square" alt="Agent skill for HCI writing"></a>
  <a href="#어디까지-검증했나요"><img src="https://img.shields.io/badge/Local_tests-43_passing-0d9488?style=flat-square" alt="설치·LaTeX 점검·구조 비교 로컬 테스트 43개 통과"></a>
  <a href="docs/installation.ko.md"><img src="https://img.shields.io/badge/Python-3.9%2B-64748b?style=flat-square" alt="설치 스크립트는 Python 3.9 이상 필요"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-db2777?style=flat-square" alt="MIT license"></a>
</p>

<p align="center">
  <a href="README.md">English</a> ·
  <a href="#빠른-시작">빠른 시작</a> ·
  <a href="#기여-유형별-가이드">기여별 가이드</a> ·
  <a href="#기여별로-달라지는-섹션-구성과-섹션별-핵심-요소">섹션 구성</a> ·
  <a href="#ai와-claude-말투-없는-담백한-학술-문장">문장 스타일</a> ·
  <a href="#이렇게-요청하세요">요청 예시</a> ·
  <a href="#어디까지-검증했나요">검증</a> ·
  <a href="docs/atlas.html">인터랙티브 아틀라스</a>
</p>

<p align="center">
  <img src="assets/editorial-cover.png" width="760" alt="다양한 연구 근거가 하나의 논증으로 이어지는 원고 일러스트">
</p>

<p align="center"><sub>CHI · CSCW · UIST · DIS · IUI &nbsp;/&nbsp; 시스템 · 실증 · 사회기술 · RtD · 개념 · 리뷰</sub></p>

원고 폴더는 그대로 둡니다. 에이전트가 그 폴더 안에서 Overleaf에 올릴 `.tex` 파일을 직접 수정하고, 스킬은 **HCI 논문이 어떻게 논증하는지**와 **자료에 없는 내용을 어떻게 다룰지**를 알려 줍니다. 연구 노트, 결과, 작업 요청은 저자가 제공하며, 저자는 끝까지 저자입니다.

## 그냥 AI에게 부탁하면 안 되나요?

범용 모델도 매끄러운 글은 잘 쓰지만, 뻔한 구조, 그럴싸한 지어내기, 티 나는 AI·Claude 특유 말투로 흐르기 쉽습니다. 이 스킬은 HCI 논문에서 중요한 네 가지 위험에 대한 지침을 더합니다.

| | 집필 시 주의할 문제 | 스킬이 에이전트에게 요구하는 것 |
|---|---|---|
| **구조** | 모든 논문을 습관적으로 서론 → 방법 → 결과로 구성 | **지식 기여**에 맞춰 구조를 고릅니다. 시스템, 해석적 설명, 디자인 탐구, 개념, 리뷰는 논증 방식이 다릅니다 |
| **근거** | "결과가 제공되지 않음"을 "평가를 수행하지 않음"으로 바꾸거나, 인터뷰를 임의로 "semi-structured"로 서술(두 가지 모두 테스트에서 관찰됨) | **모르는 것은 모르는 채로** 둡니다. 자료가 뒷받침하는 만큼만 쓰고 나머지는 `% HCI-TODO[evidence]: …`로 남깁니다 |
| **주장** | "인터뷰했다, 만들었다, 평가했다"처럼 한 일을 기여로 나열 | **독자가 새로 알게 되는 것**을 쓰고, 해석을 바꾸는 범위 조건만 함께 밝힙니다 |
| **문장** | 장황하고 그럴싸한 AI·Claude 특유 말투(*"not merely X; it is Y"*, *"It is worth noting"*, 분사구문 의미 꼬리, 빈 유행어)나 방어적 단서 나열로 흐름 | **담백하고 쉽게 풀어쓴 학술 문장**([`prose-style.ko.md`](skills/hci-academic-writing/references/prose-style.ko.md))을 씁니다. 구체적 주체와 정확한 동사, 직접적 대조, 깔끔한 범위 한정으로 논증을 또렷하게 전달합니다 |

작은 요청은 작게 처리합니다. 문단 하나를 다듬는 데 논문 전체 계획을 요구하지 않습니다.

<picture>
  <source media="(max-width: 600px)" srcset="assets/workflow-ko-mobile.svg">
  <img src="assets/workflow-ko.svg" width="1000" alt="작업 흐름: 저자가 연구 노트, 초안, 작업 범위를 제공하면 에이전트와 스킬이 기여 유형에 맞는 지침만 불러와 .tex를 수정하고, 모르는 사실은 HCI-TODO 주석으로 남깁니다. latex_audit.py --todos로 남은 항목을 확인하고, 모든 주장은 저자가 직접 검토합니다.">
</picture>

## 빠른 시작

원고 폴더, AI 코딩 에이전트(Codex, Claude Code, Antigravity), 설치 스크립트를 실행할 **Python 3.9 이상**이 필요합니다. 별도 패키지는 필요하지 않습니다.

**1. 스킬 받기**

```sh
git clone https://github.com/Soohwan-Lee/HCI-Academic-Writing-Skills.git
cd HCI-Academic-Writing-Skills
```

**2. 원고 폴더에 설치하기** (`/path/to/paper`를 실제 경로로 바꾸세요)

```sh
# Claude Code
python3 scripts/install_skill.py --host claude-code --scope project --project-root /path/to/paper --apply

# Codex
python3 scripts/install_skill.py --host codex --scope project --project-root /path/to/paper --apply
```

`--apply`를 빼면 아무것도 쓰지 않고 미리보기만 합니다. Antigravity는 `--host antigravity-app`, `antigravity-ide`, `antigravity-cli` 중 하나를 쓰세요. 이미 다른 내용의 설치본이 있으면 덮어쓰지 않습니다.

**3. 원고 폴더를 열고 요청하기**

```sh
cd /path/to/paper
```

그 폴더에서 새 에이전트 세션을 열고 평소 말로 요청하세요.

> CHI 논문의 관련 연구(sections/related-work.tex)가 논문 나열처럼 읽혀요. 우리가 다루는 문제를 중심으로 재구성해 주세요. 각 주장과 인용의 연결은 그대로 유지해 주세요.

프로젝트 설정을 켠 제한된 Claude Code 점검에서는 스킬 이름 없이 영어와 한국어로 HCI 작업을 요청했을 때 스킬이 자동으로 선택됐습니다([자동 발견 확인](tests/behavior/ab-report.ko.md#스킬-발견-점검-2026-11-03)). 확실히 하려면, 그리고 Codex나 Antigravity에서는 "Use hci-academic-writing."으로 시작하고 에이전트가 `SKILL.md`를 읽는지 확인하세요.

<details>
<summary><strong>설치 후 폴더 구조, 업데이트, 기타 옵션</strong></summary>

원고 구조는 그대로이고, 스킬은 숨김 폴더로 추가됩니다.

```text
my-paper/
├── main.tex
├── sections/
├── references.bib
└── .claude/skills/hci-academic-writing/   # Codex·Antigravity는 .agents/skills/
    ├── SKILL.md
    ├── references/
    └── scripts/latex_audit.py
```

- 지침과 점검 도구는 로컬에 설치되며 전체 연구 코퍼스는 필요하지 않습니다. 에이전트의 네트워크 필요 여부는 호스트와 모델에 따라 다릅니다. ACM 템플릿과 TeX 도구는 포함하지 않습니다.
- **업데이트:** 기존 설치본을 에이전트가 스킬을 찾는 폴더 밖으로 옮긴 뒤 다시 설치하세요. 이름만 바꾼 백업을 스킬 폴더 안에 남기지 마세요.
- 개인(global) 설치, 호스트별 정확한 경로, 검증 범위는 [설치·호환성 문서](docs/installation.ko.md)를 참고하세요.

</details>

## 이렇게 요청하세요

루트 파일, 수정해도 되는 범위, 가지고 있는 근거, 분량 제한을 알려 주세요. 형식이 중요하면 학회와 트랙도 함께 알려 주세요.

<details>
<summary><strong>뻔한 목차를 넘어 논문 구조 설계하기</strong></summary>

> main.tex와 연구 노트를 읽고 이 논문의 핵심 기여를 파악한 뒤 그에 맞는 개요를 제안해 주세요. 섹션마다 역할과 하위섹션 순서를 정하고, 핵심 섹션은 문단별로 주장, 뒷받침 자료, 다음 문단으로의 연결을 계획해 주세요.

</details>

<details>
<summary><strong>인터뷰 결과를 해석적 discussion으로 발전시키기</strong></summary>

> 제공한 인터뷰 결과를 바탕으로 sections/discussion.tex를 작성해 주세요. 우리가 관찰한 관계가 앞에서 소개한 개념을 어떻게 확장하거나 복잡하게 만드는지 설명하고, 참여자의 말, 우리의 해석, 제안하는 시사점을 구분해 주세요. 모든 발견을 시스템 요구사항으로 바꾸지는 마세요.

</details>

<details>
<summary><strong>과장 없이 시스템 평가 서술하기</strong></summary>

> 노트를 바탕으로 sections/evaluation.tex의 평가 도입부를 써 주세요. 통제 실험과 자유 탐색 세션은 구분하고, 각 지표는 실제 이름으로 보고하고, 노트에 없는 세부사항은 HCI-TODO로 남겨 주세요.

</details>

<details>
<summary><strong>Research-through-Design 논증 구성하기</strong></summary>

> 디자인 일지와 주석을 단 결과물 이미지를 읽고, 만들고 성찰하면서 배운 것을 중심으로 RtD 논증을 구성해 주세요. 재료와의 만남이 디자인 이해로 이어지도록 하위섹션과 문단 역할을 제안하고, 해결되지 않은 긴장도 포함해 주세요.

</details>

<details>
<summary><strong>AI 티 나는 문장이나 난해한 초안을 담백한 학술 영어로 다듬기</strong></summary>

> sections/discussion.tex를 담백하고 읽기 쉬운 HCI 학술 영어로 고쳐 주세요. 과장된 AI·Claude 특유 표현(이분법적 부정 대구, 빈 중요성 앞머리, 분사구문 의미 꼬리, 빈 유행어)을 덜어내고 겹친 추상명사를 풀어 쓰되, 모든 주장과 인용 키, 범위 경계는 그대로 유지해 주세요.

</details>

<details>
<summary><strong>분량 제한에 맞춰 압축하기</strong></summary>

> sections/results.tex의 결과 문단을 150단어 이내로 줄여 주세요. 추정치, 불확실성, 유의하지 않은 결과, 분석 단위는 유지하고, 단어를 어떻게 셌는지 알려 주세요.

</details>

<details>
<summary><strong>한국어 노트로 영어 원고 쓰기, 리뷰에 답하기</strong></summary>

> 연구 노트(notes/interview-ko.md)를 바탕으로 sections/findings.tex의 첫 번째 결과 문단을 영어로 써 주세요. 용어는 용어집을 따르고, 노트에 없는 내용은 HCI-TODO로 남겨 주세요.

> reviews.txt의 각 코멘트를 답변, 뒷받침 근거, 원고 수정 사항과 연결해 주세요. 글쓰기로 정직하게 해결할 수 있는 수정은 직접 하고, 새 분석이 필요한 요청은 따로 정리해 주세요.

</details>

요청 예시일 뿐 성능을 측정한 결과는 아닙니다. 에이전트는 인용 키, 레이블, 매크로, 요청 범위 밖의 내용을 그대로 유지해야 합니다.

### 제출 전: 남은 항목 확인하기

스킬은 에이전트가 저자에게 확인할 사항을 `% HCI-TODO[category]: …` 주석으로 남기도록 지시합니다. 함께 설치되는 읽기 전용 점검 도구가 리터럴 `\input`/`\include` 경로로 찾을 수 있는 TeX 파일에서 이를 모아 보여 줍니다. 원고 폴더에서 실행하고, Codex·Antigravity는 `.claude`를 `.agents`로, `main.tex`는 실제 루트 파일명으로 바꾸세요.

```sh
python3 .claude/skills/hci-academic-writing/scripts/latex_audit.py main.tex --todos
```

예시 출력:

```text
sections/intro.tex:42 [hci_todo] [literature] support the claim that little prior work studies group dissent
sections/evaluation.tex:17 [hci_todo] [evidence] state whether cross-day recognition was assessed
2 unresolved marker(s) in 6 TeX files (evidence: 1, literature: 1)
```

`--todos` 없이 실행하면 include, 레이블, 참조, 인용 키도 함께 점검합니다. 파일을 수정하거나 컴파일하지는 않습니다.

## 기여에 따라 논문의 구조가 달라집니다

인터뷰 연구는 시스템 설계의 근거가 될 수도, 사회기술적 해석을 뒷받침할 수도, 새로운 개념을 발전시킬 수도 있습니다. 같은 방법을 쓰거나 같은 학회에 제출하더라도, 기여가 다르면 필요한 논증 방식도 달라집니다. 스킬은 **기여, 방법, 주제, 학회, 원고 형식**을 구분한 뒤 네 단계를 함께 계획합니다.

<picture>
  <source media="(max-width: 600px)" srcset="assets/writing-levels-ko-mobile.svg">
  <img src="assets/writing-levels-ko.svg" width="1000" alt="기여를 방법·주제·학회·형식과 구분한 뒤 섹션의 역할, 하위섹션의 질문, 문단의 주장과 근거, 문장 간 연결을 함께 계획합니다.">
</picture>

### 기여 유형별 가이드

기여 유형마다 독립된 상세 집필 가이드가 [`skills/hci-academic-writing/references/routes/`](skills/hci-academic-writing/references/routes/)에 정리되어 있습니다. 9개 가이드를 논증 흐름·구조 골격·분석 노트와 함께 한 화면에서 보려면 오프라인 [인터랙티브 아틀라스 (`docs/atlas.html`)](docs/atlas.html)를 열면 됩니다.

<p align="center">
  <a href="skills/hci-academic-writing/references/contribution-catalogue.ko.md"><img src="skills/hci-academic-writing/references/figures/route-chooser-ko.svg" width="1000" alt="기여 경로 선택도: 독자에게 무엇이 새로 가능해지고, 알려지고, 쓸 수 있게 되는지 묻고, 아티팩트·정량·정성·디자인·개념·방법론·자원·리뷰·복합 기여 중 하나의 가이드를 엽니다. 각 타일에는 대표 논증 흐름과 예시 구조 지도가 있습니다."></a>
</p>

모든 가이드는 **논증 흐름**(독자가 거쳐 가는 섹션과 각 섹션이 답해야 할 질문)으로 시작하고, **주장–근거 대응표**(근거 종류마다 뒷받침할 수 있는 주장과 피해야 할 과잉 주장)를 담고 있습니다. 예를 들어 아티팩트 가이드는 다음과 같습니다.

<p align="center">
  <a href="skills/hci-academic-writing/references/routes/artifact.ko.md"><img src="skills/hci-academic-writing/references/figures/artifact-arc-ko.svg" width="49%" alt="아티팩트 논증 흐름: 해결할 핵심 한계, 기능 기준 비교, 개념과 사용 흐름, 메커니즘과 구현, 주장한 속성별 평가, 트레이드오프와 범위."></a>
  <a href="skills/hci-academic-writing/references/routes/artifact.ko.md"><img src="skills/hci-academic-writing/references/figures/artifact-ledger-ko.svg" width="49%" alt="아티팩트 주장–근거 대응표: 구현은 실현 가능성, 벤치마크는 기술 성능, 사용자 비교는 과업 결과, 현장 배포는 맥락 속 사용, 시연은 표현 범위를 뒷받침하며, 각각 흔한 과잉 주장이 있습니다."></a>
</p>

| 기여 유형 및 개별 가이드 | 가능한 논증 전개 | 대표 구조 지도 |
|---|---|---|
| [**아티팩트 · 시스템 · 기법**](skills/hci-academic-writing/references/routes/artifact.ko.md) | 기능 계약 → 설계 근거 → 구현·메커니즘 → 기능별 평가 | [`S01`](research/structure-maps/S01-wheeler.ko.md), [`S03`](research/structure-maps/S03-chart4blind.ko.md) |
| [**정량 실증 연구**](skills/hci-academic-writing/references/routes/empirical-quantitative.ko.md) | 추론 계약 → 실험 설계·측정 → 추정치·귀무 결과 → 근거 범위 내 논의 | [`S04`](research/structure-maps/S04-group-experiment.ko.md), [`S15`](research/structure-maps/S15-understanding-touch.ko.md) |
| [**정성 · 해석적 실증 연구**](skills/hci-academic-writing/references/routes/empirical-qualitative.ko.md) | 맥락 속 경험 → 관계와 긴장 → 개념적 해석 → 범위 한정 시사점 | [`S05`](research/structure-maps/S05-porous-design.ko.md), [`S11`](research/structure-maps/S11-genealogy.ko.md), [`S16`](research/structure-maps/S16-dataset-politics.ko.md) |
| [**디자인 · Research through Design**](skills/hci-academic-writing/references/routes/design.ko.md) | 실천 맥락 → 성찰의 관점 → 재료·시각 사례 → 사례 간 디자인 지식 | [`S02`](research/structure-maps/S02-design-bookkeeping.ko.md), [`S09`](research/structure-maps/S09-turkopticon.ko.md), [`S13`](research/structure-maps/S13-mechanical-sympathy.ko.md), [`S14`](research/structure-maps/S14-morse-things.ko.md) |
| [**개념 · 이론 · 비판적 논증**](skills/hci-academic-writing/references/routes/conceptual.ko.md) | 이론 계보 → 예시 디자인·시기별 사례 → 단계별 논증 → 범위와 한계 | [`S08`](research/structure-maps/S08-nondesign.ko.md), [`S12`](research/structure-maps/S12-social-transparency.ko.md), [`S19`](research/structure-maps/S19-interaction.ko.md) |
| [**방법론 · 측정 · 평가 프레임워크**](skills/hci-academic-writing/references/routes/method.ko.md) | 기존 방식의 한계 → 방법론적 진전 → 도출과 가정 → 주장에 맞는 타당성 | [`S07`](research/structure-maps/S07-criteria-audit.ko.md), [`S20`](research/structure-maps/S20-toolkit-evaluation.ko.md) |
| [**데이터셋 · 연구 자원**](skills/hci-academic-writing/references/routes/resource.ko.md) | 자원 계약 → 구축과 출처 정보(provenance) → 특성 분석 → 과제 효용과 재사용 조건 | [`S10`](research/structure-maps/S10-uicrit.ko.md) |
| [**문헌 리뷰 · 연구 종합**](skills/hci-academic-writing/references/routes/review.ko.md) | 리뷰 질문·형식 → 선정 절차 근거 → 주제별 종합 → 개념적 연구 의제 | [`S06`](research/structure-maps/S06-digital-legacy.ko.md), [`S17`](research/structure-maps/S17-queer-review.ko.md), [`S18`](research/structure-maps/S18-fitts-review.ko.md) |
| [**복합 기여 (Hybrid)**](skills/hci-academic-writing/references/routes/hybrids.ko.md) | 결합 기여 계약 → 단계 간 의존성 → 통합 전개 구조 → 주장별 분리 검증 | [`S03`](research/structure-maps/S03-chart4blind.ko.md), [`S06`](research/structure-maps/S06-digital-legacy.ko.md), [`S10`](research/structure-maps/S10-uicrit.ko.md), [`S12`](research/structure-maps/S12-social-transparency.ko.md) |

학회별 필수 템플릿이 아니라 선택지입니다. 각 구조가 언제 유용한지(집필 전 선택적 Mermaid·화살표 의존성 도식 포함)는 [빠른 구조 선택표 (`architectures.md`)](skills/hci-academic-writing/references/architectures.ko.md)에서, 참여적 변화·비판·재현 연구·경계 사례는 [기여 카탈로그 (`contribution-catalogue.md`)](skills/hci-academic-writing/references/contribution-catalogue.ko.md)에서 확인할 수 있습니다.

### 기여별로 달라지는 섹션 구성과 섹션별 핵심 요소

같은 학회라도 핵심 기여에 따라 섹션 구성이 크게 달라집니다. 개념 논문은 독립 방법 섹션을 생략할 수 있고, 디자인·RtD 논문은 제작과 현장 경험을 교차 전개하며, 시스템 논문은 관련 연구를 뒤로 미루기도 합니다([원고 아키텍처 가이드](skills/hci-academic-writing/references/architectures.ko.md)).

<p align="center">
  <a href="skills/hci-academic-writing/references/architectures.ko.md"><img src="skills/hci-academic-writing/references/figures/section-matrix-ko.svg" width="1000" alt="기여 유형별 섹션 구성 지도: 8개 HCI 기여 유형에 따라 도입, 관련 연구, 핵심 전개, 근거·평가, 논의가 어떻게 달라지고 합쳐지거나 생략되는지 비교한 그림."></a>
</p>

각 섹션 본문을 쓰기 전에는 독자가 품는 질문, 꼭 담아야 할 핵심 요소, 그리고 가장 자주 논증을 약화시키는 습관을 함께 점검하세요([섹션별 논증 가이드](skills/hci-academic-writing/references/sections.ko.md)).

<p align="center">
  <a href="skills/hci-academic-writing/references/sections.ko.md"><img src="skills/hci-academic-writing/references/figures/section-essentials-ko.svg" width="1000" alt="섹션별 핵심 구성 요소: 초록, 서론, 관련 연구, 방법·시스템·과정, 결과·평가, 논의·한계마다 독자의 질문, 꼭 넣을 내용, 피해야 할 습관을 정리한 그림."></a>
</p>

구조 지도 20편 전체를 구조 패밀리별로 묶어 보면, 같은 기여 유형 안에서도 논증 경로가 어떻게 다른지 보입니다([구조 지도](research/structure-maps/README.ko.md). 각 지도 첫머리에도 흐름 도식이 있습니다).

<p align="center">
  <a href="research/structure-maps/README.ko.md"><img src="assets/contribution-flows-ko.svg" width="1000" alt="기여 유형별 논증 흐름 아틀라스: 구조 지도 20편 각각의 논증 경로를 기능 역할 색으로 구분한 4–6단계로 압축하고, 아티팩트·실증부터 디자인·개념·비판·방법·자원·리뷰 논문까지 구조 패밀리별로 묶은 그림."></a>
</p>

도입부에는 작은 공통 문법이 있지만 템플릿은 없습니다. 도입부 75편을 코딩해 보니, 공백과 이 논문의 응답이 둘 다 나오는 경우 1차 AI 코딩 38/38편 모두(블라인드 2차 AI 코더에서는 93–95%) 공백이 먼저 왔고, 기여 진술이 있으면 35/38편(2차 코더 89–91%)에서 그것으로 도입부를 닫았습니다. 그 밖에는 75편이 서로 다른 순서 59가지를 따랐습니다. 기여 유형에 따라 달라지는 것은 무엇을 미리 보여 주느냐입니다. 실증 논문은 69%가 방법이나 결과를 예고하지만 시스템 논문은 25%만 그렇고, 대신 시스템 자체를 제시합니다([§5d](research/analysis-report.ko.md#5d-75개-분석-노트의-서론-무브-순서), [§5e](research/analysis-report.ko.md#5e-골격-흐름-서론에-대한-ai-간-코더-간-신뢰도cohens-κ)).

<p align="center">
  <a href="research/analysis-report.ko.md#5d-75개-분석-노트의-서론-무브-순서"><img src="assets/intro-anatomy-ko.svg" width="1000" alt="도입부 해부도: 도입부 Move 10개를 평균 위치에 놓고 Move 사이 전이를 그린 흐름, 기여 유형별 Move 사용 비율, 시스템·실험·질적 연구·리뷰·디자인 논문 다섯 편의 도입부 순서."></a>
</p>

내 원고의 최상위 구조를 구조 지도 20편과 비교하려면, 내려받은 저장소에서 다음을 실행합니다.

```sh
python3 scripts/compare_outline.py path/to/main.tex
```

각 `\section`(및 IEEE VGTC `\firstsection`) 제목의 역할을 추정하고 `\appendix`·`\backmatter`·참고문헌 명령에서 본문을 끊은 뒤, 가장 가까운 지도와 그 논증 흐름, 그리고 순서가 어디서 다른지 보여 줍니다(`--roles`로 역할을 직접 지정하고, `--project-dir`로 하위 폴더 루트 파일을 처리할 수 있습니다). 차이는 오류가 아니라 해당 지도와 대조해 확인할 질문으로 보십시오. corpus 논문의 공개 arXiv 원본 17편과 처음 보는 최근 `cs.HC` 원고 38편(`--project-dir` 포함 시 39편)에 적용했을 때, 역할을 추정하지 못한 섹션 제목은 각각 2.5%와 7.0%(39편 기준 6.8%)였습니다. 원본이 있는 구조 지도 논문 5편에서는 추정 역할이 단일 AI 분석자 골격 코딩(`spines.json`, 사람 수작업 코딩 아님)과 일치했습니다. 다만 도입–문헌–방법–결과–논의–결론처럼 평범한 구조의 원고는 여러 지도와 동률이 됩니다([검증 기록](docs/outline-validation.ko.md)). 또한 오프라인 한·영 [인터랙티브 아틀라스 (`docs/atlas.html`)](docs/atlas.html)에서 흐름·구조 골격·도입부·노트 128편을 필터로 함께 탐색할 수 있습니다.

<details>
<summary><strong>4단계 구조화 청사진</strong></summary>

<p align="center">
  <a href="research/analysis-report.ko.md#7-시각적-논문-구조화-청사진과-개념적-시스템-설계"><img src="assets/paper-structuring-flow-ko.svg" width="1000" alt="원자료 입력과 지식 객체 분리, 의존성 질문 관문, S01–S20 기반 6대 조건부 논증 골격 대조, 4단계 개요 및 맞바꾸기 시험·latex_audit 검증을 연결한 논문 구조화 도식도."></a>
</p>

이 4단계 구조화 흐름과 향후 도식화 도구 구상은 [시각적 청사진 및 개념 설계](research/analysis-report.ko.md#7-시각적-논문-구조화-청사진과-개념적-시스템-설계)에서 확인할 수 있습니다.

</details>

<details>
<summary><strong>스킬에 들어 있는 것</strong></summary>

| 파일 | 불러오는 시점 |
|---|---|
| [`SKILL.md`](skills/hci-academic-writing/SKILL.ko.md) | 항상: 작업 분기와 근거 규칙 |
| [`routes/*.md`](skills/hci-academic-writing/references/routes/) | 핵심 주장이 정량, 정성, 시스템, 디자인, 개념, 방법론, 연구 자원, 리뷰, 복합 중 무엇인지에 따라 |
| [`architectures.md`](skills/hci-academic-writing/references/architectures.ko.md) | 섹션·하위섹션 순서를 정하거나 바꿀 때 |
| [`sections.md`](skills/hci-academic-writing/references/sections.ko.md), [`paragraphs.md`](skills/hci-academic-writing/references/paragraphs.ko.md), [`prose-style.md`](skills/hci-academic-writing/references/prose-style.ko.md) | 초록, 서론, 관련 연구, discussion, 문단 흐름, 담백한 학술 문장과 AI·Claude 말투 교정 |
| [`contribution-catalogue.md`](skills/hci-academic-writing/references/contribution-catalogue.ko.md), [`sociotechnical.md`](skills/hci-academic-writing/references/sociotechnical.ko.md) | 논문의 주장을 정하거나 바꿀 때 |
| [`review-responses.md`](skills/hci-academic-writing/references/review-responses.ko.md), [`word-budgets.md`](skills/hci-academic-writing/references/word-budgets.ko.md) | 리뷰 답변과 수정, 분량 계획과 압축 |
| [`korean-drafting.md`](skills/hci-academic-writing/references/korean-drafting.ko.md) | 한국어 노트나 한국어 요청으로 영어 원고를 쓸 때 |
| [`latex-workflow.md`](skills/hci-academic-writing/references/latex-workflow.ko.md), [`scripts/latex_audit.py`](skills/hci-academic-writing/scripts/latex_audit.py) | 파일 수정 전후 |

</details>

### AI와 Claude 말투 없는 담백한 학술 문장

매끄러워 보이는 AI 초안도 과장된 어휘, Claude 특유의 구문 습관(*"not merely X; it is Y"*, *"It is worth noting"*, *"The takeaway:"*, 분사구문 `-ing` 의미 꼬리), 겹겹이 쌓인 추상명사가 반복되면 심사자의 신뢰를 떨어뜨립니다. [`prose-style.ko.md`](skills/hci-academic-writing/references/prose-style.ko.md)는 LLM 학술 문체 연구와 평이한 학술 영어 원칙을 바탕으로, 기계적 금지어 목록 없이 문장을 담백하게 다듬는 기준과 예시를 정리합니다.

<p align="center">
  <a href="skills/hci-academic-writing/references/prose-style.ko.md"><img src="skills/hci-academic-writing/references/figures/prose-craft-ko.svg" width="1000" alt="담백한 학술 문장 대 AI·Claude 기본 말투: 피해야 할 5가지 문체 패턴, 담백한 학술 문장 대안, 제출 전 5단계 문체 점검."></a>
</p>

## 어떤 분석을 바탕으로 만들었나요?

**논문 128편의 전문 분석 노트**가 있습니다. CHI 41편, CSCW 25편, UIST 18편, DIS 21편, IUI 21편, 그리고 COMPASS와 Findings of EMNLP 각 1편으로, 서로 다른 연구 방식을 대비할 수 있게 골랐습니다. 이 중 **20편의 심층 구조 지도**(`S01–S20`)는 11개 구조 패밀리 전체에 걸쳐 선택한 구간의 섹션 순서, 전체 문단 흐름, 문장 단위 연결을 추적합니다. 20편의 요약과 빠른 구조 선택표가 스킬 설치본에 함께 들어 있습니다.

<p align="center">
  <a href="research/analysis-report.ko.md"><img src="assets/corpus-landscape-ko.svg" width="1000" alt="HCI 논문 작성 지식 맵: 8개 기여 경로와 7개 학회에 걸친 128편 분석, 11개 구조 패밀리 전체를 다루는 20개 심층 구조 지도(S01–S20), 주요 인식론·구조 가드레일 모티프."></a>
</p>

| 근거 | 확인할 곳 |
|---|---|
| 논문 선정, 출처, 분석 노트 | [코퍼스](research/corpus.ko.md) · [커버리지 점검](research/methodology/coverage-audit.ko.md) |
| 위계, 문단 역할, 문장 흐름 | [구조 지도 (`S01–S20`)](research/structure-maps/README.ko.md) |
| 논문 간 해석 | [종합](research/synthesis.ko.md) · [코퍼스 색인](skills/hci-academic-writing/references/corpus-index.ko.md) |
| NLP · 시각화 코퍼스 분석 | [분석 보고서](research/analysis-report.ko.md) · [nlp-analysis.json](research/measurements/nlp-analysis.json): 원 논문의 규범이 아니라 분석 노트가 무엇을 강조하는지 기술 |
| 인터랙티브 탐색기 (오프라인 HTML) | [인터랙티브 아틀라스 (`docs/atlas.html`)](docs/atlas.html): 기여별 가이드 9편·논증 흐름 20편·구조 골격·도입부 Move 75편·노트 128편 한·영 탐색 및 브라우저 로컬 목차 비교 |
| 도입부 Move 순서 | [Move 코딩](research/structure-maps/intro-moves.json) · [Move 분석](research/measurements/intro-moves.json): 노트 75편, 단일 AI 분석자 코딩 |
| 구조 골격과 스킬의 근거 활용 | [골격 코딩](research/structure-maps/spines.json) · [골격 비교](research/measurements/structure-spines.json) · [스킬이 인용하는 논문](research/measurements/evidence-usage.json) |
| AI 간 2차 코딩 일치도 (Cohen's κ) | [블라인드 2차 코딩](research/structure-maps/second-coder.json) · [일치도 분석](research/measurements/intercoder-reliability.json): 섹션 골격 κ = 0.961, 고정 흐름 노드 κ = 0.940(독립 요약 역할 포함 κ = 0.574), 도입부 Move 존재 κ = 0.668(AI 간 일치도이며 사람 검증 아님) |
| 분량 관찰 | [측정](research/measurements/README.ko.md): 본문·섹션 예시 12편(4개 프로토콜), 14편의 문단 32개 |
| 문서 색인, 계획, 리뷰 기록 | [문서 색인 (`docs/README.md`)](docs/README.ko.md) · [현재 계획](docs/roadmap.ko.md) · [리뷰 로그](docs/review-log.ko.md) |

교육용으로 의도적으로 고른 사례 모음이며, AI의 도움을 받아 분석하고 통합 과정에서 검토했습니다. 대표 표본이 아니며, 문단 길이나 섹션 비율을 규범으로 제시하지 않습니다.

코퍼스 분석으로 추가로 알게 된 점과 그 한계는 다음과 같습니다([보고서](research/analysis-report.ko.md)).

- **기여 경로는 구분되지만 고르지 않습니다.** 분석 노트 하나를 빼고 나머지로 학습했을 때, 단어만으로 그 노트의 경로를 균형 정확도 76%로 맞힙니다(경로 이름 단어를 빼면 65%, 우연 수준 12.5%). 방법론 노트는 구분되지 않고, 데이터셋·자원 노트는 경로 이름 단어 덕분에만 구분됩니다([견고성 점검](assets/robustness-checks-ko.svg)).
- **유사도 지도에는 표본 크기 효과가 섞여 있습니다.** 경로 중심 벡터의 유사도는 경로에 속한 노트 수가 많을수록 커집니다(Spearman 0.79). 그래서 작은 경로가 실제보다 멀어 보입니다.
- **최상위 헤딩만 보면 차이가 가려집니다.** 구조 지도 20편 중 6편은 패밀리가 달라도 똑같이 도입–문헌–방법–결과–논의–결론 골격으로 접힙니다. 패밀리로 최상위 골격을 예측할 수 없고(p = 0.33), 집필에 중요한 차이는 하위 섹션과 문단 수준에 있습니다([골격 코딩](assets/structure-spines-ko.svg)).
- **도입부는 순서가 아니라 문법을 공유합니다.** 1차 코딩한 도입부 38/38편(블라인드 2차 AI 코더 기준 75편 및 적격 125편에서 93% 이상)에서 공백이 응답보다 먼저 오지만, 75편의 순서는 59가지입니다. 기여 유형에 따라 달라지는 것은 방법이나 결과를 미리 보여 주느냐입니다([도입부 해부도](assets/intro-anatomy-ko.svg)).
- **AI 간 2차 코딩은 섹션 역할에서는 높고, 편집 요약·노트 선별에서는 낮습니다.** 원본만 본 독립 AI 코더와의 일치도는 최상위 섹션 역할 κ = 0.961(145/150; 불일치 5건 중 4건이 RtD), 고정 흐름 단계 역할 κ = 0.940(101/106), 도입부 Move 존재 κ = 0.668, 독립 4–6단계 흐름 요약 역할 포함 κ = 0.574였습니다. 사람 코더 검증은 아직 수행하지 않았습니다([§5e](research/analysis-report.ko.md#5e-골격-흐름-서론에-대한-ai-간-코더-간-신뢰도cohens-κ)).
- **스킬은 128편 중 90편을 인용합니다.** 아티팩트와 질적 연구 노트의 활용 비율이 가장 낮고, 수상이 확인된 논문과 미확인 논문의 인용 비율은 거의 같습니다([근거 활용](assets/evidence-usage-ko.svg)).

## 어디까지 검증했나요?

| 구분 | 현재 근거 |
|---|---|
| **설치 스크립트, LaTeX 점검, 원고 구조 비교 도구** | 자동 테스트 43개: 호스트별 설치 경로, 안전한 재설치, include·인용·레이블 점검, `HCI-TODO` 보고, `\section`/`\firstsection` 역할 추정, `\backmatter` 경계 처리, 구조 지도 비교 |
| **자동 발견 (Claude Code)** | 프로젝트 설정을 켜고 요청마다 1회씩 점검: 스킬 이름 없는 영어·한국어 HCI 요청에서 선택됨. 관련 없는 요청과 HCI가 아닌 논문 요청에서는 선택되지 않음 |
| **스킬 있음 vs 없음 (Claude Code)** | 회귀 점검용으로 재사용한 초안 작성 과제 2개(홀드아웃(held-out) 아님)에서 두 블라인드 모델 채점자 모두 수정한 스킬을 택했습니다. 결과물 하나당 근거 없는 세부사항이 스킬 있음 0–1개, 없음 3–7개였습니다. 범위가 정해진 문장 편집은 비슷했습니다. 과제당 1회 실행([보고서](tests/behavior/ab-report.ko.md)) |
| **빠른 구조 선택표·도입부 지침 점검 (Antigravity 실제 편집)** | `architectures.md`(`selector-rtd`, `selector-audit`)와 `sections.md`(`intro-system`, `intro-empirical`)를 검증하는 신규 홀드아웃 과제 4개(격리 실행 8건) 모두 `latex_audit.py` 오류 0건·범위 보존 통과. 블라인드 채점자가 4/4건 모두 스킬 출력을 선호(근거 없는 세부사항 0–1개 vs 0–4개. 동일 모델군 채점 한계 명시; [보고서](tests/behavior/ab-report.ko.md#구조-선택표와-서론-가이드-프로브--antigravity-실제-실행-2026-12-12)) |
| **Codex 실제 편집 및 C–F 교차 호스트 재실행** | Codex 실제 편집은 아직 미검증(이전 라운드 블라인드 채점자로만 사용. 이번 C–F 실행 시점에는 Claude Code·Codex 모두 5시간 구독 한도에 걸려 유료 API 폴백 없이 미실행) |

자세한 내용: [A/B·자동 발견 보고서](tests/behavior/ab-report.ko.md) · [파일 편집 점검](tests/behavior/README.ko.md) · [문체 수정 프로브](tests/behavior/prose-style-probes.ko.md) · [의미 실패 기록](tests/behavior/semantic-report.ko.md)

**솔직한 요약:** 스킬이 에이전트를 완벽하게 만들지는 않습니다. 생성형 초안 작성에서는 스킬 유무와 관계없이 근거 없는 세부사항이 나타났습니다. 제출 전에 모든 변경을 저자로서 직접 읽어 보세요.

## 자주 묻는 질문

<details>
<summary><strong>논문을 대신 써 주나요?</strong></summary>

저자가 제공한 자료(노트, 결과, 녹취록, 초안)로 원고를 쓰고 고칩니다. 스킬은 연구, 참여자, 인용문, 통계, 참고문헌을 지어내지 말고, 모르는 사실은 생략하거나 `HCI-TODO` 주석으로 표시하도록 지시합니다. 지시가 곧 보장은 아니므로 결과물에 근거 없는 세부사항이 없는지 검토하세요.

</details>

<details>
<summary><strong>참고문헌을 찾거나 검증하나요?</strong></summary>

문헌을 검색하지는 않습니다. 점검 도구는 `.bib`에 없는 인용 키를 알려 줄 뿐, 출처가 주장을 뒷받침하는지는 판단하지 않습니다. 스킬은 기존 인용을 해당 주장에 붙은 그대로 유지하고, 새로 추가하거나 바꾼 주장은 출처와 대조하도록 지시합니다. 저자의 검토는 여전히 필요합니다.

</details>

<details>
<summary><strong>LaTeX나 Overleaf가 꼭 필요한가요?</strong></summary>

ACM LaTeX 프로젝트에 맞춰 만들었고, 점검 도구도 `.tex` 파일을 읽습니다. 초안이나 노트를 대화에 붙여 넣고 수정된 문장을 받을 수도 있습니다.

</details>

<details>
<summary><strong>어떤 학회와 논문 유형을 다루나요?</strong></summary>

CHI, CSCW, UIST, DIS, IUI 논문에서 나온 지침과 사례로, 시스템, 실증, 사회기술, RtD, 개념, 방법론, 연구 자원, 리뷰 기여를 다룹니다. 형식 규칙은 항상 최신 Call for Papers를 확인하세요.

</details>

<details>
<summary><strong>한국어로 요청해도 되나요?</strong></summary>

요청과 연구 노트는 한국어로 써도 됩니다. 원고 본문은 영어로 쓰며, 개념마다 영어 용어를 하나로 고정하고 `~로 보인다` 같은 한국어 표현의 주장 강도를 그대로 옮깁니다.

</details>

## 앞으로의 계획

1. 단일 맵만 있는 패밀리(참여 인프라 `S09`, 데이터셋 자원 `S10`)와 비순차 혼합연구 하이브리드 대조를 보강합니다.
2. 호스트 간(Claude Code·Codex의 C–F 재실행 포함) 더 많은 과제와 사람 채점자로 스킬 있음/없음 비교를 반복합니다.
3. Codex에서 실제 파일 편집을 검증합니다.
4. 현재 비통합 본문·섹션 예시 12편을 넘어 형식 간 비교 가능 측정을 보강한 뒤 정량 지침을 강화합니다.
5. 아직 인용하지 않은 아티팩트·질적 연구 노트 23편에서 대조 사례를 더 끌어옵니다.
6. 구조 골격·흐름·도입부 Move 코딩에 대해 사람 코더 간 일치도 검증을 수행합니다(현재는 두 AI 코더 간 일치도만 점검).

진행 기준은 [현재 계획](docs/roadmap.ko.md)에 기록합니다.

## 저장소 구조

스킬을 원고 폴더에 설치할 때는 `skills/hci-academic-writing/`만 복사됩니다. 나머지 폴더는 연구 코퍼스, 재현 가능한 분석 파이프라인, 검증 기록을 담고 있습니다.

| 폴더 | 역할 | 바로가기 |
|---|---|---|
| `skills/hci-academic-writing/` | 독립 실행 에이전트 스킬 (`SKILL.md`, 기여별 가이드 9편 `routes/*.md`, 집필 지침, `latex_audit.py`) | [`SKILL.md`](skills/hci-academic-writing/SKILL.ko.md) · [`routes/`](skills/hci-academic-writing/references/routes/) |
| `docs/` | 활성 문서(`installation.md`, `outline-validation.md`, `roadmap.md`, `review-log.md`), 인터랙티브 아틀라스, 초기 기획 `archive/` | [`docs/README.md`](docs/README.ko.md) · [`atlas.html`](docs/atlas.html) |
| `research/` | 핵심 보고서(`analysis-report.md`, `synthesis.md`, `corpus.md`), `analyses/`(128편), `structure-maps/`(20편), `measurements/`, `methodology/`, `acquisition/` | [`research/README.md`](research/README.ko.md) · [`analysis-report.md`](research/analysis-report.ko.md) |
| `scripts/` | Python 3.9+ 표준 라이브러리 설치기, `compare_outline.py`, NLP·일치도 분석기, 도표·아틀라스 생성기 | [`scripts/install_skill.py`](scripts/install_skill.py) · [`scripts/compare_outline.py`](scripts/compare_outline.py) |
| `tests/` | 자동 단위 테스트 43개(`install/`, `latex-audit/`, `outline-compare/`) 및 동작 A/B·자동 발견 검증(`behavior/`) | [`tests/behavior/ab-report.md`](tests/behavior/ab-report.ko.md) |
| `assets/` | 한·영 SVG 다이어그램, 표지 일러스트, 시각 자료 출처 정보 | [`assets/README.md`](assets/README.ko.md) |

파일명 규칙: GitHub·스킬 표준 진입 파일(`README.md`, `CONTRIBUTING.md`, `LICENSE`, `SKILL.md`)만 대문자를 쓰고, 나머지 모든 문서는 `소문자-케밥-케이스.md`로 통일했습니다(개별 분석 노트 `P##-`, 구조 지도 `S##-` 제외).

## 기여와 라이선스

분석 오류 수정, 대비되는 좋은 사례, 실제 집필에서 발견한 실패 사례를 환영합니다. [기여 안내](CONTRIBUTING.ko.md)를 참고하세요.

직접 작성한 코드와 문서는 [MIT 라이선스](LICENSE)로 제공하며, 연결된 논문의 권리는 각 원저작물에 있습니다. 원문 PDF, 개인 Zotero 기록, 모델 대화 원문은 배포하지 않습니다. 표지, 로고, 다이어그램의 출처 정보는 [시각 자료 출처 정보](assets/README.ko.md)에 있습니다.

아래 명령은 복제한 HCI-Academic-Writing-Skills 저장소 폴더에서 실행하세요.

```sh
# 로컬 점검
python3 -m unittest discover -s tests/install -v
python3 -m unittest discover -s tests/latex-audit -v
python3 -m unittest discover -s tests/outline-compare -v
python3 scripts/build_corpus_index.py --check
python3 scripts/analyze_corpus_nlp.py --check research/measurements/nlp-analysis.json
python3 scripts/analyze_structure_spines.py --check research/measurements/structure-spines.json
python3 scripts/analyze_evidence_usage.py --check research/measurements/evidence-usage.json
python3 scripts/assets/build_analysis_visuals.py --check
python3 scripts/assets/build_route_figures.py --check
python3 scripts/assets/build_guide_figures.py --check
python3 scripts/analyze_intro_moves.py --check research/measurements/intro-moves.json
python3 scripts/assets/build_flow_atlas.py --check
python3 scripts/assets/build_intro_anatomy.py --check
python3 scripts/analyze_intercoder_reliability.py --check research/measurements/intercoder-reliability.json
python3 scripts/assets/build_interactive_atlas.py --check
```
