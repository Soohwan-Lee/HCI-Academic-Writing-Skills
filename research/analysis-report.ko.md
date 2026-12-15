<sub>[English](analysis-report.md) · **한국어**</sub>

# 논문 128편 아카이브의 정량 NLP 및 시각 분석

**범위와 인식론적 경계.** 이 보고서는 걸러지지 않은 ACM/SIGCHI 논문집 전체가 아니라
저장소에 커밋된 산출물을 분석한다. 대상은 **수사 분석 노트 128편**
([analyses/](analyses/)), **4수준 심층 구조 지도(structure map) 20개**([S01–S20](structure-maps/README.ko.md)),
그리고 공개한 네 가지 프로토콜로 측정한 **버전별 본문 추출 PDF 12편**
([measurements/README.ko.md](measurements/README.ko.md))이다. 수치는 이 목적 표집(purposive)
아카이브가 무엇을 포괄하고 단일 분석자의 노트가 무엇을 전면에 내세우는지를 기술할 뿐,
학회·저널(venue) 전반의 게재 확률**도**, 규범적 글쓰기 할당량**도 아니다**.

모든 지표와 그림은 Python 3 표준 라이브러리 스크립트로 결정론적으로 재생성되며,
바이트 단위 일치 검증(`--check`)을 거친다.

- 코퍼스 분석 JSON: `python3 scripts/analyze_corpus_nlp.py` (출처: [nlp-analysis.json](measurements/nlp-analysis.json))
- 구조 골격(spine) 비교: `python3 scripts/analyze_structure_spines.py` (출처: [structure-spines.json](measurements/structure-spines.json))
- 스킬의 근거 활용: `python3 scripts/analyze_evidence_usage.py` (출처: [evidence-usage.json](measurements/evidence-usage.json))
- AI 간 코더 간 신뢰도: `python3 scripts/analyze_intercoder_reliability.py` (출처: [intercoder-reliability.json](measurements/intercoder-reliability.json))
- 벡터 그림(SVG 14개)과 대화형 아틀라스([docs/atlas.html](../docs/atlas.html)): `python3 scripts/assets/build_analysis_visuals.py`, `build_flow_atlas.py`, `build_intro_anatomy.py`, `build_interactive_atlas.py`

---

## 1. 아카이브 지형: 기여 경로, 학회·저널, 구조 패밀리

![아카이브 구성, 구조 패밀리 11개, 핵심 가드레일 모티프](../assets/corpus-landscape-ko.svg)

선별한 항목 128개([corpus.json](corpus.json))에서 여덟 개의 주요 글쓰기 기여 경로(route)가
**1992–2026**년에 걸친 일곱 개 학회·저널과 교차한다(`<=2010`: 20 · `2011–2015`: 20 · `2016–2020`: 36 · `2021–2026`: 52).
42개 항목이 검증된 학회 수상 또는 특별 표창을 보유하며(Best Paper 26, Honorable
Mention / Best Paper Honourable Mention 12, Best Student Paper 1, Best Pictorial 1,
Method Recognition 1, Impact Recognition 1), 86개 항목은 수상 상태가 `unverified`이다.

### 학회·저널 × 주 기여 경로 분할표(`n = 128`)

| 학회·저널 | 아티팩트 | 정성 | 정량 | 개념 | 리뷰 | 디자인 | 방법 | 자원 | 합계 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **CHI** | 3 | 7 | 6 | 10 | 6 | 3 | 5 | 1 | **41** |
| **CSCW** | 0 | 13 | 3 | 4 | 5 | 0 | 0 | 0 | **25** |
| **DIS** | 0 | 5 | 1 | 2 | 0 | 8 | 4 | 1 | **21** |
| **IUI** | 12 | 0 | 8 | 1 | 0 | 0 | 0 | 0 | **21** |
| **UIST** | 15 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | **18** |
| **COMPASS** | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | **1** |
| **Findings of EMNLP** | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | **1** |
| **합계** | **30** | **25** | **18** | **17** | **12** | **11** | **9** | **6** | **128** |

**학회·저널 분포가 반영하는 것.** 아카이브 안에서 학회·저널의 전문 분야가 기여 경로의
구성을 어떻게 형성하는지 주목할 만하다. 표집된 아티팩트 시스템은 **UIST(15/18)**와 **IUI(12/21)**가
주도하고, **CSCW(13/25)**는 정성 현장 연구의 중심이며, **DIS(8/21)**는
Research through Design의 중심이고, **CHI(41)**는 여덟 경로 전부에 걸친다. 동시에
`S01–S20`은 이제 [구조 분석 계획](../docs/roadmap.ko.md)에서 정의한 **구조 패밀리 11개 전체**를
포괄한다. 참여형 인프라(`S09`)와 자원 구축(`S10`)만 단일 심층 지도로 남아 있고,
비순차적 혼합 방법 복합 기여는 향후 확장 과제로 열려 있다.

---

## 2. 글쓰기 기여 경로 간 수사적 유사성 지도

![2차원 고전적 MDS 투영과 8x8 TF-IDF 코사인 유사도 행렬](../assets/rhetorical-map-ko.svg)

