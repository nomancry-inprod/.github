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

## Starter Template

| Repository | Purpose |
| :--- | :--- |
| [nc-backend](https://github.com/nomancry-inprod/nc-backend) | Lean pure-`.nc` HTTP/1.1 API starter (`v0.4.0`) |

## Packages

| Repository | Purpose |
| :--- | :--- |
| [flint](https://github.com/nomancry-inprod/flint) | Deterministic edge MLP & WGSL kernels (`v0.3.0`) |
| [crypt](https://github.com/nomancry-inprod/crypt) | X-Wing / ML-DSA-65 dialect & ratchet protocol (`v0.3.0`) |
| [thorn](https://github.com/nomancry-inprod/thorn) | AI agent & MCP capability firewall (`v1.0.0`) |

## Reference Infrastructure Stack

Pure-`.nc` daemons demonstrating linear leases and capability isolation (optional standalone services, not required to use `nc`):

| Repository | Port | Purpose |
| :--- | :--- | :--- |
| [strata](https://github.com/nomancry-inprod/strata) | `:7432` | Multi-model verifiable DB + native PostgreSQL v3 wire (`v0.9.0`) |
| [conduit](https://github.com/nomancry-inprod/conduit) | `:7433` | Durable broker, WAL, pub/sub & DAG engine (`v1.0.0`) |
| [veil](https://github.com/nomancry-inprod/veil) | `:7434` | Secrets vault with linear `SecretLease` (`v0.2.0`) |
| [aegis](https://github.com/nomancry-inprod/aegis) | `:7435` | API gateway & WAF with linear `ConnLease` (`v0.2.0`) |
| [pulse](https://github.com/nomancry-inprod/pulse) | `:7436` | Metrics, logs & alert collector (`v0.2.0`) |
| [stash](https://github.com/nomancry-inprod/stash) | `:7437` | Content-addressed object store (`v0.2.0`) |
