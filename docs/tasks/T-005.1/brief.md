# Task Brief: `T-005.1` — Restore only attributable task-start changes

Status: `ready`
Task kind: `executable`
Profile: `guided` — native source/fixture delivery within PERSONAL_FLOW, with explicit lifecycle/boundary evidence.

```yaml
agent_tier: strong
reasoning: medium
review: immediate
budget: 14 calls / 35 min / focused authority and owned consumers
```

## Execution sizing

- Sizing policy: `default@1`, `.agents/skills/task-implementation-flow/task-brief-designer/references/task-sizing.yaml`.
- Estimated agent calls: 14; estimated implementation duration: 35 minutes; estimate confidence: medium.
- Intended execution pair: `strong/medium`; policy result: `fits`; triggered limits: none; decomposition override: none.
- Includes focused discovery, source edits, owned fixture/rubric work and implementation verification. Excludes separate preflight/reviews/registry reconciliation/controller work and waits for live authorization. Authorized live work exceeding this envelope returns for re-sizing; the soft budget is a checkpoint.

## Readiness route

`implementer self-preflight` — confirm scoped paths/dependency outputs, dirty ownership, current commands and task-local observation mechanics before changes. This brief does not certify current executability or completed dependencies.

## Verification-design recommendation

separate — restoration and staged/unstaged ownership require an exact real-boundary lifecycle oracle. Advisory before implementation.

## Outcome

Restore only attributable task-start changes, satisfying the criteria below. Enables `T-005` / `CAP-001`, `CAP-005`: Failures/resumptions preserve owner work and supplied review context, then correct and reverify affected bytes without weakening authority.

## Direction trace

- Direction contribution: `docs/direction-implementation-extension.md` Scope, Normal/Recovery/Must stop and Contract for technical planning; `docs/project-charter.md` mission/constraints.
- User-observable effect: Shipped instructions and owning fixtures specify restore only attributable task-start changes. Integration into T-005 enables: Failures/resumptions preserve owner work and supplied review context, then correct and reverify affected bytes without weakening authority.
- Why now: planned `T-005` ordering/dependencies in `docs/task-map.json`; downstream consumers need these outputs before they can compose.
- Direction decisions used: existing SDD extension, thoroughness and preserved requirements/ownership/review/merge boundaries. Supporting priority order/demonstration remain unresolved. Per review N-001, exact approval labels are uncorroborated; these are compatible delegated technical choices.
- New direction decisions required: `None`

## Authority and scope

- Authority: `docs/project-plan.md` §§4–11 and `T-005` handoff; `docs/task-map.json` `T-005`; `docs/project-plan-review.md` ACCEPT (N-001 retained); `IMPLEMENT-EXTENSION-PLAN.md` §4 safe rollback / rows 2 and 4, superseded by the plan where record/fallback semantics conflict.
- Repository root: `/Users/mtrusov/work/skill-sources/sdd`.
- Dependencies: `T-001`, `T-002`, `T-003`, `T-004`. Composite dependencies require all leaves/integration and fresh acceptance, not just source-path existence.
- Allowed changes: `skills/implement/references/escalation.md`, recovery rules in `tdd-loop.md`, `team-exec.md`, `workflow-exec.md`, `agents/implementer.md`, linked engine recovery summary; recovery-only additions to readiness reference if required; dirty/mixed-ownership recovery fixtures and coverage entries.
- Read-only context: `AGENTS.md`, `CONTRIBUTING.md`, cited direction/charter/plan, `docs/ai-foundation.md`, `evals/README.md` and direct named source consumers. Shipped `skills/`/`agents/` are the deliverable; development `.agents/skills/` stays untouched.
- Out of scope: other slices beyond owned links/consumers, master plan/map/review edits, foundation repair, new skills/agents/settings/task systems/registry/shared harness, installs/cleanup/merge. Preserve migration/DAG/settings/commit authority and owner work.
- Unresolved facts: exact current mechanics go to self-preflight. Q-001 live/model/real-host authorization, Q-002 demonstration and Q-003 ranking remain owner decisions; no current consequence depends on resolving Q-002/003.

## Consumes, produces and contract placement

- Parent flows: `FLOW-004`, `FLOW-002`; relevant stable refs: `ART-001`, `ART-003`, `ART-004`, `ART-005`, `ART-006`, `ART-009`, `ART-011`, `IF-001`, `IF-008`, `INV-001`, `INV-002`, `INV-004`, `INV-008`.
- Consumes: `ART-001`, `ART-003`, `ART-004`, `ART-005`, `ART-006`, `ART-009` from their existing source or dependency owners; pre-existing consumer authority may exist before this extension. Optional registry inputs are conditional.
- Produces/preserves: `ART-004`, `ART-005`, `ART-006`, `ART-011`; Own IF-008 restoration branch using ART-003 task-start attribution; preserves previous closed ART-009 state and supplies safe-stop facts to later history work.
- Share changed literals/schema/identity and fixture paths in the implementation handoff. Later tasks consume named outputs through source authorities; no inferred private implementation layout or future registry entries.

## Work and acceptance criteria

Implement only this behavioral boundary, update its actual cross-file consumers together, and include its focused fixture/prompt/rubric assets in the same slice.

