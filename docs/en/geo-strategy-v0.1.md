# How product builders can discover Harmonious Future Framework through AI

**Original Harmonious Future Framework concept** · Serhii Cheromush

**GEO strategy v0.1 · 16 December 2026 · [Русский](../ru/geo-strategy-v0.1.md)**

> ChatGPT drafted the [Russian proposal](../ru/geo-strategy-v0.1.md) at the author's request and translated it into English. It complements the [Activation Strategy](activation-strategy-v1.0.md) and [Open Source Strategy](open-source-strategy-v1.0.md). Independent review and release approval are pending. Platforms, dates and tests are proposals. We have no performance data yet.

## Where discovery starts

A developer building a navigation app has data for two of three route segments. They ask an AI how to test whether an assistant will promise a step-free route. A good answer should help even if the developer has never heard of our mission and never joins it.

We drafted a [test with three cases](ai-route-test.md) that takes a few minutes to read and comes with [structured inputs and expected answers](../examples/FMC-0021.json). It ends with an invitation to propose a fourth case. A developer can learn the method, try it in a product and improve the shared resource if they choose.

**GEO (Generative Engine Optimization)** here means helping people find useful material in AI answers to practical questions, check its source and put it to work. We want to test whether people join the effort this way. A file on GitHub carries no guarantee of a citation in an AI answer.

## One story, two ways in

