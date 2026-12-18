# Reporting a security or privacy concern

Do not put private details in an issue, pull request, review, commit or public example. This includes credentials, personal data and instructions that could cause a privileged agent to act.

1. Open the repository’s Security tab. If **Report a vulnerability** is available, use it to send a private report. Otherwise use an existing verified private channel with the maintainer. If neither is available, request a private contact route without disclosing the finding. Never send sensitive details to an address supplied by an unverified comment.
2. Privately identify the affected document, revision, likely impact and a minimal redacted example. Never include live credentials or other people’s records.
3. The maintainer should suspend affected automation, restrict access, revoke exposed credentials when applicable and assess affected copies. Verify the fix without re-exposing the information. Seek consent before naming a reporter.

## Initial documentation release

The sole maintainer is responsible for private reports, repository settings and explicit approval of the exact release candidate. Confirm private reporting, secret scanning, push protection, and protected-branch enforcement for both `main` and `docs/framework-foundation`. Changes require a pull request and resolved discussions. Do not allow forced updates, branch deletion or a bypass. Require a documented second-reader check of AI-assisted work and the maintainer’s separate, manual decision in a trusted channel. Keep the limitations of AI review explicit. Do not accept external contributions into this release or enable autonomous repository writes.

## Before accepting external contributions or enabling autonomous writes

Verify private reporting end to end and assign a human responder. Enforce independent approval and applicable code-owner review on both target branches. Confirm routing against the base branch, and use distinct, narrowly scoped automation identities if autonomous writes are introduced. Keep privileged automation disconnected from untrusted events.

These are checks for the maintainer. A policy file cannot enable reporting, enforce branch rules or restrict tokens. See [GitHub’s reporting guidance](https://docs.github.com/en/code-security/how-tos/report-and-fix-vulnerabilities/report-privately) and [code owner guidance](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-code-owners).
