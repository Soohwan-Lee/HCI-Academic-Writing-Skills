<sub>[English](installation.md) · **한국어**</sub>

# 설치와 호스트 호환성

이 패키지는 `name`과 `description` 프런트매터를 갖춘 `SKILL.md` 파일, 상대 경로
Markdown 참조 문서, 그리고 번들된 Python 감사 스크립트로 구성됩니다. 호스트별 설정,
훅, 자격 증명, 플러그인은 필요하지 않습니다. 참조 문서와 스크립트는 함께 복사되며,
스킬을 불러오는 데 연구 코퍼스나 비공개 PDF는 필요하지 않습니다.

## 공식 설치 위치

**2026-10-30**에 공식 문서와 대조해 확인했습니다. 아래 각 디렉터리 뒤에
`hci-academic-writing/`을 붙이십시오.

| 설치 대상 호스트 | 프로젝트 디렉터리 | 개인/전역 디렉터리 |
|---|---|---|
| `codex` | `.agents/skills/` | `~/.agents/skills/` |
| `claude-code` | `.claude/skills/` | `~/.claude/skills/` |
| `antigravity-app` | `.agents/skills/` | `~/.gemini/config/skills/` |
| `antigravity-cli` | `.agents/skills/` | `~/.gemini/antigravity-cli/skills/` |
| `antigravity-ide` | `.agents/skills/` | `~/.gemini/config/skills/` |

