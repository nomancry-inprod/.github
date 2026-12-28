<p align="center">
  <img src="https://raw.githubusercontent.com/nomancry-inprod/.github/main/profile/assets/brand/banner.jpg" alt="Nomancry (NC) — AI-Native Systems & Provable Security" width="100%">
</p>

<h2 align="center">Nomancry (NC) — Zero-Panic AI-Native Systems &amp; Provable Security</h2>

<p align="center">
  <a href="https://github.com/nomancry-inprod/nomancry">NC Compiler</a> &middot;
  <a href="https://github.com/nomancry-inprod/strata">Strata DB</a> &middot;
  <a href="https://github.com/nomancry-inprod/conduit">Conduit Broker</a> &middot;
  <a href="https://github.com/nomancry-inprod/nc-shoal">Shoal ML</a> &middot;
  <a href="https://github.com/nomancry-inprod/nc-sonar">Sonar Dialect</a> &middot;
  <a href="https://github.com/nomancry-inprod/nc-seabox">Seabox</a> &middot;
  <a href="https://github.com/nomancry-inprod/nc-glassbox">Glassbox</a> &middot;
  <a href="https://github.com/nomancry-inprod/nc-veil">Veil</a> &middot;
  <a href="https://github.com/nomancry-inprod/nc-terrarium">Terrarium</a> &middot;
  <a href="https://github.com/nomancry-inprod/nc-mycelium">Mycelium</a> &middot;
  <a href="https://github.com/nomancry-inprod/nc-amber">Amber</a> &middot;
  <a href="https://github.com/nomancry-inprod/registry">Registry</a> &middot;
  <a href="https://github.com/nomancry-inprod/showcase">Showcase</a>
</p>

---

### Ecosystem Architecture

<p align="center">
  <img src="https://raw.githubusercontent.com/nomancry-inprod/.github/main/profile/assets/ecosystem_map.svg" alt="Nomancry Ecosystem Architecture" width="100%">
</p>

| Repository | Role | Key Guarantees |
| :--- | :--- | :--- |
| **[`nomancry-inprod/nomancry`](https://github.com/nomancry-inprod/nomancry)** | Core AI-native (90/10) systems language (`v3.6.0`) | Zero-dep Rust, ISO C99 + Cranelift JIT (`--jit`), Closures + Trait Bounds, `uses [...]`, PQC, formal proof contracts, incremental C99 cache, WASM/WASI, 12-tool MCP |
| **[`nomancry-inprod/strata`](https://github.com/nomancry-inprod/strata)** | Multi-model database engine (`v0.7.0`) | Pure `.nc` (`linear TxLease` ACID), KV/TTL + JSON Tables + SQL/pgwire v3 + Vector Top-K + MVCC Time-Travel + BLAKE2b Merkle WAL + AEAD at-rest |
| **[`nomancry-inprod/conduit`](https://github.com/nomancry-inprod/conduit)** | Durable message broker, job queue &amp; cron (`v0.3.0`) | Pure `.nc` (`linear DeliveryLease`), Work Queues + DLQ, Pub/Sub Streams, Cron, AEAD at-rest, WAL replication, Raft-lite fencing &amp; Prometheus `/metrics` |
| **[`nomancry-inprod/nc-shoal`](https://github.com/nomancry-inprod/nc-shoal)** | Deterministic, verifiable ML engine (`v0.3.0`) | Pure `uses []` kernels, `pre`/`post` SGD contracts, BLAKE2b-256 checkpoints, C99 `-O3` |
| **[`nomancry-inprod/nc-sonar`](https://github.com/nomancry-inprod/nc-sonar)** | Private evolving acoustic dialect (`v0.3.0`) | `X-Wing` + `ML-DSA-65` envelopes, Honey Encryption decoys, forward-secrecy ratchet, 10% Rosetta Stone |
| **[`nomancry-inprod/nc-seabox`](https://github.com/nomancry-inprod/nc-seabox)** | Autonomous ML &amp; Production Deception Sensor (`v0.9.0`) | Active Tarpit, SQLite WAL Sink, Multi-Pod Ocean, `E247` Capability Ratchet, Live Aquarium WS |
| **[`nomancry-inprod/nc-glassbox`](https://github.com/nomancry-inprod/nc-glassbox)** | AI Agent &amp; MCP Capability Firewall (`v1.0.0`) | MCP JSON-RPC gateway, `untrusted[str]` taint gates, `secret[str]` canary, `linear AuditReceipt`, Honey Tarpit |
| **[`nomancry-inprod/nc-veil`](https://github.com/nomancry-inprod/nc-veil)** | Zero-Oracle Secrets &amp; Lease Broker (`v0.1.0`) | Replaces `.env` with `HardwareKey` sealing, time-bounded `linear LeaseToken`, `E226` lure air-gap, Honey decoys |
| **[`nomancry-inprod/nc-terrarium`](https://github.com/nomancry-inprod/nc-terrarium)** | Living Ecosystem &amp; Conservation Arena (`v0.1.0`) | `linear EnergyPacket` compile-time conservation, `trait CreatureBrain`, pure capturing closures, `rc_live() == 0` |
| **[`nomancry-inprod/nc-mycelium`](https://github.com/nomancry-inprod/nc-mycelium)** | Zero-Trust Capability-Market Agent Swarm (`v0.1.0`) | Least-privilege `AgentNode` isolation, `linear TaskToken`, quorum closures, `uncertain[str]` escalation |
| **[`nomancry-inprod/nc-amber`](https://github.com/nomancry-inprod/nc-amber)** | Tamper-Evident Audit &amp; Ledger Engine (`v0.2.0`) | `linear AssetPacket`, `ML-DSA-65` + BLAKE2b chain, SMT-LIB2 proof obligations, What-If replay SVG Diff |
| **[`nomancry-inprod/showcase`](https://github.com/nomancry-inprod/showcase)** | Production reference applications | Zero-Trust AI Agent Sandbox (`uncertain[T]`, `Human.Approve`) &amp; Honey Encryption Deception Vault |
| **[`nomancry-inprod/setup-nc`](https://github.com/nomancry-inprod/setup-nc)** | Official GitHub Action &amp; installers | `nomancry-inprod/setup-nc@v1`, `install.sh`, `install.ps1` (SHA-256 verified) |
| **[`nomancry-inprod/homebrew-tap`](https://github.com/nomancry-inprod/homebrew-tap)** | Official Homebrew distribution | macOS and Linux tap |
| **[`nomancry-inprod/registry`](https://github.com/nomancry-inprod/registry)** | Signed package registry | 41 distinct packages / 44 immutable ML-DSA-65 signed TOML records |
| **[`nomancry-inprod/scoop-bucket`](https://github.com/nomancry-inprod/scoop-bucket)** | Official Scoop distribution | Windows package bucket (plus WinGet manifest in `packaging/winget/`) |