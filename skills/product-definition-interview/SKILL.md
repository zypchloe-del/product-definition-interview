---
name: product-definition-interview
description: Conduct a complete, multi-round interview with the person who has final product authority before PRD writing, design, prototyping, or coding. Use for raw, partial, dense, corrected, scattered, or mature product ideas when a coding agent must preserve every material statement, reconcile current truth, close end-to-end journeys, derive Core Experience Closures with explicit Forbidden Substitutes, clarify the whole intended product, and obtain explicit confirmation. Supports Full Interview, Gap Audit, and Resume Interview in standalone or workflow-integrated use. Do not use for market research, external-user interviewing, AI opportunity evaluation, visual-preference interviewing, technical design, PRD generation, or implementation.
---

# Product Definition Interview

## User Summary / 用户摘要

| Field | English | 中文 |
|---|---|---|
| What it does | Conducts a structured, multi-round Owner interview and produces a compact but non-lossy, Owner-confirmable definition of the whole intended product. | 对 Owner 进行结构化多轮访谈，把全部关键意图保真整理成紧凑但不丢失信息、可由 Owner 确认的完整产品定义。 |
| Plain role | Product-definition interviewer, intent ledger, contradiction auditor, and synthesis partner. | 产品定义访谈者、意图账本、矛盾审计者和综合整理伙伴。 |
| Lifecycle stage | Before validation-scope narrowing, PRD, visual definition, technical design, prototype, and implementation. | 用于收窄验证范围、PRD、视觉定义、技术设计、原型和开发之前。 |
| Use when | The Owner provides a raw idea, scattered notes, a dense multi-clause answer, corrections, or a mature brief that still needs completeness and consistency audit. | Owner 提供粗略想法、零散材料、包含大量子句的密集回答、纠正信息，或已有成熟说明但仍需完整性与一致性审计时使用。 |
| Do not use when | The task is market research, external-user interviews, AI opportunity evaluation, visual-preference interviewing, external-capability validation, PRD writing, technical design, prototyping, or coding. | 市场研究、外部用户访谈、AI 机会判断、视觉偏好访谈、外部能力验证、写 PRD、技术设计、原型或编码时不用它替代相应流程。 |
| Inputs | Owner messages and materials, delivery boundary, existing authoritative product facts, corrections, prior decisions, unresolved questions, and an authorized standalone or workflow-integrated output target. | Owner 消息和材料、交付边界、已有权威产品事实、纠正、历史决定、未决问题，以及独立使用或工作流集成模式下已授权的输出目标。 |
| Output | Mode Decision, coverage and material-intent ledgers, current-truth reconciliation, journey-closure walkthrough, Core Experience Closure records, round summaries, compact non-lossy candidate, downstream inheritance map, confirmation request, and resume point. | 输出模式判断、覆盖与关键意图账本、当前事实核对、用户旅程闭环表、核心体验闭环记录、轮次总结、紧凑但不丢失信息的候选定义、后续继承映射、确认请求和恢复点。 |
| Boundary | Clarifies what the Owner wants. It does not prove demand, willingness to pay, provider capability, feasibility, safety, or production readiness, and it does not authorize unrelated file changes. | 只澄清 Owner 想做什么；不证明需求、付费意愿、供应商能力、可行性、安全性或生产就绪，也不授权修改无关文件。 |
| Risk prevented | Prevents lossy summaries, repeated questions, stale facts surviving corrections, isolated claims being mistaken for a closed journey, technically present features being mistaken for realized product value, agent proposals becoming requirements, ambiguous data/reset/required-choice semantics, premature PRDs, and unauthorized method-asset changes. | 防止总结漏项、重复提问、纠正后旧事实仍残留、把零散 Claim 误当成闭合旅程、把“功能存在”误当成“产品价值已经实现”、建议冒充需求、数据/重置/必选项语义混淆、过早写 PRD，以及未经授权修改方法资产。 |
| Human decision needed | The Owner resolves material conflicts and explicitly confirms the consolidated candidate. The agent must first synthesize what can be derived without shifting its work back to the Owner. | 关键冲突由 Owner 决定，整合后的候选定义必须由 Owner 明确确认；Agent 应先完成可自行完成的归纳，不能把整理工作推回 Owner。 |
| Origin | Generalized from repeated failures in dense Owner interviews; project-specific evidence stays outside generic execution logic. | 来源于密集 Owner 访谈中反复出现的问题，项目私有证据不进入通用执行逻辑。 |
| Status | Local public preview derived from source v0.5; explicit invocation recommended; not published; runtime hardening in progress after isolated Codex and Claude Code tests. | 基于源版本 v0.5 的本地公开预览；建议显式调用；尚未发布；已完成隔离 Codex 与 Claude Code 测试，正在针对测试发现加固。 |

