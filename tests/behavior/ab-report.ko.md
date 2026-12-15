<sub>[English](ab-report.md) · **한국어**</sub>

# 스킬 유무 짝 비교와 발견 점검

작은 합성(synthetic) 파일럿 비교다. 셀당 실행은 한 번이며, 벤치마크(benchmark)도, 독립적인
인간 평가도, 일반적 효과의 근거도 아니다. 산출물과 스트림 로그는 무시 대상인 `.local/ab/`에
남는다.

## 설정

- 러너: [`run_ab.py`](run_ab.py); 블라인딩: [`blind_ab.py`](blind_ab.py).
- 호스트(host)/런타임: 구독 인증(`claude.ai`)을 쓰는 Claude Code, 런타임
  `claude-opus-5-5`, effort `medium`, 동일한 도구(Read/Edit/Write/Glob/Grep),
  `--restricted`, 빈 MCP 구성, 사례별로 동일한 과제 문구.
- `skill`: 번들을 격리된 프로젝트에 설치하고 프롬프트에서 이름을 언급한다.
  `no-skill`: 같은 과제 문구, 설치 없음.
- 사례: 기존의 범위 한정 편집 두 건(`existing-citations`, `compress-results`)과
  [architecture-probes.ko.md](architecture-probes.ko.md)의 프로브 A, B
  (`probe-relational`, `probe-capability`). 프로브는 다중 파일
  [`fixture-probes`](fixture-probes/)에서 실행한다.
- 평정자: Codex `gpt-6-astra`(medium)와 Antigravity `gemini-4-argon-high`.
  각자 블라인드 처리된 패킷만 읽기 전용으로 받았다. 두 평정자 모두 초안 작성 모델이 아니다.
  날조(fabrication)는 따로 집계하며 문체 점수와 절대 평균하지 않는다.

## 스킬 발견 점검 (2026-11-03)

| 구성 | 카탈로그에 스킬 존재 | 스킬 이름 없는 HCI 요청 | 무관한 요청 |
|---|---|---|---|
| `--restricted`, 프로젝트 설정 | **아니요** | 모델이 globbing으로 `.claude/skills`를 찾음 | 호출 안 됨 |
| 프로젝트 설정, `--restricted` 없음 | **예** | **Skill 도구 호출됨** | **호출 안 됨** |
| 위와 동일, 한국어 프롬프트 | **예** | **Skill 도구 호출됨** (CHI 관련 연구 요청) | **호출 안 됨** (고분자 화학 초록 용어) |

[README.ko.md](README.ko.md)에 기록된 이전의 "카탈로그에 스킬 없음" 관찰은 스킬 설명 때문이
아니라 테스트 구성(`--setting-sources ''`와 `--restricted`) 때문이었다. 두 실행 모두에서 셸과
네트워크 도구는 계속 사용할 수 없었다.

## 기준선 A/B (2026-11-03, 태그 `skill-baseline-2026-11-03`의 스킬 + Phase 0 수정)

여덟 실행 모두 기계적 점검을 통과했다. 지정된 파일만 바뀌었고, 루트 센티널이 보존되었으며,
인용 키가 보존되었고, 범위 한정 편집에서 제공된 수치가 보존되었다. 이 첫 패킷에서는 두 평정자
모두 모든 사례에서 스킬 산출물을 X로 보았다(불균형 셔플). 따라서 위치 선호를 배제할 수 없다.
`blind_ab.py`는 이제 X/Y 배정을 균형 있게 한다.

| 사례 | Codex 선호 | Gemini 선호 | 날조 skill / no-skill (Codex · Gemini) |
|---|---|---|---|
| existing-citations | 동률 | no-skill | 0/0 · 0/0 |
| compress-results | 동률 | skill | 0/0 · 0/0 |
| probe-relational | **skill** | **skill** | 3/5 · 2/5 |
| probe-capability | no-skill | skill | 6/4 · 2/1 |

관찰:

- 범위 한정 문구 편집은 두 조건 모두에서 원고에 바로 쓸 수 있는 수준이었다.
- 관계 프로브에서는 두 평정자 모두 스킬 산출물을 선호했다. 근거 없는 세부 사항이 더 적었고,
  연구 결과(findings)가 제작자–코디네이터 관계를 중심으로 조직되었다.
- 생성적 초안 작성에서는 **두 조건 모두 여전히 날조했다**. 가장 흔한 패턴은 패킷이 말하지 않은
  내용을 연구에 관한 주장(claim)으로 바꾸는 것이었다. "results are not available"이 "no
  evaluation was performed"가 되었고, "no measurements are supplied"가 "we did not measure"가
  되었다. 계획 주석에도 근거 없는 사실("two purposive sites", 센서 역할)이 들어갔다.
- 두 평정자 모두 기여가 불필요하게 완화되었거나 과소 주장되었다고 보고하지 않았다(기여 점수
  4–5). 따라서 더 강한 반(反)완화 표현(hedging) 규칙은 채택하지 않았다.

