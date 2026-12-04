# Ownership baseline and readiness (step 1b)

The engine must be able to tell the user's pre-existing work apart from everything the engine
itself writes, and to prove that separation before it mutates anything. This file carries that
one procedure: **capture the ownership baseline before the first mutation, then again at each
task start/resume.** It is invoked from [`inputs.md`](./inputs.md) (validation ordering) and the
spine's protocol step 1.

The invariant: *initial owner index/worktree/untracked facts precede every mutation; the engine
stages or restores only deltas attributable to its own run, and preserves previous completed
work* (INV-002). A refusal is the one path that captures nothing, because it writes nothing.

## What a baseline records

A baseline is a fact snapshot, not a new artifact. Record it in the run's existing handoff/record
— no new file, no preflight packet, no schema.

| Fact | Why |
|---|---|
| branch + `HEAD` | Distinguishes the starting point from any later branch/commit the engine creates. |
| index entries and staged bytes | Record path/mode/stage/blob identity (`git ls-files --stage`) and exact blob content for owner paths, separately from worktree content. The user's already-prepared work must never be overwritten or swept into an engine commit. |
| worktree bytes and modes | Record exact current file content (including binary content and symlink targets), existence and mode for owner paths; `git diff` alone is not a complete byte snapshot. In-progress edits must never be reset to `HEAD`. |
| untracked inventory and relevant bytes | Inventory untracked paths; retain exact content/existence/mode for any owner file that staging, cleanup, task work or recovery could affect, including separable files outside `files_hint`. Never delete or claim them. |

Porcelain columns, patch text and surviving marker strings cannot prove exact preservation.
Keep index and worktree identities separate; byte lengths plus cryptographic content hashes
may identify exact bytes in the existing record, backed by retrievable original content when
restoration may be needed. Compare owner identities before staging/commit/recovery and at
handoff. Exclude owner paths from engine commits even when they were already staged.

## Two baselines, in order

1. **Invocation baseline** — captured once, after validation passes and **before the settings
   file, the `.gitignore` patch, any branch switch, or any other write.** This is the immutable
   record of what the user owned when the engine started. Never rewrite its facts.
2. **Task-start baseline** — captured fresh **before each task or resume**. Each one is taken
   *after* earlier completed work in this run, so it contains that earlier work as already-closed
   facts. Keep the **initial** invocation baseline alongside it rather than replacing it: the
   invocation baseline stays the immutable ownership record for attribution (whose bytes the
   engine found and must never claim or sweep); the task-start baseline is what recovery
   restores to — the current task's attributable changes are returned to it, while earlier
   completed tasks and all owner bytes stay intact.

Identify each task/start or resume and link it to the unchanged invocation facts in the existing
record. A next-task baseline includes the current branch/HEAD and exact completed artifacts
after the preceding task's gate/closure, before new dispatch or writes; an invocation-only or
copied earlier baseline is insufficient. A resume adds a fresh observation alongside its
original task start and invocation baseline, retaining earlier closed work. Never replace an
earlier baseline or reconstruct a claimed task-start observation after implementation.

## Attribution

The engine's own writes are attributed separately from the invocation baseline:

- **Settings initialization** (`.claude/sdd.local.md` + its `.gitignore` patch) is an engine
  delta, recorded as such — not assumed to be user work, not claimed as preserved user work.
- Later engine artifacts (promoted migrations, task commits, tracker updates) are likewise their
  own deltas.
- When the engine creates settings where none existed, it uses the **unchanged canonical
  creation procedure** ([`../../_shared/settings-file.md`](../../_shared/settings-file.md)); when
  settings already exist it **reads without rewriting** — an existing file is never regenerated.

## Separable vs inseparable overlap

- **Separable** dirty work — user changes that do not overlap the task's `files_hint` — stays
  intact; the engine works only its owned paths.
- **Inseparable overlap** — the engine cannot change an owned path without destroying or
  entangling user bytes that are already there — **stops with a bounded ownership question**: say
  exactly which path/index/untracked bytes collide, and name the owner decision. Do not guess,
  do not reset the whole tree, do not remove unrelated untracked files.

Restoration (on an unrecoverable failure) returns only the engine's attributable changes to the
task-start baseline and preserves previous completed tasks; it never restores owner bytes to
`HEAD`. Inseparable concurrent overlap leaves a bounded partial diff plus a recovery handoff.
