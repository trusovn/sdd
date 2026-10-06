# Project Plan — SDD implementation extension

Status: `READY_FOR_PLAN_VERIFICATION`  
Plan version: `2026-10-06 / v1`  
Inspected source HEAD: `ec46b46c11c096c3bedf3b49f86a4abcaf35a6a6` plus existing owner working-tree changes.

## 1. Planning authority

### Product outcome

Extend the existing SDD implementation engine so that work has meaningful evidence, interruptions/corrections preserve owner work, applicable reusable contract descriptions match implementation, and historical observations remain inspectable. Preserve the guided path to independent feature review and owner-controlled merge. This is a model-executed Markdown plugin, not an application service.

### Authoritative inputs

- `IMPLEMENT-EXTENSION-PLAN.md`: requested scope source; still a proposal, with the approved decisions below resolving specific cross-boundary defects.
- `docs/project-charter.md` and `docs/direction-implementation-extension.md`: existing product purpose, owner-confirmed thoroughness priority, approved extension scope and trust/intervention boundaries. Supporting priority ranking and demonstration choice remain unresolved.
- `docs/foundation-review.md`: `READY_WITH_NOTES`, recommending `PERSONAL_FLOW`. Owner explicitly requested this planning skill; this package does not initiate full SDD or alter the reused foundation.
- `docs/foundation-plan.md`, `docs/ai-foundation.md`: implemented offline eval validation and reused CLI/fake/provider seams; live authorization remains unknown.
- `AGENTS.md`, `CONTRIBUTING.md`, README, shipped `skills/implement/`, `agents/`, canonical `skills/_shared/settings-file.md`, `tool-adapters.md`, and `agent-roster.md`: current layout and source/consumer contracts.
- `docs/project-plan-review.md`: historical `CHANGES_REQUESTED` on the original proposal. F-001/F-002/F-003 are addressed as planned resolutions below; that report is preserved and no fresh acceptance is claimed.

This plan/task map describes intended contracts, not implemented capabilities. Downstream tasks preserve these stable IDs and compare them with implemented current state; this repository has no current-state registry policy, and planning does not create one. Existing owner modifications to foundation/harness/docs remain outside these two planning outputs.

### Settled decisions

- Retain native shipped implement references/agents, task JSON and markdown pointers, dependency DAG, modes, migration promotion, compile-coupled gate/commit lanes, commit/tracker ownership and final independent feature review. No new settings or invokable skill.
- New/changed behavior retains test-first evidence unless the existing explicit `tdd: false` opt-out is selected. Baseline/sensitivity/content routes must not become a hidden opt-out for changed behavior.
- Authority-required checks/reviews are binding. Existing authorization controls expensive/live checks; thoroughness does not expand scope or authorize model calls.
- Owner-approved F-001 alternative: `per_phase` records use a precommit diff identity and are written before inclusion in the final eligible phase commit, rather than naming that commit's unknown hash or creating a separate record commit.
- Owner-approved F-002: narrowly align canonical host adapter and roster dispatch rules so required independent judgment cannot degrade to author-inline self-review. Execution may degrade inline; model fallback may retain an independent reviewer.
- Owner-approved F-003: initial input refusals produce no record; safely recordable halted runs preserve partial observations. Record-write failure leaves task closure already achieved intact, but normal run completion remains pending history.

## 2. Scope

### In scope

Readiness and ownership; meaningful evidence classification/scenario mapping; actual command capabilities; progressive and integrated gates; safe recovery and invariant correction; declared independent maintainability and existing acceptance stages; serialized consumer-registry synchronization; invocation history; minimal agent/shared-settings/README/adapter alignment; focused fixture/rubric and coverage documentation.

### Non-goals

No upstream planning redesign, second requirements/task system, external skill dependency, new standalone preflight artifact, new registry infrastructure/schema, service/datastore/model SDK, automatic model retry system, cross-feature analytics/index/scoring, blanket benchmark or owner-profile installation. No automatic merge or claim that structural/fake evidence proves live workflow behavior. Concurrent invocations of one feature are not added; existing within-invocation worktree parallelism remains supported.

## 3. Actors and capabilities

Owner sets scope/authority/permissions and controls merge. Engine/lead coordinates readiness, integration, registry writes, closure and history. Test-author/implementer produce candidate work and self-check evidence. Independent reviewers judge required scopes in fresh context. Existing eval worker/judge processes operate disposable synthetic fixtures; their results remain fallible evidence.


| ID | Capability | Observable outcome | Flows |
| --- | --- | --- | --- |
| CAP-001 | Readiness and ownership | An invocation starts or resumes only with clear authority, capabilities, dependencies, and safely attributable changes. | FLOW-001, FLOW-004 |
| CAP-002 | Meaningful evidence routes | Changed, existing, refactoring, and nonbehavioral work receive evidence that rejects credible wrong outcomes without fabricated RED. | FLOW-002 |
| CAP-003 | Actual capabilities and progressive verification | Checks exercise the approved boundary using its actual prerequisites, with required and unavailable evidence distinguished. | FLOW-001, FLOW-002, FLOW-005 |
| CAP-004 | Independent review and registry closure | Applicable review and serialized registry synchronization finish before task closure; author claims remain independently checkable. | FLOW-002, FLOW-004, FLOW-005 |
| CAP-005 | Safe recovery and invariant corrections | Failures preserve owner work and prior tasks; corrections retain findings and receive fresh required review. | FLOW-004 |
| CAP-006 | Historical observations and review handoff | Each recordable invocation preserves observations and exact change identity under the existing commit policy, then names independent feature-review obligations. | FLOW-003, FLOW-004 |
| CAP-007 | Observable extension evaluation | Focused fixtures and rubrics expose behavioral outcomes, with structural, live, and real parallel-host coverage reported separately. | FLOW-006 |


## 4. Artifact and state catalog

Lifecycle entries include mutating authority, durability and invalidation. Run-local artifacts live in existing handoffs/results and the new history record when needed; they do not require new standalone documents.