주관적 인상에 기대지 않고 기여 경로 간 수사 어휘가 어떻게 겹치고 갈라지는지 살피기 위해,
[analyze_corpus_nlp.py](../scripts/analyze_corpus_nlp.py)는 분석 노트 128편 전체에서 논문
제목, ID, URL/DOI, 출처 정보(provenance) 섹션, 메타 글쓰기 상용구를 제거하고,
부선형(sublinear) L2 정규화 TF-IDF 문서 벡터를 계산한 뒤(`min_df = 2`, 어휘
3,722개 용어; §3의 로그 오즈 분석은 더 엄격한 `min_df = 3`, 2,670개 용어를 사용), 경로별 중심(centroid)을 평균하고,
그 결과인 코사인 거리 행렬(`d^2 = 2(1 - cos)`)을 정확한 Jacobi
고전적 다차원 척도법(MDS)으로 투영한다.

**핵심 구조적 시사점과 투영의 한계:**
- **두 개의 주축(2차원 총 분산 `38.82%`):** 1차원(`22.46%`)은
  **시스템, 정량 실험, 데이터셋**(`artifact`, `quantitative`, `resource`,
  모두 `x < 0`)을 **해석적 현장 연구, 개념 에세이, RtD, 리뷰**
  (`qualitative`, `conceptual`, `design`, `review`, 모두 `x > 0`)와 분리한다. 2차원(`16.36%`)은
  2차·코퍼스 수준 장르(`review`, `resource`)를 1차 실증 논문이나 구현
  논문보다 위로 끌어올린다.
- **가장 가까운 비대각 이웃:** `qualitative ↔ conceptual`(`cos = 0.595`),
  `artifact ↔ quantitative`(`cos = 0.591`), `qualitative ↔ design`(`cos = 0.562`),
  `conceptual ↔ design`(`cos = 0.554`). `resource`는 `design`
  (`0.312`), `review`(`0.336`), `conceptual`(`0.353`)과 가장 멀어 보이지만, 중심 코사인은 경로
  크기에 따라 커지므로 이 거리는 부분적으로 소표본 효과다(§4b 참조).
- **차원 축소에 관한 투명한 단서:** Kruskal stress-1이 **`0.492`**로, 8개 경로
  공간이 잠재 차원 둘보다 많이 걸쳐 있음을 보여 준다(예: `method`는
  통계 실험과 RtD/툴킷 프레이밍을 모두 잇는다. `conceptual`과 `0.531`, `artifact`와
  `0.502`). 2차원 MDS 산점도는 항상 정확한 `8×8` 코사인 행렬,
  그리고 §4b의 크기 중립 점검과 함께 읽어야 한다.

---

## 3. 변별적 어휘 시그니처(Monroe 로그 오즈)

![8개 경로에 걸친 Monroe Informative Dirichlet 로그 오즈 변별 용어](../assets/route-distinctive-terms-ko.svg)

Monroe et al.(2008)의 Informative Dirichlet Log-Odds(`prior = 500` 토큰,
전역 문서 빈도 `DF >= 3`과 경로 내 문서 빈도
`route DF >= 2` 요구)를 적용하면 각 글쓰기 경로를 갈라놓는 수사적 동사와 기준이
드러난다.

- **아티팩트(`n=30`):** *implementation*(`z=7.42`, 23/30 노트), *interaction*(`7.23`),
  *capability*(`6.94`), *sensing*(`6.71`), *workflow*(`6.62`), *mechanism*(`6.38`) —
  [`routes/artifact.ko.md`](../skills/hci-academic-writing/references/routes/artifact.ko.md)를 뒷받침한다.
- **정성(`n=25`):** *interviews*(`6.79`, 21/25), *access*(`6.29`), *care*(`6.14`),
  *social*(`5.84`), *accounts*(`5.67`), *labor*(`5.52`) —
  [`routes/empirical-qualitative.ko.md`](../skills/hci-academic-writing/references/routes/empirical-qualitative.ko.md)
  및 [`sociotechnical.ko.md`](../skills/hci-academic-writing/references/sociotechnical.ko.md)와 부합한다.
- **정량(`n=18`):** *explanation*(`8.52`, 14/18), *measurement*(`7.67`),
  *task*(`5.84`), *hypotheses*(`5.82`), *measures*(`5.50`).
- **개념(`n=17`):** *conceptual*(`6.62`, 16/17), *argumentative*(`5.77`),
  *craft*(`5.75`), *intellectual*(`5.10`), *philosophical*(`4.75`), *objection*(`4.49`).
- **리뷰(`n=12`):** *review*(`12.56`, 12/12), *synthesis*(`8.86`), *search*(`6.46`),
  *screening*(`5.95`), *analytical*(`5.47`), *framework*(`5.09`).
- **디자인 / RtD(`n=11`):** *project*(`6.30`), *inquiry*(`5.96`), *material*(`5.87`),
  *first-person*(`5.60`), *rtd*(`5.00`), *narrative*(`4.83`).
- **방법(`n=9`):** *methodological*(`7.86`, 8/9), *criteria*(`7.08`), *toolkit*(`5.98`),
  *experience*(`4.65`), *strategy*(`4.44`), *assessment*(`4.41`).
- **자원(`n=6`):** *resource*(`12.41`, 6/6), *dataset*(`10.46`), *collection*(`8.08`),
  *datasets*(`7.03`), *annotation*(`6.63`), *screen*(`6.58`).

