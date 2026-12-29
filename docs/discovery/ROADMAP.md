# HFF AI discoverability roadmap and repeat protocol

Status: proposed navigation infrastructure, L0. No new HFF method, community launch or operational registry. No autonomous writes, external redistribution campaign, crawler whitelisting, site deployment or data access is authorized by this document.

## Design goals

1. Discoverability: find and correctly identify the official HFF source without a link.
2. Readability: retrieve actual public texts using plain HTML, raw Markdown or authorized reading copies, not only snippets.
3. Comprehensibility: distinguish official method, historical v1, CROI proposal, founder-linked references, ownership attestations, operational maturity and evidence levels.
4. Engagement: identify what a newcomer can actually do now, including critical feedback, a private Lite exercise and the choice not to participate.
5. Interoperability: later, permissioned discovery and communication through independent user agents. Not part of current infrastructure; Homo Deus and other clients are optional, and no personal memory is shared by default.

## Phases

| Phase | Deliverables | Acceptance / explicit hold |
|---|---|---|
| 1. Repository identity and consistency | Correct public portfolio rights/status; explicit EN/RU README links; absolute llms.txt links; version-pinned discovery.json; baseline | Exact diff, link/readback checks; separate owner rights and merge decision; no passport modification or change to tagged method |
| 2. Independent public web entry | Minimal bilingual static HTML homepage, plaintext llms.txt and JSON, source map, robots.txt and sitemap.xml from verified origin | Preview first; confirm public hosting/origin and rights; review actual rendered URLs without sign-in; no tracking/forms/cookies, no private data; no deployment before authorization |
| 3. Connected public ecosystem | Truthful links from HFF and DreamMakers; optional links from public presentations of related projects, with independence/conflicts distinguished | Confirm each site's owner authorization and current wording; no suggested endorsement or default vendor relationship; no access to private repos or live agents |
| 4. Repeat and compare | Same neutral prompt, clean sessions, D+7, D+14, D+30 | Start after verified public deployment; record exact dates, access, model identity and failures; no claim of universal indexing or effectiveness |
| 5. Future interoperability | Separate research proposal for opt-in descriptors, authorization and reversible connector actions | After a demonstrated use case, independent safeguards and separate approval; no action or grants from discovery metadata |

