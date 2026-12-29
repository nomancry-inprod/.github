# Contributing

This guide applies to repositories under `nomancry-inprod` that do not define their own `CONTRIBUTING.md`. Check the repository's `AGENTS.md` and `README.md` for repo-specific invariants and checks.

## Branch and pull request workflow

1. Do not push directly to `main`.
2. Create a descriptive branch from `main` (for example `docs/<topic>`, `fix/<topic>`, or `feat/<topic>`).
3. Keep changes focused on a single concern. Review `git diff` before committing.
4. For docs-only commits that do not change code, manifests, scripts, or workflows, include `[skip ci]` in the commit message.
5. Open a pull request against `main` and pass all required checks.
6. Squash-merge and delete the branch after review with `gh pr merge --squash --delete-branch`.

## Versioning

All repositories follow `MAJOR.FEATURE.HOTFIX` (`X.Y.Z`):

- `MAJOR` (`X`): breaking CLI, schema, API, language, or ABI changes.
- `FEATURE` (`Y`): backward-compatible features or capabilities.
- `HOTFIX` (`Z`): backward-compatible bug fixes or security patches.

Do not bump versions, move major tags, publish signed registry records, or cut release tags without explicit maintainer approval.

## Branding and naming

Use `nc`, `Nomancry`, `nomancry-inprod`, and `.nc` in all new documentation, scripts, manifests, examples, and commit messages. Do not add legacy brand names, old `nc-` repository prefixes, or `.isr` extensions.

Exception: never edit or rename published `packages/<name>/<version>.toml` records in `nomancry-inprod/registry`.

## Documentation style

- Use sentence case for headings.
- Use active voice and direct commands.
- Use ASCII punctuation (no em dashes, en dashes, or curly quotes) and no decorative emojis.
- Document only verified paths, flags, and commands.

## Reporting security issues

Follow `SECURITY.md` for private vulnerability reporting. Do not disclose security bugs in public issues or pull requests.
