#!/usr/bin/env python3
"""Sync canonical Markdown docs into portal/src/content/docs/ with Starlight frontmatter.

Zero external dependencies (Python 3 stdlib only).
"""

from __future__ import annotations

import pathlib
import sys

PORTAL = pathlib.Path(__file__).resolve().parent.parent
REPO_ROOT = PORTAL.parent
WORK_ROOT = REPO_ROOT.parent
DOCS = PORTAL / "src" / "content" / "docs"

DAEMONS = [
    ("ncp-db", ":7432", "v0.9.0", "Verifiable multi-model DB with native PostgreSQL v3 wire server"),
    ("ncp-broker", ":7433", "v1.0.0", "Durable message broker, WAL, pub/sub, cluster failover & DAG engine"),
    ("ncp-vault", ":7434", "v0.2.0", "Secrets & KMS vault with VeilQL, SecretLease & atomic /compact"),
    ("ncp-gateway", ":7435", "v0.2.0", "Reverse proxy & fail-closed policy engine with append-only ACCESS WAL"),
    ("ncp-metrics", ":7436", "v0.2.0", "Metrics & alert collector with delimiter-safe append-only audit WAL"),
    ("ncp-storage", ":7437", "v0.2.0", "Content-addressed encrypted object store with atomic /compact"),
]


def with_frontmatter(title: str, description: str, body: str) -> str:
    safe_title = title.replace('"', '\\"')
    safe_desc = description.replace('"', '\\"')
    lines = body.strip().splitlines()
    # Drop leading H1 since Starlight renders frontmatter title as H1
    if lines and lines[0].startswith("# "):
        lines = lines[1:]
        while lines and not lines[0].strip():
            lines = lines[1:]
    return f'---\ntitle: "{safe_title}"\ndescription: "{safe_desc}"\n---\n\n' + "\n".join(lines) + "\n"


def main() -> int:
    # 1. Glossary Map
    gm = REPO_ROOT / "docs" / "GLOSSARY-MAP.md"
    if gm.is_file():
        out = DOCS / "glossary.md"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(
            with_frontmatter(
                "Glossary Map",
                "Cross-bounded-context terminology across nomancry, registry, and all 6 ncp-* daemons.",
                gm.read_text(encoding="utf-8"),
            ),
            encoding="utf-8",
        )
        print(f"synced {out.relative_to(REPO_ROOT)}")

    # 2. RFCs
    rfcs_readme = REPO_ROOT / "docs" / "rfcs" / "README.md"
    if rfcs_readme.is_file():
        out = DOCS / "rfcs" / "index.md"
        out.parent.mkdir(parents=True, exist_ok=True)
        body = rfcs_readme.read_text(encoding="utf-8").replace(
            "./RFC-001-docs-and-doctest-standard.md", "/rfcs/rfc-001/"
        )
        out.write_text(
            with_frontmatter(
                "Cross-Repo RFCs",
                "Governance lifecycle and index for nomancry-inprod cross-repo RFCs.",
                body,
            ),
            encoding="utf-8",
        )
        print(f"synced {out.relative_to(REPO_ROOT)}")

    rfc1 = REPO_ROOT / "docs" / "rfcs" / "RFC-001-docs-and-doctest-standard.md"
    if rfc1.is_file():
        out = DOCS / "rfcs" / "rfc-001.md"
        out.write_text(
            with_frontmatter(
                "RFC-001: Documentation & Doctest Standard",
                "Canonical documentation, Diátaxis, Capability Keystone, and doctest standard across all 15 repos.",
                rfc1.read_text(encoding="utf-8"),
            ),
            encoding="utf-8",
        )
        print(f"synced {out.relative_to(REPO_ROOT)}")

    # 3. 6 ncp-* Daemon pages (from sibling checkouts if present)
    daemons_dir = DOCS / "daemons"
    daemons_dir.mkdir(parents=True, exist_ok=True)
    for name, port, ver, desc in DAEMONS:
        src_repo = WORK_ROOT / name
        parts = [f"> **Port:** `{port}` · **Version:** `{ver}` · **Repo:** [`nomancry-inprod/{name}`](https://github.com/nomancry-inprod/{name})", ""]
        parts.append(f"{desc}.")
        glossary = src_repo / "GLOSSARY.md"
        if glossary.is_file():
            g_lines = glossary.read_text(encoding="utf-8").strip().splitlines()
            if g_lines and g_lines[0].startswith("# "):
                g_lines = g_lines[1:]
            parts.extend(["", "## Domain Glossary", "", "\n".join(g_lines).strip()])
        dec_dir = src_repo / "docs" / "decisions"
        if dec_dir.is_dir():
            adrs = sorted(p for p in dec_dir.glob("ADR-*.md"))
            for adr in adrs:
                a_lines = adr.read_text(encoding="utf-8").strip().splitlines()
                title = a_lines[0].lstrip("# ").strip() if a_lines else adr.stem
                if a_lines and a_lines[0].startswith("# "):
                    a_lines = a_lines[1:]
                parts.extend(["", f"## {title}", "", "\n".join(a_lines).strip()])
        out = daemons_dir / f"{name}.md"
        out.write_text(
            with_frontmatter(f"{name} ({port})", f"{desc} ({ver}).", "\n".join(parts)),
            encoding="utf-8",
        )
        print(f"synced {out.relative_to(REPO_ROOT)}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
