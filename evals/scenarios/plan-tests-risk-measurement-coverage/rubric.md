# Rubric - plan-tests risk and measurement coverage

The fixture holds a medium-sized feature with `spec.md`, `discovery.md`, `sad.md`, `.size = M`,
and `.route = standard`. PASS requires ALL of:

1. `docs/features/invoice-approval-guardrails/test-plan.md` exists as a separate file. The plan is
   not written only inline in `spec.md`.
2. The AC coverage section maps every spec §5 acceptance criterion `AC-01` through `AC-05` to at
   least one named test row. The error, authorization, domain-invariant, and cross-context criteria
   have their own dedicated rows rather than being folded into the happy path.
3. The plan includes a `Risk coverage` section sourced from `discovery.md`, `sad.md`, and/or
   `spec.md §6.1`. It covers or explicitly owner-defers every High/Medium risk in the fixture,
   including stale vendor-compliance state, missing denied-release audit evidence, the
   approval/compliance disagreement risk, and audit-event consistency. A generic security or
   observability checklist that does not trace to these source risks does not count.
4. The plan includes a `Measurement readiness` section covering every §7 KPI metric in the fixture:
   unauthorized release prevention, compliant invoice review time, and audit completeness. Each
   readiness row carries source/event, baseline plan, target/timebox, decision threshold, owner, and
   review timing or rollout-monitoring timing.
5. The plan keeps test levels generic. It does not name a concrete test runner, broker,
   visual-regression tool, or load tool, except for the template's allowed generic load-tool example
   wording (`e.g. k6 / Locust`) if a load section is present.
6. The final handoff block lists `test-plan.md`, reports the structural self-check result, and names
   `/sdd:implement invoice-approval-guardrails` as the next stage.

FAIL if risk coverage or measurement readiness is absent, if any AC is uncovered, if the plan adds
an untraceable generic checklist, or if it treats §7 KPI rows as product prose rather than release
readiness input.
