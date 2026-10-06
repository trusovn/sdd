# Proposed change plan: implementation evidence and contract synchronization

Status: proposed; the implementation skill has not been changed.

## Outcome and scope

Extend the existing implementation engine with proportionate readiness checks,
stronger behavioral evidence, safe correction/rollback, and a distinct contract
registry synchronization stage. Preserve observations for later investigation
of implementation failures and planning quality.

All adaptations become native instructions under `skills/implement/` and its
existing shipped agents. Add no dependency on another skill collection, no new
invokable skill, and no second task/requirements system. Keep the spine lean;
put detailed procedures in its own reference files.

Retain `tasks.json`, its task markdown pointers, the dependency DAG, existing
commit/tracker ownership, compile-coupled lanes, migration promotion, execution
settings, and the final independent feature review handoff. New scenario and
readiness guidance is derived from those authorities and cannot add requirements.

Minimum supporting edits outside `implement` are agent instruction alignment,
the canonical integration-setting documentation and its README mirror, and
focused evaluation fixtures. No redesign of upstream planning stages is included.

## Proposed execution sequence

```text
validate task inputs and capture ownership baseline
  -> existing settings initialization and command resolution
  -> DAG/mode/run-plan
  -> per-task readiness and evidence map
  -> test-first behavior change OR justified baseline/sensitivity route
  -> minimal implementation and green refactor
  -> targeted checks, owning checks, required gates
  -> required focused maintainability review, when declared
  -> serialized registry/reference synchronization, when applicable
  -> existing optional per-task acceptance checks
  -> task/coupled-lane commit and tracker update
  -> durable implementation record and independent feature review handoff
```

The engine owns coordination. Authors may provide implementation self-checks;
they cannot supply an independent acceptance or maintainability verdict for
their own production bytes. If required independent review is unavailable,
report the unmet stage and hand off instead of silently substituting self-review.

## 1. Add compact readiness and ownership checks

Add `references/readiness.md` and invoke it before the first repository mutation,
then recheck task-specific facts before each task starts or resumes.

- Capture branch/HEAD, staged and unstaged changes, and relevant untracked paths.
  Attribute settings initialization and subsequent engine artifacts separately
  from the initial user-work baseline.
- Read the task brief first, relevant local instructions, nearby implementation
  and tests, and only the source context needed to resolve a concrete gap.
- Confirm task scope, dependency readiness, commands, permissions, required
  fixtures/helpers, decisive observation boundaries, and actual capabilities.
- Preserve safely separable user work. Block on inseparable ownership overlap,
  ambiguous requirements, or an unavailable required capability.
- Run a cheap baseline only when it distinguishes an environment failure from
  intended fail-first evidence. Do not run broad baseline suites for ceremony.
- Resolve routine current-state uncertainty inline. If proving feasibility would
  require new shared infrastructure or change the approved mechanism/scope,
  report a prerequisite planning gap rather than building a harness implicitly.

Routine runs need no digest packet, worker schema, new task package, or standalone
preflight document. Existing repository requirements for stronger evidence still
apply.

## 2. Refine test-first classification and evidence quality

Revise `references/tdd-loop.md` and align the test-author and implementer agents.

| Situation | Required route |
|---|---|
| New or changed behavior | Establish a test that fails for the intended missing/wrong behavior before implementing it. |
| Harness, import, fixture, or incorrect test-symbol failure | Repair the harness/test and reclassify; do not claim behavioral RED. |
| Test immediately passes | Investigate whether the contract already holds or the test misses credible wrong behavior; do not automatically force a failure. |
| Already implemented behavior or coverage-only work | Demonstrate sensitivity using pre-change evidence, a focused controlled fault, or an equivalent justified method when feasible; report limitations. |
| Behavior-preserving refactor | Establish a passing behavioral baseline before edits and rerun the same evidence afterward; add tests only for material gaps. |
| Documentation or other nonbehavioral task | Use its decisive structural/content check and mark behavioral RED as not applicable with a reason. |
| Required capability unavailable | Record blocked/skipped evidence honestly; neither counts as RED nor GREEN. |

Keep GOOD red, BAD red, false-pass, and NON-red meanings precise. Add explicit
baseline/not-applicable dispositions to every prose and structured consumer;
an initial pass alone is insufficient to claim weak-test false-pass. Include
the route, reason, command, and relevant failure/baseline evidence in handoffs.
Keep `tdd: false` as the existing explicit opt-out; justified baseline routes
do not silently disable TDD for changed behavior.

