# Task Brief: `T-001.2` — Resolve bounded task readiness and rechecks

Status: `ready`
Task kind: `executable`
Profile: `guided` — native source/fixture delivery within PERSONAL_FLOW, with explicit lifecycle/boundary evidence.

```yaml
agent_tier: standard
reasoning: medium
review: immediate
budget: 13 calls / 35 min / focused authority and owned consumers
```

## Execution sizing

- Sizing policy: `default@1`, `.agents/skills/task-implementation-flow/task-brief-designer/references/task-sizing.yaml`.
- Estimated agent calls: 13; estimated implementation duration: 35 minutes; estimate confidence: medium.
- Intended execution pair: `standard/medium`; policy result: `fits`; triggered limits: none; decomposition override: none.
- Includes focused discovery, source edits, owned fixture/rubric work and implementation verification. Excludes separate preflight/reviews/registry reconciliation/controller work and waits for live authorization. Authorized live work exceeding this envelope returns for re-sizing; the soft budget is a checkpoint.

## Readiness route

`implementer self-preflight` — confirm scoped paths/dependency outputs, dirty ownership, current commands and task-local observation mechanics before changes. This brief does not certify current executability or completed dependencies.

## Verification-design recommendation

separate — stale readiness, conditional registry and executable-vs-release rows require a focused lifecycle oracle. Advisory before implementation.

## Outcome

Resolve bounded task readiness and rechecks, satisfying the criteria below. Enables `T-001` / `CAP-001`: Invocations and resumptions establish safe attribution and required authority before dispatch or mutation.

## Direction trace

- Direction contribution: `docs/direction-implementation-extension.md` Scope, Normal/Recovery/Must stop and Contract for technical planning; `docs/project-charter.md` mission/constraints.
- User-observable effect: Shipped instructions and owning fixtures specify resolve bounded task readiness and rechecks. Integration into T-001 enables: Invocations and resumptions establish safe attribution and required authority before dispatch or mutation.
- Why now: planned `T-001` ordering/dependencies in `docs/task-map.json`; downstream consumers need these outputs before they can compose.
- Direction decisions used: existing SDD extension, thoroughness and preserved requirements/ownership/review/merge boundaries. Supporting priority order/demonstration remain unresolved. Per review N-001, exact approval labels are uncorroborated; these are compatible delegated technical choices.
- New direction decisions required: `None`

## Authority and scope

- Authority: `docs/project-plan.md` §§4–11 and `T-001` handoff; `docs/task-map.json` `T-001`; `docs/project-plan-review.md` ACCEPT (N-001 retained); `IMPLEMENT-EXTENSION-PLAN.md` §1 / change-map row 1, superseded by the plan where record/fallback semantics conflict.
- Repository root: `/Users/mtrusov/work/skill-sources/sdd`.
- Dependencies: `T-001.1`. Composite dependencies require all leaves/integration and fresh acceptance, not just source-path existence.
- Allowed changes: `skills/implement/references/readiness.md`, `inputs.md`, narrowly scoped SELECT/readiness links in `tdd-loop.md`, and engine readiness calls in `skills/implement/SKILL.md`; owning readiness/resume scenarios and coverage entries.
- Read-only context: `AGENTS.md`, `CONTRIBUTING.md`, cited direction/charter/plan, `docs/ai-foundation.md`, `evals/README.md` and direct named source consumers. Shipped `skills/`/`agents/` are the deliverable; development `.agents/skills/` stays untouched.
- Out of scope: other slices beyond owned links/consumers, master plan/map/review edits, foundation repair, new skills/agents/settings/task systems/registry/shared harness, installs/cleanup/merge. Preserve migration/DAG/settings/commit authority and owner work.
- Unresolved facts: exact current mechanics go to self-preflight. Q-001 live/model/real-host authorization, Q-002 demonstration and Q-003 ranking remain owner decisions; no current consequence depends on resolving Q-002/003.

## Consumes, produces and contract placement

- Parent flows: `FLOW-001`, `FLOW-004`; relevant stable refs: `ART-001`, `ART-003`, `ART-004`, `ART-008`, `ART-011`, `IF-001`, `IF-008`, `INV-001`, `INV-002`, `INV-004`, `INV-007`.
- Consumes: `ART-001`, `ART-003`, `ART-008` from their existing source or dependency owners; pre-existing consumer authority may exist before this extension. Optional registry inputs are conditional.
- Produces/preserves: `ART-003`, `ART-004`, `ART-011`; Own ART-004 task authority/scope/dependency/readiness disposition. Preserve existing command detection until T-003 supplies actual-capability replacement.
- Share changed literals/schema/identity and fixture paths in the implementation handoff. Later tasks consume named outputs through source authorities; no inferred private implementation layout or future registry entries.

## Work and acceptance criteria

Implement only this behavioral boundary, update its actual cross-file consumers together, and include its focused fixture/prompt/rubric assets in the same slice.

