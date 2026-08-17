# Product Definition Coverage And Intent-Preservation Schema

Use this reference only after the main Skill selects Full Interview, Gap Audit, or Resume Interview.

## Status Vocabulary

- `Confirmed`
- `Partial`
- `Conflict`
- `Open Decision`
- `Assumption`
- `Not Applicable - reason`

## Fact Type Vocabulary

- `Owner Confirmed Fact`
- `Owner Confirmed Boundary`
- `Agent Proposal`
- `Assumption`
- `Open Decision`
- `Conditional`
- `Deferred`
- `Non-goal`
- `External Validation Needed`

## Current Truth Status Vocabulary

- `Current`
- `Superseded`

Fact Type and Current Truth Status are independent. A corrected historical claim retains its original Fact Type and changes only to `Current Truth Status=Superseded`.

## Coverage Areas

| Area | Minimum Questions To Resolve | Common False Completion |
|---|---|---|
| Intent | Why this product, desired outcome, why now? | Feature list without outcome |
| Users And Roles | User, buyer, operator, maintainer, excluded user? | “Everyone” or one generic persona |
| Context And Problem | When, where, current behavior, pain, alternatives? | Solution looking for a problem |
| Value | What changes and why is it worthwhile? | Technology or appearance presented as value |
| Journey | Entry, triggers, actions, session endings, completion, failure, recovery, exit? | Happy-path screen list |
| Surfaces And Access | Product surface, target platforms, access, distribution? | Framework used as product decision |
| Content And Capabilities | Content owner, generated artifacts, actions, states? | Unprioritized brainstorming |
| Accounts And Permissions | Identity, roles, authorization, access failure? | Unrestricted-user assumption |
| Data And Privacy | Authorship, source, local use, external send, session/history, retention, clear/reset/delete, sensitivity? | “Stored” or “cleared” without semantics |
| External And AI | Dependency purpose, transmitted context, fallback, offline/manual path, unknown evidence? | Provider promise treated as proof |
| States And Recovery | Loading, empty, error, success, disabled, permission, retry, notification/dismiss/completion? | Happy path treated as complete |
| Constraints | Platform, accessibility, localization, budget, time, assets? | Constraints deferred to implementation |
| Operations | Release, maintenance, support, feedback, ownership? | Deployment treated as responsibility end |
| Acceptance | Observable success/failure, evidence, allowed/forbidden claims? | “Works” without acceptance |
| Scope | Included, Conditional, Deferred, Non-goals, revisit triggers? | Unselected ideas discarded |
| Decisions And Unknowns | Owner decisions, proposals, assumptions, conflicts, superseded facts, external validation? | Inference silently becomes truth |

## Journey Closure Walkthrough

After atomic Claim Detail Records are current and before building the product-definition candidate, reconstruct every primary journey as an ordered derived view.

| Field | Required Meaning |
|---|---|
| Journey ID | Stable identifier for one primary end-to-end journey |
| Actor / Role | User, buyer, operator, maintainer, product, or other active role |
| Entry / Preconditions | How the journey starts and what must already be true |
| Stage / Order | Explicit sequence position; do not use an unordered screen or feature list |
| Trigger | Event or intent that starts this stage |
| User Action / Input | What the user does or provides |
| System Response / Output | What the product visibly or durably does |
| State Transition / Persistence | Before/after state, stored result, or session/history effect |
| Failure / Fallback / Recovery | Applicable failure, fallback, retry, recovery, or blocked behavior |
| Exit / Session End / Re-entry | How the journey or session ends and what happens when the user returns |
| Required Choice / Option Contract | For a required choice: allowed option set or authoritative source, default/no default, validation, back/cancel/skip, no-selection behavior, and Owner confirmation |
| Current Claim IDs | One or more Current Claim Detail Records that prove the stage; Superseded claims are forbidden |
| Status / Gap | `Confirmed`, `Not Applicable - reason`, or an explicit Gap that blocks candidate confirmation |

The walkthrough is not a second fact authority. Rebuild it only from Current Claim Detail Records and regenerate it after corrections. Claim count, atomic-field completeness, a prose summary, or a happy-path screen list cannot substitute for this reconciliation.