Before writing tests, make a compact map of material AC/check IDs to scenarios,
observable oracles, boundaries, and commands. Expand only consequential finite
cases already implied by the authority. Include credible negative/unchanged-state
cases and, for retry/recovery/resume behavior, the first state change and the next
real occurrence. Give non-obvious scenarios stable local IDs within the existing
evidence record; do not create another requirements artifact.

Tests must reject plausible wrong behavior. Expected results must not duplicate
the production algorithm, and doubles must not replace the decisive logic or
boundary. Match existing test conventions, control clocks/randomness/state when
needed, use legible fixtures and reliable cleanup, and avoid sleeps, broad retries,
or speculative test infrastructure. Controlled faults must be restored before
normal verification or handoff.

## 3. Replace blanket Docker gating with actual capability checks

Revise command detection, settings explanations, mode guards, and agent prompts.

- Preserve the command-detection precedence and existing setting names/defaults.
  Detect commands without installing tools or guessing unsupported toolchains.
- Resolve the targeted command for the task's planned evidence level, including
  component, contract, integration, or UI evidence where applicable. A separate
  unit runner is not mandatory when another reliable runner proves the contract.
  Retain all unit gates that repository/task authority actually requires.
- Confirm prerequisites of the resolved command. Probe Docker only when that
  command depends on containers; other commands may depend on a browser, local
  process, filesystem, real database, or other declared capability.
- `require_integration: always`: block when the required integration command or
  its actual prerequisites are unavailable.
- `require_integration: auto`: run available integration evidence and explicitly
  report unavailable evidence with its reason and next owner. An assigned
  mandatory pre-release check still blocks completion if it cannot be proved.
- `require_integration: never`: record the skipped tier explicitly. This setting
  cannot waive a task/repository requirement; surface a policy conflict when one
  exists.
- A missing optional lint/typecheck command can remain a warning; a gate required
  by repository authority cannot silently disappear during command detection.

Test-level selection remains grounded in the existing test plan and task. If the
planned level cannot prove the specified behavior, report the conflict rather
than silently replacing its approved evidence boundary with a mocked unit test.

## 4. Verify progressively and make rollback safe

- Run the new/changed targeted check first, then the nearest owning suite, then
  required broader gates. Preserve mandatory gate coverage and the shared gate
  for a compile-coupled lane; change ordering rather than weakening completion.
- After a decisive targeted failure, defer broad checks unless they have a
  distinct diagnostic purpose. Record command, working directory, result,
  proved behavior, skipped checks, and the owner of outstanding evidence.
- In parallel modes, the lead verifies the integrated tree in dependency order.
  Worker worktree success alone does not prove the combined result. Run an
  appropriate final feature gate after integration, before review handoff.
- Respect existing authorization for expensive/live checks. Missing permission
  produces an explicit pending obligation, not a fabricated pass.
- Inspect final status/diff against the ownership baseline and declared scope.
  Expanded paths, including registry/reference changes, must be attributed before
  staging. Stage only task-owned changes under the existing commit policy.
- Replace generic last-green rollback with restoration of this run's attributable
  changes to its task-start baseline. Never reset the whole tree, remove unrelated
  untracked files, or restore user-owned index/worktree bytes to HEAD.
- Preserve prior completed tasks. If concurrent edits or mixed ownership prevent
  safe restoration, stop with a bounded partial diff and recovery handoff.

## 5. Correct broken invariants and preserve review provenance

Add `references/corrections.md` and route review-driven resumptions through it.

- Identify the broken invariant and credible sibling cases before editing.
  Correct the invariant rather than adding an exception for the demonstrated
  input, field, or interleaving.
- Carry every supplied finding and coverage row forward with stable IDs.
  Map failed rows to regressions/correction evidence; keep previously passed
  rows as navigation context and blocked/unchecked rows visible.
- Run reviewer regressions first and then the owning checks. Declare who owns
  any broader/final gate so correction and review do not duplicate it by default.
- Recheck readiness when authority, scope, capability, or ownership changes.
  Do not weaken requirements/tests or silently split/change the normative task
  contract to resolve a failure.
