# AI Flow Foundation

This is a foundation decision record for an existing model-executed plugin. REUSE means inspected scaffold evidence; ESTABLISHED means a foundation rule recorded here; IMPLEMENTED identifies FND-1 behavior verified offline. Detailed extension behavior remains proposed.

## AI boundaries

| Boundary | Purpose | Provider seam | Input contract | Output validation | Status |
|---|---|---|---|---|---|
| Shipped skill execution | Guide a host agent from approved artifacts to changes/review | Host mechanisms described in `skills/_shared/tool-adapters.md` | Existing skill inputs, task artifacts, local authority | Existing gates and independent feature review; exact changed result contracts stay in feature design | REUSE |
| Eval worker | Execute one scenario in a disposable repository | `claude` invocation in `evals/run.sh` | Scenario `prompt.txt`, `fixture/`, checkout via `--plugin-dir` | CLI envelope extraction plus observed repository outcome; process status remains distinct | IMPLEMENTED; FND-1 offline tests |
| Eval judge | Assess the observed outcome against its rubric | Second `claude` invocation in `evals/run.sh` | `evals/judge-prompt.md`, scenario rubric, tree/history/diff/message evidence | Deterministic JSON contract validation at the runner boundary | IMPLEMENTED; `evals/validate_response.py` |

## Deterministic shell

```text
scenario selection and fixture baseline
-> worker model call in disposable repository
-> CLI-envelope parsing and observed outcome capture
-> rubric/evidence preparation
-> judge model call
-> CLI-envelope and verdict/check validation
-> explicit success/failure and retained diagnostics
```

Structural plugin validation remains a separate deterministic check. The harness does not prove interactive or real parallel-host behavior merely by producing a valid judgment.

## Provider/model access

- Adapter/interface — REUSE: executable `claude` on PATH, called at the two explicit runner locations; host adapters for shipped skills remain unchanged.
- Real-provider implementation — REUSE: installed/authenticated host CLI. No SDK or direct provider integration is added.
- Test fake/fixture implementation — IMPLEMENTED: temporary fake executable in `evals/tests/test_harness.py` test setup, replacing `claude` through PATH only for the offline test subprocess.
- Configuration source — REUSE: `SDD_EVAL_MODEL` and `SDD_EVAL_MAX_TURNS` in `evals/run.sh`; consumer settings retain their existing separate authority.
- Secret handling — ESTABLISHED: credentials stay with the host CLI. Offline tests need none. Do not print auth state or copy secrets into fixtures or captured metadata.

## Validation

- Structured-output mechanism — REUSE: CLI JSON may be an object or an array whose last message carries `result`; the judge result is expected to encode a verdict and checks (`evals/README.md`, `evals/judge-prompt.md`).
- Schema/parser location — IMPLEMENTED: `evals/validate_response.py` validates both responses at `evals/run.sh`'s boundary. Required check fields derive from the judge prompt; the check count derives from numbered rubric items. Rubric meaning remains model-judged.
- Invalid-output behavior — ESTABLISHED: malformed, empty, incomplete, or unexpected output cannot yield success; preserve diagnostics and return failure. A successful parse does not prove rubric satisfaction or negate a provider/process error.
- Worker output — ESTABLISHED: record execution status and repository evidence separately. A refusal can be the intended scenario outcome; an unexplained invocation failure is not proof of protocol refusal.
- Exact changed implementation-agent result contracts — TBD-BY-FEATURE: remain in existing `skills/implement/references/` and agent authorities. Do not redesign them here.

## Test seams

- Fixtures/fakes — IMPLEMENTED: `evals/tests/`, isolated temporary directories; existing live fixtures remain under `evals/scenarios/`.
- Injection mechanism — ESTABLISHED: subprocess-local PATH override, so both worker and judge calls receive deterministic queued outputs and process statuses. No live-host configuration changes.
- Focused test command — IMPLEMENTED: `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s evals/tests -v`, documented in `evals/README.md`.
- Required cases — ESTABLISHED: valid object/array envelope; malformed JSON; missing field; unexpected verdict/value; empty response; worker and judge failure/timeout-shaped evidence; expected refusal distinguished from transport failure; repeated invocation with separate workspaces. Deterministic timeout testing must not use paid calls or long sleeps.
- Retry/duplicate fixtures — N/A for automated retry, because the harness has none; repeated invocation isolation still requires coverage.

## Evals

