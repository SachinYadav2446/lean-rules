---
name: react-vite
category: stack
description: Guardrails for React + TypeScript SPAs built with Vite.
prevents: Stale effect closures, prop-drilling bloat, and unprefixed env leaks.
globs: ["**/*.tsx", "**/*.ts", "**/vite.config.*"]
targets: [agents, claude, cursor, copilot]
last_tested: 2026-12-09
---

# React + Vite

- Derive computed values during render instead of syncing duplicate state with `useEffect`.
- Keep `useEffect` strictly for external synchronization (subscriptions, DOM APIs, timers) and always return a cleanup function.
- Only expose public client-side config via `VITE_*` env vars; never place secrets in frontend code.
- Use stable, unique `key` props on list items (never array index for dynamic/reorderable lists).
- Run `npm run typecheck` (or `npx tsc --noEmit`), `npm run lint`, and `npm run build` after edits.