## Purpose

Use this skill before PRD writing and before any workflow narrows the project to a validation question. Understand the whole intended product first. Delivery mode changes downstream scope and document depth; it does not lower interview completeness or intent-preservation standards.

The durable result is an Owner-confirmed product definition, not a transcript and not proof that the market, technology, or an external service supports it.

`Owner` means the person with final authority over product intent. This may be a
founder, independent developer, product manager, client, or project owner.

## Usage Profiles

Choose one profile before selecting the interview mode:

- `Standalone`: no roadmap or document system is required. When file writes are
  not authorized, keep the interview in chat and include a compact durable
  resume block after every round. When durable file output is authorized, use
  the user's selected target or `.product-definition/PRODUCT_DEFINITION.md`.
- `Workflow-integrated`: use the active workflow's named product-definition,
  source-log, decision-log, and pointer targets. Do not create competing facts.

The profile changes where state is written, not the Claim, correction, journey,
Core Experience Closure, question, completeness, or confirmation contracts.

## Runtime Presentation And Execution Contract

Keep audit completeness separate from Owner-facing burden:

- Begin every round with a short readable block: mode, current synthesis,
  material changes or gaps, and the single next admitted question group.
- Ask one coherent group per round, normally one to three decision prompts. Do
  not combine multiple sub-groups or ask the Owner to clear the entire coverage
  matrix at once. Record lower-priority gaps for later rounds.
- In an authorized durable-file profile, keep complete ledgers and derived
  tables in the durable target and show only the round delta in chat by default.
- In chat-only use, preserve the complete logical state, but put audit detail
  after the readable block and avoid reprinting unchanged records. The compact
  resume block must contain enough IDs, current/superseded status, open
  decisions, and next question to continue safely.
- Presentation compression may remove repetition only. It must never remove a
  distinct claim, correction, boundary, gap, failure path, or downstream duty.

## Authorization And Source Lock

- Read only sources permitted by the Owner and the selected usage profile.
- Write only to the standalone target or the active workflow targets authorized by the Owner.
- Product confirmation authorizes those named writebacks only. It does not authorize changing this Skill, workflow masters, templates, installation state, project references, or unrelated files.
- A question such as “should this Skill change?” is an assessment request, not write authorization.
- In Standalone chat-only use, the conversation plus the visible resume block is
  the authorized output destination. If authoritative sources conflict or the
  selected profile has no valid output destination, stop and identify the exact
  recovery point.

## Trigger Conditions

Use this skill when a project begins with an idea, wish, rough feature list, dense explanation, corrected facts, or incomplete description; when a workflow requires Owner-confirmed product definition; when mature materials need a gap or contradiction audit; when a prior interview must resume; or when an agent is about to convert a few answers into downstream scope.

## Non-Triggers

Do not use this skill as a substitute for market or competitor research, external-user interviews, willingness-to-pay research, AI opportunity evaluation, external provider/platform/legal validation, visual-preference interviewing, PRD generation, SDD, stack selection, task decomposition, prototyping, implementation, QA, or release.

## Required Inputs

Read the smallest complete set available:

- Owner messages, attachments, references, corrections, and constraints;
- delivery mode and responsibility boundary;
- existing authoritative product-definition, decision, discussion, or draft files;
- known audience, surface, access, data, external service, release, maintenance, budget, and time constraints;
- prior confirmed facts, boundaries, proposals, assumptions, deferred items, conflicts, and open decisions;
- the authorized standalone output or active workflow writeback target.

In Workflow-integrated use, follow the active step's template contract when a
required file does not exist. In Standalone use, continue in chat unless the
Owner authorizes the default durable file. Never invent a parallel fact source.

## Core Material-Intent Contract

Every material Owner statement must receive a stable Claim ID and be decomposed before summarization. A material statement changes product behavior, scope, data handling, responsibility, risk, acceptance, or a downstream artifact.

