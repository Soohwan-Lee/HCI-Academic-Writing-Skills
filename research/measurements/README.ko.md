<sub>[English](README.md) · **한국어**</sub>

# 길이 측정: 의도적으로 작고 범위를 명시한 측정

[counts.json](counts.json)에는 **두 편**의 PDF에 대한 재현 가능한 측정값이 들어 있다.
저장소 루트에서 `python3 scripts/measure_corpus.py /path/to/reviewed/pdfs`를 실행한다.
이 스크립트는 코퍼스(corpus) SHA-256을 확인하고, 지정된 앞부분(frontmatter)과 머리글을 제거하며,
합자(ligature)를 정규화하고, 줄 끝 하이픈을 이어 붙이고, 숫자 인용 괄호를 제거한 뒤
정규식 토큰을 센다. Poppler `pdftotext`가 필요하다.

이 값은 제목, 캡션, 그림·표 레이블, 숫자, 인용문을 포함한 **추출 본문 추정치**다.
산문만 센 값도, ACM 공식 단어 수도, 과학적 품질의 측정도 아니다. P07의 서론에는
본문이 이어지기 전에 배치된 캡션이 포함되어 있다. 나머지 주요 섹션은 단 순서 때문에
경계를 정하기 어려워 의도적으로 합산했다. P03의 확장된 개인차 분석에는 그림·표 텍스트가
포함된다. 이 비율을 8,000단어 원고에 기계적으로 적용하지 말아야 한다.

| 논문 | 추출 본문 | 서론 | 관련 연구 |
|---|---:|---:|---:|
| P03, 실증 실험 | 9,307 | 1,157 / 12.43% | 965 / 10.37% |
| P07, 개념적 프레임워크 | 7,009 | 597 / 8.52% | 1,358 / 19.38% |

이 대비는 단일한 보편적 분량 배분이 왜 섣부른지를 보여 준다.
기여(contribution) 유형 간 차이를 추정하는 것은 **아니다**.

## 시각적으로 검증한 산문 문단 부분집합
P03: PDF p.2의 연속된 완결 서론 문단 다섯 개(문단 2–6). 토큰 수는 **99, 147, 119, 36, 146**이다.
P07: PDF p.1의 처음 세 서론 문단, 토큰 수 **77, 131, 101**. 합계 n=8, 논문 두 편,
도입 섹션에 한정된다. 이는 연속된 편의 부분집합이지 무작위 표본이 아니다.
36토큰짜리 P03 문단은 제안하는 방향을 진술하고, 인접 문단이 이론적 근거를 제공한다.
짧은 길이는 특정한 논증적 역할을 수행한다.

범위나 개별 수치는 이 여덟 문단만을 기술한다. "HCI 문단은 X단어여야 한다"는 주장,
백분위 차트, AI 산문 탐지기를 뒷받침하지 않는다. 분석 노트(analysis note)에 실린 문장 역할
예시는 교육 목적으로 선택한 것이며, 이 길이 측정과는 별개의 표본이다.

P02 p.6과 P05 p.2에서도 PDF 읽기 순서 오류가 발견되어 자동 길이 요약에서 제외했다.
코퍼스 전체의 섹션·문단 측정, 산문과 캡션의 분리, 원본 소스 단어 수와의 비교는
향후 검증 과제로 남아 있다. 검토하지 않은 정밀해 보이는 수치의 큰 집합보다
작고 투명한 측정이 낫다.

## 사용 가능한 모든 측정 재실행

읽기 전용 검사기는 어느 작업 디렉터리에서든 실행할 수 있다.

```sh
python3 scripts/verify_measurements.py .local/papers
python3 scripts/verify_measurements.py .local/papers --json
```

예시의 경로는 저장소 루트를 기준으로 한다. Python 표준 라이브러리와
Poppler `pdftotext`가 필요하다. 검사기는 PDF를 내려받거나 파일을 수정하지 않으며,
비공개 발췌 캐시를 쓰지 않고 원문 산문을 출력하지 않는다. PDF가 없거나 버전이
일치하지 않으면 검증에 실패한다. 종료 코드: 0은 모든 레코드 통과, 1은 레코드 실패,
2는 입력·스키마·도구 수준 오류로 완전한 실행이 불가능함을 뜻한다. JSON 보고서에는
레코드 식별자와 검증 상태, 그리고 수치·검사 이름만 담긴다.

