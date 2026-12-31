# GLOSSARY-MAP.md — Cross-Context Terminology Map

Some domain words appear across multiple `nomancry-inprod` repositories with distinct meanings. Use this map whenever writing cross-repo documentation, RFCs, or agent instructions.

| Term | `nomancry` (`v0.0.44`) | `registry` (58 records) | `ncp-db` (`:7432`) | `ncp-broker` (`:7433`) | `ncp-vault` (`:7434`) | `ncp-gateway` (`:7435`) | `ncp-metrics` (`:7436`) | `ncp-storage` (`:7437`) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Record** | Structured data value or AST node | Immutable ML-DSA-65 signed `.toml` manifest | Verifiable WAL entry | Durable log message | Encrypted secret version | Append-only `ACCESS` WAL event | Append-only audit WAL event | Object metadata entry |
| **Lease** | Linear resource handle (e.g., `ConnLease`, `SecretLease`) | Not applicable | Transaction / lock scope | Consumer acknowledgement window | Linear `SecretLease` for decrypted secret | Linear `ConnLease` for socket cleanup | Not applicable | Presigned time-bounded access token |
| **Policy** | Capability/stability rule | Provenance & signature verification rule | SQL/NQL access boundary | Topic/cluster routing rule | VeilQL secret access rule | Fail-closed proxy routing/rate-limit rule | Alert threshold rule | Compaction retention & fencing rule |
| **Compact** | Not applicable | Forbidden (immutable append-only) | Not exposed in v0.9.0 | Log segment retention | Atomic `POST /compact` / VeilQL `COMPACT` | Forbidden (append-only `ACCESS` WAL) | Forbidden (append-only audit WAL) | Atomic `POST /compact` with `owner.stash` fencing |
| **Query Language** | `nc` source syntax | TOML manifest schema | SQL + NQL | CQL | VeilQL | AQL | PQL | HTTP object key API |

Non-daemon repositories without a standalone `GLOSSARY.md` (`setup-nc`, `homebrew-tap`, `scoop-bucket`, `ncp-deploy`, `ncp-skills`, `ncp-benchmark`, `ncp-demo`, `ncp-products`, `ncp-packages`, `ncp-examples`, `nc-tasks-app`, `nc-playground`, `nc-os`) follow the canonical definitions in `nomancry` (`v0.0.44`) and this map.
