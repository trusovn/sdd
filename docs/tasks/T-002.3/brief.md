# Task Brief: `T-002.3` — Integrate evidence routes across execution modes

Status: `ready`
Task kind: `executable`
Profile: `guided` — native source/fixture delivery within PERSONAL_FLOW, with explicit lifecycle/boundary evidence.

```yaml
agent_tier: standard
reasoning: medium
review: immediate
budget: 10 calls / 25 min / focused authority and owned consumers
```

## Execution sizing

- Sizing policy: `default@1`, `.agents/skills/task-implementation-flow/task-brief-designer/references/task-sizing.yaml`.
- Estimated agent calls: 10; estimated implementation duration: 25 minutes; estimate confidence: medium.
- Intended execution pair: `standard/medium`; policy result: `fits`; triggered limits: none; decomposition override: none.
- Includes focused discovery, source edits, owned fixture/rubric work and implementation verification. Excludes separate preflight/reviews/registry reconciliation/controller work and waits for live authorization. Authorized live work exceeding this envelope returns for re-sizing; the soft budget is a checkpoint.

## Readiness route

`implementer self-preflight` — confirm scoped paths/dependency outputs, dirty ownership, current commands and task-local observation mechanics before changes. This brief does not certify current executability or completed dependencies.

## Verification-design recommendation

inline. Advisory before implementation.

## Outcome

Integrate evidence routes across execution modes, satisfying the criteria below. Enables `T-002` / `CAP-002`: Every work type uses meaningful oracles and an honest route across sequential, team, workflow and shipped author roles.

## Direction trace

- Direction contribution: `docs/direction-implementation-extension.md` Scope, Normal/Recovery/Must stop and Contract for technical planning; `docs/project-charter.md` mission/constraints.
- User-observable effect: Shipped instructions and owning fixtures specify integrate evidence routes across execution modes. Integration into T-002 enables: Every work type uses meaningful oracles and an honest route across sequential, team, workflow and shipped author roles.
- Why now: planned `T-002` ordering/dependencies in `docs/task-map.json`; downstream consumers need these outputs before they can compose.
- Direction decisions used: existing SDD extension, thoroughness and preserved requirements/ownership/review/merge boundaries. Supporting priority order/demonstration remain unresolved. Per review N-001, exact approval labels are uncorroborated; these are compatible delegated technical choices.
- New direction decisions required: `None`

## Authority and scope

- Authority: `docs/project-plan.md` §§4–11 and `T-002` handoff; `docs/task-map.json` `T-002`; `docs/project-plan-review.md` ACCEPT (N-001 retained); `IMPLEMENT-EXTENSION-PLAN.md` §2 / rows 2 and 4, superseded by the plan where record/fallback semantics conflict.
- Repository root: `/Users/mtrusov/work/skill-sources/sdd`.
- Dependencies: `T-002.2`. Composite dependencies require all leaves/integration and fresh acceptance, not just source-path existence.
- Allowed changes: `skills/implement/SKILL.md`, route selection/dispatch/result consumers in `skills/implement/references/tdd-loop.md`, `team-exec.md`, `workflow-exec.md`; owning route fixtures and coverage entries.
- Read-only context: `AGENTS.md`, `CONTRIBUTING.md`, cited direction/charter/plan, `docs/ai-foundation.md`, `evals/README.md` and direct named source consumers. Shipped `skills/`/`agents/` are the deliverable; development `.agents/skills/` stays untouched.
- Out of scope: other slices beyond owned links/consumers, master plan/map/review edits, foundation repair, new skills/agents/settings/task systems/registry/shared harness, installs/cleanup/merge. Preserve migration/DAG/settings/commit authority and owner work.
- Unresolved facts: exact current mechanics go to self-preflight. Q-001 live/model/real-host authorization, Q-002 demonstration and Q-003 ranking remain owner decisions; no current consequence depends on resolving Q-002/003.

## Consumes, produces and contract placement

- Parent flows: `FLOW-002`, `FLOW-004`; relevant stable refs: `ART-004`, `ART-005`, `ART-006`, `ART-011`, `IF-002`, `INV-001`, `INV-003`, `INV-004`, `INV-009`.
- Consumes: `ART-004`, `ART-005`, `ART-006` from their existing source or dependency owners; pre-existing consumer authority may exist before this extension. Optional registry inputs are conditional.
- Produces/preserves: `ART-005`, `ART-006`, `ART-011`; Own T-002 integration: IF-002 route and author handoff compose with readiness in sequential/team/workflow, keeping existing settings/DAG authority.
- Share changed literals/schema/identity and fixture paths in the implementation handoff. Later tasks consume named outputs through source authorities; no inferred private implementation layout or future registry entries.

## Work and acceptance criteria

