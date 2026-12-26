<div align="center">

# 📝 readme-craft

### *README で、リポジトリが実際にできることを証明する。*

[![License: MIT](https://img.shields.io/badge/License-MIT-EAB308.svg)](../../LICENSE) [![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-7C3AED?logo=python&logoColor=white)](../../skills/readme-craft/scripts/validate_readme.py) [![AgentSkills](https://img.shields.io/badge/AgentSkills-compatible-65A30D)](https://agentskills.io) [![GitHub Markdown](https://img.shields.io/badge/Markdown-GitHub-2563EB?logo=github&logoColor=white)](#-検証) [![Stars](https://img.shields.io/github/stars/bycht/readme-craft?style=social&cacheSeconds=300&v=1)](https://github.com/bycht/readme-craft)

[![Codex Skill](https://img.shields.io/badge/Codex-Skill-111111)](../../skills/readme-craft) [![Claude Code](https://img.shields.io/badge/Claude%20Code-Skill-D97757)](../../skills/readme-craft) [![Languages](https://img.shields.io/badge/Languages-8-0EA5E9)](#-多言語-readme) [![Privacy Scan](https://img.shields.io/badge/README%20paths-blocked-EF4444)](#-安全性と境界)

<br>

<table>
<tr><td align="left">

🧾 &nbsp;README の見た目は整っていても、バージョン、機能、インストールコマンドがリポジトリとずれていませんか？<br>
🌍 &nbsp;デザインを変えるたびに、バッジ、言語リンク、アンカー、図が壊れていませんか？<br>
🔒 &nbsp;ローカルパス、古いアカウント名、非公開の例が公開リリースに混入するおそれはありませんか？

</td></tr>
</table>

### ✨ readme-craft はリポジトリの根拠から公開 README を作成し、その結果を検証します。

**リポジトリ → ファクト台帳 → README システム → 多言語同期 → レンダリングと監査**

<br>

[✨ 特長](#-特長) · [⚡ インストール](#-インストール) · [🚀 使い方](#-使い方) · [🧭 ワークフロー](#-ワークフロー) · [🌍 多言語](#-多言語-readme) · [🧪 検証](#-検証) · [🛡 安全性](#-安全性と境界) · [📂 構成](#-プロジェクト構成) · [📌 注意事項](#-注意事項)

[**English**](../../README.md) · [**简体中文**](README_ZH.md) · [**Español**](README_ES.md) · [**Deutsch**](README_DE.md) · [**日本語**](README_JA.md) · [**Русский**](README_RU.md) · [**Português**](README_PT.md) · [**한국어**](README_KO.md)

</div>

---

## ✨ 特長

`readme-craft` は、公開 GitHub README の作成、書き直し、多言語化、監査、ビジュアル調整を行う、根拠を重視した Skill です。

| 機能 | 実行内容 | 重要な理由 |
|---|---|---|
| **リポジトリ調査** | 作成前にコード、マニフェスト、リリース、ワークフロー、ライセンス、例、Git の状態を読み取る | README の記述を根拠と結び付けられる |
| **適応型の構成** | ツール、フレームワーク、研究用リポジトリ、アプリケーション、Skill に合わせてセクションを選ぶ | 各プロジェクトに役立つ情報階層を作れる |
| **ビジュアルシステム** | 中央配置のヒーロー、カラフルな 2 行のバッジ、課題ボックス、ナビゲーション、コンパクトな表、一貫したアイコンを作る | 最初の画面を見渡しやすくできる |
| **コンパクトな Mermaid** | 横方向のレーン、短いラベル、明示的な色、レンダリング後の形状確認を優先する | ワークフロー図がページを占有しにくくなる |
| **完全な多言語化** | ナビゲーション、セクション、表、コマンド、リンク、Mermaid のトポロジーを同期する | すべての言語を完全な README として維持できる |
| **決定論的な監査** | プレースホルダー、ローカルリンク、アンカー、言語の自己リンク、バッジ、Mermaid スタイル、非公開パスを確認する | 繰り返しの確認を迅速かつレビュー可能にできる |

Skill の中核ワークフローは `SKILL.md` に簡潔にまとめられています。詳細なデザイン規則と検証規則は、タスクで必要になったときだけ読み込まれます。

---

## ⚡ インストール

エージェントに次の一文を渡してください。

> `https://github.com/bycht/readme-craft/tree/main/skills/readme-craft` から `readme-craft` Skill をインストールしてください。

インストール後、Skill のインデックスを更新するためにエージェントの新しいターンを開始してください。

<details>
<summary><b>🪟 Windows の Codex に手動でインストール</b></summary>

<br>

```powershell
# 公開リポジトリをクローン
git clone --depth=1 https://github.com/bycht/readme-craft "$env:TEMP\readme-craft"

# インストール可能な Skill ディレクトリだけをコピー
$source = Join-Path $env:TEMP 'readme-craft\skills\readme-craft'
$target = Join-Path $env:USERPROFILE '.agents\skills\readme-craft'

if (Test-Path -LiteralPath $target) {
  throw "Skill already exists at $target"
}

New-Item -ItemType Directory -Path (Split-Path $target) -Force | Out-Null
Copy-Item -LiteralPath $source -Destination $target -Recurse
```

インストール先：

```text
%USERPROFILE%\.agents\skills\readme-craft
```

</details>

<details>
<summary><b>🐧 macOS または Linux の Codex に手動でインストール</b></summary>

<br>

```bash
# 公開リポジトリをクローン
git clone --depth=1 https://github.com/bycht/readme-craft /tmp/readme-craft

# インストール可能な Skill ディレクトリだけをコピー
test ! -e ~/.agents/skills/readme-craft || exit 1
mkdir -p ~/.agents/skills
cp -R /tmp/readme-craft/skills/readme-craft ~/.agents/skills/
```

</details>

<details>
<summary><b>🤖 Claude Code にインストール</b></summary>

<br>

```bash
# Skill をクローンして Claude Code にインストール
git clone --depth=1 https://github.com/bycht/readme-craft /tmp/readme-craft
test ! -e ~/.claude/skills/readme-craft || exit 1
mkdir -p ~/.claude/skills
cp -R /tmp/readme-craft/skills/readme-craft ~/.claude/skills/
```

</details>

---

## 🚀 使い方

既存のリポジトリから README を作成する：

```text
このリポジトリを調査し、事実に基づく公開 README を作成するために $readme-craft を使ってください。
```

既存の README を再設計する：

```text
ヒーロー、バッジ、ナビゲーション、表、Mermaid 図を改善するために $readme-craft を使ってください。検証済みの内容は維持してください。
```

完全な言語セットを作成する：

```text
リンクと構成を同期した English、简体中文、Español、Deutsch、日本語、Русский、Português、한국어 の README を追加するために $readme-craft を使ってください。
```

編集せずに監査する：

```text
事実のずれ、壊れたリンク、言語の自己リンク不足、非公開パス、過大な Mermaid 図について、この README を監査するために $readme-craft を使ってください。ファイルは編集しないでください。
```

Skill は、発見可能なリポジトリの事実を最初に調査します。README に重大な影響を与える選択肢が不足している場合に限り、ユーザーへ入力を求めます。

---

## 🧭 ワークフロー

```mermaid
flowchart LR
    A([リポジトリ]) --> B[事実を確認] --> C[主張台帳] --> D[README を作成] --> E[多言語化] --> F[バリデーター] --> G[GitHub レンダリング] --> H([公開])
    I([ユーザーの意図]) --> D
    F -. 問題 .-> J[リンク · プライバシー · レイアウトを修正]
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

リポジトリの根拠から主張台帳を作成します。バリデーターとレンダリング済みプレビューから得た修正内容を、公開前の README に反映します。

---

## 🌍 多言語 README

新しい多言語リポジトリでは、次のレイアウトを標準とします。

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

既存の多言語レイアウトにも対応します。Skill は `繁體中文` などの追加言語を維持し、ネストされた版に合わせてリンクを再計算します。

すべての完全な言語ページで、次の内容を維持します。

- 同一のヒーローとバッジのリンク先
- 同等のセクションと表
- 翻訳されたラベルを持つ同一の Mermaid トポロジー
- 一貫した順序の完全な言語ナビゲーション
- 現在の言語への自己リンク
- 各ページのディレクトリに合わせて調整された相対パス

---

## 🧪 検証

対象リポジトリから付属のバリデーターを実行します。

```bash
# 現在のリポジトリにあるすべての README ファイルを監査
python /path/to/readme-craft/scripts/validate_readme.py .
```

Windows の標準的な Codex インストールの場合：

```powershell
# 現在のリポジトリを監査
python "$env:USERPROFILE\.agents\skills\readme-craft\scripts\validate_readme.py" .
```

バリデーターは、次の項目に関するエラーと警告を報告します。

| 検査項目 | 例 |
|---|---|
| **テンプレートの完全性** | 未解決のテンプレートプレースホルダー |
| **ローカルナビゲーション** | 存在しないファイル、ディレクトリ、Markdown アンカー |
| **言語の整合性** | 不足している言語、一貫しない順序、誤った自己リンク |
| **ビジュアルの健全性** | バッジ不足、赤い境界バッジの欠落、4 列を超える表 |
| **Mermaid の健全性** | 明示的な色の欠落、1 つのノードへの過度な収束 |
| **プライバシー** | ユーザーディレクトリ、AppData の一時パス、認証情報に似た値 |

ビジュアルを変更した場合は、レンダリング後の確認も必要です。検証ガイドでは、GitHub Markdown、Mermaid CLI の形状、`1200 × 900` のブラウザー確認、公開後のリモート確認を扱います。

---

## 🛡 安全性と境界

| 項目 | 現在の動作 |
|---|---|
| **リポジトリの変更** | 関係のないワークツリー変更を維持し、ステージングを進行中のタスクに限定する |
| **非公開パス** | 具体的な Windows、macOS、Linux のホームパスと AppData パスをエラーとして扱う |
| **認証情報** | 一般的な認証情報に似た代入を検出する。別途シークレットスキャナーを併用すると有用 |
| **主張** | バージョン、リリース、CI、プラットフォーム対応、安全性、パフォーマンスに根拠を求める |
| **Git 履歴** | ユーザーが履歴の書き換えを個別に許可しない限り変更しない |
| **実行時の適用** | エージェントへの指示がワークフローを導き、Python バリデーターが決定論的なローカル検査を提供する |

> 📌 公開する連絡先と意図的に含めた例には、人による判断が必要です。公開前にプライバシーに関するすべての警告を確認してください。

---

## 📂 プロジェクト構成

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

ホストの Skill ディレクトリに配置するのは `skills/readme-craft/` だけです。

---

## 📌 注意事項

- バリデーターには Python `3.10+` が必要で、標準ライブラリだけを使用します。
- GitHub のメタデータ確認とレンダリング済みページの確認には、タスクにそれらが含まれる場合、ネットワーク接続が必要です。
- GUI プロジェクトでは、少数の実際のスクリーンショットが役立つ場合があります。
- 通常の README タスクで Skill が Git 履歴を書き換えることはありません。

Issue とプルリクエストを歓迎します。

---

<div align="center">

**すべての主張を確認できる状態なら、README の仕上げには価値があります。**

<br>

MIT License · メンテナー：[bycht](https://github.com/bycht)

</div>