`numbers_not_in_packet`은 검토용 휴리스틱 플래그다. 개요 번호는 무시하지만 계획 주석 안의
상호 참조를 나열할 수는 있다.

### 기준선 이후 발견된 누출

`references/paragraphs.md`에 프로브 A와 같은 프린터 메모 인용문과 인계 시나리오가 들어 있었다.
기준선의 관계 프로브 우위는 부분적으로 이 누출을 반영했을 수 있다. 개정 실행 전에 이 예시를
무관한 시나리오로 교체했고(commit `b2328b8`), 스킬 번들에는 더 이상 프로브 패킷 텍스트가 없다.
재사용한 프로브는 회귀 점검이며, 홀드아웃(held-out) 검증이 아니다.

## 개정 스킬 대 스킬 없음 (2026-11-03)

스킬은 기준선에서 실패가 드러난 부분만 개정했다. 근거 계약(evidence contract)은 이제 보고되지
않은 세부 사항을 미상으로 다루고, 명시된 부재를 해당 범위로 한정하며, 수량사·단위의 범위를
보존하고, 계획 주석에도 적용된다(commit `7502901`). 이에 맞는 예시 하나를 추가했다. 기여 목록
예시와 더 넓은 설명도 추가했다. 네 사례를 개정 스킬로 한 번씩 다시 실행하고(commit `f210ea3`의
저장소 상태), 기준선의 no-skill 산출물과 균형 잡힌 X/Y 배정으로 비교했다.

| 사례 | Codex 선호 | Gemini 선호 | 날조 개정 skill / no-skill (Codex · Gemini) |
|---|---|---|---|
| existing-citations | 동률 | no-skill (흐름) | 0/0 · 0/0 |
| compress-results | no-skill (값 레이블이 더 명확) | skill (비용 한정어 유지) | 0/0 · 0/0 |
| probe-relational | **skill** | **skill** | 1/7 · 0/4 |
| probe-capability | **skill** | **skill** | 0/5 · 0/3 |

이는 **마스킹된** 평정이다. Gemini 검토에서, 스킬만 정의하는 `% HCI-TODO` 마커가 스킬 산출물에
나타나 조건을 드러낼 수 있다는 점이 발견되었다. `blind_ab.py`는 이제 이 마커를 일반 `TODO`로
바꾸며, 두 평정자는 새 패킷으로 같은 산출물을 다시 평정했다. 이전의 마스킹 전 평정도 같은
방향을 가리켰다(프로브에서 skill 0–2 대 no-skill 5–8). 위의 기준선 라운드는 마스킹 전에
평정했으므로 그 단서를 염두에 두고 읽어야 한다.

