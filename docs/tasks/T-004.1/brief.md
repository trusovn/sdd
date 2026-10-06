# Task Brief: `T-004.1` — Preserve required reviewer independence across hosts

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

inline. Advisory before implementation.

## Outcome

Preserve required reviewer independence across hosts, satisfying the criteria below. Enables `T-004` / `CAP-004`: Applicable review and current-state synchronization compose into task closure on integrated bytes across hosts.

## Direction trace

- Direction contribution: `docs/direction-implementation-extension.md` Scope, Normal/Recovery/Must stop and Contract for technical planning; `docs/project-charter.md` mission/constraints.
- User-observable effect: Shipped instructions and owning fixtures specify preserve required reviewer independence across hosts. Integration into T-004 enables: Applicable review and current-state synchronization compose into task closure on integrated bytes across hosts.
- Why now: planned `T-004` ordering/dependencies in `docs/task-map.json`; downstream consumers need these outputs before they can compose.
- Direction decisions used: existing SDD extension, thoroughness and preserved requirements/ownership/review/merge boundaries. Supporting priority order/demonstration remain unresolved. Per review N-001, exact approval labels are uncorroborated; these are compatible delegated technical choices.
- New direction decisions required: `None`

## Authority and scope

- Authority: `docs/project-plan.md` §§4–11 and `T-004` handoff; `docs/task-map.json` `T-004`; `docs/project-plan-review.md` ACCEPT (N-001 retained); `IMPLEMENT-EXTENSION-PLAN.md` §5 / rows 3, 4, 5; plan IF-004 and review N-001, superseded by the plan where record/fallback semantics conflict.
- Repository root: `/Users/mtrusov/work/skill-sources/sdd`.
- Dependencies: `T-001`, `T-003`. Composite dependencies require all leaves/integration and fresh acceptance, not just source-path existence.
- Allowed changes: `skills/_shared/tool-adapters.md`, dispatch/fallback and affected reviewer summaries in `agent-roster.md`, `agents/reviewer.md`, narrow independent-stage call sites in engine/TDD/team/workflow references; no-independent-review fixtures and coverage entries.
- Read-only context: `AGENTS.md`, `CONTRIBUTING.md`, cited direction/charter/plan, `docs/ai-foundation.md`, `evals/README.md` and direct named source consumers. Shipped `skills/`/`agents/` are the deliverable; development `.agents/skills/` stays untouched.
- Out of scope: other slices beyond owned links/consumers, master plan/map/review edits, foundation repair, new skills/agents/settings/task systems/registry/shared harness, installs/cleanup/merge. Preserve migration/DAG/settings/commit authority and owner work.
- Unresolved facts: exact current mechanics go to self-preflight. Q-001 live/model/real-host authorization, Q-002 demonstration and Q-003 ranking remain owner decisions; no current consequence depends on resolving Q-002/003.

## Consumes, produces and contract placement

- Parent flows: `FLOW-002`, `FLOW-004`, `FLOW-005`; relevant stable refs: `ART-005`, `ART-006`, `ART-007`, `ART-011`, `IF-004`, `INV-001`, `INV-006`, `INV-008`.
- Consumes: `ART-005`, `ART-006`, `ART-007` from their existing source or dependency owners; pre-existing consumer authority may exist before this extension. Optional registry inputs are conditional.
- Produces/preserves: `ART-005`, `ART-006`, `ART-007`, `ART-011`; Own IF-004 judgment availability, stage order and byte-bound verdict contract; canonical adapter/roster fallback exception is produced here.
- Share changed literals/schema/identity and fixture paths in the implementation handoff. Later tasks consume named outputs through source authorities; no inferred private implementation layout or future registry entries.

## Work and acceptance criteria

Implement only this behavioral boundary, update its actual cross-file consumers together, and include its focused fixture/prompt/rubric assets in the same slice.

- **AC-01:** Required maintainability review follows integrated gates; selected/required per-task acceptance follows synchronization; final whole-feature /sdd:review remains distinct in fresh context.
- **AC-02:** No independent mechanism leaves required judgment pending with next owner; author-inline review cannot supply it. Execution can still degrade inline, and model-tier fallback may continue when reviewer independence survives.
- **AC-03:** Reviewer examines actual authority/diff/boundary and retains finding/coverage IDs with pass/fail/blocked/unchecked dispositions bound to reviewed bytes; author/updater claims are evidence inputs rather than verdicts.

### Finite-risk coverage contract

