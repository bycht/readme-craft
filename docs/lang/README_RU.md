<div align="center">

# 📝 readme-craft

### *Пусть README доказывает, на что действительно способен репозиторий.*

[![License: MIT](https://img.shields.io/badge/License-MIT-EAB308.svg)](../../LICENSE) [![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-7C3AED?logo=python&logoColor=white)](../../skills/readme-craft/scripts/validate_readme.py) [![AgentSkills](https://img.shields.io/badge/AgentSkills-compatible-65A30D)](https://agentskills.io) [![GitHub Markdown](https://img.shields.io/badge/Markdown-GitHub-2563EB?logo=github&logoColor=white)](#-проверка) [![Stars](https://img.shields.io/github/stars/bycht/readme-craft?style=social&cacheSeconds=300&v=1)](https://github.com/bycht/readme-craft)

[![Codex Skill](https://img.shields.io/badge/Codex-Skill-111111)](../../skills/readme-craft) [![Claude Code](https://img.shields.io/badge/Claude%20Code-Skill-D97757)](../../skills/readme-craft) [![Languages](https://img.shields.io/badge/Languages-8-0EA5E9)](#-многоязычные-readme) [![Privacy Scan](https://img.shields.io/badge/README%20paths-blocked-EF4444)](#-безопасность-и-ограничения)

<br>

<table>
<tr><td align="left">

🧾 &nbsp;README выглядит безупречно, но версии, функции или команды установки уже расходятся с репозиторием?<br>
🌍 &nbsp;Значки, ссылки на языковые версии, якоря и диаграммы ломаются после каждого изменения дизайна?<br>
🔒 &nbsp;Локальные пути, старые имена учётных записей или закрытые примеры могут попасть в публичный релиз?

</td></tr>
</table>

### ✨ readme-craft превращает подтверждённые данные репозитория в публичный README и проверяет результат.

**Репозиторий → реестр фактов → система README → синхронизация переводов → рендеринг и аудит**

<br>

[✨ Возможности](#-возможности) · [⚡ Установка](#-установка) · [🚀 Использование](#-использование) · [🧭 Рабочий процесс](#-рабочий-процесс) · [🌍 Языки](#-многоязычные-readme) · [🧪 Проверка](#-проверка) · [🛡 Безопасность](#-безопасность-и-ограничения) · [📂 Структура](#-структура-проекта) · [📌 Примечания](#-примечания)

[**English**](../../README.md) · [**简体中文**](README_ZH.md) · [**Español**](README_ES.md) · [**Deutsch**](README_DE.md) · [**日本語**](README_JA.md) · [**Русский**](README_RU.md) · [**Português**](README_PT.md) · [**한국어**](README_KO.md)

</div>

---

## ✨ Возможности

`readme-craft` — Skill с опорой на факты для создания, переработки, локализации, аудита и визуальной доработки публичных README на GitHub.

| Возможность | Что она делает | Почему это важно |
|---|---|---|
| **Анализ репозитория** | Перед написанием читает код, манифесты, релизы, рабочие процессы, лицензии, примеры и состояние Git | Утверждения в README остаются связанными с подтверждёнными данными |
| **Адаптивная структура** | Выбирает разделы для инструментов, фреймворков, исследовательских репозиториев, приложений и Skills | Каждый проект получает полезную иерархию информации |
| **Визуальная система** | Создаёт центрированный главный блок, два красочных ряда значков, блок проблем, навигацию, компактные таблицы и единообразные значки | Первый экран становится удобнее для беглого просмотра |
| **Компактные диаграммы Mermaid** | Отдаёт предпочтение горизонтальным дорожкам, коротким подписям, явным цветам и проверке геометрии после рендеринга | Диаграммы рабочих процессов занимают меньше места на странице |
| **Полная локализация** | Синхронизирует навигацию, разделы, таблицы, команды, ссылки и топологию Mermaid | Каждая языковая версия остаётся полноценным README |
| **Детерминированный аудит** | Проверяет заполнители, локальные ссылки, якоря, ссылки языковой версии на себя, значки, стили Mermaid и закрытые пути | Повторные проверки выполняются быстро и дают удобный для проверки результат |

Краткий основной рабочий процесс Skill хранится в `SKILL.md`. Подробные правила дизайна и проверки загружаются только тогда, когда они нужны для задачи.

---

## ⚡ Установка

Передайте своему агенту эту строку:

> Установите Skill `readme-craft` из `https://github.com/bycht/readme-craft/tree/main/skills/readme-craft`.

После установки начните новый ход агента, чтобы обновился индекс Skills.

<details>
<summary><b>🪟 Ручная установка для Codex в Windows</b></summary>

<br>

```powershell
# Клонировать публичный репозиторий
git clone --depth=1 https://github.com/bycht/readme-craft "$env:TEMP\readme-craft"

# Скопировать только устанавливаемый каталог Skill
$source = Join-Path $env:TEMP 'readme-craft\skills\readme-craft'
$target = Join-Path $env:USERPROFILE '.agents\skills\readme-craft'

if (Test-Path -LiteralPath $target) {
  throw "Skill already exists at $target"
}

New-Item -ItemType Directory -Path (Split-Path $target) -Force | Out-Null
Copy-Item -LiteralPath $source -Destination $target -Recurse
```

Расположение после установки:

```text
%USERPROFILE%\.agents\skills\readme-craft
```

</details>

<details>
<summary><b>🐧 Ручная установка для Codex в macOS или Linux</b></summary>

<br>

```bash
# Клонировать публичный репозиторий
git clone --depth=1 https://github.com/bycht/readme-craft /tmp/readme-craft

# Скопировать только устанавливаемый каталог Skill
test ! -e ~/.agents/skills/readme-craft || exit 1
mkdir -p ~/.agents/skills
cp -R /tmp/readme-craft/skills/readme-craft ~/.agents/skills/
```

</details>

<details>
<summary><b>🤖 Установка для Claude Code</b></summary>

<br>

```bash
# Клонировать и установить Skill для Claude Code
git clone --depth=1 https://github.com/bycht/readme-craft /tmp/readme-craft
test ! -e ~/.claude/skills/readme-craft || exit 1
mkdir -p ~/.claude/skills
cp -R /tmp/readme-craft/skills/readme-craft ~/.claude/skills/
```

</details>

---

## 🚀 Использование

Создать README на основе существующего репозитория:

```text
Используйте $readme-craft, чтобы изучить этот репозиторий и создать публичный README на основе фактов.
```

Переработать существующий README:

```text
Используйте $readme-craft, чтобы улучшить главный блок, значки, навигацию, таблицы и диаграммы Mermaid. Сохраните проверенное содержимое.
```

Создать полный набор языковых версий:

```text
Используйте $readme-craft, чтобы добавить версии README на следующих языках: English, 简体中文, Español, Deutsch, 日本語, Русский, Português и 한국어, синхронизировав ссылки и структуру.
```

Выполнить аудит без редактирования:

```text
Используйте $readme-craft, чтобы проверить этот README на расхождения с фактами, неработающие ссылки, отсутствующие ссылки языковых версий на себя, закрытые пути и чрезмерно большие диаграммы Mermaid. Не изменяйте файлы.
```

Сначала Skill изучает доступные для обнаружения факты о репозитории. Запрос пользователю отправляется только при отсутствии выбора, который существенно влияет на README.

---

## 🧭 Рабочий процесс

```mermaid
flowchart LR
    A([Репозиторий]) --> B[Проверка фактов] --> C[Реестр утверждений] --> D[Создание README] --> E[Локализация] --> F[Валидатор] --> G[Рендеринг GitHub] --> H([Публикация])
    I([Намерение пользователя]) --> D
    F -. проблемы .-> J[Исправить ссылки · приватность · макет]
    J --> F

    style A fill:#FEF3C7,stroke:#F59E0B,stroke-width:2px,color:#000,font-size:12px
    style B fill:#DBEAFE,stroke:#3B82F6,stroke-width:2px,color:#000,font-size:12px
    style C fill:#EDE9FE,stroke:#8B5CF6,stroke-width:2px,color:#000,font-size:12px
    style D fill:#DBEAFE,stroke:#3B82F6,stroke-width:2px,color:#000,font-size:12px
    style E fill:#EDE9FE,stroke:#8B5CF6,stroke-width:1px,color:#000,font-size:12px
    style F fill:#F1F5F9,stroke:#64748B,stroke-width:1px,color:#000,font-size:12px
    style G fill:#F1F5F9,stroke:#64748B,stroke-width:1px,color:#000,font-size:12px
    style H fill:#DCFCE7,stroke:#22C55E,stroke-width:2px,color:#000,font-size:12px
    style I fill:#FEF3C7,stroke:#F59E0B,stroke-width:2px,color:#000,font-size:12px
    style J fill:#FEF2F2,stroke:#EF4444,stroke-width:1px,color:#000,font-size:12px
```

Данные репозитория формируют реестр утверждений. Валидатор и отрендеренный предварительный просмотр направляют исправления обратно в README до публикации.

---

## 🌍 Многоязычные README

Для нового многоязычного репозитория по умолчанию используется такая структура:

```text
README.md
docs/lang/README_ZH.md
docs/lang/README_ES.md
docs/lang/README_DE.md
docs/lang/README_JA.md
docs/lang/README_RU.md
docs/lang/README_PT.md
docs/lang/README_KO.md
```

Существующие структуры локализации также поддерживаются. Skill сохраняет дополнительные языки, например `繁體中文`, и пересчитывает ссылки для вложенных версий.

Каждая полная языковая версия сохраняет:

- одинаковый главный блок и назначения значков
- эквивалентные разделы и таблицы
- ту же топологию Mermaid с переведёнными подписями
- полную языковую навигацию в едином порядке
- ссылку текущей языковой версии на себя
- относительные пути, скорректированные для её каталога

---

## 🧪 Проверка

Запустите встроенный валидатор из целевого репозитория:

```bash
# Проверить все файлы README в текущем репозитории
python /path/to/readme-craft/scripts/validate_readme.py .
```

Для стандартной установки Codex в Windows:

```powershell
# Проверить текущий репозиторий
python "$env:USERPROFILE\.agents\skills\readme-craft\scripts\validate_readme.py" .
```

Валидатор сообщает об ошибках и предупреждениях в следующих категориях:

| Проверка | Примеры |
|---|---|
| **Полнота шаблона** | незаполненные шаблонные значения |
| **Локальная навигация** | отсутствующие файлы, каталоги или якоря Markdown |
| **Согласованность языков** | отсутствующие языки, непоследовательный порядок или неверные ссылки на себя |
| **Визуальная гигиена** | слишком мало значков, нет красного значка ограничения или в таблице больше четырёх столбцов |
| **Гигиена Mermaid** | нет явных цветов или слишком много связей сходится в одном узле |
| **Конфиденциальность** | пользовательские каталоги, временные пути AppData или значения, похожие на учётные данные |

Визуальные изменения по-прежнему требуют проверки отрендеренного результата. Руководство по проверке охватывает GitHub Markdown, геометрию Mermaid CLI, проверку в браузере при `1200 × 900` и удалённое подтверждение после публикации.

---

## 🛡 Безопасность и ограничения

| Тема | Текущее поведение |
|---|---|
| **Изменения репозитория** | Сохраняет посторонние изменения рабочего дерева и ограничивает индексирование файлами текущей задачи |
| **Закрытые пути** | Валидатор считает конкретные домашние пути Windows, macOS и Linux, а также пути AppData ошибками |
| **Учётные данные** | Валидатор выявляет распространённые присваивания, похожие на учётные данные; отдельный сканер секретов остаётся полезным дополнением |
| **Утверждения** | Skill требует подтверждений для версий, релизов, CI, поддержки платформ, безопасности и производительности |
| **История Git** | История остаётся без изменений, пока пользователь отдельно не разрешит её переписывание |
| **Исполнение во время работы** | Инструкции агенту направляют рабочий процесс; валидатор Python выполняет детерминированные локальные проверки |

> 📌 Публичные контактные данные и намеренно включённые примеры требуют человеческой оценки. Перед публикацией просмотрите каждое предупреждение о конфиденциальности.

---

## 📂 Структура проекта

```text
readme-craft/
├── README.md
├── LICENSE
├── docs/
│   └── lang/
│       └── README_*.md
└── skills/
    └── readme-craft/
        ├── SKILL.md
        ├── agents/
        │   └── openai.yaml
        ├── references/
        │   ├── visual-system.md
        │   └── verification.md
        ├── scripts/
        │   └── validate_readme.py
        └── templates/
            └── README.md.example
```

В каталог Skills на хосте следует помещать только `skills/readme-craft/`.

---

## 📌 Примечания

- Валидатору требуется Python `3.10+`; он использует только стандартную библиотеку.
- Для проверки метаданных GitHub и отрендеренных страниц требуется доступ к сети, когда эти проверки входят в задачу.
- Для проектов с графическим интерфейсом могут пригодиться несколько реальных снимков экрана.
- Skill не переписывает историю Git во время обычной работы над README.

Мы будем рады сообщениям об ошибках и запросам на включение изменений.

---

<div align="center">

**Улучшение README приносит пользу, когда каждое утверждение можно проверить.**

<br>

MIT License · Сопровождение: [bycht](https://github.com/bycht)

</div>