## Core Experience Closure

After every primary journey passes, create one row for each core product value. It is a derived semantic view built only from Current Claim Detail Records and completed Journey IDs.

| Field | Contract |
|---|---|
| CEC ID | Stable identifier for one core experience/value closure |
| Core Pain / Value | The original human pain, desired change, or value claim |
| Actor / Context / Trigger | Who needs it, in what situation, and what starts the experience |
| User Action Sequence | Ordered actions the person actually performs |
| Visible Response Sequence | Ordered responses the person can perceive and use |
| Why Value Is Realized | Why the response changes the original situation rather than merely exposing a feature |
| Human Control | Choices, edit/undo/retry/exit, override, consent, or confirmation retained by the person |
| Success / Failure / Return | Success, failure/fallback, exit, and return/re-entry behavior |
| Allowed Simplification | What may be reduced without destroying the value |
| Nearest Substitute | The closest lower-cost or simpler alternative |
| Forbidden Substitute | The feature/output/demo that must not later be accepted as equivalent to this value |
| Journey IDs | Completed journey rows that carry the experience |
| Current Claim IDs | Current claims proving every field; Superseded claims are forbidden |
| Status / Gap | Confirmed, or the exact unsupported/conflicting/Owner-dependent gap |

Do not infer a new value theory from technical feasibility or a visually plausible flow. If a value rationale, control boundary, allowed simplification, or Forbidden Substitute cannot be derived from Current claims, stop and use the normal question gates. A screen, button, generated artifact, technical capability, happy path, or prose explanation is not Core Experience Closure evidence by itself.

## Material Intent Contract

Create one row per independently testable or decision-relevant claim.

| Field | Required Meaning |
|---|---|
| Claim ID | Stable identifier retained through correction and downstream inheritance |
| Source Pointer | Message, document heading, decision ID, or other traceable source |
| Fact Type | One vocabulary value; never silently promoted |
| Current Truth Status | `Current` or `Superseded`; only Current claims may drive the candidate or downstream artifacts |
| Actor | User, product, operator, external service, or other actor |
| Trigger / Context | When and why behavior applies |
| Preconditions | Permissions, configuration, state, or prior events |
| Input / Data | Information used and its authorship/source |
| Required Behavior | Observable product responsibility |
| Output / Artifact | User-visible or durable result, including generated summaries/reports |
| State Transition | Before/after state and meaning of dismissal/completion |
| Persistence / Deletion | Session/history, retention, clear/reset/delete semantics |
| Failure / Fallback | Missing data, permission, network, credential, dependency, recovery |
| External / AI Boundary | What stays local, what may be sent, and AI vs deterministic responsibility |
| Acceptance Signal | Evidence that the claim is satisfied |
| Supersedes | Prior Claim IDs replaced or narrowed by this claim |
| Durable Writeback | Current authoritative document/section |
| Downstream Target | PRD, prototype/visual, SDD/spec, task, test/QA, decision/stable boundary |

## Required Claim Record Shape

Maintain two non-competing views:

1. `Claim Index`: Claim ID, Fact Type, Current Truth Status, Source Pointer, Supersedes, Durable Writeback, and Downstream Targets.
2. `Claim Detail Record`: all Material Intent Contract fields for one atomic claim.

The Claim Detail Record is authoritative for claim meaning. The index is navigation/status only. Coverage and product-definition candidate sections are derived views and must cite Current Claim IDs. Do not keep another independent facts table.

Before every round output, compare the exact ID sets. `Claim Index IDs == Claim
Detail Record IDs` and each ID must occur exactly once in each set. Reconcile
Current, Superseded, Fact Type, and total counts across all views. A missing,
duplicate, or partial record blocks `unmapped=0` and blocks the next question.
List the exact IDs behind every type/status subtotal. Do not use a compact ID
range when that range crosses Fact Types or Current Truth Status values.

For resumed state, an index row is not a substitute for a complete detail
record. Rebuild only source-supported fields, label the rest `Gap`, and surface
`Resume Source Integrity Gap` until the record set is complete.

