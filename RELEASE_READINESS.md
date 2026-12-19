# First bilingual documentation release checklist

**Выпуск не утверждён.** Ни один из перечисленных проектов не запущен этим документом. Разрешение автора на его материалы зафиксировано ниже. Проверка других прав и финальное ревью продолжаются. [Русский указатель](docs/ru/README.md) · [English index](docs/en/README.md)

**Unreleased · documentation review.** Checks below refer to specific drafts. A checked box records work performed. Only the maintainer can authorize a release. The working branch is `docs/framework-foundation` in [PR #2](https://github.com/HarmoniousFutureFramework/open-mission-framework/pull/2).

## Integration and editorial comparison

- PR #3 and #5 were merged into `docs/framework-foundation` with explicit maintainer authorization. Integrated revision: `3b18aa4bf36eff107f83eb7442a1e17418a0d31c`. PR #2 into main and the release are still awaiting separate authorization.
- ChatGPT compared all 12 Activation sections and all eight Open Source sections (including the introductory purpose and subheadings) between RU and EN at the integrated revision. No missing substantive sections were found. Minor wording, provenance and navigation were corrected. This is an AI editorial self-check of ChatGPT-assisted translations, followed by the Claude Code cross-reading recorded below. Maintainer acceptance remains pending. Appendix B wording now consistently uses “Eighteen years later” in the three corrected entries; the dates are unchanged.
- Post-integration automated checks: 51 main sections and 40 Appendix A IDs in both languages; all 600 Appendix B IDs and near/far years match RU, EN and the manifest; Appendix D has 26 matching sections and 32 matching table dimensions; no unresolved relative file paths in Markdown. This does not verify every anchor or translation meaning.
- On 18 December 2026 the author approved inclusion of GEO, the fictional FMC-0021 example and JSON, editorial notes, indexes and glossary in the first documentation release, subject to the author-controlled rights and exclusions in [LICENSING.md](LICENSING.md). The approval covers neither third-party material nor helper scripts. Keep provenance and permission evidence private and omit material with unresolved third-party rights. Do not infer rights from synthetic data or AI assistance alone.

## Follow-up on `f12f2fadef44496f91ca5de9aa7c7313dd14c9f1`

- [x] The author approved the initial sole-maintainer documentation process on 18 December 2026. Cross-AI reviews remain advisory; the human maintainer must approve the exact final revision and separately authorize integration and release. No automated approval is permitted. The first release excludes acceptance of external contributions and autonomous repository writes. Enforced independent human approval and applicable code-owner review are required before wider participation; separate, limited automation identities are required before autonomous writes. This scope change does not waive those future safeguards.
- [x] Verified the active [repository ruleset](https://github.com/HarmoniousFutureFramework/open-mission-framework/rules/29563004) and protected status of both branches through GitHub API on 18 December 2026. The maintainer supplied a report confirming private vulnerability reporting, secret scanning and push protection; those administrative flags were not independently readable through the reviewing connection. Keep the administrative verification evidence private.
- [ ] Confirm the reporting route and human responder, personal MFA and necessary installed integrations, and review the final policy amendment. The maintainer-supplied report also confirms one human member with write and administrator access, a read-only default Actions token, and no approval capability for Actions. Treat that report as administrative evidence and keep detailed evidence private. Record the maintainer’s separate exact-revision decision before resolving K1. A ruleset requiring a PR and resolved discussions does not itself enforce independent approval or authorize release; under the approved initial process there is no second mandatory reviewer. CODEOWNERS in the proposed change applies to its target branch only after adoption.
- [x] Claude Code read the complete English Activation and Open Source strategies against the Russian editions at `a3cb11a2c6de628320c037b4f5a6f5b259199d5c`. This is independent of their translator. All sections, lists, figures and dates match. No change of meaning was found. The paired blind-assessment addition in Appendix C §30 has the same content in both languages. An AI reading is not maintainer acceptance. The limited governance amendment in this follow-up is a matched bilingual editorial addition and still requires review.
- [x] Recorded the additional author inclusion decision and revision-specific scope below. Third-party permissions and content not covered by that decision remain separate. Omit uncleared material and any dependent examples from the documentation release package and recheck navigation.

## Author decisions of 18 December 2026 / Решения автора от 18 декабря 2026 года

- [x] Первый выпуск документации готовится по модели одного мейнтейнера. Перекрёстное AI-ревью консультативное. Интеграция и выпуск требуют отдельного решения автора по проверенному коммиту. Приём внешних вкладов и автономная запись в репозиторий отложены до выполнения соответствующих требований безопасности.
- [x] Согласовано включение GEO Strategy, учебного примера FMC-0021 и его трёх вымышленных случаев в JSON, редакционных примечаний, указателей и глоссария в рамках CC BY-SA 4.0 для прав, которыми автор вправе распоряжаться. Действуют прежние исключения и отдельная проверка чужих материалов. Вспомогательные скрипты не получают автоматического разрешения.

## Sources and editorial changes

- [x] Compared the Russian Framework v1.0 and its embedded Appendix A with the source text. They match. The first editorial change to Appendix B was in [FMC-0598](https://github.com/HarmoniousFutureFramework/open-mission-framework/commit/20af846a1f14f03b2649aa903b9e7ea2a8355215). «Спустя 18 лет» preserves 2044 → 2062. The [change log](CHANGELOG.md) also lists the three later changes and the public concept credit.
- [x] Checked the Russian public editions used by the new translations at `56aef7723c7de598ad99ca8c004b74af993bbf89`. The source files remain unchanged. The 16 December GEO edits to both strategies are separate from this translation check.
- [x] **Appendix C v0.1.** Restored the CROI table from exported text. The Russian public edition separates the Active Mission Portfolio from Appendix D in §41. Scores are illustrative. The component scores and conversion needed to reproduce the ranking are missing.
- [x] **Appendix D v0.3.** Restored tables, replaced private references with public links or availability notes and corrected the footer from v0.2 to v0.3. Earlier editions mentioned as history retain their dates.
- [x] **Trust-Based Contribution Economy v0.1.** Generalized internal approval instructions and replaced private references. Retained the existing English translation.
- [x] **Open Source Strategy v1.0.** The 15 December public update identifies the repository and licensing policy, revises outreach and pilot wording, removes private references and adds §08. **Activation Strategy v1.0** was reconstructed by ChatGPT from discussions on 15 December. No separate authorial source has been verified.
- [x] **Manifesto.** ChatGPT transcribed the text from the later Russian poster dated 12 November 2026 and translated it. The 11-principle version is separate. Layout was adapted for Markdown. The artwork and symbols are excluded.
- [x] Evaluated the three synthetic FMC-0021 JSON cases at `a3cb11a2c6de628320c037b4f5a6f5b259199d5c`: the expected answers are unknown, yes and no respectively. Both language examples explicitly distinguish absence of steps from full accessibility. The check does not establish real-world navigation safety or a complete independent translation review.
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

- [x] ChatGPT повторно сверил FMC-0499, FMC-0539 и FMC-0598 в обеих языковых редакциях и условия взаимозачёта в D §23 на ревизии `a3cb11a2c6de628320c037b4f5a6f5b259199d5c`. Во всех трёх парах годы совпадают и прошло 18 лет. Русский и английский тексты D требуют согласия сторон, сверки и исполнения. Это проверка конкретных правок, а не заключение о реализуемости экономики или полное независимое ревью.
- [x] Согласованы предлагаемые сроки. Дни 31–60 отведены подготовке, 61–90 допускают отдельно одобренный пилот. В D §23 статус записи сам по себе не подтверждает взаимозачёт. Согласие, сверка и исполнение обязательны.
- [ ] Названия проектов, концепции и возможные эксперименты разрешены. Проверить, что примеры не содержат закрытой информации и не приписывают компаниям обязательств.

## Rights by work

- [x] **Права автора.** Сергей Черёмуш подтвердил права на собственные материалы и разрешил их публикацию и перевод под CC BY-SA 4.0 с оговорёнными исключениями. Решение не охватывает автоматически иные вклады и не разрешает слияние или выпуск.

**Author scope** below records Serhii Cheromush’s permission to publish and translate his own material under [CC BY-SA 4.0](LICENSING.md). The same decision applies across languages to the extent of his rights. It does not certify every element of a file. **Separate check** signals an additional source, contributor, data or adaptation review. Keep supporting evidence private. Apache 2.0 remains the policy for future cleared original software.

| Work | Clearance | What to verify or exclude |
| --- | --- | --- |
| Framework v1.0 | Author scope | Check independently contributed portions and translation credit. The universal Man Who archetype may be described in cleared text. Character rights and creative assets remain separate. |
| Appendix A | Author scope | Each scenario and any borrowed material. No grant over artwork or likenesses. |
| Appendix B | Author scope | Scenario provenance. Exclude Celestia branding, logos and proprietary assets. Preserve the privacy of individual Dreamoir entries. |
| Appendix C v0.1 | Author scope | Table source, project descriptions, third-party names and attribution. |
| Appendix D v0.3 | Author scope | Examples, references, external materials and named projects. Check that no endorsement is implied. |
| Contribution playbook v0.1 | Author scope | Examples and third-party terms. No company participation is implied. |
| Activation Strategy v1.0 | Author scope | Check other contributors’ rights, attribution and any story examples in the accepted working draft. |
| Open Source Strategy v1.0 | Author scope | Public amendments and references to external communities, events and marks. |
| GEO proposal and FMC-0021 teaching example v0.1, including fictional JSON | Author scope · decision 18 Dec 2026 | AI-assisted proposal, test texts and synthetic cases at `a3cb11a2c6de628320c037b4f5a6f5b259199d5c`. Concept credit: Serhii Cheromush. No real route data, personal records or external dataset grant. Keep change and source notices. |
| Manifesto | Author scope | Selected poster text and its translation separately from the artwork. |
| Editorial notes, indexes and glossary | Author scope · decision 18 Dec 2026 | AI-assisted editorial materials at `a3cb11a2c6de628320c037b4f5a6f5b259199d5c` and the changes documented in this proposal. Preserve translator/editor credit and restrictions. Do not grant rights in independent contributions or official license texts. |
| Verification scripts and other software | Separate check; outside official documentation grant | The two helper scripts stay review tools pending separate code clearance. Do not include them in a curated documentation release package. A GitHub source snapshot contains tracked files, so do not represent that snapshot as the cleared documentation package. |

- [ ] For each work record the exact version, rights holder, approved attribution, evidence of permission, applicable license and exclusions, or omit the work. Keep private evidence outside the public repository. Check third-party terms and ShareAlike compatibility before reuse.
- [ ] Keep trademarks, names, logos and the Man Who character outside automatic licensing. For the archetype use *the person / they* and for a specific male character use *he*. Dreamoir is an open book concept for recording dreams and working toward their realization. It has no brand exclusion. Personal entries and third-party content remain protected.

## Current review targets

- [Russian Markdown with Appendix A](docs/ru/open-mission-framework-v1.0.md) and [unchanged source](docs/ru/open-mission-framework-v1.0.txt).
- [English B at de3ef22](https://github.com/HarmoniousFutureFramework/open-mission-framework/blob/de3ef22d7a30269846d96c9d7a40e0bfaa28effc/docs/en/appendix-b/README.md) and [English D at e491689](https://github.com/HarmoniousFutureFramework/open-mission-framework/blob/e49168939d3be7c6821e39d1293260a3e7eff5fe/docs/en/appendix-d-harmonious-economy-v0.3.md). Historical review references above intentionally identify older versions.
- [ ] Before accepting external contributions, verify independently enforced human review, branch enforcement, code ownership and the private reporting route. Separate automation credentials are relevant before autonomous writes are introduced. See [security policy](SECURITY.md). No expansion of access or settings changes is authorized by this documentation proposal.

## Before requesting approval

- [x] Claude Code completed the cross-reading at `3b7cae616822c280c0fa76cbce86582befde60dd`: English Appendix C §§0–42 against Russian, both GEO drafts, both route tests and the FMC-0021 JSON. No change of meaning was found. The English §13 notes on unrecoverable component scores and on proposals in §§14–35 are now mirrored in Russian. GEO now says the cases are in this repository rather than on a branch. The 12-principle manifesto translation was read in full on 18 December and is unchanged. These readings are independent of the ChatGPT translations. They are not maintainer acceptance.
- [x] Record a disposition for the critical and high-priority findings in #4 in the [review response](REVIEW_RESPONSE.md).
- [ ] Verify the revised controls and text independently. Check trusted review boundaries, provenance, rights, consent, privacy, conflicts of interest, reproducibility, research scope and the wording of financial illustrations. No experiment, financial operation or outreach is authorized here.
- [ ] Check public files and PR descriptions for private links, personal information beyond approved attribution, confidential metrics and unsupported commitments. Verify that no private session reference remains in the description of #3. Confirm repository safeguards separately. No settings changes are part of this documentation work.
- [x] Checked the working drafts for all 600 bilingual pairs and their years, the 51-section Russian Markdown body and 40 scenarios against the TXT, 43 C sections and both worked scores, 26 D sections, 32 tables, 559 cells and 15 numbered references in each language. These structural and numerical checks do not replace a second reading.
- [ ] Verify that the final candidate contains the intended texts in both languages. The translations from #3 and #5 were integrated into the working branch at `3b18aa4bf36eff107f83eb7442a1e17418a0d31c`. Keep helper scripts outside the cleared documentation package until separately authorized. Recheck links, scenario ranges, dates, tables and content after any change. Use local reading links. Keep historical review references pinned to the exact reviewed revision.
- [ ] Record the candidate commit, release contents, outstanding exclusions and explicit maintainer decision. PRs require separate merge authorization; keep PR #2 open until the final exact-revision decision.