Implement only this behavioral boundary, update its actual cross-file consumers together, and include its focused fixture/prompt/rubric assets in the same slice.

- **AC-01:** Each mode selects/consumes the route rather than always launching a failing-test-only pipeline; explicit tdd:false remains visible and baseline/content routes preserve required evidence.
- **AC-02:** Combined T-002 evidence traces already-satisfied vs weak initial GREEN, BAD-red repair, refactor baseline, content-not-applicable, unavailable check and restored fault through author/consumer handoff.
- **AC-03:** Source/parser parity passes with no orphan literal/schema consumers; actual headless and real-host evidence are distinguished, and any unexecuted route behavior remains explicitly unverified.

### Finite-risk coverage contract

Row IDs remain stable across corrections; carry each forward as pass/fail/blocked/unchecked for current bytes. Distinct reviewer probes corroborate implementation evidence rather than replacing it.

| Invariant | Material dimensions/cases | Decisive oracle/boundary | Implementation evidence | Independent review probe | Gate owner |
|---|---|---|---|---|---|
| T-002.3-R-01 / INV-003, INV-004 | Sequential/team/workflow; selected evidence routes; tdd on/off; restored controlled fault. | End-to-end handoff includes approved boundary and exact route evidence, without forced RED for nonbehavioral/refactor work. | Reuse .1/.2 fixtures, inspect all schema/literal consumers and exercise selected cases only under Q-001. | Trace the same existing-behavior route through another mode and check no author result is reinterpreted as weak test. | Implementer: targeted/owning, then broader; fresh reviewer: distinct corroboration on current bytes. |

## Verification

Decisive task evidence: T-002 route plus author result integration; mode-source comparison leaves actual team/workflow execution explicitly unverified until authorized.

- Prepare the finite fixtures/rubrics with this slice; establish old/faulty rejection before edits when authorized/feasible, otherwise report unexecuted fail-first evidence. Content checks on Markdown do not prove model behavior.
- Local source gate first per plan: `python3 scripts/validate_plugin.py`; then focused affected literal/schema/fixture inspection. Targeted behavior evidence precedes owning checks and required broader gates; stop at decisive failure absent a distinct diagnostic purpose.
- Live: `./evals/run.sh <owning-scenario>`, recording selected scenario/commands/results. Q-001 must authorize scenario set, model/runtime and budget. Fake harness checks prove mechanics only; real parallel/interactive claims need separately authorized host smoke.
- Broader gate owner: implementing/correction agent after targeted fixes/pass, once on completed source scope. Fresh acceptance reviewer corroborates aggregate freshness and distinct probes; repeat only for new changes/failures/concerns. T-007 owns extension-wide integration.
- Existing observation seams are believed sufficient. Self-preflight confirms task-local mechanics; capture exact index/worktree facts before eval runner staging normalization. Missing feasibility that changes scope/shared infrastructure returns to prerequisite brief design. No harness repair is authorized here.
- Unexecuted required behavior/runtime evidence stays pending/unchecked with next owner; source readiness/local completion cannot close that obligation. Preserve process, parse and rubric distinctions from `docs/ai-foundation.md`.

## Expected contract impact

- Plan refs: Preserve existing input authority for `ART-004`, `ART-005`, `ART-006`; materialize/change owned output semantics for `ART-005`, `ART-006`, `ART-011` as defined above. Preserve constraints `INV-001`, `INV-003`, `INV-004`, `INV-009`; implement this leaf's named portion of `IF-002`. Runtime records remain outputs of the shipped workflow, not records fabricated during source delivery.
- Current dependencies: cited shipped authorities/foundation seams; no SDD `docs/contracts` registry/policy exists. Consumer registry applicability is conditional; create no SDD registry entries.
- Durable delta: Own T-002 integration: IF-002 route and author handoff compose with readiness in sequential/team/workflow, keeping existing settings/DAG authority. Handoff names actual surfaces/IDs for downstream lookup; expected impact is not implemented proof.

## Stops and handoff

- Stop for ambiguous authority, direction conflict, inseparable user-work overlap, missing required permission/decisive evidence or scope/shared-infrastructure expansion; name the owner and smallest next action. Budget overrun is a re-sizing checkpoint, not permission to weaken checks.
- Preserve all existing staged/unstaged/untracked work and separately attribute only owned changes. No task status/runtime ledger/master-plan edits are authorized by brief design.
- Next action: guided implementation of this dependency-ready leaf after implementer self-preflight; optional separate verification design may run first when recommended.
- Required follow-on: immediately after implementation or correction, hand completed bytes and AC/finite-row evidence to a fresh independent acceptance reviewer. Same-session author self-review is not acceptance. Retain skipped stronger evidence and residual risk; required pending obligations cannot become ACCEPT proof.
