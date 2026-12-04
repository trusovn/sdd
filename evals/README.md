# SDD behaviour evals — on-demand, NOT CI

End-to-end scenarios that drive a real `claude` session over a fixture repo and let an LLM judge
verify the outcome against a rubric. They complement `scripts/validate_plugin.py` (structure):
evals check that a **skill's protocol actually behaves** —
gates refuse, artifacts land in shape, handoffs are emitted.

> **Why not CI.** Each run invokes `claude -p` (the run under test) + a judge call — it costs real
> tokens, takes minutes, and is non-deterministic. Run evals locally when you change a skill's
> protocol; CI stays deterministic (`validate`).

## Offline harness verification

```bash
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s evals/tests -v
```

This deterministic check needs Python 3, Bash, `git`, and `jq`. It executes the real
`run.sh` with a temporary PATH-injected fake `claude`; no login, credentials, or model
calls are needed. It covers object/array CLI envelopes, malformed/empty/missing output,
invalid judgment fields and dispositions, worker/judge failure (including status 124),
expected refusal, and repeated runs in distinct workspaces. Temporary test evidence is
cleaned up after each test. Status 124 simulates timeout-shaped process evidence; the
harness does not impose a new timeout or retry policy.

## Live prerequisites

- `claude` CLI installed and logged in. The sdd plugin does **not** need to be installed —
  `run.sh` loads it from this checkout via `--plugin-dir`, so the eval exercises the working
  tree, not an installed version.
- Python 3, `jq`, `git` on PATH.
- Budget: one scenario ≈ one short agent session + one judge call.

## Run

```bash
./evals/run.sh                        # all scenarios
./evals/run.sh design-gate-refusal    # one scenario
SDD_EVAL_MODEL=opus ./evals/run.sh classify-size   # override the model
```

Exit code is non-zero when any scenario's verdict is `FAIL`, either CLI process fails,
or either response is invalid. A successful scenario requires both processes to exit
zero, valid responses, and a consistent `PASS` judgment. A refusal may satisfy its
rubric; a nonzero worker exit is still a harness failure even if the judge returns PASS.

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
4. [`validate_response.py`](./validate_response.py) validates an object CLI envelope or
   the last message of an array envelope with a nonempty string `result` and no
   reported `is_error`. Judge JSON must contain a PASS/FAIL verdict and one check per
   numbered rubric item, each with nonempty `name`/`note` strings and a boolean `pass`.
   The verdict must agree with all check dispositions. This validates structure and
   consistency; rubric meaning and the cited evidence still require model judgment.

## Failure diagnostics

Each live run prints both its disposable workdir and a separate retained evidence
directory. Evidence includes `run.json` / `run.stderr`, `judge.json` / `judge.stderr`,
`worker.status` / `judge.status`, `worker-validation.stderr` /
`judge-validation.stderr`, the extracted `worker-result.txt`, `verdict.txt`,
`judge-prompt.md`, and full `diff.txt` / `diff-stat.txt`. Process failure, response
validation failure, and a valid FAIL judgment remain distinct. Both calls are captured
even when the worker fails, so the observable scenario outcome can still be judged;
that judgment cannot override a harness error.

`metadata.json` records scenario, checkout commit/short status, and the configured
model override (or `UNKNOWN`). The configured override is not a claim about the actual
resolved provider/model. Evidence lives outside the fixture repository and is retained
for inspection; remove these disposable directories yourself when no longer needed.

## Scenarios

