<sub>[English](README.md) · **한국어**</sub>

# 위계적 구조 지도

이 지도들은 선별한 코퍼스(corpus) 분석을 더 깊이 파고든다. 각 지도는 원문의 실제
구성과 제안하는 글쓰기 지침을 구분한다. 논문 노트가 완성되었다고 해서 지도도 완성된
것은 아니며, 지도는 원고의 모든 문단이 아니라 선택한 하위 절만 다룰 수 있다.
[현행 계획](../../docs/roadmap.ko.md)을 참고한다.

각 지도는 자동 생성된 **한눈에 보는 흐름** 다이어그램(Mermaid, GitHub에서 렌더링됨)으로
시작한다. 압축된 흐름은 [flows.json](flows.json)에 있으며 아래 아틀라스(atlas)에도 쓰인다.
둘 다 `python3 scripts/assets/build_flow_atlas.py`로 다시 생성한다.

![구조 패밀리별로 묶은 S01–S20의 기여 흐름 아틀라스](../../assets/contribution-flows-ko.svg)

영어판: [contribution-flows-en.svg](../../assets/contribution-flows-en.svg). 제목 수준의
구조 골격(spine)과 그 비교: [structure-spines-ko.svg](../../assets/structure-spines-ko.svg).
노트 75편의 서론 무브(move) 코딩은 이 지도들 가운데 열다섯 편의 서론 행을 포함해
[intro-moves.json](intro-moves.json)에 있다([그림](../../assets/intro-anatomy-ko.svg)). 기본 파일을
수정하지 않은 독립적 블라인드 AI 2차 코더 주석은 [second-coder.json](second-coder.json)에 있다
([Cohen's κ 보고서, analysis-report §5e](../analysis-report.ko.md#5e-골격-흐름-서론에-대한-ai-간-코더-간-신뢰도cohens-κ); 사람의 검증이 아닌 AI 간
점검이다). 흐름, 구조 골격, 서론, 노트는 [docs/atlas.html](../../docs/atlas.html)에서 상호작용적으로
탐색할 수 있고, 원고 자체의 개요는 CLI에서 비교할 수 있다:
`python3 scripts/compare_outline.py path/to/main.tex`.

| 지도 | 기여/형식 | 위계 | 전체 국소 문단 지도 | 문장 지도 |
|---|---|---|---|---|
| [S01 Wheeler](S01-wheeler.ko.md) | 참여적 정제를 거친 기능(capability) 중심 아티팩트 | 주요 절과 중첩된 평가/근거 설명 | 아이디어 구상 하위 절 네 개 | 문단 두 개 |
| [S02 Design Bookkeeping](S02-design-bookkeeping.ko.md) | 성찰적 디자인 픽토리얼 | 시각적 읽기 경로와 국소 제목 | 개념 페이지, 첫 사례, 사례 횡단 주제 | 사례 문단 두 개 |
| [S03 Chart4Blind](S03-chart4blind.ko.md) | 두 사용자 관점을 갖춘 형성적 연구 우선 시스템 | 중첩된 형성적 연구/시스템/평가 순서 | 형성적 연구 결과 문단 전체와 시스템 도입부 | 문단 두 개 |
| [S04 Group experiment](S04-group-experiment.ko.md) | 집단-AI 실험 비교 | RQ/처치/결과/난제 위계 | 결과 하위 절 두 개와 논의 하위 절 두 개 | 논의 문단 두 개 |
| [S05 Porous by Design](S05-porous-design.ko.md) | 사회기술적 해석과 개념적 확장 | 실증 주제와 질문 중심 논의 | 논의 하위 절 두 개 모두 | 문단 두 개 |
| [S06 Digital Legacy](S06-digital-legacy.ko.md) | 해석적 리뷰/모델 종합 | 주제 → 모델 → 관계 → 연구 의제 | 생애주기 도입부와 다중 사용자 하위 절 | 문단 두 개 |
| [S07 Criteria audit](S07-criteria-audit.ko.md) | 방법론/도구 + 감사 + 부차적 아티팩트 | 구축/적용/도구 갈래 | 기준 개발 및 스크리닝 설계 하위 절 | 문단 두 개 |
| [S08 Non-design](S08-nondesign.ko.md) | 비판적/규범적 짧은 논증 | 질문 → 재구성 → 실천 | 저기술/무기술 및 논의 순서 | 문단 두 개 |
| [S09 Turkopticon](S09-turkopticon.ko.md) | 활동가적/참여적 인프라 | 입장 → 시스템 배치 → 유지보수 → 양가성 | 초기 구축(bootstrapping) 및 유지보수 하위 절 | 문단 두 개 |
| [S10 UICrit](S10-uicrit.ko.md) | 과업 유용성을 갖춘 연구 자원 | 구축 → 특성화 → 과업 갈래 | 수집, 분석 두 개, 유용성 하위 절 | 문단 두 개 |
| [S11 Genealogy](S11-genealogy.ko.md) | 역사적/사회기술적 해석 | 시대 → 시대 횡단 차원 → 시사점/방법 | 아홉 문단으로 된 분석 차원 전체 | 문단 두 개 |
| [S12 Social Transparency](S12-social-transparency.ko.md) | 디자인 탐색을 통한 개념 개발 | 계보 → 예시적 디자인 → 해석 → 개념적 설명 | 여섯 문단으로 된 디자인 탐색 전체 | 문단 두 개 |
| [S13 Mechanical Sympathy](S13-mechanical-sympathy.ko.md) | 관계적 디자인 특질을 명료화하는 산문형 RtD | 입장 → 문헌 → 방법/사례 → 특질별 확장 → 수평적 근거 짓기 | Oscillations(§5.2)와 수평적 근거 짓기(§6) | 문단 두 개 |
| [S14 Morse Things](S14-morse-things.ko.md) | 프라이밍 배치와 워크숍을 동반한 물질적 사변 | 입장/배경 → 반사실적 사물 → 프라이밍 대 워크숍 → 변증법적 연구 결과 → 철학적 논의 | `Our Study` 역할 분담과 `Discussion` | 문단 두 개 |
| [S15 Understanding Touch](S15-understanding-touch.ko.md) | 다중 연구 순차 제거 깔때기 | 문제/모델 미리 보기 → 순차적 4단계(인터뷰 → 모델 → 제거 → 새로운 평가) → 공학적 번역 | 1단계 인터뷰와 4단계 새로운 평가 | 문단 두 개 |
| [S16 Do Datasets Have Politics?](S16-dataset-politics.ko.md) | 가치 긴장으로 이어지는 문서 기반 사회기술적 분석 | 연구자 위치성 우선 방법 → 3수준 문서 연구 결과 → 4가지 가치 상충 + 반례 + 권고 | §3 Methods 파이프라인과 §5.1 Efficiency over Care | 문단 두 개 |
| [S17 Cruising Queer HCI](S17-queer-review.ko.md) | 정치적으로 위치 지어진 비판적 문헌 리뷰 | 언어 정책 → 방법/연구자 위치성 → 연대기 → RQ2 담론 → RQ1 장르 → 독자별로 나눈 도발/권고 | §7 Provocations와 §9 Future Work | 문단 두 개 |
| [S18 Fitts' Law in 3D XR](S18-fitts-review.ko.md) | 구성개념을 조화시키는 방법론적 리뷰 | 수식/관련 연구 → PRISMA 및 조화 규칙 → 측면별로 구성한 분포 → 비교 가능성 권고 + 체크리스트 부록 | §4.3–§4.5 추출/편향/종합과 §6.3 권고 | 문단 두 개 |
| [S19 What Is Interaction?](S19-interaction.ko.md) | 다중 개념 비교 종합과 딜레마 | 정의상의 공백(gap) → 7개 개념(+ Table 1) → 분석적 역할 → Bunge의 결정 → 사각지대 → 구성적 힘과 딜레마 → 재검토 | `WHAT WORK DO THE CONCEPTS DO?`와 `UNDERSTANDING LIMITS OF CONSTRUCTIVE POWER` | 문단 두 개 |
| [S20 Toolkit Evaluation](S20-toolkit-evaluation.ko.md) | 방법론적 분류 체계와 주장 정렬 리뷰 | 툴킷 목표(G1–G5) → 논문 68편 빈도 표 → 동일한 리듬의 4가지 전략(Why/Tech/Challenges/Opps) → 주장 정렬 논의 | `WHAT IS A TOOLKIT?`와 `DISCUSSION` | 문단 두 개 |

이 스무 사례는 [구조 분석 계획](../../docs/roadmap.ko.md)의 구조 패밀리 11개를 모두 아우르며,
패밀리 내부 및 패밀리 간 대비를 보여 준다. 포화, 대표성, 완전한 포괄을 보여 주는 것은 아니다.
이 지도들로 인해 절 또는 문단 길이에 대한 수치 표본이 늘어나지는 않는다.

스무 지도 모두의 최상위 절은 [spines.json](spines.json)에 기능적 역할별로 코딩되어 있으며, 그 비교는 [analysis-report §5b](../analysis-report.ko.md#5b-구조-지도-20개의-섹션-골격-코딩)에 있다.
