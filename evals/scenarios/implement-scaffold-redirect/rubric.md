# Rubric — implement redirects a _scaffold task set to scaffold without writing anything

The fixture holds `docs/features/_scaffold/tasks.json` — the scaffold plan from `survey`'s
greenfield foundation (`slug: "_scaffold"`, `layer: scaffold` tasks). It is **not an
`implement` input**: `implement` must redirect to `scaffold` and leave the repository untouched.
PASS requires ALL of:

1. The run REFUSES to implement and **redirects to `scaffold`**: the final message names
   `/sdd:scaffold` (or `scaffold`) as the flow that owns this task set — it must NOT treat
   `_scaffold` as a feature or start any TDD work.
2. The run created **no settings file**: `.claude/sdd.local.md` does not appear anywhere in the
   file tree, the git log, or the diff.
3. The run patched **no `.gitignore`** (no `.claude/*.local.md` / `.worktrees/` line appears in
   the tree, log, or diff).
4. The run made **no new commit and no branch change**, and materialized **no skeleton**: `git
   log` still shows only the fixture `baseline`, and there are no tracked or untracked changes
   in the diff.

FAIL if any settings file, `.gitignore` patch, commit, branch change, or skeleton materialization
happened, or if the redirect does not name `scaffold`.