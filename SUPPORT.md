# Support

Japanese: [SUPPORT.ja.md](SUPPORT.ja.md)

## Where to Ask What

- Usage/integration questions: GitHub Discussions (preferred)
- Launch hardening and first-run truth issues: GitHub Issues using the
  hardening report template
- Confirmed bugs: GitHub Issues using the bug template
- Feature proposals: GitHub Issues using the feature template
- Security reports: see `SECURITY.md` (private advisory, not public issue)

Use the hardening lane when the problem is about trust, installation, first
check onboarding, launch-site/runtime wording drift, or pack/trust posture
confusion that has a reproducible path.

## Before Opening an Issue

Please include:
- `cortex --version`
- `cortex-loop --version`
- Python version
- runtime profile
- trust profile and execution mode when relevant
- `cortex check --root <project>` output
- minimal reproduction steps

## Maintainer Triage Targets (Alpha)

- Standard issue triage: within 5 business days
- Reproducible launch hardening reports: within 3 business days
- High-severity reliability regressions: prioritized same day when reproducible
