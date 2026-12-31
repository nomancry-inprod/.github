---
title: "ncp-gateway (:7435)"
description: "Reverse proxy & fail-closed policy engine with append-only ACCESS WAL (v0.2.0)."
---

> **Port:** `:7435` · **Version:** `v0.2.0` · **Repo:** [`nomancry-inprod/ncp-gateway`](https://github.com/nomancry-inprod/ncp-gateway)

Reverse proxy & fail-closed policy engine with append-only ACCESS WAL.

## Domain Glossary

Pure domain definitions for `ncp-gateway` (`:7435`, `v0.2.0`).

| Term | Domain Definition | Invariants & Edge Cases | Not to Be Confused With |
| :--- | :--- | :--- | :--- |
| **ACCESS WAL** | Strictly append-only, Merkle-chained log recording proxy routing and policy decisions. | Never destructively compacted inside the daemon. | Mutable application debug logs. |
| **Policy Rule** | Declarative routing, authentication, or rate-limit constraint evaluated before forwarding traffic. | Evaluates fail-closed on missing or invalid identity claims. | Imperative per-route middleware scripts. |
| **ConnLease** | Linear connection handle ensuring upstream/downstream sockets close deterministically. | Released via `defer` even on early error return. | Shared unmanaged file descriptors. |
| **AQL** | Gateway query interface for inspecting audit records and active policies. | Read-only over the append-only audit trail. | Secret-store VeilQL queries. |

## ADR-001: Append-Only Tamper-Evident ACCESS WAL and Fail-Closed Policy Engine

- **Status:** Accepted
- **Date:** 2026-12-30
- **Scope:** `ncp-gateway` (`:7435`, `v0.2.0`)

## Context

Edge gateways record security-critical authorization and routing decisions. Allowing destructive compaction on the access log weakens forensic non-repudiation during incident response.

## Decision

Keep the `ACCESS` WAL strictly **append-only and tamper-evident** (intentionally no destructive `/compact` endpoint). Enforce fail-closed policy evaluation (`src/policy.nc`), `post` contracts on upstream port/bearer/client-ID boundaries, and `defer tcp_close` cleanup in `src/server.nc`.

## Alternatives Considered

| Option | Pros | Cons | Reason Rejected |
| :--- | :--- | :--- | :--- |
| Mutable rotating log with `/compact` | Caps disk footprint automatically | Can erase or reorder forensic evidence of prior requests | Violates tamper-evident audit requirements. |
| Fail-open on policy evaluation errors | Maximizes short-term availability | Allows unauthorized traffic to reach upstream daemons | Unacceptable security posture for an edge gateway. |

## Consequences

- **Positive:** Verified restart/replay, tamper detection, fail-closed guarantees, and deterministic `provide { FakeClock }` tests.
- **Negative / Trade-offs:** Operators must archive/ship old WAL segments externally rather than relying on in-daemon compaction.
- **Follow-up / Verification:** Verified on `nc v0.0.44` via `nc check`, `nc test`, and `nc build --release`.