For each claim, capture the applicable fields defined in `references/product-definition-coverage-schema.md`: source pointer, fact type, current-truth status, actor, trigger, preconditions, input/data, required behavior, output/artifact, state transition, persistence/deletion, failure/fallback, external/AI boundary, acceptance signal, supersession, durable writeback, and downstream target. Do not replace these fields with one broad summary sentence.

Atomic claims are necessary but not sufficient. Before producing the candidate, reconcile Current claims into a journey-level walkthrough that proves sequence closure across entry, ordered stages, completion, failure/recovery, exit/session end, and re-entry. The walkthrough is a derived reconciliation view; Claim Detail Records remain authoritative for meaning.

Journey closure is also necessary but not sufficient for a core product-value claim. For every core value, derive a `Core Experience Closure` from Current claims and the completed journey: original pain/value, actor/context/trigger, user action sequence, visible response sequence, why the response realizes value, human control, success/failure/return, allowed simplification, nearest substitute, and `Forbidden Substitute`. This is a derived semantic contract, not a new fact authority.

One sentence may contain many claims. Split conjunctions, contrasts, conditions, exceptions, examples that establish behavior, corrections, and “not X but Y” statements into independently traceable clauses. Never compress several distinct requirements into one vague bullet.

## Fact-Type Discipline

Use these labels and never merge them silently:

- `Owner Confirmed Fact`
- `Owner Confirmed Boundary`
- `Agent Proposal`
- `Assumption`
- `Open Decision`
- `Conditional`
- `Deferred`
- `Non-goal`
- `External Validation Needed`

An Agent Proposal becomes product truth only after explicit Owner confirmation. “可以讨论”, “可以考虑”, or acceptance of part of a synthesis does not confirm every adjacent proposal.

## Current-Truth Status Discipline

Use exactly one current-truth status independently from Fact Type:

- `Current`
- `Superseded`

Correction changes current-truth status, not the historical claim's original Fact Type. A superseded Owner Confirmed Fact remains typed `Owner Confirmed Fact` with `Current Truth Status=Superseded` and a pointer to the replacement claim. Only `Current` claims may drive the candidate or downstream artifacts.

## Semantic Separation Audit

Explicitly separate whenever applicable:

- user-authored content vs product-generated content;
- local product use vs data sent to an external service;
- active-session context vs retained history;
- clearing selected/history records vs resetting the whole product/entity;
- dismissing a notification vs completing the underlying work;
- configuration vs interaction/history data;
- user-triggered vs product-triggered behavior;
- local fallback vs AI-enhanced behavior;
- Included vs Conditional vs Deferred vs Non-goal;
- product definition vs visual, technical, or external-validation decisions;
- visible confirmation text vs nearby implications that remain unconfirmed.
- a required user choice vs a vague placeholder such as “preset”, “option”, or “configure later”; for every required choice, record the allowed option set or authoritative source, default or no-default behavior, validation, back/cancel/skip availability, no-selection behavior, and Owner confirmation state.

Do not choose one meaning merely because two concepts share a word such as “记录”, “重置”, “提醒”, “观察”, or “完成”.

## Workflow

### 1. Output The Interview Mode Decision First

Choose exactly one:

- `Full Interview`: raw or partial idea; complete coverage is unavailable.
- `Gap Audit`: existing materials or the current message contain established
  facts whose gaps, conflicts, corrections, or unconfirmed decisions are the
  immediate task. A first chat turn does not force `Full Interview` when the
  Owner supplies explicit old-versus-current facts and asks for correction
  reconciliation.
- `Resume Interview`: durable interview state exists; continue from unresolved items.

State the mode and evidence, authoritative inputs/writeback targets, covered areas, missing/conflicting areas, first admitted question group, and claims not allowed yet. Modes change repetition, not completeness.

### 2. Build Coverage And Claim Ledgers

Use `references/product-definition-coverage-schema.md`. Mark each coverage area `Confirmed`, `Partial`, `Conflict`, `Open Decision`, `Assumption`, or `Not Applicable - reason`.

Create the Claim Index and one complete Claim Detail Record per material clause before narrowing. Map every material clause to a coverage area and downstream target. The index is navigation and status; the detail record is the sole authoritative statement of the claim's atomic fields. Zero unmapped material claims is required for completion.

Before using any ledger count or saying `unmapped=0`, run the `Record Integrity Gate`:

