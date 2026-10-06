# Task Brief: `T-003.1` — Resolve actual command capabilities and policy

Status: `ready`
Task kind: `executable`
Profile: `guided` — native source/fixture delivery within PERSONAL_FLOW, with explicit lifecycle/boundary evidence.

```yaml
agent_tier: standard
reasoning: medium
review: immediate
budget: 14 calls / 35 min / focused authority and owned consumers
```

## Execution sizing

- Sizing policy: `default@1`, `.agents/skills/task-implementation-flow/task-brief-designer/references/task-sizing.yaml`.
- Estimated agent calls: 14; estimated implementation duration: 35 minutes; estimate confidence: medium.
- Intended execution pair: `standard/medium`; policy result: `fits`; triggered limits: none; decomposition override: none.
- Includes focused discovery, source edits, owned fixture/rubric work and implementation verification. Excludes separate preflight/reviews/registry reconciliation/controller work and waits for live authorization. Authorized live work exceeding this envelope returns for re-sizing; the soft budget is a checkpoint.

## Readiness route

`implementer self-preflight` — confirm scoped paths/dependency outputs, dirty ownership, current commands and task-local observation mechanics before changes. This brief does not certify current executability or completed dependencies.

## Verification-design recommendation

separate — policy settings and authority obligations can compose incorrectly despite locally plausible guards. Advisory before implementation.

## Outcome

Resolve actual command capabilities and policy, satisfying the criteria below. Enables `T-003` / `CAP-003`: Available approved-boundary evidence runs with actual prerequisites, and required unavailable evidence remains blocking through integration.

## Direction trace

- Direction contribution: `docs/direction-implementation-extension.md` Scope, Normal/Recovery/Must stop and Contract for technical planning; `docs/project-charter.md` mission/constraints.
- User-observable effect: Shipped instructions and owning fixtures specify resolve actual command capabilities and policy. Integration into T-003 enables: Available approved-boundary evidence runs with actual prerequisites, and required unavailable evidence remains blocking through integration.
- Why now: planned `T-003` ordering/dependencies in `docs/task-map.json`; downstream consumers need these outputs before they can compose.
- Direction decisions used: existing SDD extension, thoroughness and preserved requirements/ownership/review/merge boundaries. Supporting priority order/demonstration remain unresolved. Per review N-001, exact approval labels are uncorroborated; these are compatible delegated technical choices.
- New direction decisions required: `None`

## Authority and scope

- Authority: `docs/project-plan.md` §§4–11 and `T-003` handoff; `docs/task-map.json` `T-003`; `docs/project-plan-review.md` ACCEPT (N-001 retained); `IMPLEMENT-EXTENSION-PLAN.md` §3 / rows 2, 4, 5, superseded by the plan where record/fallback semantics conflict.
- Repository root: `/Users/mtrusov/work/skill-sources/sdd`.
- Dependencies: `T-001`, `T-002`. Composite dependencies require all leaves/integration and fresh acceptance, not just source-path existence.
- Allowed changes: `skills/implement/references/command-detection.md`, `decision-tree.md`, `settings.md`, capability/guard summaries in `skills/implement/SKILL.md`, canonical `skills/_shared/settings-file.md` explanations and README mirrors; command-capability scenario assets and coverage entries.
- Read-only context: `AGENTS.md`, `CONTRIBUTING.md`, cited direction/charter/plan, `docs/ai-foundation.md`, `evals/README.md` and direct named source consumers. Shipped `skills/`/`agents/` are the deliverable; development `.agents/skills/` stays untouched.
- Out of scope: other slices beyond owned links/consumers, master plan/map/review edits, foundation repair, new skills/agents/settings/task systems/registry/shared harness, installs/cleanup/merge. Preserve migration/DAG/settings/commit authority and owner work.
- Unresolved facts: exact current mechanics go to self-preflight. Q-001 live/model/real-host authorization, Q-002 demonstration and Q-003 ranking remain owner decisions; no current consequence depends on resolving Q-002/003.

## Consumes, produces and contract placement

- Parent flows: `FLOW-001`, `FLOW-002`, `FLOW-005`; relevant stable refs: `ART-001`, `ART-002`, `ART-004`, `ART-005`, `ART-011`, `IF-001`, `IF-003`, `INV-001`, `INV-003`, `INV-004`.
- Consumes: `ART-001`, `ART-002`, `ART-004`, `ART-005` from their existing source or dependency owners; pre-existing consumer authority may exist before this extension. Optional registry inputs are conditional.
- Produces/preserves: `ART-004`, `ART-005`, `ART-011`; Own IF-003 actual command prerequisites and integration policy plus the capability portion of ART-004/IF-001; progressive gate consumers follow in .2.
- Share changed literals/schema/identity and fixture paths in the implementation handoff. Later tasks consume named outputs through source authorities; no inferred private implementation layout or future registry entries.

## Work and acceptance criteria

Implement only this behavioral boundary, update its actual cross-file consumers together, and include its focused fixture/prompt/rubric assets in the same slice.

