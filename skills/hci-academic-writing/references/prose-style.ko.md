<sub>[English](prose-style.md) · **한국어**</sub>

# 담백하고 읽기 쉬운 학술 문장과 AI 특유 말투 피하기

좋은 HCI 논문 문장은 담백하고 구체적이며, 처음 읽을 때 바로 이해됩니다. CHI, CSCW,
UIST, DIS, IUI의 심사자와 독자는 서로 다른 세부 분야 출신이며 마감에 쫓기며 원고를
검토하는 경우가 많습니다. 부풀린 수식어, 인위적인 대구, 겹겹이 쌓인 추상명사는
학술적으로 보이게 하기보다 논증을 가립니다.

원고를 초안으로 쓰거나 문장을 다듬을 때 [문단과 문장의 흐름](paragraphs.ko.md)과
함께 이 가이드를 참고합니다. 이 문서는 서로 반대편에 있는 두 가지 실패, 즉 **장황하고
그럴싸한 AI·LLM 특유의 말투**(특히 Claude 출력에서 도드라지는 습관 포함)와 **지나치게
난해하거나 방어적인 논문체**를 함께 바로잡는 데 초점을 둡니다.

![담백한 학술 문장 대 AI·Claude 기본 말투: 흔히 걸리는 5가지 문체 패턴, 직접적인 학술 표현 대안, 제출 전 5단계 문체 점검](figures/prose-craft-ko.svg)

## 실증 연구가 보여 주는 것과 편집 원칙의 구분

경험적 언어 연구 결과와 편집 휴리스틱은 구분해서 다룹니다.

