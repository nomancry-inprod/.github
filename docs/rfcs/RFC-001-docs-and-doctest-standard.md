# RFC-001: NC Ecosystem Documentation Architecture and Doctest Standard

| Field | Value |
| :--- | :--- |
| **Status** | `IMPLEMENTED` (Phases 1–3 merged; Phase 4 tooling in rollout) |
| **Author(s)** | `nomancry-inprod` Architecture |
| **Created** | 2026-12-30 |
| **Affected Repos** | All 15 repos in `nomancry-inprod` |
| **Supersedes** | `None` |
| **Superseded-By** | `None` |

## 1. Summary

This RFC formalizes a single, verifiable documentation and doctest standard across all 15 active repositories in the `nomancry-inprod` ecosystem:

1. Canonical **15-repository inventory** and `:7432`–`:7437` daemon port map.
2. Strict **Diátaxis separation** (Tutorials, How-To Guides, Reference, Explanation) plus repo-local ADRs and cross-repo RFCs.
3. **`MAJOR.FEATURE.HOTFIX`** versioning alignment across code and docs.
4. **Capability Keystone** visual palette (`#F7F8FA`, `#134E4A`, `#475569`, `#B45309`).
5. **`llms.txt` v2.1** scoped indexing and **`AGENTS.md`** across every repository.
6. Phased doctest migration from `scripts/run-nc-doctests.py` to native `nc test --doc`.

## 2. Canonical 15-Repository Topology

| Tier | Repository | Baseline / Port | Required Docs |
| :--- | :--- | :--- | :--- |
| **Core** | `nomancry` | `v0.0.41` | `SPEC.md`, `STABILITY.md`, `GLOSSARY.md`, `docs/decisions/`, `docs/drift-map.tsv`, `docs/llms.txt`, `AGENTS.md` |
| **Core** | `.github` | `main` | `docs/templates/`, `docs/rfcs/`, `docs/GLOSSARY-MAP.md`, `docs/manifest.json`, `scripts/`, `.github/workflows/docs-check.yml`, `llms.txt`, `portal/` |
| **Core** | `registry` | `58 records / 47 packages` (ML-DSA-65) | `PROVENANCE.md`, `GLOSSARY.md`, `docs/decisions/`, `docs/drift-map.tsv`, `llms.txt`, `AGENTS.md` |
| **Daemon** | `ncp-db` | `:7432` (`v0.9.0`) | `GLOSSARY.md`, `docs/decisions/`, `docs/drift-map.tsv`, `llms.txt`, `AGENTS.md`, `SECURITY.md` |
| **Daemon** | `ncp-broker` | `:7433` (`v1.0.0`) | `GLOSSARY.md`, `docs/decisions/`, `docs/drift-map.tsv`, `llms.txt`, `AGENTS.md`, `SECURITY.md` |
| **Daemon** | `ncp-vault` | `:7434` (`v0.2.0`) | `GLOSSARY.md`, `docs/decisions/`, `docs/drift-map.tsv`, `llms.txt`, `AGENTS.md`, `SECURITY.md` |
| **Daemon** | `ncp-gateway` | `:7435` (`v0.2.0`) | `GLOSSARY.md`, `docs/decisions/`, `docs/drift-map.tsv`, `llms.txt`, `AGENTS.md`, `SECURITY.md` |
| **Daemon** | `ncp-metrics` | `:7436` (`v0.2.0`) | `GLOSSARY.md`, `docs/decisions/`, `docs/drift-map.tsv`, `llms.txt`, `AGENTS.md`, `SECURITY.md` |
| **Daemon** | `ncp-storage` | `:7437` (`v0.2.0`) | `GLOSSARY.md`, `docs/decisions/`, `docs/drift-map.tsv`, `llms.txt`, `AGENTS.md`, `SECURITY.md` |
| **Distribution** | `setup-nc` | `main` | `README.md`, `AGENTS.md`, `llms.txt` |
| **Distribution** | `homebrew-tap` | `main` | `README.md`, `AGENTS.md`, `llms.txt` |
| **Distribution** | `scoop-bucket` | `main` | `README.md`, `AGENTS.md`, `llms.txt` |
| **Tooling** | `ncp-skills` | `main` | `README.md`, `llms.txt` |
| **Tooling** | `ncp-benchmark` | `main` | `README.md`, `llms.txt` |
| **Tooling** | `ncp-demo` | `main` | `README.md`, `llms.txt` |

## 3. Capability Keystone Palette

| Token | Hex | Contrast on `#F7F8FA` | Role |
| :--- | :---: | :---: | :--- |
| **Paper** | `#F7F8FA` | — | Canvas background |
| **Deep Forest Teal** | `#134E4A` | `8.92:1` (AAA) | Primary brand, headings, stable badges |
| **Brushed Slate** | `#475569` | `7.13:1` (AAA) | Secondary prose, borders, reference tables |
| **Warm Ochre** | `#B45309` | `4.73:1` (AA) | Warnings, breaking changes, FCP badges, WAL highlights |

## 4. Doctest Roadmap (`run-nc-doctests.py` -> `nc test --doc`)

1. **Phase 1 (Live):** `scripts/run-nc-doctests.py` extracts fenced `nc` / `nc test` / `nc ignore` blocks, remaps temp paths back to exact `file:line`, and reports JSON or human output.
2. **Phase 2 (Next `FEATURE`):** Add native `nc test --doc` inside `nomancry` and dual-run against `run-nc-doctests.py` in CI for parity.
3. **Phase 3 (Cutover):** Promote `nc test --doc` to the primary required PR check and emit deprecation warnings on `run-nc-doctests.py`.
4. **Phase 4 (Next `MAJOR`):** Retire the Python bridge once all 15 repos use native `nc test --doc`.

## 5. Implementation Status

- [x] Org templates, `lint-docs.py`, `check-doc-drift.sh`, reusable `docs-check.yml` (`.github` PR #23, hardened in Phase 4)
- [x] `GLOSSARY.md`, `ADR-001`, `drift-map.tsv`, synced `llms.txt` across `nomancry`, `registry`, and all 6 `ncp-*` daemons
- [x] `llms.txt` v2.1 across all 15/15 repositories + `docs/GLOSSARY-MAP.md` + `docs/manifest.json`
- [x] `scripts/run-nc-doctests.py`, `tests/test_run_nc_doctests.py`, `docs/rfcs/`, and Astro Starlight `portal/` scaffold
