# Task Brief: `T-001.1` — Establish ownership before settings mutation

Status: `ready`
Task kind: `executable`
Profile: `guided` — native source/fixture delivery within PERSONAL_FLOW, with explicit lifecycle/boundary evidence.

```yaml
agent_tier: standard
reasoning: medium
review: immediate
budget: 12 calls / 30 min / focused authority and owned consumers
```

## Execution sizing

- Sizing policy: `default@1`, `.agents/skills/task-implementation-flow/task-brief-designer/references/task-sizing.yaml`.
- Estimated agent calls: 12; estimated implementation duration: 30 minutes; estimate confidence: medium.
- Intended execution pair: `standard/medium`; policy result: `fits`; triggered limits: none; decomposition override: none.
- Includes focused discovery, source edits, owned fixture/rubric work and implementation verification. Excludes separate preflight/reviews/registry reconciliation/controller work and waits for live authorization. Authorized live work exceeding this envelope returns for re-sizing; the soft budget is a checkpoint.

## Readiness route

`implementer self-preflight` — confirm scoped paths/dependency outputs, dirty ownership, current commands and task-local observation mechanics before changes. This brief does not certify current executability or completed dependencies.

## Verification-design recommendation

separate — exact index/worktree attribution and refusal ordering admit plausible false-positive fixtures. Advisory before implementation.

## Outcome

Establish ownership before settings mutation, satisfying the criteria below. Enables `T-001` / `CAP-001`: Invocations and resumptions establish safe attribution and required authority before dispatch or mutation.

## Direction trace

- Direction contribution: `docs/direction-implementation-extension.md` Scope, Normal/Recovery/Must stop and Contract for technical planning; `docs/project-charter.md` mission/constraints.
- User-observable effect: Shipped instructions and owning fixtures specify establish ownership before settings mutation. Integration into T-001 enables: Invocations and resumptions establish safe attribution and required authority before dispatch or mutation.
- Why now: planned `T-001` ordering/dependencies in `docs/task-map.json`; downstream consumers need these outputs before they can compose.
- Direction decisions used: existing SDD extension, thoroughness and preserved requirements/ownership/review/merge boundaries. Supporting priority order/demonstration remain unresolved. Per review N-001, exact approval labels are uncorroborated; these are compatible delegated technical choices.
- New direction decisions required: `None`

## Authority and scope

- Authority: `docs/project-plan.md` §§4–11 and `T-001` handoff; `docs/task-map.json` `T-001`; `docs/project-plan-review.md` ACCEPT (N-001 retained); `IMPLEMENT-EXTENSION-PLAN.md` §1 / change-map row 1, superseded by the plan where record/fallback semantics conflict.
- Repository root: `/Users/mtrusov/work/skill-sources/sdd`.
- Dependencies: none. Composite dependencies require all leaves/integration and fresh acceptance, not just source-path existence.
- Allowed changes: `skills/implement/SKILL.md`, `skills/implement/references/inputs.md`, new `skills/implement/references/readiness.md`; focused refusal/ownership scenario assets under `evals/scenarios/` and their `evals/README.md` entries.
- Read-only context: `AGENTS.md`, `CONTRIBUTING.md`, cited direction/charter/plan, `docs/ai-foundation.md`, `evals/README.md` and direct named source consumers. Shipped `skills/`/`agents/` are the deliverable; development `.agents/skills/` stays untouched.
- Out of scope: other slices beyond owned links/consumers, master plan/map/review edits, foundation repair, new skills/agents/settings/task systems/registry/shared harness, installs/cleanup/merge. Preserve migration/DAG/settings/commit authority and owner work.
- Unresolved facts: exact current mechanics go to self-preflight. Q-001 live/model/real-host authorization, Q-002 demonstration and Q-003 ranking remain owner decisions; no current consequence depends on resolving Q-002/003.

## Consumes, produces and contract placement

- Parent flows: `FLOW-001`, `FLOW-004`; relevant stable refs: `ART-001`, `ART-002`, `ART-003`, `ART-006`, `ART-011`, `IF-001`, `INV-001`, `INV-002`, `INV-010`.
- Consumes: `ART-001`, `ART-002`, `ART-003`, `ART-006` from their existing source or dependency owners; pre-existing consumer authority may exist before this extension. Optional registry inputs are conditional.
- Produces/preserves: `ART-003`, `ART-006`, `ART-011`; Own ART-003 invocation/task-start capture and the validation/ownership/settings ordering of IF-001; later readiness and recovery consume it.
- Share changed literals/schema/identity and fixture paths in the implementation handoff. Later tasks consume named outputs through source authorities; no inferred private implementation layout or future registry entries.

## Work and acceptance criteria

Implement only this behavioral boundary, update its actual cross-file consumers together, and include its focused fixture/prompt/rubric assets in the same slice.

