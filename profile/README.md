<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/nomancry-inprod/.github/main/profile/assets/brand/orbit-dark.png">
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/nomancry-inprod/.github/main/profile/assets/brand/orbit-light.png">
    <img src="https://raw.githubusercontent.com/nomancry-inprod/.github/main/profile/assets/brand/orbit-light.png" width="280" alt="Nomancry community logo">
  </picture>
</p>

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
| [setup-nc](https://github.com/nomancry-inprod/setup-nc) | Cross-platform installer action (`nomancry-inprod/setup-nc@v1`) |
| [homebrew-tap](https://github.com/nomancry-inprod/homebrew-tap) | Homebrew formula for `nc` |
| [scoop-bucket](https://github.com/nomancry-inprod/scoop-bucket) | Scoop manifest for Windows |
| [.github](https://github.com/nomancry-inprod/.github) | Organization profile and brand assets |

## Reference Infrastructure Stack (`ncp-*`)

Pure-`.nc` daemons demonstrating linear leases and capability isolation (optional standalone services, not required to use `nc`):

| Repository | Port | Purpose |
| :--- | :--- | :--- |
| [ncp-db](https://github.com/nomancry-inprod/ncp-db) | `:7432` | Multi-model verifiable DB + native PostgreSQL v3 wire (`v0.9.0`) |
| [ncp-broker](https://github.com/nomancry-inprod/ncp-broker) | `:7433` | Durable broker, WAL, pub/sub & DAG engine (`v1.0.0`) |
| [ncp-vault](https://github.com/nomancry-inprod/ncp-vault) | `:7434` | Secrets vault with linear `SecretLease` (`v0.2.0`) |
| [ncp-gateway](https://github.com/nomancry-inprod/ncp-gateway) | `:7435` | API gateway & WAF with linear `ConnLease` (`v0.2.0`) |
| [ncp-metrics](https://github.com/nomancry-inprod/ncp-metrics) | `:7436` | Metrics, logs & alert collector (`v0.2.0`) |
| [ncp-storage](https://github.com/nomancry-inprod/ncp-storage) | `:7437` | Content-addressed object store (`v0.2.0`) |
