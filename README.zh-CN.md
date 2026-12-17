# battle-doll / skills

[English](README.md) · [한국어](README.ko.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · [Русский](README.ru.md)

**可独立安装的三个 Codex 技能** · Windows · macOS · Linux

为当前项目选择技能

```sh
npx skills add battle-doll/skills
```

为当前项目的 Codex 安装全部技能

```sh
npx skills add battle-doll/skills -a codex -y
```

## [Orbit Secretary](skills/orbit-secretary/SKILL.md)

汇总可读取的任务并比较优先级。如果没有任务工具，可使用你提供的进度信息。

只安装一个

```sh
npx skills add battle-doll/skills --skill orbit-secretary -a codex
```

> `$orbit-secretary` 汇总可读取的任务，不要发送消息。

## [Code Ontology Companion](skills/code-ontology-companion/SKILL.md)

在本地分析已获授权的代码，追踪依赖关系，生成 RDF 和离线 HTML。

只安装一个

```sh
npx skills add battle-doll/skills --skill code-ontology-companion -a codex
```

> `$code-ontology-companion` 在已有快照中查找调用此函数的位置。

## [Voice Notify](skills/voice-notify/SKILL.md)

预览五种语言的固定短语。选择语音并确认后，只在本机播放一次。

只安装一个

```sh
npx skills add battle-doll/skills --skill voice-notify -a codex
```

> `$voice-notify` 只显示中文完成提示，不播放。

## 运行要求与隐私

建议安装带有 npx 的 Node.js 22 或更高版本。代码分析与语音功能需要 Python 3.9 或更高版本。任务访问取决于当前环境。

本机没有匹配的系统语音时，可查看文本。

- Windows · System.Speech
- macOS · say
- Linux · eSpeak NG / eSpeak

安装前请检查脚本。CLI 可能向 [skills.sh](https://www.skills.sh/docs/faq) 发送安装统计。可设置 `DO_NOT_TRACK=1` 关闭。智能体自身的数据设置仍然有效。不会安装远程 MCP 或自动通知钩子。

## 来源与许可证

- [Orbit Secretary v0.3.2](https://github.com/battle-doll/orbit-secretary/tree/v0.3.2) · [MIT](skills/orbit-secretary/LICENSE)
- [Code Ontology Companion v1.0.3](https://github.com/battle-doll/code-ontology-companion/tree/v1.0.3) · [Apache-2.0](skills/code-ontology-companion/LICENSE)
- [Voice Notify v0.2.2](https://github.com/battle-doll/codex-voice-notify/tree/v0.2.2) · [MIT](skills/voice-notify/LICENSE)

本地验证 · `python3 tests/check.py` · Windows `py -3 tests/check.py`