**읽기의 한계.** 이것은 순수한 수사적 시그니처가 아니다. 상위 용어 몇 개는 노트를 분류하는 데 쓴
경로 레이블을 되풀이하므로(*review*, *resource*, *conceptual*, *methodological*)
분리의 일부는 순환적이다. 다른 용어는 무브(move)라기보다 소수 논문의 주제다
(*explanation*은 XAI 논문 여러 편을 반영하고, *toolkit*, *craft*, *strategy*는 해당 경로에서
노트 2편에만 나오며, *labor*, *sensing*, *care*는 주제 내용이다). 이 목록은
노트가 무엇을 강조하는지 점검하는 용도로 다루고, 모방할 어휘로 다루지 않는다.

---

## 4. 노트 128편 전반의 인식론적·구조적 가드레일 모티프

정제한 출처 정보 외 섹션에 명시적 정규식 탐침을 적용하면 원본 논문이 이러한 무브를 얼마나 자주 하는지가 아니라
**분석 노트**가 무엇을 기록하는지가 드러난다(노트당 일치 모티프 `mean = 3.2`).
검토 후, 의존 관계 탐침은 더 이상 *before the* 같은 일반 구절을 세지 않으며,
기존 윤리 탐침은 좁은 성찰성 탐침과 주제에 민감한 권력/해악 어휘 탐침으로
분리했다.

| 가드레일 모티프 | 일치 노트 | 아티팩트 | 정성 | 정량 | 개념 | 리뷰 | 디자인 | 방법 | 자원 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **주장–근거–논거 보정** | **119 (93.0%)** | 90% | 96% | 83% | 100% | 100% | 91% | 89% | 100% |
| **문단·문장 수준의 연결** | **78 (60.9%)** | 73% | 44% | 50% | 76% | 75% | 54% | 44% | 67% |
| **독자 의존 순서** | **40 (31.2%)** | 33% | 28% | 28% | 41% | 25% | 27% | 11% | 67% |
| **권력·해악·책무 어휘** | **40 (31.2%)** | 3% | 64% | 17% | 35% | 50% | 27% | 33% | 33% |
| **부정 사례와 긴장 공개** | **34 (26.6%)** | 27% | 32% | 17% | 29% | 0% | 46% | 22% | 50% |
| **의례 거부(형성적 연구 / 사용성)** | **27 (21.1%)** | 17% | 24% | 6% | 18% | 33% | 27% | 56% | 0% |
| **원본 버전·표본 범위 한정** | **26 (20.3%)** | 7% | 56% | 11% | 12% | 17% | 27% | 0% | 17% |
| **비처방·반레시피 가드** | **25 (19.5%)** | 7% | 24% | 11% | 35% | 33% | 18% | 11% | 33% |
| **연구자 위치성·성찰성** | **21 (16.4%)** | 0% | 32% | 0% | 24% | 33% | 46% | 0% | 0% |

**모티프가 보여 주는 것과 보여 주지 않는 것.** 주장–근거 보정은 모든 경로에 나타나지만,
이는 각 노트에 근거에서 주장으로 가는 읽기를 요구하는 분석 템플릿의 영향이기도 하다.
일반 구절을 제외하면 독자 의존 탐침은 노트 40편(31.2%)과 일치한다.
권력·해악·책무 어휘는 정성 노트 16/25에 나타나지만
아티팩트 노트 1/30, 정량 노트 3/18에만 나타나며, 명시적
위치성/성찰성은 정성 8/25, 디자인 5/11,
아티팩트 0/30 노트에 나타난다. 이 단어들은 CSCW의 주제 내용이기도 하므로, 이 결과는 원본 논문에 대한
연구 결과가 아니라 시스템·실험 노트의 코딩 방식에 있는 공백, 즉 배포의 해악이나 이해관계자
비대칭을 거의 기록하지 않는다는 점으로 읽어야 한다. 그리고
[`sociotechnical.ko.md`](../skills/hci-academic-writing/references/sociotechnical.ko.md)와
[`contribution-catalogue.ko.md`](../skills/hci-academic-writing/references/contribution-catalogue.ko.md)가
강화하는 상기 사항으로 읽어야 한다.

---

## 4b. 강건성 점검: 우연, 경로 레이블, 경로 크기

![단일 제외 교차 검증 경로 복원, 중심 유사도에 대한 크기 효과, 레이블 제거 후 로그 오즈 유지율](../assets/robustness-checks-ko.svg)

세 가지 점검으로 §§2–4가 방법의 부산물 이상을 기술하는지 검증한다
([nlp-analysis.json](measurements/nlp-analysis.json)의 `robustness`; 시드 `20261212`,
순열 999회, 부트스트랩 재표집 500회, IDF는 노트 128편 전체로 고정).

1. **우연 수준을 넘는 경로 복원.** 단일 제외(leave-one-out) 최근접 중심 분류기는 제외한
   노트의 경로를 **균형 정확도 76.3%**로 복원한다(우연 수준 12.5%; 순열
   95번째 백분위수 15.7%, `p = 0.001`). 경로 레이블 단어
   24개(*review*, *resource*, *design*, …)를 제거하면
   **65.4%**로 떨어진다. 아티팩트, 정성, 정량, 리뷰 노트는 계속 복원 가능하지만
   (≥ 89%), **방법 노트는 분리되지 않으며**(11% → 0%),
   **자원 노트의 분리는 레이블 단어에 의존한다**(83% → 17%).
