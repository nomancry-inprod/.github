# AGENTS.md — Working Guide for AI Agents on `nomancry-inprod/.github`

`nomancry-inprod/.github` hosts the organization profile (`profile/README.md`) and shared brand/architecture visuals for the **[Nomancry (NC)](https://github.com/nomancry-inprod/nomancry)** ecosystem.

## Core Invariants

1. **Ecosystem accuracy**: Keep `profile/README.md` and `profile/assets/ecosystem_map.svg` aligned with actual repository names, current versions, and `nomancry-inprod/registry` package counts.
2. **Brand & Extension Policy**: Use strictly **`nc` / Nomancry**, **`nomancry-inprod`**, and **`.nc`**. Never reference legacy brand names or legacy asset filenames in `profile/README.md` or SVG diagrams.
3. **Visual-first documentation**: Preserve and maintain the monochrome brand banner (`profile/assets/brand/banner.jpg`) and `profile/assets/ecosystem_map.svg`.

## Repository Map

| Path | Responsibility |
| :--- | :--- |
| `profile/README.md` | GitHub organization landing page and ecosystem table |
| `profile/assets/ecosystem_map.svg` | Ecosystem architecture diagram |
| `profile/assets/brand/` | Official monochrome Nomancry banners and logos |

## Versioning & Release Policy

- All repositories in `nomancry-inprod` follow **`MAJOR.FEATURE.HOTFIX`** (`X.Y.Z`): Major = breaking/architecture changes, Feature = backward-compatible features, Hotfix = bug/security fixes.
- **Never** bump versions or cut release tags autonomously unless explicitly instructed by the maintainer.

## Git & Pull Request Workflow

- Never push directly to `main`. Create a descriptive branch (`docs/...`), commit docs-only changes with `[skip ci]`, self-review `git diff`, open a PR against `main`, and merge via `gh pr merge --squash --delete-branch`.
