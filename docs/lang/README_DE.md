<div align="center">

# 📝 readme-craft

### *Lass das README belegen, was das Repository tatsächlich leisten kann.*

[![License: MIT](https://img.shields.io/badge/License-MIT-EAB308.svg)](../../LICENSE) [![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-7C3AED?logo=python&logoColor=white)](../../skills/readme-craft/scripts/validate_readme.py) [![AgentSkills](https://img.shields.io/badge/AgentSkills-compatible-65A30D)](https://agentskills.io) [![GitHub Markdown](https://img.shields.io/badge/Markdown-GitHub-2563EB?logo=github&logoColor=white)](#-validierung) [![Stars](https://img.shields.io/github/stars/bycht/readme-craft?style=social&cacheSeconds=300&v=1)](https://github.com/bycht/readme-craft)

[![Codex Skill](https://img.shields.io/badge/Codex-Skill-111111)](../../skills/readme-craft) [![Claude Code](https://img.shields.io/badge/Claude%20Code-Skill-D97757)](../../skills/readme-craft) [![Languages](https://img.shields.io/badge/Languages-8-0EA5E9)](#-mehrsprachige-readmes) [![Privacy Scan](https://img.shields.io/badge/README%20paths-blocked-EF4444)](#-sicherheit-und-grenzen)

<br>

<table>
<tr><td align="left">

🧾 &nbsp;Dein README sieht ausgefeilt aus, aber Versionen, Funktionen oder Installationsbefehle stimmen nicht mehr mit dem Repository überein?<br>
🌍 &nbsp;Badges, Sprachlinks, Anker und Diagramme gehen nach jeder Überarbeitung erneut kaputt?<br>
🔒 &nbsp;Lokale Pfade, alte Kontonamen oder private Beispiele könnten in eine öffentliche Veröffentlichung gelangen?

</td></tr>
</table>

### ✨ readme-craft verwandelt Repository-Belege in ein öffentliches README und validiert das Ergebnis.

**Repository → Faktenregister → README-System → mehrsprachige Synchronisierung → Rendering und Prüfung**

<br>

[✨ Funktionen](#-funktionen) · [⚡ Installation](#-installation) · [🚀 Verwendung](#-verwendung) · [🧭 Ablauf](#-arbeitsablauf) · [🌍 Sprachen](#-mehrsprachige-readmes) · [🧪 Validierung](#-validierung) · [🛡 Sicherheit](#-sicherheit-und-grenzen) · [📂 Struktur](#-projektstruktur) · [📌 Hinweise](#-hinweise)

[**English**](../../README.md) · [**简体中文**](README_ZH.md) · [**Español**](README_ES.md) · [**Deutsch**](README_DE.md) · [**日本語**](README_JA.md) · [**Русский**](README_RU.md) · [**Português**](README_PT.md) · [**한국어**](README_KO.md)

</div>

---

## ✨ Funktionen

`readme-craft` ist ein evidenzorientierter Skill zum Erstellen, Überarbeiten, Lokalisieren, Prüfen und visuellen Verfeinern öffentlicher GitHub-READMEs.

| Funktion | Was sie tut | Warum sie wichtig ist |
|---|---|---|
| **Repository-Prüfung** | Liest vor dem Schreiben Code, Manifeste, Releases, Workflows, Lizenzen, Beispiele und den Git-Status | Aussagen im README bleiben mit Belegen verknüpft |
| **Adaptive Struktur** | Wählt Abschnitte für Tools, Frameworks, Forschungs-Repositories, Anwendungen und Skills aus | Jedes Projekt erhält eine nützliche Informationshierarchie |
| **Visuelles System** | Erstellt einen zentrierten Hero-Bereich, zwei farbige Badge-Reihen, eine Problembox, Navigation, kompakte Tabellen und einheitliche Symbole | Der erste Bildschirm lässt sich leichter überblicken |
| **Kompaktes Mermaid** | Bevorzugt horizontale Bahnen, kurze Beschriftungen, explizite Farben und Prüfungen der gerenderten Geometrie | Workflow-Diagramme bleiben platzsparend |
| **Vollständige Lokalisierung** | Hält Navigation, Abschnitte, Tabellen, Befehle, Links und Mermaid-Topologie synchron | Jede Sprache behält ein vollständiges README |
| **Deterministische Prüfung** | Prüft Platzhalter, lokale Links, Anker, Sprach-Selbstlinks, Badges, Mermaid-Stile und private Pfade | Wiederholte Prüfungen werden schnell und nachvollziehbar |

Der Skill hält den zentralen Arbeitsablauf in `SKILL.md` kurz. Detaillierte Design- und Verifizierungsregeln werden nur geladen, wenn die Aufgabe sie benötigt.

---

## ⚡ Installation

Gib deinem Agent diese Zeile:

> Installiere den Skill `readme-craft` von `https://github.com/bycht/readme-craft/tree/main/skills/readme-craft`.

Starte nach der Installation einen neuen Agent-Turn, damit der Skill-Index aktualisiert wird.

<details>
<summary><b>🪟 Manuelle Installation für Codex unter Windows</b></summary>

<br>

```powershell
# Öffentliches Repository klonen
git clone --depth=1 https://github.com/bycht/readme-craft "$env:TEMP\readme-craft"

# Nur das installierbare Skill-Verzeichnis kopieren
$source = Join-Path $env:TEMP 'readme-craft\skills\readme-craft'
$target = Join-Path $env:USERPROFILE '.agents\skills\readme-craft'

if (Test-Path -LiteralPath $target) {
  throw "Skill already exists at $target"
}

New-Item -ItemType Directory -Path (Split-Path $target) -Force | Out-Null
Copy-Item -LiteralPath $source -Destination $target -Recurse
```

Installationsort:

```text
%USERPROFILE%\.agents\skills\readme-craft
```

</details>

<details>
<summary><b>🐧 Manuelle Installation für Codex unter macOS oder Linux</b></summary>

<br>

```bash
# Öffentliches Repository klonen
git clone --depth=1 https://github.com/bycht/readme-craft /tmp/readme-craft

# Nur das installierbare Skill-Verzeichnis kopieren
test ! -e ~/.agents/skills/readme-craft || exit 1
mkdir -p ~/.agents/skills
cp -R /tmp/readme-craft/skills/readme-craft ~/.agents/skills/
```

</details>

<details>
<summary><b>🤖 Installation für Claude Code</b></summary>

<br>

```bash
# Skill für Claude Code klonen und installieren
git clone --depth=1 https://github.com/bycht/readme-craft /tmp/readme-craft
test ! -e ~/.claude/skills/readme-craft || exit 1
mkdir -p ~/.claude/skills
cp -R /tmp/readme-craft/skills/readme-craft ~/.claude/skills/
```

</details>

---

## 🚀 Verwendung

Erstelle ein README aus einem bestehenden Repository:

```text
Verwende $readme-craft, um dieses Repository zu prüfen und ein faktenbasiertes öffentliches README zu erstellen.
```

Überarbeite ein bestehendes README:

```text
Verwende $readme-craft, um Hero-Bereich, Badges, Navigation, Tabellen und Mermaid-Diagramme zu verbessern. Behalte verifizierte Inhalte bei.
```

Erstelle den vollständigen Sprachsatz:

```text
Verwende $readme-craft, um READMEs in English, 简体中文, Español, Deutsch, 日本語, Русский, Português und 한국어 mit synchronisierten Links und Strukturen hinzuzufügen.
```

Führe eine Prüfung ohne Bearbeitung aus:

```text
Verwende $readme-craft, um dieses README auf Faktenabweichungen, defekte Links, fehlende Sprach-Selbstlinks, private Pfade und übergroße Mermaid-Diagramme zu prüfen. Bearbeite keine Dateien.
```

Der Skill prüft zuerst auffindbare Repository-Fakten. Er fragt nur dann nach Benutzereingaben, wenn eine fehlende Entscheidung das README wesentlich verändern würde.

---

## 🧭 Arbeitsablauf

```mermaid
flowchart LR
    A([Repository]) --> B[Fakten prüfen] --> C[Aussagenregister] --> D[README schreiben] --> E[Lokalisieren] --> F[Validator] --> G[GitHub-Rendering] --> H([Veröffentlichen])
    I([Benutzerabsicht]) --> D
    F -. Probleme .-> J[Links · Datenschutz · Layout korrigieren]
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

Repository-Belege fließen in das Aussagenregister ein. Vor der Veröffentlichung führen der Validator und die gerenderte Vorschau Korrekturen in das README zurück.

---

## 🌍 Mehrsprachige READMEs

Für ein neues mehrsprachiges Repository gilt standardmäßig diese Struktur:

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

Bestehende Lokalisierungsstrukturen bleiben unterstützt. Der Skill behält zusätzliche Sprachen wie `繁體中文` bei und berechnet Links für verschachtelte Editionen neu.

Jede vollständige Sprachseite behält:

- denselben Hero-Bereich und dieselben Badge-Ziele
- gleichwertige Abschnitte und Tabellen
- dieselbe Mermaid-Topologie mit übersetzten Beschriftungen
- eine vollständige Sprachnavigation in einheitlicher Reihenfolge
- einen Selbstlink für die aktuelle Sprache
- relative Pfade, die an das jeweilige Verzeichnis angepasst sind

---

## 🧪 Validierung

Führe den mitgelieferten Validator im Ziel-Repository aus:

```bash
# Alle README-Dateien im aktuellen Repository prüfen
python /path/to/readme-craft/scripts/validate_readme.py .
```

Aus einer standardmäßigen Codex-Installation unter Windows:

```powershell
# Aktuelles Repository prüfen
python "$env:USERPROFILE\.agents\skills\readme-craft\scripts\validate_readme.py" .
```

Der Validator meldet Fehler und Warnungen für:

| Prüfung | Beispiele |
|---|---|
| **Vollständigkeit der Vorlage** | nicht aufgelöste <code>&#123;&#123;placeholder&#125;&#125;</code>-Werte |
| **Lokale Navigation** | fehlende Dateien, Verzeichnisse oder Markdown-Anker |
| **Sprachparität** | fehlende Sprachen, uneinheitliche Reihenfolge oder fehlerhafte Selbstlinks |
| **Visuelle Qualität** | zu wenige Badges, fehlendes rotes Grenz-Badge oder Tabellen mit mehr als vier Spalten |
| **Mermaid-Qualität** | fehlende explizite Farben oder übermäßige Zusammenführung in einem Knoten |
| **Datenschutz** | Benutzerverzeichnisse, temporäre AppData-Pfade oder Werte mit Ähnlichkeit zu Zugangsdaten |

Visuelle Änderungen erfordern weiterhin eine gerenderte Prüfung. Der Verifizierungsleitfaden behandelt GitHub Markdown, die Geometrie der Mermaid CLI, eine Browserprüfung bei `1200 × 900` und die Remote-Bestätigung nach der Veröffentlichung.

---

## 🛡 Sicherheit und Grenzen

| Thema | Aktuelles Verhalten |
|---|---|
| **Repository-Änderungen** | Bewahrt unabhängige Änderungen im Arbeitsbaum und beschränkt das Staging auf die aktive Aufgabe |
| **Private Pfade** | Der Validator behandelt konkrete Benutzer-Home- und AppData-Pfade unter Windows, macOS und Linux als Fehler |
| **Zugangsdaten** | Der Validator erkennt gängige Zuweisungen mit Ähnlichkeit zu Zugangsdaten; ein separater Secret-Scanner bleibt sinnvoll |
| **Aussagen** | Der Skill verlangt Belege für Versionen, Releases, CI, Plattformunterstützung, Sicherheit und Leistung |
| **Git-Historie** | Die Historie bleibt unverändert, solange der Benutzer keine separate Genehmigung zum Umschreiben erteilt |
| **Durchsetzung zur Laufzeit** | Agent-Anweisungen steuern den Ablauf; der Python-Validator liefert deterministische lokale Prüfungen |

> 📌 Öffentliche Kontaktdaten und bewusst verwendete Beispiele erfordern menschliches Urteilsvermögen. Prüfe vor der Veröffentlichung jede Datenschutzwarnung.

---

## 📂 Projektstruktur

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

Nur `skills/readme-craft/` gehört in das Skill-Verzeichnis des Hostsystems.

---

## 📌 Hinweise

- Der Validator benötigt Python `3.10+` und verwendet ausschließlich die Standardbibliothek.
- GitHub-Metadaten und Prüfungen gerenderter Seiten benötigen Netzwerkzugriff, wenn die Aufgabe sie einschließt.
- GUI-Projekte können weiterhin von einigen wenigen echten Screenshots profitieren.
- Der Skill schreibt die Git-Historie während einer normalen README-Aufgabe nicht um.

Issues und Pull Requests sind willkommen.

---

<div align="center">

**README-Politur ist nützlich, wenn jede Aussage überprüfbar bleibt.**

<br>

MIT License · Gepflegt von [bycht](https://github.com/bycht)

</div>
