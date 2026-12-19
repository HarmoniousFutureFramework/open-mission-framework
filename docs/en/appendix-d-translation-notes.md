# Translation notes — Appendix D, Harmonious Economy Framework v0.3 (English edition)

**Earlier review status:** translation by Claude Code (AI), reviewed by a second AI (ChatGPT, PR #5 reviews of 2026-12-16); translation findings addressed (§9); awaiting the maintainer's decision. Not approved, not a release. The Russian edition remains authoritative. These notes are the translator's own record, not the review itself. Model and rights findings from PR #4 are separate.

**Source:** `docs/ru/appendix-d-harmonious-economy-v0.3.md` (public edition v0.3, 29 November 2026) at commit `19fc9b8` on `docs/framework-foundation`. No Russian source file was modified.

**Conventions followed:** the same as the earlier English edition of the Framework, Appendix A and Appendix B (work in progress in PR #3, file `docs/en/translation-notes.md` on branch `docs/claude-en-framework`). Separate files are used here so that this change does not conflict with PR #3.

## Editorial changes following review #4

ChatGPT revised the English and Russian public drafts together after the translation review. The review record below describes earlier revisions. Current edits cover §§0, 9–10, 13–14 and 16–24, including table captions, payment boundaries, reserve exclusions, data safeguards, interests, oversight and consent. Section 19 now separates currency circulation from operator closure and reorders [8] and [9]. In §23 an entry marked closed cannot establish offsetting by itself. References [3] and [12] retain distinct historical source labels without claiming that either is the current version. Claude Code subsequently cross-read the later paired economic-policy amendments at `a6253d9c07cdb12873c0110faef7bab236416fb0` ([PR #9 review](https://github.com/HarmoniousFutureFramework/open-mission-framework/pull/9#pullrequestreview-6423092857)). This advisory review does not validate the proposed economy or grant release approval.

## 1. File map

| Russian source | English file | Notes |
| --- | --- | --- |
| `docs/ru/appendix-d-harmonious-economy-v0.3.md`, all of it (title block, Contents, sections 0–25, footer) | [`appendix-d-harmonious-economy-v0.3.md`](appendix-d-harmonious-economy-v0.3.md) | Same order, headings, numbering and tables; nothing merged, dropped or summarized |
| (new) | [historical review helper](https://github.com/HarmoniousFutureFramework/open-mission-framework/blob/8f895608f2ab87a70ae4d58b68fab9752a25c8c1/docs/en/tools/verify_appendix_d_coverage.py) (excluded from proposed release) | Machine check of structural completeness |
| (new) | this file | Translator's notes |

## 2. Completeness check

Historical check with `python3 docs/en/tools/verify_appendix_d_coverage.py` in the earlier review revision (structure only; it cannot judge meaning). Result: **OK**. The script is not part of the proposed documentation release.

| Item | Russian | English | Check |
| --- | --- | --- | --- |
| Numbered sections (## 0–25) | 26 | 26, same numbers | automatic |
| Subsections (9.1–9.3, 10.1–10.4, 11.1–11.3) | 10 | 10 | automatic |
| Non-empty text blocks (paragraphs, list items, table rows), per section | 549 | 549 | automatic |
| Tables | 32 | 32, identical rows × columns in every table | automatic |
| Bullet and numbered list items, per section | match | match | automatic |
| Numbers (amounts, percentages, days, years, weights), multiset per section | 265 | 265 | automatic |
| URLs | 9 | 9, identical | automatic |
| Reference markers [1]–[15] | match | match | automatic |
| Cyrillic left in English text | — | 0 | automatic |
| Arithmetic of worked examples (9.2, 10.2, 10.4, 11.3, 17, 18, 14) | consistent | unchanged | manual |
| CROI weights in section 22 (25+20+15+10+10+10+10 = 100%) | consistent | unchanged | manual |

## 3. Conventions

- **English terms already in the Russian source are kept exactly** (HEF, Invisible Economy by Design, Trust by Default, Value First, Voluntary Pledge, Gratitude Economy, Pay It Forward, Verification by Necessity, Gift / Exchange / Commitment / Co-Creation, Money / Commitments / Contributions, Pledge Engine, Progressive Trust and its four levels, OEP, UCN, OCP, PledgeIntent, AgreementRef, FundingEvent, Builder of Builders, Decision Gate, honor rate, etc.). Only the Russian text around them was translated.
- **Title block and footer:** the decorative English title lines of the source are kept line by line; only "Приложение к Open Mission Framework v1.0" was translated ("Appendix to the Open Mission Framework v1.0").
- **Numbers:** Russian digit grouping "$100 000" was rendered "$100,000"; values are unchanged. Minus signs (−100) are kept.
- **Links:** source links to Russian files are pointed at `../ru/…` because English editions of the Framework and Appendices B/C are not on the base branch yet (Appendix B EN is in PR #3; Appendix C EN is ChatGPT's work package). Reference [13] links to the existing English Trust-Based Contribution Economy and its Russian edition. Once those English editions merge, refs [1] and [2] can be repointed; this was deliberately not done now.
- **Header:** the English file starts with a translator header and a translated copy of the Russian edition's editorial note (blockquote).
- **Pronouns:** gender-neutral "they / their" for generic "человек", "участник", "архитектор" etc. (the Russian grammatical masculine is generic here), consistent with the neutral convention the maintainer set for Man Who on 2026-12-15. Man Who does not appear in Appendix D; "MAN WHO / Future Memories" appears only as a test-environment name and is kept as written.
- **Celestia / Dreamoir:** neither term appears in Appendix D. No licence statement was added.

## 4. Terminology choices a reviewer should check

| Russian | English used | Alternatives / reason |
| --- | --- | --- |
| самостоятельная экономика | autonomous economy | Matches the source's own English subtitle "Autonomous and Interoperable Economies"; "self-reliant" / "independent" possible |
| совместимые (экономики) | interoperable | Same subtitle |
| субъектность | agency | As in the Framework translation (PR #3) |
| эмиссия / выпуск | issuance (issue) | "emission" is a calque |
| сеньораж | seigniorage | Standard term |
| взаимный кредит | mutual credit | Standard term |
| взаимозачёт | offsetting | "netting", "set-off" |
| погашение | redemption (of units); settlement (of claims) | Chosen by context |
| обеспечение / обеспеченный | backing / backed; funded (for payouts) | "Все выплаты обеспечены" → "All payouts are funded" |
| начисление | accrual | — |
| вклад | contribution | — |
| дар / безвозмездная помощь | gift / unpaid help | "gratuitous" avoided as unusual |
| благодарность | gratitude | — |
| обещание / намерение | pledge or promise / intention | "добровольное обещание" → "voluntary pledge" to match Voluntary Pledge |
| карточка соглашения | agreement card | — |
| экономическая конституция | economic constitution | — |
| единица оценки | unit of account | — |
| дополнительный кредит / дополнительные единицы обмена | complementary credit / complementary units of exchange | Standard term for WIR-type systems |
| критерии нативности | Native by Design criteria | Revised after review: ties the criteria to the principle Native by Design (§1); earlier draft had the literal "nativeness criteria" |
| исполнимые обязательства / исполнимость (§§4, 8) | commitments they can actually fulfil / the ability to fulfil the obligation | Revised after review: "enforceable" implied coercive collection. "Enforceable debts" is kept only in §14, where the source says взыскуемые долги |
| повторный залог (§3) | using the same asset as collateral again | Revised after review, to keep it distinct from Voluntary Pledge |
| свободная / безвозмездная благодарность (§§0, 6, 23, 25) | voluntary expressions of gratitude; freedom to decide whether and how to give thanks; gratitude given freely, without consideration | Revised after review: "free" / "unpaid gratitude" could read as "at no cost" or "non-monetary"; the point is freedom of choice |
| свободная цена (§19) | a price chosen by the buyer | Revised after review ("a free price" read as "free of charge") |
| авторизация (§16) | authorization | Revised after review (earlier draft: "authentication"); the point is the scope of authority, not identity |
| наступившие условия (§§21, 22) | conditions met / triggering conditions met | Revised after review |
| акции свободной цены | pay-what-you-want promotions | Literally "free-price promotions"; source uses "Pay What You Want" in section 19 |
| финансовая пирамида | pyramid scheme | — |
| Builders (sec. 2, 19, 24) | Builders | Framework term, kept |

## 5. Ambiguities and source observations (kept as in source, not corrected)

1. **Version labels inside a v0.3 document.** Section 0 says "Main hypothesis of v0.2"; section 4 table header "Solution in v0.2"; "Additional principles in v0.2"; section 5 "Principle of v0.2". Kept: they describe which edition introduced the item. Not an error, but readers may find "v0.2" in a v0.3 document confusing.
2. **Mutual credit table (9.2) shows cumulative balances**, not per-transaction movements: after the farmer receives the engineer's services, the row reads Architect −100, Farmer 0, Engineer +100. Translated as in source; a reviewer may want a note "(balances after each transaction)" added to both editions.
3. **Reference order in section 19:** WIR is cited as [9] and Bristol Pound as [8], appearing out of numeric order. Kept.
4. **Bristol Pound date (section 19) — resolved.** The source says "the operator closed in 2023". The currency circulated 2012–2021 (left circulation 30 September 2021), while the operating company Bristol Pay CIC was dissolved on 19 December 2023 (reviewer's check against reference [8] and the UK Companies House register). The source statement is about the operator and is correct; no change.
5. **Circles "annual 7% reduction of balances"** (demurrage): the reviewer confirmed against the Circles documentation that 1 CRC per hour is issued and existing units lose 7% a year. The net balance can still grow because of new issuance, so "reduction of balances" means demurrage on existing units, not a guaranteed fall of the balance. Kept as in source; a clarifying phrase could be added to both editions.
6. **"Три тестовые среды" (section 18)** names real projects (MAN WHO / Future Memories, Manna Coffee, DreamMakers Universes, Co:llective). The source itself states these are hypotheses, not claims about the projects' business models or consent; that hedge is kept word for word.
7. **"Personal / Organizational Constitution" principles (section 12)** are first-person statements ("I accept obligations consciously…"); kept in first person.
8. **Section 11.2 heading** "Минимальные финансовые ограничения" rendered "Minimum financial safeguards", and the column "Ограничение / сигнал" as "Safeguard / signal" (literally "limit / signal"), because the column lists measures, not only limits.
9. **Reference [3]** dates the UCN Concept Paper v0.1 as "29.11.2026" (Russian date format, kept); reference [12] mentions UCN Concept Paper v0.3. Both kept.
10. **Section 23, "закрытые обязательства двух экономик"** is ambiguous in Russian: "closed" can mean the status of the record or the fact of offsetting. Translated as "Obligations between two economies must not be treated as closed by offsetting until there has been actual consent, reconciliation and fulfilment." Alternative reading, if the status of the record is meant: "Marking obligations as closed does not establish that they have been offset." The Russian edition could make this explicit.
11. **Table 9.2 caption:** the reviewer recommends a caption such as "Balances after each transaction (CU)". Not added to the English text alone, to keep both editions identical; proposed for both (see item 2).

## 6. Hypotheses, caveats and limits explicitly retained

All hedges, "not a promise", "hypothesis" and "not a commitment" wording was kept in meaning, including: header note (experiments and financial illustrations are hypotheses); section 0 (HEF does not replace national currencies; no mandatory cryptocurrency); 3 (a certificate is not automatically money or an investment); 4 (trust is not a proven substitute for control); 7 (pledges are not a money balance); 8 (no tradable token if not needed); 9.2–9.3 (no promise of dollar exchange; unit of account creates no right to money); 10.2 and 10.4 ("an example, not a promise of returns"; no dividend without net income); 11.3 (no masking of reserve shortfall); 13 (no guaranteed basic income without funding); 15–16 (Co:llective as a hypothesis whose readiness needs verification; blockchain not required); 18 (scenarios are hypotheses, not claims about the named projects); 19 (Haraj figures must not be transferred; benchmarks do not prove HEF); 20 (what not to build before evidence); 21 (criteria are guidelines; 90 days is exploratory, not causal proof; no public issuance, deposits or promised returns); 22 (no high rating by default; no universal numerical value for a person); 23 (legal review required; using licensed partners does not release the organizer).

## 7. Privacy, links and claims scan

- **Links:** 9 external URL occurrences (8 unique: ECB, Circles, Grassroots Economics, two DOIs, Bristol Pound Legacy, Haraj, OLX Pakistan; Haraj and OLX appear twice), copied unchanged from the source; internal links point to files in this repository.
- **Public credit.** The original scan identified the authors of cited publications. On 16 December 2026 ChatGPT added the authorized concept credit for Serhii Cheromush and a research scope note above the translation. These additions postdate the review. The translated body remains unchanged.
- **Organizations / possible marks:** MAN WHO / Future Memories, Manna Coffee, DreamMakers Universes, Co:llective, ECB, Circles, Grassroots Economics, Sardex, WIR, Bristol Pound / Bristol Pay, Haraj, OLX Pakistan. All present in the source; nothing added.
- **Unapproved claims:** none added. No partnerships, endorsements, results, returns or dates beyond the source.
- **Permissions and settings:** no repository settings, workflows, permissions, `main` or Google Drive originals were touched.

## 8. Not done in this change (by scope)

- No change to `docs/ru/*`, `docs/en/README.md`, root README / CHANGELOG / AGENTS / CLAUDE / LICENSING, or navigation (navigation and strategy documents are ChatGPT's work package).
- No translation of Appendix C (ChatGPT's work package).
- No self-review presented as independent review. A separate critical review of Appendix D and related documents is being prepared as a separate task.

## 9. Revision after independent review (2026-12-16)

ChatGPT reviewed the translation at `130255f` against the Russian edition (PR #5 review). Applied in the English text: §3 collateral wording; §§4, 8 "enforceable" → ability to fulfil; §§0, 6, 23, 25 gratitude wording; §16 authorization; §17 non-binding pledge and overdue payment; §19 price chosen by the buyer; §21 "Native by Design criteria" and Trust Track metrics; §22 triggering conditions; §23 closed-by-offsetting wording. Recorded here, not applied: table 9.2 caption (both editions), Circles demurrage nuance, §23 ambiguity. Bristol Pound date confirmed as correct. The structural coverage check still passes.
