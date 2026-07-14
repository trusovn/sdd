---
status: current
mode: current            # current (brownfield scan) | greenfield-bootstrap (target foundation)
updated_at: "<YYYY-MM-DD>"
reflects_commit: "<brownfield source/input snapshot; greenfield-bootstrap stays empty until materialized>"
# machine-readable keys — brownfield: exact discovered values; greenfield: exact decided values.
# Commands are consumed verbatim: use a raw command or "", NEVER "planned: <command>"/status prose.
# implement's command-detection cascade reads test_cmd/lint_cmd right after the settings override.
language: ""             # primary language/runtime, e.g. "go 1.22"
build_cmd: ""            # exact build command; in greenfield S1 makes it runnable
test_cmd: ""             # exact unit-test command; in greenfield S1 makes it runnable
lint_cmd: ""             # exact lint command; in greenfield S1 makes it runnable
migration_tool: ""       # "" = N/A/undecided; else exact tool, e.g. "alembic"
frontend: ""             # "" = none/undecided; else framework/kit, e.g. "react + tailwind"
---

# Architecture map — <repo name>

> Produced by `survey` and read by specify / design / data-model / implement. In `mode: current`
> this records what exists at the `reflects_commit` source snapshot. In
> `mode: greenfield-bootstrap` it records a confirmed **target foundation**, commands are exact but
> not runnable until scaffold task S1, and `reflects_commit` stays empty until materialization.
> This is generated; authored current architecture/intent documents are reconciled below, never
> replaced.

## Stack

<!-- instruction: primary language(s) + frameworks + versions, build/test tooling. Cited. -->

- Language / runtime: <…> (`file`)
- Frameworks: <…>
- Build / test / lint: <raw exact commands — discovered in current mode; decided for S1 in greenfield>

## C4 — system boundary

<!-- instruction: current mode = WHAT EXISTS. greenfield-bootstrap = only the CONFIRMED target
foundation. Every target container/store must resolve through the inventory/datastore tables to an
FD id in §Foundation decision record. Never source a target from historical-only material. -->

```mermaid
C4Container
    title <Current containers | Confirmed target foundation> — <repo>
    Person(user, "<actor>", "<role>")
    Container(mod_a, "<module>", "<tech>", "<responsibility>")
    ContainerDb(store, "<datastore>", "<engine>", "<what it holds>")
    Rel(user, mod_a, "<how>")
    Rel(mod_a, store, "<how>")
```

## Module inventory

<!-- instruction: one row per top-level module/package, with its layers + where it's wired. -->

| Module | Path | Layers | Wired at | Responsibility | Evidence / decision source |
|---|---|---|---|---|---|
| <name> | `<path>` | domain/app/infra/ports | `<file:line or confirmed target composition root>` | <one line> | `<file:line or FD-n>` |

## Conventions (cited — the rules a new feature must match)

<!-- instruction: the cross-cutting patterns, each with ONE cited example. These are what design/
implement must conform to. -->

- **Module wiring / registration:** <pattern> — e.g. `<file:line>`
- **Error handling:** <pattern> — `<file:line>`
- **IDs:** <pattern> — `<file:line>`
- **Persistence / DB access:** <pattern> — `<file:line>`
- **Migrations:** <naming + tool> — `<file>` (the convention `data-model` detects and follows)
- **Tests:** <unit/integration style + harness> — `<file:line>`
- **Inter-module communication:** <direct call / events / HTTP> — `<file:line>`
- **UI / styling (if a frontend exists):** <component library + styling approach> — `<file:line>` (the `ui`-layer work composes these — detail in §Frontend / UI foundation below)

## Datastores

| Store | Engine | Accessed via | Notes | Evidence / decision source |
|---|---|---|---|---|

## Foundation decision record

<!-- instruction: greenfield-bootstrap only. One row per explicit foundation decision. `Source`
is either an active/current document citation or `foundation interview, confirmed YYYY-MM-DD`.
Historical evidence may appear in Notes as an alternative considered, never as Source. Every target
container/module, datastore, and Accepted foundational ADR cites at least one FD id. In current mode,
replace this section with an N/A marker explaining that brownfield uses file:line evidence. -->

| ID | Decision | Source | Status / notes |
|---|---|---|---|
| FD-1 | <confirmed foundation decision> | `<active-doc:line>` or foundation interview, confirmed <date> | Confirmed |

## Frontend / UI foundation

<!-- instruction: fill ONLY if the repo has a frontend (web / mobile / desktop). This is the UI to
REUSE — the design system + components the new `ui`-layer work must COMPOSE / EXTEND, never reinvent.
Skip with <!-- N/A: no frontend --> for a backend-only repo. Cite a file for each. -->

- **Component library / design system:** <in-repo `shared/ui/` and/or a 3rd-party kit> — `<path>`
- **Design tokens:** <colors / spacing / typography source — theme config / CSS vars / token file> — `<file>`
- **Styling approach:** <Tailwind / CSS-modules / styled-components / vanilla — the one this repo uses> — `<file>`
- **Shared primitives:** <the existing building blocks: Button, Input, Card, Modal, …> — `<path>`
- **State / data-fetching:** <store + server-cache lib, if any> — `<file>`
- **Closest UI precedent:** a new screen/component looks like `<existing screen/component>` (`<file:line>`)

## Where things live / closest precedents

<!-- instruction: a short guide — "a feature like X lives here and looks like <precedent>". Helps
design slot the new feature in and helps implement copy the right pattern. -->

- A new <kind> feature → `<path>`, modelled on `<existing feature>` (`<file:line>`).
- A new screen / UI component → composed from the existing design system (§Frontend), modelled on `<existing screen/component>` (`<file:line>`).

## Constraints & known tech-debt

<!-- instruction: things a new feature must respect or work around — version pins, a module that
forbids edits, an in-flight migration, a deprecated pattern. Feeds specify §2 / design §2 + §11. -->

- <constraint / debt> — <impact on new work>

## Reconciliation with current authority / authored architecture

<!-- instruction: list the authority entry points read; classify linked docs as current/accepted,
historical evidence, or unclear; note alignment + drift. If none exist, say the foundation interview
is the active source (greenfield) or code is the current evidence (brownfield). -->