2. **경로 크기가 중심 유사도를 부풀린다.** 중심 코사인은 평균한 노트 수에 따라
   커진다. 경로 크기와 평균 중심 유사도 사이의 Spearman ρ는
   **0.79**인 반면, 크기 중립적인 노트 쌍 평균 코사인은
   반대 방향이다(ρ = -0.76). 두 유사도 순위는 중간 정도로만 일치한다
   (28쌍에서 ρ = 0.44). 따라서 §2에서 `resource`(n = 6)가 고립된 위치에 있는 것은
   부분적으로 소표본 효과다. 노트 쌍 코사인 기준으로 가장 가까운 이웃은 `artifact`이며,
   재표집의 83%에서 안정적이다. `conceptual`
   (45%)과 `design`(44%)의 이웃 관계는 불안정하다.
3. **레이블 제거 후 로그 오즈 용어.** 경로 레이블 단어를 제거하고 해당 경로 노트의
   ≥ 25%에 나오는 용어만 남기면 상위 6개 유지율은 아티팩트 6/6, 정성 5/6, 정량 6/6, 개념 2/6, 리뷰 5/6, 디자인 5/6, 방법 3/6, 자원 3/6이다. 개념 노트는
   *conceptual/craft/philosophical*에서 *definitions/commitments/stance*로 이동하고, 리뷰와 디자인 목록은
   거의 바뀌지 않는다.

**시사점.** 노트 속 경로 어휘는 실재하지만 고르지 않다. 아티팩트, 정성, 정량, 리뷰, 디자인 작업에서는
경로를 탐색 보조 도구로 쓰는 것을 뒷받침하지만, 방법과 자원 경로는 변별적인 분석
언어보다 레이블로 더 많이 정의된다. §2의 쌍별 거리는 크기에 관한 단서 없이 읽어서는 안 된다.

---

## 5. 측정한 논문 12편의 내부 섹션 배분 프로필

![프로토콜별로 묶은 측정 논문 12편의 정규화된 6개 역할 본문 배분](../assets/section-profiles-ko.svg)

"평균적인 CHI 논문 분량 배분"을 지어내지 않기 위해
[section_profiles_12](measurements/nlp-analysis.json)는 **PDF로 검증한 본문
추출 12건**을 공개한 네 가지 추출 프로토콜(`A` 파일럿, `B` bbox,
`C` 2단 스팬, `D` 1단 분리 스팬)별로 엄격히 묶는다.

- **아티팩트/디자인(`P80`, `P102`, `P134`) vs. 실증(`P03`, `P98`, `P118`, `P135`):**
  실증 논문과 체계적 리뷰 논문은 추출 본문 토큰의 **54.6%–81.1%**를
  *Methods + Findings* 합계에 할애한다(`P03`: 63.8%, `P64`: 81.1%, `P98`: 64.8%, `P118`: 67.1%,
  `P135`: 60.0%, `P61`: 63.1%, `P123`: 54.6%; `P64`의 수치는 Analysis/Results를 합친
  스팬 때문에 부풀려져 있다). 반면 형성적 연구를 앞세운 아티팩트 `P134`는 43.9%다. 대조적으로 `P134`는 분량을 Formative(`18.3%`),
  System(`25.6%`), Usability/Accessibility(`25.6%`)에 나누고, `P102`는 `25.1%`를
  아티팩트 디자인에, `20.5%`를 Discussion/Closing에 할애하며, `P80`은 `61.0%`를
  기능/응용/구현에 쓰고 독립된 Method 섹션이 전혀 없다.
- **개념 논문(`P07`, `P09`):** `P09`는 현재주의(presentism) 진단과
  역사적 접점(`§§2–3`)에 `25.7%`, 역사주의적 감수성 구축(`§4`)에 `51.0%`를 투입하며
  Methods/Findings 섹션이 전혀 없다. `P07`(Protocol A가 `Remaining argument`와
  `Conclusion`을 합침)은 `72.1%`를 핵심 개념 논증에 쓴다.
- **통합이 여전히 타당하지 않은 이유:** 추출 경계는 프로토콜
  A–D에 걸쳐 의도적으로 다르다(예를 들어 Protocol D는 본문 표, 캡션, 각주를 추출
  스팬 안에 두면서 분리된 문자 오프셋으로 머리말/꼬리말을 잘라 내고, Protocol A는
  숫자 대괄호를 제거한다). 위의 각 행은 **국소적인 구조 참조 사례**로 다루며,
  결코 규범적 할당량으로 다루지 않는다([word-budgets.ko.md](../skills/hci-academic-writing/references/word-budgets.ko.md)).

---

## 5b. 구조 지도 20개의 섹션 골격 코딩

![기능적 역할로 코딩한 S01–S20의 최상위 섹션 골격](../assets/structure-spines-ko.svg)

