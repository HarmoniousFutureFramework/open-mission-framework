# HFF 2.0 editorial response and release gate

Draft · 20 December 2026. Baseline: v1.0.0, commit `aa5e063270464a6c6b6502a29ee84040c587bd99`. Original concept: Serhii Cheromush. The editorial synthesis was AI-assisted. It is not a new independent review of the proposed revision. The source critique reports were internal working materials; the table paraphrases recommendations, not quotations, signatures or endorsement. Reviewers had different coverage and scales. No composite score is claimed.

## Recommendations addressed

| Recommendation cluster | Inputs | 2.0 response | Residual work |
|---|---|---|---|
| One concise usable core; coherent theory of change; fewer repeated plans | Claude, Gemini, Grok, Muse, Portal; Claude review of 2.0 | [Core](../en/v2/README.md), [canonical six-step cycle](../en/v2/method.md), [one 100-day plan](../en/v2/evaluation.md), seven prompts, five entry points | Test the instructions with unfamiliar teams; actual capacity, owners and budget |
| No empirical claims without real cases, strong alternative, negative outcomes and independent replication | All five v1 critiques; Claude's 2.0 assessment | Claim-specific levels, preregistration, proposed roles and falsifiers for 23 criteria, two fully structured fictional cases incl. no-build | Two actual L2 cycles, at least one independent L3 replication and comparative HFF result; 5–7 further cases if justified |
| Public usability and an open practical contribution route | All five | Proposed governance, narrow public issues intake, structured template; alternative assisted intake without GitHub; 90-minute session | Appoint independent people, verify intake capacity, private channel and repository safeguards; only then accept external patches for merge |
| Neutrality, founder capture, proprietary branding and economic claims | All five; 2.0 review flags named references | Separated [DreamMakers case](../en/v2/dreammakers.md); neutralized 22 question/answer entries and six brand-specific scenarios; old portfolio explicitly historical; rights and no implied funding retained | Human-confirmed disclosures, independent resource governance, approvals and external review; no actual economic pilot |
| CROI calibration and rejection of magic score | Claude, Gemini, Grok, Muse, Portal | Non-compensable admissibility; multidimensional comparison; sensitivity, dissent, costs and alternatives | Reproduce prior calculations or retire them; compare independent evaluators on real external projects. No financial offering |
| Governance, human agency, security, disagreement, ecological and cultural pluralism | All five | Explicit rights gates, human ownership, stop, repair, exit, conflicts, appeal, dissent and Earth-first constraint; no authority from model output | Independent human review, roles, operating procedures, safeguards and affected-community consultation; red team real tests |
| Simulation, privacy and consent | Claude 2.0; broader review warnings about claims | [Simulation disclosure](../en/v2/simulation.md): professionally diverse internal 222-person reference set, roles instead of names, no participation or endorsement, synthetic level 0, open amendments | Real invited authors and consent; independently designed additional model runs, cultural diversity and logged disagreements |
| Dates, 40-domain alignment, scenario library and atlas | Claude, Gemini, Muse, Portal; Grok on authorship | Proposed canonical taxonomy, preserve FMC IDs and years as narrative anchors, 600 bilingual pairs, 40 conflict checks and 40 indexed atlas seeds; no prescribed horizons | Source-backed present fragments and builders, enrich all 40 cards only after real verification; culturally plural co-authorship and deeper adverse scenarios |
| Research context, alternatives and evidence sources | All five; Claude 2.0 | [Preliminary map](../en/v2/related-work.md) incl. foresight, backcasting, commons, mission orientation, collective intelligence, mental contrasting, preregistration; ecological/public data leads | Systematic literature review, critical dialogue, public data source validation, actual partner outreach without implying affiliation |
| Structure, translation, citation and indexing | Claude, Gemini, Muse, Portal | EN/RU core and aligned criteria; bilingual 260-answer and 40-domain-check registers, 400-item trace, data card, citation and machine-readable index; unified new status | Qualified human source/translation cross-read; coordinate with existing AI-accessibility draft PR (do not overwrite it) |
| More useful tests and real builder/challenge catalog | Gemini, Claude, Portal | Full teaching cycles, structured record schema with negative evidence test; additional synthetic information-quality benchmark | Rights-cleared generic runnable checks where needed, real model runs and independent verified external builders/challenges; no fake catalog or GEO measurement |
| Status and provenance contradictions in v1 | Claude, Gemini, Muse, Portal | Keep historical release immutable; add [version-status rule](VERSION-STATUS.md), v2 navigation and change entry, clear distinction between draft and official versions | Exact-revision release decision and public status update; no historical tag rewrite |
| Cost, difficult scaling and long-term visions | All five | Bounded resources, no simultaneous 40 pilots, assumptions and fallback, conditions for stopping, account for local life, not merely distant goals | Test practical costs, scalability, independent economic analysis, decision on further rollout |

## Separate advisory review of PR #12

