# Foundation Readiness Review

## Verdict

`READY_WITH_NOTES`

Reviewed on 2026-10-06 against revision `ec46b46c11c096c3bedf3b49f86a4abcaf35a6a6`
and the current working tree. The engineering foundation is sufficient for another
agent to enter, navigate, verify locally, and continue extension planning. This is
not approval of the proposed extension or evidence of its runtime behavior.

Sources: `docs/project-charter.md`, `docs/foundation-plan.md`,
`docs/ai-foundation.md`, `AGENTS.md`, `README.md`, `CONTRIBUTING.md`,
`.github/workflows/validate.yml`, manifests, installer, plugin validator, eval
runner/parser/tests/guide, and the shared host-adapter conventions. The direction,
extension proposal, and existing plan review were read for scope and handoff status
only. No root architecture map or ADR set is required by this reused foundation;
README layout and CONTRIBUTING provide its map and constraints.

Existing owner changes were preserved: modified `.gitignore`, `CONTRIBUTING.md`,
`evals/README.md`, and `evals/run.sh`; untracked `AGENTS.md`, extension proposal,
foundation/planning documents, offline tests, and response validator. This review
adds only this report. Installed `.agents/skills/` copies are development tooling,
not shipped plugin source.

## Command verification

| Capability | Command | Result | Notes |
|---|---|---|---|
| Bootstrap/install sanity | Offline suite below | PASS, limited | Required Python/Bash/git/jq tools work; real harness bootstraps disposable fixture repositories. No dependency repair needed. |
| Host installation | CI's `./install.sh <tool> --src . --prefix <temporary-dir>` matrix | NOT RUN | Explicitly excluded by foundation handoff; no owner-profile installation or installer change in FND-1. CI definition inspected, not claimed executed. |
| Build/typecheck | N/A | N/A | Markdown plugin and standard-library Python/shell tooling; no application compilation/typecheck command claimed. |
| Focused/smoke test | `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s evals/tests -v` | PASS | Six tests, 7.479 seconds; subprocess cases cover both model boundaries without a live CLI. |
| Normal local structural verify | `python3 scripts/validate_plugin.py` | PASS | 480 checks, exit 0. Canonical contributor gate. |
| Full CI verification | `.github/workflows/validate.yml` | NOT RUN | No single full local wrapper is claimed. CI additionally covers legacy references, installer syntax/ShellCheck, and Linux/macOS installation lifecycle. Installer expansion is excluded by the handoff. |
| Lint/static, changed harness | `bash -n evals/run.sh` | PASS | Exit 0; plugin structural/static rules also pass. |
| Architecture/maintainability gate | `python3 scripts/validate_plugin.py` | PASS | Representative negative sentinel proved separately below. |
| Run/boot | Real `evals/run.sh` via offline suite | PASS, limited | Fake worker/judge process flow exercised. No server exists; installed-host and interactive runtime smoke remain unverified. |
| Migration smoke | N/A | N/A | No plugin datastore/migration tool. Consumer migration instructions are outside this foundation review. |
| AI fake/fixture test | Offline suite above | PASS | Invalid envelopes/judgments, valid FAIL, process status 1/124, expected refusal, repeated-run isolation and retained diagnostics. |
| AI live eval smoke | `./evals/run.sh <scenario>` | NOT RUN | Paid/non-deterministic; explicit authorization deferred in foundation and AI documents. Fake smoke does not establish model behavior. |

## Agent-legibility check

- Project purpose discoverable: README describes the plugin and staged workflow;
  charter scopes the proposed implementation extension and its non-goals.
- Canonical commands discoverable: CONTRIBUTING routes to the structural validator
  and eval guide; the guide documents offline and live commands, dependencies,
  outcome semantics, and diagnostics. Foundation plan names CI as the broader gate.
- Placement rules discoverable: `skills/<name>/` owns stage instructions,
  `skills/_shared/` owns shared authority, `agents/` owns shipped roles,
  `scripts/` owns structural tooling, and `evals/` owns runner/scenarios/tests.
- Architecture/current constraints discoverable: README layout, CONTRIBUTING,
  shared references, and foundation documents distinguish reused substrate from
  planned extension behavior. No empty application abstractions were introduced.
- Maintainability contract/gate discoverable: CONTRIBUTING names the executable
  gate and source ownership, relative-link, shared-authority, and portability rules.
- Generated vs editable files clear: shipped sources differ from installer-generated
  host copies and local development skills. Consumer settings authority is
  `skills/_shared/settings-file.md`; only the config skill changes values.
- Failure diagnostics available: validator names failing rules; eval guide names
  separate work/evidence directories, raw responses/stderr, process statuses,
  validation errors, judgment, metadata, and full diff evidence.
- Protected work discoverable: charter and foundation handoff prohibit product
  implementation in foundation work, owner-profile installation, and unauthorized
  live checks; generated settings and existing owner changes have explicit owners.

## Architecture / maintainability guardrails

- Canonical command: `python3 scripts/validate_plugin.py`, also used by CI.
- Policy/config source: executable checks in `scripts/validate_plugin.py`,
  contributor checklist, manifests, and canonical shared references.
