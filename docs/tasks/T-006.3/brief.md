# Task Brief: `T-006.3` — Preserve repeated and halted history with honest handoff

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

separate — repeated allocation and persistence/placement failure can corrupt prior history or falsely undo task closure. Advisory before implementation.

## Outcome

Preserve repeated and halted history with honest handoff, satisfying the criteria below. Enables `T-006` / `CAP-006`: Recordable runs persist attributable observations with policy-correct identity and explicit independent feature-review handoff.

## Direction trace

- Direction contribution: `docs/direction-implementation-extension.md` Scope, Normal/Recovery/Must stop and Contract for technical planning; `docs/project-charter.md` mission/constraints.
- User-observable effect: Shipped instructions and owning fixtures specify preserve repeated and halted history with honest handoff. Integration into T-006 enables: Recordable runs persist attributable observations with policy-correct identity and explicit independent feature-review handoff.
- Why now: planned `T-006` ordering/dependencies in `docs/task-map.json`; downstream consumers need these outputs before they can compose.
- Direction decisions used: existing SDD extension, thoroughness and preserved requirements/ownership/review/merge boundaries. Supporting priority order/demonstration remain unresolved. Per review N-001, exact approval labels are uncorroborated; these are compatible delegated technical choices.
- New direction decisions required: `None`

## Authority and scope

- Authority: `docs/project-plan.md` §§4–11 and `T-006` handoff; `docs/task-map.json` `T-006`; `docs/project-plan-review.md` ACCEPT (N-001 retained); `IMPLEMENT-EXTENSION-PLAN.md` §7 plus plan refusal/write-failure resolutions; rows 3 and 4, superseded by the plan where record/fallback semantics conflict.
- Repository root: `/Users/mtrusov/work/skill-sources/sdd`.
- Dependencies: `T-006.2`. Composite dependencies require all leaves/integration and fresh acceptance, not just source-path existence.
- Allowed changes: Record allocation/failure/handoff rules in template/procedure from .1, engine/TDD/team/workflow final summaries and correction/escalation links; repeated/refusal/write-failure fixtures and coverage entries.
- Read-only context: `AGENTS.md`, `CONTRIBUTING.md`, cited direction/charter/plan, `docs/ai-foundation.md`, `evals/README.md` and direct named source consumers. Shipped `skills/`/`agents/` are the deliverable; development `.agents/skills/` stays untouched.
- Out of scope: other slices beyond owned links/consumers, master plan/map/review edits, foundation repair, new skills/agents/settings/task systems/registry/shared harness, installs/cleanup/merge. Preserve migration/DAG/settings/commit authority and owner work.
- Unresolved facts: exact current mechanics go to self-preflight. Q-001 live/model/real-host authorization, Q-002 demonstration and Q-003 ranking remain owner decisions; no current consequence depends on resolving Q-002/003.

## Consumes, produces and contract placement

- Parent flows: `FLOW-003`, `FLOW-004`, `FLOW-002`, `FLOW-005`; relevant stable refs: `ART-005`, `ART-006`, `ART-007`, `ART-009`, `ART-010`, `ART-011`, `IF-006`, `IF-007`, `IF-008`, `INV-002`, `INV-005`, `INV-006`, `INV-008`, `INV-009`, `INV-010`, `INV-011`.
- Consumes: `ART-005`, `ART-006`, `ART-007`, `ART-009` from their existing source or dependency owners; pre-existing consumer authority may exist before this extension. Optional registry inputs are conditional.
- Produces/preserves: `ART-005`, `ART-006`, `ART-009`, `ART-010`, `ART-011`; Own IF-007 history lifecycle/handoff and T-006 composition: one safely recordable snapshot per serial invocation, preserving prior records and valid task closure.
- Share changed literals/schema/identity and fixture paths in the implementation handoff. Later tasks consume named outputs through source authorities; no inferred private implementation layout or future registry entries.

## Work and acceptance criteria

Implement only this behavioral boundary, update its actual cross-file consumers together, and include its focused fixture/prompt/rubric assets in the same slice.

- **AC-01:** First safely recordable invocation allocates a new run-NNN record; next invocation allocates a distinct one and leaves prior bytes unchanged, without cross-feature index or concurrent feature-invocation support.
- **AC-02:** Early input refusal writes no record; safe halted invocation records partial observed facts under .2 placement rule. Unsafe path/ownership or record write/placement failure leaves a named pending history obligation with owner, never a fabricated normal completion.
- **AC-03:** Already valid committed task/tracker closure survives record failure; failure does not trigger rollback/amend of closed code. Final handoff names record delta/path, evidence limits, remaining obligations and independent whole-feature review in fresh context.
- **AC-04:** Compose schema/identity/policy, refusal, repeated invocation, safe halt and failed persistence oracles; updater/history observations never become acceptance or requirements authority.