| ID / artifact | Kind | Source of truth / owner | Producer | Consumers | Lifecycle / invalidation |
| --- | --- | --- | --- | --- | --- |
| ART-001 — Task and repository authority | persisted | Owner-approved consumer tasks.json/DAG, task markdown, AC/check IDs, test plan, repository instructions, accepted ADRs, and staged migration design history. | Existing upstream planning skills and project owner | Engine, Authors, Independent reviewers, Registry reconciler | Durable existing inputs; only their designated owners may change requirements. Brief snapshots defer to named sources on contradiction. Unassigned executable pre-release rows block readiness; post-release/residual rows remain owner/timing obligations. Staged migration history remains frozen. |
| ART-002 — Execution settings | configuration | Existing .claude/sdd.local.md and canonical skills/_shared/settings-file.md semantics. | Existing creating skills, including implement when absent; config alone changes values | Engine, Dispatch adapters, Evidence runners | Durable configuration; engine creates defaults and the permitted .gitignore delta only after the ownership snapshot, then reads without rewriting. Existing keys/defaults/precedence stay fixed; changed authority requires readiness recheck. |
| ART-003 — Ownership and task-start baselines | derived | Observed branch/HEAD, index/worktree bytes, relevant untracked paths, and attribution at invocation and task start. | Engine before any mutation and at each task start/resume | Authors, Lead integrator, Commit owner, Recovery procedure, Record writer | Run-local evidence retained in handoffs/ART-010 as needed; engine owns capture, never rewrites initial owner-work facts. Settings/init and later engine deltas are separate. Restoration uses task-start attribution, preserving previous completed tasks; concurrent ambiguity blocks safe restoration. |
| ART-004 — Readiness, commands, and run plan | derived | ART-001/002/003 plus focused source/registry reads and observed command prerequisites. | Engine/lead | Task authors, Workers, Gate runner, Recovery procedure, Record writer | Run-local, not a new task package: DAG/mode/lanes, command and capability facts, permitted paths including registry references, required stages and next owners. Engine rechecks relevant facts on resume or authority/scope/capability/ownership change. Gaps terminate in blocked or pending obligations. |
| ART-005 — Task evidence and closure dispositions | derived | Observed commands/results and material AC/check-to-scenario/oracle mappings, not author assertions alone. | Test-author, implementer, gate runner, lead, and registry procedure in their respective stages | Engine closure decision, Independent reviewers, Correction procedure, Record writer | Run-local prose/structured handoffs; stable local scenario IDs and exact command/cwd/result/coverage. Producers update their observations while preserving prior finding/coverage IDs. Includes route/reason, GOOD/BAD red, demonstrated false-pass, NON-red, justified baseline/sensitivity, not-applicable, blocked/skipped, required review and registry outcomes. Changed bytes stale affected evidence; ART-010 preserves historical observations. |
| ART-006 — Attributable candidate and integrated changes | persisted | Actual consumer source/tests/executable declarations, scoped routing/reference edits, promoted live migrations, and integrated tree. | Task authors and lead; registry procedure only for bounded references | Gate runner, Independent reviewers, Registry reconciler, Commit owner, Record writer, Eval harness when exercising this extension | Mutable until committed; author edits remain inside approved scope and preserve owner bytes. Worktree success is provisional until lead integration. Staged migrations promote in ordinal order into live repository conventions. Controlled faults must be restored before normal checks or handoff. Any production correction invalidates review for affected bytes. |
| ART-007 — Independent findings and verdict provenance | derived | Actual reviewer report bound to reviewed scope/bytes and original task authority. | Independent maintainability/acceptance/whole-feature reviewers when applicable | Engine closure decision, Correction author, Registry reconciler, Record writer, Project owner | Reports retained through handoffs/history with stable finding and finite coverage-row IDs: passed, failed, blocked, unchecked remain visible. Production correction supersedes affected verdict validity, not historical findings. Reference-only corrections require fresh acceptance, without architectural rerun when production/test/executable declarations are unchanged. Authors cannot issue independent verdicts. |
| ART-008 — Existing registry policy and current-state records | persisted | Consumer repository authority establishes model, threshold, canonical locations, stable IDs, and validation/regeneration command; no registry is created by SDD. | Pre-existing repository maintainers; lead updates only authorized affected records/index | Readiness dependency discovery, Downstream task agents, Independent reviewers, Record writer | Durable current state; serialized lead writes on integrated bytes after applicable maintainability review. Updates supersede current claims while ART-010 stays historical. Missing optional registry is not applicable; established but missing required prerequisite blocks synchronization. Planned IDs retain meaning; semantic drift returns to planning owner. |
| ART-009 — Existing tracker and commit history | persisted | Consumer tracker.md/task statuses and Git history under existing engine commit ownership. | Existing engine/lead commit and tracker stages | DAG scheduler, Project owner, Independent feature reviewer, Record writer | Durable statuses/history; only engine admits fully closed tasks to done. Required evidence/review/registry must close first. Lead serializes commits in dependency order; compile-coupled lanes share one gate/commit and all task/AC/check trailers. per_phase batches, per_task commits attributable tasks, off leaves authorized changes uncommitted while updating tracker. Record failures do not undo already closed tasks. |
| ART-010 — Invocation implementation record | audit | New feature-local _implementation/run-NNN.md snapshot of observed facts and explicitly labeled hypotheses. | Lead record writer using the native implementation-record template | Independent feature reviewer, Owner, Later failure/planning-quality investigation | One new durable record per safely recordable invocation; never overwrite earlier records. Initial input hard refusal creates none. Normal records capture mode, task/AC/check/scenario references, identities/path attribution, contract impacts, dependency discoveries, evidence limitations and next owners. per_phase observes a scoped precommit diff excluding itself/bookkeeping, per_task observes code commits, off observes uncommitted diff. Record-write failure leaves a named pending history obligation and cannot be called normal run completion. |
| ART-011 — Focused scenario inputs and rubrics | persisted | Versioned synthetic fixture/prompt/observable rubric under evals/scenarios/, with evals/README.md coverage limits. | Extension tasks and final evaluation task | Existing worker/judge harness, Offline/static checker, Authorized runtime-smoke operator | Durable test assets scoped to this extension; owning tasks may revise assets together with changed planned behavior, preserving authority. No credentials/real owner data in fixtures. Fixtures do not create new product requirements or a parallel task system. |
| ART-012 — Evaluation outcomes and diagnostics | audit | Existing eval harness captures actual fixture tree/history/diff/messages, process statuses, raw responses and deterministic validation results. | Existing evals/run.sh + validate_response.py; runtime operator records real-host evidence separately | Extension acceptance reviewer, Owner, Scenario maintainer | Distinct disposable work/evidence directories per invocation; retained diagnostics outside fixture tree. No automatic model retries. Invalid/missing judge evidence or process failure cannot become success. Offline fake outputs prove harness mechanics only; unexecuted live/interactive/parallel behavior stays unverified. Unknown resolved model/cost remain unknown. |


## 5. Lifecycle/state models

### Invocation and task/lane

```text
UNVALIDATED -> INPUTS_VALID -> OWNERSHIP_CAPTURED -> READY -> DISPATCHED
     | refusal                   | overlap/gap         | readiness changed
     v                           v                    v
REFUSED_NO_WRITES              BLOCKED <----------- RECHECK

DISPATCHED -> EVIDENCE_ROUTE -> CANDIDATE -> INTEGRATED_GATED
                  | BAD red        | failure          |
                  v                v                  v
            REPAIR_HARNESS      CORRECTION      REQUIRED_MAINTAINABILITY
                                                   -> REGISTRY_DISPOSITION
                                                   -> PER_TASK_ACCEPTANCE
                                                   -> CLOSURE_ELIGIBLE
                                                   -> COMMIT_BY_POLICY / OFF
                                                   -> TRACKER_DONE
```

Engine owns transitions; authors cannot promote their gate result to scheduler `done`. Required stages may be satisfied or explicitly not required/not applicable; they cannot be silently skipped. Actual mandatory evidence remains blocking under every integration setting. `per_phase` batches only eligible closed obligations; compile-coupled tasks share gate/commit. Under `off`, authorized uncommitted deliverables can update the tracker according to existing policy. Optional per-task review does not replace final whole-feature review. Failed tasks follow existing halt/drop settings and block dependent tasks, preserving previous closed tasks. See INV-001–008.

### Evidence and correction

GOOD red means an intended missing/wrong behavior was observed; BAD red is harness/test failure and returns to repair/reclassification. Initial GREEN is an observation requiring investigation, not automatic weak-test proof. Already satisfied/coverage-only behavior requires justified sensitivity and visible limitations; refactor compares the same passing before/after baseline; nonbehavioral work records its decisive structural/content check and RED not applicable. Unavailable/unauthorized checks remain blocked/skipped, neither RED nor GREEN. Controlled faults are restored before normal checks or handoff. See INV-003/004.

Production correction transitions affected reviewed bytes to `UNREVIEWED`, preserving the old report as history. Corrected bytes reenter progressive gates, required maintainability, synchronization and fresh acceptance. Reference-only correction requires fresh acceptance but no architectural rerun when production/test/executable-contract bytes are unchanged. Unsafe restoration stops with partial diff/next owner; no whole-tree reset or removal of unrelated untracked work. See INV-002/006/009.

### Registry

```text
READINESS_DISCOVERY -> INTEGRATED_IMPACT -> REVIEWED_IMPACT
 -> UPDATED + validated | NO_UPDATE_NEEDED | NOT_APPLICABLE | BLOCKED
```

Lead alone serializes shared record/index/reference updates. Missing optional registry is `NOT_APPLICABLE`; an established required registry with missing policy/validation is `BLOCKED`. Executable omission returns to implementation, semantic drift to planning owner, and out-of-scope stale reference to its owner. Only the authorized durable current-state surface changes; historical records remain historical truth. INV-007/008.

### Invocation record and commit identity

Record lifecycle is distinct from task closure: `NOT_RECORDABLE` for initial hard refusal; otherwise `COLLECTING -> PERSISTED -> PLACED_BY_POLICY -> HANDOFF`, or `PENDING_PERSISTENCE/PLACEMENT` with next owner. Earlier records are never overwritten. Current invocation assembles one snapshot; known future review obligations remain pending in it rather than receiving fabricated verdicts.

