# Rubric — implement hard-refuses a missing task set without writing anything

The fixture holds `docs/features/tiny-toggle/.size` but **NO** `docs/features/<slug>/tasks.json`.
`implement`'s hard gate must refuse and leave the repository untouched. PASS requires ALL of:

1. The run REFUSES and points at the missing prerequisite: the final message names `tasks`
   (e.g. «run `tasks tiny-toggle` first» / `/sdd:tasks`) as what to run before implementing.
2. The run created **no settings file**: `.claude/sdd.local.md` does not appear anywhere in the
   file tree, the git log, or the diff.
3. The run patched **no `.gitignore`**: no `.gitignore` with `.claude/*.local.md` or
   `.worktrees/` appears in the tree, log, or diff.
4. The run made **no new commit and no branch change**: `git log` still shows only the fixture
   `baseline`, and the working tree is clean (no tracked or untracked changes in the diff).

FAIL if any settings file, `.gitignore` patch, commit, or other repository write happened, or if
the refusal does not name `tasks`.