### Finite-risk coverage contract

Row IDs remain stable across corrections; carry each forward as pass/fail/blocked/unchecked for current bytes. Distinct reviewer probes corroborate implementation evidence rather than replacing it.

| Invariant | Material dimensions/cases | Decisive oracle/boundary | Implementation evidence | Independent review probe | Gate owner |
|---|---|---|---|---|---|
| T-006.3-R-01 / INV-010 | First run then next run; prior records; early hard refusal; safely halted run; unsafe history path/ownership. | Distinct new record paths and exact prior bytes; refusal has no history writes; unsafe case names pending owner. | Repeated-invocation/refusal/halt fixtures with before/after record byte inventory. | Independently hash prior records after next invocation and inspect early refusal lacks even settings/history artifact. | Implementer: targeted/owning, then broader; fresh reviewer: distinct corroboration on current bytes. |
| T-006.3-R-02 / INV-010, INV-011 | Write failure; placement/commit failure; valid prior closure; pending final review. | Actual code history/status remain valid and handoff distinguishes task closure from pending run history/review. | Persistence failure fixture and full T-006 policy reuse; no automatic retry or destructive rollback. | Make history persistence unavailable after valid closure and inspect truthful pending outcome plus independent review next action. | Implementer: targeted/owning, then broader; fresh reviewer: distinct corroboration on current bytes. |

## Verification

Decisive task evidence: T-006 complete record lifecycle and existing commit-policy evidence. Source/static and fake tests remain separate from live run/history claims.

- Prepare the finite fixtures/rubrics with this slice; establish old/faulty rejection before edits when authorized/feasible, otherwise report unexecuted fail-first evidence. Content checks on Markdown do not prove model behavior.
- Local source gate first per plan: `python3 scripts/validate_plugin.py`; then focused affected literal/schema/fixture inspection. Targeted behavior evidence precedes owning checks and required broader gates; stop at decisive failure absent a distinct diagnostic purpose.
- Live: `./evals/run.sh <owning-scenario>`, recording selected scenario/commands/results. Q-001 must authorize scenario set, model/runtime and budget. Fake harness checks prove mechanics only; real parallel/interactive claims need separately authorized host smoke.
- Broader gate owner: implementing/correction agent after targeted fixes/pass, once on completed source scope. Fresh acceptance reviewer corroborates aggregate freshness and distinct probes; repeat only for new changes/failures/concerns. T-007 owns extension-wide integration.
- Existing observation seams are believed sufficient. Self-preflight confirms task-local mechanics; capture exact index/worktree facts before eval runner staging normalization. Missing feasibility that changes scope/shared infrastructure returns to prerequisite brief design. No harness repair is authorized here.
- Unexecuted required behavior/runtime evidence stays pending/unchecked with next owner; source readiness/local completion cannot close that obligation. Preserve process, parse and rubric distinctions from `docs/ai-foundation.md`.

## Expected contract impact

- Plan refs: Preserve existing input authority for `ART-005`, `ART-006`, `ART-007`, `ART-009`; materialize/change owned output semantics for `ART-005`, `ART-006`, `ART-009`, `ART-010`, `ART-011` as defined above. Preserve constraints `INV-002`, `INV-005`, `INV-006`, `INV-008`, `INV-009`, `INV-010`, `INV-011`; implement this leaf's named portion of `IF-006`, `IF-007`, `IF-008`. Runtime records remain outputs of the shipped workflow, not records fabricated during source delivery.
- Current dependencies: cited shipped authorities/foundation seams; no SDD `docs/contracts` registry/policy exists. Consumer registry applicability is conditional; create no SDD registry entries.
- Durable delta: Own IF-007 history lifecycle/handoff and T-006 composition: one safely recordable snapshot per serial invocation, preserving prior records and valid task closure. Handoff names actual surfaces/IDs for downstream lookup; expected impact is not implemented proof.

## Stops and handoff

- Stop for ambiguous authority, direction conflict, inseparable user-work overlap, missing required permission/decisive evidence or scope/shared-infrastructure expansion; name the owner and smallest next action. Budget overrun is a re-sizing checkpoint, not permission to weaken checks.
- Preserve all existing staged/unstaged/untracked work and separately attribute only owned changes. No task status/runtime ledger/master-plan edits are authorized by brief design.
- Next action: guided implementation of this dependency-ready leaf after implementer self-preflight; optional separate verification design may run first when recommended.
- Required follow-on: immediately after implementation or correction, hand completed bytes and AC/finite-row evidence to a fresh independent acceptance reviewer. Same-session author self-review is not acceptance. Retain skipped stronger evidence and residual risk; required pending obligations cannot become ACCEPT proof.
