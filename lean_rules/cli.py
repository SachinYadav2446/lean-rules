#!/usr/bin/env python3
"""Validate and export Lean Rules packs to multiple AI coding tools."""

from __future__ import annotations

import argparse
import math
import re
import sys
from dataclasses import dataclass
from datetime import date
from pathlib import Path

TOKEN_BUDGETS = {
    "rule": 250,
    "stack": 400,
    "skill": 600,
}

REQUIRED_FIELDS = ("name", "category", "description", "prevents", "targets", "last_tested")
VALID_TARGETS = {"agents", "claude", "cursor", "copilot"}

PRESETS: dict[str, list[str]] = {
    "core": [
        "rules/git-workflow",
        "rules/verification-first",
        "rules/minimal-diff",
        "rules/security-hygiene",
        "rules/error-handling",
    ],
    "python-api": [
        "rules/git-workflow",
        "rules/verification-first",
        "rules/minimal-diff",
        "rules/security-hygiene",
        "rules/error-handling",
        "stacks/python-pytest",
        "stacks/fastapi",
        "stacks/postgres-sql",
        "stacks/docker",
    ],
    "nextjs-app": [
        "rules/git-workflow",
        "rules/verification-first",
        "rules/minimal-diff",
        "rules/security-hygiene",
        "stacks/typescript-nextjs",
        "stacks/tailwind-css",
    ],
    "react-spa": [
        "rules/git-workflow",
        "rules/verification-first",
        "rules/minimal-diff",
        "rules/security-hygiene",
        "stacks/react-vite",
        "stacks/tailwind-css",
    ],
    "go-service": [
        "rules/git-workflow",
        "rules/verification-first",
        "rules/minimal-diff",
        "rules/security-hygiene",
        "rules/error-handling",
        "stacks/go",
        "stacks/postgres-sql",
        "stacks/docker",
    ],
    "rust-cli": [
        "rules/git-workflow",
        "rules/verification-first",
        "rules/minimal-diff",
        "rules/error-handling",
        "stacks/rust",
    ],
}


@dataclass
class Pack:
    pack_id: str
    path: Path
    meta: dict[str, object]
    body: str
    tokens: int


def get_packs_root() -> Path:
    repo_root = Path(__file__).resolve().parent.parent
    if (repo_root / "rules").is_dir():
        return repo_root
    bundled = Path(__file__).resolve().parent / "packs"
    if (bundled / "rules").is_dir():
        return bundled
    return repo_root


def estimate_tokens(text: str) -> int:
    return math.ceil(len(text.strip()) / 4)


def parse_value(raw: str) -> object:
    raw = raw.strip()
    if raw.startswith("[") and raw.endswith("]"):
        inner = raw[1:-1].strip()
        if not inner:
            return []
        return [item.strip().strip("\"'") for item in inner.split(",")]
    return raw.strip("\"'")


def parse_pack(path: Path, pack_id: str) -> Pack:
    content = path.read_text(encoding="utf-8")
    match = re.match(r"^---\r?\n(.*?)\r?\n---\r?\n(.*)$", content, re.DOTALL)
    if not match:
        raise ValueError(f"{pack_id}: missing YAML frontmatter block")

    raw_meta, body = match.group(1), match.group(2).strip()
    meta: dict[str, object] = {}
    for line in raw_meta.splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        if ":" not in line:
            raise ValueError(f"{pack_id}: invalid frontmatter line: {line!r}")
        key, val = line.split(":", 1)
        meta[key.strip()] = parse_value(val)

    return Pack(
        pack_id=pack_id,
        path=path,
        meta=meta,
        body=body,
        tokens=estimate_tokens(body),
    )


def discover_packs(root: Path | None = None) -> list[Pack]:
    base = root or get_packs_root()
    packs: list[Pack] = []
    for folder, expected_glob in (("rules", "*.md"), ("stacks", "*.md")):
        dir_path = base / folder
        if dir_path.exists():
            for p in sorted(dir_path.glob(expected_glob)):
                packs.append(parse_pack(p, f"{folder}/{p.stem}"))

    skills_dir = base / "skills"
    if skills_dir.exists():
        for skill_file in sorted(skills_dir.glob("*/SKILL.md")):
            pack_id = f"skills/{skill_file.parent.name}"
            packs.append(parse_pack(skill_file, pack_id))

    return packs