재실행 범위는 위의 두 파일럿 논문과 함께
[systems-paragraphs.json](systems-paragraphs.json),
[social-paragraphs.json](social-paragraphs.json),
[design-paragraphs.json](design-paragraphs.json)에 각각 선택된 여덟 문단이며, 합계 **14편 논문의 32개 문단**이다.
이들은 여러 기여 유형에 걸친 목적 표집 예시일 뿐 무작위 표본이 아니다. 기존 파일럿
섹션 수치는 더 넓은 추출 본문 정의를 유지하며, 새 파일들은 선택된 산문 문단만 측정한다.
정규화 방식도 다르다. 파일럿 수치는 숫자 인용 괄호를 제거하지만 문단 JSON 수치는
인용 숫자를 포함한다. 이들을 서로 바꿔 쓸 수 있는 언어학적 단어 수로 합산하지 말아야 한다.

파일럿의 경우 재실행은 `measure_corpus.py`의 검토된 경계 명세를 재사용하되
파일을 쓰는 진입점은 호출하지 않는다. PDF 해시, 초록·본문·섹션 토큰 수, 섹션 비율,
여덟 문단의 토큰 수를 검증한다. 새 파일 세 개에 대해서는 PDF 해시, 정규화된 페이지 해시,
문자 구간(사이에 끼어든 머리글을 제외하는 다중 구간 포함), 문단 해시, 시작 위치 표지,
토큰 수를 검증한다. 검사기는 두 가지 선택자 스키마와 과거의 이중 이스케이프 정규식 문자열을
내부에서 변환하며, 원본 레코드는 그대로 보존한다.

**자동화하지 않은 항목:** 문장 수, 문단의 시각적 완결성, 산문 대 캡션 판단,
수사적 역할, 대표성. 저장된 시각 확인 플래그는 원래 분석자의 검토를 기록할 뿐이며,
재실행이 시각 검토를 다시 수행하지는 않는다. 해시가 일치하면 추출의 동일성이 증명될 뿐,
선택한 경계나 해석이 옳다는 것이 증명되지는 않는다. Poppler 버전이 바뀌면 추출 결과가
달라져 정당하게 재실행이 실패할 수 있다. 근거를 갱신하기 전에 원인을 조사해야 한다.

2026-10-30 로컬 재실행에서 검토된 PDF를 대상으로 **26개 레코드**(파일럿 논문 레코드 2개와
개별 기록된 문단 24개)가 모두 통과했다. 파일럿의 여덟 문단은 두 레코드 안에 포함된다.
임시 로컬 픽스처에서 토큰 수와 PDF 해시를 의도적으로 변조한 경우는 거부되었으며,
공개된 측정값은 수정되지 않았다.

## 추가 및 단일 단 본문·섹션 예시

완전한 추출 본문·섹션 부분집합은 이제 **열두 편**이다. 위의 두 파일럿 예시, 아래의 앞서 추가된
다섯 편, 그리고 [single-column-sections.json](single-column-sections.json)에 담긴 단일 단 추가분 다섯 편(`P09`,
`P118`, `P123`, `P134`, `P135`)이다. 32문단·14편 부분집합은 변하지 않았다. 이 값들은 추출 추정치이며,
산문만 센 원고 단어 수나 학회·저널(venue) 간 비교 가능한 통계가 아니다. 128개 분석 전체에 대한
분포는 측정하지 않았다.

| 논문 | 추출 본문 토큰 | 주요 섹션 수 | 추출 방식 |
|---|---:|---:|---|
| P98-accessible-collaboration | 11,697 | 6 | PDF 경계 상자(bounding box) |
| P102-dance-physicalisations | 11,780 | 9 | PDF 경계 상자(bounding box) |
| P61-accessibility-review | 11,363 | 6 | 명시적 정규화 텍스트 구간 |
| P64-typing | 8,514 | 5 | 명시적 정규화 텍스트 구간 |
| P80-inform | 6,938 | 6 | 명시적 정규화 텍스트 구간 |

[실증 레코드](empirical-sections.json)는 제목, 인용문, 캡션, 표·그림 텍스트, 숫자 인용을 유지하고,
앞부분·감사의 글·참고문헌·부록을 제외하며, 줄 끝 하이픈을 이어 붙이지 않는다. 좌표와
주요 섹션의 시작·끝은 AI 분석자가 렌더링된 페이지에서 검토했다. 떠 있는 캡션은
기하학적으로 배정했다. [추가 레코드](additional-sections.json)는 명시적 선택자와 해시를 공개한다.
P64는 서로 끼어든 인접 섹션을 합산했고, P80은 Introduction + Contributions + Related Work를 합산했다.
P61의 서론 관련 각주는 추출된 관련 연구 구간에 들어간다. 이런 차이 때문에 원시 수치를
단일한 언어학적 척도로 합산해서는 안 된다. 스크립트는 소스 해시를 확인하지만,
재실행이 원래의 시각적 경계 판단을 독립적으로 검증하지는 않는다.

```sh
python3 scripts/measure_empirical_sections.py .local/papers
python3 scripts/measure_additional_sections.py .local/papers --check research/measurements/additional-sections.json
```

