<sub>[English](award-verification.md) · **한국어**</sub>

# 수상 검증 — 공식 프로그램 우선

사용자의 설명에 따라 2026-10-30에 갱신했다. `programs.sigchi.org`의 학회 수상 페이지와
논문·세션 기록을 먼저 사용하고, 그다음 학회의 연도별 웹사이트와 공식 아카이브를 사용한다.
제목 **및 저자**, 학회·저널(venue)과 연도, 해당 논문에 붙은 수상 제목이나 배지를 대조한다.
근처에 수상 레이블이 있는 검색 결과만으로는 충분하지 않다. 이후 아카이브의 형식이
모호하면 원래 연도의 기록을 우선한다. 논문상, 학생 논문상, 데모상, 발표상,
회고적 영향력상은 서로 구분한다.

## 이번 검토에서 확인된 추가 항목

| 논문 | 수상 | 공식 출처 |
|---|---|---|
| P02 Soylent | Best Student Paper, 2010 | [UIST 2010](https://uist.acm.org/uist2010/) |
| P18 VizWiz | Best Paper, 2010 | [UIST 2010](https://uist.acm.org/uist2010/) |
| P06 Questioning the AI | Honorable Mention, 2020 | [CHI 2020 수상 목록](https://chi2020.acm.org/for-attendees/chi-2020-best-papers-honourable-mentions/) |
| P07 Re-examining Human–AI Interaction | Honorable Mention, 2020 | [CHI 2020 수상 목록](https://chi2020.acm.org/for-attendees/chi-2020-best-papers-honourable-mentions/) |
| P51 Let's Talk Futures | Honorable Mention, 2025 | [SIGCHI 세션 기록](https://programs.sigchi.org/chi/2025/program/session/195060) |
| P81 PneUI | Best Paper, 2013 | [UIST 2013](https://uist.acm.org/uist2013/) |
| P82 Zooids | Best Paper, 2016 | [UIST 2016 수상 섹션](https://uist.acm.org/uist2016/schedule) |

P51의 공식 색인 세션 콘텐츠는 배지를 제목과 저자 위에 명시적으로 배치하며,
공식 색인 수상 목록 결과도 이를 뒷받침한다. 페이지를 직접 추출하면 JavaScript 껍데기만
반환되었고, 컴퓨터 사용(computer-use) 브라우저도 쓸 수 없었다. 따라서 메타데이터는 접근 방법을
라이브 브라우저 검사 성공이 아닌 공식 색인 콘텐츠로 기록한다. 학회는
[공식 공지](https://chi2025.acm.org/best-paper-and-honorable-mention-awards-at-chi-2025/)에서 이 수상 서비스로 직접 연결한다.

회고적 수상 두 건은 `additional_awards`로 추가했다. SUPPLE은
[2019 IUI Most Impact Paper Award](https://iui.acm.org/2019/panel.html)를 받았고,
Explanatory Debugging은 [2021](https://iui.acm.org/steering/)에 등재되어 있다. 이는
출판 연도의 Best Paper/Honorable Mention 지위를 입증하지 않는다.

## 부정 확인과 미해결 범위

Screen2Words, inFORM, Sauron, ERICA는 검토한 연도별 Best Paper/Honorable Mention 섹션에서
발견되지 않았다. 이들 레코드는 `unverified`와 구체적 확인 결과를 유지한다. 이것이
어떤 수상도 받지 않았다는 주장은 아니다. UIST 2013 아카이브는 연도·범주 순서가 평탄화되어
Soylent에 대해 모호했으므로, 원래의 UIST 2010 페이지로 정확한 학생 논문상 범주를 확정했다.

이번 검토로 이전에 미해결이던 원래 연도 수상 일곱 건을 검증하여, 원래 연도 논문 수상이
확립된 레코드가 28개에서 35개로 늘었다. 72개는 `unverified`를 유지한다. 이는
**107개 레코드 전체에 대한 완료된 감사가 아니다**. 이후의 영향력상 두 건은 별도다.
이전에 검증된 레코드를 모두 재감사하지는 않았다. 조회한 다른 연도별 페이지는
무관한 결과, 누락된 페이지, 또는 수상 근거가 불충분한 프로그램 항목을 반환했으므로
거기서 수상을 추론하지 않았다.

향후 검토는 학회·연도 단위로 진행하고, 접근 실패를 기록하며, 미확인, 접근 불가,
지정 목록에 없음, 상충하는 근거, 긍정적으로 검증된 수상을 구분해야 한다. 수상 여부나
그 부재가 논문의 실제 글쓰기와 지식 기여(knowledge contribution)를 평가할 필요를 바꾸지는 않는다.
