---
title: Ecosystem Matrix
description: Verified inventory of all 22 nomancry-inprod repositories, ncp-* daemon ports, versioning rules, registry invariants, and Capability Keystone design tokens.
sidebar:
  order: 1
---

This reference catalogs the 22 canonical repositories tracked by [`docs/manifest.json`](https://github.com/nomancry-inprod/.github/blob/main/docs/manifest.json) for the **NC Ecosystem** (`nomancry-inprod`). Every entry reflects live repository metadata, `llms.txt` coverage, glossary placement, and ADR tracking.

## Core Repositories (3)

| Repository | Version | `llms.txt` Path | Glossary | ADRs | Role |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `nomancry-inprod/nomancry` | `v0.0.44` | `docs/llms.txt` | `GLOSSARY.md` | `docs/decisions/` | `nc` compiler, runtime, and stdlib (zero-dep Rust + strict ISO C99 backend) |
| `nomancry-inprod/.github` | `main` | `llms.txt` | `docs/GLOSSARY-MAP.md` | `docs/rfcs/` | Org-wide CI workflows, doc linter, doctest runner, RFCs, and this Starlight portal |
| `nomancry-inprod/registry` | `main` | `llms.txt` | `GLOSSARY.md` | `docs/decisions/` | Immutable **ML-DSA-65** signed package index (**58 signed records / 47 packages**) |

## Distribution & Deployment Repositories (4)

| Repository | Version | `llms.txt` Path | Role |
| :--- | :--- | :--- | :--- |
| `nomancry-inprod/setup-nc` | `main` | `llms.txt` | GitHub Action and CI bootstrap installer for `nc` |
| `nomancry-inprod/homebrew-tap` | `main` | `llms.txt` | Homebrew formula tap for macOS and Linux installations |
| `nomancry-inprod/scoop-bucket` | `main` | `llms.txt` | Scoop manifest bucket for Windows installations |
| `nomancry-inprod/ncp-deploy` | `main` | `llms.txt` | Container, systemd, and Kubernetes staging manifests |

## Tooling, Packages & Showcase Repositories (9)

| Repository | Version | `llms.txt` Path | Role |
| :--- | :--- | :--- | :--- |
| `nomancry-inprod/ncp-skills` | `main` | `llms.txt` | Agent skill definitions and integration guides |
| `nomancry-inprod/ncp-benchmark` | `main` | `llms.txt` | Cross-runtime and daemon benchmark harnesses |
| `nomancry-inprod/ncp-demo` | `main` | `llms.txt` | End-to-end sample applications using the `ncp-*` stack |
| `nomancry-inprod/ncp-products` | `main` | `llms.txt` | Legacy ISO C99 turnkey daemons (`nc-*`) |
| `nomancry-inprod/ncp-packages` | `main` | `llms.txt` | Collection of 103 ecosystem and integration packages |
| `nomancry-inprod/ncp-examples` | `main` | `llms.txt` | Reference applications, starter kits, and showcase examples |
| `nomancry-inprod/nc-tasks-app` | `main` | `llms.txt` | `nc` + React + TypeScript + WASM starter template |
| `nomancry-inprod/nc-playground` | `main` | `llms.txt` | Browser playground and WASM smoke tests |
| `nomancry-inprod/nc-os` | `v0.26.0` | `llms.txt` | Bare-metal x86_64 AI OS kernel in Strict ISO C99 + GAS Assembly (Ring-3 ELF64, 18 coreutils, VirtIO-Blk/Net, NCFS, Q16.16 AI) |

## Pure-`.nc` Daemons (6)

All six daemons are written in pure `.nc`, bind sequential localhost ports `:7432`–`:7437`, and ship `llms.txt`, `GLOSSARY.md`, `docs/decisions/`, and `docs/drift-map.tsv`.

| Daemon | Repo | Version | Port | Storage / Compaction Model | Key Capabilities |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `ncp-db` | `nomancry-inprod/ncp-db` | `v0.9.0` | `:7432` | Verifiable WAL | Native PostgreSQL v3 wire server, SQL/NQL, vector search, `nc_reflex` Bloom filter |
| `ncp-broker` | `nomancry-inprod/ncp-broker` | `v1.0.0` | `:7433` | Durable segment WAL | Pub/sub, cluster failover, CQL, DAG scheduling, `nc_reflex` controller |
| `ncp-vault` | `nomancry-inprod/ncp-vault` | `v0.2.0` | `:7434` | Atomic `POST /compact` & `POST /v1/compact` | Secrets/KMS, **VeilQL**, linear `SecretLease` |
| `ncp-gateway` | `nomancry-inprod/ncp-gateway` | `v0.2.0` | `:7435` | Append-only `ACCESS` WAL (no destructive `/compact`) | Reverse proxy, fail-closed policy engine, AQL, linear `ConnLease` |
| `ncp-metrics` | `nomancry-inprod/ncp-metrics` | `v0.2.0` | `:7436` | Delimiter-safe append-only audit WAL (no destructive `/compact`) | Prometheus parser, PQL, alert rules |
| `ncp-storage` | `nomancry-inprod/ncp-storage` | `v0.2.0` | `:7437` | Atomic `POST /compact` | Content-addressed encrypted blobs, AEAD, presigned tokens, `owner.stash` fencing |

## `v0.0.44` Highlights

`nomancry` `v0.0.44` adds full Pythonic ergonomics (direct `nc <file.nc>` and `nc -c`/`--eval` with forwarded policy flags, `with` context managers, list/range/dict comprehensions, UB-free `vec`/`str` slicing and negative indexing, `map[k]`/`map[k]=v`, `in`/`not in`, chained comparisons, inline ternary, `elif`, `**`, default params/keyword args, tuple returns/destructuring, and polymorphic builtins), WASM lowering for Pythonic ops, and runtime performance Waves 1-9.

## Registry Baseline

- **Repository:** `nomancry-inprod/registry`
- **Packages:** `47`
- **Signed Records:** `58` immutable `.toml` files under `packages/`
- **Signature Algorithm:** `ML-DSA-65`
- **Immutability Rule:** Existing files under `packages/` are never edited in place. Revocations use sibling `.yank` records; new releases add a new versioned record.

## Versioning Policy (`MAJOR.FEATURE.HOTFIX`)

| Segment | Meaning | Example |
| :--- | :--- | :--- |
| `MAJOR` | Breaking language, wire-protocol, or storage-format change requiring explicit migration | `v4.0.0` → `v5.0.0` |
| `FEATURE` | Backward-compatible feature, query operator, or daemon endpoint addition | `v0.0.43` → `v0.0.44` |
| `HOTFIX` | Backward-compatible bug fix, security patch, or documentation/CI alignment | `v0.2.0` → `v0.2.1` |

## Capability Keystone Design Tokens

All official documentation surfaces use the **Capability Keystone** palette (`#F7F8FA` paper ground) verified against WCAG 2.1 contrast thresholds.

| Token | Hex | Role | Contrast vs `#F7F8FA` |
| :--- | :--- | :--- | :--- |
| Paper | `#F7F8FA` | Primary page background | — |
| Deep Forest Teal | `#134E4A` | Brand accent, headings, links, active nav | `8.92:1` (AAA) |
| Brushed Slate | `#475569` | Body metadata, secondary borders, captions | `7.13:1` (AAA) |
| Warm Ochre | `#B45309` | Caution badges, audit callouts, highlights | `4.73:1` (AA) |

> **Text-on-accent contrast:** `#FFFFFF` on `#134E4A` achieves `9.48:1` (AAA). For small caution text requiring extra margin on `#F7F8FA`, use `#92400E` (`6.67:1`, AA).

## Related Pages

- [Getting Started](/tutorials/getting-started/) — install `nc` and verify your first local build
- [Running the Stack](/how-to/running-the-stack/) — start all six `ncp-*` daemons and verify `registry` signatures
- [Architecture Explanation](/explanation/architecture/) — why the stack separates capabilities, compaction, and immutable records
- [RFC-001: Docs and Doctest Standard](/rfcs/rfc-001/) — normative rules enforced by `lint-docs.py` and `run-nc-doctests.py`
