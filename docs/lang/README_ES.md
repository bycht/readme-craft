<div align="center">

# 📝 readme-craft

### *Haz que el README demuestre lo que el repositorio realmente puede hacer.*

[![License: MIT](https://img.shields.io/badge/License-MIT-EAB308.svg)](../../LICENSE) [![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-7C3AED?logo=python&logoColor=white)](../../skills/readme-craft/scripts/validate_readme.py) [![AgentSkills](https://img.shields.io/badge/AgentSkills-compatible-65A30D)](https://agentskills.io) [![GitHub Markdown](https://img.shields.io/badge/Markdown-GitHub-2563EB?logo=github&logoColor=white)](#-validación) [![Stars](https://img.shields.io/github/stars/bycht/readme-craft?style=social&cacheSeconds=300&v=1)](https://github.com/bycht/readme-craft)

[![Codex Skill](https://img.shields.io/badge/Codex-Skill-111111)](../../skills/readme-craft) [![Claude Code](https://img.shields.io/badge/Claude%20Code-Skill-D97757)](../../skills/readme-craft) [![Languages](https://img.shields.io/badge/Languages-8-0EA5E9)](#-readmes-multilingües) [![Privacy Scan](https://img.shields.io/badge/README%20paths-blocked-EF4444)](#-seguridad-y-límites)

<br>

<table>
<tr><td align="left">

🧾 &nbsp;¿Tu README luce pulido, pero las versiones, funciones o instrucciones de instalación se han desviado del repositorio?<br>
🌍 &nbsp;¿Los badges, enlaces de idioma, anclas y diagramas vuelven a romperse después de cada rediseño?<br>
🔒 &nbsp;¿Podrían filtrarse en una publicación pública rutas locales, nombres de cuentas antiguas o ejemplos privados?

</td></tr>
</table>

### ✨ readme-craft convierte la evidencia del repositorio en un README público y valida el resultado.

**Repositorio → registro de hechos → sistema README → sincronización multilingüe → renderizado y auditoría**

<br>

[✨ Funciones](#-funciones-destacadas) · [⚡ Instalación](#-instalación) · [🚀 Uso](#-uso) · [🧭 Flujo](#-flujo-de-trabajo) · [🌍 Idiomas](#-readmes-multilingües) · [🧪 Validación](#-validación) · [🛡 Seguridad](#-seguridad-y-límites) · [📂 Estructura](#-estructura-del-proyecto) · [📌 Notas](#-notas)

[**English**](../../README.md) · [**简体中文**](README_ZH.md) · [**Español**](README_ES.md) · [**Deutsch**](README_DE.md) · [**日本語**](README_JA.md) · [**Русский**](README_RU.md) · [**Português**](README_PT.md) · [**한국어**](README_KO.md)

</div>

---

## ✨ Funciones destacadas

`readme-craft` es un Skill centrado en la evidencia para crear, reescribir, localizar, auditar y perfeccionar visualmente READMEs públicos de GitHub.

| Capacidad | Qué hace | Por qué importa |
|---|---|---|
| **Inspección del repositorio** | Lee código, manifiestos, versiones publicadas, workflows, licencias, ejemplos y el estado de Git antes de escribir | Las afirmaciones del README permanecen vinculadas a la evidencia |
| **Estructura adaptable** | Selecciona secciones para herramientas, frameworks, repositorios de investigación, aplicaciones y Skills | Cada proyecto obtiene una jerarquía de información útil |
| **Sistema visual** | Crea un Hero centrado, dos filas de badges coloridos, un cuadro de problemas, navegación, tablas compactas e iconos coherentes | La primera pantalla resulta más fácil de recorrer |
| **Mermaid compacto** | Prioriza carriles horizontales, etiquetas breves, colores explícitos y comprobaciones de geometría renderizada | Los diagramas de flujo mantienen un tamaño contenido |
| **Localización completa** | Mantiene sincronizados la navegación, las secciones, las tablas, los comandos, los enlaces y la topología de Mermaid | Cada idioma conserva un README completo |
| **Auditoría determinista** | Comprueba placeholders, enlaces locales, anclas, enlaces al idioma actual, badges, estilos de Mermaid y rutas privadas | Las comprobaciones repetidas son rápidas y revisables |

El Skill mantiene un flujo de trabajo central breve en `SKILL.md`. Las reglas detalladas de diseño y verificación solo se cargan cuando la tarea las necesita.

---

## ⚡ Instalación

Dale a tu Agent esta línea:

> Instala el Skill `readme-craft` desde `https://github.com/bycht/readme-craft/tree/main/skills/readme-craft`.

Después de instalarlo, inicia un nuevo turno del Agent para que se actualice el índice de Skills.

<details>
<summary><b>🪟 Instalar manualmente para Codex en Windows</b></summary>

<br>

```powershell
# Clonar el repositorio público
git clone --depth=1 https://github.com/bycht/readme-craft "$env:TEMP\readme-craft"

# Copiar únicamente el directorio instalable del Skill
$source = Join-Path $env:TEMP 'readme-craft\skills\readme-craft'
$target = Join-Path $env:USERPROFILE '.agents\skills\readme-craft'

if (Test-Path -LiteralPath $target) {
  throw "Skill already exists at $target"
}

New-Item -ItemType Directory -Path (Split-Path $target) -Force | Out-Null
Copy-Item -LiteralPath $source -Destination $target -Recurse
```

Ubicación de la instalación:

```text
%USERPROFILE%\.agents\skills\readme-craft
```

</details>

<details>
<summary><b>🐧 Instalar manualmente para Codex en macOS o Linux</b></summary>

<br>

```bash
# Clonar el repositorio público
git clone --depth=1 https://github.com/bycht/readme-craft /tmp/readme-craft

# Copiar únicamente el directorio instalable del Skill
test ! -e ~/.agents/skills/readme-craft || exit 1
mkdir -p ~/.agents/skills
cp -R /tmp/readme-craft/skills/readme-craft ~/.agents/skills/
```

</details>

<details>
<summary><b>🤖 Instalar para Claude Code</b></summary>

<br>

```bash
# Clonar e instalar el Skill para Claude Code
git clone --depth=1 https://github.com/bycht/readme-craft /tmp/readme-craft
test ! -e ~/.claude/skills/readme-craft || exit 1
mkdir -p ~/.claude/skills
cp -R /tmp/readme-craft/skills/readme-craft ~/.claude/skills/
```

</details>

---

## 🚀 Uso

Crea un README a partir de un repositorio existente:

```text
Usa $readme-craft para inspeccionar este repositorio y crear un README público basado en hechos.
```

Rediseña un README existente:

```text
Usa $readme-craft para mejorar el Hero, los badges, la navegación, las tablas y los diagramas Mermaid. Conserva el contenido verificado.
```

Crea el conjunto completo de idiomas:

```text
Usa $readme-craft para añadir READMEs en English, 简体中文, Español, Deutsch, 日本語, Русский, Português y 한국어 con enlaces y estructura sincronizados.
```

Ejecuta una auditoría sin editar:

```text
Usa $readme-craft para auditar este README en busca de desviaciones fácticas, enlaces rotos, enlaces ausentes al idioma actual, rutas privadas y diagramas Mermaid sobredimensionados. No edites archivos.
```

El Skill inspecciona primero los hechos detectables del repositorio. Solo pide información al usuario cuando una decisión ausente cambiaría de forma sustancial el README.

---

## 🧭 Flujo de trabajo

```mermaid
flowchart LR
    A([Repositorio]) --> B[Inspeccionar hechos] --> C[Registro de afirmaciones] --> D[Escribir README] --> E[Localizar] --> F[Validador] --> G[Renderizado de GitHub] --> H([Publicar])
    I([Intención del usuario]) --> D
    F -. problemas .-> J[Corregir enlaces · privacidad · diseño]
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

La evidencia del repositorio alimenta el registro de afirmaciones. Antes de publicar, el validador y la vista previa renderizada devuelven las correcciones al README.

---

## 🌍 READMEs multilingües

Para un repositorio multilingüe nuevo, la estructura predeterminada es:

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

Las estructuras de localización existentes siguen siendo compatibles. El Skill conserva idiomas adicionales, como `繁體中文`, y vuelve a calcular los enlaces para ediciones anidadas.

Cada página de idioma completa mantiene:

- el mismo Hero y los mismos destinos de los badges
- secciones y tablas equivalentes
- la misma topología de Mermaid con etiquetas traducidas
- una navegación de idiomas completa y en un orden coherente
- un enlace a la página del idioma actual
- rutas relativas ajustadas desde su propio directorio

---

## 🧪 Validación

Ejecuta el validador incluido desde el repositorio de destino:

```bash
# Auditar todos los archivos README del repositorio actual
python /path/to/readme-craft/scripts/validate_readme.py .
```

Desde una instalación predeterminada de Codex en Windows:

```powershell
# Auditar el repositorio actual
python "$env:USERPROFILE\.agents\skills\readme-craft\scripts\validate_readme.py" .
```

El validador informa de errores y advertencias para:

| Comprobación | Ejemplos |
|---|---|
| **Integridad de la plantilla** | valores <code>&#123;&#123;placeholder&#125;&#125;</code> sin resolver |
| **Navegación local** | archivos, directorios o anclas de Markdown ausentes |
| **Paridad de idiomas** | idiomas ausentes, orden incoherente o enlaces incorrectos al idioma actual |
| **Higiene visual** | badges insuficientes, ausencia de un badge rojo de límite o tablas con más de cuatro columnas |
| **Higiene de Mermaid** | ausencia de colores explícitos o convergencia excesiva en un único nodo |
| **Privacidad** | directorios de usuario, rutas temporales de AppData o valores similares a credenciales |

Los cambios visuales aún requieren una inspección renderizada. La guía de verificación incluye GitHub Markdown, la geometría de Mermaid CLI, una comprobación del navegador a `1200 × 900` y la confirmación remota después de publicar.

---

## 🛡 Seguridad y límites

| Tema | Comportamiento actual |
|---|---|
| **Cambios en el repositorio** | Conserva los cambios no relacionados del árbol de trabajo y limita el staging a la tarea activa |
| **Rutas privadas** | El validador considera errores las rutas concretas de inicio de usuario de Windows, macOS y Linux, además de las rutas de AppData |
| **Credenciales** | El validador detecta asignaciones comunes similares a credenciales; un escáner de secretos separado sigue siendo útil |
| **Afirmaciones** | El Skill exige evidencia para versiones, publicaciones, CI, compatibilidad con plataformas, seguridad y rendimiento |
| **Historial de Git** | El historial se mantiene intacto salvo que el usuario autorice por separado su reescritura |
| **Aplicación en tiempo de ejecución** | Las instrucciones del Agent guían el flujo; el validador de Python aporta comprobaciones locales deterministas |

> 📌 Los datos públicos de contacto y los ejemplos intencionales requieren criterio humano. Revisa cada advertencia de privacidad antes de publicar.

---

## 📂 Estructura del proyecto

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

Solo `skills/readme-craft/` debe colocarse en el directorio de Skills del sistema anfitrión.

---

## 📌 Notas

- El validador requiere Python `3.10+` y solo utiliza la biblioteca estándar.
- Los metadatos de GitHub y las comprobaciones de páginas renderizadas necesitan acceso a la red cuando la tarea los incluye.
- Los proyectos con GUI pueden seguir beneficiándose de un pequeño número de capturas de pantalla reales.
- El Skill no reescribe el historial de Git durante una tarea normal de README.

Se aceptan issues y pull requests.

---

<div align="center">

**Pulir el README resulta útil cuando cada afirmación se puede inspeccionar.**

<br>

MIT License · Mantenido por [bycht](https://github.com/bycht)

</div>
