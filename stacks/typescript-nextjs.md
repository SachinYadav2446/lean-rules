---
name: typescript-nextjs
category: stack
description: Guardrails for TypeScript and Next.js App Router projects.
prevents: Unnecessary 'use client' directives, untyped any leaks, and skipped typechecks.
globs: ["**/*.ts", "**/*.tsx"]
targets: [agents, claude, cursor, copilot]
last_tested: 2026-12-09
---

# TypeScript + Next.js

- Keep components as Server Components by default; add `'use client'` only when using hooks, event handlers, or browser APIs.
- Never introduce `any` or `@ts-ignore` to silence compiler errors; use `unknown` and narrow with type guards or schema validation.
- Validate external inputs (route handlers, server actions, form payloads) at the boundary before use.
- Run `npx tsc --noEmit` and the project's lint/test scripts after edits.
- Prefer existing project utilities and UI primitives over adding new dependencies.