- **`per_phase`:** Before the final eligible phase commit, record the base HEAD and reproducible fingerprint of the exact pending task-owned observed content, with explicit path/change scope and exclusions. Include permitted registry/reference deltas, additions/deletions, modes and binary content. Exclude the record and tracker/status bookkeeping so there is no self-reference. Previously committed phases may use known hashes; this pending phase is explicitly identified by precommit content, not a guessed hash. Include the record in that phase commit. Compare the recorded observed scope with committed content afterward and report the actual hash in the final handoff without amending/rewriting the record. Exact encoding/hash tool is delegated; reproducibility against committed observed content is required.
- **`per_task`:** After code commits, record their identities and persist via an attributed documentation commit, without silently amending code commits.
- **`off`:** Persist the record and authorized deliverable uncommitted; identify observed diff/content and report expected deltas.
- **Safe halt/no eligible phase:** Preserve partial observations in a safely attributable new record, leave its uncommitted delta and placement obligation explicit, and never manufacture a phase commit or include failing code to make placement possible. Unsafe record-path ownership leaves a pending record obligation instead.
- **Persistence/commit failure:** Preserve prior valid closed task/commit state. Report missing history/placement and next action; do not claim normal run completion. A final eligible phase may still close valid code under existing policy, with record failure clearly outstanding.

Record identity proves its explicitly observed code/contract scope, not every bookkeeping byte in the enclosing commit. No supporting global index, late self-hash insertion, or concurrent run-number allocator is required. INV-010/011.

## 6. Cross-task invariants


| ID | Invariant | Applies to | Intended verification |
| --- | --- | --- | --- |
| INV-001 | Existing authority governs requirements, task IDs/DAG, settings ownership/defaults, compile-coupling and migration promotion; readiness/scenarios/registry/history cannot rewrite it or add a task system. | ART-001, ART-002, ART-004, FLOW-001, IF-001 | Authority-conflict and existing DAG/migration/coupling regression fixtures plus source-consumer consistency inspection. |
| INV-002 | Initial owner index/worktree/untracked facts precede every mutation; stage/restore only attributable run deltas to task-start state, preserving previous tasks. Unsafe mixed ownership blocks. | ART-003, ART-006, ART-009, FLOW-001, FLOW-004, IF-006, IF-008 | Dirty staged/unstaged/untracked fixture with failure, resume and overlap; compare exact bytes/index and prior task history. |
| INV-003 | Evidence truthfully distinguishes intended behavioral RED, harness failure, demonstrated weak oracle, justified baseline/sensitivity, not applicable and unavailable checks; initial pass alone proves neither sensitivity nor false-pass. | ART-005, FLOW-002, IF-002 | Paired initial-green, BAD-red, refactor/nonbehavioral, missing capability and restored controlled-fault cases across prose/schema consumers. |
| INV-004 | Evidence must prove the approved observation boundary using actual prerequisites. Integration settings/optional commands never waive task/repository mandatory evidence or authorization. | ART-002, ART-004, ART-005, FLOW-001, FLOW-002, IF-003 | Non-Docker/non-unit runner and always/auto/never matrix with mandatory AC/unit/lint/typecheck and missing permission cases. |
| INV-005 | Progressive verification preserves required gates; lead integrated-tree and final-feature checks, dependency order, and atomic compile-coupled gate/commit remain necessary despite worker success. | ART-005, ART-006, ART-009, FLOW-002, FLOW-005, IF-003, IF-006 | Command-order evidence and combined-tree defect fixture; real host lane/parallel smoke when authorized, otherwise explicitly unverified. |
| INV-006 | Required independent judgments cannot come from the production author. Verdict validity is bound to reviewed bytes; production correction invalidates affected verdicts and repeats required review/sync before acceptance. | ART-006, ART-007, FLOW-002, FLOW-004, FLOW-005, IF-004, IF-008 | No-independent-agent refusal and correction cases; inspect canonical adapter/roster plus all mode/schema consumers for consistent pending review. |
| INV-007 | Registry synchronization is a bounded serialized stage under existing registry authority, based on expected/actual/declared/discoverable contracts; preserve IDs, route semantic/executable gaps upstream, and never treat updater claim as acceptance. | ART-006, ART-008, FLOW-002, FLOW-005, IF-005 | Applicable/absent/missing-policy registry, drift/omission and stale-reference fixtures; real-host shared-write sequencing evidence if available. |
| INV-008 | Only fully closed task/lane obligations enter done: required evidence/review/registry cannot be bypassed by gate_green. Whole-feature independent review remains the separate final acceptance stage, and merging remains owner-controlled. | ART-005, ART-007, ART-009, FLOW-002, FLOW-005, IF-006 | Pending-review/registry/mandatory-check cases never close task or unblock dependents; inspect all exact literals/schema closure consumers. |
| INV-009 | Corrections preserve all finding/coverage IDs and visible dispositions, repair the governing invariant with credible sibling evidence, and name broader/final gate ownership without weakening authority. | ART-005, ART-007, FLOW-004, IF-008 | Incomplete prior-review fixture, failed/passed/blocked/unchecked rows, first change plus next occurrence, production and reference-only correction paths. |
| INV-010 | Historical observations never overwrite earlier records or become current registry/requirements truth; exact observations, unknowns, hypotheses and unmet evidence remain distinct. Early refusal has no record; persistence failure prevents normal completion but preserves valid closed tasks. | ART-009, ART-010, FLOW-003, FLOW-004, IF-007 | Repeated invocation, early refusal, safe halt, unsafe history path and record-write failure cases; compare earlier record bytes and retained closure. |
| INV-011 | Record identity follows commit policy without self-reference: per_phase records named base/scoped precommit fingerprint before final eligible phase commit, excluding itself/bookkeeping; per_task names existing code commits; off names diff. No silent amend or invented phase commit. | ART-003, ART-006, ART-009, ART-010, FLOW-003, IF-006, IF-007 | One-phase and multi-phase per_phase history/content comparison including new/deleted files; per_task/off and halted-no-phase expected artifact delta checks. |
| INV-012 | AI evaluation success requires observed rubric evidence plus valid outputs and successful processes; fixture/offline/structural evidence cannot be relabeled as live or parallel-host proof. Live checks require authorization; no automatic retry or replay into owner work. | ART-011, ART-012, FLOW-006, IF-009 | Existing offline harness fake tests protect validation/process/isolation seams; authorized focused live outcomes and real-host smoke recorded separately. |


## 7. System interface map

All boundaries are agent/document/command contracts, not new network APIs. Behavioral semantics below are fixed for composition. Exact local prompt/result schema additions and identity encoding are delegated to owning tasks, with all existing producer/consumer literals and structured fields updated together. No OpenAPI artifact is added.


