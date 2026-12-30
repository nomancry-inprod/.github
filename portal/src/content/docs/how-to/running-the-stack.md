---
title: Running the Stack
description: Start the 6-daemon stack with ncp-demo, verify ML-DSA-65 signed registry packages, run POST /compact safely on ncp-storage and ncp-vault, and inspect append-only audit WALs.
---

This guide covers common operational tasks for running and maintaining the 6 pure-`.nc` infrastructure daemons launched by [`nomancry-inprod/ncp-demo`](https://github.com/nomancry-inprod/ncp-demo).

## Canonical Service Endpoints

| Daemon | Port | Version | Storage / Audit Model |
| :--- | :--- | :--- | :--- |
| `ncp-db` | `:7432` | `v0.9.0` | Verifiable WAL + native PostgreSQL v3 wire server |
| `ncp-broker` | `:7433` | `v1.0.0` | Durable segment WAL + pub/sub & cluster failover |
| `ncp-vault` | `:7434` | `v0.2.0` | Encrypted store with VeilQL + atomic `POST /compact` |
| `ncp-gateway` | `:7435` | `v0.2.0` | Fail-closed proxy + append-only `ACCESS` WAL |
| `ncp-metrics` | `:7436` | `v0.2.0` | Metrics/alerts + delimiter-safe append-only audit WAL |
| `ncp-storage` | `:7437` | `v0.2.0` | Content-addressed encrypted blobs + atomic `POST /compact` |

## 1. Launch All 6 Daemons via `ncp-demo`

```bash
git clone https://github.com/nomancry-inprod/ncp-demo.git
cd ncp-demo
./run.sh
```

Or run via Docker Compose using `docker-compose.yml`.

## 2. Verify ML-DSA-65 Signed Packages (`registry`)

The [`registry`](https://github.com/nomancry-inprod/registry) tracks **58 signed immutable records across 47 packages** signed with **FIPS 204 ML-DSA-65**:

```bash
python3 scripts/verify_registry.py --registry . --warn-missing-provenance
nc registry verify --registry . --require-signature --check-sources --legacy-allowlist legacy-records.txt
```

Never edit or delete a published `.toml` record; publish a sibling `.yank` record to withdraw a version.

## 3. Run Atomic `POST /compact` Safely (`ncp-storage` & `ncp-vault`)

Both `ncp-storage` (`:7437`) and `ncp-vault` (`:7434`) support crash-safe atomic compaction. Serialize compactions one daemon at a time:

```bash
curl -sS -X POST http://127.0.0.1:7437/compact
curl -sS -X POST http://127.0.0.1:7434/compact
```

`ncp-storage` enforces `owner.stash` fencing to block concurrent compaction runs; `ncp-vault` also accepts `POST /v1/compact` and VeilQL `COMPACT`.

## 4. Audit Append-Only WALs (`ncp-gateway` & `ncp-metrics`)

Neither `ncp-gateway` (`:7435`) nor `ncp-metrics` (`:7436`) exposes a destructive `/compact` endpoint. Both preserve tamper-evident, append-only audit WALs so routing, policy, and alert-state transitions remain forensically intact. Archive rotated segments externally rather than truncating live WAL files.
