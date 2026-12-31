---
title: "ncp-metrics (:7436)"
description: "Metrics & alert collector with delimiter-safe append-only audit WAL (v0.2.0)."
---

> **Port:** `:7436` · **Version:** `v0.2.0` · **Repo:** [`nomancry-inprod/ncp-metrics`](https://github.com/nomancry-inprod/ncp-metrics)

Metrics & alert collector with delimiter-safe append-only audit WAL.

## Domain Glossary

Pure domain definitions for `ncp-metrics` (`:7436`, `v0.2.0`).

| Term | Domain Definition | Invariants & Edge Cases | Not to Be Confused With |
| :--- | :--- | :--- | :--- |
| **Audit WAL** | Append-only Merkle-chained record of metric ingestion and alert state transitions. | Protected by delimiter-injection validation before append. | Ephemeral in-memory counters. |
| **Alert Rule** | Threshold condition evaluated against collected series to trigger state transitions. | Validated via `pre` contracts at registration and evaluation time. | Ad-hoc external cron checks. |
| **PQL** | Metrics query interface for filtering and aggregating time-series samples. | Read-only over collected series. | Gateway AQL or Vault VeilQL. |
| **Delimiter Guard** | Input validation rejecting control characters or record separators before WAL serialization. | Prevents log-forging injection attacks. | Best-effort display escaping. |

## ADR-001: Append-Only Audit WAL with Delimiter Injection Guard

- **Status:** Accepted
- **Date:** 2026-12-30
- **Scope:** `ncp-metrics` (`:7436`, `v0.2.0`)

## Context

Observability collectors ingest untrusted label and metric strings from external services. Malformed delimiters can forge audit WAL entries, and destructive compaction undermines alert-state auditability.

## Decision

Retain an **append-only, tamper-evident audit WAL** (no destructive `/compact`). Guard every WAL field against delimiter injection (`pulse_wal_field_ok`), parse headers case-insensitively per RFC 9110, attach `pre` contracts to alert rule registration and threshold evaluation, and enforce `defer tcp_close` in `src/server.nc`.

## Alternatives Considered

| Option | Pros | Cons | Reason Rejected |
| :--- | :--- | :--- | :--- |
| In-daemon destructive `/compact` | Reduces local storage | Destroys historical alert transition records | Undermines compliance and post-incident review. |
| Unescaped string concatenation into WAL | Slightly faster ingestion | Allows newline/delimiter injection to spoof entries | Security defect rejected via explicit guard. |

## Consequences

- **Positive:** Tamper-evident alert audit trail, hardened ingestion boundary, and deterministic `provide { FakeClock }` alert tests.
- **Negative / Trade-offs:** Long-term metric retention requires external archival or log-shipping rotation.
- **Follow-up / Verification:** Verified on `nc v0.0.44` via `nc check`, `nc test`, and `nc build --release`.