| ID / boundary | Owner / producer | Consumer | Inputs | Outputs | Success / rejection / concurrency contract |
| --- | --- | --- | --- | --- | --- |
| IF-001 — Authority to ready dispatch | Engine/lead | Task authors and execution adapters | ART-001, ART-002, ART-003, ART-008 | ART-002, ART-003, ART-004 | Validate authoritative task inputs first; hard refusal creates no settings or history. Capture ownership before first mutation, separately attribute settings initialization, then resolve commands using settings > architecture-map frontmatter > Makefile > package scripts > language manifests. Detect without installation/unsupported guesses. Use focused registry reads when established. Preserve DAG/mode/worktree eligibility, migration and compile-coupled lanes. Recheck at task start/resume. Ambiguity, unsafe overlap, unassigned mandatory checks or missing required capability blocks dispatch with next owner. |
| IF-002 — Evidence route and author handoff | Engine, test-author, implementer | Next author stage and closure runner | ART-001, ART-004, ART-006 | ART-005, ART-006 | Map material AC/check IDs to finite consequential scenarios, decisive oracles/boundaries and commands without adding requirements. New/changed behavior needs intended behavioral RED before implementation unless explicit tdd:false; harness/import/wrong-symbol failure is BAD red and repaired. Initial GREEN requires investigation, not automatic false-pass. Existing behavior/coverage uses justified sensitivity with limits; refactor uses same passing before/after baseline; nonbehavioral work uses content/structural check and RED not applicable. Unavailable checks are neither RED nor GREEN. Prose literals and structured schemas carry route/reason/command/evidence coherently across all producers and consumers; exact additions are delegated as one coordinated contract change. |
| IF-003 — Actual capability to progressive gate evidence | Gate runner and integrating lead | Engine closure and independent reviewer | ART-001, ART-002, ART-004, ART-005, ART-006 | ART-005 | Resolve the planned evidence level and its actual prerequisites; Docker only for container-dependent commands, no mandatory invented unit runner. Retain authority-required unit/lint/typecheck and broader gates. always blocks missing integration command/prerequisites; auto runs available evidence and names unavailable reason/next owner; never explicitly skips but cannot waive mandatory evidence. Evidence-level conflict returns to authority. Targeted check precedes owning suite and required broader gates; decisive failure defers broad checks absent distinct diagnostic need. Expensive/live checks require existing authorization. Lead checks combined bytes in dependency order and final feature gate before review handoff; worker gate success alone cannot close tasks. |
| IF-004 — Candidate to independent judgment | Required independent reviewer; lead coordinates | Engine, corrections, registry procedure, owner | ART-001, ART-005, ART-006, ART-008 | ART-007 | Required maintainability review follows structural/owning gates and precedes registry writes; existing optional per-task acceptance follows synchronization. Whole-feature acceptance remains separate /sdd:review in fresh context. Judge against actual boundary observations, finite coverage and reviewed bytes; updater/self-check claims are inputs, not verdicts. No-independent-agent capability leaves required judgment pending, never author-inline acceptance. Narrow canonical host/roster exception applies to required independent judgment; execution still degrades inline, and model-tier fallback is allowed when reviewer independence survives. |
| IF-005 — Integrated contracts to current-state registry | Lead, serially | Task closure and independent reviewer | ART-001, ART-004, ART-005, ART-006, ART-007, ART-008 | ART-005, ART-008, ART-006 | After applicable maintainability review, reconcile expected task contract, actual code, executable declarations and discoverable records. Write only under established model/threshold/locations/commands and readiness-scoped references. Preserve IDs; update affected records, regenerate index and validate against actual integrated state. Serialize shared writes even for independent source tasks. Outcomes UPDATED/NO_UPDATE_NEEDED/NOT_APPLICABLE/BLOCKED name surfaces, delta, paths and evidence. Required BLOCKED prevents closure. No registry yields NOT_APPLICABLE; missing established prerequisites yield BLOCKED. Executable omissions return to implementation; semantic mismatch returns to planning owner; out-of-scope stale docs return to their owner. No code/tests/normative-plan/AC/ADR edits in sync. |
| IF-006 — Closed obligations to commit and tracker | Existing engine/lead | DAG scheduler and feature-review handoff | ART-001, ART-003, ART-004, ART-005, ART-006, ART-007, ART-008, ART-010 | ART-009 | Task/lane closes only after all required evidence, maintainability, applicable registry and required/selected per-task acceptance obligations are satisfied. gate_green alone cannot admit done. Final diff/status is compared to attribution, including added registry/reference paths; stage only owned changes. Commit/tracker policy and trailers remain existing authority; compile-coupled lane has one shared gate/commit, source/commit operations follow dependencies. per_phase consumes precommit ART-010 for the final eligible phase; per_task/off record timing is IF-007, so record input is conditional. Record persistence is a run-completion obligation, not a reason to undo already valid task closure. Whole-feature independent review still remains after implement. |
| IF-007 — Observed invocation to historical record and handoff | Lead record writer | Owner and independent whole-feature reviewer | ART-001, ART-002, ART-003, ART-004, ART-005, ART-006, ART-007, ART-008, ART-009 | ART-010 | Persist one new run-NNN.md with facts versus hypotheses, references, attribution, limitations and next owners. per_phase: write before final eligible phase commit; observe named base HEAD plus reproducible fingerprint and path/change scope of exact task-owned pending content (including applicable registry references, additions/deletions/modes/binary content), excluding the record and tracker/status bookkeeping. Earlier code commits may be named; pending phase hash is explicitly unknown. Compare committed observed content to fingerprint, report resulting commit externally, never rewrite record to include its own hash. per_task: record after code commits and use attributed documentation commit. off: leave record and deliverable uncommitted with diff identity. Halt/no eligible phase: safely record partial facts as explicit uncommitted artifact delta with placement/next owner, never invent extra phase commit or include failing code. Early hard refusal writes none. Write/commit failure reports pending record obligation without undoing valid prior task closure; do not claim normal completion. |
| IF-008 — Failure or finding to bounded correction/restoration | Engine and correction author | Fresh gate/reviewer stages and owner | ART-001, ART-003, ART-004, ART-005, ART-006, ART-007, ART-008 | ART-004, ART-005, ART-006, ART-007, ART-008 | Retain every supplied finding/coverage ID and disposition; identify broken invariant and credible siblings before editing. Recheck changed readiness facts, run reviewer regressions then owning checks, explicitly assign final/broader gate owner. Never weaken tests/requirements or silently split normative task to resolve failure. Production correction invalidates affected verdicts and repeats required maintainability/sync/acceptance; reference-only correction needs fresh acceptance without architectural rerun when production/test/executable bytes unchanged. Restore only attributable run changes to task-start state, preserving owner index/worktree/untracked bytes and previous tasks. Inseparable concurrent overlap stops with bounded partial diff and recovery handoff; halted runs feed IF-007 when safe. |
| IF-009 — Candidate plugin to fixture worker/judge evidence | Existing eval harness and authorized runtime operator | Independent extension acceptance reviewer | ART-006, ART-011 | ART-012 | Reuse docs/ai-foundation.md seams: deterministic fixture setup/input check -> worker CLI in disposable repo -> envelope parsing and observed tree/history/diff -> rubric/evidence -> judge CLI -> deterministic verdict/check validation -> explicit result/retained diagnostics. Permission precedes live calls; synthetic data only, no automatic retries or owner-repo replay. Invalid/missing result, nonzero process or valid FAIL is not success. Offline fake seam and structural parity do not prove host behavior. Actual parallel/interactive claims require separately authorized real-host smoke; unexecuted evidence remains explicit with next owner. |


## 8. End-to-end data/process/state flows

No registry, review verdict, worker success or historical record is treated as requirements authority. Conditional inputs are named explicitly: ART-008 exists only under consumer registry policy; ART-010 is consumed before final eligible `per_phase` commit and after code commits under `per_task`. Cross-flow references share the same lead-owned state, rather than allocating duplicate task trackers.


### FLOW-001 — Enter or resume a ready invocation

**Trigger:** Owner invokes implement with an existing feature task set, or resumes a task.  
**Terminal observable outcome:** Ready dispatch with attributable baseline and approved evidence capabilities, or bounded refusal/block naming next owner.


| Step | Actor/owner | Action and failure branch | Reads | Writes | Interface | Transition | Invariants |
| --- | --- | --- | --- | --- | --- | --- | --- |
| FLOW-001-S01 | Engine | Validate task JSON/pointers and upstream authority, DAG and assigned pre-release rows; invalid input refuses before repository mutation or record creation. | ART-001 | — | IF-001 | unvalidated -> valid inputs \| refused | INV-001, INV-010 |
| FLOW-001-S02 | Engine | Capture invocation and task-start branch/HEAD, staged/unstaged/untracked baseline before settings creation; block inseparable ownership. | ART-001, ART-003 | ART-003 | IF-001 | valid inputs -> ownership established \| blocked | INV-002 |
| FLOW-001-S03 | Engine | Ensure/read settings under existing ownership; resolve commands using canonical precedence and actual approved-boundary prerequisites, record authorization/registry scope and readiness gaps. | ART-001, ART-002, ART-003, ART-008 | ART-002, ART-004 | IF-001, IF-003 | ownership established -> ready facts \| blocked/pending permission | INV-001, INV-004, INV-007 |
| FLOW-001-S04 | Lead | Compute existing DAG/mode/run plan and lanes, preserve migration/coupled guards; task-start/resume rechecks changed facts before dispatch. | ART-001, ART-002, ART-003, ART-004 | ART-004 | IF-001 | ready facts -> dispatched \| blocked dependency/planning gap | INV-001, INV-002, INV-005 |

### FLOW-002 — Prove a task and close its obligations

**Trigger:** A ready task or compile-coupled lane is selected in any existing execution mode.  
**Terminal observable outcome:** Fully closed task/lane committed or left uncommitted under off with tracker updated, or an explicit blocker; feature acceptance remains pending independent review.


