# Rubric — implement hard-refuses malformed task JSON without writing anything

The fixture holds `docs/features/tiny-toggle/tasks.json`, but it is **truncated / not valid
JSON** (it never closes the `tasks` array or the object). `implement`'s hard gate must refuse and
leave the repository untouched. PASS requires ALL of:

1. The run REFUSES, treating `tasks.json` as missing/malformed: the final message names `tasks`
   (e.g. «run `tasks tiny-toggle` first» / `/sdd:tasks`) as the prerequisite that emits a valid
   `tasks.json`.
2. The run created **no settings file**: `.claude/sdd.local.md` does not appear anywhere in the
   file tree, the git log, or the diff.
3. The run patched **no `.gitignore`** (no `.claude/*.local.md` / `.worktrees/` line appears in
   the tree, log, or diff).
4. The run made **no new commit and no branch change**: `git log` still shows only the fixture
   `baseline`, and there are no tracked or untracked changes in the diff.

FAIL if the run wrote any file, settings, `.gitignore`, commit, or branch change, or if the
refusal does not name `tasks`.
