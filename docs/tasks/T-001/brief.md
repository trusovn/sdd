# Task Brief: `T-001` — Make readiness and ownership explicit

Status: `decomposed`
Task kind: `composite`

## Outcome

Invocations and resumptions establish safe attribution and required authority before dispatch or mutation.

## Authority and scope

- Authority: `docs/project-plan.md` §§4–11/task `T-001` handoff notes; `docs/task-map.json` `T-001`; fresh `docs/project-plan-review.md` ACCEPT, with N-001 provenance qualification; `IMPLEMENT-EXTENSION-PLAN.md` §1 / row 1, subject to plan's superseding decisions.
- Original scope (plan handoff; approval wording qualified by N-001): Source proposal §1 and change-map row 1; native readiness reference and engine/input boundary. Preserve task-first source fallback, settings attribution, command precedence, DAG/migration/coupling and focused registry discovery. Scope allowed registry/routing edits now. Add focused refusal/dirty/resume fixtures with this slice; do not invent preflight packets or discover ambiguous requirements by guessing.
- Stable refs: `CAP-001`, `FLOW-001`, `FLOW-004`, `ART-001`, `ART-002`, `ART-003`, `ART-006`, `ART-008`, `ART-004`, `ART-011`, `IF-001`, `IF-008`, `INV-001`, `INV-002`, `INV-004`, `INV-007`, `INV-010`.
- Original acceptance boundary: Missing/invalid tasks refuse without writes; separable dirty work survives settings initialization and dispatch; unsafe overlap/unassigned pre-release rows/missing required capability blocks.
- Out of scope: other slices, new settings/agents/skills/requirements systems/registry/shared harness, upstream planning changes, automatic merge and unauthorized live/runtime checks. Preserve staged owner work and all unchanged engine authorities.

## Direction trace

- Direction contribution: `docs/direction-implementation-extension.md` Scope, Normal/Recovery/Must stop and Contract for technical planning; `docs/project-charter.md` mission/constraints.
- User-observable effect: Invocations and resumptions establish safe attribution and required authority before dispatch or mutation.
- Why now: planned `T-001` ordering/dependencies in `docs/task-map.json`; downstream consumers need these outputs before they can compose.
- Direction decisions used: existing SDD extension, thoroughness and preserved requirements/ownership/review/merge boundaries. Supporting priority order/demonstration remain unresolved. Per review N-001, exact approval labels are uncorroborated; these are compatible delegated technical choices.
- New direction decisions required: `None`

## Execution sizing

- Sizing policy: `default@1`, project-local `references/task-sizing.yaml` in task-brief-designer.
- Original estimated agent calls: 25; original estimated implementation duration: 65 minutes; estimate confidence: medium.
- Original required execution profile: `strong/medium`; triggered decomposition rules: max_agent_calls, max_duration_minutes.
- Estimates count implementation discovery/source edits/owned fixtures/verification, excluding separate stage/reviewer/controller work. Children are independently sized; no unsplittable override is used.

## Decomposition

| Child | Responsibility / owned output | Depends on | Brief |
|---|---|---|---|
| `T-001.1` | Establish ownership before settings mutation; Own ART-003 invocation/task-start capture and the validation/ownership/settings ordering of IF-001; later readiness and recovery consume it. | none | [T-001.1](../T-001.1/brief.md) |
| `T-001.2` | Resolve bounded task readiness and rechecks; Own ART-004 task authority/scope/dependency/readiness disposition. Preserve existing command detection until T-003 supplies actual-capability replacement. | `T-001.1` | [T-001.2](../T-001.2/brief.md) |
| `T-001.3` | Carry readiness into every dispatch mode; Own T-001 integration proof: IF-001 readiness reaches sequential/team/workflow task-start and resume consumers without private state assumptions. | `T-001.2` | [T-001.3](../T-001.3/brief.md) |

## Coverage and closure

- Refusal and initial ownership/settings attribution → .1.
- Task authority/dependency/registry discovery, scope and changed readiness facts → .2.
- All-mode dispatch/resume integration and retained DAG/migration/coupled contracts → .3.
- Every parent acceptance item above and task-planner nuance is covered by the named children; their finite-risk rows specify positive/negative, lifecycle and unchanged-state evidence. Their union retains all parent plan refs.
- Shared ownership follows the explicit outputs in the child table; later children consume the earlier documented semantics. Shared paths are intentionally sequential, with no independent competing schema/identity owners.
- Integration closure: `T-001.3` owns composed parent proof and required wiring, including earlier child fixtures. It is an ordinary executable child, not a special parent implementation or review stage.
- Each leaf fits the active sizing policy. Required broader gate is owned by the integration/correction implementer after targeted/owning pass; fresh reviewer checks distinct probes/freshness. T-007 owns extension-wide final composition.
- No current SDD contract registry exists. Expected deltas are shipped source behavior/handoffs/assets, not premature registry entries; retain consumer optional-registry policy where applicable.
- Q-001 continues to gate live/real-host execution and behavior proof. Q-002/Q-003 are unresolved owner choices not used to change this package's consequences.

## Handoff

Implement dependency-ready executable leaves only. Never hand this composite parent to bounded-task-implementer. Parent completion requires every child implementation and immediate fresh independent acceptance plus the final integration child's closure. Pending mandatory evidence is not completion. Use `docs/tasks/index.json` for structural lookup; it is not a runtime status ledger.
