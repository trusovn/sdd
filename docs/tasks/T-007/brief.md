# Task Brief: `T-007` — Compose focused evaluation and coverage handoff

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

separate — cross-slice coverage and distinct live/runtime evidence require an aggregate oracle without relabeling fake results. Advisory before implementation.

## Outcome

Compose focused evaluation and coverage handoff, satisfying the criteria below. Enables `T-007` / `CAP-007`: The extension has focused observable scenarios and an honest integration evidence inventory for independent acceptance.

## Direction trace

- Direction contribution: `docs/direction-implementation-extension.md` Scope, Normal/Recovery/Must stop and Contract for technical planning; `docs/project-charter.md` mission/constraints.
- User-observable effect: Shipped instructions and owning fixtures specify compose focused evaluation and coverage handoff. Integration into T-007 enables: The extension has focused observable scenarios and an honest integration evidence inventory for independent acceptance.
- Why now: planned `T-007` ordering/dependencies in `docs/task-map.json`; downstream consumers need these outputs before they can compose.
- Direction decisions used: existing SDD extension, thoroughness and preserved requirements/ownership/review/merge boundaries. Supporting priority order/demonstration remain unresolved. Per review N-001, exact approval labels are uncorroborated; these are compatible delegated technical choices.
- New direction decisions required: `None`

## Authority and scope

- Authority: `docs/project-plan.md` §§4–11 and `T-007` handoff; `docs/task-map.json` `T-007`; `docs/project-plan-review.md` ACCEPT (N-001 retained); `IMPLEMENT-EXTENSION-PLAN.md` Verification/scenario table and row 6; plan §11/FLOW-006 and docs/ai-foundation.md, superseded by the plan where record/fallback semantics conflict.
- Repository root: `/Users/mtrusov/work/skill-sources/sdd`.
- Dependencies: `T-001`, `T-002`, `T-003`, `T-004`, `T-005`, `T-006`. Composite dependencies require all leaves/integration and fresh acceptance, not just source-path existence.
- Allowed changes: `evals/scenarios/` owning-slice fixture/prompt/rubric adjustments needed for composition and `evals/README.md` evidence/coverage handoff. Existing `evals/run.sh`, `validate_response.py`, tests and judge prompt are read-only reused seams; no new harness/infrastructure is authorized.
- Read-only context: `AGENTS.md`, `CONTRIBUTING.md`, cited direction/charter/plan, `docs/ai-foundation.md`, `evals/README.md` and direct named source consumers. Shipped `skills/`/`agents/` are the deliverable; development `.agents/skills/` stays untouched.
- Out of scope: other slices beyond owned links/consumers, master plan/map/review edits, foundation repair, new skills/agents/settings/task systems/registry/shared harness, installs/cleanup/merge. Preserve migration/DAG/settings/commit authority and owner work.
- Unresolved facts: exact current mechanics go to self-preflight. Q-001 live/model/real-host authorization, Q-002 demonstration and Q-003 ranking remain owner decisions; no current consequence depends on resolving Q-002/003.

## Consumes, produces and contract placement

- Parent flows: `FLOW-006`, `FLOW-001`, `FLOW-002`, `FLOW-003`, `FLOW-004`, `FLOW-005`; relevant stable refs: `ART-001`, `ART-004`, `ART-005`, `ART-006`, `ART-007`, `ART-009`, `ART-010`, `ART-011`, `ART-012`, `IF-001`, `IF-002`, `IF-003`, `IF-004`, `IF-005`, `IF-006`, `IF-007`, `IF-008`, `IF-009`, `INV-001`, `INV-002`, `INV-003`, `INV-004`, `INV-005`, `INV-006`, `INV-007`, `INV-008`, `INV-009`, `INV-010`, `INV-011`, `INV-012`.
- Consumes: `ART-001`, `ART-004`, `ART-005`, `ART-006`, `ART-007`, `ART-009`, `ART-010`, `ART-011` from their existing source or dependency owners; pre-existing consumer authority may exist before this extension. Optional registry inputs are conditional.
- Produces/preserves: `ART-006`, `ART-011`, `ART-012`; Own IF-009 final extension evidence inventory and ART-011/012 composition; consume preceding slices and identify exactly which behavior/runtime obligations remain unverified.
- Share changed literals/schema/identity and fixture paths in the implementation handoff. Later tasks consume named outputs through source authorities; no inferred private implementation layout or future registry entries.

## Work and acceptance criteria

Implement only this behavioral boundary, update its actual cross-file consumers together, and include its focused fixture/prompt/rubric assets in the same slice.

- **AC-01:** Reconcile owning-slice fixtures, source/literal/schema consumers and final combined plugin gate against every CAP/FLOW/IF/INV/T reference; reuse scenarios rather than defer all tests into this task or run a blanket benchmark.
- **AC-02:** Coverage inventory records exact source bytes, scenario/commands/results or explicit unexecuted disposition and next owner for readiness, routes, capability policy, recovery, review/registry, identity/history and combined integration. Structural PASS, fake mechanics, live rubric results and real-host smoke are distinct.
- **AC-03:** When Q-001 authorizes named live checks and runtime/budget, execute only that selected bounded set via existing seams; inspect actual disposable tree/history/evidence plus process/parse/valid-verdict results. Without authorization retain pending evidence/next owner, with no behavior PASS claim or paid call.
- **AC-04:** Malformed/missing result, nonzero process or valid FAIL never become success; keep diagnostics, synthetic data, no automatic retry and no owner-repo replay. Headless/model results do not prove actual team/workflow/interactive behavior; unexecuted smoke remains unverified.

