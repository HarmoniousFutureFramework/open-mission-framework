# HFF Toolkit 2.0 / Инструменты HFF 2.0

**Draft · project hypotheses; do not treat a filled template as consent or evidence.** The [canonical method (EN)](../../en/v2/method.md) and [method (RU)](../../ru/v2/method.md) define how to use these tools. Use only the fields needed for your next decision. Keep private copies separate; publish an explicitly permitted, redacted version only.

| Artifact / Артефакт | Purpose / Назначение |
|---|---|
| dream | Describe a possibility, obstacle, if/then plan and limits / Карта мечты, препятствие, условный первый шаг, пределы |
| opportunity | Verify the gap, source, reuse and alternative / Карта возможности и подтверждённого пробела |
| agreement | Establish real authority, consent, cost, acceptance and exit / Карта соглашения, полномочия, труд, приёмка |
| decision | Evaluate admissibility, alternatives and continuing/stopping / Лист решения, допуски, альтернативы, остановка |
| evidence | Record baseline, observation, cost, uncertainty and evidence level / Запись свидетельств |
| transfer | Handover, permitted rights and correction / Передача, права, повторение, поправка |

[Markdown worksheet (EN/RU)](worksheet.md) · [CSV field dictionary](fields.csv) · [JSON schema](record.schema.json) · [Blank JSON bundle](blank-bundle.json).

Full fictional teaching examples: [dream-led route](../examples/dream-led.json), [resource-led route](../examples/resource-led.json), [example walkthrough](../examples/README.md).

Every record has a unique project-local ID, version, status, explicit synthetic flag, and share scope. Never put real identifiers, medical records, account credentials, internal files or private links into public teaching examples. A published copy is not a grant of operational authority. A claimed effect must be verified separately. Validate records against the schema as a structural check, not evidence of lawful admission or successful implementation. Change templates through the [correction process](../../en/v2/governance.md).

Use [HFF Lite EN](../../en/v2/lite.md) / [RU](../../ru/v2/lite.md) for one-card low-risk exploration or [assistant prompt EN/RU](assistant.md) for a supervised session. Standard/Full may use the complete six-record toolkit. Blank bundle and examples are JSON arrays: validate **each record** against Draft 2020-12 schema, then check unique IDs, consistent project ID, kind coverage and cross-record meaning; an array is not itself one record. [Local validator](../../../tools/README.md) tests the package and allows validating an individual bundle without network or external model calls. Passing syntax is not real consent, evidence, safety or rights clearance.

Optional structured decision gate assessments and within-bundle record links are additive fields; existing textual gates remain required. Unknown is not pass, and not_applicable requires an actual reason outside schema. All real gates in the fictional bundles are deliberately unknown. / Дополнительные структурные допуски и связи записей не отменяют текстовых полей; неизвестное не означает допуск.
