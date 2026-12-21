# HFF 2.0 data register / Реестр данных

**Proposed, non-empirical documentary data.** The versioned [v1.0.0 source](https://github.com/HarmoniousFutureFramework/open-mission-framework/tree/aa5e063270464a6c6b6502a29ee84040c587bd99) is preserved. All data here is draft documentation for review; applicable rights and license scope must be recorded before formal release. Original concept: Serhii Cheromush. Extraction, anonymizing brand edits, translations and synthesis assisted by AI.

| File | Records | Scope |
|---|---:|---|
| [criteria.json](criteria.json) | 23 | Bilingual main questions and success conditions; proposed roles, deadlines and falsifiers; all empirical effects L0 |
| [questions-and-answers-ru.csv](questions-and-answers-ru.csv) | 260 | Full provisional Russian answers; types and synthetic status; no real-person attribution |
| [questions-and-answers-en.csv](questions-and-answers-en.csv) | 260 | Full provisional English translation, separately AI cross-read; human verification pending |
| [qna-review-revisions.csv](qna-review-revisions.csv) | 10 | Bilingual source-answer corrections from the PR review, with previous RU and revised RU/EN wording and reason |
| [question-revisions-ru.csv](question-revisions-ru.csv) | 4 | Original and current wording of revised questions; stable IDs |
| [legacy-question-crosswalk.csv](legacy-question-crosswalk.csv) | 400 | Original question IDs mapped to 23 criteria or internal author interview references (no private interview contents); thematic rather than one-to-one textual mapping |
| [domain-taxonomy.csv](domain-taxonomy.csv) | 40 | Proposed canonical RU/EN domain names and 15 seeds each |
| [domain-checks-ru.csv](domain-checks-ru.csv) | 40 | Proposed conflict/transferability checks; not tests performed |
| [domain-checks-en.csv](domain-checks-en.csv) | 40 | English translation of all proposed domain checks; human verification pending |
| [scenario-pairs.csv](scenario-pairs.csv) | 600 | RU/EN near/far scenarios with original IDs and years; six brand-specific near-horizon wordings neutralized, flagged; source paths and exact commit |
| [atlas-index-en.csv](atlas-index-en.csv) | 40 | Existing v1 atlas seeds and fields requiring verification; not 40 completed Opportunity Cards |

IDs use Latin K/S/A in data for stable interchange; the Russian text uses Cyrillic К/С/А. FMC IDs and chronology are unchanged. Dates express historical narrative anchors, not statistical forecasts or project commitments. Prior scenarios can conflict; preserve diversity and allow rejection, update and independent adaptation. The four question wording revisions are distinct from the broader original 22-row generic-edit flag, which also covers answer edits. The ten subsequent source-answer corrections are tracked separately and retain stable IDs; historical founder-related wording in the question revision log is intentionally preserved as revision history, not current normative wording. The six brand-neutral changes do not alter dates or imply rights to any mark. The atlas indexes only public source text; no claim that present reality, builders, risk or a minimum experiment have been verified for all 40 seeds.

Coverage checks establish structure, not semantic truth or independent human translation quality. No member names, profiles, biography mappings, private links or invitation data are included. New scenario seeds, source-backed Present Fragments, external builders, corrections and objections can be proposed under the [governance process](../../en/v2/governance.md).

**RU:** Все данные являются проектом методологической документации. Утверждённые права на конкретные материалы и итоговую лицензию нужно записать перед релизом. Сценарные годы — исторические художественные ориентиры. 260 ответов синтетические, 400 прежних вопросов сопоставлены тематически, 40 проверок не выполнены в реальности. Списка 222 человек и связей с их профилями здесь нет.
