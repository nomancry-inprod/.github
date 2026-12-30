---
title: Architecture Explanation
description: Why the NC Ecosystem combines a zero-dependency Rust compiler with a strict ISO C99 backend, capability injection via provide, split WAL compaction semantics, and immutable ML-DSA-65 registry records.
sidebar:
  order: 1
---

The **NC Ecosystem** favors explicit invariants over implicit runtime magic. Four architectural choices connect the `nc` compiler, the six pure-`.nc` daemons (`ncp-db` through `ncp-storage`), and the `nomancry-inprod/registry`.

## 1. Zero-Dependency Rust Frontend + Strict ISO C99 Backend

The `nc` compiler (`nomancry-inprod/nomancry` `v0.0.41`) splits compilation into two intentionally conservative layers:

- **Zero-dependency Rust frontend:** Avoids transitive supply-chain churn and keeps builds reproducible across Linux, macOS, and Windows toolchains (`setup-nc`, `homebrew-tap`, `scoop-bucket`).
- **Strict ISO C99 backend:** Emits portable, auditable C99 with well-defined lifetimes and `defer`-backed resource cleanup. Any platform with a standard C99 compiler can inspect, sanitize (ASan/UBSan), and run the generated binary without pulling in an opaque JIT or garbage collector.

That pairing lets every daemon in the infrastructure stack—`ncp-db` (`:7432`), `ncp-broker` (`:7433`), `ncp-vault` (`:7434`), `ncp-gateway` (`:7435`), `ncp-metrics` (`:7436`), and `ncp-storage` (`:7437`)—run as a small, deterministic native binary with predictable tail latency.

## 2. Explicit Capability Injection (`provide`) vs Global Mocks

Instead of hiding ambient I/O, clocks, or network handles behind mutable globals or monkey-patched test harnesses, `.nc` programs pass capabilities explicitly using `provide`.

- **Fail-closed defaults:** A policy module in `ncp-gateway` or a lease handler in `ncp-vault` can only touch resources handed to it at the call boundary.
- **Linear resource handles:** Types such as `SecretLease` (`ncp-vault`) and `ConnLease` (`ncp-gateway`) enforce single-use ownership semantics so credentials and sockets cannot silently leak across branches.
- **Deterministic testing:** Tests inject fake implementations (such as `FakeClock` in the daemon test suites) directly through `provide` without mutating process-wide state or risking flaky parallel runs.

## 3. Atomic Compaction vs Append-Only Audit WALs

Not every write-ahead log (WAL) in the stack shares the same retention contract. The six daemons deliberately split into two compaction categories:

### Stateful Storage With Atomic Compaction
- **`ncp-storage` (`:7437`):** Supports atomic `POST /compact` to reclaim unreferenced blob metadata and rewrite compacted state safely under `owner.stash` fencing.
- **`ncp-vault` (`:7434`):** Supports atomic `POST /compact` and `POST /v1/compact` so rotated or expired secret versions can be pruned while keeping **VeilQL** queries consistent.

### Security & Observability Daemons With Append-Only WALs
- **`ncp-gateway` (`:7435`):** Maintains an append-only `ACCESS` WAL and intentionally omits destructive `/compact` endpoints so traffic and policy-denial history cannot be erased in place.
- **`ncp-metrics` (`:7436`):** Maintains a delimiter-safe append-only audit WAL and intentionally omits destructive `/compact` endpoints to preserve alert and ingestion auditability.

This split ensures operational disk reclamation never weakens forensic integrity for gateway access logs or metric audit trails.

## 4. Immutable ML-DSA-65 Registry Records & Sibling `.yank` Files

The package index (`nomancry-inprod/registry`) currently holds **58 signed records across 47 packages**, each signed with **ML-DSA-65** post-quantum signatures.

- **Append-only `packages/` tree:** Published `.toml` records are immutable once signed. Editing an existing record invalidates its signature and breaks reproducibility for downstream builds.
- **Non-destructive revocation:** When a release must be pulled, maintainers publish a sibling `.yank` file alongside the record rather than deleting or overwriting history. Consumers can still verify past lockfiles while refusing new installs of yanked versions.
- **Automated drift verification:** `verify_registry.py --warn-missing-provenance` validates signatures and index integrity continuously without mutating `packages/`.

## 5. Documentation as Verified Code

The same strictness extends to this portal (`nomancry-inprod/.github`). Under [RFC-001](/rfcs/rfc-001/):

- `scripts/lint-docs.py` normalizes CRLF, masks code fences before checking prose rules, enforces canonical `VeilQL` casing, rejects legacy names, and guards against path traversal outside the repository root.
- `scripts/run-nc-doctests.py` extracts runnable `.nc` blocks while skipping explicitly tagged `ignore` tutorial sketches.
- `portal/scripts/build-llms.py --strict-count` compiles the ecosystem `llms.txt` directly from `docs/manifest.json` and fails if the repository count drifts from `15`.

## Next Steps

- [Ecosystem Matrix](/reference/ecosystem-matrix/) — exact ports, versions, and palette tokens for all 15 repos
- [Running the Stack](/how-to/running-the-stack/) — operate and verify all six `ncp-*` daemons locally
- [Glossary Map](/glossary/) — canonical terminology shared across the organization
