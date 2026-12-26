<div align="center">

# 📝 readme-craft

### *Make the README prove what the repository can actually do.*

[![License: MIT](https://img.shields.io/badge/License-MIT-EAB308.svg)](LICENSE) [![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-7C3AED?logo=python&logoColor=white)](skills/readme-craft/scripts/validate_readme.py) [![AgentSkills](https://img.shields.io/badge/AgentSkills-compatible-65A30D)](https://agentskills.io) [![GitHub Markdown](https://img.shields.io/badge/Markdown-GitHub-2563EB?logo=github&logoColor=white)](#-validation) [![Stars](https://img.shields.io/github/stars/bycht/readme-craft?style=social&cacheSeconds=300&v=1)](https://github.com/bycht/readme-craft)

[![Codex Skill](https://img.shields.io/badge/Codex-Skill-111111)](skills/readme-craft) [![Claude Code](https://img.shields.io/badge/Claude%20Code-Skill-D97757)](skills/readme-craft) [![Languages](https://img.shields.io/badge/Languages-8-0EA5E9)](#-multilingual-readmes) [![Privacy Scan](https://img.shields.io/badge/README%20paths-blocked-EF4444)](#-safety-and-boundaries)

<br>

<table>
<tr><td align="left">

🧾 &nbsp;Your README looks polished, but versions, features, or install commands have drifted from the repository?<br>
🌍 &nbsp;Badges, language links, anchors, and diagrams keep breaking after every redesign?<br>
🔒 &nbsp;Local paths, old account names, or private examples may slip into a public release?

</td></tr>
</table>

### ✨ readme-craft turns repository evidence into a public README and validates the result.

**Repository → fact ledger → README system → multilingual sync → render and audit**

<br>

[✨ Highlights](#-highlights) · [⚡ Install](#-install) · [🚀 Usage](#-usage) · [🧭 Workflow](#-workflow) · [🌍 Languages](#-multilingual-readmes) · [🧪 Validation](#-validation) · [🛡 Safety](#-safety-and-boundaries) · [📂 Structure](#-project-structure) · [📌 Notes](#-notes)

[**English**](README.md) · [**简体中文**](docs/lang/README_ZH.md) · [**Español**](docs/lang/README_ES.md) · [**Deutsch**](docs/lang/README_DE.md) · [**日本語**](docs/lang/README_JA.md) · [**Русский**](docs/lang/README_RU.md) · [**Português**](docs/lang/README_PT.md) · [**한국어**](docs/lang/README_KO.md)

</div>

---

## ✨ Highlights

`readme-craft` is an evidence-first Skill for creating, rewriting, localizing, auditing, and visually refining public GitHub READMEs.

| Capability | What it does | Why it matters |
|---|---|---|
| **Repository inspection** | Reads code, manifests, releases, workflows, licenses, examples, and Git state before writing | README claims stay tied to evidence |
| **Adaptive structure** | Selects sections for tools, frameworks, research repositories, applications, and Skills | Each project gets a useful information hierarchy |
| **Visual system** | Builds a centered hero, two colorful badge rows, a pain box, navigation, compact tables, and consistent icons | The first screen becomes easier to scan |
| **Compact Mermaid** | Favors horizontal lanes, short labels, explicit colors, and rendered geometry checks | Workflow diagrams stop dominating the page |
| **Complete localization** | Keeps navigation, sections, tables, commands, links, and Mermaid topology synchronized | Every language remains a full README |
| **Deterministic audit** | Checks placeholders, local links, anchors, language self-links, badges, Mermaid styles, and private paths | Repeated checks become fast and reviewable |

The Skill keeps a short core workflow in `SKILL.md`. Detailed design and verification rules load only when the task needs them.

---

## ⚡ Install

Give your Agent this line:

> Install the `readme-craft` Skill from `https://github.com/bycht/readme-craft/tree/main/skills/readme-craft`.

Start a new Agent turn after installation so the Skill index refreshes.

<details>
<summary><b>🪟 Install manually for Codex on Windows</b></summary>

<br>

```powershell
# Clone the public repository
git clone --depth=1 https://github.com/bycht/readme-craft "$env:TEMP\readme-craft"

# Copy only the installable Skill directory
$source = Join-Path $env:TEMP 'readme-craft\skills\readme-craft'
$target = Join-Path $env:USERPROFILE '.agents\skills\readme-craft'

if (Test-Path -LiteralPath $target) {
  throw "Skill already exists at $target"
}

New-Item -ItemType Directory -Path (Split-Path $target) -Force | Out-Null
Copy-Item -LiteralPath $source -Destination $target -Recurse
```

Installed location:

```text
%USERPROFILE%\.agents\skills\readme-craft
```

</details>

<details>
<summary><b>🐧 Install manually for Codex on macOS or Linux</b></summary>

<br>

```bash
# Clone the public repository
git clone --depth=1 https://github.com/bycht/readme-craft /tmp/readme-craft

# Copy only the installable Skill directory
test ! -e ~/.agents/skills/readme-craft || exit 1
mkdir -p ~/.agents/skills
cp -R /tmp/readme-craft/skills/readme-craft ~/.agents/skills/
```

</details>

<details>
<summary><b>🤖 Install for Claude Code</b></summary>

<br>

```bash
# Clone and install the Skill for Claude Code
git clone --depth=1 https://github.com/bycht/readme-craft /tmp/readme-craft
test ! -e ~/.claude/skills/readme-craft || exit 1
mkdir -p ~/.claude/skills
cp -R /tmp/readme-craft/skills/readme-craft ~/.claude/skills/
```

</details>

---

## 🚀 Usage

Create a README from an existing repository:

```text
Use $readme-craft to inspect this repository and create a factual public README.
```

Redesign an existing README:

```text
Use $readme-craft to improve the hero, badges, navigation, tables, and Mermaid diagrams. Preserve verified content.
```

Build the complete language set:

```text
Use $readme-craft to add English, 简体中文, Español, Deutsch, 日本語, Русский, Português, and 한국어 READMEs with synchronized links and structure.
```

Run an audit without editing:

```text
Use $readme-craft to audit this README for factual drift, broken links, missing language self-links, private paths, and oversized Mermaid diagrams. Do not edit files.
```

The Skill inspects discoverable repository facts first. It asks for user input only when a missing choice would materially change the README.

---

## 🧭 Workflow

```mermaid
flowchart LR
    A([Repository]) --> B[Inspect facts] --> C[Claim ledger] --> D[Write README] --> E[Localize] --> F[Validator] --> G[GitHub render] --> H([Publish])
    I([User intent]) --> D
    F -. issues .-> J[Fix links · privacy · layout]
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

Repository evidence drives the claim ledger. The validator and rendered preview feed corrections back into the README before publication.

---

## 🌍 Multilingual READMEs

For a new multilingual repository, the default layout is:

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

Existing localization layouts remain supported. The Skill preserves additional languages such as `繁體中文` and recalculates links for nested editions.

Every full language page keeps:

- the same hero and badge destinations
- equivalent sections and tables
- the same Mermaid topology with translated labels
- complete language navigation in a consistent order
- a self-link for the current language
- adjusted relative paths from its own directory

---

## 🧪 Validation

Run the bundled validator from the target repository:

```bash
# Audit all README files under the current repository
python /path/to/readme-craft/scripts/validate_readme.py .
```

From a default Codex installation on Windows:

```powershell
# Audit the current repository
python "$env:USERPROFILE\.agents\skills\readme-craft\scripts\validate_readme.py" .
```

The validator reports errors and warnings for:

| Check | Examples |
|---|---|
| **Template completeness** | unresolved template placeholder values |
| **Local navigation** | missing files, directories, or Markdown anchors |
| **Language parity** | missing languages, inconsistent order, or incorrect self-links |
| **Visual hygiene** | too few badges, missing red boundary badge, or tables wider than four columns |
| **Mermaid hygiene** | missing explicit colors or excessive convergence into one node |
| **Privacy** | user directories, AppData temp paths, or credential-like values |

Visual changes still require rendered inspection. The verification guide covers GitHub Markdown, Mermaid CLI geometry, a `1200 × 900` browser check, and remote confirmation after publication.

---

## 🛡 Safety and boundaries

| Topic | Current behavior |
|---|---|
| **Repository changes** | Preserves unrelated worktree changes and limits staging to the active task |
| **Private paths** | Validator treats concrete Windows, macOS, Linux home, and AppData paths as errors |
| **Credentials** | Validator catches common credential-like assignments; a separate secret scanner remains useful |
| **Claims** | Skill requires evidence for versions, releases, CI, platform support, safety, and performance |
| **Git history** | History remains unchanged unless the user separately authorizes rewriting it |
| **Runtime enforcement** | Agent instructions guide the workflow; the Python validator provides deterministic local checks |

> 📌 Public contact details and intentional examples need human judgment. Review every privacy warning before publication.

---

## 📂 Project structure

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

Only `skills/readme-craft/` belongs in the host's Skill directory.

---

## 📌 Notes

- The validator requires Python `3.10+` and uses only the standard library.
- GitHub metadata and rendered-page checks need network access when the task includes them.
- GUI projects may still benefit from a small number of real screenshots.
- The Skill does not rewrite Git history during a normal README task.

Issues and pull requests are welcome.

---

<div align="center">

**README polish is useful when every claim remains inspectable.**

<br>

MIT License · Maintained by [bycht](https://github.com/bycht)

</div>
