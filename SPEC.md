# Pack Format Specification (`SPEC.md`)

Every instruction pack in this repository uses Markdown with a small YAML frontmatter header so it can be validated automatically and exported to multiple AI coding tools.

## Categories & Token Budgets

| Directory | Purpose | Loading Behavior | Max Estimated Tokens |
| :--- | :--- | :--- | :--- |
| `rules/` | Core behavioral guardrails (Git, verification, safety) | Always-on | **250** |
| `stacks/` | Language/framework conventions & commands | Glob-scoped or project-level | **400** |
| `skills/<name>/SKILL.md` | Step-by-step workflows (debugging, PR review) | On-demand | **600** |

> Token estimates are approximated by `scripts/sync.py` (`ceil(len(body_chars) / 4)`), excluding frontmatter.

## Required Frontmatter Fields

```yaml
---
name: git-workflow
category: rule            # rule | stack | skill
description: Concise 1-line summary of what this pack enforces or does.
prevents: Unrequested commits, force-pushes, or noisy commit messages.
globs: ["**/*"]           # Optional; used when exporting to Cursor .mdc
targets: [agents, claude, cursor, copilot]
last_tested: 2026-12-09
---
```

### Field Reference
- **`name`** (string, required): Kebab-case identifier matching the filename (or parent directory for `SKILL.md`).
- **`category`** (string, required): One of `rule`, `stack`, or `skill`.
- **`description`** (string, required): Single-line description; also used by `SKILL.md` and `.mdc` triggers.
- **`prevents`** (string, required): The concrete agent failure mode this pack addresses.
- **`globs`** (list of strings, optional): File globs for scoped tools like Cursor `.mdc` (e.g., `["**/*.py"]`).
- **`targets`** (list of strings, required): Compatible export targets (`agents`, `claude`, `cursor`, `copilot`).
- **`last_tested`** (YYYY-MM-DD, required): Date the pack was last verified against a coding agent.

## Writing Style Guidelines

- Use **imperative bullets** (`Run ...`, `Never ...`, `Prefer ...`).
- Put **exact commands** (test, lint, typecheck) in backticks where applicable.
- Avoid motivational prose, redundant explanations, and generic advice.