어휘가 아니라 아키텍처를 비교하기 위해, 각 지도의 *Actual hierarchy*에 기록된
최상위 섹션을 일곱 가지 역할(Opening, Literature, Method,
Artifact/concept, Findings, Discussion, Conclusion)로 코딩해
[spines.json](structure-maps/spines.json)에 담고,
[analyze_structure_spines.py](../scripts/analyze_structure_spines.py)로 비교했다
([structure-spines.json](measurements/structure-spines.json)). 코딩은 단일 분석자가
AI의 도움을 받아 수행했으며, 각 규칙을 입력 파일에 적어 두어 수정할 수 있게 했다.

- **최상위 골격은 수렴한다.** 지도 20개 중 6개(S04, S05, S11, S16, S17, S20)가 단순한
  O-L-M-F-D-C 골격으로 수렴한다. 이들은 실증, 사회기술적,
  역사적, 비판적 리뷰, 툴킷 리뷰 패밀리에서 나왔다. 이 골격까지의 평균 거리는
  0.20이다.
- **패밀리는 최상위 골격을 예측하지 못한다.** 평균 정규화 편집 거리는
  패밀리 내부 0.28, 패밀리 간 0.30이다(순열
  `p = 0.3316`, 순열 9999회). 스킬이 기대는 대비, 즉 형성적 연구 우선
  대 기능 우선 아티팩트, 산문형 대 포트폴리오형 RtD, 생애주기형 대 비판적 리뷰는
  주로 하위 섹션과 문단 수준에 있다. 그래서 지도는 네 수준을 기록한다.
- **이탈은 구체적이다.** 지도 9/20에서 기여 대상이 모든 방법 섹션보다
  앞선다. S08, S10, S15, S19에는 방법 섹션이 없고,
  S02, S08, S09, S13, S19에는 연구 결과(findings) 섹션이 없으며, S06, S08에는 독립된 문헌
  섹션이 없다. 가장 크게 이탈하는 것은 짧은 비판 에세이 `S08`(O-A-D), 비교
  개념 에세이 `S19`(O-L-A-C), 참여형 인프라 기술 `S09`이다.

[흐름 아틀라스](../assets/contribution-flows-ko.svg)([영어](../assets/contribution-flows-en.svg))는
각 지도의 하위 섹션 수준 논증 경로를 보여 주며, `scripts/assets/build_flow_atlas.py`가
[flows.json](structure-maps/flows.json)으로 압축한다. 위의 제목 골격을
보완하는 자료다.

**활용.** O-L-M-F-D-C 수렴은 이 지도들의 제목에 대한 기술로 다루고,
단순 골격이 선호된다는 근거로 다루지 않는다. 같은 제목 안에 서로 다른 의존 관계
순서가 담기기 때문이다. 아키텍처를 고를 때는 최상위 레이블보다 관련 지도의
하위 섹션 수준 의존 관계를 비교한다.

---

## 5c. 스킬이 실제로 인용하는 분석 논문

![경로별 스킬 인용 분석 노트 비율, 가장 많이 인용된 논문, 인용되지 않은 노트](../assets/evidence-usage-ko.svg)

[analyze_evidence_usage.py](../scripts/analyze_evidence_usage.py)
([evidence-usage.json](measurements/evidence-usage.json))는 설치된 스킬의 Markdown 파일 19개에서
논문 ID를 검색한다. 설계상 모든 논문을 나열하는 `corpus-index.md`는 제외한다.

- **포괄 범위.** 분석 논문 128편 중 89편이 하나 이상의 스킬 파일에서 인용되고,
  39편은 한 번도 인용되지 않는다. 인용된 ID 중 `corpus.json`에 없는 것은 없다.
- **큰 경로일수록 비율상 덜 쓰인다.** 아티팩트 노트의 인용률은
  57%(17/30), 정성 노트는
  56%(14/25)인 반면, 디자인은 91%,
  자원은 100%다. 인용되지 않은 아티팩트·정성 노트 24편은
  패밀리 내부 대비를 더 확보할 때 우선 살펴볼 후보군이다.
- **수상이 선택을 좌우하지 않는다.** 수상이 검증된 논문의 인용률은
  69%, 미검증 논문은 70%로, 수상은 탐색의 길잡이일 뿐
  증거가 아니라는 기여 규칙과 일치한다.
- **인용은 집중되지 않고 분산되어 있다.** 가장 많이 인용된 논문 10편이
  파일 인용 190건의 19%를 차지한다(지니 계수 0.46). 가장 많이 인용된 `P03`과 `P64`는
  주로 길이 측정 사례로 인용된다.

## 5d. 75개 분석 노트의 서론 무브 순서

![서론 해부: 무브 전이, 기여 집단별 무브 출현율, 코딩한 서론 다섯 편](../assets/intro-anatomy-ko.svg)

영어판: [intro-anatomy-en.svg](../assets/intro-anatomy-en.svg).

[intro-moves.json](structure-maps/intro-moves.json)은 순서가 있는 서론 무브를 세 개 이상
기술한 모든 노트(128편 중 75편)의 서론을 Swales의 CARS 모델에서 차용한
열 가지 무브로 코딩한다. 영역/중요성(H), 선행 연구(P), 공백/문제(G), 질문/목표(Q),
논문의 대응(R), 입장/범위(S), 방법 예고(M), 연구 결과 예고(F),
기여 문장(C), 로드맵(O)이다. 코딩 15건은 구조 지도의 Introduction 행도
사용한다. [analyze_intro_moves.py](../scripts/analyze_intro_moves.py)가
[intro-moves.json](measurements/intro-moves.json)을 생성한다.

