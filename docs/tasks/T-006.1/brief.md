# Task Brief: `T-006.1` — Define record observations and reproducible identity

Status: `ready`
Task kind: `executable`
Profile: `guided` — native source/fixture delivery within PERSONAL_FLOW, with explicit lifecycle/boundary evidence.

```yaml
agent_tier: strong
reasoning: medium
review: immediate
budget: 13 calls / 35 min / focused authority and owned consumers
```

## Execution sizing

- Sizing policy: `default@1`, `.agents/skills/task-implementation-flow/task-brief-designer/references/task-sizing.yaml`.
- Estimated agent calls: 13; estimated implementation duration: 35 minutes; estimate confidence: medium.
- Intended execution pair: `strong/medium`; policy result: `fits`; triggered limits: none; decomposition override: none.
- Includes focused discovery, source edits, owned fixture/rubric work and implementation verification. Excludes separate preflight/reviews/registry reconciliation/controller work and waits for live authorization. Authorized live work exceeding this envelope returns for re-sizing; the soft budget is a checkpoint.

## Readiness route

`implementer self-preflight` — confirm scoped paths/dependency outputs, dirty ownership, current commands and task-local observation mechanics before changes. This brief does not certify current executability or completed dependencies.

## Verification-design recommendation

separate — scope/exclusion and binary/mode identity cases can falsely match a superficial diff hash. Advisory before implementation.

## Outcome

Define record observations and reproducible identity, satisfying the criteria below. Enables `T-006` / `CAP-006`: Recordable runs persist attributable observations with policy-correct identity and explicit independent feature-review handoff.

## Direction trace

- Direction contribution: `docs/direction-implementation-extension.md` Scope, Normal/Recovery/Must stop and Contract for technical planning; `docs/project-charter.md` mission/constraints.
- User-observable effect: Shipped instructions and owning fixtures specify define record observations and reproducible identity. Integration into T-006 enables: Recordable runs persist attributable observations with policy-correct identity and explicit independent feature-review handoff.
- Why now: planned `T-006` ordering/dependencies in `docs/task-map.json`; downstream consumers need these outputs before they can compose.
- Direction decisions used: existing SDD extension, thoroughness and preserved requirements/ownership/review/merge boundaries. Supporting priority order/demonstration remain unresolved. Per review N-001, exact approval labels are uncorroborated; these are compatible delegated technical choices.
- New direction decisions required: `None`

## Authority and scope

- Authority: `docs/project-plan.md` §§4–11 and `T-006` handoff; `docs/task-map.json` `T-006`; `docs/project-plan-review.md` ACCEPT (N-001 retained); `IMPLEMENT-EXTENSION-PLAN.md` §7 superseded by plan §5/IF-007 identity decisions; row 3, superseded by the plan where record/fallback semantics conflict.
- Repository root: `/Users/mtrusov/work/skill-sources/sdd`.
- Dependencies: `T-004`, `T-005`. Composite dependencies require all leaves/integration and fresh acceptance, not just source-path existence.
- Allowed changes: New `skills/implement/templates/implementation-record.md`, record procedure in existing `skills/implement/references/tdd-loop.md` (or a single-level native reference linked from engine if needed); identity/record fixture assets and coverage entries.
- Read-only context: `AGENTS.md`, `CONTRIBUTING.md`, cited direction/charter/plan, `docs/ai-foundation.md`, `evals/README.md` and direct named source consumers. Shipped `skills/`/`agents/` are the deliverable; development `.agents/skills/` stays untouched.
- Out of scope: other slices beyond owned links/consumers, master plan/map/review edits, foundation repair, new skills/agents/settings/task systems/registry/shared harness, installs/cleanup/merge. Preserve migration/DAG/settings/commit authority and owner work.
- Unresolved facts: exact current mechanics go to self-preflight. Q-001 live/model/real-host authorization, Q-002 demonstration and Q-003 ranking remain owner decisions; no current consequence depends on resolving Q-002/003.

## Consumes, produces and contract placement

- Parent flows: `FLOW-003`, `FLOW-004`, `FLOW-002`, `FLOW-005`; relevant stable refs: `ART-001`, `ART-002`, `ART-003`, `ART-004`, `ART-005`, `ART-006`, `ART-007`, `ART-008`, `ART-009`, `ART-010`, `ART-011`, `IF-007`, `INV-002`, `INV-009`, `INV-010`, `INV-011`.
- Consumes: `ART-001`, `ART-002`, `ART-003`, `ART-004`, `ART-005`, `ART-006`, `ART-007`, `ART-008`, `ART-009` from their existing source or dependency owners; pre-existing consumer authority may exist before this extension. Optional registry inputs are conditional.
- Produces/preserves: `ART-005`, `ART-006`, `ART-009`, `ART-010`, `ART-011`; Own ART-010 record schema/observation semantics and IF-007 identity contract; .2 consumes the same encoding/scope rather than inventing another identity.
- Share changed literals/schema/identity and fixture paths in the implementation handoff. Later tasks consume named outputs through source authorities; no inferred private implementation layout or future registry entries.

## Work and acceptance criteria

Implement only this behavioral boundary, update its actual cross-file consumers together, and include its focused fixture/prompt/rubric assets in the same slice.

