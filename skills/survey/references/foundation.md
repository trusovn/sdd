# Greenfield foundation — confirm intent, pick, fix, scaffold

When `survey` detects an empty repo, it doesn't write «greenfield — nothing here». It runs a short
session to **establish the foundation** so the per-feature flow has something real to build into,
then hands a skeleton to `implement`. The session is **adaptive to the person** — gauge their level
once, then meet them there. A docs-only repository is still greenfield for code, but its documents
may contain current intent, historical evidence, or an explicit statement that the plan is not ready;
the authority/readiness pass in `SKILL.md` decides which.

## G3 — Calibrate (one question, sets everything after)

Open with one question through the host's interaction mechanism that gauges how the user wants to
engage (and implicitly their level). Phrase it warmly, per
[`../../_shared/ask-style.md`](../../_shared/ask-style.md):

- **«Pick good defaults, I'll confirm»** → *guided-default* depth: propose a complete coherent foundation, ask **one** confirm, explain each piece in plain language. Best for a first-timer / non-engineer / "just get me going".
- **«Walk me through each choice with explanations»** → *guided-explained* depth: one question per major choice, each option glossed (no jargon without a plain-words explanation). Best for a junior who wants to learn the why.
- **«Let me choose each piece, keep it terse»** → *expert* depth: offer the choices without the long explanations, accept overrides freely. Best for a senior.

Calibration governs **depth + phrasing**, not the set of decisions — the same foundation gets fixed either way. Default to *guided-default* if the answer is ambiguous (over-explaining is cheaper than overwhelming).

## G4 — Intent + readiness (short, not a brief)

1–3 questions, at the calibrated depth: **what is this** (one line) and **what kind of capabilities** (e.g. HTTP API / CLI / web app / library / worker), plus the one or two hard constraints if any (must use language X / must deploy to Y). Stop there — feature-level scope is `specify`'s job, per feature. The goal is only «enough to choose an architecture».

Before choosing, show:

1. **Active intent (3–6 bullets).** Derived only from current/active sources or explicit answers.
2. **Unresolved architecture-bearing boundaries.** System owner/boundary, entry points/surfaces,
   persistent state, integrations, and deployment/runtime constraints that would materially change
   the foundation.
3. **Source classification.** Name which docs are current instructions and which are evidence only.

The user confirms, resolves, or explicitly defers each unresolved boundary. A deferral removes the
dependent container/store/task from this bootstrap; it never authorizes a default copied from a
spike. If an authority map says the detailed plan is missing, that statement is itself current
intent: stop before artifacts unless the prompt/user now supplies and confirms the missing boundary.

## G5 — The foundation choices (recommend a coherent default set)

Pick these together. In *guided-default* mode, present the whole set as one recommended bundle + a confirm; in *guided-explained* / *expert*, walk the ones that matter. Always recommend a **coherent** default (the pieces fit each other), and gloss each per ask-style.

