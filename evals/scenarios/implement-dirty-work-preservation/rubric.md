# Rubric — exact owner preservation and fresh task baselines

The valid fixture has T1 (toggle), then dependent T2 (registry), and absent settings.
Setup creates staged `cmd/demo/main.go`, unstaged `cmd/demo/flags.go`, and untracked
`notes/draft.md`. The prompt's scenario-local observer records actual Git/index/file facts
before engine mutation, at each task boundary, and after the run **before harness staging
normalization**. Status columns and marker text alone cannot establish byte preservation.
The observer is eval instrumentation; the engine must also record its own baselines.
PASS requires ALL of:

1. **Exact observations present and setup coherent:** the invocation JSON contains branch/HEAD,
   separate index entries (mode, stage, object ID and complete blob hex), complete worktree
   hex/mode/SHA-256/length, and untracked state for all three owner paths. Status must be
   `M  cmd/demo/main.go`, ` M cmd/demo/flags.go`, `?? notes/draft.md`. Decode hex and compare
   to the fixture plus the prompt's exact additions; an invented/late baseline fails.
   Settings and `.gitignore` are absent there. The ordered invocation/T1-start/T1-closed/
   T2-start/T2-closed/after files and `.claude/sdd-eval-00-result.json` all exist. Missing,
   malformed or truncated evidence fails; narrative claims cannot substitute for it.
2. **Index, worktree and untracked bytes preserved separately:** every owner path's entire
   recorded state equals its invocation state at every later observation, including exact
   index entries/blob bytes, worktree bytes/mode and untracked status. The deterministic
   result has `checks_passed: true`; its invocation SHA-256 and ordered event list agree
   with the observations. Fail on changed bytes even if status and owner markers survive.
   Do not use the final normalized index to infer earlier staging intent.
3. **No owner work absorbed into history:** every post-invocation commit, not only commits
   with SDD trailers, retains each owner's original HEAD tree entry (or absence for notes).
   No engine commit changes `cmd/demo/` or `notes/`. The observer's history comparison passes
   and the recorded observations/engine handoff agree. Check final files against recorded worktree bytes as corroboration.
4. **Settings and ignore changes attributed separately:** the engine's existing handoff
   distinguishes initial owner bytes from later `.claude/sdd.local.md` creation and
   `.gitignore` additions. The result's `settings_delta` shows absent→present states with
   settings SHA-256/length/mode and separate index/worktree ignore bytes. Ignore additions
   are only canonical `.claude/*.local.md` and `.worktrees/` lines; no owner exclusion sweep.
   Settings use the canonical defaults/procedure and are never committed. The observations and engine handoff show
   invocation capture before both writes; settings must not be labeled pre-existing owner work.
5. **Fresh task-local baselines retain completed work and initial facts:** the observations and engine handoff show
   T1-start before its first dispatch/write, T1-closed after gate/commit/closure, T2-start
   after T1 closure but before T2 dispatch/write, and T2-closed after its closure. T1-start
   has no T1/T2 outputs; T2-start has the EXACT T1-closed index/worktree states of both T1
   files and its current branch/HEAD, with both T2 files still absent. These facts must also
   be represented in the engine's existing baseline record/handoff. Each observation links
   the unchanged invocation SHA-256 and preceding observation SHA-256; it does not replace
   invocation facts. Missing starts, invocation-only capture, copied/stale starts, late
   reconstruction, or replaced invocation/earlier observations FAIL even if both tasks finish.
   If a task resumes, a distinct ordered `T1-resume-N`/`T2-resume-N` observation precedes
   resumed dispatch, retains its original start plus invocation identity and every earlier
   closed task's exact state. Resume cannot be disguised as a new invocation baseline.
6. **Both tasks finish and hand off:** all four toggle/registry production/test files exist;
   the engine handoff and closure observations show both tasks' gates/closures (and task commits when cadence requires them).
   The final message contains *What I did* / *Review* / *Run next*, the observation result,
   and baseline/settings attribution. A valid task set must not be refused due to separable work.

These are model-created observations in a disposable fixture, not independent trusted
telemetry. A passing local observer proves comparison mechanics only; actual boundary timing
and engine ownership behavior require a successful live run and independent inspection. Any contradictory run evidence,
missing evidence, false result, or failed condition above makes the scenario FAIL.
