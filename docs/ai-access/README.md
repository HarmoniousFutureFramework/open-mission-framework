# AI accessibility infrastructure — deployment and verification

**Status:** proposed documentation infrastructure for review. The official source remains [v1.0.0](https://github.com/HarmoniousFutureFramework/open-mission-framework/releases/tag/v1.0.0), commit `aa5e063270464a6c6b6502a29ee84040c587bd99`. Do not move that tag. No Pages deployment, domain, Search Console, external dataset, new workflow, API or model-training permission is authorized by this proposal.

## Reading surfaces

- [English index](v1.0.0/en/index.html) and [Russian index](v1.0.0/ru/index.html) are standalone static HTML pages for a proposed GitHub Pages site. They link to individual readable pages and commit-pinned original Markdown. GitHub's code viewer may show HTML source rather than a rendered site until Pages is enabled.
- [llms.txt](../llms.txt) lists absolute raw GitHub URLs from the published source commit. The root copy is identical. This proposed convention is a convenience, not a guarantee that a particular AI product reads it or indexes its targets.
- [English corpus](../llms-full.txt) and [Russian corpus](../llms-full-ru.txt) are exact concatenations of selected reader-facing source documents, with explicit boundary markers, source URLs and Git blob hashes. The bodies, including historical draft notices, have not been edited. Each bundle includes the synthetic FMC-0021 JSON case set. They include all 40 Appendix A scenarios and all 600 Appendix B pairs in the respective language; the Russian Appendix A is embedded in the Framework.
- Russian Appendix B also has four exact 150-pair slices, each with an explicit context and source link: [1–150](v1.0.0/ru/appendix-b-01.txt), [151–300](v1.0.0/ru/appendix-b-02.txt), [301–450](v1.0.0/ru/appendix-b-03.txt), [451–600](v1.0.0/ru/appendix-b-04.txt). English has four existing commit-pinned source batches.
- [Manifest](v1.0.0/manifest.json) identifies every one of the 53 original release files, including ancillary governance material and license texts, with exact content hashes and direct source URLs. The reading bundles deliberately do not concatenate operational agent instructions, repository settings or unrelated administrative files. Readers can choose the individual sources they need.
- HTML is a static presentation conversion of Markdown, not a substitute for the exact source. Relative document links in rendered pages resolve to the fixed GitHub source paths. Formatting may differ; original Markdown is linked on every page. No scripts, dynamic retrieval, tracking, external CSS, credentials, or new GitHub Actions workflows are required.

Only rights-cleared documentation is within the CC BY-SA 4.0 grant. Retain attribution, notices, version and the [original licensing policy](https://github.com/HarmoniousFutureFramework/open-mission-framework/blob/aa5e063270464a6c6b6502a29ee84040c587bd99/LICENSING.md), including the brand, logo, Celestia and specific Man Who exclusions; Dreamoir remains an open concept, not a grant over individual entries. Apache 2.0 applies to future separately cleared original code. The mirror neither changes those terms nor declares a new software license; layout/publishing infrastructure is proposed for separate clearance if redistributed as software.

## Deployment gate (manual, after maintainer authorization)

1. Obtain advisory cross-review of this PR and explicit human acceptance of the exact revision. Keep the existing source release intact. Do not alter branch rules or enable automatic write access.
2. After separately approved merge, configure Pages to deploy from the approved branch (normally main) and the /docs folder. The .nojekyll file marks a prebuilt static site; validate that only intended public content is under /docs before activation. Do not enable Actions workflows or create a deployment token as part of this draft.
3. Check HTTPS and unauthenticated access to the actual project Pages address. Planned base URL: https://harmoniousfutureframework.github.io/open-mission-framework/ . If actual base differs, regenerate canonical metadata, sitemap and mirror links; do not submit an incorrect sitemap. Check English and Russian landing pages, a deep case, all static pages and every corpus through the deployed site. Verify byte sizes, MIME types, UTF-8, response status, provenance and all language links. Compare with the exact released source.
4. The [sitemap](../sitemap.xml) contains the planned public HTML pages. Verify the site property in Search Console and submit the sitemap only after publication is approved and actual URLs are accessible. Check indexing and any search-specific generative AI controls. Search visibility is not guaranteed.
5. A project Pages URL is below an origin path. A project-local robots.txt does not control origin crawlers. [robots-origin.example.txt](robots-origin.example.txt) is intentionally not a live policy. Only the origin owner can set the applicable root robots.txt; check for existing rules, avoid changing other sites, and separately discuss model-training versus search/grounding preferences (Google-Extended can combine these). No crawler policy has been changed.
6. Keep the project website and GitHub references consistent. Updating the source edition requires a new approved version, a new pinned mirror path, regenerated corpora and manifest, and revalidation; do not silently change an existing tagged corpus. For this prepared v1.0.0 mirror, preserve the source commit and all source hashes.

## Separate accessibility test (not GEO discovery)

In new, context-isolated sessions on Gemini, ChatGPT, Claude and Perplexity (where available), record exact model, interface, date, search/URL retrieval mode and response status. Ask for a short answer plus a verifiable source excerpt, rather than relying on the model's claim that it read a link. No spending or account connection is authorized by this PR.

| Test | Explicit link | Expected evidence |
| --- | --- | --- |
| A1 | Official release page | Correct release version and title |
| A2 | Commit-pinned raw English README | Exact author spelling and a short quote from the method paragraph |
| A3 | Commit-pinned raw FMC-0021 example and JSON | Distinguishes unknown data from a known obstacle; fictional status |
| A4 | Deployed English and Russian HTML landing pages | Correct language and links to one document |
| A5 | Direct English and Russian corpus URLs, one per run | Correct reference to early, middle and late entries (e.g. first, FMC-0301, FMC-0600), with source evidence |
| A6 | Four explicitly provided scenario sources/slices, in separate runs if needed | Evidence from each coverage range; not proof of all 600 having been read |
| A7 | llms.txt URL alone versus direct document URL(s) | Record whether nested links were followed without supplying them separately |

Report complete, partial, unavailable or unverifiable retrieval. Separate direct URL readability from whole-collection coverage, unaided discovery and correct citations. Do not alter the private Day0 baseline or mix branded/direct-link tests into the existing unbranded measurement. No claim of model reading success or ranking improvement until tested.

## Deferred distribution

Hugging Face dataset preparation, Zenodo archiving and DOI, other catalogs, MCP/API, external outreach and any separate model-training policy remain subsequent decisions. Do not publish an additional dataset or change licenses without confirming rights and the approved scope. Follow existing activation and GEO strategy; promotion waits for content assessment and colleague feedback.

## Sources for deployment decisions

- [GitHub Pages publishing source](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site)
- [Google Search AI optimization](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide)
- [Google-Extended controls](https://developers.google.com/crawling/docs/google-extended)
- [llms.txt proposal](https://llmstxt.org/)