- **거의 불변인 두 규칙.** 노트가 공백과 논문의 대응을 모두 기록한 경우, 공백이
  먼저 오는 비율은 38/38이다. 기여 문장을 기록한 경우, 그 문장이 서론을
  닫는(선택적 로드맵 앞) 비율은 35/38이다. 75편 중 55편은 영역이나
  중요성으로 시작하고 14편은 곧바로 문제로 시작한다.
- **템플릿은 없다.** 서론 75편은 압축한 순서 기준으로 59가지 서로 다른 순서를 따른다. 가장 흔한
  영역 → 공백 → 대응 순서도 8편에 그친다.
- **달라지는 것은 예고다.** 방법 또는 연구 결과 예고는 실증 서론의 69%에
  나타나지만 시스템/자원 서론에서는 25%에 그친다. 시스템/자원 서론은 대신 대응을 명시하고
  (85%) 질문은 전혀 제시하지 않는다(0%). 리뷰와 방법 논문은 입장이나 범위를 가장 자주 밝힌다
  (40%). 레이블 순열 검정에서는 방법 예고(p = 0.0023), 대응(p = 0.0184),
  연구 결과 예고(p = 0.0338), 입장(p = 0.0439)이 집단 간에 다른 것으로 나타난다. 이는
  11–29편 규모 집단에 대한 보정하지 않은 검정 열 개의 결과다.

**읽기의 한계.** 코드는 모든 논문을 새로 읽은 결과가 아니라 노트가 각 서론에 대해 말하는 바를
기술한다. 서론을 느슨하게 기술한 노트는 제외했으므로 더 정돈된 서론이 유리했을
수 있다. 공백이 대응보다 앞선다는 규칙성은 부분적으로 코딩 체계의 결과다.
대응을 먼저 소개하고 나중에 문제화하는 경우(P44)에는 G가 아예 없다. 분석자 한 명이
모든 논문을 코딩했다.

**활용.** [sections.ko.md](../skills/hci-academic-writing/references/sections.ko.md)는 이제 두
규칙성과 기여에 따라 달라지는 예고를 일반적인 용어로 서술하되, 따라야 할
순서로 바꾸지는 않는다.

---

## 5e. 골격, 흐름, 서론에 대한 AI 간 코더 간 신뢰도(Cohen's κ)

`spines.json`, `flows.json`, `intro-moves.json`은 원래 단일 AI
코더(Claude Opus 5.5)가 만들었으므로, 독립적인 블라인드 제2 AI 코더(Gemini 4 Carbon High)가
기존 JSON 파일 세 개를 전혀 읽지 않은 채 원본 `S01–S20` 지도(생성된 `Flow at a glance` 블록은 제거)와
`P01–P135` 분석 노트 128편 전체를 다시 코딩했다
([second-coder.json](structure-maps/second-coder.json);
[analyze_intercoder_reliability.py](../scripts/analyze_intercoder_reliability.py) →
[intercoder-reliability.json](measurements/intercoder-reliability.json)). 기존 1차 코딩은
덮어쓰지 않았다. **인식론적 경계:** 이는 두 AI 모델 간 코드북 일관성을 측정한 것이며,
인간 평정자 간 타당화가 **아니다**.

| 층위와 단위 | 지표 | 관찰 일치율($P_o$) | Cohen's κ (95% CI) | 실질적 시사점 |
|---|---|---:|---:|---|
| **골격**(`S01–S20` 전체 최상위 섹션 `150`개) | 7개 역할 다중 클래스 κ | `96.7%` (`145/150`) | **`0.961`** (`[0.927, 0.995]`) | 섹션 수 `20/20` 동일, 압축 골격 `17/20` 동일(평균 편집 거리 `0.041`). 불일치 5건 중 4건은 RtD(`S02`, `S13`의 `A` vs `F`)에 있다. 같은 6개 지도가 `OLMFDC`와 일치하며, 패밀리 `p = 0.369`. |
| **흐름 — 고정 노드**(`flows.json`의 레이블 없는 단계 `106`개) | 7개 역할 다중 클래스 κ | `95.3%` (`101/106`) | **`0.940`** (`[0.890, 0.991]`) | 주어진 압축 단계에 붙이는 역할 레이블은 매우 안정적이다(경계 불일치 `5`건: RtD `A/F`, 공백 `L/O`, 모델 `A/D`). |
| **흐름 — 처음부터 끝까지 압축**(지도 `20`개 × 역할 `7`개 = 셀 `140`개) | 역할 존재 이진 κ | `79.3%` (`111/140`) | **`0.574`** (`[0.443, 0.705]`) | 마무리 역할은 `19/20`에서 일치하지만(`κ = 0.487`), 시작 역할은 갈린다(`κ = 0.000`, `3/20`). 코더 1은 4–6단계 요약 `17/20`에서 `Opening (O)`을 생략했고 코더 2는 `20/20`에 `O`를 포함했기 때문이다(앞의 `O`를 제거하면 압축 편집 거리가 `0.286`에서 `0.158`로 줄어든다). 흐름이 편집적 요약임을 확인해 준다. |
| **서론 무브 — 노트 포함 여부**(코퍼스 노트 `128`편) | 적격성(순서 있는 무브 `≥3`개) κ | `60.9%` (`78/128`) | **`0.066`** (`[-0.006, 0.138]`) | 코더 2는 코더 1의 노트 `75/75` 전부를 적격으로 판단했고, 서술형 산문 속에 순서 있는 무브를 담은 **노트 50편을 추가로** 적격으로 판단했다(총 `125/128`, 예: `P01`, `P05`, `P08`, `P09`). 코더 1의 더 엄격한 암묵적 선별 기준이 드러난다. |
| **서론 무브 — 무브 존재 여부**(공유 노트 `75`편 × 무브 `10`개 = 셀 `750`개) | 통합 이진 κ | `83.2%` (`624/750`) | **`0.668`** (`[0.617, 0.720]`) | 명시적인 `Q`(`0.813`), `R`(`0.645`), `P`(`0.626`), `H`(`0.591`)에서 가장 높다. 시작 무브 10개 클래스 `κ = 0.651`(`65/75`), 마무리 무브 `κ = 0.378`(`42/75`), 평균 순서 편집 거리 `0.311`. |

