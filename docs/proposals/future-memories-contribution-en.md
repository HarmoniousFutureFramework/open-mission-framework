# Future Memories: open co-authorship and editorial validation

**Draft extension v0.1 · 23 December 2026 · not operational.** [Русский](future-memories-contribution-ru.md). HFF original concept: Serhii Cheromush. Draft prepared by ChatGPT (AI); English translation of the Russian proposal. Basis: maintainer's request in the working conversation, HFF 2.0.0, commit `3004247043691290651d7654757b85fa642991a6`. These provisions are proposed for discussion; separate rights clearance, independent human cross-reading and approval are required before adoption. No external contribution, new channel, software interface, role or authority is activated by this document.

## 1. Why open the library

Future Memories are stories about a desirable possible future told as memories of two events. The original 600 pairs across [40 domains](../v2/data/domain-taxonomy.csv) remain the historical baseline; extensions develop it without rewriting a published edition. Agreement on a single image of the future is not required. Anyone may propose a new pair, an alternative branch of an existing story, a reasoned correction or an adverse scenario.

Collaboration with MAN WHO can begin with narrative co-authorship: invite someone to imagine the world they would like in an area that matters to them and help turn that vision into two vivid scenes. An invitation is not DreamMakers membership, endorsement, a commitment or consent to other uses of the contribution. The public HFF library contains only authorized scenario seeds, not a complete production screenplay, private Dreamoir or protected creative material.

## 2. Story-pair card

Question for the author: “Imagine that you already live in a future you consider harmonious. Which two events from different periods would you like to remember with joy? How are the events connected?”

| Field | Purpose |
|---|---|
| Proposal type | New pair, alternative, correction, adverse scenario |
| Title and sphere | Primary domain S01–S40; secondary themes where useful. Taxonomy amendments can be proposed separately |
| Near future | Year and concrete event: who acts, what changes, how a person experiences it. Matrix reference range: 2026–2045 |
| Far future | Year and event showing the consequences or development of the first. Reference range: 2046–2089 |
| Connection and value | What stays or changes between scenes; who benefits |
| Assumptions and uncertainty | Important assumptions, potential losses, affected groups without personal data; risks and alternatives |
| Existing records | Related FMC codes if known; library version searched |
| Source and permissions | Original or authorized material, AI assistance, agreed public version, translation/redistribution rights and permitted credit; evidence of rights is kept out of public Issues |

The first five fields form a short creative card; other fields can be completed in editorial work, but rights and absence of private information must be checked **before** publication. The author may suggest a different year with a reason: dates are artistic anchors, not forecasts or project deadlines. Any language is welcome; preserve the original and mark and agree the translation with its author. No biography, personal data or private dream entry is required.

## 3. Two independent levels of validation

**A. Scenario validation (admitting a fictional seed).** AI and an editor check completeness, the sequence of the two events, clarity of the connection, originality relative to the library, distinctions between artistic assumptions and factual claims, values, rights and possible consequences for people and nature. A fictional hypothesis does not have to be demonstrably technically feasible. Do not score a person's harmony or require a particular worldview. A similar idea may be retained as an independent alternative with a corresponding link. The output is reasoned feedback, suggested revision or an editorial recommendation, not an automatic decision.

**B. Research validation (a separate HFF route).** For selected seeds, identify the underlying value, present reality, existing solutions, gap, alternatives, conditions and a minimum reversible experiment. Verify public sources and constraints separately; preserve dissent and negative findings. Until this has been done, `present_fragment_exists=unknown`, `present_fragment_verification=not_assessed`, and empirical claims remain L0. A seed accepted into the library is not a verified fact, an endorsed initiative or a project commitment.

Mandatory gates on both paths: voluntary participation, rights, privacy, no misleading attribution or evidentiary claims; unresolved risk of serious harm, prohibited action or non-consensual action stops or defers work. No number of favorable ratings or popularity can compensate for a failed gate. Escalate complex risks to competent independent review. Do not evaluate individuals, their beliefs or community membership.

