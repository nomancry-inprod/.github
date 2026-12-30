#!/usr/bin/env python3
"""Zero-dependency documentation linter for the nomancry-inprod (NC) ecosystem.

Checks:
1. Zero legacy brand/repo names outside fenced code blocks (with opt-in allowlist for immutable history).
2. Canonical ncp-* port consistency (:7432..:7437).
3. Valid relative internal Markdown links.
"""

from __future__ import annotations

import argparse
import pathlib
import re
import sys

LEGACY_NAMES = re.compile(
    r"\b(isurus|benthica|yantna|shoal|sonar|seabox|glassbox|amber|mycelium|strata|conduit|aegis|pulse|stash)\b",
    re.IGNORECASE,
)

CANONICAL_PORTS = {
    "ncp-db": "7432",
    "ncp-broker": "7433",
    "ncp-vault": "7434",
    "ncp-gateway": "7435",
    "ncp-metrics": "7436",
    "ncp-storage": "7437",
}

PORT_MENTION = re.compile(
    r"\b(ncp-(?:db|broker|vault|gateway|metrics|storage))\b[^.\n]{0,24}?:(\d{4})\b"
)

MD_LINK = re.compile(r"(?<!!)\[[^\]]+\]\(([^)#\s]+)(?:#[^)\s]*)?\)")


def strip_fenced_code(text: str) -> list[tuple[int, str]]:
    """Yield (1-based line_no, line) excluding fenced ``` blocks."""
    in_fence = False
    out: list[tuple[int, str]] = []
    for idx, line in enumerate(text.splitlines(), start=1):
        stripped = line.lstrip()
        if stripped.startswith("```") or stripped.startswith("~~~"):
            in_fence = not in_fence
            continue
        if not in_fence:
            out.append((idx, line))
    return out


def lint_file(path: pathlib.Path, repo_root: pathlib.Path, check_links: bool) -> list[str]:
    errors: list[str] = []
    try:
        text = path.read_text(encoding="utf-8")
    except Exception as exc:
        return [f"{path}: failed to read ({exc})"]

    for line_no, line in strip_fenced_code(text):
        # 1. Legacy brand name check (skip explicit ban/policy lines citing legacy names in quotes/backticks)
        cleaned = re.sub(r"`[^`]+`", "", line)
        for match in LEGACY_NAMES.finditer(cleaned):
            errors.append(
                f"{path}:{line_no}: forbidden legacy name '{match.group(1)}'"
            )

        # 2. Canonical daemon port check
        for match in PORT_MENTION.finditer(line):
            daemon, port = match.group(1), match.group(2)
            expected = CANONICAL_PORTS[daemon]
            if port != expected:
                errors.append(
                    f"{path}:{line_no}: wrong port :{port} for {daemon} (expected :{expected})"
                )

        # 3. Relative Markdown link check
        if check_links:
            for match in MD_LINK.finditer(line):
                target = match.group(1)
                if target.startswith(("http://", "https://", "mailto:", "#")):
                    continue
                resolved = (path.parent / target).resolve()
                if not resolved.exists():
                    errors.append(
                        f"{path}:{line_no}: broken relative link '{target}'"
                    )

    return errors


def collect_files(targets: list[str]) -> list[pathlib.Path]:
    files: list[pathlib.Path] = []
    for raw in targets:
        p = pathlib.Path(raw)
        if p.is_file():
            files.append(p)
        elif p.is_dir():
            for ext in ("*.md", "llms.txt"):
                files.extend(sorted(p.rglob(ext)))
    # Deduplicate preserving order
    seen: set[pathlib.Path] = set()
    unique: list[pathlib.Path] = []
    for f in files:
        if any(part == ".git" for part in f.parts):
            continue
        r = f.resolve()
        if r not in seen:
            seen.add(r)
            unique.append(f)
    return unique


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Lint NC ecosystem documentation.")
    parser.add_argument("paths", nargs="+", help="Files or directories to lint.")
    parser.add_argument("--no-links", action="store_true", help="Skip relative link checks.")
    args = parser.parse_args(argv)

    repo_root = pathlib.Path.cwd().resolve()
    files = collect_files(args.paths)
    if not files:
        print("lint-docs: no files matched", file=sys.stderr)
        return 1

    all_errors: list[str] = []
    for f in files:
        all_errors.extend(lint_file(f, repo_root, check_links=not args.no_links))

    if all_errors:
        for err in all_errors:
            print(f"ERROR: {err}", file=sys.stderr)
        print(f"lint-docs: FAILED ({len(all_errors)} error(s) across {len(files)} file(s))", file=sys.stderr)
        return 1

    print(f"lint-docs: OK ({len(files)} file(s) checked)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