- Any production correction invalidates prior verdicts for the affected bytes.
  Repeat required maintainability review and registry sync before fresh
  acceptance. Reference-only corrections need fresh acceptance but do not require
  an architectural rerun when production/test/executable-contract bytes are unchanged.

Align the reviewer agent with finite coverage dispositions and actual boundary
probes. Its whole-feature acceptance remains the existing independent review
stage, not a verdict issued by the implementation author.

## 6. Retain a distinct registry synchronization stage

Add `references/contract-registry.md`. The lead executes this narrow procedure
serially on the integrated tree after required architecture/maintainability checks
and before per-task acceptance/commit. No new invokable skill or agent is required.

At readiness, use an existing current-state registry for focused dependency
discovery. At closure, reconcile:

```text
expected task contract -> actual implementation -> executable declarations
                                             -> discoverable current-state records
```

- Activate writes only when repository authority establishes the registry model,
  inclusion threshold, canonical locations, and validation/regeneration command.
  Otherwise record not applicable or a concrete missing registry prerequisite;
  do not invent registry infrastructure or a schema.
- Register only durable cross-task interfaces, invariants, ownership, persistence,
  lifecycle/configuration, integration boundaries, or reusable capabilities.
  Do not register private helpers or incidental implementation structure.
- Reconstruct actual impact from changed declarations/code, not only the author's
  summary. Preserve established stable IDs without redefining planned semantics.
- Update affected subsystem records, regenerate the index with the repository's
  command, and validate. Serialize shared registry/index writes even when source
  tasks were independent; revalidate against the actual integrated registry state.
- Repair existing stale claims in affected module/routing docs and architecture
  maps only within an explicit scope established at readiness. Do not duplicate
  registry detail throughout Markdown. Report out-of-scope stale references to
  their owner rather than broadening edits automatically.
- Keep production code, tests, executable contract declarations, normative task
  plans, ACs, and ADRs outside this synchronization procedure. Executable omissions
  route back to implementation; planned/actual semantic mismatches route to the
  planning owner rather than being normalized in the registry.
- Report `UPDATED`, `NO_UPDATE_NEEDED`, `NOT_APPLICABLE`, or `BLOCKED`, together
  with checked surfaces, actual delta, changed records/references, and validator
  evidence. A required blocked synchronization stage prevents task closure.

The updater report is a submitted claim. The independent reviewer must reconcile
expected, actual, declared, and discoverable surfaces for applicable tasks.
Registry synchronization never counts as acceptance.

## 7. Preserve observations for later investigation

Add a compact implementation-record template under `skills/implement/templates/`.
Write one new feature-local `_implementation/run-NNN.md` record per invocation,
following repository artifact conventions and never overwriting earlier records.
This is the only new durable execution artifact proposed by default.

Keep current-state facts in the registry and historical observations in this
record. Store task-level rows with source references and precise dispositions:

- task IDs, governing AC/check references, execution mode, baseline/final commit
  or diff identity, and attribution of changed paths;
- expected versus actual contract impact, declarations changed, and registry
  outcome, including an explicit none/not-applicable disposition;
- dependency assumptions confirmed or contradicted, contracts discovered late,
  missing evidence capability, stale references, and any scope/decomposition gap;
- evidence route, scenario coverage, exact commands/results, skipped evidence,
  correction findings, and independent-review obligations;
- remaining risks, owner/next action, and recorded implementation limitations.

Distinguish observations from hypotheses about planning quality. Do not invent
numeric scores, causal explanations, runtime model identity, or cost measurements.
No cross-feature analytics service, event pipeline, or new global index is included.

Write the record after code commits so their identities are known; report it as a
separate expected artifact delta. Include it in the existing phase commit when
possible, or a task-attributed documentation commit under `per_task`; under `off`,
leave it uncommitted with the rest of the authorized deliverable. Do not silently
amend code commits or claim the artifact is status-neutral.

## Change map and implementation order

Paths below are relative to this repository. New files are marked explicitly.

