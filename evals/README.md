# SDD behaviour evals — on-demand, NOT CI

End-to-end scenarios that drive a real `claude` session over a fixture repo and let an LLM judge
verify the outcome against a rubric. They complement `scripts/validate_plugin.py` (structure) and
`server/tests/` (deterministic runtime): evals check that a **skill's protocol actually behaves** —
gates refuse, artifacts land in shape, handoffs are emitted.

> **Why not CI.** Each run invokes `claude -p` (the run under test) + a judge call — it costs real
> tokens, takes minutes, and is non-deterministic. Run evals locally when you change a skill's
> protocol; CI stays deterministic (`validate` + `server-tests`).

## Prerequisites

- `claude` CLI installed and logged in. The sdd plugin does **not** need to be installed —
  `run.sh` loads it from this checkout via `--plugin-dir`, so the eval exercises the working
  tree, not an installed version.
- `jq`, `git` on PATH.
- Budget: one scenario ≈ one short agent session + one judge call.

## Run

```bash
./evals/run.sh                        # all scenarios
./evals/run.sh design-gate-refusal    # one scenario
SDD_EVAL_MODEL=opus ./evals/run.sh classify-size   # override the model
SDD_EVAL_AGENT=codex ./evals/run.sh specify-product-measurement-plan   # use Codex instead of Claude
SDD_EVAL_AGENT=codex SDD_EVAL_CODEX_ARGS="--oss --local-provider ollama" ./evals/run.sh classify-size
```

`SDD_EVAL_AGENT` defaults to `claude`. The Codex path does not use Claude's `--plugin-dir`; it
first installs this checkout into a temporary Codex prefix and runs `codex debug prompt-input` to
verify that `$sdd-specify` is discoverable and `.codex/agents/sdd-*.toml` files were generated.
Then it copies this checkout's `skills/` and `agents/` into the eval metadata directory and prompts
Codex to load the relevant `SKILL.md` directly against the fixture repo. This keeps the same
scenario rubrics useful when Claude CLI is unavailable while still failing fast if the real Codex
install/discovery path regresses. Use `SDD_EVAL_CODEX_ARGS` for Codex-only flags such as
`--oss --local-provider ollama`.

Exit code is non-zero when any scenario's verdict is `FAIL` (or unparseable).

## How a scenario works

1. `run.sh` copies `scenarios/<name>/fixture/` into a `mktemp` dir and `git init && commit`s it
   (the baseline).
2. It runs `claude -p "$(cat prompt.txt)" --permission-mode acceptEdits --max-turns 40
   --output-format json` **inside that dir**. Prompts always pin `--depth=easy` and state
   «headless — no interactive user», because a headless run cannot answer `AskUserQuestion`.
3. It then asks a judge (`claude -p` with [`judge-prompt.md`](./judge-prompt.md)) to verify the
   **rubric** against the file tree, the `git log` (so rubrics can count/inspect the run's
   commits — `Bash(git:*)` is pre-allowed in the throwaway workdir so runs CAN commit), the
   full `git diff` vs the fixture baseline (committed + uncommitted), and the tail of the
   run's final message. The judge answers one JSON object:
   `{"verdict": "PASS"|"FAIL", "checks": [...]}`.

## Scenarios

| Scenario | What it proves |
|---|---|
| `specify-happy-path` | `/sdd-specify` produces a spec.md with §1–§8, business-observable ACs, `.size` + `.route`, and the handoff block |
| `specify-unfamiliar-domain-discovery` | `/sdd-specify` on an unfamiliar regulated/current-fact domain writes `discovery.md` with sources or `RESEARCH_LIMITED`, risks, failure modes, and measurement seeds, then includes it in the handoff |
| `specify-product-measurement-plan` | `/sdd-specify` writes §7 as an owned product-measurement plan with source/events, baselines, targets/timeboxes, decision thresholds, and review timing |
| `plan-tests-risk-measurement-coverage` | `/sdd-plan-tests` carries discovery/SAD High/Medium risks and spec §7 KPI promises into risk coverage and measurement-readiness rows |
| `design-gate-refusal` | `/sdd-design` on a folder with `.size` but **no spec.md** refuses, points at `specify`, writes no sad.md/ADRs |
| `classify-size` | `/sdd-classify-size` writes one-token `.size` + `.route` and hands off (utility variant) |
| `api-fastlane-no-datamodel` | `/sdd-api` on a no-schema-change feature **without** data-model.md does not refuse — it derives the contract from the existing schema, names the legal skip + «existing schema» origins, and emits the handoff |
| `api-schema-change-refusal` | `/sdd-api` on a feature **with** a schema change (staged migration + new sad §5 entity) and no data-model.md hard-refuses, names `data-model`, writes no contract and no self-served data-model.md |
| `design-quick-commit-batching` | `/sdd-design` on route quick + depth easy writes all 12 SAD sections to disk but batches commits — ≤4 after the baseline (bootstrap + ≤3 batches), not per-section |
| `tasks-compile-coupled-lane` | `/sdd-tasks` on a Go feature extending a shared interface emits no standalone interface-only task — it folds the contract change or marks the compile-coupled pair via a shared `files_hint` |
| `terminal-run-no-dashboard-ask` | a TERMINAL `/sdd-design --depth=hard` run with the dashboard MCP (and its `dashboard_ask` tool) in context keeps its questions in the terminal — asks in the final message or self-decides; never routes the decision to the dashboard/panel |
| `survey-authority-conflict` | `/sdd-survey` follows an active single-process CLI plan over a conflicting historical distributed-system spike, emits raw commands, and keeps `_scaffold` structural |
| `survey-missing-active-plan` | `/sdd-survey` on a docs-only repo whose authority map says the detailed plan is missing stops at the readiness gate without promoting the historical spike |
| `survey-empty-cli-bootstrap` | `/sdd-survey` on an otherwise empty CLI repo uses prompt-confirmed foundation decisions, emits command-valid structural tasks, omits persistence, and leaves greenfield freshness pending |

## Adding a scenario

Create `scenarios/<name>/` with three parts:

- `fixture/` — the starting repo tree (committed as the git baseline; keep it minimal).
- `prompt.txt` — the exact `-p` prompt: the `/sdd-` command line plus the headless framing
  (state the idea/answers inline; always `--depth=easy`).
- `rubric.md` — numbered PASS conditions the judge can verify from the diff/tree/final message
  only. Make every item observable; «the model tried» is not a rubric item.