- **AC-01:** Read task-file authority first, cited fallback only for a concrete insufficiency/conflict; resolve scope, dependencies, permissions, required fixtures/helpers, approved observation boundary and required stages without adding requirements or new packets.
- **AC-02:** Assigned executable pre-release checks remain obligations; an unassigned executable pre-release row blocks. Rollout/residual/deferred rows retain named owner/timing rather than becoming fake TDD checks.
- **AC-03:** Use established current-state registry only for focused dependency discovery and explicitly scope permitted record/routing edits. No registry is not applicable; a missing required mechanism or feasibility that changes scope routes to its owner, without building infrastructure.
- **AC-04:** At task start and resume, recheck changed authority/scope/capability/ownership/dependency facts before dispatch. A first successful task followed by changed readiness cannot reuse stale ready state; give the blocker and next owner.

### Finite-risk coverage contract

Row IDs remain stable across corrections; carry each forward as pass/fail/blocked/unchecked for current bytes. Distinct reviewer probes corroborate implementation evidence rather than replacing it.

| Invariant | Material dimensions/cases | Decisive oracle/boundary | Implementation evidence | Independent review probe | Gate owner |
|---|---|---|---|---|---|
| T-001.2-R-01 / INV-001, INV-004 | Assigned/unassigned executable pre-release rows; post-release/residual/deferred rows; missing required permission/capability; authority conflict. | Readiness/dispatch and exact check-ID/owner dispositions at the task handoff boundary. | Fixture/rubric for a valid ready task and each distinct blocking/carry-forward category; no mocked replacement of required boundary. | Trace an unassigned row and unavailable permission through dispatch rejection; ensure no fabricated closure. | Implementer: targeted/owning, then broader; fresh reviewer: distinct corroboration on current bytes. |
| T-001.2-R-02 / INV-002, INV-007 | Established registry vs absent registry; first task/start then changed resume authority, scope, capability or ownership. | ART-004 contains scoped permitted paths and changed facts; second dispatch waits/rejects without losing prior owner/task bytes. | Resume and focused-discovery fixture inputs, using T-001.1 baseline contract. | Alter one readiness fact between occurrences and independently compare next-owner and preserved baseline. | Implementer: targeted/owning, then broader; fresh reviewer: distinct corroboration on current bytes. |

## Verification

Decisive task evidence: Readiness-block/resume fixtures and focused source consumer check. Current command syntax/capability paths are implementer self-preflight facts, not a reason to guess product authority.

- Prepare the finite fixtures/rubrics with this slice; establish old/faulty rejection before edits when authorized/feasible, otherwise report unexecuted fail-first evidence. Content checks on Markdown do not prove model behavior.
- Local source gate first per plan: `python3 scripts/validate_plugin.py`; then focused affected literal/schema/fixture inspection. Targeted behavior evidence precedes owning checks and required broader gates; stop at decisive failure absent a distinct diagnostic purpose.
- Live: `./evals/run.sh <owning-scenario>`, recording selected scenario/commands/results. Q-001 must authorize scenario set, model/runtime and budget. Fake harness checks prove mechanics only; real parallel/interactive claims need separately authorized host smoke.
- Broader gate owner: implementing/correction agent after targeted fixes/pass, once on completed source scope. Fresh acceptance reviewer corroborates aggregate freshness and distinct probes; repeat only for new changes/failures/concerns. T-007 owns extension-wide integration.
- Existing observation seams are believed sufficient. Self-preflight confirms task-local mechanics; capture exact index/worktree facts before eval runner staging normalization. Missing feasibility that changes scope/shared infrastructure returns to prerequisite brief design. No harness repair is authorized here.
- Unexecuted required behavior/runtime evidence stays pending/unchecked with next owner; source readiness/local completion cannot close that obligation. Preserve process, parse and rubric distinctions from `docs/ai-foundation.md`.

## Expected contract impact

- Plan refs: Preserve existing input authority for `ART-001`, `ART-003`, `ART-008`; materialize/change owned output semantics for `ART-003`, `ART-004`, `ART-011` as defined above. Preserve constraints `INV-001`, `INV-002`, `INV-004`, `INV-007`; implement this leaf's named portion of `IF-001`, `IF-008`. Runtime records remain outputs of the shipped workflow, not records fabricated during source delivery.
- Current dependencies: cited shipped authorities/foundation seams; no SDD `docs/contracts` registry/policy exists. Consumer registry applicability is conditional; create no SDD registry entries.
- Durable delta: Own ART-004 task authority/scope/dependency/readiness disposition. Preserve existing command detection until T-003 supplies actual-capability replacement. Handoff names actual surfaces/IDs for downstream lookup; expected impact is not implemented proof.

## Stops and handoff

- Stop for ambiguous authority, direction conflict, inseparable user-work overlap, missing required permission/decisive evidence or scope/shared-infrastructure expansion; name the owner and smallest next action. Budget overrun is a re-sizing checkpoint, not permission to weaken checks.
- Preserve all existing staged/unstaged/untracked work and separately attribute only owned changes. No task status/runtime ledger/master-plan edits are authorized by brief design.
- Next action: guided implementation of this dependency-ready leaf after implementer self-preflight; optional separate verification design may run first when recommended.
- Required follow-on: immediately after implementation or correction, hand completed bytes and AC/finite-row evidence to a fresh independent acceptance reviewer. Same-session author self-review is not acceptance. Retain skipped stronger evidence and residual risk; required pending obligations cannot become ACCEPT proof.