**§5d의 규칙성은 제2 AI 코더와 더 넓은 125편 풀에서도 유지되는가?** 그렇다. 다만 경계가 조금
느슨해진다. 공백이 첫 대응보다 앞서는 비율은 공유 노트 75편에서 **`95.3%`(`41/43`)**,
적격 노트 125편 전체에서 **`93.2%`(`69/74`)**이다(코더 1은 `100%` `38/38`). 기여
문장이 서론을 닫는(선택적 로드맵 앞) 비율은 **`89.3%`(`50/56`)**와
**`91.5%`(`75/82`)**이다(코더 1은 `92.1%` `35/38`). 압축 순서는 여전히 매우 다양하며(`73/75`와
`116/125`), 실증 논문은 시스템/자원 논문보다 방법이나 연구 결과를 대략 `37–40`퍼센트포인트 더
자주 예고한다(`n = 75`에서 `89.7%` vs. `50.0%`, `n = 125`에서 `85.7%` vs. `48.6%`).

---

## 6. 초안 작성 스킬과의 직접 연결 및 재현성

위 분석은 스킬을 위한 기술적 맥락이다. 아래 항목 중 1, 3, 4, 5번만
이번 개정에서 스킬 번들에 가한 수정에 해당하며, NLP 출력 중 어느 것도
초안 작성 보조 도구로서 행동 테스트를 거치지 않았다.

1. **IMRaD에 갇히지 않는 빠른 아키텍처 선택:** [architectures.ko.md](../skills/hci-academic-writing/references/architectures.ko.md)는
   **20행 빠른 아키텍처 선택표(Quick Architecture Selector)**(`S01–S20`)를 패밀리 내부
   대비와 함께 제시해, 초안이 엉뚱한 경로의 구조를 모방하지 않고 자신의 지식 주장에 맞는
   의존 관계를 고르게 한다.
2. **경로별 어휘와 주장 규율:** [routes/](../skills/hci-academic-writing/references/routes/)는
   이미 경로별 약속(예: `artifact`의 메커니즘/기능 vs. `review`의
   구성 개념 조화)을 주장 범위 점검과 짝지어 둔다. 로그 오즈 용어는 이와
   대체로 일치하지만 해당 파일을 수정하는 데 쓰지는 않았다.
3. **균형 잡힌 길이 인식:** [word-budgets.ko.md](../skills/hci-academic-writing/references/word-budgets.ko.md)는
   PDF로 검증한 배분 12건을 형식 간 통합에 대한 명시적 경고와 짝짓는다.
4. **선택적 초안 전 시각 청사진:** `Produce an actionable outline` 항목에서
   [architectures.ko.md](../skills/hci-academic-writing/references/architectures.ko.md)는
   에이전트가 간결한 의존 관계 다이어그램(작업 노트 안의 Mermaid 또는 화살표 줄)을
   출력하도록 허용한다. 이 다이어그램은 산문을 확장하기 전에 계획한 각 섹션의 지식 산출물,
   전제 조건 간선, 미해결 `HCI-TODO[evidence]` 공백을 매핑한다.
5. **템플릿 없는 서론 순서:** [sections.ko.md](../skills/hci-academic-writing/references/sections.ko.md)는
   §5d를 요약한다. 대응 전에 공백, 마지막에 기여 문장, 그리고 기여에 따라 달라지는
   예고를 제시하면서 기존의 조정 가능한 순서를 유지한다.
6. **스킬 밖의 개요 비교와 대화형 아틀라스:** [compare_outline.py](../scripts/compare_outline.py)는
   원고의 `\section`과 IEEE VGTC `\firstsection` 제목을 읽고, `\appendix`,
   `\backmatter`나 참고문헌 명령에서 멈추며, O/L/M/A/F/D/C 역할을 추론하고 가장 가까운
   `S01–S20` 지도를 흐름 및 순서 차이와 함께 나열한다. [docs/atlas.html](../docs/atlas.html)은
   같은 매처를 흐름, 골격, 서론, 노트 128편 전체에 걸친 이중 언어 필터와 함께
   제공한다. 둘 다 저장소 도구이며 설치되는 스킬의 일부가 아니다.
   [arXiv 원고 56편에 대한 검증](../docs/outline-validation.ko.md): 제목 인식 실패율은 2.5%(튜닝 3/121)와
   7.0%(미관측 18/258; 중첩 루트 `2611.39986`에 `--project-dir`를 쓰면 6.8%)이다.
   원고가 있는 매핑된 논문 다섯 편에서 역할 38/38이 단일 분석자 AI 골격 코딩(`spines.json`)과
   일치한다(오류 검토 후의 표본 내 결과).

