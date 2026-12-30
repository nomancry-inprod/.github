#!/usr/bin/env python3
"""Zero-dependency documentation linter for the nomancry-inprod (NC) ecosystem.

Checks:
1. Zero legacy brand/repo names outside code spans/fences.
2. Canonical ncp-* port consistency (:7432..:7437).
3. Canonical VeilQL casing in prose.
4. Valid relative internal Markdown links (repo-root traversal safe, CRLF-safe).
"""

from __future__ import annotations

import argparse
import pathlib
import re
import sys
from urllib.parse import unquote, urlsplit

LEGACY_NAMES = re.compile(
    r"\b(isurus|benthica|yantna|shoal|sonar|seabox|glassbox|amber|mycelium|strata|conduit|aegis|pulse|stash)\b",
    re.IGNORECASE,
)

NON_CANONICAL_VEILQL = re.compile(
    r"\b(?!VeilQL\b)(?:[Vv][Ee][Ii][Ll][-_]?[Qq][Ll])\b"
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

FENCE_RE = re.compile(
    r"^(?P<indent>[ \t]*)(?P<fence>`{3,}|~{3,})[^\n]*\n.*?\n(?P=indent)(?P=fence)[ \t]*(?:\n|$)",
    re.MULTILINE | re.DOTALL,
)
INLINE_CODE_RE = re.compile(r"(?<!`)(`+)(?!`)(.*?)(?<!`)\1(?!`)", re.DOTALL)
MD_LINK_RE = re.compile(r"(?<!!)\[[^\]]*\]\(\s*(?:<([^>]+)>|([^)\s]+))(?:\s+[\"'][^\"']*[\"'])?\s*\)")


def _blank_preserving_newlines(match: re.Match[str]) -> str:
    return "\n" * match.group(0).count("\n")


def mask_code(text: str) -> str:
    text = FENCE_RE.sub(_blank_preserving_newlines, text)
    return INLINE_CODE_RE.sub(_blank_preserving_newlines, text)


def lint_file(path: pathlib.Path, repo_root: pathlib.Path, check_links: bool) -> list[str]:
    errors: list[str] = []
    try:
        raw = path.read_bytes().decode("utf-8")
    except Exception as exc:
        return [f"{path}: failed to read ({exc})"]

    text = raw.replace("\r\n", "\n").replace("\r", "\n")
    masked = mask_code(text)
    root_resolved = repo_root.resolve()

    for line_no, line in enumerate(masked.splitlines(), start=1):
        # 1. Legacy brand name check (outside fenced blocks and inline code)
        for match in LEGACY_NAMES.finditer(line):
            errors.append(f"{path}:{line_no}: forbidden legacy name '{match.group(1)}'")

        # 2. Canonical VeilQL casing check
        for match in NON_CANONICAL_VEILQL.finditer(line):
            errors.append(f"{path}:{line_no}: non-canonical spelling '{match.group(0)}'; use 'VeilQL'")

        # 3. Canonical daemon port check
        for match in PORT_MENTION.finditer(line):
            daemon, port = match.group(1), match.group(2)
            expected = CANONICAL_PORTS[daemon]
            if port != expected:
                errors.append(
                    f"{path}:{line_no}: wrong port :{port} for {daemon} (expected :{expected})"
                )

    # 4. Relative Markdown link check (preserving exact line numbers)
    if check_links:
        for match in MD_LINK_RE.finditer(masked):
            raw_target = (match.group(1) or match.group(2) or "").strip()
            if not raw_target or raw_target.startswith("#"):
                continue
            parsed = urlsplit(raw_target)
            if parsed.scheme in {"http", "https", "mailto", "tel", "data"}:
                continue
            rel = unquote(parsed.path)
            if not rel:
                continue
            line_no = masked.count("\n", 0, match.start()) + 1
            resolved = (path.parent / rel).resolve()
            if not resolved.is_relative_to(root_resolved):
                # Allow sibling-repo cross-links when explicitly run outside root only via --no-links
                errors.append(f"{path}:{line_no}: relative link escapes repo root '{raw_target}'")
            elif not resolved.exists():
                errors.append(f"{path}:{line_no}: broken relative link '{raw_target}'")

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
    parser.add_argument("--repo-root", default=None, help="Override repo root for link boundary checks.")
    args = parser.parse_args(argv)

    repo_root = pathlib.Path(args.repo_root).resolve() if args.repo_root else pathlib.Path.cwd().resolve()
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
