# Static checks of proposed HFF 2.0.0

Candidate prepared 20 December 2026. Separate advisory AI reviewers and the coordinating assistant performed structural checks. These are not independent human approval, distinct-model approval or field evidence.

| Check | Observed result |
|---|---|
| Criterion IDs | 23 unique, bilingual headline fields consistent between JSON and Markdown, including the Q&A annex; all proposed empirical effects L0; roles not confirmed |
| Question and answer IDs | 260 unique rows in each language; full Q/A text and types match the Markdown in each language; metadata consistent across both; all synthetic; ten RU source-answer corrections explicitly tracked with EN wording |
| Legacy question crosswalk | 400 unique earlier question IDs, thematic dispositions; source retained |
| Domain checks / taxonomy | 40 each; RU/EN Markdown and respective CSV rows match; IDs, criteria and scenario links aligned |
| Scenario pairs | 600 unique FMC IDs; both languages and historical years matched the prior source audit; six explicitly flagged brand-neutral wording changes; unchanged in this review pass |
| Atlas index | 40 nonempty historical entries; exact source matches in prior data audit; present fragments and real builders unverified |
| Toolkit | JSON Schema Draft 2020-12 valid; 18 blank/fictional records validate; synthetic record with evidence level 2 is rejected; field dictionary includes all six mandatory kind discriminators |
| Information-state benchmark | 36 distinct fictional input records match the deterministic expected-label oracle; no model runs or actual navigation evidence |
| Citation | CITATION.cff validates against official CFF 1.2.0 schema; dataset denotes the documentary data corpus, not software or an empirical dataset |
| Rights register | All 57 candidate paths accounted for; clearance is pending, not implied by structural coverage |
| Privacy | Coordinating assistant repeated a local literal scan across the 57-file candidate: zero full-name and zero capitalized last-token matches against the internal 222-reference set; zero matches for private Drive/Library links or obvious credential patterns. Neither roster nor permission evidence was shared with review agents or copied into the proposed package. Independent advisory reviewers checked public files but did not access the roster. No guarantee about all aliases, transliterations, indirect identifiers or every historic Git ref; human privacy review remains required. |
| Navigation | 275 ordinary relative Markdown targets resolved against the prior GitHub tree plus candidate files. Anchors, external source validity and linked literature are not comprehensively verified. |

All stated structural checks passed in the reviewed candidate. They do not prove efficacy, completeness of source interpretation, human translation quality, legal clearance or actual consent. See [review trace and release gates](REVIEW-TRACE.md).