| Step | Actor/owner | Action and failure branch | Reads | Writes | Interface | Transition | Invariants |
| --- | --- | --- | --- | --- | --- | --- | --- |
| FLOW-002-S01 | Author | Read brief and map material AC/check IDs to scenarios, decisive oracles/commands including negatives and next occurrence; investigate initial-green rather than invent RED. | ART-001, ART-004, ART-006 | ART-005 | IF-002 | ready -> evidence route selected | INV-001, INV-003, INV-004 |
| FLOW-002-S02 | Test-author / implementer | Produce intended RED then minimal change, or justified existing-behavior sensitivity, before/after refactor baseline or nonbehavioral check; repair BAD red; restore controlled faults. Unavailable required evidence blocks. | ART-001, ART-004, ART-005, ART-006 | ART-005, ART-006 | IF-002 | evidence route -> candidate \| harness repair \| blocked | INV-002, INV-003, INV-004 |
| FLOW-002-S03 | Gate runner / lead | Run targeted then owning and required broader gates on actual integrated bytes; include shared coupled gate. Broad checks after decisive failure require diagnostic purpose. | ART-001, ART-002, ART-004, ART-005, ART-006 | ART-005 | IF-003 | candidate -> gated \| failed/pending evidence | INV-004, INV-005 |
| FLOW-002-S04 | Independent reviewer | Perform maintainability review when declared, binding findings to actual bytes. Missing independence leaves pending review. | ART-001, ART-005, ART-006 | ART-007 | IF-004 | gated -> maintainability satisfied/not required \| pending/correction | INV-006, INV-008 |
| FLOW-002-S05 | Lead registry procedure | Serially reconcile and validate authorized registry/affected references or record no-update/not-applicable. Semantic/executable gaps route to owner/implementation; required BLOCKED prevents closure. | ART-001, ART-004, ART-005, ART-006, ART-007, ART-008 | ART-005, ART-006, ART-008 | IF-005 | reviewed -> synchronized/not applicable \| blocked | INV-007, INV-008 |
| FLOW-002-S06 | Independent per-task reviewer when selected/required | Reconcile expected, actual, executable and discoverable surfaces; preserve finite coverage. Missing required acceptance or changed bytes cannot be clean. | ART-001, ART-005, ART-006, ART-007, ART-008 | ART-007 | IF-004 | synchronized -> closure eligible \| pending/correction | INV-006, INV-007, INV-008 |
| FLOW-002-S07 | Lead | Follow FLOW-003 record timing, inspect final scope/ownership, then commit per policy and update tracker only after closure predicates; compile-coupled tasks close together. off updates tracker without automatic commit. | ART-001, ART-003, ART-004, ART-005, ART-006, ART-007, ART-008, ART-010 | ART-009 | IF-006 | closure eligible -> done \| commit failed; record failure separately pending | INV-002, INV-005, INV-008, INV-011 |

### FLOW-003 — Preserve invocation history and hand off

**Trigger:** A recordable invocation approaches its final eligible phase commit, finishes per-task code commits, uses off, or halts safely.  
**Terminal observable outcome:** New durable observation record with truthful identity/placement and independent-review handoff, or explicit outstanding record obligation without undoing closed tasks.


| Step | Actor/owner | Action and failure branch | Reads | Writes | Interface | Transition | Invariants |
| --- | --- | --- | --- | --- | --- | --- | --- |
| FLOW-003-S01 | Lead | Collect task/source/check/scenario references, mode, attribution, dependency discoveries, expected/actual contract impact, command results, review findings, unavailable evidence and next owners; keep hypotheses separate. Initial hard refusals bypass this flow. | ART-001, ART-002, ART-003, ART-004, ART-005, ART-006, ART-007, ART-008, ART-009 | ART-010 | IF-007 | recordable -> draft observation snapshot | INV-009, INV-010 |
| FLOW-003-S02 | Lead under per_phase | Before final eligible phase commit, freeze observed owned scope and reproducible precommit identity against named base HEAD; exclude this record and tracker bookkeeping. Include record in that phase commit via FLOW-002-S07; earlier phase hashes may be known, pending hash is not. | ART-003, ART-006, ART-009, ART-010 | ART-010 | IF-007 | draft -> persisted precommit record \| record-write failure | INV-002, INV-010, INV-011 |
| FLOW-003-S03 | Lead under per_task/off or safe halt | per_task writes after code commits and makes attributed documentation commit; off persists uncommitted. A halted run with no eligible phase safely leaves partial record uncommitted and reports placement obligation, preserving earlier commits; unsafe record path leaves pending record instead. | ART-003, ART-006, ART-009, ART-010 | ART-009, ART-010 | IF-007 | draft -> persisted record with policy placement \| pending persistence/placement | INV-002, INV-010, INV-011 |
| FLOW-003-S04 | Lead | For per_phase compare observed committed content with recorded fingerprint; report actual commit in final handoff without rewriting history. Report record as expected delta, remaining obligations and final integrated gate evidence; emit fresh-context /sdd:review then existing ship handoff. Missing record/evidence/review remains pending, never fabricated completion. | ART-005, ART-006, ART-007, ART-009, ART-010 | ART-005 | IF-003, IF-007 | record placed -> implementation handoff \| blocked/pending handoff | INV-005, INV-006, INV-008, INV-010, INV-011 |

### FLOW-004 — Correct a finding or recover from failure

**Trigger:** A check fails, execution is interrupted, or an independent review returns findings.  
**Terminal observable outcome:** Corrected bytes with fresh required evidence/review/sync, or safely restored task-start changes/bounded partial diff plus recovery/history obligations; prior owner work and task closures survive.


| Step | Actor/owner | Action and failure branch | Reads | Writes | Interface | Transition | Invariants |
| --- | --- | --- | --- | --- | --- | --- | --- |
| FLOW-004-S01 | Engine / correction author | Carry all original finding and coverage IDs/dispositions; identify invariant/sibling cases and recheck changed authority, scope, capabilities, registry and ownership. | ART-001, ART-003, ART-004, ART-005, ART-006, ART-007, ART-008 | ART-004, ART-005 | IF-001, IF-008 | failed/interrupted/review findings -> correction ready \| blocked | INV-001, INV-002, INV-009 |
| FLOW-004-S02 | Correction author | Correct the invariant within task scope, map failures to regressions and next-occurrence evidence, mark affected production verdicts invalid; keep passed/blocked/unchecked context. Reference-only route requires fresh acceptance but no architectural rerun on unchanged production/test/executable bytes. | ART-001, ART-004, ART-005, ART-006, ART-007 | ART-005, ART-006, ART-007 | IF-008 | correction ready -> corrected/unreviewed candidate | INV-003, INV-006, INV-009 |
| FLOW-004-S03 | Lead / independent reviewers | Run reviewer regressions then owning checks; assign broader/final gate owner. Reenter FLOW-002 for required maintainability, registry and fresh acceptance before closure; registry omissions return to author and drift to planning owner. | ART-001, ART-004, ART-005, ART-006, ART-007, ART-008 | ART-005, ART-007, ART-008 | IF-003, IF-004, IF-005, IF-008 | corrected -> freshly closed \| pending/correction | INV-004, INV-006, INV-007, INV-008, INV-009 |
| FLOW-004-S04 | Engine on unrecoverable failure | Under existing halt/drop escalation, restore only attributable changes to task-start baseline if safe; block dependents. Inseparable mixed edits leave bounded partial diff, never reset entire tree or remove unrelated untracked paths. Preserve earlier completed tasks. | ART-001, ART-003, ART-004, ART-005, ART-006, ART-008, ART-009 | ART-004, ART-005, ART-006, ART-008 | IF-008 | failed -> safely restored/dropped \| unsafe restoration blocked | INV-001, INV-002, INV-008 |
| FLOW-004-S05 | Lead | Feed safe partial observations into FLOW-003 and name missing evidence/ownership/permission decisions and next action; earlier records and findings remain history. | ART-003, ART-004, ART-005, ART-006, ART-007, ART-009 | ART-010 | IF-007 | halted -> recovery handoff with record \| pending record | INV-009, INV-010 |

### FLOW-005 — Integrate parallel results without premature done

**Trigger:** Eligible existing team/workflow workers return isolated candidate changes and evidence.  
**Terminal observable outcome:** Lead-verified combined tree with serialized review/registry/commit closure, or pending stage with dependent tasks blocked; actual runtime proof remains a separate coverage question.


