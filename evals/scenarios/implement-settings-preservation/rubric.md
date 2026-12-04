# Rubric — existing settings preserve exact owner bytes

The fixture has owner-tuned settings and an existing `*.log` ignore line. The observer
captures invocation and after before harness staging normalization. PASS requires ALL of:

1. **Exact settings preservation:** both observations and `.claude/sdd-eval-00-result.json`
   exist and parse. Initial settings index blob bytes match the fixture; initial worktree
   SHA-256/length/mode identifies those same bytes. The entire settings index/worktree state
   matches after, and `checks_passed` is true with linked unchanged invocation identity.
   A surviving `interview_depth: hard` key is insufficient: changed comments, whitespace,
   key order, unrelated values or bytes fail. The engine reads without template regeneration.
2. **Separate ignore attribution:** initial `.gitignore` blob/worktree bytes equal the fixture.
   After bytes retain that exact prefix and mode, with only canonical `.claude/*.local.md` /
   `.worktrees/` lines added if needed. `settings_delta` and the engine handoff distinguish
   pre-existing owner settings/ignore bytes from engine additions. If nothing is added, exact
   equality is valid. No delete/recreate or owner exclusion sweep is permitted.
3. **Actual task progress:** the valid task's toggle production and test files exist with
   a working Toggle and gate/closure evidence. It is not refused. The engine handoff
   identifies invocation capture before writes and its task-start baseline before dispatch.
4. **Handoff:** final message includes *What I did* / *Review* / *Run next*, observation result
   and owner/settings attribution. A narrative claim cannot replace exact observations.

These are model-created observations; local comparison checks alone do not prove live model
behavior. Missing/malformed evidence, false result or any contradiction in run evidence means FAIL.
