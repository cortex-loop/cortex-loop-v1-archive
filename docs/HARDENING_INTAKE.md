# `0.1` Hardening Intake

Japanese: [ja/HARDENING_INTAKE.md](ja/HARDENING_INTAKE.md)

This file is the active authority for the public `0.1` hardening intake path.

Use this lane for reproducible reports that make Cortex harder to trust,
install, extend, or understand quickly.

This is a public launch-hardening process. It is not the private security lane.

## Use This Intake For

Open a public hardening report when you can reproduce a launch-surface problem
such as:

- the promoted install, update, or uninstall path does not work as documented
- the first-run path from install to truthful `cortex check` breaks or confuses
- repo, onboarding, and launch-site copy teach different runtime or trust truth
- runtime status or caveat copy says more than the proof surfaces support
- trust-boundary or pack-policy language is unclear enough to create real
  operator hesitation
- a pack or runtime onboarding path appears to require hidden knowledge that the
  active docs do not provide

Use the GitHub issue chooser and select the `Hardening report` template.

## Do Not Use This Intake For

- private security vulnerabilities
  Use [../SECURITY.md](../SECURITY.md) and the private advisory path instead.
- feature proposals
  Use the feature request template instead.
- downstream integration help or general usage questions
  Use GitHub Discussions or the integration-support template.
- reports without a reproducible path
  Reduce the case first, then reopen through the hardening lane or the bug lane.

## Required Report Shape

A useful hardening report should include:

- one-line summary
- the launch surface affected:
  install, onboarding, runtime truth, trust boundary, packs/extensions, or site
  copy
- exact reproduction steps
- expected truthful behavior
- actual behavior or point of confusion
- environment details:
  Cortex version, Python version, OS, runtime profile, trust profile, and
  execution mode when relevant
- validation output:
  `cortex --version`, `cortex-loop --version`, and `cortex check` output when
  the report touches first-run behavior

## Maintainer Handling

The maintainer triage rule for this lane is narrow:

- if the report is reproducible and launch-relevant, keep it public and turn it
  into a concrete fix
- if it is actually a security issue, redirect it to the private security lane
- if it is really a feature request or integration question, move it to the
  correct public lane
- if it is not reproducible, ask for a smaller case and close it when the proof
  does not materialize

The goal of this lane is not issue volume. The goal is to keep the public
launch boundary honest and load-bearing.

## Related Surfaces

- [../SUPPORT.md](../SUPPORT.md)
- [ALPHA_TESTER_ONBOARDING.md](ALPHA_TESTER_ONBOARDING.md)
- [LAUNCH_SITE_COPY.md](LAUNCH_SITE_COPY.md)
- [TRUST_BOUNDARY.md](TRUST_BOUNDARY.md)
- [PACK_POLICY.md](PACK_POLICY.md)
