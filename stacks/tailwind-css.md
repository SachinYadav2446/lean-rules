---
name: tailwind-css
category: stack
description: Clean, maintainable Tailwind CSS conventions.
prevents: Arbitrary value sprawl, conflicting utility classes, and inaccessible contrast.
globs: ["**/*.tsx", "**/*.jsx", "**/*.html", "**/*.css"]
targets: [agents, claude, cursor, copilot]
last_tested: 2026-12-09
---

# Tailwind CSS

- Prefer theme scale tokens (`p-4`, `text-sm`, `gap-6`) over arbitrary values (`p-[17px]`) unless matching a one-off spec.
- Use `cn()` / `clsx` + `tailwind-merge` for conditional class composition instead of string concatenation.
- Extract repeated multi-element UI patterns into components rather than duplicating long `@apply` rules.
- Ensure interactive elements have visible `focus-visible:` states and sufficient color contrast.
- Keep responsive modifiers mobile-first (`base`, then `sm:`, `md:`, `lg:`).