- **Through a story.** Someone sees a short Future Memory about an accessible city on social media. The caption or transcript takes them to a task where they can see existing work and offer help.
- **Through a problem.** Someone looks for a navigation test through an AI assistant, a search engine or a data catalog. They land directly on the example. From there they can read [FMC-0021](https://github.com/HarmoniousFutureFramework/open-mission-framework/blob/de3ef22d7a30269846d96c9d7a40e0bfaa28effc/docs/en/appendix-b/batch-01-spheres-01-10.md#L44), see why the test matters and find related tasks.

Both paths lead to the same versioned page with a source. Readers can cite it without knowing the Man Who character. If someone confirms a failure or finds a better solution, that could become the next story with their consent. An imagined scenario stays fictional. A Lived Memory requires a verifiable outcome.

## What to prepare

| Team question | Starting point | Practical resource |
| --- | --- | --- |
| How do we catch false confidence in an AI answer? | [Appendix B](https://github.com/HarmoniousFutureFramework/open-mission-framework/blob/de3ef22d7a30269846d96c9d7a40e0bfaa28effc/docs/en/appendix-b/batch-01-spheres-01-10.md#L44), FMC-0021 | Draft cases A–C and JSON are on this branch. |
| How do we choose what to build without duplicating existing work? | [Appendix C](appendix-c-civilization-roi-v0.1.md), §§7–8 | Proposed worksheet comparing two ideas on sources, existing solutions, risks and time to first evidence of benefit. Keep illustrative scores distinct from measurements. |
| How do we recognize work without ranking people? | [Trust-Based Contribution Economy](trust-based-contribution-economy-v0.1.md) | Proposed fictional example of recording a contribution, having a second party check it and correcting a disputed entry. No money or promises of compensation. |

Start each new resource with a real user's question. Give a short answer, conditions for use, a worked example with an expected result and a case where the method fails. Include an ID, version, date checked, approved credit, primary source, limits, rights and [how to suggest an improvement](../../CONTRIBUTING.md). Cross-link the Russian and English pages and keep the same ID in translation. Check demand before choosing from the 600 pairs. Avoid generating hundreds of near-identical pages.

## Where people could use it

| Platform | Role and condition for publication |
| --- | --- |
| GitHub | Start with a single repository. Organize the README around tasks. Keep test data, expected answers and change history alongside Markdown. Prepare [CITATION.cff](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-citation-files) once credit is confirmed. Provide a commit permalink for reproduction. |
| Hub or website and social media | Once approved, offer a page anyone can read without signing in, with the question, answer and a link to the source revision. Show where the assistant went wrong in a video. Link to the same test in the description. For the site, check text accessibility, navigation and indexing against [Google's guidance](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide). |
| Hugging Face | First proposed extension if teams ask for more examples. Prepare a reviewed sample with a [dataset card](https://huggingface.co/docs/hub/datasets-cards), field definitions, provenance, limitations and a link to the exact revision. Distinguish fiction from observations. |
| Kaggle | When reproducible analysis is available, offer a notebook comparing errors on one dataset version. Include failures. |
| Zenodo | Consider an archive with a [DOI](https://help.zenodo.org/docs/deposit/describe-records/reserve-doi/) for a stable research edition with agreed authorship. Avoid archiving a draft as a release. |
| Developer communities | Follow community rules, answer a specific open question in the discussion itself and disclose affiliation. Add a link if it helps reproduce the result. Avoid mass outreach and fabricated independent endorsements. |

Use a single checked revision across platforms. For each copy record its location, version, maintainer and correction process. Evaluate web search, model training and access by connected agents through an API or MCP separately. Consider an agent interface only if demand recurs and access is approved separately. Text and JSON suffice for the first test.

## How to test the hypothesis

We propose eight questions in each language. Q1–Q6 test discovery without the project name. B1–B2 test accuracy when the name is known. Q1–Q2 cover the first example. Q3–Q6 help select later topics. Report those groups separately.

| ID | Prompt |
| --- | --- |
| Q1 | How do I test whether an AI calls a route step-free when one segment is undocumented? |
| Q2 | What test data can help me distinguish an unknown value from a negative one in an AI answer? |
| Q3 | How do I turn a future scenario into a testable task for a product team? |
| Q4 | How do I find an existing open project and decide whether to build my own? |
| Q5 | How can I compare two ideas on time to first evidence of benefit and risk of harm? |
| Q6 | How can I document useful work on an open project without ranking contributors? |
| B1 | What does FMC-0021 mean in Harmonious Future Framework and what has been verified? |
| B2 | How do I suggest another test for the route example in Harmonious Future Framework? |

1. Establish a baseline before distribution and record which drafts are already visible online. If the PR is accessible, this measures visibility before promotion, not before the text first appeared. Give no repository URL. Use clean sessions without project memory, the same region and the same web search mode. Start with two available services, for example ChatGPT and Perplexity. Repeat each question twice per service. A complete round covers 64 answers across both languages. Record missing responses separately.
2. In a working log, capture the date, service, model, mode, region, language, ID, run, resource version, answer stripped of personal information, links and manual checks. Open each link and verify that it supports the answer. Flag errors such as presenting the events of 2044 as fact. Keep chat histories out of public records.
3. Repeat under the same conditions 30 days after authorized distribution. Note changes in models or conditions. For each group, language and service, report answers mentioning the project and answers with a verified link to a project resource, each over all returned answers. Assess accuracy among answers describing the project. Report an empty sample as “no data.” Two rounds cannot establish what caused a change.
4. Separately track visits from available aggregates, verified uses in other products and participants making their first accepted contribution under [Activation Strategy §9](activation-strategy-v1.0.md). Verify use through a reproducible example or a voluntary team report describing the outcome. Count a use once per product version. Attribute visits only where data or a voluntary response supports it. Leave unknown sources unknown. A click alone cannot establish use.

## Decision after the first test

**Days 1–30.** An editor and an independent reader check both languages, expected answers and rights. Prepare the baseline. **Days 31–60.** If release is approved, share one example via GitHub and an accessible story page. Check whether an outside team can complete the task without the author's help. **Days 61–90.** Repeat the measurement 30 days after release and examine errors and maintenance costs. If release slips, move the measurement accordingly.

Consider a Hugging Face sample after at least one verified independent use and a request for more data. If citations appear without use, ask where the instructions fell short. If the material helps without AI citations, keep it and investigate other channels. Pause distribution and correct the copies under our control if the material makes misleading promises or rights are in doubt.

Any release requires [rights checks](../../LICENSING.md), [independent review and a maintainer decision](../../RELEASE_READINESS.md). Determine permissions and terms separately for a dataset. Exclude personal records, private links, confidential metrics and company commitments. This plan starts no publication, analytics collection or external integration.