def validate_pack(pack: Pack) -> list[str]:
    errors: list[str] = []
    for field in REQUIRED_FIELDS:
        if field not in pack.meta or not pack.meta[field]:
            errors.append(f"{pack.pack_id}: missing required field '{field}'")

    category = str(pack.meta.get("category", ""))
    if category not in TOKEN_BUDGETS:
        errors.append(f"{pack.pack_id}: invalid category '{category}' (expected rule|stack|skill)")
    else:
        budget = TOKEN_BUDGETS[category]
        if pack.tokens > budget:
            errors.append(f"{pack.pack_id}: {pack.tokens} est. tokens exceeds {category} budget of {budget}")

    expected_name = pack.pack_id.split("/", 1)[1]
    if pack.meta.get("name") != expected_name:
        errors.append(f"{pack.pack_id}: frontmatter name '{pack.meta.get('name')}' must match '{expected_name}'")

    targets = pack.meta.get("targets", [])
    if not isinstance(targets, list) or not set(targets).issubset(VALID_TARGETS):
        errors.append(f"{pack.pack_id}: invalid targets {targets!r}")

    last_tested = str(pack.meta.get("last_tested", ""))
    try:
        date.fromisoformat(last_tested)
    except ValueError:
        errors.append(f"{pack.pack_id}: invalid last_tested date '{last_tested}' (expected YYYY-MM-DD)")

    if not pack.body:
        errors.append(f"{pack.pack_id}: body cannot be empty")

    return errors


def cmd_validate(root: Path | None = None) -> int:
    packs = discover_packs(root)
    all_errors: list[str] = []
    for pack in packs:
        all_errors.extend(validate_pack(pack))

    if all_errors:
        for err in all_errors:
            print(f"ERROR: {err}", file=sys.stderr)
        return 1

    total_tokens = sum(p.tokens for p in packs)
    print(f"OK: {len(packs)} packs validated ({total_tokens} total est. tokens).")
    return 0


def cmd_list(root: Path | None = None) -> int:
    packs = discover_packs(root)
    print(f"{'PACK ID':<28} {'CAT':<7} {'TOKENS':>6}  DESCRIPTION")
    print("-" * 80)
    for p in packs:
        cat = str(p.meta.get("category", ""))
        desc = str(p.meta.get("description", ""))
        print(f"{p.pack_id:<28} {cat:<7} {p.tokens:>6}  {desc}")
    return 0


def cmd_presets() -> int:
    print(f"{'PRESET':<16} PACKS")
    print("-" * 80)
    for name, pack_ids in PRESETS.items():
        print(f"{name:<16} {', '.join(pack_ids)}")
    return 0


def format_cursor_mdc(pack: Pack) -> str:
    desc = str(pack.meta.get("description", ""))
    globs = pack.meta.get("globs", ["**/*"])
    glob_str = ", ".join(str(g) for g in globs) if isinstance(globs, list) else str(globs)
    always_apply = "true" if pack.meta.get("category") == "rule" else "false"
    return (
        f"---\n"
        f"description: {desc}\n"
        f"globs: {glob_str}\n"
        f"alwaysApply: {always_apply}\n"
        f"---\n\n"
        f"{pack.body}\n"
    )


def resolve_pack_ids(pack_ids: list[str] | None, preset: str | None) -> list[str]:
    resolved: list[str] = []
    if preset:
        if preset not in PRESETS:
            raise ValueError(f"unknown preset '{preset}' (available: {', '.join(PRESETS)})")
        resolved.extend(PRESETS[preset])
    if pack_ids:
        for pid in pack_ids:
            if pid not in resolved:
                resolved.append(pid)
    if not resolved:
        raise ValueError("specify --packs or --preset")
    return resolved


