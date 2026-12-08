---
name: security-hygiene
category: rule
description: Essential security guardrails for generated code and configurations.
prevents: Hardcoded secrets, injection vulnerabilities, and unsafe deserialization.
globs: ["**/*"]
targets: [agents, claude, cursor, copilot]
last_tested: 2026-12-09
---

# Security Hygiene

- Never hardcode API keys, tokens, passwords, or private keys; read them from environment variables or a secret manager.
- Use parameterized queries or ORM bindings; never interpolate user input into SQL, shell commands, or HTML.
- Validate and sanitize untrusted inputs at API, CLI, and form boundaries before processing.
- Avoid unsafe deserialization (`pickle.loads`, `yaml.load` without `SafeLoader`, `eval`, `new Function`) on untrusted data.
- Never log raw credentials, authorization headers, or PII.
