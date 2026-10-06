# Foundation Plan

## Baseline

- Runtime/build: Markdown plugin assets in `skills/` and `agents/`; shell distribution/eval scripts; standard-library Python validator. No application compilation step was found in the surveyed authorities.
- Existing run command: invoke an installed SDD skill in a supported host; local model-backed scenarios use `./evals/run.sh <scenario>`. There is no application server to start.
- Existing focused verification: `python3 scripts/validate_plugin.py`; focused scenarios have fixtures, prompts, and rubrics under `evals/scenarios/`.
- Existing full verification: no single full local command. `.github/workflows/validate.yml` combines the validator, legacy-reference check, installer syntax/ShellCheck, and Linux/macOS install/reinstall/failure/uninstall smoke checks. Model evals are intentionally outside CI.
- Existing architecture/maintainability gate: `python3 scripts/validate_plugin.py` enforces manifests, shared-source conventions, references, invocation forms, and cross-skill consistency. `CONTRIBUTING.md` supplies the short maintainability contract.
- Existing repo instructions/maps: `AGENTS.md`, README repository layout, and `CONTRIBUTING.md`. No current root architecture map or implemented-contract registry was found in the surveyed paths; fixture maps and development-skill schemas are not live project authorities.
- Existing CI: `.github/workflows/validate.yml`.
- Config/state: canonical generated consumer settings in `skills/_shared/settings-file.md`; only `config` changes settings values. Installer-generated host copies are derivatives. Eval run state lives in temporary fixture and metadata directories. No SDD application datastore/migration system is needed; migration promotion is behavior in consumer repositories.
- Development diagnostics: per-check validator output; eval workdir path, run JSON, generated judge prompt, and console verdict. Judge exit/validation evidence is incomplete (see FND-1).
- Product/runtime calls AI/LLM/model in data/process flow: **yes**. The product consists of model-executed workflows, and its eval runner invokes both a worker and a judge. This is separate from merely using a coding agent to maintain SDD.
- Observed baseline: `python3 scripts/validate_plugin.py` passed, exit 0, 480 checks. No live eval or installer smoke run was performed.

## Capability decisions

| Capability | Status | Evidence | Minimum change | Verification |
|---|---|---|---|---|
| Bootstrap/runtime | REUSE | `install.sh`, README install/first-run instructions | Preserve existing host installation and local-source mode | Existing CI installer checks; not rerun for this documentation change |
| Verification | REPAIR | `evals/run.sh` ignores worker exit and extracts judge verdict by text matching | FND-1: deterministic validation of harness outcomes plus offline fake-runner checks | Focused offline tests described below; plugin validator |
| Repo navigation | REUSE | README layout, `CONTRIBUTING.md`, `AGENTS.md` | Read these plus the bootstrap artifacts; no parallel map needed | File anchors and authority classifications in these documents |
| Implemented-contract discovery | DEFER | Shared references/validator already expose current authorities; no SDD registry model established | Do not invent a registry as a prerequisite for this extension | Extension must handle consumer registry absence explicitly; registry infrastructure is outside foundation scope |
| Development diagnostics | REPAIR | Worker JSON is retained, judge result and worker status are not reliably preserved | Fold minimal status/validation evidence into FND-1 | Offline failure tests retain inspectable worker/judge outcomes |
| Configuration/state | REUSE | Canonical settings and temporary eval workspaces | Preserve defaults, owners, and generated-file conventions | Existing settings/installer checks |
| Datastore/migrations | N/A | Plugin uses repository artifacts; no product database | None | No datastore provisioned |
| Automation/CI | REUSE | Existing deterministic validation and installer matrix | No new CI service or full verification wrapper | Existing workflow remains canonical |
| Product/runtime AI foundation | REPAIR | Model workflow plus worker/judge CLI boundary | `ai-flow-foundation: REQUIRED`; decisions recorded in `docs/ai-foundation.md`, FND-1 closes the offline harness gap | AI document coverage and offline response/error cases |
| Maintainability / architecture guardrails | REUSE | Existing validator and contribution contract | Reuse the canonical gate; do not select new dependency tooling | Validator passes |

## Authorized foundation changes

These are bounded materialization instructions, not claims of completed implementation.

