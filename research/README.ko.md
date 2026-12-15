<sub>[English](README.md) · **한국어**</sub>

# 연구 코퍼스와 근거 기반

이 디렉터리에는 **HCI Academic Writing Skills**의 바탕이 되는 목적 표집(purposive) 교육용 아카이브가 들어 있습니다. **전문(full-text) 수사 분석 노트 128편**, **4수준 구조 지도(structure map) 20개(`S01–S20`)**, 표준 라이브러리만으로 재현할 수 있는 측정값, 그리고 논문 간 종합 문서로 구성됩니다.

> **인식론적 범위:** 이 자료는 AI의 도움을 받아 분석하고 통합 과정에서 검토한 목적 표집 교육용 모음입니다. 서로 대비되는 HCI 논증 패턴과 분석 노트가 강조하는 바를 기록할 뿐, SIGCHI 학회·저널(venue)의 **대표 표본이 아니며** 섹션 비율이나 문단 길이를 규범으로 확립하지도 않습니다.

## 핵심 보고서

| 파일 | 내용 |
|---|---|
| [analysis-report.ko.md](analysis-report.ko.md) | 정량 NLP, 구조 골격(spine) 거리, 근거 활용, 서론 무브(move) 문법, AI 간 Cohen's κ 신뢰도, 4단계 구조화 청사진 |
| [synthesis.ko.md](synthesis.ko.md) | 기여 경로(route) 전반과 패밀리 내부 대비(`S01–S20`)에 걸친 논문 간 수사 종합 |
| [corpus.ko.md](corpus.ko.md) · [corpus.json](corpus.json) | 논문 128편 전체의 마스터 목록: 학회·저널, 기여 경로, 방법, DOI, 수상 검증 상태 |

## 구조화된 데이터셋과 하위 폴더

| 폴더 | 내용 |
|---|---|
| [analyses/](analyses/) | 개별 전문 수사 노트 128편(`P01`–`P135`, 폐기된 ID 제외) |
| [structure-maps/](structure-maps/README.ko.md) | 4수준 구조 지도 20개(`S01–S20`)와 `spines.json`, `flows.json`, `intro-moves.json`, 블라인드 AI 제2 코더 주석(`second-coder.json`) |
| [measurements/](measurements/README.ko.md) | 재현 가능한 JSON 출력(`nlp-analysis.json`, `structure-spines.json`, `intro-moves.json`, `evidence-usage.json`, `intercoder-reliability.json`, 그리고 프로토콜 A–D에 걸친 본문/섹션 측정 12건과 문단 측정 32건) |
| [methodology/](methodology/) | 읽기·측정 프로토콜([protocol.ko.md](methodology/protocol.ko.md)), 포괄 범위 감사([coverage-audit.ko.md](methodology/coverage-audit.ko.md)), 수상 검증([award-verification.ko.md](methodology/award-verification.ko.md)) |
| [acquisition/](acquisition/) | 2026년 10월 코퍼스 확장 당시의 후보 대기열과 배치 수집 기록 |

## 관련 진입점

- **대화형 오프라인 탐색기:** [docs/atlas.html](../docs/atlas.html)
- **기여별 글쓰기 가이드:** [skills/hci-academic-writing/references/routes/](../skills/hci-academic-writing/references/routes/)
- **문서 색인:** [docs/README.ko.md](../docs/README.ko.md)
