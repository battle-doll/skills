# battle-doll / skills

[English](README.md) · [한국어](README.ko.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · [Русский](README.ru.md)

**Три отдельных навыка для Codex** · Windows · macOS · Linux

Выбор навыков для текущего проекта

```sh
npx skills add battle-doll/skills
```

Установка всех трёх навыков для Codex в текущем проекте

```sh
npx skills add battle-doll/skills -a codex -y
```

## [Orbit Secretary](skills/orbit-secretary/SKILL.md)

Сводка доступных задач и сравнение приоритетов. Если доступа к задачам нет, можно передать описание хода работы.

Установка одного навыка

```sh
npx skills add battle-doll/skills --skill orbit-secretary -a codex
```

> `$orbit-secretary` Составь сводку по доступным задачам. Ничего не отправляй.

## [Code Ontology Companion](skills/code-ontology-companion/SKILL.md)

Локальный анализ разрешённого кода, поиск зависимостей, экспорт RDF и автономный просмотр HTML.

Установка одного навыка

```sh
npx skills add battle-doll/skills --skill code-ontology-companion -a codex
```

> `$code-ontology-companion` Найди вызовы этой функции в существующем снимке.

## [Voice Notify](skills/voice-notify/SKILL.md)

Просмотр готовых фраз на пяти языках. После выбора голоса и подтверждения уведомление звучит один раз на вашем устройстве.

Установка одного навыка

```sh
npx skills add battle-doll/skills --skill voice-notify -a codex
```

> `$voice-notify` Покажи сообщение о завершении на русском без звука.

## Требования и конфиденциальность

Для установки рекомендуется Node.js 22 или новее с npx. Для кода и голоса нужен Python 3.9 или новее. Доступ к задачам зависит от среды.

Если в системе нет голоса для нужного языка, используйте текстовый просмотр.

- Windows · System.Speech
- macOS · say
- Linux · eSpeak NG / eSpeak

Проверьте скрипты перед установкой. CLI может передавать статистику установок в [skills.sh](https://www.skills.sh/docs/faq). Задайте `DO_NOT_TRACK=1`, чтобы отключить её. Настройки данных вашего агента сохраняются. Установка не добавляет удалённый MCP или автоматические уведомления.

## Исходный код и лицензии

- [Orbit Secretary v0.3.2](https://github.com/battle-doll/orbit-secretary/tree/v0.3.2) · [MIT](skills/orbit-secretary/LICENSE)
- [Code Ontology Companion v1.0.3](https://github.com/battle-doll/code-ontology-companion/tree/v1.0.3) · [Apache-2.0](skills/code-ontology-companion/LICENSE)
- [Voice Notify v0.2.2](https://github.com/battle-doll/codex-voice-notify/tree/v0.2.2) · [MIT](skills/voice-notify/LICENSE)

Локальная проверка · `python3 tests/check.py` · Windows `py -3 tests/check.py`
