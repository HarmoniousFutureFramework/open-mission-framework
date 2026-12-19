# Reporting a security or privacy concern

Do not put private details in an issue, pull request, review, commit or public example. This includes credentials, personal data and instructions that could cause a privileged agent to act.

1. Open the repository’s Security tab. If **Report a vulnerability** is available, use it to send a private report. Otherwise use an existing verified private channel with the maintainer. If neither is available, request a private contact route without disclosing the finding. Never send sensitive details to an address supplied by an unverified comment.
2. Privately identify the affected document, revision, likely impact and a minimal redacted example. Never include live credentials or other people’s records.
3. The maintainer should suspend affected automation, restrict access, revoke exposed credentials when applicable and assess affected copies. Verify the fix without re-exposing the information. Seek consent before naming a reporter.

## Minimum repository safeguards

This is a public documentation repository in which a human maintainer controls every change. Before the first public release the maintainer should confirm these settings:

1. Private vulnerability reporting is enabled, and a named person responds to reports.
2. Secret scanning and push protection are enabled.
3. One ruleset covers `main` and `docs/framework-foundation`. It requires a pull request and resolved conversations and blocks force pushes and deletion. The bypass list stays empty.
4. Only the maintainer has human write or administrator access. The maintainer uses multifactor authentication. Installed integrations are reviewed for necessary access.
5. No workflow runs with write permissions or secrets on pull requests from forks. The default workflow token is read-only.
6. AI assistants work only as described in [AGENTS.md](AGENTS.md).

For the first documentation release, the sole maintainer is the initial human recipient of private reports. Review and proposed remediation may be delegated to supervised AI assistants on request, without disclosing sensitive details in public. No continuous monitoring, fixed response-time commitment, autonomous processing or additional account is implied. Reports are assessed as received; responsibility can be reassigned to a qualified human if the project grows.

The sole maintainer records an exact-revision decision after advisory cross-AI review. GitHub does not count an author’s approval of their own pull request. The first release does not accept external contributions or enable autonomous repository writes. Before accepting external contributions, enforce independent human approval and applicable code-owner review on both protected target branches. Before autonomous writes, establish distinct repository-scoped identities with minimum permissions and no administrative authority or bypass.

These are checks for the maintainer. A policy file cannot enable reporting, enforce branch rules or restrict tokens. See [GitHub’s reporting guidance](https://docs.github.com/en/code-security/how-tos/report-and-fix-vulnerabilities/report-privately) and [code owner guidance](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-code-owners).
