<sub>[English](README.md) · **한국어**</sub>

# 읽기 전용 LaTeX 감사 검증

저장소 루트에서 실행한다.

```sh
python3 -m unittest discover -s tests/latex-audit -v
python3 skills/hci-academic-writing/scripts/latex_audit.py tests/latex-audit/fixtures/valid/main.tex
python3 skills/hci-academic-writing/scripts/latex_audit.py tests/latex-audit/fixtures/broken/main.tex --json
```

감사에는 Python 3.9+ 표준 라이브러리 모듈만 필요하다. 결과는 stdout으로 출력하며, 파일을 쓰거나,
컴파일하거나, 셸 명령을 실행하거나, 외부 서비스에 접속하거나, 원고 내용을 업로드하지 않는다. 종료
코드 1은 정적 오류가 발견되었다는 뜻이며, 경고만 있으면 0으로 종료한다. 인자 사용 오류는
argparse의 종료 코드 2 관례를 따른다. 경로는 `--project-dir`을 기준으로 해석하며, 기본값은 루트
파일의 상위 디렉터리이고 컴파일 작업 디렉터리와 일치해야 한다. 프로젝트 밖의 파일과 그 디렉터리
밖으로 해석되는 심볼릭 링크는 읽지 않는다.

정상 픽스처는 섹션 파일 두 개, 실제로 인용된 출판물, 참조, 마스킹된 리터럴 예시, 주석 안의 범위
한정 저술 TODO 하나를 갖춘 ACM 원고다. 지어낸 연구 결과 주장은 없다. 손상 픽스처는 누락된 파일,
include 순환, 중복 레이블, 중복 참고문헌 키, 알 수 없는 인용, 해결되지 않은 참조를 의도적으로
포함한다. 단위 테스트는 이 밖에도 변경 없음, CLI 종료 코드, BibTeX 주석과 괄호, 선택적 인용 인자,
인라인/환경 리터럴, 동적 경로, 조건문, 외부 참조, 루트 기준 include 해석, 경로 경계, 문서 종료 후
내용을 다룬다.

파서는 TeX를 확장하지 않고, 패키지를 읽지 않으며, 사용자 정의 명령을 구현하지 않고, 자동 생성
레이블을 추론하지 않으며, 조건 분기나 `includeonly`를 따르지 않고, import 패키지의 디렉터리 상태를
해석하지 않으며, BibTeX 문법 전체를 검증하지 않는다. 인식된 매크로/조건문/import 구문은 경고를
내고, 실행 상태에 따라 달라질 수 있는 오류의 등급을 낮춘다. 인식되지 않은 사용자 정의 매크로와
사용자 정의 verbatim 환경은 놓칠 수 있다. 반복된 include는 한 번만 검사하고 보고하며, 반복 확장은
모델링하지 않는다. 참고문헌의 정확성, 사실 귀속, 참조의 의미적 의도, 실제 TeX의 정확성은 별도의
검토가 필요하다. TODO 탐지는 일반 주석을 포함하지만 지원되는 리터럴 환경은 제외한다. 문서 종료
표시 뒤의 TODO는 저술 알림으로 남는다. `% HCI-TODO[category]: note` 마커는 범주와 메모와 함께
`hci_todo`로 한 번 보고된다. `--todos`(선택적으로 `--json`과 함께)는 저술 마커와 범주별 요약을
출력한다. 또한 include 문제를 나열하며, 루트나 포함된 TeX 파일을 읽을 수 없으면 1로 종료한다. 읽지
못한 파일 안의 마커는 나열할 수 없기 때문이다. 오류 0건 보고가 컴파일 성공의 증거는 아니다.

2026-10-30에 latexmk 4.86a, TeX Live 2025의 pdfTeX, acmart 2.12로 별도의 픽스처 빌드를 실행했다.
인용/참조 해석까지 완료되었고, 최종 로그에는 예상된 셸 이스케이프 비활성화 경고만 있었다. 감사
자체는 이 명령을 절대 호출하지 않는다. 픽스처 전용 빌드를 재현하려면 `.local` 아래에 출력
디렉터리를 만들고, `fixtures/valid`로 들어가 절대 출력 경로를 사용한다.

```sh
latexmk -norc -pdf -interaction=nonstopmode -halt-on-error \
  -latexoption=-no-shell-escape -outdir=/absolute/repo/.local/latex-audit main.tex
```

`-norc`는 latexmk 설정 파일 로딩을 끈다. 출력은 픽스처 디렉터리가 아니라 무시 대상인 `.local`에
두어야 한다. 이 컴파일 점검은 검토를 마친 이 픽스처에 적합한 것이며, 임의의 사용자 프로젝트를
자동으로 컴파일하라는 지시가 아니다.
