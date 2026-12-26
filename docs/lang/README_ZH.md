<div align="center">

# 📝 readme-craft

### *让 README 证明仓库真正具备的能力。*

[![License: MIT](https://img.shields.io/badge/License-MIT-EAB308.svg)](../../LICENSE) [![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-7C3AED?logo=python&logoColor=white)](../../skills/readme-craft/scripts/validate_readme.py) [![AgentSkills](https://img.shields.io/badge/AgentSkills-compatible-65A30D)](https://agentskills.io) [![GitHub Markdown](https://img.shields.io/badge/Markdown-GitHub-2563EB?logo=github&logoColor=white)](#-验证) [![Stars](https://img.shields.io/github/stars/bycht/readme-craft?style=social&cacheSeconds=300&v=1)](https://github.com/bycht/readme-craft)

[![Codex Skill](https://img.shields.io/badge/Codex-Skill-111111)](../../skills/readme-craft) [![Claude Code](https://img.shields.io/badge/Claude%20Code-Skill-D97757)](../../skills/readme-craft) [![Languages](https://img.shields.io/badge/Languages-8-0EA5E9)](#-多语言-readme) [![Privacy Scan](https://img.shields.io/badge/README%20paths-blocked-EF4444)](#-安全与边界)

<br>

<table>
<tr><td align="left">

🧾 &nbsp;README 看起来很精致，但版本、功能或安装命令已经与仓库脱节？<br>
🌍 &nbsp;每次重新设计后，徽章、语言链接、锚点和图表又会失效？<br>
🔒 &nbsp;本地路径、旧账号名称或私有示例可能混入公开发布？

</td></tr>
</table>

### ✨ readme-craft 将仓库证据转化为公开 README，并验证最终结果。

**仓库 → 事实台账 → README 系统 → 多语言同步 → 渲染与审计**

<br>

[✨ 功能亮点](#-功能亮点) · [⚡ 安装](#-安装) · [🚀 使用方法](#-使用方法) · [🧭 工作流程](#-工作流程) · [🌍 多语言](#-多语言-readme) · [🧪 验证](#-验证) · [🛡 安全](#-安全与边界) · [📂 结构](#-项目结构) · [📌 说明](#-说明)

[**English**](../../README.md) · [**简体中文**](README_ZH.md) · [**Español**](README_ES.md) · [**Deutsch**](README_DE.md) · [**日本語**](README_JA.md) · [**Русский**](README_RU.md) · [**Português**](README_PT.md) · [**한국어**](README_KO.md)

</div>

---

## ✨ 功能亮点

`readme-craft` 是一个以证据为先的 Skill，用于创建、重写、本地化、审计并在视觉上优化公开 GitHub README。

| 能力 | 功能 | 价值 |
|---|---|---|
| **仓库检查** | 在动笔前读取代码、清单、发布、工作流、许可证、示例和 Git 状态 | README 主张始终与证据关联 |
| **自适应结构** | 为工具、框架、研究仓库、应用和 Skill 选择章节 | 每个项目都能获得实用的信息层级 |
| **视觉系统** | 构建居中 Hero、两行彩色徽章、痛点框、导航、紧凑表格和一致的图标 | 首屏更易浏览 |
| **紧凑 Mermaid** | 优先采用横向泳道、短标签、显式颜色和渲染后的几何检查 | 流程图能够保持紧凑 |
| **完整本地化** | 保持导航、章节、表格、命令、链接和 Mermaid 拓扑同步 | 每种语言都有完整 README |
| **确定性审计** | 检查占位符、本地链接、锚点、语言自链接、徽章、Mermaid 样式和私有路径 | 重复检查变得快速且便于审阅 |

Skill 在 `SKILL.md` 中保持精简的核心工作流。只有任务需要时才加载详细的设计和验证规则。

---

## ⚡ 安装

将以下内容交给你的 Agent：

> 从 `https://github.com/bycht/readme-craft/tree/main/skills/readme-craft` 安装 `readme-craft` Skill。

安装后开启新的 Agent 对话，使 Skill 索引刷新。

<details>
<summary><b>🪟 在 Windows 上为 Codex 手动安装</b></summary>

<br>

```powershell
# 克隆公开仓库
git clone --depth=1 https://github.com/bycht/readme-craft "$env:TEMP\readme-craft"

# 仅复制可安装的 Skill 目录
$source = Join-Path $env:TEMP 'readme-craft\skills\readme-craft'
$target = Join-Path $env:USERPROFILE '.agents\skills\readme-craft'

if (Test-Path -LiteralPath $target) {
  throw "Skill already exists at $target"
}

New-Item -ItemType Directory -Path (Split-Path $target) -Force | Out-Null
Copy-Item -LiteralPath $source -Destination $target -Recurse
```

安装位置：

```text
%USERPROFILE%\.agents\skills\readme-craft
```

</details>

<details>
<summary><b>🐧 在 macOS 或 Linux 上为 Codex 手动安装</b></summary>

<br>

```bash
# 克隆公开仓库
git clone --depth=1 https://github.com/bycht/readme-craft /tmp/readme-craft

# 仅复制可安装的 Skill 目录
test ! -e ~/.agents/skills/readme-craft || exit 1
mkdir -p ~/.agents/skills
cp -R /tmp/readme-craft/skills/readme-craft ~/.agents/skills/
```

</details>

<details>
<summary><b>🤖 为 Claude Code 安装</b></summary>

<br>

```bash
# 克隆并为 Claude Code 安装 Skill
git clone --depth=1 https://github.com/bycht/readme-craft /tmp/readme-craft
test ! -e ~/.claude/skills/readme-craft || exit 1
mkdir -p ~/.claude/skills
cp -R /tmp/readme-craft/skills/readme-craft ~/.claude/skills/
```

</details>

---

## 🚀 使用方法

从现有仓库创建 README：

```text
使用 $readme-craft 检查此仓库，并创建一份基于事实的公开 README。
```

重新设计现有 README：

```text
使用 $readme-craft 改进 Hero、徽章、导航、表格和 Mermaid 图表。保留已验证的内容。
```

构建完整语言集：

```text
使用 $readme-craft 添加 English、简体中文、Español、Deutsch、日本語、Русский、Português 和 한국어 README，并保持链接与结构同步。
```

只审计而不编辑：

```text
使用 $readme-craft 审计此 README 的事实漂移、失效链接、缺少的语言自链接、私有路径和尺寸过大的 Mermaid 图表。不要编辑文件。
```

Skill 会先检查可发现的仓库事实。仅当缺失选择会显著影响 README 时，才会向用户询问。

---

## 🧭 工作流程

```mermaid
flowchart LR
    A([仓库]) --> B[检查事实] --> C[主张台账] --> D[编写 README] --> E[本地化] --> F[验证器] --> G[GitHub 渲染] --> H([发布])
    I([用户意图]) --> D
    F -. 问题 .-> J[修复链接 · 隐私 · 布局]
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

仓库证据形成主张台账。发布前，验证器和渲染预览会将修正反馈至 README。

---

## 🌍 多语言 README

对于新的多语言仓库，默认布局为：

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

现有本地化布局仍受支持。Skill 会保留 `繁體中文` 等额外语言，并为嵌套版本重新计算链接。

每个完整语言页面都保持：

- 相同的 Hero 和徽章目标链接
- 对等的章节和表格
- 相同的 Mermaid 拓扑及翻译后的标签
- 顺序一致且完整的语言导航
- 当前语言的自链接
- 根据页面所在目录调整的相对路径

---

## 🧪 验证

在目标仓库中运行随附的验证器：

```bash
# 审计当前仓库下的所有 README 文件
python /path/to/readme-craft/scripts/validate_readme.py .
```

在 Windows 的默认 Codex 安装环境中：

```powershell
# 审计当前仓库
python "$env:USERPROFILE\.agents\skills\readme-craft\scripts\validate_readme.py" .
```

验证器会报告以下项目的错误和警告：

| 检查项 | 示例 |
|---|---|
| **模板完整性** | 未解析的 <code>&#123;&#123;placeholder&#125;&#125;</code> 值 |
| **本地导航** | 缺少文件、目录或 Markdown 锚点 |
| **语言一致性** | 缺少语言、顺序不一致或自链接错误 |
| **视觉规范** | 徽章过少、缺少红色边界徽章或表格超过四列 |
| **Mermaid 规范** | 缺少显式颜色或过多分支汇聚到单个节点 |
| **隐私** | 用户目录、AppData 临时路径或类似凭据的值 |

视觉更改仍需经过渲染检查。验证指南涵盖 GitHub Markdown、Mermaid CLI 几何尺寸、`1200 × 900` 浏览器检查，以及发布后的远程确认。

---

## 🛡 安全与边界

| 主题 | 当前行为 |
|---|---|
| **仓库变更** | 保留无关的工作树变更，并将暂存范围限制在当前任务 |
| **私有路径** | 验证器将具体的 Windows、macOS、Linux 用户主目录和 AppData 路径视为错误 |
| **凭据** | 验证器会捕获常见的类似凭据的赋值；单独使用密钥扫描器仍有帮助 |
| **主张** | Skill 要求为版本、发布、CI、平台支持、安全和性能提供证据 |
| **Git 历史** | 仅在用户单独授权重写时才会更改历史 |
| **运行时约束** | Agent 指令指导工作流；Python 验证器提供确定性的本地检查 |

> 📌 公开联系方式和有意保留的示例需要人工判断。发布前请审查每条隐私警告。

---

## 📂 项目结构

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

只有 `skills/readme-craft/` 需要放入宿主的 Skill 目录。

---

## 📌 说明

- 验证器需要 Python `3.10+`，且只使用标准库。
- 当任务涉及 GitHub 元数据和页面渲染检查时，需要网络访问。
- GUI 项目仍可能受益于少量真实截图。
- Skill 在常规 README 任务中不会重写 Git 历史。

欢迎提交 issue 和 pull request。

---

<div align="center">

**当每项主张都可检查时，README 优化才有意义。**

<br>

MIT License · 维护者：[bycht](https://github.com/bycht)

</div>