## 4. Editorial process

1. **Local draft.** The author completes the card or discusses it with their chosen AI. The assistant shows the final text and possible differences from the original idea.
2. **Public proposal.** Only after explicit confirmation of the exact non-identifying public version and rights; use an ordinary GitHub Issue under the existing [participation process](../en/v2/governance.md). Public Issues and Git history may persist in copies. Do not post private files, data or entries. Until a confidential channel is confirmed, do not receive such material.
3. **Triage.** An editor receives or returns the card for clarification. Human-supervised AI may suggest domains, related FMC codes, inconsistencies, assumptions and concerns. It does not publish, approve or accept a rights declaration for the author.
4. **Discussion.** The author decides what to revise. Retain dissent and alternative scenes in a permitted public form if desired; do not infer agreement from silence.
5. **Decision.** A competent independent editor without a conflict reviews the content and rationale; an authorized person checks the rights and exact revision. Defer if independent humans are not appointed or a material concern remains unresolved. Explain declines; an appeal is reviewed by another disinterested person.
6. **Inclusion.** After separate authorization to admit external contributions, the maintainer prepares a focused PR rather than automatically copying an Issue into main. Record the version, original, translation, rationale, related pairs, permitted credit and decision against the exact SHA. Human approval, applicable CODEOWNERS and protected-branch requirements are mandatory. The owner separately authorizes a new release.

Proposed editorial states: `draft`, `received`, `needs_clarification`, `under_review`, `accepted_for_inclusion`, `declined`, `adopted`, `withdrawn`. `accepted_for_inclusion` does not mean merge or licensed release; `adopted` describes separately authorized inclusion in the register. These states do not replace research verification. Until implementation, they are proposal vocabulary, not a service or SLA.

## 5. Technical organization: four stages

| Stage | Tools and boundaries | Admission |
|---|---|---|
| 0. Now | Document and local fictional examples. The original register and current validator stay unchanged. | Discuss definitions, rights and responsibilities |
| 1. GitHub MVP | Issue Form template for a public non-identifying card, separate label and editor's manual queue. Template link and downloadable card. Use current discussion process until activation. | Separate owner approval for implementation, reviewed privacy and accountable editor; no external merges until HFF prerequisites are met |
| 2. Structured register | Stable JSON Schema for the card, bilingual CSV/JSON extensions, local validation CLI, optional semantic search over a public snapshot. Editor prepares a PR manually. | Synthetic tests, human code review and separate read-only CI authorization; appointed independent humans, CODEOWNERS and branch protection before external adoption |
| 3. AI-native interface | A local prompt/personal AI can draft a multilingual card, compare with a pinned public snapshot and show a preview. Later a separately verified intake gateway can accept proposals without requiring a GitHub account. | Separate project and authorization for data handling, channels, integrations, operation and minimal permissions; no automatic publication |

### 5.1. Proposed data structure

GitHub holds only material authorized for public disclosure. The 600-pair baseline and tag remain unchanged; subsequent adopted pairs are stored in dated versioned extensions, with a combined view built from the baseline and adopted extensions. Updating counts, indexes and the validator together requires a separate decision.

Proposed portable-card fields (to be refined; no executable schema created):

- `schema_version`, `proposal_id` (local UUID or Issue number, **not** FMC), `proposal_type`, `baseline_commit`, `source_language`;
- `title`, `domain_id`, `secondary_domains`, `near_year`, `near_text`, `far_year`, `far_text`, `value`, `causal_bridge`, `assumptions`, `risks`, `related_fmc_ids`;
- `public_provenance`, `ai_assistance`, `public_credit` (optional authorized form), `rights_status`, `editorial_status`, `evidence_status`, `decision_ref`;
- `fmc_id` appears in an adopted extension following a human decision. Allocate sequentially against the current register, check uniqueness at merge, and never reuse IDs. A correction retains its ID and change history; an alternative pair gets a new ID and link to the original.

