# Task Brief: `T-005` — Recover safely and correct invariants with provenance

Status: `decomposed`
Task kind: `composite`

## Outcome

Failures/resumptions preserve owner work and supplied review context, then correct and reverify affected bytes without weakening authority.

## Authority and scope

- Authority: `docs/project-plan.md` §§4–11/task `T-005` handoff notes; `docs/task-map.json` `T-005`; fresh `docs/project-plan-review.md` ACCEPT, with N-001 provenance qualification; `IMPLEMENT-EXTENSION-PLAN.md` §4/5 / rows 2, 3, 4, subject to plan's superseding decisions.
- Original scope (plan handoff; approval wording qualified by N-001): Source §4/5 and row 2/3/4 corrections/escalation/reviewer/mode handoffs. Keep existing halt/drop/retry settings and dependent blocking; do not silently split normative task contract to escape failure. Prior done tasks remain intact. Identify invariant siblings and first-change/next-occurrence cases, reviewer regressions first, broader gate owner explicit. Reference-only acceptance exception excludes production/test/executable bytes. Add mixed-ownership, incomplete-review and repeated-correction fixtures.
- Stable refs: `CAP-001`, `CAP-005`, `FLOW-004`, `FLOW-002`, `ART-001`, `ART-003`, `ART-004`, `ART-005`, `ART-006`, `ART-007`, `ART-008`, `ART-009`, `ART-011`, `IF-001`, `IF-003`, `IF-004`, `IF-005`, `IF-008`, `INV-001`, `INV-002`, `INV-004`, `INV-006`, `INV-007`, `INV-008`, `INV-009`.
- Original acceptance boundary: Dirty failed task restores only attributable task-start deltas; inseparable edits block with partial handoff; correction preserves all row IDs and repeats required review/sync on production changes.
- Out of scope: other slices, new settings/agents/skills/requirements systems/registry/shared harness, upstream planning changes, automatic merge and unauthorized live/runtime checks. Preserve staged owner work and all unchanged engine authorities.

## Direction trace

- Direction contribution: `docs/direction-implementation-extension.md` Scope, Normal/Recovery/Must stop and Contract for technical planning; `docs/project-charter.md` mission/constraints.
- User-observable effect: Failures/resumptions preserve owner work and supplied review context, then correct and reverify affected bytes without weakening authority.
- Why now: planned `T-005` ordering/dependencies in `docs/task-map.json`; downstream consumers need these outputs before they can compose.
- Direction decisions used: existing SDD extension, thoroughness and preserved requirements/ownership/review/merge boundaries. Supporting priority order/demonstration remain unresolved. Per review N-001, exact approval labels are uncorroborated; these are compatible delegated technical choices.
- New direction decisions required: `None`

## Execution sizing

- Sizing policy: `default@1`, project-local `references/task-sizing.yaml` in task-brief-designer.
- Original estimated agent calls: 24; original estimated implementation duration: 65 minutes; estimate confidence: medium.
- Original required execution profile: `strong/high`; triggered decomposition rules: max_agent_calls, max_duration_minutes, disallowed_execution_profiles (strong/high).
- Estimates count implementation discovery/source edits/owned fixtures/verification, excluding separate stage/reviewer/controller work. Children are independently sized; no unsplittable override is used.

## Decomposition

| Child | Responsibility / owned output | Depends on | Brief |
|---|---|---|---|
| `T-005.1` | Restore only attributable task-start changes; Own IF-008 restoration branch using ART-003 task-start attribution; preserves previous closed ART-009 state and supplies safe-stop facts to later history work. | `T-001`, `T-002`, `T-003`, `T-004` | [T-005.1](../T-005.1/brief.md) |
| `T-005.2` | Correct invariants with fresh review provenance; Own IF-008 invariant correction/provenance branch and T-005 integration with readiness, gates, independent review/registry and restoration. | `T-005.1` | [T-005.2](../T-005.2/brief.md) |

## Coverage and closure

- Task-start restoration, mixed ownership and halt/drop/dependent behavior → .1.
- Invariant/sibling correction, all row IDs, readiness and renewed reviews/sync/acceptance → .2, including integration with .1.
- Every parent acceptance item above and task-planner nuance is covered by the named children; their finite-risk rows specify positive/negative, lifecycle and unchanged-state evidence. Their union retains all parent plan refs.
- Shared ownership follows the explicit outputs in the child table; later children consume the earlier documented semantics. Shared paths are intentionally sequential, with no independent competing schema/identity owners.
- Integration closure: `T-005.2` owns composed parent proof and required wiring, including earlier child fixtures. It is an ordinary executable child, not a special parent implementation or review stage.
- Each leaf fits the active sizing policy. Required broader gate is owned by the integration/correction implementer after targeted/owning pass; fresh reviewer checks distinct probes/freshness. T-007 owns extension-wide final composition.
- No current SDD contract registry exists. Expected deltas are shipped source behavior/handoffs/assets, not premature registry entries; retain consumer optional-registry policy where applicable.
- Q-001 continues to gate live/real-host execution and behavior proof. Q-002/Q-003 are unresolved owner choices not used to change this package's consequences.

## Handoff

Implement dependency-ready executable leaves only. Never hand this composite parent to bounded-task-implementer. Parent completion requires every child implementation and immediate fresh independent acceptance plus the final integration child's closure. Pending mandatory evidence is not completion. Use `docs/tasks/index.json` for structural lookup; it is not a runtime status ledger.
