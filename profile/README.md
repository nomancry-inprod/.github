<p align="center">
  <img src="https://raw.githubusercontent.com/nomancry-inprod/.github/main/profile/assets/brand/banner.jpg" alt="Benthica — AI-Native Systems & Provable Security" width="100%">
</p>

<h2 align="center">Isurus AI-Native Systems &amp; Provable Security</h2>

<p align="center">
  <a href="https://github.com/nomancry-inprod/isurus">Isurus Compiler</a> &middot;
  <a href="https://github.com/nomancry-inprod/shoal">Shoal ML</a> &middot;
  <a href="https://github.com/nomancry-inprod/sonar">Sonar Dialect</a> &middot;
  <a href="https://github.com/nomancry-inprod/seabox">Seabox</a> &middot;
  <a href="https://github.com/nomancry-inprod/glassbox">Glassbox</a> &middot;
  <a href="https://github.com/nomancry-inprod/veil">Veil</a> &middot;
  <a href="https://github.com/nomancry-inprod/terrarium">Terrarium</a> &middot;
  <a href="https://github.com/nomancry-inprod/mycelium">Mycelium</a> &middot;
  <a href="https://github.com/nomancry-inprod/amber">Amber</a> &middot;
  <a href="https://github.com/nomancry-inprod/registry">Registry</a> &middot;
  <a href="https://benthica.github.io/isurus/">Docs (EN)</a> &middot;
  <a href="https://benthica.github.io/isurus/th/">คู่มือ (TH)</a> &middot;
  <a href="https://benthica.github.io/isurus/zh/">中文文档 (ZH)</a>
</p>

---

### Ecosystem Architecture

<p align="center">
  <img src="https://raw.githubusercontent.com/nomancry-inprod/.github/main/profile/assets/ecosystem_map.svg" alt="Benthica Ecosystem Architecture" width="100%">
</p>

| Repository | Role | Key Guarantees |
| :--- | :--- | :--- |
| **[`nomancry-inprod/isurus`](https://github.com/nomancry-inprod/isurus)** | Core AI-native (90/10) systems language ([`v3.5.0`](https://github.com/nomancry-inprod/isurus/releases/tag/v3.5.0)) | Zero-dep Rust, ISO C99 + Cranelift JIT (`--jit`), Closures + Trait Bounds, `uses [...]`, PQC, `isurus prove`, 102 stable / 13 experimental packages, 12-tool MCP |
| **[`nomancry-inprod/shoal`](https://github.com/nomancry-inprod/shoal)** | Deterministic, verifiable ML engine (`v0.3.0`) | Pure `uses []` kernels, `pre`/`post` SGD contracts, BLAKE2b-256 checkpoints, C99 `-O3` |
| **[`nomancry-inprod/sonar`](https://github.com/nomancry-inprod/sonar)** | Private evolving acoustic dialect (`v0.3.0`) | `X-Wing` + `ML-DSA-65` envelopes, Honey Encryption decoys, forward-secrecy ratchet, 10% Rosetta Stone |
| **[`nomancry-inprod/seabox`](https://github.com/nomancry-inprod/seabox)** | Autonomous ML &amp; Production Deception Sensor (`v0.9.0`) | Active Tarpit, SQLite WAL Sink, Multi-Pod Ocean, `E247` Capability Ratchet, Live Aquarium WS |
| **[`nomancry-inprod/glassbox`](https://github.com/nomancry-inprod/glassbox)** | AI Agent &amp; MCP Capability Firewall (`v1.0.0`) | MCP JSON-RPC gateway, `untrusted[str]` taint gates, `secret[str]` canary, `linear AuditReceipt`, Honey Tarpit |
| **[`nomancry-inprod/veil`](https://github.com/nomancry-inprod/veil)** | Zero-Oracle Secrets &amp; Lease Broker (`v0.1.0`) | Replaces `.env` with `HardwareKey` sealing, time-bounded `linear LeaseToken`, `E226` lure air-gap, Honey decoys |
| **[`nomancry-inprod/terrarium`](https://github.com/nomancry-inprod/terrarium)** | Living Ecosystem &amp; Conservation Arena (`v0.1.0`) | `linear EnergyPacket` compile-time conservation, `trait CreatureBrain`, pure capturing closures, `rc_live() == 0` |
| **[`nomancry-inprod/mycelium`](https://github.com/nomancry-inprod/mycelium)** | Zero-Trust Capability-Market Agent Swarm (`v0.1.0`) | Least-privilege `AgentNode` isolation, `linear TaskToken`, quorum closures, `uncertain[str]` escalation |
| **[`nomancry-inprod/amber`](https://github.com/nomancry-inprod/amber)** | Tamper-Evident Audit &amp; Ledger Engine (`v0.2.0`) | `linear AssetPacket`, `ML-DSA-65` + BLAKE2b chain, `isurus prove` SMT-LIB2 obligations, What-If replay SVG Diff |
| **[`nomancry-inprod/showcase`](https://github.com/nomancry-inprod/showcase)** | Production reference applications | Zero-Trust AI Agent Sandbox (`uncertain[T]`, `Human.Approve`) &amp; Honey Encryption Deception Vault |
| **[`nomancry-inprod/setup-isurus`](https://github.com/nomancry-inprod/setup-isurus)** | Official GitHub Action &amp; installers | `nomancry-inprod/setup-isurus@v1`, `install.sh`, `install.ps1` (SHA-256 verified) |
| **[`nomancry-inprod/homebrew-tap`](https://github.com/nomancry-inprod/homebrew-tap)** | Official Homebrew distribution | `brew install benthica/tap/isurus` for macOS and Linux |
| **[`nomancry-inprod/registry`](https://github.com/nomancry-inprod/registry)** | Signed package registry | 39 distinct packages / 41 immutable ML-DSA-65 signed TOML records |
| **[`nomancry-inprod/scoop-bucket`](https://github.com/nomancry-inprod/scoop-bucket)** | Official Scoop distribution | `scoop install benthica/isurus` for Windows (plus WinGet manifest in `packaging/winget/`) |

---

### 中文简介（Simplified Chinese）

**Benthica** 致力于构建面向 AI 的系统语言与可验证安全生态：核心语言 **[Isurus](https://github.com/nomancry-inprod/isurus)**（[`v3.5.0`](https://github.com/nomancry-inprod/isurus/releases/tag/v3.5.0)，102 stable / 13 experimental 包）采用零依赖 Pure Rust 编写并直出标准 ISO C99 与 Cranelift JIT，内置 `uses [...]` 权限边界、闭包与 Trait Bounds、后量子密码学（ML-KEM-768 / X-Wing / ML-DSA-65）、`isurus prove` 契约证明与 12 工具 MCP 服务器；配套涵盖 **[Shoal](https://github.com/nomancry-inprod/shoal)**、**[Sonar](https://github.com/nomancry-inprod/sonar)**、**[Seabox](https://github.com/nomancry-inprod/seabox)**、**[Glassbox](https://github.com/nomancry-inprod/glassbox)**、**[Veil](https://github.com/nomancry-inprod/veil)**、**[Terrarium](https://github.com/nomancry-inprod/terrarium)**、**[Mycelium](https://github.com/nomancry-inprod/mycelium)** 与 **[Amber](https://github.com/nomancry-inprod/amber)**。详情请参阅 [中文文档 (ZH)](https://benthica.github.io/isurus/zh/)。
