# battle-doll / skills

[English](README.md) · [한국어](README.ko.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · [Русский](README.ru.md)

**Codex에서 개별 설치하는 스킬 3개** · Windows · macOS · Linux

현재 프로젝트에 설치할 스킬 선택

```sh
npx skills add battle-doll/skills
```

현재 프로젝트의 Codex에 세 개 모두 설치

```sh
npx skills add battle-doll/skills -a codex -y
```

## [Orbit Secretary](skills/orbit-secretary/SKILL.md)

접근 가능한 작업을 요약하고 우선순위를 비교합니다. 작업 도구가 없으면 제공한 진행 내역을 사용합니다.

한 개만 설치

```sh
npx skills add battle-doll/skills --skill orbit-secretary -a codex
```

> `$orbit-secretary` 볼 수 있는 작업을 요약해 줘. 메시지는 보내지 마.

## [Code Ontology Companion](skills/code-ontology-companion/SKILL.md)

허가된 코드를 로컬에서 분석하고 의존 관계를 추적합니다. RDF와 오프라인 HTML을 생성합니다.

한 개만 설치

```sh
npx skills add battle-doll/skills --skill code-ontology-companion -a codex
```

> `$code-ontology-companion` 기존 스냅샷에서 이 함수를 호출하는 곳을 찾아 줘.

## [Voice Notify](skills/voice-notify/SKILL.md)

5개 언어의 고정 문구를 미리 봅니다. 음성을 선택하고 확인하면 기기에서 한 번만 재생합니다.

한 개만 설치

```sh
npx skills add battle-doll/skills --skill voice-notify -a codex
```

> `$voice-notify` 한국어 완료 문구만 보여 줘. 재생하지 마.

## 실행 환경과 개인정보

설치에는 npx가 포함된 Node.js 22 이상을 권장합니다. 코드 분석과 음성 기능에는 Python 3.9 이상이 필요합니다. 작업 접근 범위는 실행 환경에 따라 달라집니다.

음성은 운영체제에 설치된 언어별 음성을 사용합니다. 지원 음성이 없으면 텍스트로 확인하세요.

- Windows · System.Speech
- macOS · say
- Linux · eSpeak NG / eSpeak

설치 전에 스크립트를 검토하세요. 설치 도구가 [skills.sh](https://www.skills.sh/docs/faq)에 설치 통계를 보낼 수 있습니다. `DO_NOT_TRACK=1`로 비활성화할 수 있습니다. 사용 중인 에이전트의 데이터 설정은 그대로 적용됩니다. 원격 MCP나 자동 알림 훅은 설치하지 않습니다.

## 원본과 라이선스

- [Orbit Secretary v0.3.2](https://github.com/battle-doll/orbit-secretary/tree/v0.3.2) · [MIT](skills/orbit-secretary/LICENSE)
- [Code Ontology Companion v1.0.3](https://github.com/battle-doll/code-ontology-companion/tree/v1.0.3) · [Apache-2.0](skills/code-ontology-companion/LICENSE)
- [Voice Notify v0.2.2](https://github.com/battle-doll/codex-voice-notify/tree/v0.2.2) · [MIT](skills/voice-notify/LICENSE)

로컬 검증 · `python3 tests/check.py` · Windows `py -3 tests/check.py`
