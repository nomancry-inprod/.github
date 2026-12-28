<p align="center">
  <img src="https://raw.githubusercontent.com/nomancry-inprod/.github/main/profile/assets/brand/banner.jpg" alt="Nomancry (NC) — AI-Native Systems & Provable Security" width="100%">
</p>

<h2 align="center">Nomancry (NC) — Zero-Panic AI-Native Systems &amp; Provable Security</h2>

<p align="center">
  <a href="https://github.com/nomancry-inprod/nomancry">NC</a> &middot;
  <a href="https://github.com/nomancry-inprod/aegis">Aegis</a> &middot;
  <a href="https://github.com/nomancry-inprod/strata">Strata</a> &middot;
  <a href="https://github.com/nomancry-inprod/conduit">Conduit</a> &middot;
  <a href="https://github.com/nomancry-inprod/veil">Veil</a> &middot;
  <a href="https://github.com/nomancry-inprod/pulse">Pulse</a> &middot;
  <a href="https://github.com/nomancry-inprod/stash">Stash</a> &middot;
  <a href="https://github.com/nomancry-inprod/snare">Snare</a> &middot;
  <a href="https://github.com/nomancry-inprod/flint">Flint</a> &middot;
  <a href="https://github.com/nomancry-inprod/crypt">Crypt</a> &middot;
  <a href="https://github.com/nomancry-inprod/thorn">Thorn</a> &middot;
  <a href="https://github.com/nomancry-inprod/scar">Scar</a> &middot;
  <a href="https://github.com/nomancry-inprod/vein">Vein</a> &middot;
  <a href="https://github.com/nomancry-inprod/pit">Pit</a> &middot;
  <a href="https://github.com/nomancry-inprod/registry">Registry</a>
</p>

---

### Core & Infrastructure Stack

| Repository | Role | Key Guarantees |
| :--- | :--- | :--- |
| **[`nomancry-inprod/nomancry`](https://github.com/nomancry-inprod/nomancry)** | Core AI-native (90/10) systems language (`v3.6.0`) | Zero-dep Rust, ISO C99 + Cranelift JIT (`--jit`), Closures + Trait Bounds, `uses [...]`, PQC, formal proof contracts, incremental C99 cache, WASM/WASI, 12-tool MCP |
| **[`nomancry-inprod/aegis`](https://github.com/nomancry-inprod/aegis)** | Zero-trust edge gateway &amp; reverse proxy (`v0.2.0`) | Pure `.nc` (`linear struct ConnLease`), AegisQL, HMAC-BLAKE2b edge proofs, WAF traversal blocking |
| **[`nomancry-inprod/strata`](https://github.com/nomancry-inprod/strata)** | Multi-model database engine | Pure `.nc` (`linear TxLease` ACID), KV/TTL + JSON Tables + SQL/pgwire v3 + Vector Top-K + MVCC Time-Travel + BLAKE2b Merkle WAL + AEAD at-rest |
| **[`nomancry-inprod/conduit`](https://github.com/nomancry-inprod/conduit)** | Durable message broker, job queue &amp; cron | Pure `.nc` (`linear DeliveryLease`), Work Queues + DLQ, Pub/Sub Streams, Cron, AEAD at-rest, WAL replication, Raft-lite fencing &amp; Prometheus `/metrics` |
| **[`nomancry-inprod/veil`](https://github.com/nomancry-inprod/veil)** | Zero-trust secrets &amp; KMS daemon (`v0.2.0`) | Pure `.nc` (`linear struct SecretLease`), VeilQL, key rotation, transit encrypt/decrypt &amp; WAL replication |
| **[`nomancry-inprod/pulse`](https://github.com/nomancry-inprod/pulse)** | Telemetry, metrics, logs &amp; audit collector (`v0.2.0`) | Pure `.nc` (`linear struct IngestBatchLease`), PulseQL, Prometheus `/metrics`, log ingest &amp; alert rules |
| **[`nomancry-inprod/stash`](https://github.com/nomancry-inprod/stash)** | Encrypted content-addressed object &amp; blob store (`v0.2.0`) | Pure `.nc` (`linear struct UploadLease`), BLAKE2b dedup, AEAD sealing, presigned URLs &amp; Merkle WAL verification |

### Security, ML & Agent Systems

| Repository | Role | Key Guarantees |
| :--- | :--- | :--- |
| **[`nomancry-inprod/snare`](https://github.com/nomancry-inprod/snare)** | Autonomous ML &amp; Production Deception Sensor | Active Tarpit, SQLite WAL Sink, `E247` Capability Ratchet, BLAKE2b seals &amp; formal proof contracts |
| **[`nomancry-inprod/flint`](https://github.com/nomancry-inprod/flint)** | Deterministic, verifiable ML engine | Pure `uses []` kernels, `pre`/`post` SGD contracts, BLAKE2b-256 checkpoints, C99 `-O3` |
| **[`nomancry-inprod/crypt`](https://github.com/nomancry-inprod/crypt)** | Private mutating PQC dialect | `X-Wing` + `ML-DSA-65` envelopes, Honey Encryption decoys, forward-secrecy ratchet |
| **[`nomancry-inprod/thorn`](https://github.com/nomancry-inprod/thorn)** | AI Agent &amp; MCP Capability Firewall | MCP JSON-RPC gateway, `untrusted[str]` taint gates, `secret[str]` canary, `linear AuditReceipt`, Honey Tarpit |
| **[`nomancry-inprod/scar`](https://github.com/nomancry-inprod/scar)** | Time-Travel Replay &amp; What-If Debugger Ledger | `linear AssetPacket`, `ML-DSA-65` + BLAKE2b chain, SMT-LIB2 proof obligations, What-If replay SVG Diff |
| **[`nomancry-inprod/vein`](https://github.com/nomancry-inprod/vein)** | Zero-Trust Capability-Market Agent Swarm | Least-privilege `AgentNode` isolation, `linear TaskToken`, quorum closures, `uncertain[str]` escalation |
| **[`nomancry-inprod/pit`](https://github.com/nomancry-inprod/pit)** | Living Ecosystem &amp; Micro-Economy Arena | `linear EnergyPacket` compile-time conservation, `trait CreatureBrain`, pure capturing closures, `rc_live() == 0` |
| **[`nomancry-inprod/showcase`](https://github.com/nomancry-inprod/showcase)** | Production reference applications | Zero-Trust AI Agent Sandbox (`uncertain[T]`, `Human.Approve`) &amp; Honey Encryption Deception Vault |

### Distribution & Tooling

| Repository | Role | Details |
| :--- | :--- | :--- |
| **[`nomancry-inprod/registry`](https://github.com/nomancry-inprod/registry)** | Signed package registry | Immutable ML-DSA-65 signed TOML package index |
| **[`nomancry-inprod/setup-nc`](https://github.com/nomancry-inprod/setup-nc)** | Official GitHub Action &amp; installers | `nomancry-inprod/setup-nc@v1`, `install.sh`, `install.ps1` (SHA-256 verified) |
| **[`nomancry-inprod/homebrew-tap`](https://github.com/nomancry-inprod/homebrew-tap)** | Official Homebrew distribution | macOS and Linux tap (`brew install nomancry-inprod/tap/nc`) |
| **[`nomancry-inprod/scoop-bucket`](https://github.com/nomancry-inprod/scoop-bucket)** | Official Scoop distribution | Windows package bucket (plus WinGet manifest in `packaging/winget/`) |