1. every Claim Index ID has exactly one Claim Detail Record;
2. every Claim Detail Record has exactly one Claim Index row;
3. Current, Superseded, Fact Type, and total counts reconcile across index,
   details, round summary, candidate, and resume block;
   enumerate exact ID sets for each type/status and never use an ID range in
   any section, table, CEC, summary, or resume block when any ID inside the
   range has a different type or status;
4. no historical Superseded record is omitted merely because only its
   replacement is user-visible;
5. every concrete field is either supported by a source pointer or explicitly
   marked `Gap`, `Unknown`, `Agent Proposal`, or `Assumption`.

If any check fails, repair the records before asking the next question. Never
report complete mapping from an index alone.

For `Resume Interview`, first audit the saved state itself. If it contains a
Claim Index without complete Claim Detail Records, reconstruct only fields
directly supported by the saved sources, mark every other field as `Gap`, and
report `Resume Source Integrity Gap`. Do not turn a thin resume index into a
complete product definition by inference.

### 3. Reconcile Current Truth Before Asking

For every new reply:

1. decompose and map all material clauses;
2. compare them with existing claims;
3. retain their original Fact Type, set `Current Truth Status=Superseded`, and point to the replacement `Current` claim;
4. preserve the old claim only as traceable history, never as current product truth;
5. scan the candidate, open questions, summary, and downstream map for stale copies.

The latest explicit Owner correction outranks an older inference or statement unless the Owner says both remain valid in different contexts.

### 4. Apply The Question Admission Gate

Before asking any question, all must be true:

- authoritative sources and prior Owner replies were searched;
- the question has not already been answered or superseded;
- the agent cannot safely synthesize the answer from confirmed facts;
- the answer materially changes behavior, scope, data, risk, responsibility, or acceptance;
- it requires an Owner decision rather than work the agent should perform;
- the agent first presents its detailed synthesis, recommendation, or identified ambiguity.

If any condition fails, do not ask. Record `Repeated Question Blocked` when a proposed question is already answered.

`The Owner has not decided yet` is not an answered product decision and does
not block a later question. Treat it as a Current `Open Decision` that remains
eligible for the next admitted group unless the Owner explicitly defers it,
declines to decide it, or asks not to discuss it now. Do not replace an
explicitly named open decision with a newly inferred ambiguity merely because
the inferred ambiguity appears more interesting.

After questions pass admission individually, apply a group-size gate. Select
the nearest coherent blocker and ask normally one to three prompts. Keep other
admitted questions in the ledger for later; do not expose several unrelated
sub-groups in one round. Explain product consequences without turning an
implementation mechanism or example option into confirmed product truth.

### 5. Apply The Owner-Burden Gate

Do not ask the Owner to restate a feature set or journey already described, design every field or state from scratch, enumerate implications the agent can derive, or perform the synthesis that the interviewer is responsible for. Ask small coherent groups only for genuine decisions, conflicts, or missing material facts.

### 6. Cover The Whole Intended Product

Cover every applicable domain:

- intent, motivation, outcome, why now;
- users, buyers, operators, maintainers, exclusions, context, alternatives, pain;
- value, behavior change, relationship or experience intent, success meaning;
- end-to-end journey, triggers, session endings, failure, recovery, and exit;
- surfaces, access, distribution, environment, content, capabilities, interactions, ownership;
- accounts, roles, permissions, data source, storage, retention, clearing, reset, deletion, privacy;
- external services, AI role, data sent externally, local fallback, offline/manual path;
- loading, empty, error, success, disabled, permission, retry, notification, and boundary states;
- accessibility, localization, platform, device, browser, time, budget, assets, maintenance, release, feedback, and support;
- acceptance signals, evidence, allowed/forbidden claims, Included, Conditional, Deferred, Non-goals, risks, unknowns, and decisions.

Detailed visual taste belongs to the visual step; frameworks and directories belong to technical design.

### 7. Close Every Round With Reconciliation

After each Owner reply, report:

- last reconciled source pointer;
- material statements found and Claim IDs mapped;
- newly confirmed facts and boundaries;
- Agent Proposals awaiting confirmation;
- open decisions and conflicts;
- superseded claims and stale-copy scan result;
- repeated questions blocked;
- unmapped Claim IDs;
- next admitted question group and why it passed the gate;
- durable resume point.

Do not continue if material statements remain unmapped.