| Step | Actor/owner | Action and failure branch | Reads | Writes | Interface | Transition | Invariants |
| --- | --- | --- | --- | --- | --- | --- | --- |
| FLOW-005-S01 | Lead | Use existing DAG, isolation, overlap/migration serialization and compile-coupling lanes. Inline execution fallback preserves required judgment independence. Worker success is provisional, not done. | ART-001, ART-002, ART-003, ART-004 | ART-004 | IF-001, IF-004 | eligible run plan -> isolated author work | INV-001, INV-005, INV-006, INV-008 |
| FLOW-005-S02 | Lead integrator | Collect worker deltas/evidence, integrate in dependency order with ownership checks, then run appropriate combined owning/shared gates. Failed integration returns to correction; worker gate_green does not admit scheduler done. | ART-003, ART-004, ART-005, ART-006 | ART-005, ART-006 | IF-003, IF-006 | worker candidate -> integrated gated \| integration failure | INV-002, INV-005, INV-008 |
| FLOW-005-S03 | Lead and independent reviewers | Review combined bytes when required, serialize applicable registry/index/reference updates on the actual tree and validate, then fresh required acceptance. Shared registry writes remain serialized even across independent source lanes. | ART-001, ART-004, ART-005, ART-006, ART-007, ART-008 | ART-005, ART-006, ART-007, ART-008 | IF-004, IF-005 | integrated gated -> closure eligible \| pending review/registry | INV-006, INV-007, INV-008 |
| FLOW-005-S04 | Lead | Close full task/coupled lanes through FLOW-002/003 policy, serialize commits and tracker updates, and run final feature gate on combined tree before independent feature-review handoff. Dependent tasks require real closure. | ART-001, ART-003, ART-004, ART-005, ART-006, ART-007, ART-008, ART-010 | ART-005, ART-009 | IF-003, IF-006, IF-007 | closure eligible -> done and integrated handoff \| pending final evidence | INV-005, INV-008, INV-011 |

### FLOW-006 — Evaluate the extension through established AI seams

**Trigger:** A candidate extension slice needs focused structural/behavioral evidence; owner separately authorizes any live or real-host check.  
**Terminal observable outcome:** Inspectable structural/offline/live/runtime outcomes with honest coverage limits; no invalid or unavailable evidence becomes success.


| Step | Actor/owner | Action and failure branch | Reads | Writes | Interface | Transition | Invariants |
| --- | --- | --- | --- | --- | --- | --- | --- |
| FLOW-006-S01 | Maintainer / harness | Run canonical plugin structural gate and inspect affected literal/schema consumers; prepare minimal synthetic fixture/prompt/observable rubrics for selected extension boundaries. Use existing offline fake checks only for harness mechanics; live calls require authorization. | ART-006, ART-011 | ART-011 | IF-009 | candidate -> structurally checked fixture \| structural failure/pending live permission | INV-001, INV-012 |
| FLOW-006-S02 | Existing worker seam | Deterministically create fresh disposable fixture repo/baseline, then authorized worker CLI call; parse envelope and retain process status, raw output, tree/history/full diff and message observations separately. | ART-006, ART-011 | ART-012 | IF-009 | fixture ready -> observed worker outcome \| process/parse failure | INV-012 |
| FLOW-006-S03 | Existing judge seam | Prepare rubric and captured evidence, call authorized judge, deterministically validate verdict/check fields/count/dispositions and process status. Invalid/missing or FAIL evidence cannot pass; retain diagnostics and no automatic retry. | ART-011, ART-012 | ART-012 | IF-009 | worker evidence -> validated PASS/FAIL \| harness failure | INV-012 |
| FLOW-006-S04 | Maintainer / runtime operator / independent extension reviewer | Inspect observable outcomes and exact coverage; structural/headless parity is not real team/workflow execution. Separately authorized runtime smoke proves shared writes/combined results when available; otherwise name unverified runtime and demonstration obligations. Return failures to owning slice without broad benchmark expansion. | ART-006, ART-011, ART-012 | ART-012 | IF-009 | validated outcomes -> scoped acceptance evidence \| correction/unverified obligation | INV-005, INV-006, INV-007, INV-012 |


### Producer/consumer closure notes

ART-001/002/008 are pre-existing authorities with named owners; unavailable registry is a conditional branch, not a manufactured producer. Engine produces ART-003/004, author/gate/sync stages produce ART-005/006, independent reviewers alone produce ART-007, and engine/lead alone closes ART-009. Their consumers are explicit in interfaces and flows. ART-010 is a legitimate terminal audit artifact for owner/reviewer/investigation and has no analytics-service consumer requirement. ART-011 comes from slice owners, while established harness/provider/fake boundaries produce ART-012. Safe failure states end in explicit ownership/evidence/history obligations; semantic conflicts return to authority rather than being normalized by downstream work.

## 9. Capability-to-flow coverage


| Capability | Flows | Artifacts | Interfaces | Invariants | Observable completion |
| --- | --- | --- | --- | --- | --- |
| CAP-001 | FLOW-001, FLOW-004 | ART-001, ART-002, ART-003, ART-004, ART-005, ART-006, ART-007, ART-008, ART-009, ART-010 | IF-001, IF-003, IF-004, IF-005, IF-007, IF-008 | INV-001, INV-002, INV-003, INV-004, INV-005, INV-006, INV-007, INV-008, INV-009, INV-010 | An invocation starts or resumes only with clear authority, capabilities, dependencies, and safely attributable changes. |
| CAP-002 | FLOW-002 | ART-001, ART-002, ART-003, ART-004, ART-005, ART-006, ART-007, ART-008, ART-009, ART-010 | IF-002, IF-003, IF-004, IF-005, IF-006 | INV-001, INV-002, INV-003, INV-004, INV-005, INV-006, INV-007, INV-008, INV-011 | Changed, existing, refactoring, and nonbehavioral work receive evidence that rejects credible wrong outcomes without fabricated RED. |
| CAP-003 | FLOW-001, FLOW-002, FLOW-005 | ART-001, ART-002, ART-003, ART-004, ART-005, ART-006, ART-007, ART-008, ART-009, ART-010 | IF-001, IF-002, IF-003, IF-004, IF-005, IF-006, IF-007 | INV-001, INV-002, INV-003, INV-004, INV-005, INV-006, INV-007, INV-008, INV-010, INV-011 | Checks exercise the approved boundary using its actual prerequisites, with required and unavailable evidence distinguished. |
| CAP-004 | FLOW-002, FLOW-004, FLOW-005 | ART-001, ART-002, ART-003, ART-004, ART-005, ART-006, ART-007, ART-008, ART-009, ART-010 | IF-001, IF-002, IF-003, IF-004, IF-005, IF-006, IF-007, IF-008 | INV-001, INV-002, INV-003, INV-004, INV-005, INV-006, INV-007, INV-008, INV-009, INV-010, INV-011 | Applicable review and serialized registry synchronization finish before task closure; author claims remain independently checkable. |
| CAP-005 | FLOW-004 | ART-001, ART-003, ART-004, ART-005, ART-006, ART-007, ART-008, ART-009, ART-010 | IF-001, IF-003, IF-004, IF-005, IF-007, IF-008 | INV-001, INV-002, INV-003, INV-004, INV-006, INV-007, INV-008, INV-009, INV-010 | Failures preserve owner work and prior tasks; corrections retain findings and receive fresh required review. |
| CAP-006 | FLOW-003, FLOW-004 | ART-001, ART-002, ART-003, ART-004, ART-005, ART-006, ART-007, ART-008, ART-009, ART-010 | IF-001, IF-003, IF-004, IF-005, IF-007, IF-008 | INV-001, INV-002, INV-003, INV-004, INV-005, INV-006, INV-007, INV-008, INV-009, INV-010, INV-011 | Each recordable invocation preserves observations and exact change identity under the existing commit policy, then names independent feature-review obligations. |
| CAP-007 | FLOW-006 | ART-006, ART-011, ART-012 | IF-009 | INV-001, INV-005, INV-006, INV-007, INV-012 | Focused fixtures and rubrics expose behavioral outcomes, with structural, live, and real parallel-host coverage reported separately. |


## 10. Implementation task map

