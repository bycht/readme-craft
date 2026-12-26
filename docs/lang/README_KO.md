<div align="center">

# 📝 readme-craft

### *README가 저장소에서 실제로 할 수 있는 일을 증명하게 하세요.*

[![License: MIT](https://img.shields.io/badge/License-MIT-EAB308.svg)](../../LICENSE) [![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-7C3AED?logo=python&logoColor=white)](../../skills/readme-craft/scripts/validate_readme.py) [![AgentSkills](https://img.shields.io/badge/AgentSkills-compatible-65A30D)](https://agentskills.io) [![GitHub Markdown](https://img.shields.io/badge/Markdown-GitHub-2563EB?logo=github&logoColor=white)](#-검증) [![Stars](https://img.shields.io/github/stars/bycht/readme-craft?style=social&cacheSeconds=300&v=1)](https://github.com/bycht/readme-craft)

[![Codex Skill](https://img.shields.io/badge/Codex-Skill-111111)](../../skills/readme-craft) [![Claude Code](https://img.shields.io/badge/Claude%20Code-Skill-D97757)](../../skills/readme-craft) [![Languages](https://img.shields.io/badge/Languages-8-0EA5E9)](#-다국어-readme) [![Privacy Scan](https://img.shields.io/badge/README%20paths-blocked-EF4444)](#-안전과-범위)

<br>

<table>
<tr><td align="left">

🧾 &nbsp;README는 세련돼 보이지만 버전, 기능 또는 설치 명령이 저장소의 실제 상태와 달라졌나요?<br>
🌍 &nbsp;디자인을 바꿀 때마다 배지, 언어 링크, 앵커, 다이어그램이 계속 깨지나요?<br>
🔒 &nbsp;로컬 경로, 이전 계정 이름 또는 비공개 예제가 공개 릴리스에 섞일 수 있나요?

</td></tr>
</table>

### ✨ readme-craft는 저장소의 근거를 공개 README로 전환하고 결과를 검증합니다.

**저장소 → 사실 기록 → README 시스템 → 다국어 동기화 → 렌더링 및 감사**

<br>

[✨ 주요 기능](#-주요-기능) · [⚡ 설치](#-설치) · [🚀 사용법](#-사용법) · [🧭 워크플로](#-워크플로) · [🌍 언어](#-다국어-readme) · [🧪 검증](#-검증) · [🛡 안전](#-안전과-범위) · [📂 구조](#-프로젝트-구조) · [📌 참고 사항](#-참고-사항)

[**English**](../../README.md) · [**简体中文**](README_ZH.md) · [**Español**](README_ES.md) · [**Deutsch**](README_DE.md) · [**日本語**](README_JA.md) · [**Русский**](README_RU.md) · [**Português**](README_PT.md) · [**한국어**](README_KO.md)

</div>

---

## ✨ 주요 기능

`readme-craft`는 공개 GitHub README를 생성, 재작성, 현지화, 감사하고 시각적으로 다듬는 근거 우선 Skill입니다.

| 기능 | 수행 작업 | 중요한 이유 |
|---|---|---|
| **저장소 검사** | 작성 전에 코드, 매니페스트, 릴리스, 워크플로, 라이선스, 예제, Git 상태를 읽습니다 | README의 주장이 근거와 연결된 상태로 유지됩니다 |
| **적응형 구조** | 도구, 프레임워크, 연구 저장소, 애플리케이션, Skill에 맞는 섹션을 선택합니다 | 각 프로젝트에 유용한 정보 계층을 제공합니다 |
| **시각 시스템** | 가운데 정렬된 히어로, 두 줄의 다채로운 배지, 문제 상자, 탐색 링크, 간결한 표, 일관된 아이콘을 구성합니다 | 첫 화면을 더 빠르게 훑어볼 수 있습니다 |
| **간결한 Mermaid** | 가로 레인, 짧은 라벨, 명시적인 색상, 렌더링된 도형 검사를 우선합니다 | 워크플로 다이어그램이 페이지에서 차지하는 비중을 줄입니다 |
| **완전한 현지화** | 탐색, 섹션, 표, 명령, 링크, Mermaid 토폴로지를 동기화합니다 | 모든 언어가 완전한 README를 유지합니다 |
| **결정론적 감사** | 플레이스홀더, 로컬 링크, 앵커, 언어별 자기 링크, 배지, Mermaid 스타일, 비공개 경로를 검사합니다 | 반복 검사가 빠르고 검토하기 쉬워집니다 |

Skill은 짧은 핵심 워크플로를 `SKILL.md`에 유지합니다. 세부 디자인 및 검증 규칙은 작업에 필요할 때만 불러옵니다.

---

## ⚡ 설치

Agent에게 다음 문장을 전달하세요:

> `https://github.com/bycht/readme-craft/tree/main/skills/readme-craft`에서 `readme-craft` Skill을 설치하세요.

설치 후 Skill 인덱스가 새로 고쳐지도록 새 Agent 턴을 시작하세요.

<details>
<summary><b>🪟 Windows에서 Codex에 수동 설치</b></summary>

<br>

```powershell
# 공개 저장소 복제
git clone --depth=1 https://github.com/bycht/readme-craft "$env:TEMP\readme-craft"

# 설치 가능한 Skill 디렉터리만 복사
$source = Join-Path $env:TEMP 'readme-craft\skills\readme-craft'
$target = Join-Path $env:USERPROFILE '.agents\skills\readme-craft'

if (Test-Path -LiteralPath $target) {
  throw "Skill already exists at $target"
}

New-Item -ItemType Directory -Path (Split-Path $target) -Force | Out-Null
Copy-Item -LiteralPath $source -Destination $target -Recurse
```

설치 위치:

```text
%USERPROFILE%\.agents\skills\readme-craft
```

</details>

<details>
<summary><b>🐧 macOS 또는 Linux에서 Codex에 수동 설치</b></summary>

<br>

```bash
# 공개 저장소 복제
git clone --depth=1 https://github.com/bycht/readme-craft /tmp/readme-craft

# 설치 가능한 Skill 디렉터리만 복사
test ! -e ~/.agents/skills/readme-craft || exit 1
mkdir -p ~/.agents/skills
cp -R /tmp/readme-craft/skills/readme-craft ~/.agents/skills/
```

</details>

<details>
<summary><b>🤖 Claude Code에 설치</b></summary>

<br>

```bash
# Claude Code용 Skill 복제 및 설치
git clone --depth=1 https://github.com/bycht/readme-craft /tmp/readme-craft
test ! -e ~/.claude/skills/readme-craft || exit 1
mkdir -p ~/.claude/skills
cp -R /tmp/readme-craft/skills/readme-craft ~/.claude/skills/
```

</details>

---

## 🚀 사용법

기존 저장소에서 README를 생성합니다:

```text
$readme-craft를 사용하여 이 저장소를 검사하고 사실에 기반한 공개 README를 생성하세요.
```

기존 README를 새롭게 디자인합니다:

```text
$readme-craft를 사용하여 히어로, 배지, 탐색, 표, Mermaid 다이어그램을 개선하세요. 검증된 내용은 유지하세요.
```

전체 언어 세트를 구성합니다:

```text
$readme-craft를 사용하여 링크와 구조가 동기화된 English, 简体中文, Español, Deutsch, 日本語, Русский, Português, 한국어 README를 추가하세요.
```

파일을 편집하지 않고 감사를 실행합니다:

```text
$readme-craft를 사용하여 이 README의 사실 불일치, 깨진 링크, 누락된 언어별 자기 링크, 비공개 경로, 지나치게 큰 Mermaid 다이어그램을 감사하세요. 파일을 편집하지 마세요.
```

Skill은 먼저 발견할 수 있는 저장소의 사실을 검사합니다. 누락된 선택이 README를 크게 바꿀 때만 사용자에게 입력을 요청합니다.

---

## 🧭 워크플로

```mermaid
flowchart LR
    A([저장소]) --> B[사실 검사] --> C[주장 기록] --> D[README 작성] --> E[현지화] --> F[검증기] --> G[GitHub 렌더링] --> H([게시])
    I([사용자 의도]) --> D
    F -. 문제 .-> J[링크 · 개인정보 · 레이아웃 수정]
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

저장소의 근거는 주장 기록의 기준이 됩니다. 게시 전에 검증기와 렌더링된 미리 보기에서 발견한 수정 사항을 README에 반영합니다.

---

## 🌍 다국어 README

새 다국어 저장소의 기본 레이아웃은 다음과 같습니다:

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

기존 현지화 레이아웃도 계속 지원합니다. Skill은 `繁體中文`과 같은 추가 언어를 보존하고 중첩된 에디션의 링크를 다시 계산합니다.

각 언어의 전체 페이지는 다음 요소를 유지합니다:

- 동일한 히어로 및 배지 링크 대상
- 동등한 섹션 및 표
- 번역된 라벨을 적용한 동일한 Mermaid 토폴로지
- 일관된 순서의 완전한 언어 탐색
- 현재 언어를 가리키는 자기 링크
- 자체 디렉터리를 기준으로 조정된 상대 경로

---

## 🧪 검증

대상 저장소에서 포함된 검증기를 실행하세요:

```bash
# 현재 저장소 아래의 모든 README 파일 감사
python /path/to/readme-craft/scripts/validate_readme.py .
```

Windows의 기본 Codex 설치에서는 다음과 같이 실행합니다:

```powershell
# 현재 저장소 감사
python "$env:USERPROFILE\.agents\skills\readme-craft\scripts\validate_readme.py" .
```

검증기는 다음 항목의 오류와 경고를 보고합니다:

| 검사 | 예시 |
|---|---|
| **템플릿 완전성** | 해결되지 않은 템플릿 자리표시자 값 |
| **로컬 탐색** | 누락된 파일, 디렉터리 또는 Markdown 앵커 |
| **언어 동등성** | 누락된 언어, 일관되지 않은 순서 또는 잘못된 언어별 자기 링크 |
| **시각적 위생** | 너무 적은 배지, 누락된 빨간색 경계 배지 또는 네 열을 초과하는 표 |
| **Mermaid 위생** | 명시적 색상 누락 또는 하나의 노드에 지나치게 집중되는 연결 |
| **개인정보 보호** | 사용자 디렉터리, AppData 임시 경로 또는 자격 증명과 유사한 값 |

시각적 변경 사항은 렌더링 결과도 검사해야 합니다. 검증 가이드는 GitHub Markdown, Mermaid CLI 도형, `1200 × 900` 브라우저 검사, 게시 후 원격 확인을 다룹니다.

---

## 🛡 안전과 범위

| 주제 | 현재 동작 |
|---|---|
| **저장소 변경 사항** | 관련 없는 작업 트리 변경 사항을 보존하고 스테이징 범위를 활성 작업으로 제한합니다 |
| **비공개 경로** | 검증기는 Windows, macOS, Linux의 구체적인 홈 디렉터리 경로와 AppData 경로를 오류로 처리합니다 |
| **자격 증명** | 검증기는 일반적인 자격 증명 형태의 할당을 감지합니다. 별도의 비밀 정보 스캐너도 유용합니다 |
| **주장** | Skill은 버전, 릴리스, CI, 플랫폼 지원, 안전성, 성능에 대한 근거를 요구합니다 |
| **Git 기록** | 사용자가 기록 재작성을 별도로 승인할 때까지 기록을 변경하지 않습니다 |
| **런타임 적용** | Agent 지침이 워크플로를 안내하며 Python 검증기가 결정론적 로컬 검사를 제공합니다 |

> 📌 공개 연락처 정보와 의도적으로 포함한 예제는 사람의 판단이 필요합니다. 게시 전에 모든 개인정보 경고를 검토하세요.

---

## 📂 프로젝트 구조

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

호스트의 Skill 디렉터리에는 `skills/readme-craft/`만 포함하면 됩니다.

---

## 📌 참고 사항

- 검증기는 Python `3.10+`가 필요하며 표준 라이브러리만 사용합니다.
- 작업에 GitHub 메타데이터 및 렌더링된 페이지 검사가 포함되면 네트워크 접근이 필요합니다.
- GUI 프로젝트에는 소수의 실제 스크린샷이 도움이 될 수 있습니다.
- Skill은 일반적인 README 작업 중에 Git 기록을 재작성하지 않습니다.

Issues와 pull requests를 환영합니다.

---

<div align="center">

**모든 주장을 계속 검증할 수 있을 때 README 개선이 유용합니다.**

<br>

MIT License · [bycht](https://github.com/bycht)가 유지 관리

</div>
