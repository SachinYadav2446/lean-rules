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

### Option A: Run directly without cloning (`uvx` / `pip`)

```bash
# Export a built-in preset directly into your project
uvx --from git+https://github.com/SachinYadav2446/lean-rules.git lean-rules export \
  --target agents \
  --preset python-api \
  --out ./AGENTS.md
```

Or install once with `pip install git+https://github.com/SachinYadav2446/lean-rules.git` and run `lean-rules ...`.

### Option B: From a local clone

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

## Pack Catalog

<!-- CATALOG:START -->
| Pack | Category | Est. Tokens | Prevents |
| :--- | :--- | ---: | :--- |
| [`rules/error-handling`](rules/error-handling.md) | `rule` | ~127 | Empty catch blocks, generic error messages, and masked failures. |
| [`rules/git-workflow`](rules/git-workflow.md) | `rule` | ~132 | Unrequested commits, destructive resets, and vague commit messages. |
| [`rules/minimal-diff`](rules/minimal-diff.md) | `rule` | ~110 | Unrequested reformatting, noisy diffs, and accidental regressions in untouched code. |
| [`rules/security-hygiene`](rules/security-hygiene.md) | `rule` | ~132 | Hardcoded secrets, injection vulnerabilities, and unsafe deserialization. |
| [`rules/verification-first`](rules/verification-first.md) | `rule` | ~126 | Hallucinated passes, skipped checks, and reporting unverified edits as working. |
| [`stacks/docker`](stacks/docker.md) | `stack` | ~129 | Bloated images, running as root, and busted layer caching. |
| [`stacks/fastapi`](stacks/fastapi.md) | `stack` | ~151 | Blocking the event loop, unvalidated payloads, and leaking internal exceptions. |
| [`stacks/github-actions`](stacks/github-actions.md) | `stack` | ~143 | Over-privileged tokens, unpinned third-party actions, and redundant CI runs. |
| [`stacks/go`](stacks/go.md) | `stack` | ~121 | Swallowed errors, context-less goroutines, and unformatted Go code. |
| [`stacks/postgres-sql`](stacks/postgres-sql.md) | `stack` | ~124 | Unindexed foreign keys, destructive migrations, and N+1 queries. |
| [`stacks/python-pytest`](stacks/python-pytest.md) | `stack` | ~143 | Unscoped test runs, missing type hints, and brittle unittest boilerplate. |
| [`stacks/react-vite`](stacks/react-vite.md) | `stack` | ~134 | Stale effect closures, prop-drilling bloat, and unprefixed env leaks. |
| [`stacks/rust`](stacks/rust.md) | `stack` | ~143 | Unchecked .unwrap() in production code and unlinted Rust commits. |
| [`stacks/tailwind-css`](stacks/tailwind-css.md) | `stack` | ~132 | Arbitrary value sprawl, conflicting utility classes, and inaccessible contrast. |
| [`stacks/typescript-nextjs`](stacks/typescript-nextjs.md) | `stack` | ~136 | Unnecessary 'use client' directives, untyped any leaks, and skipped typechecks. |
| [`skills/debugging`](skills/debugging/SKILL.md) | `skill` | ~175 | Shotgun edits, symptom masking, and fixing the wrong layer. |
| [`skills/incident-triage`](skills/incident-triage/SKILL.md) | `skill` | ~169 | Prolonged outages, blind restarts, and lost forensic evidence. |
| [`skills/migration-safe`](skills/migration-safe/SKILL.md) | `skill` | ~177 | Table locks, breaking live deployments, and irreversible data loss. |
| [`skills/pr-review`](skills/pr-review/SKILL.md) | `skill` | ~176 | Nitpicky style reviews that miss logic bugs, regressions, or missing tests. |
| [`skills/test-writing`](skills/test-writing/SKILL.md) | `skill` | ~159 | Over-mocked tests, missing edge cases, and flaky assertions. |
<!-- CATALOG:END -->

## Design Principles

1. **No generic fluff:** Skip *"write clean code"* or *"handle edge cases."* Include only specific, verifiable rules (see [examples/before-after.md](examples/before-after.md)).
2. **Strict token budgets:** Always-on rules stay tiny (`<= 250` tokens). Heavy procedures belong in on-demand `skills/`.
3. **Single source of truth:** Write once, export anywhere.
4. **Tested & maintained:** Every pack records when it was last verified and what failure mode it prevents.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) and [SPEC.md](SPEC.md) before opening a pull request.
