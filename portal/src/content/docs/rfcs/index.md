---
title: "Cross-Repo RFCs"
description: "Governance lifecycle and index for nomancry-inprod cross-repo RFCs."
---

This directory holds Request for Comments (RFC) specifications that govern architecture, standards, wire contracts, versioning, and tooling across the 15-repository `nomancry-inprod` ecosystem.

RFCs establish binding, ecosystem-wide decisions **before** implementation begins.

## Scope: Cross-Repo RFC vs. Repo-Local ADR

Use an **Architecture Decision Record (ADR)** inside `<repo>/docs/decisions/` for changes confined to a single repository. Use a **Cross-Repo RFC** in `nomancry-inprod/.github/docs/rfcs/` when a proposal satisfies at least one of the 3 criteria below:

1. **Cross-Boundary Contract Change:** Modifies a shared protocol, wire format, daemon port allocation (`:7432`–`:7437`), signed registry schema, CLI interface, or API consumed by two or more repositories (including `VeilQL` query contracts).
2. **Ecosystem-Wide Standard or Policy:** Introduces or alters a rule that every repository must follow — documentation structure, versioning (`MAJOR.FEATURE.HOTFIX`), security/signing requirements, CI gates, `llms.txt` layout, or Capability Keystone visual tokens.
3. **Coordinated Multi-Repo Migration:** Requires synchronized releases, staged rollouts, or deprecation windows across `nomancry`, `registry`, `ncp-*` daemons, or distribution/tooling repositories.

| Dimension | Cross-Repo RFC (`.github/docs/rfcs/`) | Repo-Local ADR (`<repo>/docs/decisions/`) |
| :--- | :--- | :--- |
| **Blast radius** | 2+ repositories or ecosystem policy | Single repository |
| **Review forum** | Pull Request in `nomancry-inprod/.github` | Pull Request in the target `<repo>` |
| **Consensus window** | Mandatory 7-calendar-day FCP | Standard repo PR review |
| **Mutability** | Immutable after `ACCEPTED` | Immutable after merge (superseded by newer ADR) |
| **Numbering** | Global 3-digit sequence (`RFC-001`, `RFC-002`, ...) | Repo-local sequence (`ADR-001`, `ADR-002`, ...) |

## Lifecycle

```text
DRAFT ──► FCP (7 calendar days) ──► ACCEPTED ──► IMPLEMENTED
  │               │                    │
  ▼               ▼                    ▼
REJECTED       REJECTED            SUPERSEDED
```

- **`DRAFT`**: Active authoring and discussion on an open PR.
- **`FCP`**: Final Comment Period (7 calendar days, 168h UTC). Proposed text is frozen for last-call review across affected repo owners.
- **`ACCEPTED`**: Approved specification merged to `main`. Downstream tracking issues reference the RFC ID.
- **`IMPLEMENTED`**: Fully rolled out across every in-scope repo with verification evidence.
- **`REJECTED` / `SUPERSEDED`**: Terminal historical states kept in Git so decisions are never silently re-litigated.

## RFC Index

| ID | Title | Status | Scope | Created | Link |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **RFC-001** | NC Ecosystem Documentation Architecture and Doctest Standard | `IMPLEMENTED` | All 15 repos | 2026-12-30 | [RFC-001-docs-and-doctest-standard.md](/rfcs/rfc-001/) |
