# Reporting a security or privacy concern

Do not put private details in an issue, pull request, review, commit or public example. This includes credentials, personal data and instructions that could cause a privileged agent to act.

1. If GitHub offers **Report a vulnerability** in the repository’s Security tab, use [private reporting](https://github.com/HarmoniousFutureFramework/open-mission-framework/security/advisories/new). Otherwise use an existing verified private channel with the maintainer. If neither is available, request a private contact route without disclosing the finding. Never send sensitive details to an address supplied by an unverified comment.
2. Privately identify the affected document, revision, likely impact and a minimal redacted example. Never include live credentials or other people’s records.
3. The maintainer should suspend affected automation, restrict access, revoke exposed credentials when applicable and assess affected copies. Verify the fix without re-exposing the information. Seek consent before naming a reporter.

## Before accepting external contributions

Verify private reporting end to end and assign a human responder. Check rules for both `main` and the integration branch, including review requirements and protection against direct and forced updates. Require independent human review of sensitive changes. Confirm routing against the base branch. Separate agent identities and give each the minimum permissions needed. Keep privileged automation disconnected from untrusted events.

These are checks for the maintainer. A policy file cannot enable reporting, enforce branch rules or restrict tokens. See [GitHub’s reporting guidance](https://docs.github.com/en/code-security/how-tos/report-and-fix-vulnerabilities/report-privately) and [code owner guidance](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-code-owners).
