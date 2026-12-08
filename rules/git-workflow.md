---
name: git-workflow
category: rule
description: Safe, predictable Git behavior for coding agents.
prevents: Unrequested commits, destructive resets, and vague commit messages.
globs: ["**/*"]
targets: [agents, claude, cursor, copilot]
last_tested: 2026-12-09
---

# Git Workflow

- Never run `git commit`, `git push`, `git reset --hard`, or `git clean -fd` unless explicitly asked.
- Inspect `git status` and `git diff` before summarizing changes or preparing a commit.
- Stage specific files by path (`git add <file>`) rather than `git add -A` when untracked files exist.
- Use Conventional Commits (`feat:`, `fix:`, `refactor:`, `docs:`, `test:`, `chore:`) with a concise imperative subject line under 72 characters.
- Never amend or rewrite published history unless explicitly instructed.