Before the round is visible, run an `Unsupported-Inference Scan` over the
coverage table, Claim Detail Records, journey rows, CEC rows, synthesis,
questions, and resume block. For every concrete behavior, sequence, default,
data location, generated field, identity rule, or implementation consequence,
require a Current Claim source. If none exists, remove it or label it as a Gap,
Assumption, or Agent Proposal. Plausible defaults such as `local-only`, `no
prior record exists`, an unstated input form, an inferred state transition, or
per-link technical identifiers are not Owner facts.

Run the scan field by field, not only at paragraph level. Exact source support
must exist for every populated actor action, trigger, precondition, state name,
transition endpoint, artifact, technical object, acceptance signal, journey
stage, option, and question premise. Logical implication, likely workflow,
domain convention, or wording such as `implied`, `plausibly`, or `should mean`
does not count as source support. If reproducing a complete journey requires an
unstated intermediate action or state, write `Gap` instead of naming it. Any
suggested choice or default in a question must be visibly labeled
`Agent Proposal`, not embedded as though the Owner supplied it. Do not report
the scan as passed while any unsupported populated field remains.

### 8. Build And Pass The Journey Closure Walkthrough

Before producing the candidate, build and pass the `Journey Closure Walkthrough` defined in `references/product-definition-coverage-schema.md`:

1. identify every primary journey and actor;
2. order every stage from entry and preconditions through completion, exit/session end, and re-entry;
3. map each stage to one or more `Current` Claim IDs;
4. record user action/input, system response/output, state transition/persistence, and applicable failure/fallback/recovery;
5. for every required choice, complete the option contract instead of writing an undefined placeholder;
6. mark any missing stage, missing Claim mapping, unresolved choice, conflict, or unsupported inference as a Gap and stop.

Do not treat claim count, field completeness, a happy-path screen list, or a prose journey summary as journey-closure evidence. The walkthrough must be regenerated after a relevant correction so Superseded claims cannot survive in the sequence.

### 9. Build And Pass Core Experience Closure

After the Journey Closure Walkthrough passes and before producing the candidate, build one `Core Experience Closure` record for every core product value:

1. bind a stable CEC ID to Current Claim IDs and Journey IDs;
2. state the original pain/value, actor, context, and trigger;
3. preserve the ordered user-action and visible-response sequences;
4. explain why that response realizes the claimed value instead of merely exposing a feature;
5. preserve human control, success, failure, return/re-entry, and allowed simplification;
6. name the nearest substitute and the `Forbidden Substitute` that must not later pass as an equivalent experience;
7. mark unsupported, conflicting, or Owner-dependent fields as a Gap and stop.

A screen, button, generated artifact, technical capability, happy-path demo, or prose explanation cannot replace this closure. Do not invent a product-value theory that is absent from Current claims; ask only the admitted Owner decision needed to close the Gap.

### 10. Produce A Compact But Non-Lossy Candidate

When coverage is ready, produce an `Owner-Confirmed Product Definition Candidate` containing purpose, users/context, problem/alternatives/value, complete journey, surfaces/capabilities/states, data and deletion semantics, roles, external/AI boundary, fallback, constraints, operations, acceptance, claims boundary, and decision pointers. Treat the candidate as a readable derived view regenerated from `Current` Claim Detail Records, never as a second independent fact authority. Cite the source Claim IDs in every candidate subsection.

Reconcile separate sections for Included, Conditional, Deferred, Non-goals, External Validation Needed, Visual Boundary, Technical Boundary, and Unresolved Owner Decisions. Compact means removing repetition, never removing distinct behavior, conditions, boundaries, or failure semantics.

### 11. Build Downstream Inheritance

Map confirmed claims to their durable consumers:

- PRD: product behavior, scope, states, data, acceptance, and compact CEC projections;
- prototype/visual contract: user-visible journeys, surfaces, interactions, states, and replayable CEC mappings;
- SDD/spec: CEC-to-engineering paths, persistence, deletion, external boundaries, fallback, and platform constraints;
- tasks: implementation slices traceable to confirmed claims and CEC IDs;
- tests/QA: positive value paths, forbidden substitutes, acceptance, boundary, failure, recovery, and prohibited behavior;
- decisions/stable boundaries: Owner decisions, non-goals, responsibility and claims limits.

Every material confirmed claim must have at least one durable writeback or downstream target, or an explicit reason why none applies.

