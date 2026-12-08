# Lean Rules

A curated, open-source collection of **modular, token-efficient** instructions, rules, skills, and stack packs for AI coding agents.

Most prompt/rule repositories dump thousands of tokens of generic advice into your agent's context window. **Lean Rules** takes the opposite approach: every pack is concise, opinionated, scoped to *when* it should load, and focused on preventing concrete failure modes.

## Repository Structure

```text
├── rules/       # Always-on guardrails (strictly <= 250 tokens each)
├── skills/      # On-demand procedural workflows (SKILL.md format, <= 600 tokens)
├── stacks/      # Language & framework packs (<= 400 tokens)
├── scripts/     # Zero-dependency validation & multi-tool export CLI
├── SPEC.md      # Canonical format & token budget specification
└── CONTRIBUTING.md
```

## Supported Targets

Author once in this repository's canonical Markdown + YAML frontmatter format, then export to your coding agent:

| Target Tool | Format / Output Path | Command |
| :--- | :--- | :--- |
| **Universal (`AGENTS.md`)** | `./AGENTS.md` | `python scripts/sync.py export --target agents --packs ...` |
| **Claude Code** | `./CLAUDE.md` | `python scripts/sync.py export --target claude --packs ...` |
| **Cursor** | `.cursor/rules/*.mdc` | `python scripts/sync.py export --target cursor --packs ...` |
| **GitHub Copilot** | `.github/copilot-instructions.md` | `python scripts/sync.py export --target copilot --packs ...` |
| **Agent Skills (`SKILL.md`)** | Copy `skills/<name>/` directly | Compatible out of the box |

## Quick Start

1. **Validate all packs** (frontmatter schema + token budgets):
   ```bash
   python scripts/sync.py validate
   ```

2. **List available packs** with their token estimates:
   ```bash
   python scripts/sync.py list
   ```

3. **Export selected packs** into your project:
   ```bash
   python scripts/sync.py export \
     --target agents \
     --packs rules/git-workflow rules/verification-first stacks/python-pytest \
     --out ./AGENTS.md
   ```

   Or export individual `.mdc` files for Cursor:
   ```bash
   python scripts/sync.py export \
     --target cursor \
     --packs rules/git-workflow stacks/typescript-nextjs \
     --out ./.cursor/rules
   ```

## Design Principles

1. **No generic fluff:** Skip *"write clean code"* or *"handle edge cases."* Include only specific, verifiable rules.
2. **Strict token budgets:** Always-on rules stay tiny (`<= 250` tokens). Heavy procedures belong in on-demand `skills/`.
3. **Single source of truth:** Write once, export anywhere.
4. **Tested & maintained:** Every pack records when it was last verified and what failure mode it prevents.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) and [SPEC.md](SPEC.md) before opening a pull request.
