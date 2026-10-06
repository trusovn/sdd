# Task Brief: `T-006` — Record invocation history under existing commit policy

Status: `decomposed`
Task kind: `composite`

## Outcome

Recordable runs persist attributable observations with policy-correct identity and explicit independent feature-review handoff.

## Authority and scope

- Authority: `docs/project-plan.md` §§4–11/task `T-006` handoff notes; `docs/task-map.json` `T-006`; fresh `docs/project-plan-review.md` ACCEPT, with N-001 provenance qualification; `IMPLEMENT-EXTENSION-PLAN.md` §7 / rows 3, 4; superseding plan identity/refusal/history semantics, subject to plan's superseding decisions.
- Original scope (plan handoff; approval wording qualified by N-001): Source §7/row 3/4 plus owner-approved F-001 alternative and F-003 clarification. Write per_phase record before final eligible phase commit, exclude record and status bookkeeping from base/scoped content identity; report actual final commit externally without self-hash/amend. per_task uses existing code hashes plus attributed doc commit, off stays uncommitted. No eligible phase on safe halt leaves record as named uncommitted artifact delta/placement obligation. Early input refusal creates none; safe halted runs retain partial facts. Distinguish task closure, record placement and final handoff. Exact reproducible identity format/record numbering is delegated; concurrent feature invocations are not added. Include history/write-failure fixtures.
- Stable refs: `CAP-006`, `FLOW-003`, `FLOW-004`, `FLOW-002`, `FLOW-005`, `ART-001`, `ART-002`, `ART-003`, `ART-004`, `ART-005`, `ART-006`, `ART-007`, `ART-008`, `ART-009`, `ART-010`, `ART-011`, `IF-006`, `IF-007`, `IF-008`, `INV-002`, `INV-005`, `INV-006`, `INV-008`, `INV-009`, `INV-010`, `INV-011`.
- Original acceptance boundary: One-phase per_phase record is inside phase commit and its observed content reproduces the precommit fingerprint; per_task/off/halt routes have explicit deltas; repetition preserves prior records and write failure preserves closed tasks but reports pending run history.
- Out of scope: other slices, new settings/agents/skills/requirements systems/registry/shared harness, upstream planning changes, automatic merge and unauthorized live/runtime checks. Preserve staged owner work and all unchanged engine authorities.

## Direction trace

- Direction contribution: `docs/direction-implementation-extension.md` Scope, Normal/Recovery/Must stop and Contract for technical planning; `docs/project-charter.md` mission/constraints.
- User-observable effect: Recordable runs persist attributable observations with policy-correct identity and explicit independent feature-review handoff.
- Why now: planned `T-006` ordering/dependencies in `docs/task-map.json`; downstream consumers need these outputs before they can compose.
- Direction decisions used: existing SDD extension, thoroughness and preserved requirements/ownership/review/merge boundaries. Supporting priority order/demonstration remain unresolved. Per review N-001, exact approval labels are uncorroborated; these are compatible delegated technical choices.
- New direction decisions required: `None`

## Execution sizing

- Sizing policy: `default@1`, project-local `references/task-sizing.yaml` in task-brief-designer.
- Original estimated agent calls: 29; original estimated implementation duration: 75 minutes; estimate confidence: medium.
- Original required execution profile: `strong/high`; triggered decomposition rules: max_agent_calls, max_duration_minutes, disallowed_execution_profiles (strong/high).
- Estimates count implementation discovery/source edits/owned fixtures/verification, excluding separate stage/reviewer/controller work. Children are independently sized; no unsplittable override is used.

## Decomposition

| Child | Responsibility / owned output | Depends on | Brief |
|---|---|---|---|
| `T-006.1` | Define record observations and reproducible identity; Own ART-010 record schema/observation semantics and IF-007 identity contract; .2 consumes the same encoding/scope rather than inventing another identity. | `T-004`, `T-005` | [T-006.1](../T-006.1/brief.md) |
| `T-006.2` | Place records under existing commit policy; Own IF-006 conditional record timing and IF-007 placement on integrated lead bytes; consume .1 schema/identity and existing closed task/lane predicate. | `T-006.1` | [T-006.2](../T-006.2/brief.md) |
| `T-006.3` | Preserve repeated and halted history with honest handoff; Own IF-007 history lifecycle/handoff and T-006 composition: one safely recordable snapshot per serial invocation, preserving prior records and valid task closure. | `T-006.2` | [T-006.3](../T-006.3/brief.md) |

## Coverage and closure

- Observed record content and complete reproducible scoped identity → .1.
- per_phase/per_task/off and halt-no-phase placement, postcommit comparison and mode/coupled policy → .2.
- Serial repeated history, early refusal, safe halt, unsafe path/write/placement failure and truthful independent-review handoff → .3.
- Every parent acceptance item above and task-planner nuance is covered by the named children; their finite-risk rows specify positive/negative, lifecycle and unchanged-state evidence. Their union retains all parent plan refs.
- Shared ownership follows the explicit outputs in the child table; later children consume the earlier documented semantics. Shared paths are intentionally sequential, with no independent competing schema/identity owners.
- Integration closure: `T-006.3` owns composed parent proof and required wiring, including earlier child fixtures. It is an ordinary executable child, not a special parent implementation or review stage.
- Each leaf fits the active sizing policy. Required broader gate is owned by the integration/correction implementer after targeted/owning pass; fresh reviewer checks distinct probes/freshness. T-007 owns extension-wide final composition.
- No current SDD contract registry exists. Expected deltas are shipped source behavior/handoffs/assets, not premature registry entries; retain consumer optional-registry policy where applicable.
- Q-001 continues to gate live/real-host execution and behavior proof. Q-002/Q-003 are unresolved owner choices not used to change this package's consequences.

## Handoff

Implement dependency-ready executable leaves only. Never hand this composite parent to bounded-task-implementer. Parent completion requires every child implementation and immediate fresh independent acceptance plus the final integration child's closure. Pending mandatory evidence is not completion. Use `docs/tasks/index.json` for structural lookup; it is not a runtime status ledger.
