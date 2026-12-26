<div align="center">

# 📝 readme-craft

### *Faça o README provar o que o repositório realmente consegue fazer.*

[![License: MIT](https://img.shields.io/badge/License-MIT-EAB308.svg)](../../LICENSE) [![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-7C3AED?logo=python&logoColor=white)](../../skills/readme-craft/scripts/validate_readme.py) [![AgentSkills](https://img.shields.io/badge/AgentSkills-compatible-65A30D)](https://agentskills.io) [![GitHub Markdown](https://img.shields.io/badge/Markdown-GitHub-2563EB?logo=github&logoColor=white)](#-validação) [![Stars](https://img.shields.io/github/stars/bycht/readme-craft?style=social&cacheSeconds=300&v=1)](https://github.com/bycht/readme-craft)

[![Codex Skill](https://img.shields.io/badge/Codex-Skill-111111)](../../skills/readme-craft) [![Claude Code](https://img.shields.io/badge/Claude%20Code-Skill-D97757)](../../skills/readme-craft) [![Languages](https://img.shields.io/badge/Languages-8-0EA5E9)](#-readmes-multilíngues) [![Privacy Scan](https://img.shields.io/badge/README%20paths-blocked-EF4444)](#-segurança-e-limites)

<br>

<table>
<tr><td align="left">

🧾 &nbsp;Seu README parece bem elaborado, mas as versões, funcionalidades ou instruções de instalação se distanciaram do repositório?<br>
🌍 &nbsp;Os badges, links de idiomas, âncoras e diagramas continuam quebrando após cada reformulação?<br>
🔒 &nbsp;Caminhos locais, nomes de contas antigas ou exemplos privados podem acabar em uma versão pública?

</td></tr>
</table>

### ✨ readme-craft transforma evidências do repositório em um README público e valida o resultado.

**Repositório → registro de fatos → sistema de README → sincronização multilíngue → renderização e auditoria**

<br>

[✨ Destaques](#-destaques) · [⚡ Instalação](#-instalação) · [🚀 Uso](#-uso) · [🧭 Fluxo de trabalho](#-fluxo-de-trabalho) · [🌍 Idiomas](#-readmes-multilíngues) · [🧪 Validação](#-validação) · [🛡 Segurança](#-segurança-e-limites) · [📂 Estrutura](#-estrutura-do-projeto) · [📌 Notas](#-notas)

[**English**](../../README.md) · [**简体中文**](README_ZH.md) · [**Español**](README_ES.md) · [**Deutsch**](README_DE.md) · [**日本語**](README_JA.md) · [**Русский**](README_RU.md) · [**Português**](README_PT.md) · [**한국어**](README_KO.md)

</div>

---

## ✨ Destaques

`readme-craft` é uma Skill que prioriza evidências para criar, reescrever, localizar, auditar e refinar visualmente READMEs públicos do GitHub.

| Capacidade | O que faz | Por que é importante |
|---|---|---|
| **Inspeção do repositório** | Lê código, manifestos, versões, fluxos de trabalho, licenças, exemplos e o estado do Git antes de escrever | As afirmações do README permanecem vinculadas a evidências |
| **Estrutura adaptável** | Seleciona seções para ferramentas, frameworks, repositórios de pesquisa, aplicativos e Skills | Cada projeto recebe uma hierarquia de informações útil |
| **Sistema visual** | Cria um hero centralizado, duas fileiras coloridas de badges, uma caixa de problemas, navegação, tabelas compactas e ícones consistentes | A primeira tela fica mais fácil de percorrer |
| **Mermaid compacto** | Prioriza faixas horizontais, rótulos curtos, cores explícitas e verificações da geometria renderizada | Os diagramas de fluxo deixam de dominar a página |
| **Localização completa** | Mantém navegação, seções, tabelas, comandos, links e topologia Mermaid sincronizados | Cada idioma preserva um README completo |
| **Auditoria determinística** | Verifica placeholders, links locais, âncoras, links do idioma atual, badges, estilos Mermaid e caminhos privados | Verificações repetidas tornam-se rápidas e fáceis de revisar |

A Skill mantém um fluxo de trabalho principal curto em `SKILL.md`. As regras detalhadas de design e verificação são carregadas somente quando a tarefa precisa delas.

---

## ⚡ Instalação

Forneça esta linha ao seu Agent:

> Instale a Skill `readme-craft` a partir de `https://github.com/bycht/readme-craft/tree/main/skills/readme-craft`.

Inicie um novo turno do Agent após a instalação para atualizar o índice de Skills.

<details>
<summary><b>🪟 Instalação manual para o Codex no Windows</b></summary>

<br>

```powershell
# Clonar o repositório público
git clone --depth=1 https://github.com/bycht/readme-craft "$env:TEMP\readme-craft"

# Copiar apenas o diretório instalável da Skill
$source = Join-Path $env:TEMP 'readme-craft\skills\readme-craft'
$target = Join-Path $env:USERPROFILE '.agents\skills\readme-craft'

if (Test-Path -LiteralPath $target) {
  throw "Skill already exists at $target"
}

New-Item -ItemType Directory -Path (Split-Path $target) -Force | Out-Null
Copy-Item -LiteralPath $source -Destination $target -Recurse
```

Local de instalação:

```text
%USERPROFILE%\.agents\skills\readme-craft
```

</details>

<details>
<summary><b>🐧 Instalação manual para o Codex no macOS ou Linux</b></summary>

<br>

```bash
# Clonar o repositório público
git clone --depth=1 https://github.com/bycht/readme-craft /tmp/readme-craft

# Copiar apenas o diretório instalável da Skill
test ! -e ~/.agents/skills/readme-craft || exit 1
mkdir -p ~/.agents/skills
cp -R /tmp/readme-craft/skills/readme-craft ~/.agents/skills/
```

</details>

<details>
<summary><b>🤖 Instalação para o Claude Code</b></summary>

<br>

```bash
# Clonar e instalar a Skill para o Claude Code
git clone --depth=1 https://github.com/bycht/readme-craft /tmp/readme-craft
test ! -e ~/.claude/skills/readme-craft || exit 1
mkdir -p ~/.claude/skills
cp -R /tmp/readme-craft/skills/readme-craft ~/.claude/skills/
```

</details>

---

## 🚀 Uso

Crie um README a partir de um repositório existente:

```text
Use $readme-craft para inspecionar este repositório e criar um README público baseado em fatos.
```

Reformule um README existente:

```text
Use $readme-craft para melhorar o hero, os badges, a navegação, as tabelas e os diagramas Mermaid. Preserve o conteúdo verificado.
```

Crie o conjunto completo de idiomas:

```text
Use $readme-craft para adicionar READMEs em English, 简体中文, Español, Deutsch, 日本語, Русский, Português e 한국어 com links e estrutura sincronizados.
```

Execute uma auditoria sem editar:

```text
Use $readme-craft para auditar este README em busca de divergências factuais, links quebrados, links ausentes para o idioma atual, caminhos privados e diagramas Mermaid grandes demais. Não edite os arquivos.
```

A Skill inspeciona primeiro os fatos detectáveis do repositório. Ela solicita informações ao usuário apenas quando uma escolha ausente mudaria o README de forma significativa.

---

## 🧭 Fluxo de trabalho

```mermaid
flowchart LR
    A([Repositório]) --> B[Inspecionar fatos] --> C[Registro de afirmações] --> D[Escrever README] --> E[Localizar] --> F[Validador] --> G[Renderização no GitHub] --> H([Publicar])
    I([Intenção do usuário]) --> D
    F -. problemas .-> J[Corrigir links · privacidade · layout]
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

As evidências do repositório orientam o registro de afirmações. O validador e a visualização renderizada retornam as correções ao README antes da publicação.

---

## 🌍 READMEs multilíngues

Para um novo repositório multilíngue, o layout padrão é:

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

Os layouts de localização existentes continuam compatíveis. A Skill preserva idiomas adicionais, como `繁體中文`, e recalcula os links para edições aninhadas.

Cada página completa de idioma mantém:

- o mesmo hero e os mesmos destinos dos badges
- seções e tabelas equivalentes
- a mesma topologia Mermaid com rótulos traduzidos
- navegação completa de idiomas em uma ordem consistente
- um link para o idioma atual
- caminhos relativos ajustados a partir do próprio diretório

---

## 🧪 Validação

Execute o validador incluído a partir do repositório de destino:

```bash
# Auditar todos os arquivos README no repositório atual
python /path/to/readme-craft/scripts/validate_readme.py .
```

A partir de uma instalação padrão do Codex no Windows:

```powershell
# Auditar o repositório atual
python "$env:USERPROFILE\.agents\skills\readme-craft\scripts\validate_readme.py" .
```

O validador relata erros e avisos para:

| Verificação | Exemplos |
|---|---|
| **Integridade do template** | valores de placeholder não resolvidos |
| **Navegação local** | arquivos, diretórios ou âncoras Markdown ausentes |
| **Paridade entre idiomas** | idiomas ausentes, ordem inconsistente ou links incorretos para o idioma atual |
| **Higiene visual** | poucos badges, badge vermelho de limite ausente ou tabelas com mais de quatro colunas |
| **Higiene do Mermaid** | cores explícitas ausentes ou convergência excessiva em um único nó |
| **Privacidade** | diretórios de usuário, caminhos temporários do AppData ou valores semelhantes a credenciais |

As alterações visuais ainda exigem inspeção da renderização. O guia de verificação abrange o GitHub Markdown, a geometria do Mermaid CLI, uma verificação no navegador em `1200 × 900` e a confirmação remota após a publicação.

---

## 🛡 Segurança e limites

| Tópico | Comportamento atual |
|---|---|
| **Alterações no repositório** | Preserva alterações não relacionadas na árvore de trabalho e limita o staging à tarefa ativa |
| **Caminhos privados** | O validador trata caminhos concretos de diretórios pessoais do Windows, macOS e Linux, além de caminhos do AppData, como erros |
| **Credenciais** | O validador detecta atribuições comuns semelhantes a credenciais; um scanner de segredos separado continua útil |
| **Afirmações** | A Skill exige evidências para versões, lançamentos, CI, compatibilidade com plataformas, segurança e desempenho |
| **Histórico do Git** | O histórico permanece inalterado, salvo quando o usuário autoriza separadamente sua reescrita |
| **Aplicação em tempo de execução** | As instruções do Agent orientam o fluxo de trabalho; o validador em Python fornece verificações locais determinísticas |

> 📌 Detalhes públicos de contato e exemplos intencionais exigem avaliação humana. Revise cada aviso de privacidade antes da publicação.

---

## 📂 Estrutura do projeto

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

Somente `skills/readme-craft/` deve ser colocado no diretório de Skills do host.

---

## 📌 Notas

- O validador requer Python `3.10+` e usa somente a biblioteca padrão.
- Os metadados do GitHub e as verificações da página renderizada precisam de acesso à rede quando fazem parte da tarefa.
- Projetos com GUI ainda podem se beneficiar de um pequeno número de capturas de tela reais.
- A Skill não reescreve o histórico do Git durante uma tarefa normal de README.

Issues e pull requests são bem-vindos.

---

<div align="center">

**O refinamento do README é útil quando cada afirmação continua verificável.**

<br>

Licença MIT · Mantido por [bycht](https://github.com/bycht)

</div>
