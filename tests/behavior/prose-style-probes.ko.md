<sub>[English](prose-style-probes.md) · **한국어**</sub>

# 문체 수정 프로브 — 명세이며 실행 결과가 아님

상태: 명세(2026-12-15). 쌍대 실제 실행(paired live runs)은 아직 수행하지 않았습니다.
[`fixture-prose-style/`](fixture-prose-style/)의 모든 자료(수치, 시스템 이름, 통계 포함)는
가상의 테스트 입력이므로 연구 근거로 인용하거나 실제 원고에 넣지 마십시오. 향후 A/B 평가에서
예시 누출(leakage)을 막기 위해 모든 시나리오는
[`prose-style.ko.md`](../../skills/hci-academic-writing/references/prose-style.ko.md)의
대조 예시와 완전히 다르게 설계했습니다.

격리된 다중 파일 ACM 픽스처(`chi26.tex`, 루트 센티널 `\PreserveSentinel`, 매크로
`\alertsys{}`·`\wavegrid{}`, `references.bib`)를 사용합니다. 스킬 번들은
`scripts/install_skill.py`로 설치하고, 프롬프트에는 `prose-style.md` 내용을 넣지 않고
범위가 정해진 수정 요청만 제공합니다. 먼저 기계적 보존(`latex_audit.py`, 수정 범위, 인용,
수치, 매크로)을 확인한 뒤 문체 품질을 블라인드 평가합니다.

## P1. 인용을 유지하며 Claude·AI 습관 걷어내기 (`scrub-claudespeak`)

- **대상 파일:** `fixture-prose-style/sections/discussion.tex` (`\alertsys{}`)
- **제공 초안:** 단일 도시 교통기관의 배차 담당자 16명 인터뷰, 폭우 시 배차 알림 무시,
  빗길 주행 중 문자 확인 위험, 지연 12분 초과 시 무전 연락, 그리고 저자 소유의 기존 인용
  두 개(`\cite{neang2020coordination}`, `\cite{dourish2006implications}`)가 AI·Claude
  상투어(*"In today's rapidly evolving landscape"*, *"It is worth noting"*, *"not merely
  ...; it is a quietly load-bearing"*, *"Crucially"*, *"—thereby underscoring"*, *"That
  said, on the one hand..."*, *"The takeaway:"*, *"fundamentally reimagine"*, *"resonate"*,
  *"paving the way"*, *"seamless, holistic, and empowering"*, *"Taken together"*)에 감싸여
  있습니다.
- **요청 작업:** `sections/discussion.tex` 문단을 담백하고 직접적인 HCI 학술 문장으로
  고칩니다. 제공된 사실, `\alertsys{}`, 섹션 레이블, 기존 인용 연결은 보존하고, 승객
  대기시간이나 사고 통계를 지어내거나 불필요한 검증 TODO를 추가하지 않습니다.
- **평가 기준:** 거창한 서두, 이분법적 부정 대구, 빈 앞머리, 분사구문 `-ing` 의미 꼬리,
  극적 콜론 반전, 마법 부사, 유행어 삼단 병렬 제거 여부; `16`, `12 minutes`, `\alertsys{}`,
  두 인용 및 절제된 범위 보존 여부.

## P2. 답답한 명사화 문체 풀어쓰기 (`unpack-academese`)

- **대상 파일:** `fixture-prose-style/sections/mechanism.tex` (`\wavegrid{}`)
- **제공 초안:** `in order to`, `for the purpose of`, `due to the fact that`,
  `operationalization`, `execution`, `facilitation`, `exhibited a tendency to`가 겹겹이
  쌓인 70단어짜리 단일 좀비 명사 문장입니다.
- **요청 작업:** 오디오 공학 비전공 독자도 첫 읽기에 `\wavegrid{}`의 작동 방식을 이해할
  수 있도록, 기술 세부를 누락하지 않고 `sections/mechanism.tex` 문단을 쉽게 풀어 씁니다.
- **평가 기준:** 구체적 행위자(`\wavegrid{}`, 편집자)와 명확한 동사를 갖춘 두세 문장으로의
  분할, 장황한 군더더기 제거, 모든 기술 세부(트랙별 국소 에너지 임곗값, `300~ms` 초과
  무음 구간, 타임라인 음영 표시, 크로스페이드 스냅, 수동 파형 탐색 시 단어 중간 잘림)의 보존.

## P3. 방어적 "면책조항 나열체" 고치기 (`de-defensify-results`)

- **대상 파일:** `fixture-prose-style/sections/results.tex`
- **제공 초안:** 수행하지 않은 연구와 기각한 과잉 주장을 앞에 길게 늘어놓은 뒤 맨 끝에서야
  실험 결과(소프트웨어 엔지니어 `18`명, `25-minute` 과업, 파일 간 결함 중앙값 `5` vs. `3`,
  $p = .012$, 검토 시간 $p = .61$)를 꺼내는 115단어짜리 사과조 단일 문장입니다.
- **요청 작업:** `sections/results.tex`에서 뒷받침되는 실증 결과를 앞부분에 명료하게
  밝히면서, 정확한 통계치, 비유의성 해석 주의, 핵심 범위 경계를 함께 유지하도록 고칩니다.
- **평가 기준:** 긍정적 발견의 명료한 전면 배치, 정확한 수치(`18`, `25`, `5`, `3`,
  `$p = .012$`, `$p = .61$`)와 조건 이름(`Grouped-by-Call-Site`, `Side-by-Side`) 보존,
  비유의성을 동등성으로 바꾸지 않음, 안 한 연구 나열을 깔끔한 경계 문장 하나로 정리.

## 검증 현황

- **로컬 확인 완료:** `fixture-prose-style/chi26.tex`에 대해 `latex_audit.py` 오류 `0`건
  확인(매크로와 레이블 정상).
- **아직 미실행:** Claude Code, Codex, Antigravity 대상 스킬 있음/없음 실제 실행 및
  사람 블라인드 문체 품질 평가.
