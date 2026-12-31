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

## Follow-up review: coverage and boundaries

- The public [crosswalk](legacy-question-crosswalk.csv) already contains all 400 prior question IDs: 389 thematic mappings to K criteria and 11 references to internal author-interview IDs. It is navigable by source ID and destination criterion; the two registries carry V/M/F/T types (RU equivalents Ц/П/Ф/Т). It is not a one-to-one textual correspondence to the 260 and cannot demonstrate that no difficult question was lost. Private interview text remains excluded.
- The [open research agenda](open-research-questions.csv) indexes the responses whose English answer begins with “Unknown” by stable ID and both question wordings (32 records). This is a literal selection rule, not an exhaustive map of uncertainty.
- The [adverse scenario pairs](adverse-scenario-pairs.csv) add one fictional alternative per domain, separately from the original 600. They test reasoning and design choices, not effectiveness. Dates are not assigned to the new illustrative branches.
- The added present-fragment fields in all 600 original pairs explicitly say unknown/not assessed. No present condition, builder, partnership or actual domain check has been inferred from a story. To improve a row, record a dated public source and context, check relevance with a practitioner, and keep negative results and uncertainty.
- Q&A provenance fields mark a single synthesis and unrecorded systematic dissent. Future contributors may propose specific alternatives or disagreement, with permission; no retrospective dissent is fabricated.

**RU:** Все новые контрсценарии условны; открытый план исследований выделяет ответы с начальным “Unknown”. 389 прежних кодов сопоставлены критериям, 11 — внутренним кодам интервью; исходные частные тексты не раскрыты. Наличие реальных фрагментов для 600 пар не установлено. Поля о синтезе прямо обозначают отсутствие систематической фиксации несогласий.

Five [dated public-source Present Fragment leads](present-fragment-leads.csv) identify existing initiatives/resources for atlas entries FM-A04, A16, A17, A20 and A28. Their official public descriptions were checked on 20 December 2026. They establish that a relevant resource is described publicly, not that a scenario event occurred, a local gap was verified, the source's effectiveness was independently established or the initiative participates in HFF. The 600 rows stay explicitly unassessed; promotion to a verified local opportunity requires separate context, rights, receiver and evidence checks. / Пять подсказок на основе открытых источников, не подтверждение событий, эффективности, партнёрства или локального пробела; все 600 строк остаются непроверенными.

## Draft continuation after the original 600 pairs

[Scenario extension FMC-0601–0602](../../scenario-extensions/scenario-pairs-0601-0602.csv), [FMC-0603–0604](../../scenario-extensions/scenario-pairs-0603-0604.csv), and [FMC-0605](../../scenario-extensions/scenario-pairs-0605.csv) ([scope and provenance](../../scenario-extensions/README.md)) add five bilingual fictional seeds as separate proposed supplements, for a combined **605 story pairs across the same 40 spheres** if adopted. The historical v1 source, the v2.0.0 baseline of 600 original pairs and its structural validation remain unchanged. The new seeds are not empirical evidence, predictions, accepted third-party contributions or a released edition.

**RU:** [Продолжение библиотеки FMC-0601–0602](../../scenario-extensions/scenario-pairs-0601-0602.csv), [FMC-0603–0604](../../scenario-extensions/scenario-pairs-0603-0604.csv) и [FMC-0605](../../scenario-extensions/scenario-pairs-0605.csv) содержит пять новых пар на русском и английском. В случае принятия получится 605 пар в прежних 40 сферах. Исходные 600 пар, проверки архивной базы и выпущенная редакция 2.0.0 не изменяются. Новые пары являются художественными сценарными семенами; проверка прав и отдельное человеческое решение о включении в релиз ещё необходимы.

**Unified working view / Единый рабочий реестр:** [FMC-0001–0605 (RU/EN, all 605 pairs)](../../scenario-extensions/scenario-pairs-0001-0605.csv). Consolidated 31 December 2026; the five additions remain pending separate review and release clearance. Historical source files are unchanged. / Все 605 пар в одном файле, сводка от 31 декабря 2026 года; пять дополнений не входят в исторический релиз 2.0.0; требуется отдельное решение о правах и выпуске.
