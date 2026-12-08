# Contributing to Lean Rules

We welcome high-signal, battle-tested rules, skills, and stack packs. Because our core value is **token efficiency**, pull requests are reviewed for conciseness as much as correctness.

## Before Opening a PR

1. **Check for overlap:** Search `rules/`, `skills/`, and `stacks/` to see if an existing pack already covers your use case. Improving an existing pack is preferred over adding duplicates.
2. **Follow the spec:** Read [SPEC.md](SPEC.md) and include all required frontmatter fields.
3. **Cut the fluff:** Remove generic statements (*"write maintainable code"*, *"follow best practices"*). Keep only rules that measurably change agent behavior.
4. **Run validation:**
   ```bash
   python scripts/sync.py validate
   ```
   All packs must pass schema and token-budget checks.

## PR Checklist

- [ ] `python scripts/sync.py validate` passes with zero errors.
- [ ] Frontmatter `prevents` clearly states the failure mode this pack solves.
- [ ] `last_tested` is set to today's date, and the PR description notes which agent/model you tested it with.
- [ ] No proprietary, project-specific secrets or hard-coded local paths.