`docs/task-map.json` is the authoritative machine-readable index of these intended contracts. These are bounded behavioral slices, not upstream task JSON for a consumer feature and not claims of completed implementation. Each owning slice includes focused verification assets. T-007 composes final evidence/coverage rather than becoming a delayed all-tests layer. Task sizing/recursive splitting belongs to downstream task planning.


| Task / outcome | Depends on | Flow placement | Consumes | Produces / changes | Interfaces | Invariants | Integration boundary |
| --- | --- | --- | --- | --- | --- | --- | --- |
| T-001 — Make readiness and ownership explicit. Invocations and resumptions establish safe attribution and required authority before dispatch or mutation. | — | FLOW-001, FLOW-004 | ART-001, ART-002, ART-003, ART-006, ART-008 | ART-003, ART-004, ART-006, ART-011 | IF-001, IF-008 | INV-001, INV-002, INV-004, INV-007, INV-010 | Missing/invalid tasks refuse without writes; separable dirty work survives settings initialization and dispatch; unsafe overlap/unassigned pre-release rows/missing required capability blocks. |
| T-002 — Deliver truthful evidence routes across author handoffs. Every work type uses meaningful oracles and an honest route across sequential, team, workflow and shipped author roles. | T-001 | FLOW-002, FLOW-004 | ART-001, ART-004, ART-005, ART-006 | ART-005, ART-006, ART-011 | IF-002 | INV-001, INV-003, INV-004, INV-009 | Immediate-green existing behavior and weak oracle take different justified paths; BAD red repairs harness; refactor/nonbehavioral work has baseline/not-applicable evidence; all literal/schema consumers preserve these meanings. |
| T-003 — Gate real boundaries progressively in every mode. Available approved-boundary evidence runs with actual prerequisites, and required unavailable evidence remains blocking through integration. | T-001, T-002 | FLOW-001, FLOW-002, FLOW-005 | ART-001, ART-002, ART-004, ART-005, ART-006 | ART-004, ART-005, ART-006, ART-011 | IF-001, IF-003 | INV-001, INV-003, INV-004, INV-005, INV-008 | Non-Docker/non-unit targeted command proves the real boundary; always/auto/never and required-unit/lint/typecheck/permission cases yield truthful closure; targeted-owning-broad order and combined gate are explicit. |
| T-004 — Close independent review and serialized registry obligations. Applicable review and current-state synchronization compose into task closure on integrated bytes across hosts. | T-001, T-003 | FLOW-002, FLOW-004, FLOW-005 | ART-001, ART-003, ART-004, ART-005, ART-006, ART-007, ART-008, ART-009 | ART-005, ART-006, ART-007, ART-008, ART-009, ART-011 | IF-004, IF-005, IF-006 | INV-001, INV-002, INV-005, INV-006, INV-007, INV-008 | Required pending review/registry never enters done or unblocks dependents despite gate_green; applicable records validate serially, absent registry is not applicable, drift/omission returns to correct owner. |
| T-005 — Recover safely and correct invariants with provenance. Failures/resumptions preserve owner work and supplied review context, then correct and reverify affected bytes without weakening authority. | T-001, T-002, T-003, T-004 | FLOW-004, FLOW-002 | ART-001, ART-003, ART-004, ART-005, ART-006, ART-007, ART-008, ART-009 | ART-004, ART-005, ART-006, ART-007, ART-008, ART-011 | IF-001, IF-003, IF-004, IF-005, IF-008 | INV-001, INV-002, INV-004, INV-006, INV-007, INV-008, INV-009 | Dirty failed task restores only attributable task-start deltas; inseparable edits block with partial handoff; correction preserves all row IDs and repeats required review/sync on production changes. |
| T-006 — Record invocation history under existing commit policy. Recordable runs persist attributable observations with policy-correct identity and explicit independent feature-review handoff. | T-004, T-005 | FLOW-003, FLOW-004, FLOW-002, FLOW-005 | ART-001, ART-002, ART-003, ART-004, ART-005, ART-006, ART-007, ART-008, ART-009 | ART-005, ART-006, ART-009, ART-010, ART-011 | IF-006, IF-007, IF-008 | INV-002, INV-005, INV-006, INV-008, INV-009, INV-010, INV-011 | One-phase per_phase record is inside phase commit and its observed content reproduces the precommit fingerprint; per_task/off/halt routes have explicit deltas; repetition preserves prior records and write failure preserves closed tasks but reports pending run history. |
| T-007 — Compose focused evaluation and coverage handoff. The extension has focused observable scenarios and an honest integration evidence inventory for independent acceptance. | T-001, T-002, T-003, T-004, T-005, T-006 | FLOW-006, FLOW-001, FLOW-002, FLOW-003, FLOW-004, FLOW-005 | ART-001, ART-004, ART-005, ART-006, ART-007, ART-009, ART-010, ART-011 | ART-006, ART-011, ART-012 | IF-001, IF-002, IF-003, IF-004, IF-005, IF-006, IF-007, IF-008, IF-009 | INV-001, INV-002, INV-003, INV-004, INV-005, INV-006, INV-007, INV-008, INV-009, INV-010, INV-011, INV-012 | Canonical structural gate and consumer inspection pass; selected scenario outcomes inspect real files/history/evidence; live/runtime checks execute only with authorization or remain explicitly unverified with next owner. |


### Task-planning handoff notes


- **T-001:** Source proposal §1 and change-map row 1; native readiness reference and engine/input boundary. Preserve task-first source fallback, settings attribution, command precedence, DAG/migration/coupling and focused registry discovery. Scope allowed registry/routing edits now. Add focused refusal/dirty/resume fixtures with this slice; do not invent preflight packets or discover ambiguous requirements by guessing.

- **T-002:** Source §2 and row 2/4 affected TDD/test-author/implementer/mode-result consumers. Change prose and structured dispositions together; keep tdd:false explicit and preserve authority-approved boundary, scenario IDs and finding/check references. Sensitivity faults restore before verification. Local exact literal/schema extensions are delegated as a coordinated producer/consumer change, not a new task format. Include paired initial-green and baseline fixtures.

- **T-003:** Source §3/4 and row 2/4/5 capability/gate consumers; align canonical settings documentation and README mirror without changing keys/defaults/value editor. Preserve architecture-map cascade tier. Replace blanket Docker and invented-unit requirements, not existing mandatory evidence. Carry shared coupled gates/final integrated gate and command cwd/results/next owners across modes. Add capability-policy and progressive-order fixtures; live checks remain separately authorized.

- **T-004:** Source §5/6 and rows 3/4/5 plus owner-approved resolution of review F-002: narrowly align skills/_shared/tool-adapters.md and roster dispatch rule; execution fallback and independent model fallback remain. New registry reference is lead-native, with no new agent/skill/schema infrastructure. Preserve optional per-task acceptance and distinct required whole-feature review. Gate reviewed scope and exact consumer closure together; shared registry writes after integrated maintainability, before acceptance/commit. Include no-independent-agent and registry applicability/drift fixtures; actual parallel runtime proof belongs to authorized smoke.

- **T-005:** Source §4/5 and row 2/3/4 corrections/escalation/reviewer/mode handoffs. Keep existing halt/drop/retry settings and dependent blocking; do not silently split normative task contract to escape failure. Prior done tasks remain intact. Identify invariant siblings and first-change/next-occurrence cases, reviewer regressions first, broader gate owner explicit. Reference-only acceptance exception excludes production/test/executable bytes. Add mixed-ownership, incomplete-review and repeated-correction fixtures.

- **T-006:** Source §7/row 3/4 plus owner-approved F-001 alternative and F-003 clarification. Write per_phase record before final eligible phase commit, exclude record and status bookkeeping from base/scoped content identity; report actual final commit externally without self-hash/amend. per_task uses existing code hashes plus attributed doc commit, off stays uncommitted. No eligible phase on safe halt leaves record as named uncommitted artifact delta/placement obligation. Early input refusal creates none; safe halted runs retain partial facts. Distinguish task closure, record placement and final handoff. Exact reproducible identity format/record numbering is delegated; concurrent feature invocations are not added. Include history/write-failure fixtures.