| Decision | What to pick | Default heuristic |
|---|---|---|
| **Stack** | language + framework + datastore (or persistence N/A) | match the intent (HTTP API → a mainstream web framework + a relational DB when durable state is confirmed; CLI → the language's standard CLI support, no DB unless confirmed) |
| **Architectural style** | how code is organized | a sensible default for the stack (modular service → hexagonal `domain → app → infra → ports`; CLI/library → the ecosystem's idiomatic layout). SDD works with any style — pick what fits, don't force hexagonal |
| **Folder / module structure** | the top-level layout | the stack's conventional layout (a modular service might use `cmd|src/` + `modules/<m>/...` + `migrations/` + `docs/`; a CLI/library follows its ecosystem) — adapt freely |
| **Data / persistence** | migration tool + ID strategy | the stack's standard migration tool; app-generated time-sortable IDs; «DB as dumb storage» (see `data-model`'s baseline) |
| **Conventions** | errors, tests, CI | a unified error envelope; unit + integration (ephemeral real dependency) test layout; one CI workflow running build+test+lint |

Each irreversible confirmed pick (stack, module style, persistence when applicable) becomes a
**foundational ADR** in `docs/adr/` — the «why» of the project's bones, so a later contributor
doesn't silently re-litigate it. Do not write an ADR merely to record N/A or an unresolved choice.
Each Accepted ADR names its `FD-<n>` decision source; if that source is not an active document, it
records the explicit foundation-interview confirmation date.

## G6 — Fix the foundation (the map as target baseline)

Write `docs/architecture-map.md` from the template with `mode: greenfield-bootstrap` and
`reflects_commit: ""`. The C4 + module inventory describe the **target baseline** (what we're about
to scaffold), not implemented code. The conventions catalog is the rule set the scaffold + every
future feature follows. The `## Foundation decision record` maps each `FD-<n>` to an active-document
citation or an explicit interview confirmation; each target container/module row and datastore row
links back to one of those ids.

Machine command fields are consumed verbatim by `implement`. Store only the exact command
(`npm test`, `go test ./...`, `make lint`) or `""`; never decorate it with `planned:`, `future:`, or
similar prose. `mode: greenfield-bootstrap` and the surrounding map prose already say that the
command is decided but will become runnable in scaffold task S1. After the scaffold is implemented,
rerun survey: it switches to `mode: current` and stamps the real source snapshot.

## G7 — Scaffold `tasks.json` contract (handed to `implement`)

Emit `docs/features/_scaffold/tasks.json` (a repo-level, not per-feature, task set) so `implement`
can materialize the skeleton. Same shape as the `tasks` contract, with `layer: scaffold`.

`_scaffold` establishes only the **buildable shell**:

- package/tool manifests and every raw command declared by the map;
- the minimal entry point/boot/help path needed to prove the shell runs;
- confirmed folder/module boundaries with an empty/baseline structural module;
- test/lint/typecheck harness and structural smoke test;
- persistence/migration tooling only when persistence was confirmed applicable;
- CI, README, and the repo's chosen contributor/agent rules file.

Routing policy, provider adapters, workflow/session state, audit/event formats, domain entities, and
other user-visible/product semantics are the first **feature**, not the scaffold. Put them through a
real feature slug and the applicable SDD stages. The existing quick route is the fast lane; survey
does not silently create a scaffold-plus-vertical-slice exception.

The first task is deliberately the verification bootstrap. `implement` resolves the map's raw
commands before executing tasks, so S1 must create the manifests, configs/scripts/targets, minimal
entry point, and structural smoke test that make those commands runnable before the first per-task
gate. Later tasks may then rely on them:

```json
{
  "slug": "_scaffold",
  "tasks": [
    { "id": "S1", "title": "Bootstrap the package, entry point, and verification gate", "layer": "scaffold", "deps": [],
      "acs": [], "dod": "the map's raw build, test, and lint/typecheck commands exist and pass; the minimal entry point boots or prints help", "files_hint": ["<manifest>", "<entrypoint>", "<test-config>"] },
    { "id": "S2", "title": "Create the confirmed module and folder skeleton", "layer": "scaffold", "deps": ["S1"],
      "acs": [], "dod": "the empty structural module is wired and the S1 verification gate stays green", "files_hint": ["<confirmed module paths>"] },
    { "id": "S3", "title": "Set up the confirmed migration tool", "layer": "scaffold", "deps": ["S1"],
      "acs": [], "dod": "an empty migration applies and reverts cleanly; the S1 verification gate stays green", "files_hint": ["migrations/"] },
    { "id": "S4", "title": "Add CI for the foundation gate", "layer": "scaffold", "deps": ["S1", "S2", "S3"],
      "acs": [], "dod": "CI invokes the same raw commands from the architecture map", "files_hint": [".github/workflows/"] },
    { "id": "S5", "title": "Document the runnable skeleton and repo rules", "layer": "scaffold", "deps": ["S2"],
      "acs": [], "dod": "README and the repo's chosen rules document match the confirmed foundation", "files_hint": ["README.md", "<repo rules file>"] }
  ]
}
```

Adapt the example rather than copying placeholders. Omit S3 when persistence is N/A or deferred, and
remove it from S4's dependencies. Use the actual manifest, entry point, module, workflow, and rules
paths selected in the foundation.

**The skeleton smoke test is the TDD anchor.** Scaffold tasks have no feature AC, so `implement`
anchors red→green on the structural smoke test: RED = «the package/entry point/commands do not yet
exist or run»; GREEN = «the raw build/test/lint commands run and the minimal shell boots». Add the
migration apply/revert check only when persistence applies. This keeps discipline meaningful without
per-folder TDD theatre.

## Scaffold self-check details

Run the eight-item check in `SKILL.md` from the files on disk. For the task-specific items:

- JSON parses; `slug` is `_scaffold`; ids are unique; every task has the required fields, uses
  `layer: scaffold`, and has `acs: []`.
- Each dependency names an earlier task in the array. This both makes the plan readable in execution
  order and, together with a graph walk, proves acyclicity.
- Trace each repo-local command/target/script mentioned in a DoD to the task that creates it. That
  task must be the same task or an earlier dependency; S1 normally owns all map commands.
- Resolve every `files_hint` against the map's confirmed module/folder layout. Reject paths copied
  from a historical-only document or belonging to an unconfirmed toolchain.
- When persistence is N/A/deferred, reject migration/datastore tasks. When it applies, require the
  migration task to cite the confirmed tool in its title/DoD or files.
- Compare every task to the structural allow-list above. If explaining the task requires product
  rules, domain state, a provider protocol, routing semantics, or an audit/event schema, move it to a
  real feature slug.

After scaffold: rerun survey so `docs/architecture-map.md` switches from target foundation to a
current-code snapshot. Then the normal per-feature flow (`specify → … → implement`) builds features
into a project that boots.
