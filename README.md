# battle-doll / skills

[English](README.md) · [한국어](README.ko.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · [Русский](README.ru.md)

**Three standalone skills for Codex** · Windows · macOS · Linux

Choose skills for the current project

```sh
npx skills add battle-doll/skills
```

Install all three for Codex in the current project

```sh
npx skills add battle-doll/skills -a codex -y
```

## [Orbit Secretary](skills/orbit-secretary/SKILL.md)

Summarize visible tasks and compare priorities. Without task tools, use updates you provide.

Install just one

```sh
npx skills add battle-doll/skills --skill orbit-secretary -a codex
```

> `$orbit-secretary` Summarize the tasks you can read. Do not send anything.

## [Code Ontology Companion](skills/code-ontology-companion/SKILL.md)

Analyze authorized code locally, trace dependencies and generate RDF and an offline HTML view.

Install just one

```sh
npx skills add battle-doll/skills --skill code-ontology-companion -a codex
```

> `$code-ontology-companion` Trace the callers of a function in my existing snapshot.

## [Voice Notify](skills/voice-notify/SKILL.md)

Preview fixed phrases in five languages. Play one local notification only after choosing a voice and confirming.

Install just one

```sh
npx skills add battle-doll/skills --skill voice-notify -a codex
```

> `$voice-notify` Show a Korean completion message without playing it.

## Requirements and privacy

Use Node.js 22+ with npx for the installer. Code and voice use Python 3.9+. Task access depends on the host.

Local voices depend on the OS. Use a matching installed voice or keep the preview as text.

- Windows · System.Speech
- macOS · say
- Linux · eSpeak NG / eSpeak

Review the scripts before installation. The CLI can report installation metrics to [skills.sh](https://www.skills.sh/docs/faq). Set `DO_NOT_TRACK=1` to disable them. Your agent’s own data settings still apply. No remote MCP or automatic notification hooks are installed.

## Sources and licenses

- [Orbit Secretary v0.3.2](https://github.com/battle-doll/orbit-secretary/tree/v0.3.2) · [MIT](skills/orbit-secretary/LICENSE)
- [Code Ontology Companion v1.0.3](https://github.com/battle-doll/code-ontology-companion/tree/v1.0.3) · [Apache-2.0](skills/code-ontology-companion/LICENSE)
- [Voice Notify v0.2.2](https://github.com/battle-doll/codex-voice-notify/tree/v0.2.2) · [MIT](skills/voice-notify/LICENSE)

Run checks locally · `python3 tests/check.py` · Windows `py -3 tests/check.py`
