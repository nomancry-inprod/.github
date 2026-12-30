---
title: "ncp-broker (:7433)"
description: "Durable message broker, WAL, pub/sub, cluster failover & DAG engine (v1.0.0)."
---

> **Port:** `:7433` · **Version:** `v1.0.0` · **Repo:** [`nomancry-inprod/ncp-broker`](https://github.com/nomancry-inprod/ncp-broker)

Durable message broker, WAL, pub/sub, cluster failover & DAG engine.

## Domain Glossary

Pure domain definitions for `ncp-broker` (`:7433`, `v1.0.0`).

| Term | Domain Definition | Invariants & Edge Cases | Not to Be Confused With |
| :--- | :--- | :--- | :--- |
| **Durable Log** | Append-only sequence of ordered messages persisted to disk before acknowledgement. | Survives process restarts and supports deterministic replay. | Ephemeral in-memory channels. |
| **Consumer Offset** | The logical position tracking the last acknowledged message processed by a consumer. | Advances monotonically within a partition/topic. | Wall-clock timestamps. |
| **Reflex Controller** | Deterministic backpressure and flow-control module powered by `nc_reflex`. | Requires no cold-start training; responds deterministically to load. | Heuristic autoscalers. |
| **Cluster Failover** | Peer coordination mechanism transferring leadership when an active broker node becomes unavailable. | Preserves committed log ordering across node restarts. | Client-side random retry loops. |

## ADR-001: Pure-NC Durable Log Broker with Merkle Integrity and Cluster Failover

- **Status:** Accepted
- **Date:** 2026-12-30
- **Scope:** `ncp-broker` (`:7433`, `v1.0.0`)

## Context

Distributed services need durable pub/sub messaging and workflow coordination without relying on JVM runtimes, Erlang VMs, or opaque C FFI dependencies.

## Decision

Build `ncp-broker` (`v1.0.0`) as a pure-`.nc` daemon on `:7433` using a durable segment log (`src/log_codec.nc`), Merkle-chained audit integrity (`src/merkle.nc`), encrypted-at-rest payloads (`src/crypto_at_rest.nc`), clustering (`src/cluster.nc`), CQL (`src/cql.nc`), and `nc_reflex` backpressure control (`src/reflex_ctrl.nc`).

## Alternatives Considered

| Option | Pros | Cons | Reason Rejected |
| :--- | :--- | :--- | :--- |
| In-memory-only pub/sub | Minimal latency and code size | Drops messages on restart or crash | Unacceptable for durable event pipelines. |
| Wrapping external Kafka/NATS via FFI | Mature feature set | Violates pure-`.nc` zero-`FFI` and single-binary goals | External runtime ops and expanded capability surface. |

## Consequences

- **Positive:** First daemon in the stack to reach `v1.0.0` stability with zero `FFI`, deterministic replay, and built-in cluster failover.
- **Negative / Trade-offs:** Higher storage overhead than ephemeral brokers due to durable WAL and Merkle metadata.
- **Follow-up / Verification:** Verified on `nc v0.0.41` via `nc check`, `nc test`, and `nc build --release`.
