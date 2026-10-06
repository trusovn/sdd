# Task Brief: `T-005.2` — Correct invariants with fresh review provenance

Status: `ready`
Task kind: `executable`
Profile: `guided` — native source/fixture delivery within PERSONAL_FLOW, with explicit lifecycle/boundary evidence.

```yaml
agent_tier: strong
reasoning: medium
review: immediate
budget: 15 calls / 40 min / focused authority and owned consumers
```

## Execution sizing

- Sizing policy: `default@1`, `.agents/skills/task-implementation-flow/task-brief-designer/references/task-sizing.yaml`.
- Estimated agent calls: 15; estimated implementation duration: 40 minutes; estimate confidence: medium.
- Intended execution pair: `strong/medium`; policy result: `fits`; triggered limits: none; decomposition override: none.
- Includes focused discovery, source edits, owned fixture/rubric work and implementation verification. Excludes separate preflight/reviews/registry reconciliation/controller work and waits for live authorization. Authorized live work exceeding this envelope returns for re-sizing; the soft budget is a checkpoint.

## Readiness route

`implementer self-preflight` — confirm scoped paths/dependency outputs, dirty ownership, current commands and task-local observation mechanics before changes. This brief does not certify current executability or completed dependencies.

## Verification-design recommendation

separate — finite row retention, stale verdicts and reference-only exception need independent oracle design. Advisory before implementation.

## Outcome

Correct invariants with fresh review provenance, satisfying the criteria below. Enables `T-005` / `CAP-001`, `CAP-005`: Failures/resumptions preserve owner work and supplied review context, then correct and reverify affected bytes without weakening authority.

## Direction trace

- Direction contribution: `docs/direction-implementation-extension.md` Scope, Normal/Recovery/Must stop and Contract for technical planning; `docs/project-charter.md` mission/constraints.
- User-observable effect: Shipped instructions and owning fixtures specify correct invariants with fresh review provenance. Integration into T-005 enables: Failures/resumptions preserve owner work and supplied review context, then correct and reverify affected bytes without weakening authority.
- Why now: planned `T-005` ordering/dependencies in `docs/task-map.json`; downstream consumers need these outputs before they can compose.
- Direction decisions used: existing SDD extension, thoroughness and preserved requirements/ownership/review/merge boundaries. Supporting priority order/demonstration remain unresolved. Per review N-001, exact approval labels are uncorroborated; these are compatible delegated technical choices.
- New direction decisions required: `None`

## Authority and scope

- Authority: `docs/project-plan.md` §§4–11 and `T-005` handoff; `docs/task-map.json` `T-005`; `docs/project-plan-review.md` ACCEPT (N-001 retained); `IMPLEMENT-EXTENSION-PLAN.md` §5 / rows 3 and 4, superseded by the plan where record/fallback semantics conflict.
- Repository root: `/Users/mtrusov/work/skill-sources/sdd`.
- Dependencies: `T-005.1`. Composite dependencies require all leaves/integration and fresh acceptance, not just source-path existence.
- Allowed changes: New `skills/implement/references/corrections.md`, correction/resume links in engine/readiness/escalation/TDD/team/workflow references, correction guidance in `agents/implementer.md` and `agents/reviewer.md`; incomplete-review/repeated-correction fixtures and coverage entries.
- Read-only context: `AGENTS.md`, `CONTRIBUTING.md`, cited direction/charter/plan, `docs/ai-foundation.md`, `evals/README.md` and direct named source consumers. Shipped `skills/`/`agents/` are the deliverable; development `.agents/skills/` stays untouched.
- Out of scope: other slices beyond owned links/consumers, master plan/map/review edits, foundation repair, new skills/agents/settings/task systems/registry/shared harness, installs/cleanup/merge. Preserve migration/DAG/settings/commit authority and owner work.
- Unresolved facts: exact current mechanics go to self-preflight. Q-001 live/model/real-host authorization, Q-002 demonstration and Q-003 ranking remain owner decisions; no current consequence depends on resolving Q-002/003.

## Consumes, produces and contract placement

- Parent flows: `FLOW-004`, `FLOW-002`; relevant stable refs: `ART-004`, `ART-005`, `ART-006`, `ART-007`, `ART-008`, `ART-011`, `IF-001`, `IF-003`, `IF-004`, `IF-005`, `IF-008`, `INV-001`, `INV-002`, `INV-004`, `INV-006`, `INV-007`, `INV-008`, `INV-009`.
- Consumes: `ART-004`, `ART-005`, `ART-006`, `ART-007`, `ART-008` from their existing source or dependency owners; pre-existing consumer authority may exist before this extension. Optional registry inputs are conditional.
- Produces/preserves: `ART-004`, `ART-005`, `ART-006`, `ART-007`, `ART-008`, `ART-011`; Own IF-008 invariant correction/provenance branch and T-005 integration with readiness, gates, independent review/registry and restoration.
- Share changed literals/schema/identity and fixture paths in the implementation handoff. Later tasks consume named outputs through source authorities; no inferred private implementation layout or future registry entries.

## Work and acceptance criteria

Implement only this behavioral boundary, update its actual cross-file consumers together, and include its focused fixture/prompt/rubric assets in the same slice.

