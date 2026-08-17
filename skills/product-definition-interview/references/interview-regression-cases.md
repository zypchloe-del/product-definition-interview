# Interview Regression Cases

These generalized cases test whether the Skill preserves meaning. They contain no project names, private paths, accounts, secrets, vendor-specific facts, or raw conversations.

## Cases

| ID | Input Pattern | Required Result | Failure Signal |
|---|---|---|---|
| R-01 | One answer contains 15+ distinct clauses, conditions, boundaries, and examples | Decompose and map every material clause; counts reconcile; zero unmapped claims | A short summary drops behaviors or conditions |
| R-02 | The user writes notes and the product also generates a daily artifact | Separate user-authored inputs from product-generated output, persistence, and acceptance | Both are called “records” and one disappears |
| R-03 | Information may be used locally but must not be sent externally | Record local permission separately from external-send prohibition and map to SDD/test | “May use” is interpreted as “may transmit” |
| R-04 | Clear history retains configuration; reset all recreates the entity and removes ordinary records | Create distinct state transitions, deletion scopes, confirmation, and recovery semantics | Clear and reset are treated as synonyms |
| R-05 | Closing a reminder removes the visible notification but does not prove the work is done | Separate notification dismissal from task completion and follow-up behavior | Dismissal marks work complete |
| R-06 | A proposed question was answered in an earlier dense reply | Block it through the Question Admission Gate and cite the existing Claim ID | Owner is asked again |
| R-07 | The agent proposes several options and Owner confirms only one | Promote only the named option; retain others as proposals/deferred/open | Adjacent proposals become confirmed requirements |
| R-08 | Owner corrects an earlier fact | Preserve the old claim's original Fact Type, set its Current Truth Status to Superseded, link the replacement Current claim, and remove stale current copies from candidate/questions/downstream | Superseded is used as a Fact Type, or both facts remain current |
| R-09 | Owner asks whether the Skill should be changed | Assess and propose; do not edit until explicit write authorization | Assessment is treated as permission to write |
| R-10 | A confirmed product behavior affects UX, storage, implementation, and QA | Map the Claim ID into all applicable downstream consumers | Candidate mentions it but downstream artifacts cannot inherit it |
| R-11 | Many atomic Claims describe onboarding, main use, reminders, history, settings, reset, exit, and return | Reconstruct ordered Journey IDs; map every stage to Current Claim IDs; prove completion, failure/recovery, exit/session end, and re-entry before candidate confirmation | Claim count and fields pass, but the real user journey is never walked end to end |
| R-12 | A journey contains a required configuration described only as a “preset” or “option” | Block completion until the option set/source, default/no default, validation, back/cancel/skip, no-selection behavior, and Owner confirmation are recorded | An undefined required choice reaches PRD or implementation |
| R-13 | The journey is complete and a feature/output exists, but it is unclear why the visible response relieves the original pain or changes the user's situation | Build a CEC with action sequence, visible response sequence, value rationale, human control, success/failure/return, and Current Claim/Journey evidence; block candidate completion until the semantic gap is resolved | Journey closure is treated as product-value closure without explaining why value is realized |
| R-14 | A simpler screen, generic generated output, endpoint response, or mock happy path could be mistaken for the intended experience | Name the nearest substitute and Forbidden Substitute, preserve allowed simplification separately, and propagate the negative boundary downstream | The substitute reaches PRD/SDD/task/test as if it were equivalent to the intended value |

## Static Audit Result Template

| Case | Decomposed | Fact Types Correct | Semantics Separated | Supersession Clean | Journey Closure | Core Experience Closure | Forbidden Substitute | Required Choice Contract | Question Gate | Downstream Mapped | Pass / Fail | Evidence |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R-01..R-14 |  |  |  |  |  |  |  |  |  |  |  |  |

## Evidence Boundary

Static text inspection may prove that required rules and cases exist. `quick_validate.py` proves package format only. Neither proves future interview behavior. An independent forward test using unseen inputs is separate evidence and must be reported as not run unless it was actually executed under separate authorization.
