# Project Charter

## Mission

Extend the existing SDD implementation workflow so that completed work has meaningful evidence, corrections preserve owner work, and applicable contract descriptions remain accurate. Preserve SDD's guided path from an idea to independently reviewed, verified code and an owner-controlled merge.

## External actors / users

- EXISTING: Developers and project owners using SDD through supported coding-agent hosts; reviewers receiving its artifacts and changes (`README.md`).
- EXISTING: Host agents execute the shipped instructions. The evaluation harness invokes Claude for both a scenario and a judgment (`evals/run.sh`).

## Expected product shape

EXISTING: A repository-distributed plugin containing Markdown skills, shared references, templates, and agent instructions, with a shell installer and Python structural validator. This is not a standalone application service.

## Hard constraints

- REQUIRED: Preserve the shipped source layout and stack-agnostic instructions; canonical shared logic remains in `skills/_shared/` (`CONTRIBUTING.md`).
- REQUIRED: Preserve owner work, keep changes attributable, and obtain authorization for costly/live verification (session instructions).
- DECISION: Continue the existing project; extend it within the scope identified by `IMPLEMENT-EXTENSION-PLAN.md`.
- PROPOSAL, not separately approved mechanism: Keep the extension native to existing skills/agents, retain the existing task/settings/commit authorities, and avoid a second task system or external skill dependency.
- REQUIRED: Project-local development skills are resolved from `.agents/skills/`; their installation is not the shipped `skills/` source (`AGENTS.md`).

## System-level success signals

- Structural consistency remains verifiable without calling a model.
- Extension behavior can be evaluated against observable outcomes, with unavailable evidence explicitly recorded.
- Interrupted or failed implementation does not destroy unrelated owner work.
- Required independent review remains distinguishable from author self-checks.
- Detailed execution choices remain subordinate to owner direction; foundation work does not implement the extension.

## Quality priorities

- DECISION: Thoroughness wins over speed and effort.
- REQUIRED: Evidence claims must match what was actually verified, and owner work must be preserved.
- EXISTING: Shared authority, localized changes, portability, and agent legibility are repository conventions.
- UNKNOWN: The direction draft's supporting priority order is not owner-confirmed.

## Non-goals

- Feature implementation, a replacement architecture, or redesign of upstream planning.
- A new service, datastore, model SDK, agent framework, global analytics system, or blanket live benchmark.
- Approving or correcting the proposed extension plan through bootstrap.

## Foundation-bearing unknowns

- UNKNOWN: Live evaluation budget, selected runtime/model, and permission for headless or interactive runtime checks. Offline checks do not depend on these choices.
- UNKNOWN: Which real task/repository will demonstrate the extension; this blocks selection of that demonstration, not scaffold reuse.
- EXISTING unresolved planning evidence: `docs/project-plan-review.md` records `CHANGES_REQUESTED`. Its findings must be reconciled with the current proposal before treating that proposal as implementation-ready; bootstrap does not resolve them.

Source: `README.md`, `CONTRIBUTING.md`, `AGENTS.md`, owner conversation, `docs/direction-implementation-extension.md`, and the proposed extension plan. ASSUMPTION: this is a foundation assessment of an existing project, not a greenfield reset.