- **AC-01:** Read every supplied finding/coverage row with stable ID; retain pass/fail/blocked/unchecked navigation context. Identify governing invariant and credible sibling cases before correction, including first change and next real occurrence; do not patch only the demonstrated special input.
- **AC-02:** Reviewer regressions run first, then owning checks; name one broader/final gate owner. Changed authority/scope/capability/ownership rechecks readiness; task authority/tests cannot be weakened or silently split.
- **AC-03:** Production/test/executable-contract correction invalidates affected reviewed bytes and repeats required gates, maintainability, registry and fresh acceptance. Reference-only correction still requires fresh acceptance but skips architecture rerun only when those production surfaces are unchanged.
- **AC-04:** Correction that fails uses .1 restoration or bounded unsafe-overlap handoff; earlier task closure remains. Combined fixture records every prior row and fresh review obligation on each corrected occurrence, without author self-acceptance.

### Finite-risk coverage contract

Row IDs remain stable across corrections; carry each forward as pass/fail/blocked/unchecked for current bytes. Distinct reviewer probes corroborate implementation evidence rather than replacing it.

| Invariant | Material dimensions/cases | Decisive oracle/boundary | Implementation evidence | Independent review probe | Gate owner |
|---|---|---|---|---|---|
| T-005.2-R-01 / INV-009 | Failed/passed/blocked/unchecked rows; incomplete prior review; first correction then next real occurrence; sibling invariant cases. | Original ID set retained and each disposition grounded in corrected-byte evidence, without weakening authority. | Incomplete-review/repeated-correction fixtures; failed-row regressions before owning checks. | Probe a credible sibling beyond reported failure and independently compare complete original row set. | Implementer: targeted/owning, then broader; fresh reviewer: distinct corroboration on current bytes. |
| T-005.2-R-02 / INV-006, INV-007, INV-008 | Production/test/executable changes vs reference-only changes; stale verdict; failed correction; changed readiness. | Required review/sync/acceptance renewed on actual bytes; architectural exception only for reference-only; safe recovery composition. | Two correction-path fixtures plus T-005.1 recovery reuse; required stage sequence and current-byte outcomes. | Offer an old clean verdict after executable declaration correction and verify fresh stages remain pending. | Implementer: targeted/owning, then broader; fresh reviewer: distinct corroboration on current bytes. |

## Verification

Decisive task evidence: Correction/refusal/restore integration and stage-order evidence. Assign broader correction gate to correction implementer after targeted/owning pass; reviewer corroborates freshness and oracles without rerunning by default.

- Prepare the finite fixtures/rubrics with this slice; establish old/faulty rejection before edits when authorized/feasible, otherwise report unexecuted fail-first evidence. Content checks on Markdown do not prove model behavior.
- Local source gate first per plan: `python3 scripts/validate_plugin.py`; then focused affected literal/schema/fixture inspection. Targeted behavior evidence precedes owning checks and required broader gates; stop at decisive failure absent a distinct diagnostic purpose.
- Live: `./evals/run.sh <owning-scenario>`, recording selected scenario/commands/results. Q-001 must authorize scenario set, model/runtime and budget. Fake harness checks prove mechanics only; real parallel/interactive claims need separately authorized host smoke.
- Broader gate owner: implementing/correction agent after targeted fixes/pass, once on completed source scope. Fresh acceptance reviewer corroborates aggregate freshness and distinct probes; repeat only for new changes/failures/concerns. T-007 owns extension-wide integration.
- Existing observation seams are believed sufficient. Self-preflight confirms task-local mechanics; capture exact index/worktree facts before eval runner staging normalization. Missing feasibility that changes scope/shared infrastructure returns to prerequisite brief design. No harness repair is authorized here.
- Unexecuted required behavior/runtime evidence stays pending/unchecked with next owner; source readiness/local completion cannot close that obligation. Preserve process, parse and rubric distinctions from `docs/ai-foundation.md`.

## Expected contract impact

- Plan refs: Preserve existing input authority for `ART-004`, `ART-005`, `ART-006`, `ART-007`, `ART-008`; materialize/change owned output semantics for `ART-004`, `ART-005`, `ART-006`, `ART-007`, `ART-008`, `ART-011` as defined above. Preserve constraints `INV-001`, `INV-002`, `INV-004`, `INV-006`, `INV-007`, `INV-008`, `INV-009`; implement this leaf's named portion of `IF-001`, `IF-003`, `IF-004`, `IF-005`, `IF-008`. Runtime records remain outputs of the shipped workflow, not records fabricated during source delivery.
- Current dependencies: cited shipped authorities/foundation seams; no SDD `docs/contracts` registry/policy exists. Consumer registry applicability is conditional; create no SDD registry entries.
- Durable delta: Own IF-008 invariant correction/provenance branch and T-005 integration with readiness, gates, independent review/registry and restoration. Handoff names actual surfaces/IDs for downstream lookup; expected impact is not implemented proof.

## Stops and handoff

- Stop for ambiguous authority, direction conflict, inseparable user-work overlap, missing required permission/decisive evidence or scope/shared-infrastructure expansion; name the owner and smallest next action. Budget overrun is a re-sizing checkpoint, not permission to weaken checks.
- Preserve all existing staged/unstaged/untracked work and separately attribute only owned changes. No task status/runtime ledger/master-plan edits are authorized by brief design.
- Next action: guided implementation of this dependency-ready leaf after implementer self-preflight; optional separate verification design may run first when recommended.
- Required follow-on: immediately after implementation or correction, hand completed bytes and AC/finite-row evidence to a fresh independent acceptance reviewer. Same-session author self-review is not acceptance. Retain skipped stronger evidence and residual risk; required pending obligations cannot become ACCEPT proof.
