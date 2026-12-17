# First bilingual documentation release checklist

**Выпуск не утверждён.** Ни один из перечисленных проектов не запущен этим документом. Решения по тексту и правам ещё открыты. [Русский указатель](docs/ru/README.md) · [English index](docs/en/README.md)

**Unreleased · 16 December 2026.** Checks below refer to specific drafts. A checked box records work performed. Only the maintainer can authorize a release. The working branch is `docs/framework-foundation` in [PR #2](https://github.com/HarmoniousFutureFramework/open-mission-framework/pull/2).

## Sources and editorial changes

- [x] Compared the Russian Framework v1.0 and its embedded Appendix A with the source text. They match. The first editorial change to Appendix B was in [FMC-0598](https://github.com/HarmoniousFutureFramework/open-mission-framework/commit/20af846a1f14f03b2649aa903b9e7ea2a8355215). «Спустя 18 лет» preserves 2044 → 2062. The [change log](CHANGELOG.md) also lists the three later changes and the public concept credit.
- [x] Checked the Russian public editions used by the new translations at `56aef7723c7de598ad99ca8c004b74af993bbf89`. The source files remain unchanged. The 16 December GEO edits to both strategies are separate from this translation check.
- [x] **Appendix C v0.1.** Restored the CROI table from exported text. The Russian public edition separates the Active Mission Portfolio from Appendix D in §41. Scores are illustrative. The component scores and conversion needed to reproduce the ranking are missing.
- [x] **Appendix D v0.3.** Restored tables, replaced private references with public links or availability notes and corrected the footer from v0.2 to v0.3. Earlier editions mentioned as history retain their dates.
- [x] **Trust-Based Contribution Economy v0.1.** Generalized internal approval instructions and replaced private references. Retained the existing English translation.
- [x] **Open Source Strategy v1.0.** The 15 December public update identifies the repository and licensing policy, revises outreach and pilot wording, removes private references and adds §08. **Activation Strategy v1.0** was reconstructed by ChatGPT from discussions on 15 December. No separate authorial source has been verified.
- [x] **Manifesto.** ChatGPT transcribed the text from the later Russian poster dated 12 November 2026 and translated it. The 11-principle version is separate. Layout was adapted for Markdown. The artwork and symbols are excluded.
- [ ] **GEO v0.1, 16 December 2026.** Independently check the [Russian proposal](docs/ru/geo-strategy-v0.1.md) and [English translation](docs/en/geo-strategy-v0.1.md), both route examples, the synthetic JSON and changes in Activation §§2, 4, 9–11 and Open Source §§02 and 08. Check that unknowns are preserved and that a single route attribute is never treated as proof of accessibility. No measurements or external publishing have been authorized by these drafts.

## Evidence of review

| Documents | Evidence | Limits |
| --- | --- | --- |
| Framework, A and B · [PR #3](https://github.com/HarmoniousFutureFramework/open-mission-framework/pull/3) | ChatGPT compared Claude Code's [51 sections and 40 scenarios](https://github.com/HarmoniousFutureFramework/open-mission-framework/pull/3#pullrequestreview-6382213023) and [600 pairs in 40 spheres](https://github.com/HarmoniousFutureFramework/open-mission-framework/pull/3#pullrequestreview-6382229589) with the Russian editions. [Corrections checked](https://github.com/HarmoniousFutureFramework/open-mission-framework/pull/3#pullrequestreview-6382248993), including the ending of A and changes to 21 pairs. [Final status check](https://github.com/HarmoniousFutureFramework/open-mission-framework/pull/3#pullrequestreview-6382267152) at `1f4620c8977714ac5f2cd1033a2ffb21bc025133`. | The three subsequent edits to Appendix B need a fresh reading. |
| Earlier source and policy review · [PR #4](https://github.com/HarmoniousFutureFramework/open-mission-framework/pull/4) | Claude Code's report at `29eeae9cdedbc79962ba20e0ddaa1eb9d9bbf470` covers Russian C, D and both strategies, the contribution playbook in both languages, and licensing at `19fc9b8aa31ccd7002ab991fc45e6347c3f32f65`. | Findings remain open. The report predates the new English translations, manifesto and navigation. |
| Appendix D · [PR #5](https://github.com/HarmoniousFutureFramework/open-mission-framework/pull/5) | ChatGPT compared Claude Code's [translation](https://github.com/HarmoniousFutureFramework/open-mission-framework/pull/5#pullrequestreview-6382338046) with the Russian text across §§0–25, 10 subsections, 32 tables and 15 references. [Follow-up](https://github.com/HarmoniousFutureFramework/open-mission-framework/pull/5#pullrequestreview-6382384598) at `db63412`. The two status notices changed at `018bc33187375329a12a38f74e0e6ce0eba7b7ee`. The translated body is unchanged since the follow-up. | §23 still needs a reading of the Russian source. The source review in #4 is separate from this translation check. |
| English Activation, Open Source and C · [PR #2](https://github.com/HarmoniousFutureFramework/open-mission-framework/pull/2) | ChatGPT translated 12 sections, §§01–08 and §§0–42 respectively. Coverage checks include the 13 portfolio entries in C §35 and the 15-candidate table. | Translator checks only. No independent review of these translations is recorded. |

These are AI reviews, including comments made under a shared account. They confer no formal approval. Structural checks alone cannot establish fidelity.

## Решения автора от 16 декабря 2026 года

- [x] **Манифест.** Выбрана редакция с 12 принципами.
- [x] **Activation Strategy.** Восстановленный текст с учётом GEO принят за рабочую основу. Запуск и сроки пилота не утверждены.
- [x] **Приложение B.** В FMC-0020 речь идёт о персональных ИИ-компаньонах для навигации. FMC-0499 (2044 → 2062) и FMC-0539 (2041 → 2059) уточнены до «Спустя 18 лет». Годы сохранены в обеих редакциях.
- [x] **Harmonious Economy и Trust-Based Contribution Economy.** Оба направления остаются исследовательскими без обязательств по реализации на первом этапе.
- [x] **Active Mission Portfolio.** Портфель отобранных проектов будет подготовлен отдельно от приложения D. Подтверждена правка §41 приложения C.

Автор концепции — **Сергей Черёмуш**. Согласованная подпись латиницей — **Serhii Cheromush**. Это согласование касается подписи. Права на отдельные материалы, переводы и выпуск проверяются отдельно.

## Проверка внесённых изменений

- [ ] Сверить три изменённых дальних события в [русском тексте](docs/ru/appendix-b-scenario-library.md) и [переводе в PR #3](https://github.com/HarmoniousFutureFramework/open-mission-framework/blob/85e8fd033a1717782a4833f0e8aafcf8bd562c0e/docs/en/appendix-b/README.md), а также редакционные пометки и [границы исследования в PR #5](https://github.com/HarmoniousFutureFramework/open-mission-framework/blob/73afbeef4a40b73f7f9b6f9614e620c90d166641/docs/en/appendix-d-harmonious-economy-v0.3.md). Предыдущие ревью выполнены до этих изменений.
- [ ] Сопоставить предложенные сроки в Activation Strategy §10 и Open Source Strategy §06. Проверить смысл слова «закрытые» в приложении D §23. Сохранить требования согласия, сверки и исполнения для взаимозачёта.
- [ ] Названия проектов, концепции и возможные эксперименты разрешены. Проверить, что примеры не содержат закрытой информации и не приписывают компаниям обязательств.

## Rights by work

The [licensing policy](LICENSING.md) selects CC BY-SA 4.0 for cleared texts and Apache 2.0 for future original code cleared for release. No blanket grant applies. Each row covers both languages where present. **Open** means that the rights holder, permitted public credit and authority to publish and license this version, including any translation or adaptation, still need a documented decision. Authorship of a draft or review alone cannot establish those rights.

| Work | Clearance | What to verify or exclude |
| --- | --- | --- |
| Framework v1.0 | Open | Text and translation rights. The universal Man Who archetype may be described in cleared text. Character rights and creative assets remain separate. |
| Appendix A | Open | Each scenario and any borrowed material. No grant over artwork or likenesses. |
| Appendix B | Open | Scenario provenance. Exclude Celestia branding, logos and proprietary assets. Preserve the privacy of individual Dreamoir entries. |
| Appendix C v0.1 | Open | Table source, project descriptions, third-party names and attribution. |
| Appendix D v0.3 | Open | Examples, references, external materials and named projects. Check that no endorsement is implied. |
| Contribution playbook v0.1 | Open | Examples and third-party terms. No company participation is implied. |
| Activation Strategy v1.0 | Open | Check translation rights, attribution and any story examples in the accepted working draft. |
| Open Source Strategy v1.0 | Open | Public amendments and references to external communities, events and marks. |
| GEO proposal and FMC-0021 teaching example v0.1 | Open | Confirm attribution, source and adaptation rights in both languages. Review the terms for the synthetic JSON separately before any distribution. |
| Manifesto | Open | Selected poster text and its translation separately from the artwork. |
| Editorial notes, indexes and guides | Open | Contributors' authority, credit and change notices. Preserve original notices on the license texts. |

- [ ] For each work record the exact version, rights holder, approved attribution, evidence of permission, applicable license and exclusions, or omit the work. Keep private evidence outside the public repository. Check third-party terms and ShareAlike compatibility before reuse.
- [ ] Keep trademarks, names, logos and the Man Who character outside automatic licensing. For the archetype use *the person / they* and for a specific male character use *he*. Dreamoir is an open book concept for recording dreams and working toward their realization. It has no brand exclusion. Personal entries and third-party content remain protected.

## Before requesting approval

- [ ] Obtain an independent reading of the new English strategies and C, both manifesto drafts and the revised editorial material. Resolve the remaining findings in #3–#5 against the exact candidate revisions.
- [ ] Record a disposition for the critical and high-priority findings in #4. Check trusted review boundaries, provenance, rights, consent, privacy, conflicts of interest, reproducibility, research scope and the wording of financial illustrations. No experiment, financial operation or outreach is authorized here.
- [ ] Check public files and PR descriptions for private links, personal information beyond approved attribution, confidential metrics and unsupported commitments. Verify that no private session reference remains in the description of #3. Confirm repository safeguards separately. No settings changes are part of this documentation work.
- [ ] Verify that the final candidate contains the intended texts in both languages. The translations in #3 and #5 currently live on separate branches. Review any helper scripts separately from this documentation package. Recheck links, scenario ranges, dates, tables and content after any change. Replace pinned reading links with local paths if those files become part of the same revision.
- [ ] Record the candidate commit, release contents, outstanding exclusions and explicit maintainer decision. Leave all pull requests open pending that decision.
