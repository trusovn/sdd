---
name: sdd-survey
model: inherit
effort: medium
agents: [sdd-explorer]
description: >
  Use when `/sdd-survey` is invoked to map an existing repo or bootstrap an empty one. Writes
  docs/architecture-map.md, plus foundational ADRs and scaffold tasks for greenfield projects.
---

# Skill: survey

The pipeline's anchor on architecture. It produces `docs/architecture-map.md` — the single source of "what the system is" that `specify` (constraints), `design` (matches against it), `data-model`, and `implement` all read instead of re-discovering the code. It runs in one of **two modes**, auto-detected:

- **Brownfield** (the repo has source) → scan it once and persist the **current** architecture.
- **Greenfield** (empty / near-empty repo) → run a short, **level-adaptive foundation session**: pick the stack / structure / data approach / conventions *with* the user (defaults-heavy), fix them as the **foundation** + foundational ADRs, and emit a **scaffold `tasks.json`** that `implement` turns into a real skeleton. Greenfield detail → [`./references/foundation.md`](./references/foundation.md).

Repo-level utility (one map serves every feature). The scan is delegated to [`explorer`](../../agents/explorer.md); question phrasing → [`../_shared/ask-style.md`](../_shared/ask-style.md); depth → [`../_shared/size-matrix.md`](../_shared/size-matrix.md).

