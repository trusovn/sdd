---
name: plan-tests
model: inherit
effort: medium
agents: []
description: >
  Use to turn a feature's acceptance criteria into a test plan before any test is written — a
  table that maps every spec.md §5 acceptance criterion to at least one test, names the test
  levels (unit / integration / e2e / contract / load) without binding to a language or
  framework, and fixes the integration and data strategy. Triggers on "plan tests for {slug}",
  "test plan for {slug}", "how do we test {slug}", "test strategy for {slug}",
  "/sdd:plan-tests {slug}", "план тестів для {slug}", "як тестувати {slug}", "тест-план".
  Output: docs/features/{slug}/test-plan.md (separate file for M+), or inline in spec.md for
  XS/S per the size matrix. Also carries justified risk coverage, KPI measurement-readiness
  checks, and implementation checklist rows from discovery.md / sad.md. Hard-refuse if spec.md is
  missing → run `specify {slug}` first.
---

# Skill: plan-tests

Turns an already-specified feature into a **test plan**: a table that ties every acceptance criterion in `spec.md §5` to at least one named test, the levels those tests live at (unit / integration / e2e / contract / load), the integration strategy (a real dependency, spun up throwaway), and the test-data + cleanup approach. It also turns durable planning risks and KPI promises into verification work: risk coverage from `discovery.md` / `sad.md §11`, measurement readiness from `spec.md §7`, and implementation checklist rows that `implement` must close. The plan is written *before* a single test exists — the next stage, `implement`, reads this map and writes the red tests against it, not "however it seems". This file is the spine; the output scaffold lives in `templates/test-plan.md`.

This skill keeps only its own machinery. Question phrasing is **shared** → [`../_shared/ask-style.md`](../_shared/ask-style.md). Depth (inline in the spec vs a separate file) follows the **size matrix** → [`../_shared/size-matrix.md`](../_shared/size-matrix.md). It names test *levels*, never test *tools* — the concrete commands are detected by `implement` against the repo, not hard-coded here.

Plan prose follows `artifact_language` — the `## Test plan` heading (parsed downstream), test names and level tokens stay English → [`../_shared/artifact-language.md`](../_shared/artifact-language.md).

## Owner

QA + the engineer who will implement the feature (co-authors). QA drives the level breakdown and the edge/error cases; the implementing engineer confirms each acceptance criterion has a reachable test and that the integration strategy fits the repo. The Tech Lead signs off that no acceptance criterion is left uncovered.

## Inputs

- `<slug>` — the same feature slug every earlier stage used.
- **Gate (hard-refuse if missing):** `docs/features/<slug>/spec.md`. Its §5 acceptance criteria are the entire reason this plan exists — each one must map to a test. If `spec.md` is absent → STOP and point: «run `specify <slug>` first — the test plan maps its §5 acceptance criteria to tests».
- (Optional) `docs/features/<slug>/discovery.md` — read §§5–8 if present: domain edge cases, failure modes, risk register, and measurement seeds. This is durable planning context, not chat memory.
- (Optional) `docs/features/<slug>/tasks.json` — read if present to attach risk / measurement checks to existing task IDs. `tasks` usually runs before this stage; do not hard-refuse if it is absent.
- (Optional) `docs/features/<slug>/data-model.md` — the entity shapes tell you what test data to build and what to seed/clean per suite. Read it if present.
- (Optional) `docs/features/<slug>/sad.md` §6 sequence diagrams and §11 risks / technical debt — each drawn flow is an e2e candidate; each cross-participant boundary is a contract-test candidate; each retained High/Medium risk is a risk-coverage candidate.
- (Optional) `docs/features/<slug>/.size` — depth hint. Absent → default to M (separate `test-plan.md` file) **and say so loudly in the handoff** — «size M (default — no `.size`; run `/sdd:classify-size <slug>`)».

## Protocol