## Clause Decomposition Rule

Split conjunctions, contrasts, conditions, exceptions, corrections, examples that establish behavior, and “not X but Y” statements. A dense answer with 15 material clauses requires at least 15 mapped claims unless multiple clauses are demonstrably the same atomic requirement. Record the merge reason when combining them.

## Semantic Separation Scan

Check authored/generated, local/external, session/history, partial clear/full reset, notification dismissal/work completion, configuration/history, user/product trigger, local fallback/AI enhancement, scope classes, lifecycle-stage boundaries, and visible confirmation/implicit inference.

## Question Admission Checklist

Before asking, record yes for all:

1. searched authoritative sources and prior replies;
2. not already answered or superseded;
3. cannot be safely synthesized;
4. materially changes behavior, scope, data, risk, responsibility, or acceptance;
5. requires Owner decision rather than agent synthesis;
6. the agent presented its current synthesis/recommendation/ambiguity first.

Otherwise block the question and record the reason.

After admission, ask one coherent group per round, normally one to three
decision prompts. Queue other admitted questions. Do not use nested sub-groups
to bypass this limit.

An explicit `not decided yet` statement creates an `Open Decision`; it does not
resolve the decision or make the topic a repeated question. Keep it eligible
for questioning unless the Owner explicitly defers or declines it. In a
correction-focused first turn, prefer the named correction gaps over a newly
inferred ambiguity.

## Unsupported-Inference Scan

Every concrete behavior, sequence, default, input field, state transition, data
location, access mechanism, or implementation consequence in any derived view
must cite Current Claim evidence. If it cannot, label it `Gap`, `Assumption`, or
`Agent Proposal`, or remove it. A likely default is still not an Owner fact.

Audit each populated atomic field and question premise separately. Do not use
logical implication, domain convention, or an `implied` label as source
evidence for an actor action, trigger, state name, artifact, technical object,
acceptance signal, journey stage, or option. Use `Gap` for an unstated
intermediate step. Label suggested options as Agent Proposals. A clean scan
claim is forbidden while any unsupported populated field remains.

## Current Truth And Supersession Audit

When a correction appears, link old to new Claim IDs, retain the old claim's Fact Type, set its Current Truth Status to Superseded, and scan coverage, summaries, candidate, open questions, and downstream mapping. Only a claim with Current Truth Status=Current may drive downstream artifacts.

## Round Reconciliation

Record source pointer; material-statement count; mapped Claim IDs/count; unmapped count; confirmed facts/boundaries; proposals awaiting confirmation; open decisions/conflicts; superseded claims; stale-copy result; repeated questions blocked; next admitted group; resume point.

Also record Claim Index/Detail parity, Resume Source Integrity status when
applicable, Unsupported-Inference Scan result, and queued admitted questions
that were intentionally deferred to keep the current group small.

## Candidate And Downstream Reconciliation

The candidate must separately preserve Included, Conditional, Deferred, Non-goals, External Validation Needed, Visual Boundary, Technical Boundary, and Unresolved Owner Decisions. Every confirmed material claim must map to a durable writeback or PRD, prototype/visual, SDD/spec, task, test/QA, or decision/stable-boundary consumer.

The candidate's journey summary must cite the Journey IDs and Current Claim IDs from the completed walkthrough. Its core-value summary must cite CEC IDs and may compress wording but may not remove action/response sequence, value rationale, human control, success/failure/return, allowed simplification, nearest substitute, or Forbidden Substitute.

## Completion Rule

Complete only when every applicable area is Confirmed or Not Applicable with reason; material-statement count equals mapped-claim count; unmapped count is zero; no unresolved semantic collision or stale current fact remains; all questions passed admission; every primary journey has a complete ordered walkthrough backed only by Current Claim IDs; every core value has a complete CEC bound to Current Claim and Journey IDs; every required choice has a confirmed option contract; the compact candidate is non-lossy; downstream inheritance is complete; and explicit Owner confirmation is recorded.

Complete coverage does not mean every idea is included in the current delivery or externally validated.