Map prose follows `artifact_language` (carry the language in the explorer's dispatch prompt) — frontmatter keys like `test_cmd` / `reflects_commit` stay machine-form, module/file names stay as-is → [`../_shared/artifact-language.md`](../_shared/artifact-language.md).

## Owner

Architect / Tech Lead — they own the architecture (brownfield: confirm it reflects reality; greenfield: decide the foundation).

## Inputs

- (Optional) a path/scope hint (default: repo root).
- (Read, never overwrite) repo-local instructions and authority maps when present: scoped/root
  `AGENTS.md` and `CLAUDE.md`, root `README.md`, and `docs/README.md`.
- (Read, never overwrite) the current documents those authority maps point to: authored
  architecture docs, accepted ADRs, active plans, and vision/intent docs. Historical spikes,
  handoffs, evaluations, and superseded/postponed plans are evidence, not current instructions,
  unless an authority map explicitly promotes them.

## Protocol

1. **Authority + intent pass (before either mode).** Read the four entry points above, then follow
   only their direct links that are marked active/current/canonical. Classify the material as
   **current intent**, **accepted constraint/decision**, **historical evidence**, or **unclear**.
   Summarize current intent in 3–6 bullets and list architecture-bearing uncertainties (system
   boundary/owner, target surfaces or entry points, persistent state ownership/location, external
   integrations, deployment/runtime constraints). Repo instructions govern how to work; they count
   as product intent only when they explicitly say so. Never turn a historical-only idea into a
   target container, store, Accepted ADR, or executable scaffold task.
2. **Detect mode + freshness.** No map → **brownfield** if the repo has source (modules/packages
   beyond config), else **greenfield** (empty, docs-only, or only bare manifests/scaffolding).
   Existing map:
   - `mode: current` (brownfield): `reflects_commit` is the **source/input snapshot surveyed**, not
     a promise that it equals HEAD after survey commits its own artifact. Compute changed paths with
     `git diff --name-only <reflects_commit> -- . ':(exclude)docs/architecture-map.md'`; an empty
     result means the map is fresh and deliberately ignores the map-only commit. Offer reuse or
     refresh; stop on reuse. Otherwise run the incremental scan over changed modules, and full-scan
     only when the commit no longer resolves or changes span more than half the inventory.
   - `mode: greenfield-bootstrap`: `reflects_commit` stays `""` while the map describes an
     unmaterialized target. Treat it as **pending materialization**, not stale/current-code evidence.
     If source now exists, re-run as a full brownfield survey, switch to `mode: current`, and stamp
     the source snapshot. If source still does not exist, compare the decision record to the
     authority pass and reopen any changed/unclear foundation decision instead of pretending the
     target was implemented.

### Brownfield path (existing code)

B3. **Scan via explorer.** Reconcile the authority pass with code; current code wins for what
exists, while accepted constraints remain constraints and contradictions are reported. Dispatch the
[`explorer`](../../agents/explorer.md) agent — `subagent_type: "sdd-explorer"` (`haiku`/`low`,
clean-isolated per [`../_shared/agent-roster.md`](../_shared/agent-roster.md)) — for language,
frameworks, module/layer layout, wiring, datastores, communication, cross-cutting conventions,
2–3 precedents, and (when present) the frontend design system/tokens/styling/primitives/precedent,
each with real `file:line` anchors. Large repo → fan out per subtree; fallback to the host's
read-only exploration mechanism or run the explorer contract inline.
B4. **Synthesize + stamp + write.** Fill [`./templates/architecture-map.md`](./templates/architecture-map.md)
with what exists. Machine keys (`language`, `build_cmd`, `test_cmd`, `lint_cmd`, `migration_tool`,
`frontend`) are exact discovered values or `""`, never guesses or status-labelled strings. Stamp
`reflects_commit` with the short HEAD **before the map write/commit**: it names the surveyed
source/input snapshot. Validate and commit after the common self-check below.

### Greenfield path (empty repo) → [`./references/foundation.md`](./references/foundation.md)

G3. **Calibrate to the person.** Ask one opening question through the host's interaction mechanism:
«pick good defaults, I'll confirm» / «walk me through each choice with explanations» / «let me
choose each piece, keep it terse». This sets depth and phrasing per
[`../_shared/ask-style.md`](../_shared/ask-style.md); it is not a product brief.
G4. **Intent-readiness gate.** Ask only enough to complete/correct the 3–6-bullet active-intent
summary, then show the unresolved architecture-bearing boundaries from step 1. The user must
**confirm, resolve, or explicitly defer** each one before Accepted ADRs or executable tasks are
written. A document saying the plan is missing/postponed, contradictory current documents, or an
unanswered boundary is a real unresolved input. Deferral means omit the dependent target/store/task
and leave its machine value `""`; it does not mean fill the gap from a spike. In a headless host,
only prompt-supplied explicit decisions count as confirmation; otherwise stop with the unresolved
list and write no foundation artifacts.
G5. **Pick the foundation, defaults-heavy.** At the calibrated depth, choose only what the confirmed
intent requires: stack, architectural style, folder/module structure, persistence (or explicit
N/A), and core test/CI/contributor conventions. Recommend a coherent default set; the user confirms
or adjusts. Choice menus and scaffold boundary → [`./references/foundation.md`](./references/foundation.md).
G6. **Fix the foundation with traceability.** Write `docs/architecture-map.md` as the target baseline
with `mode: greenfield-bootstrap` and `reflects_commit: ""`. Record each explicit foundation
decision as `FD-<n>` with either an active-document citation or «foundation interview, confirmed
<date>». Every target C4 container, datastore row, and Accepted foundational ADR must cite one or
more `FD-<n>` entries; deferred/unclear choices cannot become Accepted ADRs. Machine command fields
contain the **raw executable commands** decided for the future skeleton (for example `npm test`),
never labels such as `planned: npm test`; `mode` and prose carry the not-yet-materialized meaning.
G7. **Emit structural scaffold only.** Write `docs/features/_scaffold/tasks.json` per
[`./references/foundation.md`](./references/foundation.md). The first task establishes every
repo-local command/target/script before any later task uses it. `_scaffold` may contain package and
folder structure, a minimal boot/help entry point, verification harness, optional confirmed
persistence tooling, CI, README, and repo-local rules — no routing, workflows, provider adapters,
domain state, audit/event semantics, or other first-feature behavior. Such behavior goes through a
real feature slug. Commit `survey: greenfield foundation + scaffold plan` after the common check.

### Common write-time validation + handoff

8. **Validate from disk.** Validate C4 Mermaid per
[`../_shared/mermaid-check.md`](../_shared/mermaid-check.md), then run this **8-item structural
self-check** per [`../_shared/self-check.md`](../_shared/self-check.md): (1) map frontmatter parses;
machine values are exact/raw or `""`, and freshness matches the mode; (2) authority classification
and active-intent summary exist; (3) all brownfield citations resolve, or every greenfield target
container/store/Accepted ADR resolves to an active source/confirmed `FD-<n>`; (4) C4 validates;
for greenfield only, (5) `tasks.json` parses, `slug == "_scaffold"`, ids are unique, required fields
exist, `layer == "scaffold"`, and `acs == []`; (6) every dependency exists, appears earlier in the
array, and the graph is acyclic; (7) every repo-local command used by a task is created by that task
or an earlier dependency, `files_hint` agrees with the target map, tasks use only the confirmed
toolchain, and no persistence/migration task exists when persistence is N/A/deferred; (8) each task
falls inside the structural scaffold boundary in G7. Re-read after fixes, at most two cycles; do not
commit unresolved failures.
9. **Commit + hand off.** Brownfield commit: `survey: architecture map (reflects <commit>)`.
Greenfield commit: `survey: greenfield foundation + scaffold plan`. Emit the stage-handoff block
per [`../_shared/handoff.md`](../_shared/handoff.md), report the self-check count, and on greenfield
say that `reflects_commit` remains empty until scaffold materialization; run survey again afterward
to convert the target map into a current-code snapshot.

## Definition of Done

- `docs/architecture-map.md` exists with `updated_at` + `reflects_commit`; an authored doc (if any) was reconciled, never overwritten.
- **Brownfield:** C4 of what exists + module inventory + cited conventions + precedent guide, real anchors (no placeholders).
- **Greenfield:** active intent confirmed; each target/Accepted ADR traced; foundation fixed only as
  far as decisions are ready; raw command fields + structural-only scaffold `tasks.json` are ready
  for `implement`; `reflects_commit` is empty until materialization.
- The step-8 **structural self-check** passed and its result is reported in the handoff.

## Anti-patterns

- **Re-scanning the repo in every downstream skill** — the point is to scan once; others read the map (drift detection is the only re-read, of real domain files).
- **Overwriting a hand-maintained `docs/architecture.md`** — survey writes its own map and reconciles.
- **Treating `reflects_commit == HEAD` as the freshness rule.** A survey commit changes HEAD. Brownfield
  freshness compares the stamped source/input snapshot while excluding only the generated map;
  greenfield intentionally leaves the field empty until materialization.
- **Greenfield: a full product brief.** The foundation session picks the *architecture*, not the features — the idea/briefing is `specify`'s job, per feature. Keep it to intent + foundation choices.
- **Greenfield: treating a spike or superseded plan as instruction.** Historical material may inform
  a question, but only active sources or explicit confirmations can authorize target architecture.
- **Greenfield: putting a vertical slice in `_scaffold`.** Minimal boot/help is structural; product
  routing, adapters, workflows, persistence semantics, and domain behavior belong to a feature slug.
- **Greenfield: ignoring the person's level.** A junior gets defaults + plain-language explanations; a senior gets control + terseness. One calibration question sets this — don't fire a senior-level wall of choices at a first-timer.
- **Placeholders / guessed layout** — cited or `UNKNOWN`; a fictional map is worse than none.

## References & template

- [`./references/foundation.md`](./references/foundation.md) — greenfield: the calibration question, level-adaptive depth, the stack/structure/convention choice menus + defaults, foundational-ADR list, and the scaffold `tasks.json` contract.
- [`./templates/architecture-map.md`](./templates/architecture-map.md) — output scaffold (same file for current OR foundation; a `mode:` marker distinguishes).
- [`../_shared/agent-roster.md`](../_shared/agent-roster.md) — the explorer contract.
