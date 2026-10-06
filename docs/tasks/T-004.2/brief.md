# Task Brief: `T-004.2` — Define bounded serialized registry synchronization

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

separate — conditional applicability and write/routing boundaries can otherwise normalize semantic drift. Advisory before implementation.

## Outcome

Define bounded serialized registry synchronization, satisfying the criteria below. Enables `T-004` / `CAP-004`: Applicable review and current-state synchronization compose into task closure on integrated bytes across hosts.

## Direction trace

- Direction contribution: `docs/direction-implementation-extension.md` Scope, Normal/Recovery/Must stop and Contract for technical planning; `docs/project-charter.md` mission/constraints.
- User-observable effect: Shipped instructions and owning fixtures specify define bounded serialized registry synchronization. Integration into T-004 enables: Applicable review and current-state synchronization compose into task closure on integrated bytes across hosts.
- Why now: planned `T-004` ordering/dependencies in `docs/task-map.json`; downstream consumers need these outputs before they can compose.
- Direction decisions used: existing SDD extension, thoroughness and preserved requirements/ownership/review/merge boundaries. Supporting priority order/demonstration remain unresolved. Per review N-001, exact approval labels are uncorroborated; these are compatible delegated technical choices.
- New direction decisions required: `None`

## Authority and scope

- Authority: `docs/project-plan.md` §§4–11 and `T-004` handoff; `docs/task-map.json` `T-004`; `docs/project-plan-review.md` ACCEPT (N-001 retained); `IMPLEMENT-EXTENSION-PLAN.md` §6 / rows 3 and 4, superseded by the plan where record/fallback semantics conflict.
- Repository root: `/Users/mtrusov/work/skill-sources/sdd`.
- Dependencies: `T-004.1`. Composite dependencies require all leaves/integration and fresh acceptance, not just source-path existence.
- Allowed changes: New `skills/implement/references/contract-registry.md`, narrow stage/result links in engine/TDD/team/workflow references; synthetic registry and scoped-reference fixtures with coverage entries.
- Read-only context: `AGENTS.md`, `CONTRIBUTING.md`, cited direction/charter/plan, `docs/ai-foundation.md`, `evals/README.md` and direct named source consumers. Shipped `skills/`/`agents/` are the deliverable; development `.agents/skills/` stays untouched.
- Out of scope: other slices beyond owned links/consumers, master plan/map/review edits, foundation repair, new skills/agents/settings/task systems/registry/shared harness, installs/cleanup/merge. Preserve migration/DAG/settings/commit authority and owner work.
- Unresolved facts: exact current mechanics go to self-preflight. Q-001 live/model/real-host authorization, Q-002 demonstration and Q-003 ranking remain owner decisions; no current consequence depends on resolving Q-002/003.

## Consumes, produces and contract placement

- Parent flows: `FLOW-002`, `FLOW-004`, `FLOW-005`; relevant stable refs: `ART-001`, `ART-004`, `ART-005`, `ART-006`, `ART-007`, `ART-008`, `ART-011`, `IF-005`, `INV-002`, `INV-005`, `INV-007`, `INV-008`.
- Consumes: `ART-001`, `ART-004`, `ART-005`, `ART-006`, `ART-007`, `ART-008` from their existing source or dependency owners; pre-existing consumer authority may exist before this extension. Optional registry inputs are conditional.
- Produces/preserves: `ART-005`, `ART-006`, `ART-007`, `ART-008`, `ART-011`; Own IF-005 synchronization procedure and ART-008 registry dispositions under consumer authority; no registry is created in this SDD repository.
- Share changed literals/schema/identity and fixture paths in the implementation handoff. Later tasks consume named outputs through source authorities; no inferred private implementation layout or future registry entries.

## Work and acceptance criteria

Implement only this behavioral boundary, update its actual cross-file consumers together, and include its focused fixture/prompt/rubric assets in the same slice.

- **AC-01:** After applicable integrated maintainability review, reconcile expected task contract, actual implementation, executable declarations and discoverable records. Writes require established model/threshold/locations/validator and readiness-scoped reference edits.
- **AC-02:** Lead serializes subsystem/index/reference writes against integrated state, preserves stable IDs and runs established regenerate/validate commands. Register durable cross-task semantics, not private helpers; report surfaces/delta/paths/evidence.
- **AC-03:** UPDATED, NO_UPDATE_NEEDED, NOT_APPLICABLE and BLOCKED have explicit meanings: no registry is not applicable; established missing prerequisites block. Executable omission returns to implementation, semantic drift to planning owner, out-of-scope references to their owner.
- **AC-04:** Sync cannot rewrite code/tests/executable declarations, task authority/ACs/ADRs or historical records and cannot count as acceptance. Independently checkable claims feed closure in .3.

