# README visual system

Use this reference when designing or revising the visible structure of a README.

## Hero anatomy

Keep the following order inside `<div align="center">`:

1. one H1 with at most one project icon
2. italic H3 tagline
3. two badge rows
4. three-line pain box
5. one-sentence value statement
6. one bold input-to-result flow
7. section navigation
8. language navigation

Close the centered container before the first horizontal rule.

## Badge system

Target two rows of `5 + 4` badges. Use `4 + 4` when the repository cannot support nine meaningful claims.

Recommended first row:

- license
- primary language or runtime
- verified release, status, or compatibility fact
- repository type or platform
- GitHub stars

Recommended second row:

- operating system or integration target
- core capability
- processing or privacy behavior
- red boundary or safety behavior

Use at least four color families across the two rows. Keep adjacent badges visually distinct. Use a red badge only for a fact such as `Backtest only`, `Deletes never`, `Conflicts stop`, `Local processing`, or another material constraint.

Reject badges for CI, coverage, releases, security, privacy, production readiness, or compatibility when the repository lacks evidence.

## Pain box

Use one single-cell table with three short lines:

```markdown
<table>
<tr><td align="left">

🧪 &nbsp;{{Concrete pain one}}<br>
💸 &nbsp;{{Concrete pain two}}<br>
🗂️ &nbsp;{{Concrete pain three}}

</td></tr>
</table>
```

Write recognisable situations. Keep each line short enough to remain readable on a laptop viewport.

## Navigation and icons

Match every navigation icon and label to its target heading.

Use stable title icons:

- `📣` updates or snapshot
- `✨` highlights
- `⚡` install
- `🚀` usage or reproduction
- `🎬` demo
- `🧭` workflow
- `🛡` safety
- `📂` structure
- `📌` notes and limitations

Avoid `🆕` and `⚠️` in headings. GitHub font environments can render them inconsistently.

## Language navigation

Use this order when the complete language set is requested:

```markdown
[**English**](README.md) · [**简体中文**](docs/lang/README_ZH.md) · [**Español**](docs/lang/README_ES.md) · [**Deutsch**](docs/lang/README_DE.md) · [**日本語**](docs/lang/README_JA.md) · [**Русский**](docs/lang/README_RU.md) · [**Português**](docs/lang/README_PT.md) · [**한국어**](docs/lang/README_KO.md)
```

Inside `docs/lang/`, link English with `../../README.md` and link sibling languages by filename.

Preserve an existing `繁體中文` page and the repository's established localization layout. Recalculate relative links for nested editions such as `lite/docs/lang/`.

## Project profiles

Choose sections from the repository type:

- Skill or local tool: Highlights → Install → Usage → Demo → Safety → Structure → Notes
- framework: Editions → Components → Workflow → Generated files → Install → Usage → Principles → Example → Structure → Notes
- research repository: Snapshot → Tracks → Results → Research areas → Install → Reproduce → Methodology → Data → Structure → Limitations
- release application: What's new → Capabilities → Install → Usage → Demo → Features → Privacy → Build → Notes → Changelog

Treat these as starting profiles. Remove any section that lacks useful evidence.

## Tables

- Use four columns or fewer.
- Bold or code-format the first column for scanability.
- Move long explanations below the table.
- Use separate tables when rows represent different lifecycle stages.
- Keep a table only when exact field-to-field comparison helps the reader.

## Mermaid palette

| Meaning | Fill | Stroke | Width |
|---|---|---|---:|
| Human input or start | `#FEF3C7` | `#F59E0B` | `2px` |
| Tool, Skill, or action | `#DBEAFE` | `#3B82F6` | `2px` |
| Core artifact | `#EDE9FE` | `#8B5CF6` | `2px` |
| Neutral output | `#F1F5F9` | `#64748B` | `1px` |
| Optional output | `#F8FAFC` | `#94A3B8` | `1px` dashed |
| Success or final result | `#DCFCE7` | `#22C55E` | `2px` |
| Cost, failure, or guardrail | `#FEF2F2` | `#EF4444` | `1px` |
| Decision | `#FFFBEB` | `#F59E0B` | `1px` |
| Continuation state | `#F0FDF4` | `#22C55E` | `1px` |

Always add `color:#000`.

## Compact workflow patterns

Prefer a three-lane horizontal flow when one input feeds several research or product tracks:

```mermaid
flowchart LR
    A([Input])

    A --> B[Track one] --> E[Check] --> F[Result] --> L([Recorded outcome])
    A --> C[Track two] --> G[Search] --> H[Validation] --> I[Cost check] --> L
    A --> D[Track three] --> J[Model one] --> K[Model two] --> L
```

This shape usually produces five to six columns and three rows. It remains legible while keeping height near nearby README diagrams.

When nodes have no meaningful order, group them into one artifact node or retain a small parallel branch. Do not invent causal order solely to reduce height.

For a Mermaid mindmap, keep three to four first-level branches and no more than two information levels. The flowchart palette does not need to be applied node by node to a mindmap.

## Writing tone

- State facts directly.
- Replace promotional adjectives with observable behavior.
- Give limitations equal visual weight.
- Show a working command or result before long explanation.
- Remove statements about which README, branch, author, or repository inspired the presentation.
- Keep headings and navigation task-oriented.
