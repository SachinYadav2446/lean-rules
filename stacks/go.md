---
name: go
category: stack
description: Idiomatic Go conventions, error handling, and verification commands.
prevents: Swallowed errors, context-less goroutines, and unformatted Go code.
globs: ["**/*.go", "**/go.mod"]
targets: [agents, claude, cursor, copilot]
last_tested: 2026-12-09
---

# Go

- Always check and handle returned `error` values; wrap with context using `fmt.Errorf("...: %w", err)`.
- Pass `context.Context` as the first parameter on I/O, RPC, and cancellable functions; never store `context.Context` in structs.
- Avoid `panic` in library/service code except for truly unrecoverable startup invariants.
- Prefer table-driven tests (`t.Run`) and `t.Helper()` for shared test assertions.
- Run `gofmt -w .`, `go vet ./...`, and `go test ./...` after edits.