### Finite-risk coverage contract

Row IDs remain stable across corrections; carry each forward as pass/fail/blocked/unchecked for current bytes. Distinct reviewer probes corroborate implementation evidence rather than replacing it.

| Invariant | Material dimensions/cases | Decisive oracle/boundary | Implementation evidence | Independent review probe | Gate owner |
|---|---|---|---|---|---|
| T-004.2-R-01 / INV-007 | Applicable durable delta; applicable no delta; absent registry; established missing prerequisites; private helper. | Existing-policy record/index changes and validator evidence or exact disposition, with stable IDs and no invented schema. | Synthetic registry fixtures supply their own declared policy/command; verify changed paths and validator output. | Reconstruct actual declaration delta independently and compare against updater claim and stable discovery IDs. | Implementer: targeted/owning, then broader; fresh reviewer: distinct corroboration on current bytes. |
| T-004.2-R-02 / INV-007, INV-002 | Executable omission; planned/actual semantic drift; in-scope/out-of-scope stale reference; parallel source tasks with shared index. | Routing to proper owner; no unauthorized semantic/code/history writes; integrated serial index validation. | Gap/drift/scoped-reference rubrics and source serialization check; real concurrency smoke requires Q-001. | Probe simultaneous eligible registry claims; inspect lead sequencing and out-of-scope refusal without mistaking headless for real concurrency proof. | Implementer: targeted/owning, then broader; fresh reviewer: distinct corroboration on current bytes. |

## Verification

Decisive task evidence: Registry applicability/drift/omission fixture set and integrated result checks; synthetic consumer policy is test authority, not SDD production registry infrastructure.

- Prepare the finite fixtures/rubrics with this slice; establish old/faulty rejection before edits when authorized/feasible, otherwise report unexecuted fail-first evidence. Content checks on Markdown do not prove model behavior.
- Local source gate first per plan: `python3 scripts/validate_plugin.py`; then focused affected literal/schema/fixture inspection. Targeted behavior evidence precedes owning checks and required broader gates; stop at decisive failure absent a distinct diagnostic purpose.
- Live: `./evals/run.sh <owning-scenario>`, recording selected scenario/commands/results. Q-001 must authorize scenario set, model/runtime and budget. Fake harness checks prove mechanics only; real parallel/interactive claims need separately authorized host smoke.
- Broader gate owner: implementing/correction agent after targeted fixes/pass, once on completed source scope. Fresh acceptance reviewer corroborates aggregate freshness and distinct probes; repeat only for new changes/failures/concerns. T-007 owns extension-wide integration.
- Existing observation seams are believed sufficient. Self-preflight confirms task-local mechanics; capture exact index/worktree facts before eval runner staging normalization. Missing feasibility that changes scope/shared infrastructure returns to prerequisite brief design. No harness repair is authorized here.
- Unexecuted required behavior/runtime evidence stays pending/unchecked with next owner; source readiness/local completion cannot close that obligation. Preserve process, parse and rubric distinctions from `docs/ai-foundation.md`.

## Expected contract impact

- Plan refs: Preserve existing input authority for `ART-001`, `ART-004`, `ART-005`, `ART-006`, `ART-007`, `ART-008`; materialize/change owned output semantics for `ART-005`, `ART-006`, `ART-007`, `ART-008`, `ART-011` as defined above. Preserve constraints `INV-002`, `INV-005`, `INV-007`, `INV-008`; implement this leaf's named portion of `IF-005`. Runtime records remain outputs of the shipped workflow, not records fabricated during source delivery.
- Current dependencies: cited shipped authorities/foundation seams; no SDD `docs/contracts` registry/policy exists. Consumer registry applicability is conditional; create no SDD registry entries.
- Durable delta: Own IF-005 synchronization procedure and ART-008 registry dispositions under consumer authority; no registry is created in this SDD repository. Handoff names actual surfaces/IDs for downstream lookup; expected impact is not implemented proof.

## Stops and handoff

- Stop for ambiguous authority, direction conflict, inseparable user-work overlap, missing required permission/decisive evidence or scope/shared-infrastructure expansion; name the owner and smallest next action. Budget overrun is a re-sizing checkpoint, not permission to weaken checks.
- Preserve all existing staged/unstaged/untracked work and separately attribute only owned changes. No task status/runtime ledger/master-plan edits are authorized by brief design.
- Next action: guided implementation of this dependency-ready leaf after implementer self-preflight; optional separate verification design may run first when recommended.
- Required follow-on: immediately after implementation or correction, hand completed bytes and AC/finite-row evidence to a fresh independent acceptance reviewer. Same-session author self-review is not acceptance. Retain skipped stronger evidence and residual risk; required pending obligations cannot become ACCEPT proof.