모든 수치와 그림을 로컬에서 재현하려면 다음을 실행한다(PDF 해시 점검에는 `.local/papers/` PDF가
필요하며, 노트/JSON/SVG/HTML은 오프라인으로 검증된다).

```sh
python3 scripts/measure_single_column_sections.py --check research/measurements/single-column-sections.json
python3 scripts/analyze_corpus_nlp.py --check research/measurements/nlp-analysis.json
python3 scripts/analyze_structure_spines.py --check research/measurements/structure-spines.json
python3 scripts/analyze_evidence_usage.py --check research/measurements/evidence-usage.json
python3 scripts/assets/build_analysis_visuals.py --check
python3 scripts/analyze_intro_moves.py --check research/measurements/intro-moves.json
python3 scripts/assets/build_flow_atlas.py --check
python3 scripts/assets/build_intro_anatomy.py --check
python3 scripts/analyze_intercoder_reliability.py --check research/measurements/intercoder-reliability.json
python3 scripts/assets/build_interactive_atlas.py --check
```

---

## 7. 시각적 논문 구조화 청사진과 개념적 시스템 설계

![원자료 근거에서 감사를 거친 개요까지, 기여 우선 HCI 구조화 청사진](../assets/paper-structuring-flow-ko.svg)

코퍼스 연구 결과(`S01–S20`, 경로 어휘 8종, 가드레일 모티프)를
실용적인 시각적 워크플로로 옮기면 서로 연결된 네 단계가 드러난다.

1. **근거와 주장 접수:** 확보한 코드, 전사본, 로그, 그림의 목록을 만들고,
   일차적 지식 기여를 방법, 학회·저널 레이블, 원고
   형식과 분리하며, 공백은 `% HCI-TODO[evidence]`로 명시한다.
2. **의존 관계 관문:** 이후의 주장이 성립하려면 독자가 무엇을 먼저 이해해야 하는지
   묻는다(`S01–S20` 의존 관계 표에 근거한다. §4의 `dependency_first_order` 키워드 탐침은
   노트를 기술할 뿐, 원본 논문이 의존 관계로 순서를 정당화하는 빈도를 기술하지 않는다).
3. **조건부 골격 선택(`S01–S20`):** 주장에 맞는 출발 골격을 고르거나
   섞는다(예: 기능 우선 `S01`, 형성적 연구 우선 `S03`, 순차적 제거
   `S15`, 산문형/사변적 RtD `S13/S14`, 비교 개념 `S19`, 조화된 방법
   리뷰 `S18/S20`).
4. **4수준 계획과 검증:** 섹션, 하위 섹션 질문,
   문단의 주장–근거 단위, 문장 간 연결을 함께 설계하고, **스왑 테스트(Swap Test)**,
   **주장–근거 대장(Claim–Evidence Ledger)**, `latex_audit.py --todos`로 뒷받침한다.

### 향후 시각적 구조화 도구를 위한 개념적 아키텍처(개념만 제시)

이 정적 스킬 저장소를 나중에 대화형 저술 인터페이스와 짝짓는다면
(여기서는 런타임 앱을 만들지 않는다), 코퍼스 인프라가 이미 세 가지 자연스러운
구성 요소를 정의하고 있다.

1. **주장·근거 그래프 캔버스:** 저자가 원자료 아티팩트/연구 노드를 캔버스로 끌어다 놓으면
   캔버스는 경로에 무관한 의존 관계 간선(`A → B: why A before B`)을 강제하고,
   간선이 없는 자료에 의존할 때마다 경고하며 미해결 `HCI-TODO` 앵커를 내보낸다.
2. **실시간 스왑 테스트·참조 검사기:** 블록 순서를 바꾸면 전제 조건 의존 관계가
   어떻게 깨지거나 중복되는지 자동으로 미리 보여 주고, 관련 모범
   대비 골격(`S01–S20`)과 통합하지 않은 12편의 역할 분포(`Protocols A–D`)를
   고정 목표 비율이 아니라 순전히 해석적 참조로만 표시한다.
3. **LaTeX 왕복 지도(`latex_audit.py` 연결):** 작업 중인 프로젝트에서 `\section`/`\subsection`
   계층, `\input` 트리, `% HCI-TODO[category]` 개수, 참고문헌 키를 파싱해
   `.tex` 파일과 직접 동기화된 최신 아키텍처 다이어그램을 렌더링한다.

실제 산출물을 **이식 가능한 일반 텍스트 스킬과 재현 가능한 정적
SVG/JSON 묶음**으로 유지하면 웹 서버, 상태 동기화 부담, 섣부른 UI 고착 없이
Claude Code, Codex, Antigravity 전반의 호환성을 지킬 수 있다.
