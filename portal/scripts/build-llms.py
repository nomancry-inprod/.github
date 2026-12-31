#!/usr/bin/env python3
"""Generate portal/public/llms.txt (v2.1) from ../docs/manifest.json.

Zero external dependencies (Python 3 stdlib only).
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys

EXPECTED_REPO_COUNT = 22
PORTAL_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_MANIFEST = PORTAL_ROOT.parent / "docs" / "manifest.json"
DEFAULT_OUTPUT = PORTAL_ROOT / "public" / "llms.txt"
CANONICAL_SITE = "https://docs.nomancry.dev"
DEFAULT_ORG = "nomancry-inprod"

DIATAXIS_LINKS = [
    ("Tutorials", f"{CANONICAL_SITE}/tutorials/", "Guided end-to-end onboarding for nc v0.0.44"),
    ("How-To Guides", f"{CANONICAL_SITE}/how-to/", "Task-focused operational recipes"),
    ("Reference", f"{CANONICAL_SITE}/reference/", "CLI commands, APIs, schemas, and contracts"),
    ("Explanation", f"{CANONICAL_SITE}/explanation/", "Architecture, capability model, and trade-offs"),
    ("RFCs", f"{CANONICAL_SITE}/rfcs/", "Cross-repo design proposals"),
    ("Glossary Map", f"{CANONICAL_SITE}/glossary/", "Canonical terminology across all 22 repos"),
]


def render_llms_txt(manifest: dict) -> tuple[str, int]:
    repos = manifest.get("repos", [])
    core_version = manifest.get("core_version", "v0.0.44")
    reg = manifest.get("registry", {})
    signed = reg.get("signed_records", 58)
    pkgs = reg.get("packages", 47)

    lines = [
        "# Nomancry (`nc`) Ecosystem Documentation",
        "",
        f"> Official documentation index for `{DEFAULT_ORG}` ({CANONICAL_SITE}). "
        f"Core: `nc {core_version}` | Registry: {signed} signed records / {pkgs} packages (ML-DSA-65). "
        f"Format: llms.txt v2.1 | Repositories: {len(repos)}.",
        "",
        "## Documentation Structure",
    ]
    for title, url, desc in DIATAXIS_LINKS:
        lines.append(f"- [{title}]({url}): {desc}")

    grouped: dict[str, list[dict]] = {"core": [], "daemon": [], "distribution": [], "tooling": []}
    for r in repos:
        grouped.setdefault(r.get("group", "tooling"), []).append(r)

    labels = [
        ("core", "Core Repositories"),
        ("daemon", "Infrastructure Daemons (`ncp-*`, :7432-:7437)"),
        ("distribution", "Distribution"),
        ("tooling", "Tooling & Showcase"),
    ]
    for key, heading in labels:
        items = grouped.get(key, [])
        if not items:
            continue
        lines.extend(["", f"## {heading}"])
        for r in items:
            name = r["name"]
            ver = r.get("version", "")
            port = f" :{r['port']}" if r.get("port") else ""
            ver_part = f" ({ver}{port})" if ver else ""
            url = f"https://github.com/{DEFAULT_ORG}/{name}"
            llms = r.get("llms")
            note = f" — [`{llms}`]({url}/blob/main/{llms})" if llms else ""
            lines.append(f"- [{name}{ver_part}]({url}){note}")

    lines.append("")
    return "\n".join(lines), len(repos)


def main() -> int:
    parser = argparse.ArgumentParser(description="Build portal/public/llms.txt v2.1 from manifest.json")
    parser.add_argument("--manifest", type=Path, default=DEFAULT_MANIFEST)
    parser.add_argument("--out", type=Path, default=DEFAULT_OUTPUT)
    parser.add_argument("--strict-count", action="store_true")
    args = parser.parse_args()

    if not args.manifest.is_file():
        print(f"error: manifest not found at {args.manifest}", file=sys.stderr)
        return 1

    manifest = json.loads(args.manifest.read_text(encoding="utf-8"))
    content, count = render_llms_txt(manifest)
    if args.strict_count and count != EXPECTED_REPO_COUNT:
        print(f"error: expected {EXPECTED_REPO_COUNT} repos, got {count}", file=sys.stderr)
        return 2

    args.out.parent.mkdir(parents=True, exist_ok=True)
    tmp = args.out.with_suffix(".txt.tmp")
    tmp.write_text(content, encoding="utf-8")
    tmp.replace(args.out)
    print(f"wrote {args.out} ({count} repos)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
