# `<repo-name>` (`vX.Y.Z`)

One-paragraph statement of purpose, stability tier, and default port (if an `ncp-*` daemon).

## Quick Start

```sh
nc check src/main.nc
nc test
nc build --release
```

## Commands

| Command | Purpose |
| :--- | :--- |
| `nc check` | Type-check and verify capability declarations |
| `nc test` | Run deterministic unit tests (including `provide { FakeClock }`) |
| `nc build` | Compile to strict ISO C99 and native binary |

## Architecture & Decisions

- Include a concise architecture diagram (Capability Keystone palette: `#F7F8FA`, `#134E4A`, `#475569`, `#B45309`).
- [Domain Glossary](GLOSSARY.md)
- [Architecture Decision Records](docs/decisions/)
- [Stability Policy](STABILITY.md)
- [Security Policy](SECURITY.md)

## Contributing

Open a feature branch (`docs/...`, `feat/...`, `fix/...`), run local checks, and submit a Pull Request targeting `main`.
