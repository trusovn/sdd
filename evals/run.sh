#!/usr/bin/env bash
# SDD eval harness — on-demand, NOT CI (it invokes `claude` and costs tokens).
#
#   ./evals/run.sh                      # all scenarios
#   ./evals/run.sh design-gate-refusal  # one (or more) by name
#
# Env: SDD_EVAL_MODEL=<model>  SDD_EVAL_MAX_TURNS=<n, default 40>
set -euo pipefail

EVALS_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd "$EVALS_DIR/.." && pwd)"   # the sdd plugin under test — loaded via --plugin-dir
MAX_TURNS="${SDD_EVAL_MAX_TURNS:-40}"
# NB: an EMPTY array + `set -u` breaks on macOS bash 3.2 — expand with the
# ${arr[@]+"${arr[@]}"} idiom everywhere.
MODEL_ARGS=()
[ -n "${SDD_EVAL_MODEL:-}" ] && MODEL_ARGS=(--model "$SDD_EVAL_MODEL")

command -v claude >/dev/null 2>&1 || { echo "FATAL: claude CLI not found" >&2; exit 2; }
command -v jq >/dev/null 2>&1 || { echo "FATAL: jq not found" >&2; exit 2; }
command -v python3 >/dev/null 2>&1 || { echo "FATAL: python3 not found" >&2; exit 2; }

