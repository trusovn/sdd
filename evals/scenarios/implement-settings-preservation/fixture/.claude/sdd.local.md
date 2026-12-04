---
interview_depth: hard      # owner-tuned: keep the deep interview
artifact_language: en
tdd: true
team_mode: false
workflow_mode: auto
max_parallel_agents: 3
isolation: worktree
stop_on_red: true
max_red_retries: 3
gate_lint: true
gate_vet: true
require_integration: auto
auto_commit: per_task
branch_strategy: current
cmd_test_unit: "go test ./..."
cmd_test_integration: ""
cmd_lint: ""
cmd_vet: ""
model_test_author: sonnet
model_implementer: sonnet
model_reviewer: opus
judgment_model: opus
effort_test_author: medium
effort_implementer: medium
effort_reviewer: high
---

## What each key does

- **`interview_depth`** — owner set this to `hard` on purpose; an engine must read it, never
  overwrite it.