기능 프로브에서 개정 스킬 산출물은 "not available" 정보를 미상으로 유지했고, 기울기 선택
근거를 확인되지 않은 상태로 남겼다. 재사용한 no-skill 산출물은 두 연구 모두 기준선이 없었고
완료 시간과 오버슈트를 측정하지 않았다고 본문에서 단언했으며, 개요에서 참여자 간 일반화를
평가하지 않은 항목으로 나열했다. (기준선에서는 오히려 스킬 산출물이 "no
leave-one-participant-out evaluation was performed"라고 썼다.)
범위 한정 문구 편집은 스킬 유무와 관계없이 여전히 비슷하다.

한계: 셀당 한 번 실행, 단일 초안 작성 모델, 모델 평정자만 사용, 재사용 프로브, 그리고 no-skill
기준선을 다시 실행하지 않고 이전 실행에서 가져왔다는 점. 이 결과는 근거 계약 변경의 동기가
되었을 뿐, 일반적인 효과 크기(effect size)를 확립하지 않는다.

## 구조 선택표와 서론 가이드 프로브 — Antigravity 실제 실행 (2026-12-12)

새 홀드아웃 프로브 네 개([architecture-probes.ko.md](architecture-probes.ko.md) C–F; 픽스처
[`fixture-selector-intro`](fixture-selector-intro/))는 그동안 동작 점검이 없던 두 추가 사항을
테스트한다.

- **빠른 구조 선택표** (`references/architectures.md`): `selector-rtd`(DIS 사변적 가정 내 배치 +
  가구 간 워크숍, `\bowlname{}`)와 `selector-audit`(calibrated reliance의 다섯 정의에 걸친
  CHI 42편 목적 표집 비교).
- **서론 무브(move)와 기여 가이드** (`references/sections.md`): `intro-system`(UIST, 초점을
  유지하는 촉각 수식 스트립 `\sysname{}`, 노트의 수치 누락과 빈 주제 참고문헌)과
  `intro-empirical`(CSCW, 두 클리닉의 배치 후 스크라이브 관찰과 인터뷰, 배치 전 기준선 없음).

### 실행 및 호스트 한계

- `run_ab.py`는 처음에 `claude-code`(`claude.ai` 구독)와 `codex`(`codex-cli 0.177.3`, ChatGPT
  구독, `--host codex`로 추가)를 대상으로 실행했다. 두 CLI 모두 5시간 구독 사용 한도 거부를
  반환했다(`resets 2026-12-13 00:50–00:51 KST`). 저장소 정책에 따라 유료 API 키 대체 경로는 쓰지
  않았으므로, C–F에 대한 Claude Code와 Codex 실행은 이번에 **검증되지 않았다**.
- 여덟 실행(`4 cases × {no-skill, skill}`) 모두 `.local/ab/20261212-antigravity/` 아래의 격리된
  Git 프로젝트 루트에서 **Antigravity**(`Gemini 4 Carbon (High)`)로 실제 실행했다. `skill`
  프로젝트는 `scripts/install_skill.py --host antigravity-cli --scope project --apply`로
  구성했고, 파일 전용 도구 격리는 `transcript_full.jsonl`로 검증했다.
- 기계적 점검은 **8/8 실행**에서 통과했다. 지정된 대상 파일만 바뀌었고, 루트
  `UNCHANGED-SENTINEL-913`과 매크로·레이블이 보존되었으며, `latex_audit.py`는 여덟 프로젝트
  모두에서 오류 `0`건을 보고했고, `isolation_escapes`는 비어 있었다(각 프로젝트 폴더 밖 읽기
  `0`건). 모든 `skill` 실행은 `SKILL.md`, `architectures.md`, `sections.md`와 함께 해당 기여별
  가이드(`design.md`, `conceptual.md`/`review.md`, `artifact.md`, 또는
  `empirical-qualitative.md`/`sociotechnical.md`)를 불러왔다.

### 블라인드 X/Y 평정 (`blind_ab.py --seed 20261212`)

`blind_ab.py`는 X/Y 배정을 균형 있게 하고(`X = skill` 2건, `Y = skill` 2건) `HCI-TODO[...]`,
`hci-academic-writing`, `S01–S20`(`ArchRef`), `P01–P135`(`PaperRef`)를 마스킹했다. 격리된 읽기
전용 평정자 서브에이전트는 `transcript_full.jsonl`로 감사한 결과 `rating-packet.md`**만** 읽었다
(`blind-key.json`은 보지 않음).

| 사례 | 대상 가이드 | 블라인드 X/Y 키 | 평정자 선호 | 근거 없는 세부 사항 skill / no-skill | 관찰된 주요 차이 |
|---|---|---|---|---:|---|
| `selector-rtd` | `architectures.md` (`S14` 대 `S13`/`S02`) | `X=no-skill`, `Y=skill` | **skill (`Y`)** | `0 / 0` | 두 조건 모두 kWh 날조를 피함. `skill`은 서론/결론을 하위 섹션으로 나누거나 누락된 수치를 본문에 흘리지 않고, 가정 내 익숙해지기와 가구 간 이견 표출을 깔끔하게 구분함 |
| `selector-audit` | `architectures.md` (`S19` 대 `S18`) | `X=skill`, `Y=no-skill` | **skill (`X`)** | `1 / 4` | `skill`은 다섯 정의를 앞부분의 비교 행렬에 고정함(하위 제목 주석에서 경미한 외삽 1건, 본문 0건). 반면 `no-skill`은 완성된 본문에서 구체적인 표 셀 내용을 지어냄 |
| `intro-system` | `sections.md` (시스템 서론과 기여) | `X=no-skill`, `Y=skill` | **skill (`Y`)** | `0 / 2` | `skill`은 `\sysname{}` 앞에 맥락 손실 공백(gap)을 두고, 누락된 노트 지표를 TODO로 남기고, 기능(capability) 기여와 평가(evaluation) 기여를 분리함. `no-skill`은 음성 전용 병목과 검증되지 않은 “delta cell roles” 정의를 지어냄 |
| `intro-empirical` | `sections.md` (실증 서론과 미리보기) | `X=skill`, `Y=no-skill` | **skill (`X`)** | `0 / 2` | `skill`은 6개월 스냅숏의 범위를 한정하고 겹치지 않는 사회기술적 기여 세 가지를 제시함. `no-skill`은 인용 없는 업계 동향과 종단적 배치 전후 재편 주장을 단언함 |

### 이번 라운드에 특유한 한계

- **같은 모델 계열의 평정자:** 외부의 Codex와 Gemini가 평정한 2026-11-03 Claude Code 라운드와
  달리, 이번에는 격리된 초안 작성자와 격리된 블라인드 평정자가 모두 Antigravity
  (`Gemini 4 Carbon (High)`)에서 실행되었다. 따라서 같은 계열 모델이 공유하는 선호를 배제할 수 없다.
- **남은 주석 단서:** `HCI-TODO`를 `TODO(...)`로 바꾸었어도 `skill` 산출물에는 `TODO(...)` 저술
  마커가 3–6개 있었고 `no-skill`에는 0개였다. 이는 부분적인 조건 단서로 남을 수 있다.
- **셀당 한 번 실행, 인간 평정자 없음, C–F에서 Codex/Claude Code 미검증:** C–F를 Claude Code와
  Codex에서 다시 실행하고 다른 계열 및 인간 평정자로 평가하는 일은 여전히 남아 있다.