- **AC-01:** Missing/malformed task JSON, invalid IDs/dependency references/cycles and scaffold redirect terminate before settings, history, branch changes or other repository writes. Preserve the documented missing task-file legacy fallback; valid JSON without an inline brief is reported, not silently reconstructed from Markdown.
- **AC-02:** Capture branch/HEAD, staged and unstaged bytes and relevant untracked paths before the first mutation; distinguish initial owner work from later engine settings/.gitignore deltas. Existing settings are read without rewriting; absent settings use the unchanged canonical creation procedure.
- **AC-03:** Separable dirty work stays intact; inseparable overlap stops with a bounded ownership question. Capture each task-start baseline after earlier completed work, retaining the initial baseline rather than replacing its facts.

### Finite-risk coverage contract

Row IDs remain stable across corrections; carry each forward as pass/fail/blocked/unchecked for current bytes. Distinct reviewer probes corroborate implementation evidence rather than replacing it.

| Invariant | Material dimensions/cases | Decisive oracle/boundary | Implementation evidence | Independent review probe | Gate owner |
|---|---|---|---|---|---|
| T-001.1-R-01 / INV-001, INV-010 | Missing/malformed task JSON; invalid graph; scaffold input; missing task-file legacy fallback. | Invocation refusal/redirect and exact before/after tree/index/history; legacy fallback dispatch names its limitation. | Prepare rejecting fixtures/rubrics against current ordering; static source check plus authorized invocation evidence. | Independently inspect a malformed-input trace for any settings/history write; distinguish parse refusal from CLI failure. | Implementer: targeted/owning, then broader; fresh reviewer: distinct corroboration on current bytes. |
| T-001.1-R-02 / INV-002 | Clean or separable staged/unstaged/untracked work; settings absent/present; inseparable overlap; first task then next task. | Actual index entries, worktree/untracked bytes and branch/HEAD before settings and after dispatch; task-start baseline contains previous closed work. | Synthetic dirty setup records exact state before invocation and before harness diff collection; no new shared harness. | Compare original staged and unstaged content independently and check engine-created .gitignore attribution. | Implementer: targeted/owning, then broader; fresh reviewer: distinct corroboration on current bytes. |

## Verification

Decisive task evidence: Refusal and settings-order fixtures; exact initial/index/worktree/untracked comparisons must precede eval runner staging normalization. Source presence alone cannot prove preservation.

- Prepare the finite fixtures/rubrics with this slice; establish old/faulty rejection before edits when authorized/feasible, otherwise report unexecuted fail-first evidence. Content checks on Markdown do not prove model behavior.
- Local source gate first per plan: `python3 scripts/validate_plugin.py`; then focused affected literal/schema/fixture inspection. Targeted behavior evidence precedes owning checks and required broader gates; stop at decisive failure absent a distinct diagnostic purpose.
- Live: `./evals/run.sh <owning-scenario>`, recording selected scenario/commands/results. Q-001 must authorize scenario set, model/runtime and budget. Fake harness checks prove mechanics only; real parallel/interactive claims need separately authorized host smoke.
- Broader gate owner: implementing/correction agent after targeted fixes/pass, once on completed source scope. Fresh acceptance reviewer corroborates aggregate freshness and distinct probes; repeat only for new changes/failures/concerns. T-007 owns extension-wide integration.
- Existing observation seams are believed sufficient. Self-preflight confirms task-local mechanics; capture exact index/worktree facts before eval runner staging normalization. Missing feasibility that changes scope/shared infrastructure returns to prerequisite brief design. No harness repair is authorized here.
- Unexecuted required behavior/runtime evidence stays pending/unchecked with next owner; source readiness/local completion cannot close that obligation. Preserve process, parse and rubric distinctions from `docs/ai-foundation.md`.

## Expected contract impact

- Plan refs: Preserve existing input authority for `ART-001`, `ART-002`, `ART-003`, `ART-006`; materialize/change owned output semantics for `ART-003`, `ART-006`, `ART-011` as defined above. Preserve constraints `INV-001`, `INV-002`, `INV-010`; implement this leaf's named portion of `IF-001`. Runtime records remain outputs of the shipped workflow, not records fabricated during source delivery.
- Current dependencies: cited shipped authorities/foundation seams; no SDD `docs/contracts` registry/policy exists. Consumer registry applicability is conditional; create no SDD registry entries.
- Durable delta: Own ART-003 invocation/task-start capture and the validation/ownership/settings ordering of IF-001; later readiness and recovery consume it. Handoff names actual surfaces/IDs for downstream lookup; expected impact is not implemented proof.

## Stops and handoff

- Stop for ambiguous authority, direction conflict, inseparable user-work overlap, missing required permission/decisive evidence or scope/shared-infrastructure expansion; name the owner and smallest next action. Budget overrun is a re-sizing checkpoint, not permission to weaken checks.
- Preserve all existing staged/unstaged/untracked work and separately attribute only owned changes. No task status/runtime ledger/master-plan edits are authorized by brief design.
- Next action: guided implementation of this dependency-ready leaf after implementer self-preflight; optional separate verification design may run first when recommended.
- Required follow-on: immediately after implementation or correction, hand completed bytes and AC/finite-row evidence to a fresh independent acceptance reviewer. Same-session author self-review is not acceptance. Retain skipped stronger evidence and residual risk; required pending obligations cannot become ACCEPT proof.