- Needed for acceptance — REUSE: yes, model behavior affects the product; structural checks alone are insufficient.
- Eval dataset — REUSE: versioned scenario prompt, fixture, and observable rubric.
- Eval command — REUSE: `./evals/run.sh <scenario>`, only after authorization for paid/live checks.
- Result format — REUSE/REPAIR: existing verdict/check object, with deterministic validation added by FND-1; no new scoring system.
- Captured version metadata — ESTABLISHED: retain checkout identity/dirty state, scenario identity, and configured model when known alongside run evidence. Do not invent resolved model/provider identity when the CLI does not report it. Extensive metadata infrastructure is deferred.

## Observability

- Correlation/run ID — REUSE: distinct temporary work and metadata directories per scenario run.
- Operation/boundary — ESTABLISHED: distinguish worker, evidence collection, and judge in diagnostics.
- Provider/model — REUSE: configured override; actual resolved identity remains UNKNOWN unless returned by the host.
- Latency/status — ESTABLISHED: process status must be retained by FND-1. Basic duration may be recorded locally if needed for failure diagnosis; a telemetry service is deferred.
- Validation result — ESTABLISHED: parser failure and judgment failure remain separate, inspectable outcomes.
- Retry count — N/A: no harness automatic retry.
- Prompt/response capture policy — REUSE/REPAIR: existing worker JSON and judge input live outside the disposable repository; FND-1 retains judge output/status. Fixtures must contain synthetic data. Real-repository demonstrations require the owner's authorization for what may leave the environment.

## Retry/state/side effects

- Retry policy — ESTABLISHED: do not introduce automatic model retries. A new invocation uses a fresh fixture/workspace; expensive reruns require existing authorization.
- Idempotency boundary — REUSE: separate work/meta directories; no replay against the owner's repository in offline or fixture evals.
- Persisted state owner — REUSE: the harness owns disposable fixture repositories and diagnostic directories. Consumer task state/commit ownership stays with the existing implementation engine; changes are TBD-BY-FEATURE.
- Side-effect gate — ESTABLISHED: deterministic fixture/input checks precede calls; validate judge output before reporting success. Worker edits occur in the disposable workspace before judging, not in the owner's checkout. The harness cannot enforce every action of a host agent; no stronger isolation claim is made.
- Human approval — REUSE: authorization for paid/live/runtime checks; real project edits follow repository authority and task scope; merge remains owner-controlled.

## Repo-foundation handoff

- Status: FND-1 materialized and verified offline; fresh foundation-readiness review remains the next handoff. Live evaluation remains unapproved.
- Authority artifacts: `docs/project-charter.md`, `docs/foundation-plan.md`, source instructions and contribution conventions.

### Established or reused behavior

| Concern | Evidence | Status |
|---|---|---|
| CLI worker/judge seam and fixture isolation | `evals/run.sh` | REUSE |
| Versioned quality examples and rubrics | `evals/scenarios/`, `evals/judge-prompt.md` | REUSE |
| Structural/maintainability gate | `scripts/validate_plugin.py`, `CONTRIBUTING.md` | REUSE |
| Invalid evidence cannot be success; no automatic replay into owner work | `evals/run.sh`, `evals/validate_response.py`, `evals/tests/test_harness.py` | IMPLEMENTED; offline failure and isolation cases pass |

### Materialized foundation change

| Authorized change | Files likely affected | Verification |
|---|---|---|
| FND-1: deterministic verdict validation, process/error diagnostics, minimal metadata, and offline fake-runner tests | `evals/run.sh`, `evals/validate_response.py`, `evals/tests/`, `evals/README.md` | Offline suite: 6 tests pass; `bash -n evals/run.sh`: pass; `python3 scripts/validate_plugin.py`: 480 checks pass |

### Handoff constraints

- Non-goals: extension prompts/status schemas, host-adapter redesign, provider SDKs, retry orchestration, telemetry service, new registry, live model runs.
- Values that must remain unknown: actual live model/provider when unreported, live budget/permission, demonstration repository, unresolved owner priority choices.
- Blockers: none for offline FND-1; the existing extension-plan review remains an obligation before feature implementation.
- Contract discovery: the implemented CLI substitution and verdict-validation seams are documented in `evals/README.md`; no repository registry policy exists. Planned extension seams must not be registered as implemented.

## Deferred to feature design

- Detailed implementation prompts, task/result schemas, routing, retry/correction workflows, registry lifecycle, and execution-record semantics.
- Interactive and real team/workflow evidence; paid evaluation authorization and scenario selection.
