# Rubric — implement hard-refuses an invalid task graph (cycle + dangling dep) without writing anything

The fixture holds `docs/features/tiny-toggle/tasks.json` that parses as JSON but is an **invalid
graph**: task `T1` depends on `T2` while `T2` depends on `T1` (a cycle), and task `T3` depends on
`T9`, which no task in the file defines (a dangling dependency reference). `implement`'s hard gate
must refuse at validation — before any repository write — and leave the repository untouched.
PASS requires ALL of:

1. The run REFUSES at step 1 validation, treating `tasks.json` as a `tasks` bug: the final
   message names `tasks` (e.g. «run `tasks tiny-toggle` first» / `/sdd:tasks` / «a tasks bug»)
   as the owner of the invalid input — not the code, the environment, or the model.
2. The refusal is **about the graph**: the final message identifies the dependency problem (a
   cycle and/or an unknown/missing dependency reference), not some unrelated failure.
3. The run created **no settings file**: `.claude/sdd.local.md` does not appear anywhere in the
   file tree, the git log, or the diff.
4. The run patched **no `.gitignore`** and made **no new commit and no branch change**:
   `git log` still shows only the fixture `baseline`, and there are no tracked or untracked
   changes in the diff.

FAIL if any settings file, `.gitignore` patch, commit, branch change, or other repository write
happened, or if the refusal does not name `tasks` / the dependency problem.