### 12. Stop For Explicit Owner Confirmation

Present the complete candidate, reconciliation counts, remaining external-validation needs, what the delivery mode does next, what is deferred, and the exact confirmation requested. Confirmation must name the candidate/version or clearly confirm the displayed whole.

Do not write a PRD, narrow validation, choose technology, prototype, implement, or modify method assets in the same action unless separately authorized by the Owner and active workflow when one exists.

### 13. Write Back And Support New Windows

When durable files are authorized, write raw material only to an approved
append-only source log; write the Claim Index, complete Claim Detail Records,
coverage, derived candidate, assumptions, conflicts, status, and resume point to
the product-definition source; write material decisions and reasons to the
decision log; and write only path/ID pointers to stage or handoff files.

In Standalone chat-only use, maintain the same logical records in conversation
state, show only the readable synthesis plus the compact resume block by
default, and state that cross-session recovery depends on the user saving that
resume block. Do not claim durable persistence without a file.

Within the product-definition source, the Claim Detail Record is authoritative for claim meaning. The Claim Index is an index/status view; coverage, Journey Closure Walkthrough, Core Experience Closure, and candidate sections are derived views. After any correction, update the authoritative record first, then regenerate every derived view and run the stale-copy scan. Do not maintain separate free-standing fact lists that can drift from Claim Detail Records.

Do not copy the full interview into agent instruction files, task pointers, workflow harnesses, roadmap pointers, or PRD.

## Required Output

```md
# Product Definition Interview

## 1. Interview Mode Decision
- Mode / evidence:
- Authoritative inputs / writeback targets:
- Claims not allowed yet:

## 2. Coverage And Claim Reconciliation
| Area | Status | Current Claim IDs / Gap | Source / Supersedes | Downstream Target |
|---|---|---|---|---|

## 2A. Claim Index
| Claim ID | Fact Type | Current Truth Status | Source Pointer | Supersedes | Durable Writeback | Downstream Targets |
|---|---|---|---|---|---|---|

## 2B. Claim Detail Records
### CLAIM-{ID}
- Fact Type / Current Truth Status / Source Pointer:
- Actor / Trigger / Preconditions:
- Input or Data / Required Behavior / Output or Artifact:
- State Transition / Persistence or Deletion / Failure or Fallback:
- External or AI Boundary / Acceptance Signal / Semantic Boundary:
- Supersedes / Durable Writeback / Downstream Targets:
- Merge reason, only when multiple source clauses are demonstrably the same atomic claim:

## 2C. Journey Closure Walkthrough
| Journey ID | Actor / Role | Entry / Preconditions | Stage / Order | Trigger | User Action / Input | System Response / Output | State Transition / Persistence | Failure / Fallback / Recovery | Exit / Session End / Re-entry | Required Choice / Option Contract | Current Claim IDs | Status / Gap |
|---|---|---|---|---|---|---|---|---|---|---|---|---|

## 2D. Core Experience Closure
| CEC ID | Core Pain / Value | Actor / Context / Trigger | User Action Sequence | Visible Response Sequence | Why Value Is Realized | Human Control | Success / Failure / Return | Allowed Simplification | Nearest Substitute | Forbidden Substitute | Journey IDs | Current Claim IDs | Status / Gap |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|

## 3. Round Reconciliation
- Last reconciled source:
- Material statements / mapped IDs / unmapped IDs:
- Confirmed facts and boundaries:
- Agent proposals awaiting confirmation:
- Open decisions / conflicts:
- Superseded facts / stale-copy scan:
- Repeated questions blocked:
- Next admitted question group and reason:
- Resume point:

## 4. Owner-Confirmed Product Definition Candidate
- Purpose / users / context / value:
- Complete journeys / surfaces / capabilities / states:
- Core Experience Closure IDs and compact projections:
- Data / clearing / reset / deletion / external send:
- AI role / local fallback / constraints / operations:
- Included / Conditional / Deferred / Non-goals:
- Acceptance / claims boundary / external validation:
- Visual boundary / technical boundary / unresolved decisions:

## 5. Downstream Inheritance
| Claim / Journey / CEC IDs | PRD | Prototype / Visual | SDD / SPEC | TASK | TEST / QA | Decisions / Stable Boundary |
|---|---|---|---|---|---|---|

## 6. Confirmation And Resume
- Reconciliation counts:
- Owner confirmation requested:
- Current status / blocker / resume point:
- Next authorized action after confirmation:
```

