<p align="center">
  <img src="https://raw.githubusercontent.com/nomancry-inprod/.github/main/profile/assets/brand/banner.jpg" alt="Nomancry (nc)" width="100%" />
</p>

# Nomancry (`nc`)

Systems programming language with static capability checks, linear types, contracts, and ISO C99 code generation.

## Core Language & Distribution

| Repository | Purpose |
| :--- | :--- |
| [nomancry](https://github.com/nomancry-inprod/nomancry) | Compiler, runtime, and 15 built-in stdlib modules |
| [ncp-packages](https://github.com/nomancry-inprod/ncp-packages) | 103 standalone ecosystem packages |
| [ncp-examples](https://github.com/nomancry-inprod/ncp-examples) | Example projects and kits |
| [ncp-products](https://github.com/nomancry-inprod/ncp-products) | Standalone daemon products extracted from `nomancry` |
| [ncp-deploy](https://github.com/nomancry-inprod/ncp-deploy) | Docker, systemd, and Kubernetes staging manifests |
| [nc-playground](https://github.com/nomancry-inprod/nc-playground) | Browser playground for `nc` |
| [nc-tasks-app](https://github.com/nomancry-inprod/nc-tasks-app) | Minimal starter app: `nc` API + WASM validators + React/TypeScript |
| [registry](https://github.com/nomancry-inprod/registry) | ML-DSA-65 signed package registry |
| [setup-nc](https://github.com/nomancry-inprod/setup-nc) | Cross-platform installer action (`nomancry-inprod/setup-nc@v1`) with `audit-pr` gate |
| [ncp-skills](https://github.com/nomancry-inprod/ncp-skills) | Agent Skills (`SKILL.md` + `llms.txt`) for AI coding agents working with `nc` |
| [ncp-benchmark](https://github.com/nomancry-inprod/ncp-benchmark) | Cross-language performance & compile-time security defense benchmark suite |
| [homebrew-tap](https://github.com/nomancry-inprod/homebrew-tap) | Homebrew formula for `nc` |
| [scoop-bucket](https://github.com/nomancry-inprod/scoop-bucket) | Scoop manifest for Windows |
| [.github](https://github.com/nomancry-inprod/.github) | Organization profile and brand assets |

## Reference Infrastructure Stack (`ncp-*`)

Pure-`.nc` daemons demonstrating linear leases and capability isolation (optional standalone services, not required to use `nc`):

### Quickstart: run all six services

[**ncp-demo**](https://github.com/nomancry-inprod/ncp-demo) builds and starts all six services on loopback. One NC program writes a greeting, stores it as an object and checks delivery through a broker event. Install Git, NC 0.0.41 and a C compiler. See the [Windows and Linux requirements](https://github.com/nomancry-inprod/ncp-demo#quickstart).

```sh
git clone https://github.com/nomancry-inprod/ncp-demo.git
cd ncp-demo
nc run --release demo.nc
```

```mermaid
flowchart TD
    D["demo.nc"] <-->|"1. Lease DB token"| V["ncp-vault"]
    D <-->|"2. Check 401 and verify route"| G["ncp-gateway"]
    D <-->|"3. PUT and GET /kv/greeting"| B["ncp-db"]
    D -->|"4. Revoke lease"| V
    D -->|"5. Save greeting"| S["ncp-storage"]
    D <-->|"6. Publish and consume object path"| Q["ncp-broker"]
    S -->|"7. Read back by event path"| D
    D <-->|"8. Set and check demo_delivered"| M["ncp-metrics"]
```

The [NC runner](https://github.com/nomancry-inprod/ncp-demo#request-flow) checks the gateway decision and calls the DB directly. It records `PASS  Metrics demo_delivered = 1` only after the stored bytes match the greeting. The demo picks temporary loopback ports and stops all six services on completion.

### Standalone services and default ports

| Repository | Port | Purpose |
| :--- | :--- | :--- |
| [ncp-db](https://github.com/nomancry-inprod/ncp-db) | `:7432` | Multi-model verifiable DB + native PostgreSQL v3 wire (`v0.9.0`) |
| [ncp-broker](https://github.com/nomancry-inprod/ncp-broker) | `:7433` | Durable broker, WAL, pub/sub & DAG engine (`v1.0.0`) |
| [ncp-vault](https://github.com/nomancry-inprod/ncp-vault) | `:7434` | Secrets vault with linear `SecretLease` (`v0.2.0`) |
| [ncp-gateway](https://github.com/nomancry-inprod/ncp-gateway) | `:7435` | API gateway & WAF with linear `ConnLease` (`v0.2.0`) |
| [ncp-metrics](https://github.com/nomancry-inprod/ncp-metrics) | `:7436` | Metrics, logs & alert collector (`v0.2.0`) |
| [ncp-storage](https://github.com/nomancry-inprod/ncp-storage) | `:7437` | Content-addressed object store (`v0.2.0`) |