첫 번째 명령은 파일을 쓰지 않고 JSON을 출력하므로 실증 레코드와 비교한다.
두 번째 명령은 생성된 메타데이터 전체를 저장된 레코드와 비교한다. 두 명령 모두
2026-10-30에 성공적으로 재실행되었다. 비공개 PDF는 의도적으로 배포하지 않으므로,
재실행 전에 기록된 소스 버전을 구해야 한다. Poppler 변경으로 추출이 달라질 수 있으며,
이 경우 레코드를 무작정 교체하지 말고 조사해야 한다.

### 단일 단 프로토콜 (P09, P118, P123, P134, P135)

[단일 단 레코드](single-column-sections.json)는 정규화된 `pdftotext` 구간과
[research/corpus.json](../corpus.json)에 대조해 검증한 서로소 페이지 선택자를 사용해,
개념적, 정성적 민족지, 체계적 문헌 리뷰, 보조 시스템, 정량 노동 감사 성격의 단일 단 PDF로
본문·섹션 측정을 확장한다.

| 논문 | 학회·저널과 기여 경로 | 추출 본문 토큰 | 주요 섹션 수 | 추출 방식 |
|---|---|---:|---:|---|
| P09-historicism | CSCW 2021 · 개념적 | 7,438 | 5 | 서로소 정규화 텍스트 구간 |
| P118-plant-care | DIS 2025 (OSF v1) · 정성 | 9,802 | 6 | 서로소 정규화 텍스트 구간 |
| P123-digital-legacy | CSCW 2023 · 리뷰 | 13,029 | 6 | 서로소 정규화 텍스트 구간 |
| P134-chart4blind | IUI 2024 (arXiv v2) · 아티팩트 | 7,003 | 8 | 서로소 정규화 텍스트 구간 |
| P135-invisible-labor | CSCW 2021 (arXiv v1) · 정량 | 12,419 | 6 | 서로소 정규화 텍스트 구간 |

```sh
python3 scripts/measure_single_column_sections.py --check research/measurements/single-column-sections.json
```

다섯 레코드 모두 페이지별 서로소 문자 오프셋으로 상단·하단 반복 머리글, 바닥글, 페이지 번호,
앞부분, 감사의 글, 참고문헌을 잘라낸다(`pdftotext`가 페이지 번호나 저자 머리글을 `2 BACKGROUND`,
`3.2 Field Study`, `5.4 Limitations` 또는 하위 그림 레이블 사이에 끼워 넣는 곳에서는 분할 구간을 포함한다).
[single-column-sections.json](single-column-sections.json)의 경계 관련 단서를 유지하고,
포함된 표, 캡션, 각주를 고려하지 않은 채 네 가지 추출 프로토콜(`counts.json`, `empirical-sections.json`,
`additional-sections.json`, `single-column-sections.json`)을 합산하지 말아야 한다.
128개 노트 NLP 분석과 함께 보는 정규화된 6개 역할 시각 비교는 [nlp-analysis.json](nlp-analysis.json)과
[NLP 분석 보고서](../analysis-report.ko.md)를 참고한다.

## 파생 분석 (원본 논문의 측정이 아님)

- [nlp-analysis.json](nlp-analysis.json)에는 이제 `robustness`가 포함된다. 순열 기준선을 둔 하나씩 빼기(leave-one-out)
  기여 경로(route) 복원, 경로 레이블 제거(ablation), 부트스트랩 구간을 붙인 크기 중립적 노트 쌍 유사도,
  레이블을 제거한 로그 오즈(log-odds) 용어가 들어 있다.
- [structure-spines.json](structure-spines.json)은 [../structure-maps/spines.json](../structure-maps/spines.json)에 있는
  `S01–S20` 최상위 섹션에 대한 단일 분석자의 역할 코딩을 비교한다.
- [evidence-usage.json](evidence-usage.json)은 스킬 파일이 어떤 분석 논문을 인용하는지 매핑한다.
- [intro-moves.json](intro-moves.json)은 [../structure-maps/intro-moves.json](../structure-maps/intro-moves.json)에서
  75개 노트로부터 코딩한 서론 무브(move) 순서를 기술한다.
- [intercoder-reliability.json](intercoder-reliability.json)은 손대지 않은 1차 코딩(`spines.json`, `flows.json`, `intro-moves.json`)과
  독립적인 블라인드 AI 2차 코더([../structure-maps/second-coder.json](../structure-maps/second-coder.json)) 사이의
  AI 대 AI Cohen's κ를 계산한다. 이는 두 AI 모델 간 코드북 일관성을 시험할 뿐, 인간 평가자 간 신뢰도(reliability)가 아니다.

이 자료들은 분석 노트, 코딩된 지도, 스킬 번들을 기술한다. PDF 측정을 추가하지 않으며,
학회·저널별 빈도나 글쓰기 목표로 읽어서는 안 된다.