During early rounds, omit the candidate if coverage is not ready; never fill gaps with guesses.

Show the short readable round block before the audit sections. In durable-file
use, the response may link to or summarize unchanged ledgers instead of
reprinting them. In chat-only use, include audit detail after the questions and
do not duplicate the same full response.

## Quality Gates

Before reporting completion:

- Mode Decision was first and authority/writeback paths are valid.
- Every applicable coverage area is `Confirmed` or `Not Applicable - reason`.
- Every material clause has a Claim ID, source, Fact Type, separate Current Truth Status, every applicable atomic field, and a durable target.
- Every primary journey has a Journey Closure Walkthrough from entry through ordered stages, completion, applicable failure/recovery, exit/session end, and re-entry; every row maps to Current Claim IDs and no row has a Gap.
- Every core product value has a complete Core Experience Closure bound to Current Claim and Journey IDs; action, visible response, value rationale, human control, success/failure/return, allowed simplification, nearest substitute, and Forbidden Substitute are explicit and gap-free.
- Every required choice has an Owner-confirmed option contract covering allowed options/source, default or no default, validation, back/cancel/skip, and no-selection behavior.
- Material statements count equals mapped claim count; unmapped count is zero.
- Claim Index IDs and Claim Detail Record IDs have exact one-to-one parity, and
  status/type totals reconcile everywhere they are reported.
- Resume-source integrity was checked; a thin index or resume block was not
  treated as complete detail evidence.
- Confirmed facts, boundaries, proposals, assumptions, decisions, deferred/non-goals, and external validation are separated.
- Semantic separation and supersession audits have no unresolved collision or stale current fact.
- Unsupported-Inference Scan found no concrete behavior, sequence, default,
  data location, field, or implementation consequence presented without a
  Current Claim source or an explicit non-fact label.
- Every asked question passed the Question Admission and Owner-Burden Gates.
- The round contains one coherent admitted group, normally one to three
  decision prompts; remaining gaps are queued rather than dumped on the Owner.
- The candidate is compact but non-lossy, cites Current Claim IDs, has downstream inheritance, and is explicitly treated as a regenerated derived view rather than a second fact authority.
- Explicit Owner confirmation is traceable.
- No later-stage work or unrelated method-asset change occurred.
- Durable writeback and new-window resume point exist.

Use `references/interview-regression-cases.md` for static regression coverage. Passing format validation alone is insufficient. An independent forward test is separate evidence and must not be claimed unless actually run.

## Stop Conditions

Stop when a material claim is unmapped; Claim Index and Claim Detail IDs do not have one-to-one parity; a Resume source is too thin to support claimed detail; an unsupported inference appears as current truth; coverage is Partial/Conflict/Open Decision/Assumption; semantic meanings conflict; a correction has not been propagated; a primary journey lacks a complete walkthrough or any stage lacks matching Current Claim evidence; a core value lacks a complete Core Experience Closure or its Forbidden Substitute is undefined; a required choice has no confirmed option contract; the Owner has not confirmed the candidate; an authority/writeback target is missing; a question fails admission; later-stage work would start prematurely; another validation workflow is required; or a new window cannot recover current truth and next question.

## Failure Modes To Avoid

- Asking a few generic questions and declaring completion.
- Summarizing a dense answer into a handful of vague bullets.
- Re-asking answered questions or making the Owner perform synthesis.
- Treating an Agent Proposal, conditional idea, or partial “yes” as confirmed scope.
- Replacing a claim's original Fact Type with `Superseded` instead of changing its separate Current Truth Status.
- Keeping both corrected and obsolete facts as current truth.
- Maintaining free-standing fact summaries that can drift from authoritative Claim Detail Records.
- Reporting `unmapped=0` when an index ID lacks a complete detail record, or
  when resumed source state contains only a thin index.
- Filling unknown fields with plausible defaults, inferred user actions,
  unstated states, data locations, or implementation mechanisms.
- Asking several unrelated question sub-groups in one round because all of them
  eventually need answers.