- **AC-01:** Compact record includes task/source/AC/check/scenario refs, mode, attribution, expected/actual contract impact and registry disposition, late dependency discoveries, command/evidence/limitations/correction IDs and next owners. Observations, hypotheses and unknown model/cost remain distinct.
- **AC-02:** per_phase identity names base HEAD and reproducible exact pending task-owned scope, including allowed registry references, additions/deletions, modes and binary content, excluding record and tracker/status bookkeeping. Pending phase hash is unknown; earlier known phase hashes may be named.
- **AC-03:** per_task observes existing code hashes; off observes uncommitted scoped diff. Define one compact deterministic encoding/tool using available Git/filesystem mechanisms and explicit exclusions; no global index, reusable service or new runtime dependency.
- **AC-04:** Fixtures reconstruct the recorded identity independently from observed content and reject omitted content or self-reference. Record remains history, not requirements/current registry truth.

### Finite-risk coverage contract

Row IDs remain stable across corrections; carry each forward as pass/fail/blocked/unchecked for current bytes. Distinct reviewer probes corroborate implementation evidence rather than replacing it.

| Invariant | Material dimensions/cases | Decisive oracle/boundary | Implementation evidence | Independent review probe | Gate owner |
|---|---|---|---|---|---|
| T-006.1-R-01 / INV-010 | Task/AC/check/scenario refs; expected/actual/none registry impacts; observed vs hypothetical causes; unreported model/cost. | Record row contents link to actual source/evidence and explicitly identify unknowns/limitations. | Minimal record fixture/rubric rejects invented measurements or missing source/coverage IDs. | Cross-check one record row against independent command/history evidence rather than its narrative. | Implementer: targeted/owning, then broader; fresh reviewer: distinct corroboration on current bytes. |
| T-006.1-R-02 / INV-011 | per_phase base/scope/exclusions; modified/added/deleted files, file modes and binary content; per_task hashes; off diff. | Independently reproducible content identity at Git/filesystem boundary; record/bookkeeping excluded and no final self-hash. | Bounded identity cases using existing command seams; old/faulty omission yields different observed identity. | Change binary bytes or a file mode within observed scope and confirm independent fingerprint changes; excluded history does not. | Implementer: targeted/owning, then broader; fresh reviewer: distinct corroboration on current bytes. |

## Verification

Decisive task evidence: Record content and independent fingerprint reproduction fixtures. Exact encoding is task-local delegated detail; .2 must consume the documented output.

- Prepare the finite fixtures/rubrics with this slice; establish old/faulty rejection before edits when authorized/feasible, otherwise report unexecuted fail-first evidence. Content checks on Markdown do not prove model behavior.
- Local source gate first per plan: `python3 scripts/validate_plugin.py`; then focused affected literal/schema/fixture inspection. Targeted behavior evidence precedes owning checks and required broader gates; stop at decisive failure absent a distinct diagnostic purpose.
- Live: `./evals/run.sh <owning-scenario>`, recording selected scenario/commands/results. Q-001 must authorize scenario set, model/runtime and budget. Fake harness checks prove mechanics only; real parallel/interactive claims need separately authorized host smoke.
- Broader gate owner: implementing/correction agent after targeted fixes/pass, once on completed source scope. Fresh acceptance reviewer corroborates aggregate freshness and distinct probes; repeat only for new changes/failures/concerns. T-007 owns extension-wide integration.
- Existing observation seams are believed sufficient. Self-preflight confirms task-local mechanics; capture exact index/worktree facts before eval runner staging normalization. Missing feasibility that changes scope/shared infrastructure returns to prerequisite brief design. No harness repair is authorized here.
- Unexecuted required behavior/runtime evidence stays pending/unchecked with next owner; source readiness/local completion cannot close that obligation. Preserve process, parse and rubric distinctions from `docs/ai-foundation.md`.

## Expected contract impact

- Plan refs: Preserve existing input authority for `ART-001`, `ART-002`, `ART-003`, `ART-004`, `ART-005`, `ART-006`, `ART-007`, `ART-008`, `ART-009`; materialize/change owned output semantics for `ART-005`, `ART-006`, `ART-009`, `ART-010`, `ART-011` as defined above. Preserve constraints `INV-002`, `INV-009`, `INV-010`, `INV-011`; implement this leaf's named portion of `IF-007`. Runtime records remain outputs of the shipped workflow, not records fabricated during source delivery.
- Current dependencies: cited shipped authorities/foundation seams; no SDD `docs/contracts` registry/policy exists. Consumer registry applicability is conditional; create no SDD registry entries.
- Durable delta: Own ART-010 record schema/observation semantics and IF-007 identity contract; .2 consumes the same encoding/scope rather than inventing another identity. Handoff names actual surfaces/IDs for downstream lookup; expected impact is not implemented proof.

## Stops and handoff

- Stop for ambiguous authority, direction conflict, inseparable user-work overlap, missing required permission/decisive evidence or scope/shared-infrastructure expansion; name the owner and smallest next action. Budget overrun is a re-sizing checkpoint, not permission to weaken checks.
- Preserve all existing staged/unstaged/untracked work and separately attribute only owned changes. No task status/runtime ledger/master-plan edits are authorized by brief design.
- Next action: guided implementation of this dependency-ready leaf after implementer self-preflight; optional separate verification design may run first when recommended.
- Required follow-on: immediately after implementation or correction, hand completed bytes and AC/finite-row evidence to a fresh independent acceptance reviewer. Same-session author self-review is not acceptance. Retain skipped stronger evidence and residual risk; required pending obligations cannot become ACCEPT proof.