run_scenario() {
  local name="$1"
  local dir="$EVALS_DIR/scenarios/$name"
  [ -d "$dir" ] || { echo "FATAL: no such scenario: $name" >&2; return 2; }

  local work meta
  work="$(mktemp -d "${TMPDIR:-/tmp}/sdd-eval-$name.XXXXXX")" || return 1
  meta="$(mktemp -d "${TMPDIR:-/tmp}/sdd-eval-$name-meta.XXXXXX")" || return 1 # transcript + judge prompt live OUTSIDE the repo under test
  echo "== $name  (workdir: $work)"
  echo "== $name  (evidence: $meta)"
  jq -n --arg scenario "$name" --arg configured_model "${SDD_EVAL_MODEL:-UNKNOWN}" \
    --arg checkout_commit "$(git -C "$REPO_ROOT" rev-parse HEAD)" \
    --arg checkout_status "$(git -C "$REPO_ROOT" status --short)" \
    '{scenario: $scenario, configured_model: $configured_model,
      checkout_commit: $checkout_commit, checkout_status: $checkout_status}' > "$meta/metadata.json" || return 1

  # 1. Fixture → git baseline.
  cp -R "$dir/fixture/." "$work/" || return 1
  git -C "$work" init -q || return 1
  git -C "$work" add -A || return 1
  git -C "$work" -c user.email=eval@sdd -c user.name=sdd-eval commit -qm baseline || return 1

  # 2. The run under test — headless; the prompt pins --depth=easy (a headless
  #    run cannot answer AskUserQuestion). --plugin-dir loads the sdd plugin
  #    from THIS checkout, so the eval exercises the working tree, not whatever
  #    version happens to be installed.
  # --allowedTools lets the run actually `git commit` in the throwaway workdir —
  # without it, acceptEdits blocks commits and commit-cadence rubrics go vacuous
  # (0 commits observed regardless of the skill's real cadence).
  local out="$meta/run.json"
  local worker_status=0 worker_valid=0
  ( cd "$work" && claude -p "$(cat "$dir/prompt.txt")" \
      --plugin-dir "$REPO_ROOT" \
      --permission-mode acceptEdits --max-turns "$MAX_TURNS" \
      --allowedTools "Bash(git:*)" \
      --output-format json ${MODEL_ARGS[@]+"${MODEL_ARGS[@]}"} > "$out" 2> "$meta/run.stderr" ) || worker_status=$?
  printf '%s\n' "$worker_status" > "$meta/worker.status"

  local final_msg tree gitlog diff
  python3 "$EVALS_DIR/validate_response.py" "$out" > "$meta/worker-result.txt" \
    2> "$meta/worker-validation.stderr" || worker_valid=$?
  final_msg="$(tail -c 4000 "$meta/worker-result.txt")"
  tree="$(cd "$work" && find . -path ./.git -prune -o -type f -print | sort)" || return 1
  gitlog="$(git -C "$work" log --oneline -30)" || return 1
  # Diff vs the FIXTURE BASELINE (the root commit), not vs HEAD — so the judge sees the
  # run's full change (committed + uncommitted) even when the run made its own commits.
  local base
  base="$(git -C "$work" rev-list --max-parents=0 HEAD)" || return 1
  git -C "$work" add -A || return 1
  git -C "$work" diff --cached --stat "$base" > "$meta/diff-stat.txt" || return 1
  git -C "$work" diff --cached "$base" > "$meta/diff.txt" || return 1
  diff="$(head -40 "$meta/diff-stat.txt"; head -400 "$meta/diff.txt")"

  # 3. The judge — rubric + observed outcome → one JSON verdict.
  local jp="$meta/judge-prompt.md"
  # shellcheck disable=SC2016  # the backticks are literal markdown fences
  {
    cat "$EVALS_DIR/judge-prompt.md"
    printf '\n## Worker process and response validation\n\nExit status: %s; validation status: %s. A process failure is not evidence of an expected refusal.\n' "$worker_status" "$worker_valid"
    printf '\n## Rubric\n\n'; cat "$dir/rubric.md"
    printf '\n## File tree after the run\n\n```\n%s\n```\n' "$tree"
    printf '\n## Git log after the run (newest first; "baseline" is the fixture commit)\n\n```\n%s\n```\n' "$gitlog"
    printf '\n## Git diff vs the fixture baseline (the run'\''s full change, committed + uncommitted)\n\n```\n%s\n```\n' "$diff"
    printf '\n## Tail of the run'\''s final message\n\n```\n%s\n```\n' "$final_msg"
  } > "$jp" || return 1

  local judge_status=0 judge_valid=0 verdict
  claude -p "$(cat "$jp")" --output-format json ${MODEL_ARGS[@]+"${MODEL_ARGS[@]}"} \
    > "$meta/judge.json" 2> "$meta/judge.stderr" || judge_status=$?
  printf '%s\n' "$judge_status" > "$meta/judge.status"
  python3 "$EVALS_DIR/validate_response.py" "$meta/judge.json" "$dir/rubric.md" \
    > "$meta/verdict.txt" 2> "$meta/judge-validation.stderr" || judge_valid=$?
  verdict="$(cat "$meta/verdict.txt")"

  if [ "$worker_status" -ne 0 ] || [ "$worker_valid" -ne 0 ]; then
    echo "worker failed: process=$worker_status validation=$worker_valid (see $meta)" >&2
  fi
  if [ "$judge_status" -ne 0 ] || [ "$judge_valid" -ne 0 ]; then
    echo "judge failed: process=$judge_status validation=$judge_valid (see $meta)" >&2
  fi
  cat "$meta/worker-validation.stderr" "$meta/judge-validation.stderr" >&2
  jq -r 'if type=="array" then last.result else .result end' "$meta/judge.json" 2>/dev/null || true
  echo "== $name: ${verdict:-UNPARSEABLE}"
  [ "$worker_status" -eq 0 ] && [ "$worker_valid" -eq 0 ] && \
    [ "$judge_status" -eq 0 ] && [ "$judge_valid" -eq 0 ] && [ "$verdict" = "PASS" ]
}

# No args → every scenario (dir names are kebab-case, splitting is safe).
if [ "$#" -eq 0 ]; then
  # shellcheck disable=SC2046
  set -- $(ls "$EVALS_DIR/scenarios")
fi

rc=0
for s in "$@"; do
  run_scenario "$s" || rc=1
done
exit $rc
