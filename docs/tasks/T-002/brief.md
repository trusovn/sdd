# Task Brief: `T-002` — Deliver truthful evidence routes across author handoffs

Status: `decomposed`
Task kind: `composite`

## Outcome

Every work type uses meaningful oracles and an honest route across sequential, team, workflow and shipped author roles.

## Authority and scope

- Authority: `docs/project-plan.md` §§4–11/task `T-002` handoff notes; `docs/task-map.json` `T-002`; fresh `docs/project-plan-review.md` ACCEPT, with N-001 provenance qualification; `IMPLEMENT-EXTENSION-PLAN.md` §2 / rows 2 and 4, subject to plan's superseding decisions.
- Original scope (plan handoff; approval wording qualified by N-001): Source §2 and row 2/4 affected TDD/test-author/implementer/mode-result consumers. Change prose and structured dispositions together; keep tdd:false explicit and preserve authority-approved boundary, scenario IDs and finding/check references. Sensitivity faults restore before verification. Local exact literal/schema extensions are delegated as a coordinated producer/consumer change, not a new task format. Include paired initial-green and baseline fixtures.
- Stable refs: `CAP-002`, `FLOW-002`, `FLOW-004`, `ART-001`, `ART-004`, `ART-005`, `ART-006`, `ART-011`, `IF-002`, `INV-001`, `INV-003`, `INV-004`, `INV-009`.
- Original acceptance boundary: Immediate-green existing behavior and weak oracle take different justified paths; BAD red repairs harness; refactor/nonbehavioral work has baseline/not-applicable evidence; all literal/schema consumers preserve these meanings.
- Out of scope: other slices, new settings/agents/skills/requirements systems/registry/shared harness, upstream planning changes, automatic merge and unauthorized live/runtime checks. Preserve staged owner work and all unchanged engine authorities.

## Direction trace

- Direction contribution: `docs/direction-implementation-extension.md` Scope, Normal/Recovery/Must stop and Contract for technical planning; `docs/project-charter.md` mission/constraints.
- User-observable effect: Every work type uses meaningful oracles and an honest route across sequential, team, workflow and shipped author roles.
- Why now: planned `T-002` ordering/dependencies in `docs/task-map.json`; downstream consumers need these outputs before they can compose.
- Direction decisions used: existing SDD extension, thoroughness and preserved requirements/ownership/review/merge boundaries. Supporting priority order/demonstration remain unresolved. Per review N-001, exact approval labels are uncorroborated; these are compatible delegated technical choices.
- New direction decisions required: `None`

## Execution sizing

- Sizing policy: `default@1`, project-local `references/task-sizing.yaml` in task-brief-designer.
- Original estimated agent calls: 27; original estimated implementation duration: 70 minutes; estimate confidence: medium.
- Original required execution profile: `strong/medium`; triggered decomposition rules: max_agent_calls, max_duration_minutes.
- Estimates count implementation discovery/source edits/owned fixtures/verification, excluding separate stage/reviewer/controller work. Children are independently sized; no unsplittable override is used.

## Decomposition

| Child | Responsibility / owned output | Depends on | Brief |
|---|---|---|---|
| `T-002.1` | Define meaningful evidence route selection; Own IF-002 canonical route semantics and ART-005 route/reason/scenario evidence; agents/mode handoffs consume them next. | `T-001` | [T-002.1](../T-002.1/brief.md) |
| `T-002.2` | Align author roles and parsed handoffs; Own coherent author-produced and parsed ART-005 handoff contract for IF-002. Exact extensions are delegated but every producer/consumer changes in this slice. | `T-002.1` | [T-002.2](../T-002.2/brief.md) |
| `T-002.3` | Integrate evidence routes across execution modes; Own T-002 integration: IF-002 route and author handoff compose with readiness in sequential/team/workflow, keeping existing settings/DAG authority. | `T-002.2` | [T-002.3](../T-002.3/brief.md) |

## Coverage and closure

- Scenario map and all meaningful evidence routes/fault restoration → .1.
- Shipped authors and exact prose/schema producer-consumer handoffs → .2.
- Mode route integration, tdd opt-out visibility and composed fixtures → .3.
- Every parent acceptance item above and task-planner nuance is covered by the named children; their finite-risk rows specify positive/negative, lifecycle and unchanged-state evidence. Their union retains all parent plan refs.
- Shared ownership follows the explicit outputs in the child table; later children consume the earlier documented semantics. Shared paths are intentionally sequential, with no independent competing schema/identity owners.
- Integration closure: `T-002.3` owns composed parent proof and required wiring, including earlier child fixtures. It is an ordinary executable child, not a special parent implementation or review stage.
- Each leaf fits the active sizing policy. Required broader gate is owned by the integration/correction implementer after targeted/owning pass; fresh reviewer checks distinct probes/freshness. T-007 owns extension-wide final composition.
- No current SDD contract registry exists. Expected deltas are shipped source behavior/handoffs/assets, not premature registry entries; retain consumer optional-registry policy where applicable.
- Q-001 continues to gate live/real-host execution and behavior proof. Q-002/Q-003 are unresolved owner choices not used to change this package's consequences.

## Handoff

Implement dependency-ready executable leaves only. Never hand this composite parent to bounded-task-implementer. Parent completion requires every child implementation and immediate fresh independent acceptance plus the final integration child's closure. Pending mandatory evidence is not completion. Use `docs/tasks/index.json` for structural lookup; it is not a runtime status ledger.
