<!-- Template for `plan-tests`. -->
<!-- M+: write to docs/features/<slug>/test-plan.md (this whole file). -->
<!-- XS/S: paste the "## AC coverage" + "## Edge cases / error paths" blocks inline into -->
<!--       spec.md under a `## Test plan` heading; include "## Risk coverage" and -->
<!--       "## Measurement readiness" + "## Implementation checklist" only when upstream -->
<!--       artifacts justify rows. No frontmatter, no separate file. -->
<!-- The plan is written BEFORE tests exist; `implement` reads the AC→test map plus the -->
<!-- Implementation checklist and writes the red tests / release checks against them. Stay -->
<!-- STACK-AGNOSTIC: name test LEVELS, never a runner / broker / load tool. The real commands -->
<!-- are detected by `implement` against the repo, not fixed here. -->
<!-- Risk and measurement sections are additive. They do NOT replace AC coverage and must not -->
<!-- become a generic checklist; each row traces to spec.md, discovery.md, or sad.md. -->
<!-- Every risk / measurement row gets a stable check id and a matching Implementation checklist -->
<!-- row so `implement` can attach the work to tasks generated before this plan existed. -->

---
status: Draft
owner: "<QA owner>"
reviewers: ["<implementing engineer>", "<Tech Lead>"]
updated_at: "<YYYY-MM-DD>"
feature_size: "<XS|S|M|L|XL>"
---

# Test plan — <feature>

<!-- One-line restatement of what this feature must do, so the coverage below has a frame. -->

## Levels

<!-- The only allowed levels — generic, no tool names. Drop a row that doesn't apply to this -->
<!-- feature; mark it <!-- N/A: reason -->  rather than padding it. `implement` picks the actual -->
<!-- runner/tool for each level from what the repo already uses. -->
<!-- The Component / Visual-regression / E2E-through-UI rows apply ONLY when sad.md frontmatter -->
<!-- target_surfaces declares a UI surface (web-frontend / mobile-app / desktop-app) — the -->
<!-- "testing trophy" vocabulary (_shared/surfaces.md). Drop them for a backend-only feature. -->

| Level | Scope | Strategy (generic — no tool names) |
|---|---|---|
| Unit | Pure logic: a rule, a calculation, a validator — no I/O. | In-memory, no external dependency. |
| Integration | The module against a real dependency it owns (store / cache / queue). | An ephemeral real dependency, e.g. a throwaway DB container spun up per suite. |
| Contract | A boundary between two participants — an API shape or event schema both sides agree on. | Validate the real shape against the agreed contract; no hand-rolled stubs. |
| E2E | One full flow end to end (one per critical user story). | The flow exercised through its real entry point against ephemeral dependencies. |
| Load | NFR validation — only when an NFR carries a number. | The load tool already in your repo, or e.g. k6 or Locust. |
| Component *(UI surface only)* | A UI component exercised in isolation — props/state → rendered output + interactions. | Render in a component harness; assert output + behaviour, no full app boot. |
| Visual-regression *(web UI only)* | The rendered UI diffed against an approved baseline image. | Snapshot the render; fail on an unintended visual diff; update the baseline deliberately. |
| E2E-through-UI *(UI surface only)* | A user-story flow driven through the real UI, not just the API. | The flow exercised through the rendered UI against ephemeral dependencies. |

## AC coverage

<!-- THE CORE OF THIS PLAN: every acceptance criterion in spec.md §5 → at least one test row. -->
<!-- One AC may fan out to several rows (a unit test for the rule + an e2e test for the flow). -->
<!-- Zero uncovered ACs allowed. Name the test from the AC's intent, not a framework convention. -->
<!-- Expected outcome in plain words — NO status numbers, NO error-code strings, NO SQL. -->

| AC (spec.md §5) | Test name (intent-based) | Level | Expected outcome |
|---|---|---|---|
| AC-01 <happy path> | <e.g. request within limit is served> | unit + e2e | <served normally> |
| AC-02 <error path> | <e.g. request over limit is rejected> | unit + e2e | <rejected, caller told the limit was hit> |
| AC-03 <authorization> | <e.g. caller without rights is refused> | integration | <refused, action not performed> |
| AC-04 <domain invariant> | <e.g. invariant holds after the operation> | integration | <invariant still true> |

## Edge cases / error paths

<!-- Each error / authorization AC gets its OWN dedicated row — never folded into a happy path. -->
<!-- Add the boundary & failure cases the spec implies. Outcome named in plain words. -->

- <missing required identifier> → expected: <named outcome>
- <malformed input> → expected: <named outcome>
- <dependency unavailable> → expected: <the spec's fallback behaviour, e.g. fail-open / fail-closed>

## Risk coverage

<!-- Source rows from discovery.md §§5–7, sad.md §11, and spec.md §6.1. -->
<!-- Every retained High/Medium risk gets a verification row OR a `not test-covered` rationale -->
<!-- with owner. Low risks appear only when their mitigation explicitly needs verification. -->
<!-- Add security, accessibility, observability, analytics/instrumentation, exploratory/manual -->
<!-- review, or rollout-monitoring checks ONLY when a source artifact justifies them. -->
<!-- Verification type is generic; do not name tools or vendors. -->

