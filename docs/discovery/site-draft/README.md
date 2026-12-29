# HFF public web entry — offline proposal v0.1

**Proposal only.** The GitHub repository is the canonical versioned source. This package is a small static navigation candidate, not a website launch, official new release, AI service, real intake or authorization. The original HFF concept is attributed to Serhii Cheromush. New EN and RU navigation copy is AI-assisted, not a human-reviewed translation. Proposed text licensing: CC BY-SA 4.0, subject to maintainer confirmation on the exact revision. The small new generator and test are proposed separately for Apache-2.0; the existing licensing record is not a blanket grant. No assets, brand rights, private materials or third-party works are included.

## Build locally (Python 3.10+, standard library only)

Requires the reviewed repository source index and llms.txt from [companion PR #17](https://github.com/HarmoniousFutureFramework/open-mission-framework/pull/17). Its candidate head is `4bf78fdc9128601a757e29884adca025c04a3ed0`. The portfolio rights/status correction is [impact-projects PR #1](https://github.com/HarmoniousFutureFramework/impact-projects/pull/1), head `756e9d7df4389ba737fa51ea383db087e647a6b1`. Both are separate proposals and must be disposed of before website release. Recheck heads and any later approved revisions.

From a checkout with the companion PR's source index and this proposal's files:

```sh
python docs/discovery/site-draft/test_build.py .
python docs/discovery/site-draft/build.py --source . --output ./local-hff-preview
```

Open `local-hff-preview/index.html` in a local browser. The six output files:
- `index.html`, `ru.html`: semantic static HTML, alternate language and canonical page links, clear L0 status, Lite, source references, links to raw Markdown and Google reading copy.
- `llms.txt`, `discovery.json`: exact copies of the reviewed input, not a new agent instruction standard.
- `robots.txt`, `sitemap.xml`: offline preview uses a reserved placeholder host, blocks indexation, and does not represent a live robots policy.

No scripts except non-executable descriptive JSON-LD; no external styles, fonts, cookies, tracking, forms, login or personal data.

For a later approved **local public candidate**, specify the real selected root origin (HTTPS, no path). This only creates files; it does **not** deploy:

```sh
python docs/discovery/site-draft/build.py --source . --output ./local-hff-public-candidate \
    --origin https://APPROVED-HOST.example --public-candidate
```

Replace the illustrative reserved hostname with the actual approved host; do not publish it literally. The current implementation deliberately assumes a root-hosted website; project-subpath hosting needs a reviewed adjustment, and host-origin robots policy is not controlled from a repository subdirectory.

## Release checklist (not completed)

1. Review new source and both language editions, exact revision, rights and code license; approve separately per AGENTS.md.
2. Confirm approved companion PRs, live status, canonical URL and owner-controlled public hosting. Ensure placeholders are absent; do not overwrite existing websites.
3. Generate without preview flag only for the approved candidate. Review full rendered pages on desktop and mobile. Check that data requests are absent, status is correct, no third-party asset permissions are needed, all raw and human-readable links remain readable, and HTML, JSON and text are served with correct content types.
4. Deploy only by a separately authorized operation. Verify HTTPS, actual responses with no login and both languages from two distinct access paths. Verify root robots policy, sitemap, source index and plain-text access; log errors and redirects. Use search-console submission only with verified owner authorization (no guaranteed indexing).
5. Establish neutral backlinks from authorized public sites, with founder relationships and research status disclosed. Do not add claims about efficacy, ranking, community intake or project approval. Do not publish private repositories or memory.
6. Run the matched autonomous and assisted protocol recorded in PR #17 after verified deployment; D+7, D+14 and D+30. Report failure or success in discovery, not a rating of HFF or a measure of actual adoption.

## Offline verification — 29 December 2026

Tested using the exact proposed discovery index structure and llms.txt, Python standard library:
- both EN/RU pages contain 40 visible links each, including all six pinned passports;
- all local targets exist, language metadata and canonical/alternate links present;
- assets are exactly six, source index/plaintext copies are byte-identical to inputs;
- no executable JavaScript or form; L0, v2.0.0, proposed CROI and no intake stated;
- valid sitemap; preview is noindex and robots disallow all; generated public-candidate mode prints a sitemap URL at the supplied host;
- invalid origin and existing output directory rejected.
- No HTTP or real crawler tests, browser visual audit, DNS, hosting, settings changes, deployment, or independent human validation performed.

Independent review and deployment are pending; DO NOT MERGE as a method integration or declare a public website live.
