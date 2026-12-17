# battle-doll / skills

[English](README.md) · [한국어](README.ko.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · [Русский](README.ru.md)

**Codex で個別に使える3つのスキル** · Windows · macOS · Linux

このプロジェクトに追加するスキルを選択

```sh
npx skills add battle-doll/skills
```

このプロジェクトの Codex にすべて追加

```sh
npx skills add battle-doll/skills -a codex -y
```

## [Orbit Secretary](skills/orbit-secretary/SKILL.md)

参照できるタスクを要約し、優先順位を比較します。タスク用ツールがない場合は、入力した進捗を使います。

1つだけ追加

```sh
npx skills add battle-doll/skills --skill orbit-secretary -a codex
```

> `$orbit-secretary` 閲覧できるタスクを要約して。何も送信しないで。

## [Code Ontology Companion](skills/code-ontology-companion/SKILL.md)

許可されたコードをローカルで解析し、依存関係を追跡して RDF とオフライン HTML を生成します。

1つだけ追加

```sh
npx skills add battle-doll/skills --skill code-ontology-companion -a codex
```

> `$code-ontology-companion` 既存のスナップショットで、この関数の呼び出し元を調べて。

## [Voice Notify](skills/voice-notify/SKILL.md)

5言語の定型文を確認できます。音声を選択し承認すると、端末で1回だけ再生します。

1つだけ追加

```sh
npx skills add battle-doll/skills --skill voice-notify -a codex
```

> `$voice-notify` 日本語の完了メッセージを再生せずに表示して。

## 動作環境とプライバシー

インストールには npx を含む Node.js 22 以上を推奨します。コード解析と音声機能には Python 3.9 以上が必要です。タスクへのアクセスは実行環境に依存します。

OS に対応する音声がない場合はテキストで確認してください。

- Windows · System.Speech
- macOS · say
- Linux · eSpeak NG / eSpeak

導入前にスクリプトを確認してください。CLI は [skills.sh](https://www.skills.sh/docs/faq) にインストール統計を送信することがあります。`DO_NOT_TRACK=1` で無効化できます。エージェントのデータ設定は引き続き適用されます。リモート MCP や自動通知フックは導入しません。

## ソースとライセンス

- [Orbit Secretary v0.3.2](https://github.com/battle-doll/orbit-secretary/tree/v0.3.2) · [MIT](skills/orbit-secretary/LICENSE)
- [Code Ontology Companion v1.0.3](https://github.com/battle-doll/code-ontology-companion/tree/v1.0.3) · [Apache-2.0](skills/code-ontology-companion/LICENSE)
- [Voice Notify v0.2.2](https://github.com/battle-doll/codex-voice-notify/tree/v0.2.2) · [MIT](skills/voice-notify/LICENSE)

ローカル検証 · `python3 tests/check.py` · Windows `py -3 tests/check.py`
