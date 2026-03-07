# Security Policy

Japanese: [SECURITY.ja.md](SECURITY.ja.md)

## Supported Versions

Cortex is currently in alpha. Security fixes will be applied to the latest
`main` branch and the latest published package line when feasible.

## Reporting a Vulnerability

Do not open public issues for suspected vulnerabilities.

Report security issues privately through the GitHub Security Advisories page for
this repository.

Include:
- affected version/commit
- reproduction steps
- impact assessment
- any proposed mitigation

## Response Targets

- Acknowledgement: within 48 hours
- Initial triage: within 5 business days
- Mitigation plan or fix ETA: within 10 business days when reproducible

## Disclosure Process

- We will coordinate disclosure timing with reporters.
- Fixes may be released before full technical details are published.
- Once patched, a public advisory summary will be added to release notes.

## Repository Release Controls

Public release posture for this repo requires:

- canonical repo home at `github.com/cortex-loop/cortex-loop`
- protected `main`
- CI required before merge
- linear history
- secret scanning and push protection enabled
- MFA for privileged maintainers
- PyPI publication through GitHub OIDC Trusted Publishing
- GitHub Releases created from the matching `CHANGELOG.md` version section on tag publish

Do not use a long-lived PyPI API token as the primary release path.

Launch-facing trust posture lives in [docs/TRUST_BOUNDARY.md](docs/TRUST_BOUNDARY.md).
This file stays focused on security reporting and release controls.

## Security Boundaries and Risks

- `invariants.execution_mode = "host"` runs test code on the host machine.
  Use only for trusted repositories.
- For untrusted codebases, use `invariants.execution_mode = "container"` and
  review the container runtime boundary.
- In alpha, treat all hook payload content as untrusted input and prefer
  strict structured stop payload settings.
