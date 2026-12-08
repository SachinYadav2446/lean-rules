---
name: rust
category: stack
description: Idiomatic Rust conventions, error propagation, and Cargo verification.
prevents: Unchecked .unwrap() in production code and unlinted Rust commits.
globs: ["**/*.rs", "**/Cargo.toml"]
targets: [agents, claude, cursor, copilot]
last_tested: 2026-12-09
---

# Rust

- Avoid `.unwrap()` and `.expect()` in library or production paths; propagate with `?` and typed errors (`thiserror` / `anyhow`).
- Prefer borrowing (`&str`, `&[T]`) in function signatures over taking owned `String` or `Vec<T>` when ownership is not needed.
- Keep `unsafe` blocks minimal, isolated, and documented with a `// SAFETY:` invariant comment.
- Write unit tests in `#[cfg(test)] mod tests` alongside the module and integration tests under `tests/`.
- Run `cargo fmt --check`, `cargo clippy --all-targets -- -D warnings`, and `cargo test` after edits.