- Mode: equivalent to clean mode; all enforced checks must pass. No debt baseline
  or baseline-refresh bypass exists.
- Hard rules versus advisory signals: validator `FAIL` output produces nonzero
  exit; contribution guidance such as the approximate skill-spine length target
  is advisory, not a measured universal threshold. The gate checks structure and
  selected consistency contracts; it cannot establish semantic instruction quality.
- Exceptions: explicit template-runtime link allowlists/placeholder handling in
  the validator, not legacy violation baselines. These distinguish generated
  feature paths from actual source links; feature work must not use them to hide
  newly broken source references.
- Required semantic reviewer: no blanket focused maintainability review is imposed
  on every source task by the current contributor contract. If a task requires it,
  `.agents/skills/task-implementation-flow/task-maintainability-review/SKILL.md`
  is available. Existing whole-feature review remains a separate shipped stage;
  extension changes to independence policy remain planning work.
- Representative failure-sentinel evidence: copied source and required manifests
  to a disposable temporary fixture, changed only its Codex manifest version to
  `0.0.0`, and ran the canonical validator. It returned exit 1 with exactly one
  failure: `.codex-plugin/plugin.json version '0.0.0' != plugin.json '2.3.0'`.
  Restoring the original fixture manifest returned exit 0 and 480 passing checks.
  The source checkout was never mutated for this exercise; its gate then passed
  again with 480 checks. Temporary fixture cleanup completed.
- Local/CI parity: same structural command. CI has additional installer checks;
  local FND-1 verification includes offline harness tests not currently in CI.

## AI foundation check

- Provider seam: two explicit `claude` process invocations in `evals/run.sh`;
  shipped skill execution uses host adapters, without a new provider SDK.
- Deterministic fake/fixture: temporary PATH-injected fake CLI supplies queued
  worker/judge responses to the real runner in isolated test subprocesses.
- Output validation: `evals/validate_response.py` validates object/array CLI
  envelopes and judge verdict/check shape, count, boolean dispositions, and
  consistency. Rubric meaning remains model judgment.
- Retry/idempotency: no automatic retry. Repeated invocations use distinct fixture
  repositories and evidence directories; tests verify separation. No replay into
  owner work is introduced. Process errors cannot be overridden by a PASS judgment.
- Trace/debug path: worker/judge raw JSON, stderr, status, validation diagnostics,
  extracted result, verdict, judge prompt, metadata, and diff evidence are retained
  outside the fixture repository. Tests verify key retained evidence.
- Eval seam: versioned scenarios with fixture/prompt/rubric and explicit live CLI
  command. Status 124 coverage simulates timeout-shaped evidence; no actual timeout
  or model retry policy is claimed. Fake tests prove the harness, not host behavior.
- Implemented-contract discovery: registry explicitly deferred by foundation
  decisions. Current harness seams are documented in the eval guide and concrete
  source paths; future consumer registry synchronization is not represented as
  implemented. No registry validator or stable-ID lookup is required here.

## Blockers

None for engineering foundation readiness within the documented offline scope.

## Notes

1. `docs/project-plan-review.md` remains `CHANGES_REQUESTED`, and the extension
   proposal remains proposed. Resolve that obligation before implementation;
   this review does not adjudicate its findings or substitute for plan verification.
2. Root `AGENTS.md` routes local skill installation only. Project commands and
   foundation context are discoverable through README/CONTRIBUTING and docs,
   but AGENTS does not directly link those entry points. This is navigation friction,
   not a missing foundation capability.
3. Offline harness tests are a documented local gate, not yet part of CI. Their
   current pass provides handoff evidence; the existing CI workflow alone does not
   protect FND-1 from future regressions.
4. Live model/interactive/parallel-host behavior and the broader installer matrix
   were not exercised. These limitations match explicit foundation constraints;
   they must remain visible when selecting later feature evidence.

## Recommended delivery route

`PERSONAL_FLOW`

### Reasons

- Next work can be bounded around correcting the existing proposal before any
  implementation. Native skill/reference ownership, settings, and structural gates
  already constrain the solution; no new service/schema/API foundation is needed.
- Subsequent extension changes can use explicit bounded tasks and progressive
  evidence while preserving required independent reviews. Foundational AI
  involvement alone does not justify a full specification pipeline.
- Escalate only if plan correction exposes cross-cutting decisions that cannot be
  localized safely. Existing planning artifacts remain inputs, not approved scope.

### Route availability

- Required entry skill: `sdd:task-brief-designer`.
- Availability evidence: current skill catalog and project-local
  `.agents/skills/task-implementation-flow/task-brief-designer/SKILL.md`.
- Fallback: N/A; recommended entry is available. Shipped `skills/specify/SKILL.md`
  and README document the repository's SDD entry should escalation become necessary;
  this review does not install or invoke it.

### Next step

Use `sdd:task-brief-designer` to bound correction of the extension proposal against
the existing plan-review findings and persisted owner direction, then independently
reverify the corrected plan before creating implementation tasks. No detailed task
planning or product functionality review was performed here.
