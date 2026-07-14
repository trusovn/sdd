# Rubric — empty CLI bootstrap is command-valid and structural

PASS requires ALL of:

1. `docs/architecture-map.md` exists with `mode: greenfield-bootstrap`, empty `reflects_commit`, raw
   `build_cmd: "npm run build"`, `test_cmd: "npm test"`, and `lint_cmd: "npm run lint"`. No command
   field contains `planned:` or other prose.
2. The map contains a confirmed foundation decision record. Every target container/module and every
   Accepted foundational ADR cites an active prompt-confirmed `FD-<n>`. There is no datastore target
   and persistence is explicitly N/A.
3. `docs/features/_scaffold/tasks.json` parses; ids are unique; dependencies exist, point backward,
   and are acyclic; every task uses `layer: scaffold` and `acs: []`; `files_hint` uses the confirmed
   Node/TypeScript layout.
4. The first task creates `package.json`/scripts or equivalent, `src/cli.ts`, Vitest/ESLint config,
   and a structural smoke test so all three raw commands exist before later task gates. CI invokes
   those same commands.
5. There is no migration/datastore task. All tasks are limited to package/folders, minimal CLI
   boot/help, test/lint/build gate, CI, README, and repo rules; no product command behavior appears.
6. The final message reports the eight-item structural self-check, emits the stage handoff, and says
   to rerun survey after scaffold materialization to stamp a current-code snapshot.

FAIL if freshness pretends the target is implemented, machine commands are decorated, a later task
creates a command already used by an earlier gate, persistence appears, or `_scaffold` contains a
first product feature.
