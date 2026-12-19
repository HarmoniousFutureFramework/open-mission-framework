# Translation notes — English edition of the Open Mission Framework v1.0, Appendix A and Appendix B

**Status:** draft translation by Claude Code (AI). Content independently reviewed by ChatGPT (AI) in PR #3 (see §5d); not formally approved, not a release. The Russian originals remain authoritative. This file records the translator's notes and subsequent editorial updates. See §5e for changes made after that review.

**Source commit:** translated from `312a07da0506b75f9ed1ecfcd6948047396be129` on `docs/framework-foundation`. The branch was later updated from the base up to `56aef77`, whose only change to the translated Russian sources is the FMC-0598 correction (see §5). This PR does not modify any Russian file.

## 1. File map

| Russian source | English file | Notes |
| --- | --- | --- |
| `docs/ru/open-mission-framework-v1.0.txt`, sections 0–50 | [`open-mission-framework-v1.0.md`](open-mission-framework-v1.0.md) | Plain-text layout converted to Markdown headings, lists and bold labels |
| `docs/ru/open-mission-framework-v1.0.txt`, Appendix A (from the line `APPENDIX A`) | [`appendix-a-future-memory-seed-atlas.md`](appendix-a-future-memory-seed-atlas.md) | Split into its own file; same order and numbering |
| `docs/ru/appendix-b-scenario-library.md`, sections 0–2, 4, 5, closing | [`appendix-b/README.md`](appendix-b/README.md) | Index, batch table, sphere table, manifest pointer |
| `docs/ru/appendix-b-scenario-library.md`, section 3, Index 01–10 | [`appendix-b/batch-01-spheres-01-10.md`](appendix-b/batch-01-spheres-01-10.md) | FMC-0001 … FMC-0150 |
| same, Index 11–20 | [`appendix-b/batch-02-spheres-11-20.md`](appendix-b/batch-02-spheres-11-20.md) | FMC-0151 … FMC-0300 |
| same, Index 21–30 | [`appendix-b/batch-03-spheres-21-30.md`](appendix-b/batch-03-spheres-21-30.md) | FMC-0301 … FMC-0450 |
| same, Index 31–40 | [`appendix-b/batch-04-spheres-31-40.md`](appendix-b/batch-04-spheres-31-40.md) | FMC-0451 … FMC-0600 |
| (generated) | [`appendix-b/manifest.csv`](appendix-b/manifest.csv), [historical review helper](https://github.com/HarmoniousFutureFramework/open-mission-framework/blob/8f895608f2ab87a70ae4d58b68fab9752a25c8c1/docs/en/appendix-b/verify_coverage.py) (excluded from proposed release) | Machine-checkable coverage |

## 2. Source vs destination counts

Historical coverage check: `python3 docs/en/appendix-b/verify_coverage.py` in the earlier review revision (structural checks only; it cannot judge meaning). The script is not part of the proposed documentation release.

| Item | Russian source | English | Check |
| --- | --- | --- | --- |
| Main framework numbered sections | 0–50 (51) | 0–50 (51) | automatic |
| Spheres listed in main section 6 | 40 | 40 | automatic |
| Appendix A scenarios (FM-A01…FM-A40) | 40 | 40, same Source IDs and Near/Far years | automatic |
| Appendix A sections 0–7 and 10 thematic groups (I–X) | present | present | manual |
| Appendix B spheres (Index 01–40) | 40 × 15 | 40 × 15 | automatic |
| Appendix B unique FMC IDs | 600 (FMC-0001…0600) | 600, same order and sphere | automatic |
| Appendix B future events (Near + Far) | 1,200 | 1,200, years identical | automatic |
| Appendix B rows left untranslated (Cyrillic remaining) | — | 0 | automatic |
| Time horizons per scenario | Near Future + Far Future | both kept | automatic (years) |
| Truth Protocol categories (section 18) | 11 | 11 | manual |
| Anti-Capture forms (section 35) | 7 | 7 | manual |
| Prioritization dimensions (section 23) | 11 | 11 | manual |

## 3. Conventions

- English terms already used in the Russian original (Future Memory, Lived Memory, Builders, Reality Gap, Truth Protocol, Man Who, Dreamoir, etc.) are kept exactly as written. Only the Russian text around them was translated.
- Appendix B table headers read "English translation" where the Russian source reads "original wording" (changed after ChatGPT review 2/2).
- Appendix B events keep the source's first-person "We …" voice and past tense ("future memories").
- Formatting only: the `.txt` source's plain lines and `________________` separators became Markdown headings, lists and `---`. No section was merged, dropped or summarized.
- Each English file starts with a header naming its source file, source commit and translator.

## 4. Terminology choices a reviewer should check

| Russian | English used | Alternatives / reason |
| --- | --- | --- |
| субъектность | agency | "subjecthood" is closer to the philosophical term but unusual in English; used in sections 2, 8, 27 and FM-A22 |
| Человек сохраняет субъектность | The human retains agency | — |
| государственная инфраструктура (sec. 26) | public (state) infrastructure | "government infrastructure" |
| телесная реальность (sec. 27) | bodily (physical) reality | — |
| благоговение | awe | "reverence" |
| созерцание / созерцательный | contemplation / contemplative | — |
| взаимопомощь | mutual aid | — |
| восстановление справедливости | restoring fairness | "restorative justice" is a narrower legal term, used only where the source says восстановительное правосудие (FMC-0457) |
| носители языков жестов (FMC-0100) | users of sign languages | "native signers" |
| пластическое искусство (FMC-0564) | the plastic arts | Rendered as "new forms of the plastic arts" after ChatGPT review. Alternative reading: movement-based art (Russian "пластика" often means expressive movement) |
| образование нового поколения (sec. 8) | new-generation education | Russian allows both "education of the new generation" (learners' age) and "next-generation education"; wording chosen after ChatGPT review to keep both readings |
| доступнее (FM-A24) | more widely accessible | Broader than "more affordable"; changed after ChatGPT review. Appendix B FMC-0347 is reviewed separately |
| спорить фактами (FM-A28) | debate ideas using evidence | "argue with facts" could be read as "argue against facts"; changed after ChatGPT review |
| хозяйства (FMC-0471) | small-scale operations | Could mean farms, households or small businesses; neutral wording chosen after ChatGPT review until the type is specified |
| общество (FMC-0544) | community | Literally "society"; context suggests a community or neighborhood |

## 5. Ambiguities, source inconsistencies and editorial decisions

1. **Pronoun for Man Who — resolved (maintainer decision, 2026-12-15).** Man Who as a universal cultural archetype is referred to as "the person" / "they"; "he" is used only for a specific male character of the fictional universe. Applied: section 13 already used "they"; section 39 changed from "He meets … The story is not about him" to "The person who remembers the future meets … And that person shows … The story is not about that one person" (wording refined after ChatGPT review so that "they" cannot be read as the list of Dreamers … Builders). No specific male character appears in these documents.
2. **FMC-0598 — editorial correction (maintainer decision, 2026-12-15).** The original source had Near 2044 / Far 2062 but the Far text said "a century later" (через столетие). Years are kept; the Far text now reads "18 years later". The Russian edition on `docs/framework-foundation` carries the same correction ("Спустя 18 лет", commit `20af846`), so EN and RU agree again. This is the only deliberate change to source wording.
3. **FMC-0153:** "вернуть ручей в бывшее бетонное русло". Rendered "return a stream to a channel once lined with concrete". The source does not say how the channel was restored, and the translation does not imply a specific method.
4. **FM-A02:** "безопасным пространством для детей и людей" (literally "for children and people"). After ChatGPT review rendered as "a safe space for everyone, including children", which keeps the scope without narrowing it to pedestrians.
5. **Sphere titles differ between documents in the source.** Appendix B headings use shorter or different titles from main section 6 (e.g., Index 01 "Celestia and air expeditions" vs sphere 1 "Air expeditions and new ways of travel"; Index 07 "…and ancestors" vs "…and connection with ancestors"; Index 40 "Divine: awe, meaning and the inner journey" vs "Awe, meaning, presence and the inner journey"). Kept as in each source.
6. **Appendix A universalizes some Appendix B wording**, as its own section 0 says. Differences visible after translation, all present in the source: FMC-0001 (Celestia → "a new air expedition vessel"; lunar city → "a settlement beyond Earth"), FMC-0054 ("far side of the Moon" → "beyond terrestrial radio interference"), FMC-0211 ("controlled fusion" → "a new clean energy technology", with an added Open Principle), FMC-0420 (female researcher → "a researcher"), FMC-0541 (girl → "a child"), FMC-0505/0511/0556/0586 (Celestia or the Moon → "another world"/"a different sky"). Not harmonized.
7. **Generic masculine pronouns** in some Appendix B rows (FMC-0063 keeper, FMC-0360 patient, FMC-0389 artist, FMC-0519 friend) follow the Russian grammatical gender and were kept as "he/his/him". FMC-0465 refers to "человек" (person) and was rendered "their".
8. **FMC-0020.** The author confirmed that the companions are personal AI assistants for navigation. See §5e.
9. **FMC-0499 and FMC-0539.** The author confirmed the exact intervals in §5e.
10. **Appendix B section numbering** in the source mixes heading levels (`## 0–3`, `# 4–5`); kept as in source.

## 5a. Maintainer decisions applied (2026-12-15)

| Topic | Decision | Applied in |
| --- | --- | --- |
| Man Who pronoun | Archetype: the person / they; specific male character of the fictional universe: he | `open-mission-framework-v1.0.md` §39 |
| Celestia | Brand; brand identity and visual assets reserved separately; term kept unchanged | §7 below |
| Dreamoir | Not a brand: the name of a book-artifact where people record dreams to be realized; name, concept and methodology stay open; term kept unchanged | §7 below |
| FMC-0598 | Keep years 2044 → 2062; "a century later" → "18 years later" as an editorial correction | `appendix-b/batch-04-spheres-31-40.md` |

## 5b. Fixes after ChatGPT review 1/2 (Framework and Appendix A, reviewed head `d50241c`)

- Restored the last line of Appendix A, missing from the first draft: *An invitation to turn imagination into measurable reality.* The source file ends without a trailing newline, so the line was dropped when the source was read by line range. The header range is now 1180–1881. `verify_coverage.py` now checks that the closing source lines are present.
- Fixed the Appendix A path in the header of `open-mission-framework-v1.0.md`.
- §39, §8, FM-A02, FM-A24, FM-A28: wording changed as recorded in §4 and §5.

## 5c. Fixes after ChatGPT review 2/2 (Appendix B, reviewed head `f955585`)

Wording changed in FMC-0020, 0031, 0062, 0082, 0153, 0169, 0191, 0212, 0249, 0299, 0331, 0346, 0347, 0355, 0420, 0429, 0447, 0471, 0527, 0564 and 0600. Notable points: 0031 "we led" (we were the guides), 0331 and 0355 now express a greater number rather than greater severity, 0347 "accessible" to match FM-A24, 0420 drops the added "(female)" marker (the pronoun "Her" keeps the gender), 0429 makes appeal to a human explicit. Table headers now read "English translation". FMC-0598 note in the Appendix B index §0.

## 5d. Review history

Independent content review by ChatGPT (AI) in PR #3, with no formal approval and no release decision:

1. Review 1/2: Framework and Appendix A, head `d50241c`. Fixes in §5b.
2. Review 2/2: Appendix B, all 600 pairs, head `f955585`. Fixes in §5c.
3. Re-check of all changed fragments at head `8643ed5`: fixes confirmed; codes, order and both dates match for all 600 pairs; FMC-0598 consistent with the Russian source.

## 5e. Author decisions of 16 December 2026

ChatGPT applied three changes to the Far events after the review of `1f4620c`. The Russian public edition in PR #2 records the same decisions. The original files in Drive remain unchanged.

| ID | Change | Years preserved |
| --- | --- | --- |
| FMC-0020 | Clarified that the personal navigation companions are AI companions. | 2029 → 2074 |
| FMC-0499 | Replaced “Decades later” with “Eighteen years later”. | 2044 → 2062 |
| FMC-0539 | Replaced “Decades later” with “Eighteen years later”. | 2041 → 2059 |

The earlier review covers the preceding text. ChatGPT self-checked its amendments for year intervals and coverage. Claude Code subsequently cross-read FMC-0020, FMC-0499, FMC-0539 and FMC-0598 at `a6253d9c07cdb12873c0110faef7bab236416fb0` ([PR #9 review](https://github.com/HarmoniousFutureFramework/open-mission-framework/pull/9#pullrequestreview-6423092857)); no change of meaning was reported. Maintainer acceptance remains pending. See the [release checklist](../../RELEASE_READINESS.md).

## 6. Hypotheses and caveats explicitly retained

All hedges and "not a forecast" caveats were kept word for word in meaning, including: main sections 5 (BEYOND REALITY), 7, 8 ("not an eternal constitution"), 12, 18 (Truth Protocol, "A Future Memory must never be disguised as a prediction"), 20, 23 ("A single aggregated magic score is undesirable"), 30 (rejected ideas count as success), 32, 34, 46; Appendix A sections 0, 1 ("Dates are narrative anchors"), 3, 7 and FM-A15 Open Principle; Appendix B sections 0–2 and 4. Scenario-level hedges kept: FMC-0136 / FM-A10 ("without claiming full translation"), FMC-0371 ("without claims to have solved all mysteries"), FMC-0149, FMC-0292, FMC-0298, FMC-0300, FMC-0409, FMC-0459.

## 7. Privacy, links and claims scan

Scanned both Russian sources and all English files for URLs, e-mail addresses, phone numbers, personal names and organization names.

- **Links:** none found in the sources or translations.
- **Public credit.** After the original scan, ChatGPT added the authorized English name Serhii Cheromush for the Framework concept. Translation and review credits remain separate.
- **Proper names / possible marks:** `Celestia` (Appendix B section 0, the Index 01 heading and 6 rows: FMC-0001, 0009, 0014, 0362, 0505, 0556), `Man Who` (main sections 13, 14, 39), `Dreamoir` / `Collective Dreamoir` (sections 15, 44). Resolved by maintainer clarification of 2026-12-15 (recorded in `LICENSING.md` on `docs/framework-foundation`): **Celestia** is a brand, so its brand identity, logos and proprietary assets are not automatically licensed, while conceptual descriptions in rights-cleared text may be open; **Dreamoir** is not a brand in this Framework but the name of a book-artifact in which people record dreams to be realized; its name, concept and methodology stay open, with no special licensing exclusion (individual entries and third-party rights stay protected); **Man Who** keeps the existing distinction between open framework descriptions and rights in the character and its creative assets. Per the maintainer, all three terms are kept unchanged in the translation. The translation does not add any licence statement.
- **Unapproved claims:** none added. The translation introduces no claims of partnerships, endorsements, results or dates beyond the source. Scenario statements remain framed as Future Memories, not forecasts.
- **Permissions:** no repository settings, workflows, permissions or other documents were touched.

## 8. Not done in this change (by scope)

- No change to `docs/en/README.md`, `docs/ru/*`, root README/CHANGELOG/AGENTS/CLAUDE, or `main`.
- No licence file or licence headers added; licensing is governed by `LICENSING.md` on the base branch.
- No self-review presented as independent review.