- **AC-01:** Preserve precedence settings > architecture-map > Makefile > package scripts > language manifests. Detect without installs or unsupported guesses; targeted evidence may use its approved non-unit runner, retaining required unit gates.
- **AC-02:** Probe Docker only for resolved container-dependent commands. Resolve actual filesystem/process/browser/database or declared prerequisites and permissions at the approved boundary; wrong evidence level routes conflict upstream.
- **AC-03:** always blocks missing integration command/prerequisites; auto runs available evidence and names unavailable reason/next owner; never records skip explicitly. Neither auto nor never waives an assigned mandatory check or gate; missing required permission remains pending.
- **AC-04:** Missing optional lint/typecheck may warn, required lint/typecheck/unit may not disappear. Keys/defaults/config value editor and mode eligibility remain unchanged; canonical prose and mirrors agree.

### Finite-risk coverage contract

Row IDs remain stable across corrections; carry each forward as pass/fail/blocked/unchecked for current bytes. Distinct reviewer probes corroborate implementation evidence rather than replacing it.

| Invariant | Material dimensions/cases | Decisive oracle/boundary | Implementation evidence | Independent review probe | Gate owner |
|---|---|---|---|---|---|
| T-003.1-R-01 / INV-004 | Resolved non-Docker/non-unit runner; container-dependent command; absent command/prerequisite; approved-boundary conflict. | Actual command/cwd, prerequisites and boundary outcome or named blocker; no unconditional Docker/unit prerequisite. | Synthetic local runner scenarios and precedence/source checks, exercising only authorized commands. | Select a non-Docker contract runner with Docker absent and inspect actual prerequisite probe, not setting text alone. | Implementer: targeted/owning, then broader; fresh reviewer: distinct corroboration on current bytes. |
| T-003.1-R-02 / INV-004 | always/auto/never with available/unavailable integration; assigned mandatory check; required vs optional unit/lint/typecheck; absent permission. | Policy-specific disposition and no required evidence silently waived at dispatch/gate. | Bounded policy cases, not a full Cartesian product; rubrics reject false success and verify next owner. | Try never plus a mandatory pre-release check and compare blocker to auto/always cases. | Implementer: targeted/owning, then broader; fresh reviewer: distinct corroboration on current bytes. |

## Verification

Decisive task evidence: Capability-policy fixture/rubric and canonical/mirror consistency; exact approved runner boundary is decisive, not Docker status or fake harness PASS.

- Prepare the finite fixtures/rubrics with this slice; establish old/faulty rejection before edits when authorized/feasible, otherwise report unexecuted fail-first evidence. Content checks on Markdown do not prove model behavior.
- Local source gate first per plan: `python3 scripts/validate_plugin.py`; then focused affected literal/schema/fixture inspection. Targeted behavior evidence precedes owning checks and required broader gates; stop at decisive failure absent a distinct diagnostic purpose.
- Live: `./evals/run.sh <owning-scenario>`, recording selected scenario/commands/results. Q-001 must authorize scenario set, model/runtime and budget. Fake harness checks prove mechanics only; real parallel/interactive claims need separately authorized host smoke.
- Broader gate owner: implementing/correction agent after targeted fixes/pass, once on completed source scope. Fresh acceptance reviewer corroborates aggregate freshness and distinct probes; repeat only for new changes/failures/concerns. T-007 owns extension-wide integration.
- Existing observation seams are believed sufficient. Self-preflight confirms task-local mechanics; capture exact index/worktree facts before eval runner staging normalization. Missing feasibility that changes scope/shared infrastructure returns to prerequisite brief design. No harness repair is authorized here.
- Unexecuted required behavior/runtime evidence stays pending/unchecked with next owner; source readiness/local completion cannot close that obligation. Preserve process, parse and rubric distinctions from `docs/ai-foundation.md`.

## Expected contract impact

- Plan refs: Preserve existing input authority for `ART-001`, `ART-002`, `ART-004`, `ART-005`; materialize/change owned output semantics for `ART-004`, `ART-005`, `ART-011` as defined above. Preserve constraints `INV-001`, `INV-003`, `INV-004`; implement this leaf's named portion of `IF-001`, `IF-003`. Runtime records remain outputs of the shipped workflow, not records fabricated during source delivery.
- Current dependencies: cited shipped authorities/foundation seams; no SDD `docs/contracts` registry/policy exists. Consumer registry applicability is conditional; create no SDD registry entries.
- Durable delta: Own IF-003 actual command prerequisites and integration policy plus the capability portion of ART-004/IF-001; progressive gate consumers follow in .2. Handoff names actual surfaces/IDs for downstream lookup; expected impact is not implemented proof.

## Stops and handoff

- Stop for ambiguous authority, direction conflict, inseparable user-work overlap, missing required permission/decisive evidence or scope/shared-infrastructure expansion; name the owner and smallest next action. Budget overrun is a re-sizing checkpoint, not permission to weaken checks.
- Preserve all existing staged/unstaged/untracked work and separately attribute only owned changes. No task status/runtime ledger/master-plan edits are authorized by brief design.
- Next action: guided implementation of this dependency-ready leaf after implementer self-preflight; optional separate verification design may run first when recommended.
- Required follow-on: immediately after implementation or correction, hand completed bytes and AC/finite-row evidence to a fresh independent acceptance reviewer. Same-session author self-review is not acceptance. Retain skipped stronger evidence and residual risk; required pending obligations cannot become ACCEPT proof.
