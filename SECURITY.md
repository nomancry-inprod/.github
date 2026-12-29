# Security policy

This policy applies to all repositories under `nomancry-inprod` that do not define their own `SECURITY.md`.

## Supported versions

Security fixes target the latest published release of each repository (`MAJOR.FEATURE.HOTFIX`). Older versions do not receive backports unless noted in release notes.

## Reporting a vulnerability

Do not open a public issue for a suspected security vulnerability.

Report vulnerabilities privately using GitHub private vulnerability reporting on the affected repository:

1. Open the affected repository under `https://github.com/nomancry-inprod/`.
2. Select the **Security** tab.
3. Select **Report a vulnerability** and submit a draft advisory.

If private vulnerability reporting is not enabled on a specific repository, open the **Security** tab on `https://github.com/nomancry-inprod/nomancry` instead and name the affected repository in the report.

## What to include

- Affected repository name, commit SHA, or release version.
- Minimal reproduction steps or proof-of-concept input.
- Affected capability surface (for example `FFI`, `IO`, or `Net.Listen`) and expected vs. actual behavior.
- Potential impact (for example signature bypass, checksum bypass, capability escalation, or memory safety issue).

## Verification expectations

- Release archives installed by `setup-nc`, `homebrew-tap`, and `scoop-bucket` are verified against `SHA256SUMS`. Report any checksum mismatch before using the archive.
- Package records in `nomancry-inprod/registry` are immutable and signed with ML-DSA-65 (`schema = 2`). Report tampered records, invalid signatures, or compromised signing keys immediately. Withdraw affected versions with a sibling `packages/<name>/<version>.yank` record rather than editing the `.toml` file.

## Disclosure process

Maintainers acknowledge the report, reproduce the issue, and prepare a fix in a private security advisory fork before publishing a `HOTFIX` release and advisory summary. Allow time for coordinated patching before public disclosure.