1. **FND-1 — Make evaluation outcome validation testable without a live model.**
   - Capability/problem: A model judge's text must not turn missing evidence or an invalid result into a successful harness exit.
   - Evidence: `evals/run.sh` uses `|| true` after the worker call, extracts the final result from object/array envelopes, and finds a `PASS` verdict with `sed` rather than validating the judgment object. Existing behavioral scenarios require paid model calls; there is no offline harness test suite in the surveyed layout.
   - Smallest sufficient change: Keep the current `claude` CLI seam and fixture runner. Validate the existing judge response shape and allowed verdict/check dispositions deterministically, retain process status separately from the observable scenario outcome, and fail closed on invalid/missing judge evidence. A deliberately refused worker scenario may still be evaluated against its rubric; worker nonzero status must not be silently discarded or equated with an expected refusal. Preserve raw worker/judge evidence and validation failure diagnostics.
   - Files likely affected: `evals/run.sh`, a small parsing helper under `evals/` only if needed, new `evals/tests/` fixtures/tests, and `evals/README.md` for the offline command and outcome semantics.
   - Verification/DoD: A documented offline command exercises the real harness through a temporary PATH-injected fake `claude`; no credentials or provider call. Cover valid object/array envelopes, malformed JSON, missing fields, unexpected verdict, empty response, worker/judge process failure, a refusal scenario, and repeated runs in distinct workspaces. An invalid judge response cannot return success. `python3 scripts/validate_plugin.py` still passes; `bash -n evals/run.sh` passes.
   - Why before product planning: Stronger behavioral evidence cannot safely rest on an unvalidated model verdict; a deterministic seam separates harness faults from failures of the extension itself.
   - Reversible: yes; localized harness/tests/docs changes, no new product runtime or settings.

## Explicitly deferred

- All extension behavior, detailed agent prompts, task status schemas, rollback, registry synchronization, and historical implementation records remain in extension planning.
- Resolve the existing review findings in `docs/project-plan-review.md` through plan correction, not bootstrap. Review history is evidence; it does not override the owner's direction.
- A new SDD implemented-contract registry, new architecture tooling, and a parallel navigation document are unnecessary for this bounded foundation.
- Comprehensive telemetry, a new provider SDK, automatic retries, analytics, and benchmark expansion.
- Live model evaluations and real team/workflow runtime smoke checks require explicit authorization. No permission is inferred from the thoroughness priority.

## Materialization handoff

Read:

- `AGENTS.md`, `CONTRIBUTING.md`, README repository layout.
- `docs/project-charter.md`, this plan, and `docs/ai-foundation.md`.
- `docs/direction-implementation-extension.md` for confirmed versus unresolved owner choices.
- `evals/run.sh`, `evals/judge-prompt.md`, and `evals/README.md`.
- `IMPLEMENT-EXTENSION-PLAN.md` and `docs/project-plan-review.md` for scope context only.

Use `repo-foundation` to materialize **FND-1 only**, preserving the current CLI seam and scenario semantics. No architecture-guardrails materialization is required because the existing capability is REUSE. The AI-foundation prerequisite and FND-1 implementation evidence are documented in `docs/ai-foundation.md`; extension seams remain proposed.

Required verification: first the offline harness tests, then shell syntax and the canonical validator. Do not run model-backed checks, install into the owner's profile, or broaden to unrelated installer smoke checks for this change. Afterwards, use `foundation-readiness-review` before proceeding to extension planning/implementation.

UNKNOWN values that must remain unknown: live runtime/model/budget, first demonstration repository, and unconfirmed supporting priority order. Do not resolve extension-plan findings by silently choosing product semantics here. No feature implementation is authorized by this handoff.

## FND-1 materialization evidence

Implemented in `evals/run.sh`, `evals/validate_response.py`, and `evals/tests/test_harness.py`;
commands and diagnostics are documented in `evals/README.md` and routed from `CONTRIBUTING.md`.
The pre-change regression returned success for PASS judgments with missing checks or invalid
dispositions. The repaired harness rejects those results and retains worker/judge process
status separately from the judgment, including for expected refusal scenarios.

- `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s evals/tests -v`: 6 tests pass.
- `bash -n evals/run.sh`: pass.
- `python3 scripts/validate_plugin.py`: 480 checks pass.
- Live evals and installer smoke checks: not run, per the handoff constraints.

Next: fresh `foundation-readiness-review` before extension planning/implementation;
this implementation evidence is not an independent readiness verdict.