- Counting Claims or checking atomic fields without reconstructing and verifying the real end-to-end journey.
- Treating a prose journey paragraph or happy-path screen list as proof of sequence, failure/recovery, exit, or re-entry closure.
- Treating a feature, screen, generated output, technical capability, or happy-path demo as proof that the intended human value was realized.
- Leaving a required choice as “preset”, “some options”, or “configure later” without an option set/source and no-selection behavior.
- Conflating authored/generated data, local/external use, clear/reset, dismiss/complete, or fallback/AI behavior.
- Losing daily/session artifacts, failure semantics, or downstream obligations because they seem like details.
- Writing PRD or changing Skill/workflow/template/install/reference state without separate authority.

## Generalization Boundary

Keep generic execution logic free of project names, private paths, accounts, secrets, one-time vendor facts, and raw conversations. Generalized incident patterns and regression cases belong in `references/`.

## Version Notes

- v0.1: Initial public-library draft establishing complete multi-round Owner interviewing before PRD or validation narrowing.
- v0.2: Added material-intent preservation, clause decomposition, fact-type and semantic separation, supersession audit, question and Owner-burden gates, non-lossy candidate reconciliation, downstream inheritance, authorization boundaries, and regression cases.
- v0.3: Separated Fact Type from Current Truth Status, made atomic Claim Detail Records authoritative, defined Claim Index and candidate as non-competing views, and required correction-driven regeneration of all derived sections.
- v0.4: Added a mandatory journey-closure walkthrough derived from Current claims, required-choice option contracts, PRD-blocking journey evidence gates, and journey-specific regression coverage.
- v0.5: Added Core Experience Closure records after journey closure, with value rationale, human control, allowed simplification, nearest substitute, Forbidden Substitute, and downstream CEC inheritance.
- v0.5-preview: Added an agent-neutral public name and standalone usage profile without removing the source workflow's Claim, correction, journey, CEC, question, downstream-inheritance, or confirmation contracts.
- v0.6-preview: Added runtime-tested record-parity, resume-source-integrity,
  unsupported-inference, single-question-group, and layered-presentation gates
  without removing the v0.5 method core.

## 中文更新记录 / Chinese Update Log

| 日期 | 版本 | 更新类型 | 状态 / 调用策略 | 主要变化 | 校验与后续观察 |
|---|---|---|---|---|---|
| 2026-07-12 | v0.1 | 新建公共库源 | `Draft in use`；`Roadmap-invoked` / `Explicit only`；未安装；禁用隐式调用 | 建立完整多轮 Owner 产品定义访谈、覆盖矩阵、候选定义和确认门 | `quick_validate.py` 通过；观察真实项目中的完整度与 Owner 负担 |
| 2026-07-12 | v0.2 | 公共源增量更新 | 状态、调用策略、安装和项目引用不变 | 增加关键意图逐条保真、纠错覆盖、重复问题拦截、Owner 负担门、候选与后续继承、授权边界和回归案例 | 需通过格式、静态案例、路径与敏感信息检查；后续独立前向测试另行授权 |
| 2026-07-12 | v0.3 | 公共源执行合同修正 | 状态、调用策略、安装和项目引用不变 | 分开 Fact Type 与 Current Truth Status；以原子 Claim Detail Record 作为唯一含义权威，Claim Index 仅做索引，Candidate/覆盖区作为可重建派生视图 | `quick_validate.py` 通过；三档模板原子字段、表格、路径和状态词典对齐通过；R-01/R-08/R-10 定向静态回归通过；真实新窗口前向测试仍未运行 |
| 2026-07-12 | v0.4 | 公共源执行门补强 | 状态、调用策略、安装和项目引用不变 | 增加从 Current Claims 重建的用户旅程闭环表、必选项选项合同和 PRD 前旅程证据门，禁止用 Claim 数量或叙述性旅程冒充闭环 | `quick_validate.py` 通过；R-11/R-12 定向静态回归、三档 Step/模板/下游 ID 继承一致性和新窗口静态路径模拟通过；真实项目继续观察 |
| 2026-07-21 | v0.5 | 公共源语义闭环补强 | 状态、调用策略、安装和项目引用不变 | 在旅程闭环后增加核心体验闭环，明确用户动作、可见响应、价值成立原因、用户控制、允许简化、最近替代和禁止替代，并向 PRD、原型、SDD、任务和测试传递 CEC ID | 待完成 `quick_validate.py`、Schema/路线图/模板一致性和三档静态模拟；真实项目继续观察禁止替代能否拦住“功能存在即价值成立” |