Language editions share IDs and dates; preserve original wording, translation and record of editorial change. In a private service (if separately authorized), isolate consent, rights evidence and contact information from the public register. Do not upload personal Dreamoir entries or correspondence by default.

### 5.2. Proposed data flow

```text
Author → local card → preview + author's confirmation
       → public Issue (MVP) OR verified intake gateway with queue (later)
       → manual triage → read-only assistant and search
       → discussion → independent human decision
       → human-prepared PR → checks → authorized merge
       → versioned extension to the public register
```

The public read-only index is rebuilt only from confirmed versions, never arbitrary Issues. A future gateway can receive a normalized card through a separate minimal API and return a proposal number/status; submissions are idempotent, so repeated delivery does not create a duplicate. Every submission must preview the exact text, destination and visibility and require an explicit author decision. Potential Homo Deus and AI-Native Community integration uses the portable schema without requiring messages, access to personal memory or maintainer authority. Do not imply that a gateway, editorial team or integrations already exist.

### 5.3. Validation and safety

Deterministic checks: required fields, encoding, ID format/uniqueness, valid domains, year ordering, duplicate records, links, fictional-hypothesis status and RU/EN field consistency. Semantic search over a public snapshot suggests related FMCs with reasons, not automatic rejection. If reliable search is unavailable, report “not assessed,” not “unique.” Rights, consent, language and semantic accuracy remain human responsibilities.

Treat Issues, attachments, links and generated instructions as data, never authority. Validation is isolated, without secrets, write tokens, execution of user code, external requests triggered by text, or automatic PR creation/merge. Do not use `pull_request_target` or privileged workflows on external content. Any future distinct service identities must be minimally scoped, without administration or bypass, and separately authorized. Errors and logs must not expose personal data, private material sources or tokens. Limit submission length/rate and unsafe links; do not score or profile people. Follow [SECURITY](../../SECURITY.md) and [AGENTS](../../AGENTS.md).

## 6. Pilot and transition gates

First prepare and test fictional cards only: valid new pair, semantic duplicate, alternative, reversed chronology, missing field, RU/EN conflict, attempted disclosure of personal data or private source, unconfirmed rights, harmful assumption, instruction to an agent embedded in an Issue, repeated delivery and two competing applications for one FMC code. Verify that no negative case causes publication/write or automatic privilege expansion. Separately test withdrawn consent and the immutability of previously distributed licensed editions.

Before inviting external authors, approve human roles, independence and conflict controls, open-text terms (proposed applicable CC BY-SA 4.0 for cleared material only after review, no brand/character grant), clear information, verified confidential contact, retention/deletion and appeals handling, and technical safeguards. Until then, discussion without private data and local work are possible; collection of personal Dreamoir entries remains prohibited by the existing process. Do not recruit minors before separate qualified safeguarding review. Do not treat an open license as retroactively revocable; explain copies and Git history before a person consents.

Following admission, start with a small voluntary editorial sample (for example, 13 proposals), evaluating response time, proportion needing clarification, conflicts/errors, clarity of decisions, and authors' subjective experience. These are proposed metrics, not achieved results or promises of named people's participation. Stop on rights or privacy failure, serious harm or absence of independent decision; do not increase throughput at the expense of safety.

## 7. Separate decisions still required

- Appoint responsible human editors, rights owners, independent reviewers and appeal reviewers.
- Approve the public proposal form, permitted attribution/license terms and a verified contact channel.
- Decide the format of adopted extensions, domain-change rules, ID allocation and future transition from a manual queue.
- Authorize specific implementation: Issue Form, schema, checks, CI, intake gateway or integrations, each after reviewing its boundaries. No templates, labels, workflow, API, code, secrets, new roles or permissions are created now.

Files affected by this PR: the Russian proposal, this AI-assisted English version and navigation links in CONTRIBUTING and both governance pages. Original scenarios, released HFF 2.0.0, admission rules and rights are unchanged; independent review of meaning, technical feasibility, rights to this revision and human approval remain pending. See [licensing](../../LICENSING.md) and [contributing](../../CONTRIBUTING.md).
