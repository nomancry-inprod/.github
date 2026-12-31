---
title: "ncp-storage (:7437)"
description: "Content-addressed encrypted object store with atomic /compact (v0.2.0)."
---

> **Port:** `:7437` · **Version:** `v0.2.0` · **Repo:** [`nomancry-inprod/ncp-storage`](https://github.com/nomancry-inprod/ncp-storage)

Content-addressed encrypted object store with atomic /compact.

## Domain Glossary

Pure domain definitions for `ncp-storage` (`:7437`, `v0.2.0`).

| Term | Domain Definition | Invariants & Edge Cases | Not to Be Confused With |
| :--- | :--- | :--- | :--- |
| **Content-Addressed Blob** | Encrypted binary payload stored and deduplicated by its cryptographic digest. | Reference-counted accurately across object overwrites and deletes. | Mutable filesystem paths. |
| **Owner Fencing** | Mutual-exclusion ownership token preventing concurrent compaction runs from corrupting index state. | Fails fast when another owner holds the compaction lock. | Advisory best-effort lockfiles. |
| **Presigned Token** | Time-bounded, cryptographically verified capability token granting scoped object access. | Validated via `pre`/`post` contracts and deterministic clock tests. | Permanent static bearer keys. |
| **Atomic Compaction** | Rebuilding index and reclaiming unreferenced blobs into a clean state swapped atomically. | Triggered via `POST /compact`; crash-safe on failure. | Destructive partial pruning. |

## ADR-001: Content-Addressed Blob Storage and Atomic Compaction with Owner Fencing

- **Status:** Accepted
- **Date:** 2026-12-30
- **Scope:** `ncp-storage` (`:7437`, `v0.2.0`)

## Context

Overwriting or deleting objects leaves unreferenced encrypted blobs on disk. Naive garbage collection risks deleting live blobs or corrupting index metadata during concurrent writes or sudden process crashes.

## Decision

Maintain accurate reference counts across PUT/overwrite/DELETE operations, enforce `pre`/`post` contracts on Content-Length parsing, AEAD sealing, and presigned tokens, and perform garbage collection via **atomic `POST /compact`** guarded by `owner.stash` fencing and `defer tcp_close` socket cleanup.

## Alternatives Considered

| Option | Pros | Cons | Reason Rejected |
| :--- | :--- | :--- | :--- |
| In-place blob deletion during PUT/DELETE | Immediate space reclamation | Races with readers and breaks crash recovery | Unsafe without atomic fencing. |
| External object lock service | Decouples lock management | Violates self-contained pure-`.nc` daemon architecture | Adds unnecessary failure domain. |

## Consequences

- **Positive:** Crash-safe space reclamation, accurate `object_count`/`blob_refs` tracking on overwrites, and verified `provide { FakeClock }` presign tests.
- **Negative / Trade-offs:** Reclaiming deleted-object space requires invoking compaction (or scheduling it) rather than freeing bytes inline.
- **Follow-up / Verification:** Verified on `nc v0.0.44` via `nc check`, `nc test`, and `nc build --release`.