Row IDs remain stable across corrections; carry each forward as pass/fail/blocked/unchecked for current bytes. Distinct reviewer probes corroborate implementation evidence rather than replacing it.

| Invariant | Material dimensions/cases | Decisive oracle/boundary | Implementation evidence | Independent review probe | Gate owner |
|---|---|---|---|---|---|
| T-004.1-R-01 / INV-006, INV-008 | Independent mechanism present/absent; execution-inline fallback; independent model fallback; optional vs required task review and required feature review. | Reviewer identity/context and required stage disposition at dispatch/closure; no author clean verdict substitutes. | No-independent-agent fixture, source adapter/roster parity check and named pending obligations. | Try author-inline reviewer fallback under required maintainability and inspect that execution fallback remains available. | Implementer: targeted/owning, then broader; fresh reviewer: distinct corroboration on current bytes. |
| T-004.1-R-02 / INV-006 | Reviewed bytes current/changed; pass/fail/blocked/unchecked coverage; author and updater summaries. | Verdict names reviewed scope; all supplied IDs remain; changed scope cannot reuse verdict. | Reviewer output fixture/rubric and every direct result consumer check. | Compare a changed-byte candidate to a clean prior report and check stale verdict rejection. | Implementer: targeted/owning, then broader; fresh reviewer: distinct corroboration on current bytes. |

## Verification

Decisive task evidence: Canonical fallback, reviewer contract and stage consumer inspection with no-independent-review fixture. No new reviewer skill/agent or mandatory optional-review policy.

- Prepare the finite fixtures/rubrics with this slice; establish old/faulty rejection before edits when authorized/feasible, otherwise report unexecuted fail-first evidence. Content checks on Markdown do not prove model behavior.
- Local source gate first per plan: `python3 scripts/validate_plugin.py`; then focused affected literal/schema/fixture inspection. Targeted behavior evidence precedes owning checks and required broader gates; stop at decisive failure absent a distinct diagnostic purpose.
- Live: `./evals/run.sh <owning-scenario>`, recording selected scenario/commands/results. Q-001 must authorize scenario set, model/runtime and budget. Fake harness checks prove mechanics only; real parallel/interactive claims need separately authorized host smoke.
- Broader gate owner: implementing/correction agent after targeted fixes/pass, once on completed source scope. Fresh acceptance reviewer corroborates aggregate freshness and distinct probes; repeat only for new changes/failures/concerns. T-007 owns extension-wide integration.
- Existing observation seams are believed sufficient. Self-preflight confirms task-local mechanics; capture exact index/worktree facts before eval runner staging normalization. Missing feasibility that changes scope/shared infrastructure returns to prerequisite brief design. No harness repair is authorized here.
- Unexecuted required behavior/runtime evidence stays pending/unchecked with next owner; source readiness/local completion cannot close that obligation. Preserve process, parse and rubric distinctions from `docs/ai-foundation.md`.

## Expected contract impact

- Plan refs: Preserve existing input authority for `ART-005`, `ART-006`, `ART-007`; materialize/change owned output semantics for `ART-005`, `ART-006`, `ART-007`, `ART-011` as defined above. Preserve constraints `INV-001`, `INV-006`, `INV-008`; implement this leaf's named portion of `IF-004`. Runtime records remain outputs of the shipped workflow, not records fabricated during source delivery.
- Current dependencies: cited shipped authorities/foundation seams; no SDD `docs/contracts` registry/policy exists. Consumer registry applicability is conditional; create no SDD registry entries.
- Durable delta: Own IF-004 judgment availability, stage order and byte-bound verdict contract; canonical adapter/roster fallback exception is produced here. Handoff names actual surfaces/IDs for downstream lookup; expected impact is not implemented proof.

## Stops and handoff

- Stop for ambiguous authority, direction conflict, inseparable user-work overlap, missing required permission/decisive evidence or scope/shared-infrastructure expansion; name the owner and smallest next action. Budget overrun is a re-sizing checkpoint, not permission to weaken checks.
- Preserve all existing staged/unstaged/untracked work and separately attribute only owned changes. No task status/runtime ledger/master-plan edits are authorized by brief design.
- Next action: guided implementation of this dependency-ready leaf after implementer self-preflight; optional separate verification design may run first when recommended.
- Required follow-on: immediately after implementation or correction, hand completed bytes and AC/finite-row evidence to a fresh independent acceptance reviewer. Same-session author self-review is not acceptance. Retain skipped stronger evidence and residual risk; required pending obligations cannot become ACCEPT proof.