- **LLM 학술 문체에 관한 실증 코퍼스 연구:**
  - Kobak 등(*Science Advances* 2025, [DOI 10.1126/sciadv.adt3813](https://doi.org/10.1126/sciadv.adt3813))은
    1,500만 편이 넘는 의생명 초록에서 2022년 이후 특정 문체적 "과잉 어휘(excess words)"
    (*delves, underscores, showcasing, crucial, meticulous, interplay, landscape*)가
    급증했음을 보였으며, 후속 전문(full-text) 분석에서는 Discussion 같은 해석 섹션에서
    변화가 가장 컸습니다.
  - Liang 등(*Nature Human Behaviour* 2025, [DOI 10.1038/s41562-025-02273-8](https://doi.org/10.1038/s41562-025-02273-8))은
    2022년 이후 LLM 수정 흔적이 컴퓨터과학(CS) 논문에서 가장 가파르게 늘었음을 보고했습니다.
  - Reinhart 등(*PNAS* 2025, [DOI 10.1073/pnas.2422455122](https://doi.org/10.1073/pnas.2422455122))은
    Biber의 문법 분석 틀을 적용해, 지시 조정(instruction-tuned)을 거친 LLM이 인간의
    문체 유연성에서 체계적으로 벗어나며 **현재분사절(`-ing` 수식구)**을 인간 대비 약
    2–5배, **명사화(nominalization)**를 약 1.5–2배 더 자주 쓴다는 점을 밝혔습니다.
  - Juzek & Ward(COLING / ECML-PKDD 2025)는 LLM의 어휘 과장을 선호 정렬(RLHF/DPO)과
    연결 지었습니다. 평가 작업자가 격조 있어 보이는 어휘를 선호하는 경향이 현장 연구자의
    문체 기준과 어긋난다는 지적입니다.
- **커뮤니티·모델별 관찰 패턴(편집 휴리스틱이며 학회 출현율 측정치가 아님):**
  - 위키백과의 *Signs of AI writing*(`WP:AISIGNS`)과 Claude 출력에 대한 편집 분석
    ("Claudespeak")은 이분법적 부정 대구, 빈 중요성 예고, 절제된 척하는 "마법 부사",
    극적인 콜론 반전, 기계적인 양비론 완화구 같은 반복 구문 습관을 지목합니다.
  - 사람이 쓴 수상 논문에도 따라 해서는 안 되는 홍보성 문구가 들어 있을 수 있습니다.
    [P25, UI X-Ray](https://doi.org/10.1145/3025171.3025190)([코퍼스 색인](corpus-index.ko.md) 참고)는
    탄탄한 워크플로 논증을 갖추고 있지만 반복되는 홍보성 형용사와 과도한 생산성 주장을
    담고 있어, 절제된 수정이라면 덜어내야 할 사례입니다.
- **담백한 학술 글쓰기 원칙:** Joseph Williams(*Style: Toward Clarity and Grace*)와
  Helen Sword(*Stylish Academic Writing*)가 강조하듯, 명료함은 실제 행위자를 주어에
  두고, 실제 동작을 구체적 동사로 쓰며, 추상 레이블보다 구체적 설명을 먼저 제시하고,
  문장이 맡은 역할에 맞게 호흡을 조절할 때 생깁니다.

**이 가이드를 기계적인 금지어 목록(blacklist)으로 쓰지 마십시오.** 수동태, 엠대시(`—`),
`not only ... but also` 대조, 세 항목 병렬 모두 실제 분석 역할을 수행할 때는 올바른
선택일 수 있습니다. 판단 기준은 "AI 탐지기를 피할 수 있는가?"가 아니라 **"이 표현이
구체적인 메커니즘, 행위자, 대조, 경계를 말하고 있는가, 아니면 그럴싸해 보이려고 문장을
치장하고 있는가?"**입니다.

## 잘 쓰인 학술 논문 문체 vs. AI·Claude 기본 말투 비교

| 영역 | AI / Claude 기본 습관 | 잘 쓰인 HCI 학술 문체 | 독자·심사자에게 중요한 이유 |
|---|---|---|---|
| **섹션 도입** | 거창한 시대 선언: *"In today's rapidly evolving landscape of AI-assisted work..."* | 논문이 실제로 다루는 구체적 현상, 긴장, 질문으로 곧장 진입 | 심사자는 첫 쪽에서 겉도는 에세이가 아니라 실제 문제를 찾음 |
| **대조 프레이밍** | 연극적 이분법: *"It is not merely a usability issue; it is a fundamental shift in..."* | 무엇이 어떻게 다른지 직접 서술: *"The breakdown stemmed from handoff timing rather than interface layout"* | 허수아비 대조는 설득력 있어 보이지만 실제 근거를 흐림 |
| **메커니즘 설명** | 추상명사 나열 + 모호한 동사: *"The operationalization of rationale externalization fosters alignment"* | 구체적 주체와 평이한 동사: *"Showing each member's rationale before voting let others see where views diverged"* | 타 세부 분야 독자도 한 번에 작동 원리를 이해함 |
| **문장 마무리** | 분사구문(`-ing`) 의미 꼬리 달기: *"...thereby highlighting the crucial importance of transparent design"* | 사실 서술이 끝나면 문장을 닫고, 다음 논리 단계는 별도 문장으로 서술 | 덧붙인 `-ing` 구가 근거 없는 일반화를 슬쩍 끼워 넣음 |
| **어휘와 부사** | 부풀린 유행어와 "마법 부사": *quietly, deeply, genuinely, crucially, delve, foster, leverage, nuanced, robust* | 근거에 맞는 담백하고 정확한 단어: *show, examine, use, support, vary, narrow, specific* | 구체적 동사가 관찰·해석·추측의 경계를 지켜 줌 |
| **완화와 한계 서술** | 기계적 완충구(*"That said,"* *"It is worth noting"*) 또는 안 한 실험을 다 늘어놓는 방어적 나열 | 뒷받침되는 발견을 먼저 밝히고, 해석을 바꾸는 핵심 경계만 바로 옆에 배치 | 사과문처럼 쪼그라들지 않으면서 주장의 정직성을 유지함 |
| **문장 호흡과 리듬** | 비슷한 길이의 중장문 나열, 극적인 콜론 반전(*"The catch: ..."*), 엠대시 반복 | 내용에 따른 자연스러운 길이 변화; 콜론은 극적 반전이 아니라 목록·정의·예시 도입에 사용 | 꾸밈없는 호흡이 기술·실증 디테일을 또렷하게 드러냄 |
| **목록과 서식** | 줄글 대신 `**굵은 소제목:** 요약` 불릿 나열 | 연결된 산문 문단 중심; 불릿은 기여 목록·설계 요구사항·과업 등 진짜 열거에만 사용 | 학회 논문은 발표 슬라이드가 아니라 연결된 논증 산문으로 읽힘 |

## 걸러내거나 고쳐 써야 할 Claude·LLM 특유의 구문 습관

특히 Claude 계열 모델은 공손하고 사색적인 "편집자 에세이" 어조로 흐르기 쉽습니다.
대화창에서는 매끄럽게 읽히지만 ACM 논문에서는 작위적이고 장황하게 보입니다. 아래 구문
습관을 집중적으로 점검하십시오.

| 패턴 (AI / Claude 특유 습관) | 학술 문장을 약화시키는 이유 | 담백한 학술 대체 방식 |
|---|---|---|
| **이분법적 부정 대구(Contrastive binary)**<br>`Not just X, but Y` · `It is not merely X; it is Y` · `The question isn't X; it's Y` · `No longer just X, but a shift toward Y` | `Y`를 심오해 보이게 하려고 얕은 허수아비(`X`)를 세우며, 여러 문단에 반복되면 패턴이 즉시 드러남 | `Y`를 직접 말합니다. 선행 문헌에 실제 오해가 있다면 출처를 밝히고 구체적 차이를 적습니다: *"Prior work treats X as A [cite]; our observations point to B."* |
| **빈 중요성 예고·목 가다듬기**<br>`It is worth noting that...` · `It is important to recognize...` · `This matters because...` · `Crucially, ...` · `Notably, ...` · `Raises an important question...` | 왜 중요한지 보여 주는 대신 중요하다고 선언만 하며 단어 수를 낭비함 | 앞머리를 지우고 주장이나 질문 자체로 시작합니다. 중요성은 결과와 맥락이 드러내게 둡니다. |
| **절제된 척하는 "마법 부사"와 감정 패딩**<br>`quietly` · `deeply` · `genuinely` · `fundamentally` · `structurally` · `strikingly` · `resonates` · `load-bearing` | 잡지·칼럼 어조를 빌려 정보 추가 없이 무게감만 연출함 | 부사를 지우거나 구체적 속성으로 바꿉니다: *"gradually changed over six months"*, *"central to the claim"*, *"affected three of the four workflows"*. |
| **분사구문(`-ing`) 의미 부여 꼬리**<br>`..., highlighting the importance of ...` · `..., thereby fostering ...` · `..., underscoring the need for ...` · `..., paving the way for ...` · `..., offering valuable insights into ...` | LLM이 인간 대비 2–5배 과다 사용(Reinhart et al., 2025); 관찰된 사실 끝에 검증되지 않은 함의를 붙임 | 새 사실이 없다면 꼬리를 자릅니다. 근거 있는 함의라면 보정된 동사를 써서 별도 문장으로 씁니다(*"These accounts suggest..."*). |
| **게으른 `in doing so` / `by doing so` 연결**<br>`The tool hid scores, in doing so empowering users to...` | 한 행위와 검증되지 않은 효과를 한 긴 문장에 억지로 묶음 | 두 문장으로 나누거나, 근거가 있을 때만 직접적 수단·인과 동사를 씁니다: *"Hiding scores prevented early anchoring."* |
| **극적인 콜론·단문 반전**<br>`The result: ...` · `The catch: ...` · `The takeaway: ...` · `The tension: ...` | 뉴스레터·블로그식 연출이며 공식 HCI 산문에서는 연극적으로 보임 | 완전한 절로 차분히 씁니다: *"However, this speed gain came with higher reported effort."* |
| **기계적 양비론·완충구**<br>`That said, ...` · `That being said, ...` · `On the one hand... on the other hand...` · `It is a delicate balance...` · `Whether considering X or Y...` | 각 결과가 일어나는 조건을 밝히는 대신 중립적인 척만 함 | 실제 조건과 트레이드오프를 적습니다: *"In routine cases X held, whereas under time pressure Y occurred."* |
| **강박적인 섹션 마무리 요약**<br>`Taken together, these findings...` · `Overall, our work demonstrates...` · `Looking ahead, ...` | 매 하위섹션 끝 문장을 중복 요약으로 채움 | 실제 논증 전환이 일어날 때만 구체적 종합 지점, 남은 긴장, 다음 섹션으로의 연결로 닫습니다. |
| **세 항목 강박(Rule of three)과 허위 범위**<br>`clear, robust, and actionable` · `from everyday routines to global systems` | 세 개를 맞추려 유의어를 덧대거나 시적 표현으로 실제 범위를 부풀림 | 뜻이 분명히 다른 항목만 남깁니다(한두 개가 더 강할 때가 많습니다). 실제 연구에서 관찰한 양 끝을 적습니다. |
| **엠대시(`—`) 남발과 굵은 소제목 불릿 벽**<br>한 문단에 여러 번 `—` 삽입; 일반 산문을 `**주제:** ...` 불릿으로 변환 | 구문을 잘게 쪼개거나 논증을 발표 요약표처럼 만듦 | 쉼표·괄호·별도 문장을 쓰고, 병렬 열거가 아닌 한 연결된 산문 문단을 유지합니다. |

## 부풀린 AI 어휘("과잉 어휘") → 담백하고 정확한 대안

아래 단어를 무조건 치환하지 마십시오. 더 평이하고 정확한 단어가 필요한지, 아니면 아예
구절 전체를 덜어내는 편이 나은지 문맥에서 판단합니다.

| 범주 | 자주 부풀려지는 AI 표현 | 담백하고 구체적인 학술 대안 |
|---|---|---|
| **동사 (분석·탐구)** | *delve into, unpack, shed light on, elucidate, illuminate, explore the nuances of* | *examine, analyze, test, compare, trace, explain, measure, ask* |
| **동사 (중요성·효과)** | *underscore, highlight(기본값 남용), showcase, foster, harness, leverage, catalyze, empower, streamline, revolutionize, transform, bridge the gap, pave the way* | *show, indicate, use, rely on, support, enable, reduce, shorten, connect, address* (또는 실제 메커니즘 명명) |
| **동사 (문제 대응)** | *navigate (complexities), grapple with, wrestle with, mitigate(모호할 때)* | *manage, handle, work around, respond to, reduce, limit, avoid* |
| **형용사** | *crucial, pivotal, paramount, robust(통계·시스템 외), nuanced, multifaceted, intricate, comprehensive, holistic, seamless, intuitive(미검증), transformative, compelling, vibrant* | *central, necessary, specific, varied, two-part, complete(범위 명시), reliable(지표 동반), direct* — 또는 형용사를 빼고 속성을 직접 기술 |
| **추상명사** | *landscape, tapestry, paradigm, interplay, realm, testament, myriad, plethora, ecosystem(모호할 때), trajectory(비유적일 때)* | *literature, field, relation, interaction, pattern, range, set, sequence* — 또는 구체적 대상을 직접 명명 |

## 쉽게 풀어쓴 담백한 학술 문장 쓰기

AI 습관을 덜어내는 것만으로는 충분하지 않습니다. 추상명사를 한 문장에 몰아넣거나
지나치게 방어적으로 써도 논문은 읽기 어려워집니다. 다음 다섯 가지 습관이 엄밀함을
해치지 않으면서 가독성을 높입니다.

1. **실제 행위자를 주어에, 실제 동작을 동사에 둡니다.**
   사람·시스템·연구가 수행한 일을 추상 "좀비 명사"(*implementation, utilization,
   facilitation, operationalization, contextualization*) 속에 가두지 않습니다.
   - 답답한 문장: *"The facilitation of asynchronous feedback review resulted in an improvement in coordination."*
   - 쉽게 푼 문장: *"Asynchronous feedback review helped editors coordinate revisions."* (인과 동사는 근거가 뒷받침할 때만 사용)
2. **세 단어 이상 겹친 명사 덩어리를 풉니다.**
   영어는 명사를 길게 붙이기 쉬워(*"collaborative rationale-sharing workflow interface
   design"*) 독자가 뒤에서 앞으로 거슬러 읽게 만듭니다. 짧은 전치사구나 관계절로 풉니다:
   *"an interface for sharing rationales during group review."*
3. **전문용어는 먼저 평이하게 설명한 뒤 같은 이름으로 유지합니다.**
   정확한 학술 용어(*affordance, latency, articulation work, ecological validity*)는
   한 번 정의한 뒤 모호한 동의어로 바꾸지 말고 일관되게 유지합니다. 새로운 메커니즘을
   소개할 때는 짧은 레이블이나 약어를 붙이기 전에 한 문장으로 일상적 작동 방식을 먼저
   설명합니다.
4. **빈 군더더기 구절을 줄입니다.**
   - `in order to` → `to`
   - `due to the fact that` / `given the fact that` → `because`
   - `for the purpose of` → `to` / `for`
   - `with respect to` / `in terms of` → `for` / `about` / `in` (또는 문장 재구성)
   - `a significant number of` → 정확한 수(`11 of 18`) 또는 `many` / `several` (통계적 유의성이 아닌 맥락에서 *significant* 남용 금지)
   - `exhibited a tendency to` → `tended to`
   - `played a pivotal role in enabling` → `enabled` / `allowed`
5. **한 문장에 한 가지 초점을 두고 호흡을 자연스럽게 바꿉니다.**
   한 문장에는 보통 주절 하나와 전환 하나(조건·대조·이유)를 담고, 겹겹의 단서 뒤에
   분사구문 요약까지 덧붙이지 않습니다. 10–15단어의 간결한 주장 문장과 20–30단어의
   근거·설명 문장을 추론에 맞게 자연스럽게 섞습니다.

## HCI 논증 기능(Move)별 담백한 학술 표현 모음

고정 템플릿이 아니라 어조 보정용 참고 예시입니다. 동사와 범위는 반드시 제공된 근거에
맞춥니다.

- **거창한 서두 없이 문제 열기:**
  - *"When [actors] do [task], [concrete breakdown occurs]."*
  - *"Existing [tools/accounts] assume [assumption]. In [setting], however, [what breaks]."*
  - *"Most work on [topic] focuses on [X]; less attention has gone to how [Y] works when [condition]."* (인용 근거가 있을 때만 사용)
- **선행 연구 위치 잡기와 대조:**
  - *"We build on [Author]'s account of [X] [cite], extending it to [specific condition]."*
  - *"Whereas [Author] examined [X], our study focuses on [Y]."*
  - *"These systems automate [X], but they leave [specific step] to manual inspection."*
  - *"Two strands of work inform this question: [strand A] and [strand B]."*
- **시스템·방법·메커니즘을 쉽게 설명하기:**
  - *"[System] takes [input], computes [operation], and displays [output]."*
  - *"We chose [method/design] so that we could compare [A] and [B] under [condition]."*
  - *"To isolate [factor], we held [other factor] constant across trials."*
- **관찰과 참여자 진술 보고하기:**
  - *"Participants described [feature] as [characterization] (P3, P7)."*
  - *"Across the [N] sessions, [pattern] occurred most often when [condition]."*
  - *"In contrast to [Group A], [Group B] relied on [practice]."*
  - *"Time on task was shorter in [Condition A] (Mdn = X) than in [Condition B] (Mdn = Y), while reported effort rose."*
- **허세 없이 메커니즘 해석하기:**
  - *"One explanation for this pattern is that [mechanism]."*
  - *"These accounts point to a tension between [A] and [B]."*
  - *"This pattern fits [prior explanation] [cite], though [alternative] remains possible."*
  - *"We interpret [practice] as a way to manage [constraint] rather than as [simpler reading]."*
- **방어적이지 않으면서 깔끔하게 한계·범위 밝히기:**
  - *"Our data speak to [what was observed] rather than [what was not]."*
  - *"Because participants used [system] in a single [duration] session, these findings capture initial use rather than sustained adoption."*
  - *"Whether this trade-off persists in [other setting] remains an open question."*
  - *"We treat [proposed design] as a direction motivated by these accounts, not a tested remedy."*

## 가상 대조 수정 예시 (동일한 근거, 더 담백하고 명료한 문체)

**전부 훈련용 가상 예시입니다. 이 시나리오, 수치, 결과를 실제 원고에 넣지 마십시오.**

### 1. Claude·AI 특유의 과장과 구문 습관 걷어내기

*가정한 제공 근거:* 두 게임 포럼의 자원봉사 운영자 14명 인터뷰에서 운영자들은 게시글
삭제 사유를 작성했지만, 작성자는 보통 이의신청 양식을 열어야만 그 설명을 볼 수 있었다.
작성자 행동이나 이의신청률 측정치는 제공되지 않았다.

- **수정 전 (AI/Claude 기본 말투):** *"In today's rapidly evolving landscape of online
  community governance, moderation transparency plays a pivotal role in fostering trust.
  It is worth noting that our findings reveal something deeper: removal notices are not
  merely administrative records; they are a quietly load-bearing mechanism for fairness.
  Crucially, while moderators craft careful explanations, posters rarely encounter them
  unless they initiate an appeal—thereby underscoring a profound disconnect in workflow
  design. The takeaway: platforms must fundamentally reimagine how transparency resonates
  with everyday users, paving the way for more equitable digital spaces."*
- **수정 후 (담백한 학술 문체):** *"Across interviews with 14 volunteer moderators on
  two gaming forums, moderators wrote explanations whenever they removed a post. Yet
  posters typically saw those explanations only if they opened an appeal form. Because
  delivery was tied to the appeal workflow, explanations written for everyday clarity
  reached members only during a dispute. These accounts suggest that transparency in
  moderation depends on when explanations are surfaced, not only on whether moderators
  write them."*

거창한 서두, `"It is worth noting"`, `"not merely ...; they are"`, `"quietly
load-bearing"`, `"Crucially"`, `"—thereby underscoring"`, `"The takeaway:"`,
`"fundamentally reimagine"`, `"resonates"`, `"paving the way"`를 모두 덜어냈습니다.
제공된 사실은 하나도 빠지지 않았고, 마지막 문장이 구체적 개념 대조를 차분히 밝힙니다.

### 2. 난해한 명사화와 전문어 덩어리 풀어쓰기

*가정한 제공 근거:* 프로토타입(`\sysname{}`)은 스프레드시트 수식 의존 관계를 트리로
파싱하고, 시각장애 사용자가 탐색 단축키를 누를 때 활성 셀 커서를 옮기지 않고 중첩
단계마다 서로 다른 음높이 소리를 들려준다.

- **수정 전 (답답한 명사화 문체):** *"The operationalization of non-visual
  formula-dependency inspection in \sysname{} is achieved through the hierarchical
  tree-based decomposition of cell-reference structures, facilitating the auditory
  externalization of nesting-depth differentiation via pitch-mapped acoustic cues upon
  shortcut invocation without cursor focus displacement."*
- **수정 후 (쉽게 풀어쓴 학술 문체):** *"\sysname{} helps blind users inspect
  spreadsheet formulas without leaving the active cell. When a user presses the
  inspection shortcut, the prototype parses the formula's cell references into a
  dependency tree and maps each nesting level to a distinct audio tone. Moving through
  the tree lets the user trace how a value is calculated while keeping keyboard focus
  on the original cell."*

42단어짜리 명사화 한 문장을 구체적 주어(`\sysname{}`, `the user`, `the prototype`)와
정확한 동사(`parses`, `maps`, `trace`)를 갖춘 읽기 쉬운 세 문장으로 풀었습니다. 기술
세부는 그대로 유지됩니다.

### 3. 지나치게 방어적인 "면책조항 나열체" 고치기

*가정한 제공 근거:* 초보 분석가 20명을 대상으로 한 15분 실험실 이상 탐지 과업에서 두
대시보드 레이아웃을 비교했다. 참여자들은 레이아웃 B에서 더 빨리 이상을 찾았고(중앙값
4.2분 vs. 6.1분), 정확도 차이는 통계적으로 유의하지 않았다($p = .38$). 장기 사용과
숙련 분석가는 연구하지 않았다.

- **수정 전 (방어적 면책조항 나열):** *"Although our small sample of 20 novice analysts
  in a brief 15-minute controlled laboratory task does not allow us to generalize to
  expert analysts, real-world deployments, or longitudinal workflows—and while we did
  not observe a statistically significant accuracy advantage ($p = .38$), which should not
  be misconstrued as equivalence—participants did not show worse accuracy and tentatively
  appeared to locate anomalies somewhat faster with Layout B (median 4.2 min vs. 6.1
  min), though this should not be taken to imply sustained productivity gains or causal
  superiority across other analytical tasks."*
- **수정 후 (긍정적·절제된 담백한 문체):** *"In the 15-minute anomaly-detection task,
  novice analysts ($N = 20$) located anomalies faster with Layout B than with Layout A
  (median 4.2 vs. 6.1 min), while accuracy did not differ significantly ($p = .38$; the
  data do not establish equivalent accuracy). Because the study tested novices in a
  single short session, these results describe initial detection speed rather than
  expert performance or sustained use."*

발견을 평이한 영어로 먼저 밝히고, 통계적 주의와 일반화 경계를 사과조의 긴 문장이 아니라
깔끔한 두 문장에 배치했습니다.

## 원고를 돌려주기 전 5단계 문체 점검

`.tex` 산문을 쓰거나 고친 뒤 아래 다섯 가지를 짧게 확인합니다(문구만 다듬는 수정에서는
저자 주장, 인용 키, 레이블, 매크로, 수치를 그대로 보존합니다).

1. **도입과 마무리 점검:** 거창한 시대 선언(*"In recent years..."*)과 기계적 요약 꼬리
   (*"Taken together..."*, *"Looking ahead..."*, *"..., paving the way for..."*)를 지웁니다.
2. **Claude·AI 구문 습관 제거:** 반복되는 `not merely X, but Y`, `It is worth noting`,
   `That said`, `The catch:`, `quietly/deeply/crucially`, 잦은 엠대시를 직접 서술로
   고칩니다.
3. **빈 유행어를 정확한 단어로 교체:** *delve, leverage, foster, underscore, landscape,
   nuanced, robust, seamless* 자리에 더 평이한 동사나 구체적 명사를 씁니다.
4. **무거운 문장 풀기:** 40단어 이상으로 늘어진 명사화·단서 연쇄를 쪼개고, 실제 행위자를
   주어에, 실제 동작을 동사에 둡니다.
5. **명료성과 방어적 장황함의 균형 확인:** 뒷받침되는 기여가 첫 읽기에 바로 드러나는지
   확인하고, 독자의 해석을 실제로 바꾸는 경계만 남깁니다.

한국어 메모로 영어 원고를 쓸 때는 번역 과정에서 평이한 한국어 메모가 과장된 영어 유행어로
부풀려지지 않도록 [한국어 자료로 영어 원고 쓰기](korean-drafting.ko.md)도 함께 확인합니다.