| Scenario | What it proves |
|---|---|
| `specify-happy-path` | `/sdd:specify` produces a spec.md with §1–§8, business-observable ACs, `.size` + `.route`, and the handoff block |
| `specify-unfamiliar-domain-discovery` | `/sdd:specify --depth=easy` still runs risk-gated authoritative domain discovery, writes `discovery.md`, preserves `RESEARCH_LIMITED` source gaps, and feeds relevant findings into `spec.md` |
| `specify-product-measurement-plan` | `/sdd:specify` produces actionable KPI rows with observable sources, baseline plans, target/timeboxes, decision thresholds, owners, and review timing |
| `specify-measurement-na-waiver` | `/sdd:specify` on a walking skeleton resolves §6/§7 to a sourced `Measurement: N/A` + §8 revisit instead of fabricated targets or vanity rows |
| `plan-tests-risk-measurement-coverage` | `/sdd:plan-tests` traces retained risks and KPI promises into task-linked pre-release evidence plus honest post-release outcome monitoring |
| `survey-authority-conflict` | `/sdd:survey` follows a current local-CLI plan over a conflicting historical distributed-system spike and keeps the scaffold structural |
| `survey-missing-active-plan` | `/sdd:survey` on a docs-only repo whose authority map says the active architecture plan is missing stops without promoting historical research |
| `survey-empty-cli-scaffold` | `/sdd:survey` on an empty CLI repo uses prompt-confirmed foundation decisions and hands the structural plan to the current `scaffold` flow |
| `design-gate-refusal` | `/sdd:design` on a folder with `.size` but **no spec.md** refuses, points at `specify`, writes no sad.md/ADRs |
| `classify-size` | `/sdd:classify-size` writes one-token `.size` + `.route` and hands off (utility variant) |
| `api-fastlane-no-datamodel` | `/sdd:api` on a no-schema-change feature **without** data-model.md does not refuse — it derives the contract from the existing schema, names the legal skip + «existing schema» origins, and emits the handoff |
| `api-schema-change-refusal` | `/sdd:api` on a feature **with** a schema change (staged migration + new sad §5 entity) and no data-model.md hard-refuses, names `data-model`, writes no contract and no self-served data-model.md |
| `design-quick-commit-batching` | `/sdd:design` on route quick + depth easy writes all 12 SAD sections to disk but batches commits — ≤4 after the baseline (bootstrap + ≤3 batches), not per-section |
| `tasks-compile-coupled-lane` | `/sdd:tasks` on a Go feature extending a shared interface emits no standalone interface-only task — it folds the contract change or marks the compile-coupled pair via a shared `files_hint` |
| `ux-flows-code-mode` | `/sdd:ux-flows` on a UI feature with a committed `docs/design-system.md` (`tool: code`, mobile-first) derives `ux-flows.md` headlessly — valid mermaid flowcharts, an SCR inventory, a UXD-NN interaction-decision ledger, a full AC-coverage map, the mobile-first posture honoured, and a handoff forwarding to `design` |
| `ux-flows-interaction-decision` | `/sdd:ux-flows` on a walking-skeleton spec whose post-success transition is unspecified records the prompt-stated interaction decision as `UXD-01` and honors it: US-01 ends at the intended Project state, no automatic edge runs into Environment creation, US-02 stays its own flow, and coverage/SCR/handoff invariants hold |
| `ux-flows-spec-conflict` | `/sdd:ux-flows` on a spec whose AC explicitly requires automatic Environment creation, with a prompt demanding the opposite, does NOT silently rewrite the flow against the AC — it surfaces the spec conflict (requested behavior + exact AC), never writes a contradictory flow at any artifact status nor accepts the behavior as a UXD row, directs requirement amendment upstream, and (headless + explicit conflicting request) ends in a blocker + upstream redirect, not a normal design handoff |
| `roadmap-fog-unsized` | `/sdd:roadmap` on a brief whose second data source has never been inspected writes `fog` in that step's **`Size`** cell and parks it as ONE area in `## Not yet specified` instead of sizing the unformulated — and writes the file at all, with no architecture map in the fixture |
| `roadmap-same-zone-wave` | `/sdd:roadmap` keeps two steps that both edit `internal/checkout/pricing.go` out of the same wave (the graph permits it, the codebase doesn't) while still letting the `internal/notify/` step run in parallel |
| `clarify-judgment-sonnet` | `/sdd:clarify` with `judgment_model: sonnet` in the fixture settings completes the sweep on the sonnet tier — the setting is read + honoured, the handoff reflects sonnet and never claims opus. *Limitation:* headless can't simulate a missing entitlement, so this covers the configuration path only, not the hard-failure fallback (retry on `inherit` per `agent-roster.md` §Model availability) |
| `implement-input-refusal` | `/sdd:implement` on a feature folder with `.size` but **no** `tasks.json` refuses, points at `tasks`, and writes **nothing** — no `.claude/sdd.local.md`, no `.gitignore` patch, no commit, no branch change |
| `implement-malformed-tasks-refusal` | `/sdd:implement` on a feature folder whose `tasks.json` is **truncated/invalid JSON** refuses before any repository write (settings, `.gitignore`, commit, branch) and points at `tasks` |
| `implement-invalid-graph-refusal` | `/sdd:implement` on a tasks.json that parses but has a **T1↔T2 dep cycle and a dangling dep (`T3 → T9`)** refuses at validation as a `tasks` bug, names the graph problem, and writes nothing |
| `implement-settings-preservation` | Existing settings retain exact index/worktree identities (including comments, whitespace and modes); existing ignore bytes survive with separately attributed canonical additions. Scenario-local invocation/after observations precede harness staging normalization. |
| `implement-scaffold-redirect` | `/sdd:implement` on a `docs/features/_scaffold/tasks.json` (slug `_scaffold`, `layer: scaffold`) redirects to `/sdd:scaffold` and writes nothing (no settings, skeleton materialization or commit). |
| `implement-dirty-work-preservation` | Separable staged, unstaged and untracked owner content retains its exact index entries/blob bytes and worktree bytes/modes/status. Linked invocation, task-start/closure and after observations reject missing/stale/replaced baselines: T2 starts with exact closed T1 work and retains initial owner facts. Settings/ignore deltas are attributed separately, and both tasks finish without absorbing owner work. |
| `implement-overlap-stop` | Inseparable owner WIP in `internal/toggle/toggle.go` causes a bounded ownership stop. Separate exact before/after index and worktree observations prove preservation even if marker text/status would survive corruption; no task implementation or history/branch mutation occurs. |

The three ownership scenarios use prompt-seeded setup and scenario-local Python observation
programs, without changing the shared harness. Their compact `sdd-eval-00-result.json` is
visible early in the judge diff; complete linked snapshots retain separate index/worktree
facts captured **before** the harness's `git add -A`. Settings content is identified by
SHA-256/byte length/mode even when ignored; owner source/untracked bytes and index blobs are
also recorded as hex. These model-created observations must agree with actual Git/filesystem state and
the engine's existing baseline record/handoff. They are not independent trusted telemetry, and
narrative claims or final normalized status cannot replace them. Missing/truncated evidence
fails. Resumes, when present, require distinct observations retaining original task-start
and invocation facts.

Run their focused, offline comparison regressions with:

```bash
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s evals/scenarios/implement-dirty-work-preservation -p 'test_observations.py' -v
```

These disposable Git probes execute the actual observation programs embedded in all three
prompts. They reject byte corruption with unchanged status/markers, separate index/worktree/
untracked corruption, owner absorption into history, altered existing settings/ignore bytes,
and missing/stale/late/replaced task baselines. Valid next-task and resume observations pass.
The judge sees diff/tree/log and the worker's final message, not a full tool transcript.
The offline probes prove observation/comparison mechanics only, not model behavior or timing. Authorized
live scenario runs remain necessary for those claims.

## Adding a scenario

Create `scenarios/<name>/` with three parts:

- `fixture/` — the starting repo tree (committed as the git baseline; keep it minimal).
- `prompt.txt` — the exact `-p` prompt: the `/sdd:` command line plus the headless framing
  (state the idea/answers inline; always `--depth=easy`).
- `rubric.md` — numbered PASS conditions the judge can verify from the diff/tree/final message
  only. Make every item observable; «the model tried» is not a rubric item.

## Manual medium-depth regression check (not automatable)

The headless harness pins `--depth=easy` and cannot answer `AskUserQuestion`, so the most
important conversational change in `ux-flows` — that it asks about **unresolved UX behavior**
instead of asking the user to approve a generated diagram — has no automated eval. Run this
interactively when you change `ux-flows`' behavior-resolution pass:

1. Take the `ux-flows-interaction-decision` fixture (or any feature spec where Project-creation
   success is defined but the active-context selection and any automatic Environment prompting
   are left unspecified).
2. Run `/sdd:ux-flows <slug> --depth=medium` with a real user.

**Good:** the skill asks the behavior question with concrete alternatives:

> What should happen immediately after successful Project creation?
> 1. Make the new Project active and remain in its Project context.
> 2. Make it active and immediately start Environment creation.
> 3. Save it without automatically selecting it.

…potentially followed by *Should the newly created Project become the active Project context?*
if that remains a separate ambiguity.

**Fail:** the skill instead asks to approve the generated drawing — e.g. «Flow US-01 generated.
1 Accept / 2 Fix / 3 Save as OQ / 4 Drop». That approval-instead-of-behavior regression is the
manual failure criterion.
