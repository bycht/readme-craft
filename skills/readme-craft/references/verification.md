# README verification

Use this checklist after content is complete and before publication.

## 1. Evidence audit

Verify claims against repository sources:

| Claim | Preferred evidence |
|---|---|
| License | `LICENSE` or `COPYING` |
| Release/version | release metadata, tag, or package metadata |
| CI status | workflow file and current check result |
| Supported runtime | manifest, lockfile, tested configuration, or code guard |
| Platform support | implementation and installation path |
| Safety behavior | code path, guardrail, or documented test |
| Research result | saved notebook output and matching sample window |

Remove or qualify any claim with incomplete evidence.

## 2. Naming and privacy audit

Search the current tree for:

- previous repository names and product spellings
- previous GitHub usernames
- personal and work email addresses
- `C:\Users\...`, `/Users/...`, `/home/...`, `AppData`, and temp paths
- access tokens, secrets, local proxies, private hosts, and copied account identifiers
- private test data and private screenshots

Use `rg` first. Exclude `.git` and binary blobs. Keep intentional public contact details only when the user wants them published.

Do not rewrite Git history as part of a normal README task.

## 3. Deterministic validation

Run from the skill directory or pass the script by absolute path:

```bash
python scripts/validate_readme.py /path/to/repository
```

Treat errors as blocking. Review warnings individually.

Also run:

```bash
git diff --check
git status --short
```

## 4. GitHub Markdown rendering

Render each README with GitHub Markdown when `gh` is available:

```powershell
gh api markdown --method POST -F "text=@README.md" -f mode=gfm -f context=OWNER/REPO
```

Repeat for every localized README. Confirm that the response contains the Mermaid enrichment block when Mermaid is present.

## 5. Mermaid geometry

Use Mermaid CLI when diagram size matters:

```bash
npx --yes --package @mermaid-js/mermaid-cli mmdc -i workflow.mmd -o workflow.svg -b transparent
```

Inspect the SVG `viewBox`.

- Prefer a workflow height near `200–350px` at approximately `1000px` README content width.
- Compare aspect ratio with nearby repository diagrams when the user supplies a visual reference.
- Check that GitHub controls do not hide the final node.
- Preserve readable labels after the diagram scales to the README column.

## 6. Browser QA

Use a real browser at `1200 × 900` when hero or diagram layout changed.

Inspect:

1. title and tagline hierarchy
2. two badge rows and color balance
3. red badge meaning
4. pain-box width
5. navigation wrapping
6. complete language row
7. Mermaid height and control overlap
8. table overflow
9. heading icon rendering

Repeat the check on the public GitHub page after pushing when publication is in scope.

## 7. Final remote checks

After pushing:

```bash
git fetch origin main
git rev-parse HEAD
git rev-parse origin/main
```

Confirm the remote README contains the expected content and the local worktree contains no task-owned changes.