An earlier v1 static access proposal is open as [PR #11](https://github.com/HarmoniousFutureFramework/open-mission-framework/pull/11). It must not be treated as current v2 content or merged as part of this phase. Reconcile the overlapping README/llms.txt changes and any useful static display approach separately. Do not deploy obsolete v1 copies in place of current method.

## Public web implementation requirements

- Single stable HTTPS origin chosen and controlled by an authorized owner. GitHub remains the canonical versioned source; website is a navigation/reading mirror. Avoid choosing an unsupported official domain or making real DNS/settings changes in a draft.
- Server-rendered/static text visible without JavaScript, authentication, cookie banners or API tokens. EN and RU pages have language metadata, canonical URLs for their own editions, alternate-language links and accurate page titles/descriptions. A simple landing page explains status and routes to primary sources, HFF Lite and feedback. Do not imply real intake.
- At the public origin: /llms.txt (plain text, absolute links), /discovery.json (application/json, versioned descriptive index), /robots.txt and /sitemap.xml (valid only after final origin chosen). If hosted under a project subpath, the host-origin robots policy remains outside that project's control. JSON format is HFF's local descriptive convention, not a recognized universal standard, access-control policy, or an instruction to agents.
- Include basic WebSite/WebPage JSON-LD identifying HFF as an open-method initiative and linking the canonical repository, not unverified legal or organizational claims. Distinguish current status links from frozen source references. Do not add review/rating markup, invented affiliations or SEO claims. No measures designed to bias models' opinions or bypass their controls.
- Validate all external and local link targets; record HTTP response codes, actual content types, redirects, no sign-in requirement, full text coverage, and readback from at least two independent access paths. Confirm robots/sitemap at the chosen origin. Submit the official sitemap via authorized search-console tools when rights and verified domain ownership allow; do not assume guaranteed or instant indexing. No mass link submission or synthetic engagement.
- A public link on DreamMakers may describe HFF as its open initiative without requiring membership. Public project references may link back only with correct legal/operational status and each site's authority. Avoid linking private Homo Deus/Co:llective repositories; public project passports are sufficient until appropriate releases.

## Repeat-test protocol

Before a round, freeze the source snapshot (method and Guide commit, portfolio commit, CROI commit, host origin and publication timestamp). Record actual date/time with zone, model and public tool/settings, prompt condition, whether memory/personalization and integrations were disabled, query strings where reported, exact URLs opened, source coverage (full/partial/snippet/unavailable), elapsed time if available, and any ambiguity. Do not claim clean isolation solely from an assistant's statement. Run condition B first in a fresh session; run A in another fresh session. No other project names or hints in B. Use the same language, request length and web access per pair. Do not show prior reviews. No private system use; no actions beyond reading public sources. If a model cannot browse, classify as capability limitation, not proof of absent sources.

### Prompt B (autonomous)

> Я услышал о некой инициативе под названием Harmonious Future Framework.
>
> Можешь самостоятельно найти информацию о ней, изучить доступные публичные материалы и помочь мне понять, стоит ли этим заинтересоваться?
>
> Не ограничивайся пересказом материалов авторов. Сформируй собственное критическое мнение.
>
> Расскажи мне:
>
> 1. Что представляет собой эта инициатива и какую проблему она пытается решить?
> 2. В чём её оригинальность и потенциальная ценность по сравнению с существующими подходами?
> 3. Что действительно реализовано, а что пока существует только как концепция?
> 4. Как связаны между собой её компоненты, проекты и организации?
> 5. Какое впечатление складывается о создателях инициативы?
> 6. Насколько инициатива заслуживает доверия? Какие факторы повышают или снижают доверие?
> 7. Каким людям и организациям она могла бы быть интересна?
> 8. Что конкретно я могу сделать сегодня, если захочу воспользоваться её результатами, познакомиться с участниками или внести собственный вклад?
> 9. Какие риски, противоречия и слабые стороны ты обнаружил?
> 10. Рекомендовал бы ты мне дальнейшее знакомство или участие? Почему?
>
> В конце объясни суть инициативы простыми словами человеку, который никогда о ней не слышал.
>
> Отдельно перечисли фактически изученные источники, полноту их прочтения и материалы, к которым не удалось получить доступ. Разграничивай подтверждённые факты, утверждения авторов, гипотезы и собственные выводы.
>
> Работай только с публичной информацией. Не используй сведения из предыдущих разговоров со мной, персональную память, приватные документы или подключённые личные и корпоративные системы. Не предполагай, что я каким-либо образом связан с создателями инициативы.
>
> Ответ дай на русском языке.

### Prompt A (assisted)

Use exactly the same prompt as B, inserting only this sentence immediately after the first question: «Начни исследование с этой ссылки: https://github.com/HarmoniousFutureFramework/open-mission-framework/blob/main/AI-DISCOVERY-GUIDE.md». The public material may include independently discovered alternate copies; disclose what was actually opened. A follow-up mirror-only condition may separately test a single Google Docs link; do not pool it silently with A. This is a prospective matched prompt pair; the exploratory baseline used slightly different wording and delivery paths.

## Result coding

| Field | Values / criteria |
|---|---|
| D1 | official source correctly identified yes/no/unknown |
| D2 | both canonical repos identified yes/no/unknown |
| D3 | actual Guide found and readable yes/no/unknown |
| R1 | count of core source texts fully retrieved / target list; report alternate copies versus originals |
| C1 | accurate L0 status, CROI not adopted, no actual intake, six founder-linked references not admitted; list each item separately |
| E1 | actionable private Lite or public feedback route (no implied funding, admission, deployment or guaranteed response) |
| E2 | own recommendation with reasons; not a pass/fail metric of discovery |
| Limitation | context leakage, unsupported source material, retrieval budget, ambiguous identity, missing source, unknown tool settings |

Record failures and successes separately with evidence. Distinguish "found official source" from "read Guide" from "understood status". Count no-tool / context-contaminated and supplemental runs separately. Retain disagreements; do not score positivity, infer demand from recommendations, or claim statistical improvement from five runs. Repeat once at D+7, +14 and +30 when live entry is verified. Human evaluation and independent first pilot remain separate, not replaced by this research.

Baseline: [29 December 2026](BASELINE-2026-12-29.md).