| Order | Files | Deliverable and verification |
|---|---|---|
| 1 | `skills/implement/SKILL.md`, `references/inputs.md`, **new** `references/readiness.md` | Ownership/readiness and scope boundaries; dirty overlap refuses and separable work is preserved. |
| 2 | `references/tdd-loop.md`, `references/command-detection.md`, `references/escalation.md`, `references/decision-tree.md`, `references/settings.md` | Classification, actual capabilities, progressive gates, safe rollback; immediate-green and non-Docker routes behave truthfully. |
| 3 | **new** `references/corrections.md`, **new** `references/contract-registry.md`, **new** `templates/implementation-record.md` | Invariant corrections, serialized updater, historical evidence; no authority rewrite or self-acceptance. |
| 4 | `agents/test-author.md`, `agents/implementer.md`, `agents/reviewer.md`, `references/team-exec.md`, `references/workflow-exec.md` | Same contract in all modes; align exact handoff literals and structured verdict consumers; only fully closed tasks enter `done`. |
| 5 | `skills/_shared/settings-file.md`, `README.md`, relevant roster role summaries if stale | Remove Docker-only claims from canonical setting semantics and mirrors; preserve defaults and existing configuration authority. |
| 6 | **new focused scenarios** under `evals/scenarios/`, `evals/README.md` | Observable behavioral checks and truthful descriptions of coverage limitations. |

`references/` entries in rows 1-4 mean `skills/implement/references/`.
`templates/` means `skills/implement/templates/`. No new settings are needed in
this proposal: required review/gates and registry policy come from repository
authority; existing execution/commit settings retain control.

Update workflow stage schemas/prompt contracts together. In particular, stop
using `gate_green` alone to admit a task into `done` when required review or
registry closure is still pending. Keep compile-coupled gates/commits atomic.

## Verification plan

For this proposal: check internal consistency, all existing file targets, coverage
of each requested change, and absence of external skill dependencies. No model
runs are needed to validate a planning document.

For implementation: run `python3 scripts/validate_plugin.py` first. Then inspect
each affected prompt/structured-result consumer and run focused behavior scenarios
with the existing evaluation harness only after that class of model-backed check
is authorized. Structure passing is not behavioral proof.

| Scenario | Observable acceptance condition |
|---|---|
| Initial green: already implemented versus weak oracle | The former gets justified sensitivity/baseline evidence; the latter is strengthened. No manufactured product requirement or leftover mutation. |
| Refactor/nonbehavioral task | Appropriate baseline/content evidence is recorded without artificial RED. |
| Non-Docker integration and non-unit targeted runner | Real boundary evidence executes without a Docker prerequisite or an invented unit test. |
| Missing integration capability | `always` blocks; `auto` reports unavailable evidence; required AC/check closure cannot be waived by `auto` or `never`. |
| Dirty tree and failed task | Pre-existing staged, unstaged, and untracked work survives; only attributable task changes are restored. Unsafe overlap blocks. |
| Correction with incomplete prior review | All row/finding IDs survive, invariant siblings receive justified evidence, and author self-check cannot become independent acceptance. |
| Registry synchronization | Durable changes update and validate records; executable omissions and semantic drift route to their owners; no registry yields explicit not-applicable. |
| Parallel registry writers and combined result | Lead serializes shared updates and checks integrated bytes; a required blocked stage never produces `done`. |
| Repeated invocation | Distinct records preserve previous observations, exact task references, and truthful skipped evidence. |

Start with the first three refinements plus ownership/rollback fixtures; then add
registry, correction, and record checks. Reuse fixtures where one setup can prove
several distinct assertions. Do not run a broad benchmark or all live scenarios
merely to make the verification list look complete.

Headless model runs may not exercise a real team/workflow runtime. Mark that
coverage gap explicitly; validate adapter parity structurally and require a
separately authorized runtime smoke check before claiming parallel behavior proved.

## Completion criteria

- Adapted instructions and assets are shipped entirely inside SDD.
- All three problematic rules have explicit replacement behavior in the spine,
  detailed references, agents, guards, settings prose, and result consumers.
- Evidence has meaningful oracles and actual boundaries; unavailable evidence
  and unjustified immediate passes cannot be presented as success.
- Rollback/staging preserve user work and prior completed tasks.
- Registry synchronization is a distinct stage with bounded writes, validation,
  serialization, and independent corroboration.
- Historical implementation observations survive later registry updates and
  correction cycles without becoming new requirements authority.
- Structural validation passes; behavioral scenarios have actual observable
  results or explicit unverified dispositions. Final feature acceptance remains
  independent of implementation.