def cmd_export(
    target: str,
    pack_ids: list[str] | None,
    out: str,
    preset: str | None = None,
    root: Path | None = None,
) -> int:
    try:
        resolved_ids = resolve_pack_ids(pack_ids, preset)
    except ValueError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

    pack_map = {p.pack_id: p for p in discover_packs(root)}
    selected: list[Pack] = []
    for pid in resolved_ids:
        if pid not in pack_map:
            print(f"ERROR: unknown pack '{pid}'", file=sys.stderr)
            return 1
        pack = pack_map[pid]
        if target not in pack.meta.get("targets", []):
            print(f"ERROR: pack '{pid}' does not support target '{target}'", file=sys.stderr)
            return 1
        selected.append(pack)

    out_path = Path(out)
    if target == "cursor":
        out_path.mkdir(parents=True, exist_ok=True)
        for pack in selected:
            filename = f"{pack.meta['name']}.mdc"
            (out_path / filename).write_text(format_cursor_mdc(pack), encoding="utf-8")
        print(f"Exported {len(selected)} Cursor .mdc files to {out_path}")
        return 0

    out_path.parent.mkdir(parents=True, exist_ok=True)
    total_tokens = sum(p.tokens for p in selected)
    header = (
        f"<!-- Generated by Lean Rules (target={target}, ~{total_tokens} tokens) -->\n\n"
    )
    combined = header + "\n\n---\n\n".join(p.body for p in selected) + "\n"
    out_path.write_text(combined, encoding="utf-8")
    print(f"Exported {len(selected)} packs (~{total_tokens} est. tokens) to {out_path}")
    return 0


def cmd_update_readme(root: Path | None = None) -> int:
    base = root or get_packs_root()
    readme_path = base / "README.md"
    content = readme_path.read_text(encoding="utf-8")
    start_marker = "<!-- CATALOG:START -->"
    end_marker = "<!-- CATALOG:END -->"
    if start_marker not in content or end_marker not in content:
        print("ERROR: README.md missing CATALOG markers", file=sys.stderr)
        return 1

    packs = discover_packs(base)
    lines = [
        start_marker,
        "| Pack | Category | Est. Tokens | Prevents |",
        "| :--- | :--- | ---: | :--- |",
    ]
    for p in packs:
        cat = str(p.meta.get("category", ""))
        prevents = str(p.meta.get("prevents", ""))
        rel_path = p.path.relative_to(base).as_posix()
        lines.append(f"| [`{p.pack_id}`]({rel_path}) | `{cat}` | ~{p.tokens} | {prevents} |")
    lines.append(end_marker)

    new_block = "\n".join(lines)
    updated = re.sub(
        rf"{re.escape(start_marker)}.*?{re.escape(end_marker)}",
        new_block,
        content,
        flags=re.DOTALL,
    )
    readme_path.write_text(updated, encoding="utf-8")
    print(f"Updated README.md catalog with {len(packs)} packs.")
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Validate and export Lean Rules packs.")
    sub = parser.add_subparsers(dest="command", required=True)

    sub.add_parser("validate", help="Validate all packs against SPEC.md")
    sub.add_parser("list", help="List available packs and token estimates")
    sub.add_parser("presets", help="List built-in pack presets")
    sub.add_parser("update-readme", help="Regenerate the pack catalog table in README.md")

    exp = sub.add_parser("export", help="Export packs for a target tool")
    exp.add_argument("--target", required=True, choices=sorted(VALID_TARGETS))
    exp.add_argument("--packs", nargs="+", help="Pack IDs (e.g. rules/git-workflow)")
    exp.add_argument("--preset", choices=sorted(PRESETS), help="Built-in preset bundle")
    exp.add_argument("--out", required=True, help="Output file path (or directory for cursor)")

    args = parser.parse_args(argv)
    if args.command == "validate":
        return cmd_validate()
    if args.command == "list":
        return cmd_list()
    if args.command == "presets":
        return cmd_presets()
    if args.command == "update-readme":
        return cmd_update_readme()
    if args.command == "export":
        return cmd_export(args.target, args.packs, args.out, preset=args.preset)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