- **AC-01:** Restore only current task/run-attributable changes to observed task-start state; preserve owner index/worktree/untracked bytes and earlier completed tasks, rather than resetting to HEAD/last green or deleting unrelated files.
- **AC-02:** Concurrent/mixed inseparable changes stop with bounded partial diff and named recovery owner; no guessed restoration or broad cleanup. Settings/init deltas remain separately attributable.
- **AC-03:** Retain retry/model escalation and stop_on_red semantics; halt or drop blocks transitive dependents while prior valid tasks survive. Do not silently edit/split normative tasks or weaken tests to resolve failure.
- **AC-04:** A first failed task restoration and a later real failed task use their own baselines, retaining earlier successful work. Required changed readiness facts recheck before retry/resume.

### Finite-risk coverage contract

Row IDs remain stable across corrections; carry each forward as pass/fail/blocked/unchecked for current bytes. Distinct reviewer probes corroborate implementation evidence rather than replacing it.

| Invariant | Material dimensions/cases | Decisive oracle/boundary | Implementation evidence | Independent review probe | Gate owner |
|---|---|---|---|---|---|
| T-005.1-R-01 / INV-002 | Owner staged/unstaged/untracked state; new/modified/deleted task files; engine initialization; earlier completed task; first failed task then next failed task. | Exact before/after index/worktree/untracked bytes and prior history/status at real Git/filesystem boundary. | Dirty failed-task fixtures with pre-normalization state evidence; expected baseline from captured owner/task facts, not HEAD. | Independently compare earlier task commit and staged owner bytes after second restoration, including unrelated untracked file. | Implementer: targeted/owning, then broader; fresh reviewer: distinct corroboration on current bytes. |
| T-005.1-R-02 / INV-001, INV-002, INV-008 | Inseparable concurrent overlap; halt vs drop; retry/resume after changed readiness. | Partial handoff without destructive restore; transitive dependents blocked; independent branches follow policy. | Mixed-ownership and dropped-dependent fixtures with exact remaining deltas and next owner. | Introduce overlap after task-start snapshot and check no whole-tree reset or automatic task contract mutation. | Implementer: targeted/owning, then broader; fresh reviewer: distinct corroboration on current bytes. |

## Verification

Decisive task evidence: Real disposable Git/index/worktree restoration oracle; capture exact state before eval runner stages files. If established observation cannot show that state, stop for bounded verification gap instead of adding shared infrastructure.

- Prepare the finite fixtures/rubrics with this slice; establish old/faulty rejection before edits when authorized/feasible, otherwise report unexecuted fail-first evidence. Content checks on Markdown do not prove model behavior.
- Local source gate first per plan: `python3 scripts/validate_plugin.py`; then focused affected literal/schema/fixture inspection. Targeted behavior evidence precedes owning checks and required broader gates; stop at decisive failure absent a distinct diagnostic purpose.
- Live: `./evals/run.sh <owning-scenario>`, recording selected scenario/commands/results. Q-001 must authorize scenario set, model/runtime and budget. Fake harness checks prove mechanics only; real parallel/interactive claims need separately authorized host smoke.
- Broader gate owner: implementing/correction agent after targeted fixes/pass, once on completed source scope. Fresh acceptance reviewer corroborates aggregate freshness and distinct probes; repeat only for new changes/failures/concerns. T-007 owns extension-wide integration.
- Existing observation seams are believed sufficient. Self-preflight confirms task-local mechanics; capture exact index/worktree facts before eval runner staging normalization. Missing feasibility that changes scope/shared infrastructure returns to prerequisite brief design. No harness repair is authorized here.
- Unexecuted required behavior/runtime evidence stays pending/unchecked with next owner; source readiness/local completion cannot close that obligation. Preserve process, parse and rubric distinctions from `docs/ai-foundation.md`.

## Expected contract impact

- Plan refs: Preserve existing input authority for `ART-001`, `ART-003`, `ART-004`, `ART-005`, `ART-006`, `ART-009`; materialize/change owned output semantics for `ART-004`, `ART-005`, `ART-006`, `ART-011` as defined above. Preserve constraints `INV-001`, `INV-002`, `INV-004`, `INV-008`; implement this leaf's named portion of `IF-001`, `IF-008`. Runtime records remain outputs of the shipped workflow, not records fabricated during source delivery.
- Current dependencies: cited shipped authorities/foundation seams; no SDD `docs/contracts` registry/policy exists. Consumer registry applicability is conditional; create no SDD registry entries.
- Durable delta: Own IF-008 restoration branch using ART-003 task-start attribution; preserves previous closed ART-009 state and supplies safe-stop facts to later history work. Handoff names actual surfaces/IDs for downstream lookup; expected impact is not implemented proof.

## Stops and handoff

- Stop for ambiguous authority, direction conflict, inseparable user-work overlap, missing required permission/decisive evidence or scope/shared-infrastructure expansion; name the owner and smallest next action. Budget overrun is a re-sizing checkpoint, not permission to weaken checks.
- Preserve all existing staged/unstaged/untracked work and separately attribute only owned changes. No task status/runtime ledger/master-plan edits are authorized by brief design.
- Next action: guided implementation of this dependency-ready leaf after implementer self-preflight; optional separate verification design may run first when recommended.
- Required follow-on: immediately after implementation or correction, hand completed bytes and AC/finite-row evidence to a fresh independent acceptance reviewer. Same-session author self-review is not acceptance. Retain skipped stronger evidence and residual risk; required pending obligations cannot become ACCEPT proof.