### Finite-risk coverage contract

Row IDs remain stable across corrections; carry each forward as pass/fail/blocked/unchecked for current bytes. Distinct reviewer probes corroborate implementation evidence rather than replacing it.

| Invariant | Material dimensions/cases | Decisive oracle/boundary | Implementation evidence | Independent review probe | Gate owner |
|---|---|---|---|---|---|
| T-007-R-01 / INV-012 | Structural/offline fake/live/real-host/unexecuted evidence; worker process/parse failure; judge invalid/missing/valid FAIL or consistent PASS. | Runner exit/process statuses, validated evidence and actual rubric observations; evidence class explicitly retained. | Reuse established offline harness results; if modifying harness would be needed, stop for scope design rather than implicit repair. | Check a claimed behavior PASS against actual worker/judge process and output status; reject fake/structural substitution. | Implementer: targeted/owning, then broader; fresh reviewer: distinct corroboration on current bytes. |
| T-007-R-02 / INV-005, INV-007, INV-008 | Combined-tree and coupled lane; shared registry writes; mode source parity vs actual runtime; Q-001 unauthorized/unavailable/authorized checks. | Current integrated-byte evidence, authorized runtime sequencing or exact pending obligation and owner. | Reuse parent final-integration fixtures and final source gate; execute selected real-host smoke only under Q-001. | Reconstruct one pending closure or shared-write journey independently and confirm no unsupported parallel-runtime claim. | Implementer: targeted/owning, then broader; fresh reviewer: distinct corroboration on current bytes. |

## Verification

Decisive task evidence: Final combined source/fixture coverage inventory and canonical structural gate. Live execution is conditional on exact Q-001 authorization; keep source/fixture outcome useful while that evidence remains pending.

- Prepare the finite fixtures/rubrics with this slice; establish old/faulty rejection before edits when authorized/feasible, otherwise report unexecuted fail-first evidence. Content checks on Markdown do not prove model behavior.
- Local source gate first per plan: `python3 scripts/validate_plugin.py`; then focused affected literal/schema/fixture inspection. Targeted behavior evidence precedes owning checks and required broader gates; stop at decisive failure absent a distinct diagnostic purpose.
- Live: `./evals/run.sh <owning-scenario>`, recording selected scenario/commands/results. Q-001 must authorize scenario set, model/runtime and budget. Fake harness checks prove mechanics only; real parallel/interactive claims need separately authorized host smoke.
- Broader gate owner: implementing/correction agent after targeted fixes/pass, once on completed source scope. Fresh acceptance reviewer corroborates aggregate freshness and distinct probes; repeat only for new changes/failures/concerns. T-007 owns extension-wide integration.
- Existing observation seams are believed sufficient. Self-preflight confirms task-local mechanics; capture exact index/worktree facts before eval runner staging normalization. Missing feasibility that changes scope/shared infrastructure returns to prerequisite brief design. No harness repair is authorized here.
- Unexecuted required behavior/runtime evidence stays pending/unchecked with next owner; source readiness/local completion cannot close that obligation. Preserve process, parse and rubric distinctions from `docs/ai-foundation.md`.

## Expected contract impact

- Plan refs: Expected durable production-contract impact: none. Preserve `IF-001`, `IF-002`, `IF-003`, `IF-004`, `IF-005`, `IF-006`, `IF-007`, `IF-008`, `IF-009` / `INV-001`, `INV-002`, `INV-003`, `INV-004`, `INV-005`, `INV-006`, `INV-007`, `INV-008`, `INV-009`, `INV-010`, `INV-011`, `INV-012` through evidence checks; change ART-011 fixtures/coverage, preserve existing ART-012 process/validation semantics. This task composes proof, not source behavior.
- Current dependencies: cited shipped authorities/foundation seams; no SDD `docs/contracts` registry/policy exists. Consumer registry applicability is conditional; create no SDD registry entries.
- Durable delta: Own IF-009 final extension evidence inventory and ART-011/012 composition; consume preceding slices and identify exactly which behavior/runtime obligations remain unverified. Handoff names actual surfaces/IDs for downstream lookup; expected impact is not implemented proof.

## Stops and handoff

- Stop for ambiguous authority, direction conflict, inseparable user-work overlap, missing required permission/decisive evidence or scope/shared-infrastructure expansion; name the owner and smallest next action. Budget overrun is a re-sizing checkpoint, not permission to weaken checks.
- Preserve all existing staged/unstaged/untracked work and separately attribute only owned changes. No task status/runtime ledger/master-plan edits are authorized by brief design.
- Next action: guided implementation of this dependency-ready leaf after implementer self-preflight; optional separate verification design may run first when recommended.
- Required follow-on: immediately after implementation or correction, hand completed bytes and AC/finite-row evidence to a fresh independent acceptance reviewer. Same-session author self-review is not acceptance. Retain skipped stronger evidence and residual risk; required pending obligations cannot become ACCEPT proof.