The reviewed starting head was [4edb737444ef4aa412d46b052054a3527ce0ee41](https://github.com/HarmoniousFutureFramework/open-mission-framework/commit/4edb737444ef4aa412d46b052054a3527ce0ee41). Two separate AI executions reviewed method/governance and structured data/provenance; four translation executions covered 65 questions each and cross-read one another’s translation batches. These were supervised, separate executions of the same model, not independent human reviewers or a comparison of distinct LLMs. They had no access to the internal reference roster and no GitHub write role. Their findings are advisory.

| Finding | Disposition in this revision |
|---|---|
| M01, M04–M05: safety gates, evidence and preregistration | Clarified non-compensable limits, independent L1 verification, causal claim boundary, discovery versus preregistration and artifact mapping. |
| M02, M06: intake and independent governance | Clarified public and persistent issues, nonidentifying submissions, consent/authority and handling conflicts. |
| M03 / DATA-01: bilingual protocol drift | Aligned 23 headline criteria in EN with the RU source and canonical data; stronger general evaluation gates remain explicit. |
| M07–M10: historic instructions, candidate status, privacy and usability | Clarified operative draft versus historical materials, exact-release gate, privacy limitations, attribution and full translated registers. |
| DATA-02–04: toolkit discriminator, benchmark and CFF | Included mandatory kind field for six record types; renamed the unverified obstacle label, documented deterministic oracle; selected CFF dataset for the versioned documentary data corpus, not a software classification. |
| DATA-05–09: licensing, overlap, generic edits, schema limits and privacy | Added [per-work rights register](RIGHTS-REGISTER.md); recorded overlap below, revision flag scope and retained structural-not-real-evidence warning; human privacy/rights checks remain open. |
| Translation cross-reading and source ambiguities | Integrated localized translation corrections and ten bilingual answer revisions; see [record](data/qna-review-revisions.csv). Full 260-answer and 40-check translations are AI cross-read; human verification remains open. |

PR [#11](https://github.com/HarmoniousFutureFramework/open-mission-framework/pull/11) separately drafts AI-accessibility work for v1 and overlaps in three root paths: README.md, README.ru.md and llms.txt. As long as #11 remains unmerged, #12 may be considered against its current base; after #12, rebase/review #11 against the new canonical v2 index, retaining v1-specific renderings as explicitly historical where appropriate. If #11 merges first, reconcile the three paths and repeat checks on the changed base. Neither sequencing proposal is merge authorization.

## Follow-up conceptual restoration

During external advisory review of commit [3cf3811b1320142d3e38ea788fe843a476d7f576](https://github.com/HarmoniousFutureFramework/open-mission-framework/commit/3cf3811b1320142d3e38ea788fe843a476d7f576), an external advisory reviewer identified, and the author confirmed, a substantive weakness: separating founder-specific assets and narrowing the practical method had also displaced the civilizational mission and the first edition's cultural and inspirational mechanisms from the active core. On 20 December 2026 the author explicitly requested their restoration while retaining the new method.

The [RU vision](../ru/v2/vision.md) and [EN vision](../en/v2/vision.md), both short cores, root navigation and vocabulary now restore the civilizational aim, the original 12-principle manifesto, Man Who as an open archetype, Future Memories, Dreamoir/Collective Dreamoir, inspiration and joy in the journey. No private roster, character or branded creative assets, individual records, third-party endorsements, funding commitments or new operational authority are introduced. The first-edition texts remain unchanged. The original manifesto wording is retained, with heading hierarchy adapted; provenance and rights notices remain.

The six-step method, 23 criteria, 260 Q&A records, 400 legacy mappings, 40 domain checks, 600 pairs, toolkit, evaluation/governance protocols and evidence boundaries remain intact. Cultural invitation is not project consent or proof of effect. This is a scoped editorial follow-up, not closure of other external-review findings. External reviews of the prior exact commit remain valid for that commit only; recheck this diff and the final merged proposal, rights and translation before release.

## Required before the official 2.0 release

- [ ] Human confirms the exact proposed revision, wording, rights and scope of publication, including attribution and translations; no third-party report, private list, invitee names, private links or personal records published.
- [ ] Independent cross-AI and human review of the actual diff; not approval by its author or drafting assistant. Resolve findings separately for Russian source, English summary/translation and data. No score from the first-edition critiques is the score of this draft.
- [ ] Verify structures, 23/260/400/40/600 coverage, translations and safety/privacy. Static checks are necessary, not sufficient.
- [ ] Clarify external input process, independent decision-makers, private reporting and repository controls without expanding AI authority; follow SECURITY and AGENTS.
- [x] Full AI-assisted EN rendering of the 260 questions/answers and 40 domain checks; separate AI cross-reading performed.
- [ ] Qualified human cross-reading of the full English registers and corrected bilingual criteria; record any subsequent decisions and revisions.
- [ ] Approve a baseline, resource limits, evaluators and preregistration plan for at least one real independent route. Clearly distinguish release of a method from empirical validation of its effectiveness.
- [ ] Confirm the documented PR #11 sequencing and recheck mergeability against the actual base. Do not publish a tag or edit the older tag until the maintainer makes the separate release decision.
- [ ] Complete the [per-work register](RIGHTS-REGISTER.md) by approving or excluding each proposed work; determine which documentation, structured data and schemas are rights-cleared under CC BY-SA 4.0; future software is separately subject to Apache 2.0 policy. Do not imply rights in excluded marks or data.

## What remains outside scope

No names/profiles/person-to-task mappings or internal interview contents; no legal formation, investment product, grant award, partner appointments, autonomous agent writes, workflow changes, permissions change, real personal datasets or uncontrolled technology deployments.

A solid documentation release can be made before all empirical tests, if its status is honest. It is not equivalent to reaching implementation maturity. Publish valid refusals, failures and uncertainty; revise the method where real evidence warrants it.