| Check ID | Source | Risk / failure mode | Severity | Verification check | Verification type | Owner / evidence / pass condition |
|---|---|---|---|---|---|---|
| RISK-01 | discovery.md §7 | <risk> | High | <e.g. abusive input is refused without exposing private data> | security / integration | <owner; evidence that mitigation works> |
| RISK-02 | sad.md §11 | <risk/debt> | Medium | <e.g. retry backlog is visible and alertable> | observability / rollout monitoring | <owner; signal exists, threshold named, owner notified> |
| RISK-03 | spec.md §6.1 | <privacy or abuse case> | Medium | <e.g. unauthorized actor cannot infer record existence> | security / e2e | <owner; no protected state revealed> |
| RISK-04 | <source> | <risk not covered by tests> | Medium | not test-covered: <rationale> | <manual review / accepted residual risk> | <owner + review gate> |

<!-- If no discovery.md/SAD risks/spec §6.1 cases justify rows: -->
<!-- N/A: no High/Medium risk or mitigation requiring additional verification. -->

## Measurement readiness

<!-- Source rows from spec.md §7 Metrics / KPIs, plus discovery.md §8 seeds when present. -->
<!-- Every spec §7 KPI must appear here. Prove the team can collect and review the promised -->
<!-- signal; do not fake product-outcome values that can only be known after release. -->
<!-- If a discovery seed did not become a KPI, write `seed deferred` with owner + reason. -->

| Check ID | Metric / signal | Source/event | Baseline plan | Target/timebox | Decision threshold | Readiness check | Owner / review timing |
|---|---|---|---|---|---|---|---|
| MEAS-01 | <spec §7 metric> | <event/log/dashboard/manual review source> | <known baseline or how it will be established> | <target + timebox> | <ship / iterate / rollback / stop trigger> | <instrumentation emits / report can be produced / reviewer can sample records> | <owner, review date/cadence> |
| MEAS-02 | <discovery.md §8 seed> | <possible source/event> | <baseline unknown> | <TBD> | seed deferred: <reason> | <what must happen before it becomes a KPI> | <owner + revisit point> |

## Implementation checklist

<!-- Machine-readable bridge for `implement`. Include one row for every RISK-NN / MEAS-NN row -->
<!-- above. Task hint should be an existing tasks.json id when tasks.json exists; otherwise use -->
<!-- `assign before implement`. If tasks.json exists and no current task can own an executable -->
<!-- pre-release check, use `unassigned — update/split tasks before implement`; implement blocks -->
<!-- instead of silently dropping the row. Status starts as `open`; implement updates/reports -->
<!-- closure evidence in its handoff. -->

| Check ID | Source row | Task hint | Closure type | Evidence required | Status |
|---|---|---|---|---|---|
| RISK-01 | Risk coverage row: <risk> | T<n> | RED test | <test path/run proving mitigation> | open |
| RISK-02 | Risk coverage row: <risk/debt> | T<n> | rollout-monitoring | <signal/threshold/owner carried to release evidence> | open |
| RISK-03 | Risk coverage row: <privacy or abuse case> | T<n> | RED test | <test path/run proving no protected state is revealed> | open |
| RISK-04 | Risk coverage row: <accepted residual risk> | <owner/release gate> | residual-risk decision | <owner-backed decision with review timing> | open |
| MEAS-01 | Measurement readiness row: <metric> | T<n> | gate check | <instrumentation/report source can be produced before release> | open |
| MEAS-02 | Measurement readiness row: <seed> | <owner/revisit point> | deferred seed | <reason and revisit trigger carried forward> | open |

## Test data

<!-- How test data is built and torn down. Seed = factories/fixtures for the entity shape -->
<!-- (read data-model.md if present). Cleanup boundary matters: no cleanup → flaky suite → CI block. -->

- Seed strategy: <factories / fixtures matching data-model.md entities>.
- Integration dependency: an ephemeral real dependency (throwaway container), NOT a mocked store.
- Cleanup boundary: <per-test | per-suite> — reset state so runs are independent.

## NFR validation (load)

<!-- One scenario per NUMERIC NFR from spec.md §6. If no NFR carries a number → N/A, do NOT invent one. -->
<!-- Tool stays generic: the load tool already in your repo, or e.g. k6 / Locust. -->

- <NFR: p95 latency ≤ N ms> → scenario: <target rate> for <duration>, assert <metric> ≤ <threshold>.
- <NFR: throughput ≥ N req/s> → scenario: sustain <rate> for <duration>, assert no error-rate regression.

<!-- If spec.md §6 has no numeric NFR: -->
<!-- N/A: no numeric NFR to load-test. -->

## CI placement

<!-- Advice, not pipeline config — `implement` and the repo's CI own the real wiring. -->

- On every PR: <unit, contract — the fast suites>.
- On schedule / pre-release: <e2e, load — the heavier suites>.
- Release gate: <manual/exploratory/readiness checks justified by risk or measurement rows>.
- Post-release: <rollout monitoring tied to KPI decision thresholds, if any>.