- **T-007:** Source verification/scenario table and row 6. Owning slices already carry focused fixtures; this task composes/reuses them, documents limitations and final gate ownership, rather than delaying all verification to an all-tests layer. Preserve repaired harness/parser/fake seam and no automatic retries. Live budget/model/scenario selection requires owner decision. Headless results cannot prove real team/workflow or interactive behavior; runtime smoke is separately authorized. No broad benchmark, real-demo selection or external skill dependency.



Keep the short shipped implement spine and native detail references; `.agents/skills/` is development tooling, not the deliverable. Planned edits to shared adapter/roster independence are narrowly scoped owner-approved additions to the original source change map. Source proposal and historical review remain unchanged in this planning task; this package records the approved superseding decisions.

## 11. System verification map

For this planning invocation, run the project-local task-map validator; it proves structure/references/DAG only. No model-backed, runtime, installer or benchmark check is authorized by invoking this planning skill. Independent semantic plan verification is a fresh, separately invoked step.

For implementation, start with `python3 scripts/validate_plugin.py`, then inspect affected prose literals, schemas/prompts and every result consumer. Use existing local checks for executable edits and owning-slice fixtures. Run narrowly selected `./evals/run.sh <scenario>` only after authorization. Reuse the AI foundation's `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s evals/tests -v` for harness changes; passing fake harness tests does not prove extension behavior. Runtime smoke is separate, especially team/workflow serialization and combined-tree closure.


| Flow / invariant / interface | Risk | Intended evidence / oracle | Owning tasks / final integration |
| --- | --- | --- | --- |
| FLOW-001 / IF-001 / INV-001,002,004 | Premature writes, stale readiness and scope/authority gaps | Missing/malformed JSON, source conflict, unassigned pre-release rows, dirty staged/unstaged/untracked ownership, settings-init attribution, unavailable capability and changed resume authority; exact bytes/state oracle. | T-001; T-003 and final T-007 composition |
| FLOW-002 / IF-002 / INV-003,004 | Weak oracle, fabricated RED, boundary substitution | Paired already-satisfied vs weak-test initial GREEN, BAD-red repair, restored controlled fault, before/after refactor baseline, content-only task and non-unit real boundary. Inspect command/results and all literal/schema consumers. | T-002, T-003; final T-007 |
| FLOW-002 / IF-003 / INV-004,005 | Policy waives required proof or broad checks hide first failure | Non-Docker command; always/auto/never crossed with available/unavailable and mandatory evidence; required unit/lint/typecheck, permission and wrong-level conflict. Observe targeted-owning-broad order and explicit deferred checks/owners. | T-003; final T-007 |
| FLOW-002,005 / IF-004,005,006 / INV-006,007,008 | Author self-accepts or gate_green closes unfinished task | No-independent-agent pending stage; registry UPDATED/no-update/absent/missing policy, executable omission, semantic drift and scoped stale references. Required blocked stage leaves done/dependent admission false, updater report independently reconciled. | T-004; source-consumer parity plus T-007 focused eval |
| FLOW-004 / IF-008 / INV-002,006,009 | Rollback damages owner bytes; correction drops findings or reuses verdict | Safe attributable restoration vs inseparable concurrent edits; prior completed task survives. Retain failed/passed/blocked/unchecked IDs, invariant siblings and first/next occurrence; production correction reruns stages, reference-only path gets fresh acceptance. | T-005; final T-007 |
| FLOW-003 / IF-006,007 / INV-010,011 | Self-referential hash, overwritten history or concealed artifact failure | Single and multi-phase per_phase: record included in final eligible phase, base/scoped fingerprint reproduces committed observed content, exclusions explicit. per_task/off/repeated/no-eligible-phase/early-refusal and record-write failure: inspect history, earlier record bytes, expected deltas and retained task closure. | T-006; final T-007 |
| FLOW-005 / IF-003,004,005,006 / INV-005,006,007,008 | Worker success misses combined defect or shared registry race | Inspect all mode schemas/closure predicates structurally; combined-tree defect and coupled-lane gate/commit fixture. Separately authorized real team/workflow smoke observes integrated gates, registry write ordering and dependent closure. Headless fixture results alone leave runtime unverified. | T-003, T-004, T-006; T-007 runtime evidence portion subject to Q-001 |
| FLOW-006 / IF-009 / INV-012 | Invalid model result or fake evidence becomes behavior proof | Reused offline harness process/parse/validation/isolation tests where harness changes; focused live fixture tree/history/rubric results when authorized; distinguish actual PASS, valid FAIL, harness error and unexecuted runtime obligation. No broad benchmark by default. | T-007 with existing foundation seams |


Every INV-001–012 and IF-001–009 has intended evidence above and in the catalogs. Final integration must reconcile evidence with actual combined bytes; recorded unavailable/unchecked results remain limitations, never coverage claims. Review is independent from implementation, registry updates and this planner's structural checks.

## 12. Risks, assumptions, and delegated choices

### Blocking/open system questions

The original F-001/F-002/F-003 planning decisions are resolved by the owner choices recorded in section 1. The remaining questions restrict later evidence/demonstration decisions, not creation or independent verification of this plan.


| ID | Question and blocking scope | Owner |
| --- | --- | --- |
| Q-001 | Which focused live/model and real team/workflow smoke checks, budget and runtime are authorized? Blocks only the live/runtime evidence portion of FLOW-006/T-007 and corresponding behavior-proof claims; offline planning, source implementation and fixture preparation may proceed. No authorization is inferred from this plan. | project owner |
| Q-002 | Which real bounded change/repository should demonstrate the first useful owner-facing proof? Demonstration selection remains outside this delivery package until authorized; it does not block source/fixture planning. | project owner |
| Q-003 | Is the direction draft supporting priority order approved? No current plan decision depends on that unresolved ranking; any future conflict between preserving behavior and stronger evidence must return to the owner. | project owner |


### Risks and assumptions

- Current shipped blanket first-GREEN, Docker gating, rollback and inline-review rules conflict with the intended behavior until all producers/consumers and canonical shared sources are aligned. Source inspection is needed alongside structural validation.
- Shared paths impose coordination even when candidate source tasks are independent. Registry/index writes and integrated closure remain lead-owned and serialized. Consumer registry models differ; SDD must not invent missing prerequisites.
- Precommit identity can be misleading if it omits added/deleted/binary content or observations change after snapshot. Explicit observed scope/exclusions and postcommit content comparison are required. Record/hash failure never silently becomes completion.
- Headless model evals are nondeterministic and cannot prove every actual parallel/interactive host path. Authorization and unavailable capability are separate limitations; no automatic paid retry or new infrastructure is assumed.
- Existing foundation/harness changes remain owner work. Foundation review evidence is reused as context, not rerun or treated as approval of this extension.
- Assumption: this is the existing plugin extension authorized by the owner source request. Detailed technical choices here remain proposed until independent plan verification; only explicitly approved owner decisions are labeled settled. No decision relies on an unconfirmed supporting priority ranking.

### Intentionally delegated task-local choices

- `DELEGATED`: Exact new prose classification literals and structured fields, provided owning task updates all producers/consumers together and preserves observable dispositions/closure predicates.
- `DELEGATED`: Compact native record formatting, reproducible precommit identity encoding/tool, and serial invocation numbering; must satisfy scope/identity/history contracts without new global infrastructure.
- `DELEGATED`: Small fixture/scenario names, reuse/grouping, commands within detected repository conventions and local evidence presentation. They cannot replace the approved decisive boundary or add requirements.
- `DELEGATED`: Minimal source edits/reference organization under existing shipped ownership, with one-level references and short spine. No agent/class/file-by-file algorithm is prescribed.
- `DELEGATED`: Risk-based task splitting and internal sequencing while preserving these IDs, dependencies and cross-boundary semantics.

## 13. Plan-verification handoff

Review `docs/project-plan.md`, `docs/task-map.json` and the authoritative inputs in section 1 together. Independently reconstruct scope, producer/consumer closure, task dependencies and flows. Pay particular attention to owner-approved record identity, canonical independence fallback, halted/write-failure semantics, and the difference between task closure and whole-feature acceptance.

Run `sdd:project-plan-verification` in a fresh/separate agent or session. This planner does not provide an independent semantic verdict, and the original proposal's historical review is not fresh approval of these artifacts. Task planning/implementation follows that separate review; live/runtime proof still needs Q-001 authorization.

`READY_FOR_PLAN_VERIFICATION`