1. **Gate.** `test -f docs/features/<slug>/spec.md` → fail = refuse with the pointer above. Then read §5 (acceptance criteria — the rows of the coverage table), §6 (NFRs — which drive load tests), and §7 (KPIs — which drive measurement readiness). Read `discovery.md` §§5–8 if present, `tasks.json` if present, `data-model.md` if present, and `sad.md` §6 + §11 if present.
2. **Pick the output target.** Per the size matrix: **XS/S → write the plan inline in `spec.md`** as a short `## Test plan` section (AC coverage + edge cases, plus risk / measurement readiness / implementation checklist rows when upstream artifacts justify them — no separate file); **M+ → a separate `docs/features/<slug>/test-plan.md`** from the template. Confirm the target with one `AskUserQuestion` (phrasing per [`../_shared/ask-style.md`](../_shared/ask-style.md)) when `.size` is absent.
3. **Map levels — generic only.** Name test levels from a fixed vocabulary, never a tool or language: **unit** (pure logic — a rule, a calculation, a validator, no I/O), **integration** (the module against a real dependency it owns — DB, cache, queue), **e2e** (a full flow end to end, one per critical user story), **contract** (a boundary between two participants — an API shape or an event schema agreed by both sides), **load** (only when an NFR carries a number — throughput, p95 latency). **When `sad.md` frontmatter `target_surfaces` declares a UI surface** (`web-frontend` / `mobile-app` / `desktop-app`), add the frontend tiers — **component** (a UI component exercised in isolation), **visual-regression** (web — the rendered UI diffed against a baseline), **e2e-through-UI** (the flow driven through the real UI, not just the API). These are the **"testing trophy"**, the dominant frontend testing vocabulary (web.dev / Kent C. Dodds) — a vocabulary, not a mandate (→ [`../_shared/surfaces.md`](../_shared/surfaces.md)). Do not write tool names (no specific test runner, broker, visual-regression, or load tool) — `implement` detects what the repo already uses (e.g. Playwright / Storybook / a visual-diff tool).
4. **Core mapping (the contract of this skill) — user chooses the level per AC.** Build the AC→test table: **every acceptance criterion in §5 maps to ≥1 test.** For each AC, **propose a default level** from a heuristic (pure logic/rule/validator → unit; behaviour against a real dependency the module owns → integration; a full user-story flow → e2e; a cross-participant API/event shape → contract; and — when a UI surface is declared — a UI piece → component, a user-facing flow → e2e-through-UI), then **confirm the level(s) with the user** via one `AskUserQuestion` (multiSelect — an AC may fan out to several levels, e.g. unit for the rule + e2e for the flow), phrased per [`../_shared/ask-style.md`](../_shared/ask-style.md). The user's choice is authoritative and is recorded in the table's Level column; `implement` reads it to write the test at the right level (it does not re-decide). A criterion with zero tests is the cardinal anti-pattern. Name each test descriptively from the criterion's intent (e.g. `over-quota request is rejected`), not from any framework convention.
5. **Edge cases & error paths.** Every error/authorization acceptance criterion gets its own dedicated test row — never folded into the happy path. List the boundary and failure cases the spec implies (missing identifier, malformed input, dependency unavailable → the spec's fallback behaviour) as explicit rows with their expected outcome named in plain words (no status numbers, no error-code strings).
6. **Integration strategy — real, ephemeral dependency.** For integration tests, the default is **an ephemeral real dependency, e.g. a throwaway DB container** spun up for the suite and torn down after (testcontainers-style). Mocking the datastore is an anti-pattern — a passing mock is not a passing production. State the seed strategy (factories/fixtures for the data shape) and the cleanup boundary (per-test vs per-suite); without cleanup the suite goes flaky and blocks CI.
7. **Risk coverage — only when justified.** Build a `Risk coverage` section from `discovery.md` edge cases / failure modes / risk register, `sad.md §11`, and `spec.md §6.1` security/privacy/abuse cases. For every retained **High** or **Medium** risk (Open, Accepted, or still mitigated by planned work), either add a verification row with a stable `RISK-NN` check id or write a one-line `not test-covered` rationale with owner. Add security, accessibility, observability, analytics/instrumentation, exploratory/manual review, or rollout-monitoring checks **only when a source risk, mitigation, NFR, KPI source/event, or UI surface justifies that category**. Do not create a generic checklist.
8. **Measurement readiness — spec §7 is test-planning input.** For every `spec.md §7` KPI row, add a readiness row with a stable `MEAS-NN` check id that names the metric, source/event, baseline plan, target/timebox, decision threshold, owner, and review timing. If the KPI depends on emitted analytics, logs, metrics, dashboards, support tags, or manual review, add the smallest verification that proves the signal can be collected before release; product outcome values that can only be known after release become rollout-monitoring checks, not fake pre-release tests. If `discovery.md §8` has measurement seeds that are not in §7, either map them to a §7 metric or write `seed deferred` with owner / reason.
9. **Implementation checklist — carry non-AC checks into `implement`.** For every `RISK-NN` and `MEAS-NN` row, add one row to `Implementation checklist` with: check id, source row, existing `tasks.json` task hint if obvious, closure type (`RED test`, `gate check`, `release-readiness`, `rollout-monitoring`, `residual-risk decision`, or `deferred seed`), evidence required, and `Status = open`. If `tasks.json` is present and no existing task can plausibly own an executable pre-release check, mark the task hint `unassigned — update/split tasks before implement`; `implement` treats that as a blocker instead of silently dropping the row. If `tasks.json` is absent, use `assign before implement`.
10. **NFR → load.** For each §6 NFR that carries a number, write one concrete load scenario (target rate, duration, the metric and its threshold) and name the tool generically: **the load tool already in your repo, or e.g. k6 or Locust**. If no NFR carries a number, mark the load section `<!-- N/A: no numeric NFR -->` — do not invent a load test.
11. **CI placement.** Note which suites run where: fast suites (unit, contract) on every PR; the heavier ones (e2e, load) on a schedule or pre-release; manual/exploratory/readiness checks at the release gate; rollout monitoring after deployment when a KPI decision threshold depends on production evidence. The split is advice, not a pipeline config — `implement` and the repo's CI own the actual wiring.
12. **Socratic walk + write.** Walk the AC coverage table, risk coverage rows, measurement readiness rows, implementation checklist rows, and strategy choices with the 4-state actions from [`../_shared/ask-style.md`](../_shared/ask-style.md) (Accept / Fix / Save-as-OQ / Drop); on Fix, regenerate that one row (one round, second answer final). Maintain the edits-log per [`../_shared/socratic-loop.md`](../_shared/socratic-loop.md). On pass, write the plan to its target (separate file for M+, inline `## Test plan` for XS/S).
13. **Structural self-check** — per [`../_shared/self-check.md`](../_shared/self-check.md): re-read the written plan from disk and verify **9 items**: (1) every `spec.md` §5 AC id appears in the coverage table; (2) every error/authorization AC has its **own dedicated row** (not folded into a happy path); (3) every AC coverage Level value ∈ the fixed vocabulary {unit, integration, e2e, contract, load, component, visual-regression, e2e-through-UI}; (4) **zero tool names** in the plan (no runner / broker / visual-diff / load-tool name outside the single "e.g. k6 / Locust" allowance); (5) the load section carries numbers (rate + duration + metric + threshold) or the literal `<!-- N/A: no numeric NFR -->`; (6) every High/Medium risk from `discovery.md §7` / `sad.md §11` and every explicit `spec.md §6.1` security/privacy/abuse case has a risk-coverage row or an explicit `not test-covered` rationale with owner; (7) every `spec.md §7` KPI has a measurement-readiness row with source/event, baseline, decision threshold, owner, and review timing; (8) every `RISK-NN` / `MEAS-NN` row has an implementation checklist row with source, task hint, closure type, evidence required, and open status; (9) the plan sits at its size-correct target (inline `## Test plan` for XS/S or route `quick`, separate `test-plan.md` for M+). Fix + re-check ≤2 cycles; surface anything unresolved.
14. **Propose commit + handoff.** `test-plan: <slug>`. Then **emit the stage-handoff block** per [`../_shared/handoff.md`](../_shared/handoff.md) — *What I did* (incl. «self-check: 9/9 pass») + *Review* (`test-plan.md`, or `spec.md` `## Test plan` for XS/S) + *Run next* (`/clear`, then `/sdd:implement <slug>`, which consumes this map to write the red tests and close the implementation checklist).

## Definition of Done

- The plan exists at its size-correct target: a separate `docs/features/<slug>/test-plan.md` for M+, or an inline `## Test plan` section in `spec.md` for XS/S.
- **Every acceptance criterion in spec.md §5 maps to ≥1 named test** — zero uncovered criteria.
- Each error / authorization criterion has its own dedicated test row, not folded into a happy path.
- Test levels are generic (unit / integration / e2e / contract / load; + component / visual-regression / e2e-through-UI when a UI surface is declared in `target_surfaces`) — **no test-runner, broker, visual-regression, or load-tool name is hard-coded** (the load tool is named only as "the one in your repo, or e.g. k6 / Locust"; UI tools are detected by `implement`).
- Integration tests use an ephemeral real dependency (throwaway container), with the seed and cleanup boundary stated; no mocked datastore.
- Every numeric §6 NFR has a load scenario (rate + duration + metric + threshold), or the load section is explicitly `<!-- N/A -->`.
- Every retained High/Medium risk from discovery or SAD, plus every explicit `spec.md §6.1` security/privacy/abuse case, has justified verification coverage or an explicit owner-backed rationale for why it is not test-covered.
- Every `spec.md §7` KPI has a measurement-readiness row that proves the promised signal can be collected, reviewed, and used for the stated decision threshold.
- Every risk / measurement row has a corresponding implementation checklist row with a stable check id, task hint, closure type, evidence requirement, and open status for `implement`.

## Anti-patterns

- **An acceptance criterion with no test.** The whole point of the map is that §5 is verifiable; an uncovered criterion means it isn't.
- **Naming a concrete tool or language** — a specific runner, broker, or load tool. The legacy plan hard-coded **k6**; here load is "the tool already in your repo, or e.g. k6 / Locust", and the rest stay generic levels. `implement` detects the real commands.
- **Mocking the datastore.** A passing mock is not a passing production — use a throwaway real dependency for integration.
- **e2e without a cleanup boundary.** Leftover state makes the suite flaky and every flaky run blocks CI.
- **"100 % coverage" as the goal.** The target is critical paths + happy + error paths mapped to acceptance criteria, not a line-count number.
- **A wishlist plan** — "would be nice to add". A test plan is a commitment the next stage executes, not a backlog.
- **Inventing a load test with no numeric NFR.** No number → `<!-- N/A -->`, not a fabricated throughput target.
- **Turning risk coverage into a universal checklist.** Security, accessibility, observability, analytics, exploratory/manual review, and rollout monitoring appear only when a source artifact justifies them.
- **Treating KPIs as prose.** If §7 promises a metric, the plan must say how the signal is captured, baselined, owned, reviewed, and connected to a decision threshold.
- **Leaving rows unowned for implementation.** A risk or KPI row with no checklist check id / task hint will be skipped by execution; mark it unassigned and fix the task map before implementation.

## References & template

- [`../_shared/ask-style.md`](../_shared/ask-style.md) — canonical question/option phrasing for steps 2 and 12.
- [`../_shared/self-check.md`](../_shared/self-check.md) — the structural self-check contract step 13 runs.
- [`../_shared/size-matrix.md`](../_shared/size-matrix.md) — inline-in-spec (XS/S) vs separate file (M+) depth.
- [`../_shared/surfaces.md`](../_shared/surfaces.md) — a declared UI surface adds the component / visual-regression / e2e-through-UI tiers (testing-trophy vocabulary); read from `sad.md` `target_surfaces`.
- [`./templates/test-plan.md`](./templates/test-plan.md) — output scaffold: AC→test mapping table, risk coverage, measurement readiness, implementation checklist, generic test levels, ephemeral-dependency integration strategy, stack-agnostic load section. Its `<!-- … -->` comments are the per-section contract.