Codex 공식 문서는 저장소용과 개인용 `.agents/skills` 위치를 명시합니다. 설치된 CLI
README를 먼저 확인했지만 스킬 탐색 경로가 나와 있지 않았고, 이 위치들은 공식 웹 문서에서
가져왔습니다. 이 설치 프로그램은 호스트가 아직 인식할 수 있는 모든 레거시 위치가 아니라
현재 문서화된 경로를 대상으로 합니다. [OpenAI: Build skills](https://learn.chatgpt.com/docs/build-skills)

Claude Code는 프로젝트용과 개인용 `.claude/skills` 번들, 그리고 `/hci-academic-writing`을
통한 명시적 호출을 문서화합니다. 로컬 파일 시스템 설치는 claude.ai 계정 동기화나
클라우드/Cowork 사용 가능 여부와는 별개입니다. 이 설치 프로그램은 로컬 파일만 관리합니다.
[Claude Code: Skills](https://code.claude.com/docs/en/skills)

Antigravity는 프로젝트 탐색용으로 `.agents/skills`를 문서화하며, App/IDE와 CLI에는 별도의
전역 위치를 둡니다. `.agent/skills` 프로젝트 경로와 IDE의 이전 경로인
`~/.gemini/antigravity/skills`도 호환 경로로 여전히 문서화되어 있지만, 설치 프로그램은 표에
있는 현재 경로에 씁니다. 하나의 전역 폴더가 모든 제품에 통한다고 가정하지 말고 실제로 쓰는
환경을 선택하십시오.
[Google Antigravity: Agent skills](https://antigravity.google/docs/skills)

Codex와 Antigravity의 프로젝트 설치는 대상 위치가 같습니다. 둘 다 설치하면 첫 복사 이후에는
내용이 동일하므로 아무 변화도 없습니다(no-op). Claude Code에는 별도의 `.claude` 사본이
필요합니다. 이후 수정 사항은 사본 간에 동기화되지 않습니다.

## 미리 보기와 설치

Python 3.9 이상이면 충분하며 서드파티 Python 패키지는 필요하지 않습니다. 이 저장소에서
실행하되, 기존 대상 프로젝트를 명시적으로 지정하십시오.

```sh
python3 scripts/install_skill.py --host codex --scope project --project-root /path/to/paper
python3 scripts/install_skill.py --host codex --scope project --project-root /path/to/paper --apply
python3 scripts/install_skill.py --host claude-code --scope project --project-root /path/to/paper --apply
python3 scripts/install_skill.py --host antigravity-ide --scope project --project-root /path/to/paper --apply
```

`--apply`가 없는 명령은 모두 시험 실행(dry run)입니다. 원본을 검증하고 충돌 여부를 확인한 뒤,
디렉터리를 만들지 않고 대상 위치만 출력합니다. 개인용으로 설치하려면 전역 범위를 명시적으로
선택하십시오.

```sh
python3 scripts/install_skill.py --host claude-code --scope global
python3 scripts/install_skill.py --host claude-code --scope global --apply
```

`--home-root /path/to/isolated/home`은 이미 존재하는 다른 홈 루트를 지정하며, 주로 테스트
픽스처나 명시적으로 관리되는 환경을 위한 옵션입니다. 환경 변수는 바꾸지 않습니다. 이 옵션이
없으면 전역 범위는 현재 사용자의 홈을 사용합니다.

설치 프로그램은 내용이 다른 기존 대상(추가 파일이 있는 경우 포함)을 거부하며, 병합하거나
덮어쓰지 않습니다. 파일 바이트와 권한 모드가 일치하는 대상이라면 멱등적으로 아무 변화도
없습니다. 업데이트된 사본을 설치하기 전에, 기존 설치본을 검토한 뒤 모든 호스트의 스킬 탐색
디렉터리 바깥으로 옮기십시오. 탐색 대상 스킬 디렉터리 안에서 백업 이름만 바꾸면 탐색 가능한
번들이 여러 개 남을 수 있으므로 백업은 다른 곳에 보관하십시오. 원본과 대상이 겹치는 경우,
심볼릭 링크로 된 경로나 항목, 특수 파일은 거부됩니다. 임시 경로가 심볼릭 링크인 시스템에서는
해석된 실제 경로를 지정하십시오. 전역 설정은 수정하지 않습니다.

복사는 대상 위치를 배타적으로 생성하고 복사된 바이트와 모드를 검증합니다. 복사에 실패하면
새로 만든 대상은 삭제되지만, 새로 만든 빈 상위 디렉터리는 남을 수 있습니다. 이 도구는 로컬
설치 프로그램이며, 다른 프로세스가 동시에 파일 시스템 경로를 바꿔치기하는 상황에 대한 보안
경계가 아닙니다. 같은 트리에 동시에 여러 설치를 실행하지 마십시오.

## 실제로 테스트한 내용

| 근거 | 상태 |
|---|---|
| 공식 `SKILL.md` 형식과 위치 | 위 호스트들에 대해 문서 확인 완료 |
| 각 프로젝트/전역 구조로 복사 | 격리된 임시 디렉터리에서 테스트 |
| 상대 링크와 번들 완전성 | 현재 모든 인라인 Markdown 파일 링크가 복사된 각 번들 안에서 해석됨 |
| 시험 실행, 멱등성, 충돌 파일, 심볼릭 링크, 경로 중첩 | 자동화 테스트 통과 |
| 실제 전역 설치 | 수행하지 않음 |
| 설치된 이 패키지의 호스트 탐색/메뉴 노출 | 이 설치 프로그램 테스트로는 검증하지 않음 |
| 각 호스트에서의 종단 간 원고 편집 | 설치 프로그램 테스트로는 확인되지 않음 |

테스트는 다음 명령으로 실행합니다.

```sh
python3 -m unittest discover -s tests/install -v
```

로컬 링크 검사기는 이 번들의 단순한 인라인 Markdown 링크와 프런트매터만 지원하며, 범용
Markdown/YAML 검증기가 아닙니다. 파일 대상은 확인하지만 제목 앵커의 유효성이나 원격 URL의
접근 가능 여부는 확인하지 않습니다. 번들된 LaTeX 감사 도구는 Python을 사용하며, 원고를 따로
컴파일하려면 사용자의 TeX 도구 체인이 필요합니다.

설치 후에는 대상 프로젝트에서 새 호스트 세션을 시작해 사용 가능한 스킬을 확인하고, 범위가
작은 편집에 `hci-academic-writing`을 요청해 보십시오. 동작을 스킬 덕분으로 판단하기 전에,
의도한 번들과 참조 문서가 실제로 로드되었는지 확인하십시오. 탐색과 작업 성능은 별개의
테스트입니다. 스킬 이름이 보인다는 사실만으로 글쓰기 품질이 확인되지는 않습니다. 설치
프로그램이나 그 테스트를 실행하는 데에는 Claude 호출이나 자격 증명 변경이 필요하지 않습니다.

## 이후 확보한 Claude Code 실사용 근거

격리된 ACM 편집 작업 두 건에서, 이름을 명시한 요청과 파일 읽기를 통해 설치된 스킬과 관련
참조 문서가 로드되었습니다. 두 편집 모두 범위·근거 점검, 어휘 감사, 컴파일을 통과했습니다.
그러나 초기화 시점의 스킬 카탈로그에는 이 패키지가 **나타나지 않았으므로**, 해당 제한된
구성에서 자동 탐색과 슬래시 호출은 여전히 검증되지 않았습니다. Codex와 Antigravity의 실사용
탐색·편집은 테스트하지 않았습니다. [파일 편집 결과](../tests/behavior/README.ko.md)와
[의미적 실패 사례](../tests/behavior/semantic-report.ko.md)를 참고하십시오. 문서상 호환성과
파일 시스템 구조 호환성을 동등한 행동 검증으로 읽어서는 안 됩니다.

2026-11-03에 별도로 확인한 결과, `--restricted`는 Claude Code 카탈로그에서 프로젝트 스킬을
숨깁니다. 프로젝트 설정을 활성화하고 `--restricted` 없이 실행했을 때, 스킬은 목록에 나타났고
이름을 명시하지 않은 영어·한국어 HCI 요청에서 호출되었으며, 관련 없는 요청과 HCI가 아닌
한국어 논문 요청에서는 호출되지 않았습니다. 이는 하나의 CLI 버전에서 프롬프트당 1회 실행한
결과입니다. [A/B 및 탐색 보고서](../tests/behavior/ab-report.ko.md)를 참고하십시오.
