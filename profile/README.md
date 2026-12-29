<p align="center">
  <img src="https://raw.githubusercontent.com/nomancry-inprod/.github/main/profile/assets/brand/banner.jpg" alt="Nomancry (nc)" width="100%" />
</p>

# Nomancry (`nc`)

Systems programming language with static capability checks, linear types, contracts, and ISO C99 code generation.

## Core Language & Distribution

| Repository | Purpose |
| :--- | :--- |
| [nomancry](https://github.com/nomancry-inprod/nomancry) | Compiler, runtime, and 15 built-in stdlib modules |
| [registry](https://github.com/nomancry-inprod/registry) | ML-DSA-65 signed package registry |
| [setup-nc](https://github.com/nomancry-inprod/setup-nc) | Cross-platform installer action (`nomancry-inprod/setup-nc@v1`) with `audit-pr` gate |
| [ncp-skills](https://github.com/nomancry-inprod/ncp-skills) | Agent Skills (`SKILL.md` + `llms.txt`) for AI coding agents working with `nc` |
| [homebrew-tap](https://github.com/nomancry-inprod/homebrew-tap) | Homebrew formula for `nc` |
| [scoop-bucket](https://github.com/nomancry-inprod/scoop-bucket) | Scoop manifest for Windows |
| [.github](https://github.com/nomancry-inprod/.github) | Organization profile and brand assets |

## Reference Infrastructure Stack (`ncp-*`)

Pure-`.nc` daemons demonstrating linear leases and capability isolation (optional standalone services, not required to use `nc`):

### Quickstart: write and read a greeting

[**ncp-demo**](https://github.com/nomancry-inprod/ncp-demo) starts two local services, checks that an anonymous request gets HTTP 401, then writes and reads back a value. Install Git, NC 3.6.0 and a C compiler. See the [build requirements](https://github.com/nomancry-inprod/ncp-demo#quickstart) for Windows and Linux.

```sh
git clone https://github.com/nomancry-inprod/ncp-demo.git
cd ncp-demo
nc run --release demo.nc
```

```mermaid
flowchart LR
    D["ncp-demo"] -->|"1. Check route"| G["ncp-gateway"]
    G -->|"2. Return approved address"| D
    D -->|"3. PUT then GET /kv/greeting"| B["ncp-db"]
    B -->|"4. Sawasdee_nc"| D
```

Look for `PASS  PUT + GET /kv/greeting = Sawasdee_nc`. The demo uses temporary loopback ports and stops both services when it exits.

### Standalone services and default ports

| Repository | Port | Purpose |
| :--- | :--- | :--- |
| [ncp-db](https://github.com/nomancry-inprod/ncp-db) | `:7432` | Multi-model verifiable DB + native PostgreSQL v3 wire (`v0.9.0`) |
| [ncp-broker](https://github.com/nomancry-inprod/ncp-broker) | `:7433` | Durable broker, WAL, pub/sub & DAG engine (`v1.0.0`) |
| [ncp-vault](https://github.com/nomancry-inprod/ncp-vault) | `:7434` | Secrets vault with linear `SecretLease` (`v0.2.0`) |
| [ncp-gateway](https://github.com/nomancry-inprod/ncp-gateway) | `:7435` | API gateway & WAF with linear `ConnLease` (`v0.2.0`) |
| [ncp-metrics](https://github.com/nomancry-inprod/ncp-metrics) | `:7436` | Metrics, logs & alert collector (`v0.2.0`) |
| [ncp-storage](https://github.com/nomancry-inprod/ncp-storage) | `:7437` | Content-addressed object store (`v0.2.0`) |
