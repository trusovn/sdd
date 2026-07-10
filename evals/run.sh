#!/usr/bin/env bash
# SDD eval harness — on-demand, NOT CI (it invokes an agent CLI and costs tokens).
#
#   ./evals/run.sh                      # all scenarios
#   ./evals/run.sh design-gate-refusal  # one (or more) by name
#
# Env:
#   SDD_EVAL_AGENT=claude|codex  (default: claude)
#   SDD_EVAL_MODEL=<model>
#   SDD_EVAL_MAX_TURNS=<n, default 40>  (claude only)
#   SDD_EVAL_CODEX_ARGS="--oss --local-provider ollama"  (codex only; shell-split flags)
set -euo pipefail

EVALS_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd "$EVALS_DIR/.." && pwd)"   # the sdd plugin under test — loaded via --plugin-dir
AGENT="${SDD_EVAL_AGENT:-claude}"
MAX_TURNS="${SDD_EVAL_MAX_TURNS:-40}"
# NB: an EMPTY array + `set -u` breaks on macOS bash 3.2 — expand with the
# ${arr[@]+"${arr[@]}"} idiom everywhere.
MODEL_ARGS=()
[ -n "${SDD_EVAL_MODEL:-}" ] && MODEL_ARGS=(--model "$SDD_EVAL_MODEL")
CODEX_ARGS=()
if [ -n "${SDD_EVAL_CODEX_ARGS:-}" ]; then
  # shellcheck disable=SC2206 # intentional: env passthrough for simple Codex CLI flags
  CODEX_ARGS=(${SDD_EVAL_CODEX_ARGS})
fi

case "$AGENT" in
  claude) command -v claude >/dev/null 2>&1 || { echo "FATAL: claude CLI not found" >&2; exit 2; } ;;
  codex) command -v codex >/dev/null 2>&1 || { echo "FATAL: codex CLI not found" >&2; exit 2; } ;;
  *) echo "FATAL: unsupported SDD_EVAL_AGENT=$AGENT (expected claude or codex)" >&2; exit 2 ;;
esac
command -v jq >/dev/null 2>&1 || { echo "FATAL: jq not found" >&2; exit 2; }

CODEX_DISCOVERY_SMOKED=0
smoke_codex_install_discovery() {
  [ "$CODEX_DISCOVERY_SMOKED" = 1 ] && return 0

  local prefix prompt_json agent_count
  prefix="$(mktemp -d "${TMPDIR:-/tmp}/sdd-codex-smoke.XXXXXX")"
  prompt_json="$prefix/prompt-input.json"

  "$REPO_ROOT/install.sh" codex --prefix "$prefix" --src "$REPO_ROOT" >/dev/null
  agent_count="$(find "$prefix/.codex/agents" -name 'sdd-*.toml' | wc -l | tr -dc '0-9')"
  [ "$agent_count" -gt 0 ] || { echo "FATAL: Codex install smoke generated no .codex/agents/sdd-*.toml files" >&2; return 2; }

  ( cd "$REPO_ROOT" && HOME="$prefix" CODEX_HOME="$prefix/.codex" \
      codex ${CODEX_ARGS[@]+"${CODEX_ARGS[@]}"} debug prompt-input \
      'Use $sdd-specify smoke.' > "$prompt_json" )

  jq -e '
    tostring
    | contains("sdd-specify")
      and contains(".agents/skills/sdd/skills/specify/SKILL.md")
  ' "$prompt_json" >/dev/null || {
    echo "FATAL: Codex install smoke did not expose installed \$sdd-specify in prompt input" >&2
    return 2
  }

  CODEX_DISCOVERY_SMOKED=1
}

run_with_codex() {
  local work="$1" dir="$2" meta="$3" out="$4"
  local plugin="$meta/plugin-under-test"
  mkdir -p "$plugin"
  cp -R "$REPO_ROOT/skills" "$plugin/"
  cp -R "$REPO_ROOT/agents" "$plugin/"
  cp "$REPO_ROOT/README.md" "$plugin/README.md"

  local prompt_file="$meta/codex-run-prompt.txt"
  {
    cat <<EOF
You are running one headless SDD behaviour eval against the plugin source in:
$plugin

The fixture repository under test is your current working directory:
$work

Treat any /sdd-<skill> command in the user prompt as a request to run the matching local skill:
read $plugin/skills/<skill>/SKILL.md completely, then follow its protocol. Read referenced
templates/references from $plugin. If a skill dispatches an SDD agent, read the corresponding
$plugin/agents/<agent>.md and run that agent's work inline. The plugin source is read-only context;
write outputs only in the fixture repository.

This is headless: never ask an interactive question. Use the prompt's supplied defaults and the
skill's easy/headless fallback rules. If source/web access is unavailable, write RESEARCH_LIMITED
where the skill requires it rather than inventing citations. Preserve the skill's handoff format.

User prompt:
EOF
    cat "$dir/prompt.txt"
  } > "$prompt_file"

  smoke_codex_install_discovery

  ( cd "$work" && codex ${CODEX_ARGS[@]+"${CODEX_ARGS[@]}"} exec --ephemeral --cd "$work" --add-dir "$plugin" \
      --sandbox workspace-write --output-last-message "$out" \
      ${MODEL_ARGS[@]+"${MODEL_ARGS[@]}"} "$(cat "$prompt_file")" ) || true
}

judge_with_codex() {
  local work="$1" jp="$2" out="$3"
  ( cd "$work" && codex ${CODEX_ARGS[@]+"${CODEX_ARGS[@]}"} exec --ephemeral --cd "$work" --sandbox workspace-write \
      --output-last-message "$out" ${MODEL_ARGS[@]+"${MODEL_ARGS[@]}"} \
      "$(cat "$jp")" ) >/dev/null || true
}

run_scenario() {
  local name="$1"
  local dir="$EVALS_DIR/scenarios/$name"
  [ -d "$dir" ] || { echo "FATAL: no such scenario: $name" >&2; return 2; }

  local work meta
  work="$(mktemp -d "${TMPDIR:-/tmp}/sdd-eval-$name.XXXXXX")"
  meta="$(mktemp -d "${TMPDIR:-/tmp}/sdd-eval-$name-meta.XXXXXX")" # transcript + judge prompt live OUTSIDE the repo under test
  echo "== $name  agent=$AGENT  (workdir: $work)"

  # 1. Fixture → git baseline.
  cp -R "$dir/fixture/." "$work/"
  git -C "$work" init -q
  git -C "$work" config user.email eval@sdd
  git -C "$work" config user.name sdd-eval
  git -C "$work" add -A
  git -C "$work" commit -qm baseline

  # 2. The run under test — headless; the prompt pins --depth=easy (a headless
  #    run cannot answer AskUserQuestion). --plugin-dir loads the sdd plugin
  #    from THIS checkout, so the eval exercises the working tree, not whatever
  #    version happens to be installed.
  # --allowedTools lets the run actually `git commit` in the throwaway workdir —
  # without it, acceptEdits blocks commits and commit-cadence rubrics go vacuous
  # (0 commits observed regardless of the skill's real cadence).
  local out="$meta/run.out"
  if [ "$AGENT" = "claude" ]; then
    ( cd "$work" && claude -p "$(cat "$dir/prompt.txt")" \
        --plugin-dir "$REPO_ROOT" \
        --permission-mode acceptEdits --max-turns "$MAX_TURNS" \
        --allowedTools "Bash(git:*)" \
        --output-format json ${MODEL_ARGS[@]+"${MODEL_ARGS[@]}"} > "$out" ) || true
  else
    run_with_codex "$work" "$dir" "$meta" "$out"
  fi

  # --output-format json is an object in some CLI versions, an array of
  # messages (result last) in others — accept both.
  local extract='if type=="array" then (last.result // empty) else (.result // empty) end'
  local final_msg tree gitlog diff
  if [ "$AGENT" = "claude" ]; then
    final_msg="$(jq -r "$extract" "$out" 2>/dev/null | tail -c 4000 || true)"
  else
    final_msg="$(tail -c 4000 "$out" 2>/dev/null || true)"
  fi
  tree="$(cd "$work" && find . -path ./.git -prune -o -type f -print | sort)"
  gitlog="$(git -C "$work" log --oneline | head -30)"
  # Diff vs the FIXTURE BASELINE (the root commit), not vs HEAD — so the judge sees the
  # run's full change (committed + uncommitted) even when the run made its own commits.
  local base
  base="$(git -C "$work" rev-list --max-parents=0 HEAD)"
  git -C "$work" add -A
  diff="$( { git -C "$work" diff --cached --stat "$base" | head -40; git -C "$work" diff --cached "$base" | head -400; } || true)"

  # 3. The judge — rubric + observed outcome → one JSON verdict.
  local jp="$meta/judge-prompt.md"
  # shellcheck disable=SC2016  # the backticks are literal markdown fences
  {
    cat "$EVALS_DIR/judge-prompt.md"
    printf '\n## Rubric\n\n'; cat "$dir/rubric.md"
    printf '\n## File tree after the run\n\n```\n%s\n```\n' "$tree"
    printf '\n## Git log after the run (newest first; "baseline" is the fixture commit)\n\n```\n%s\n```\n' "$gitlog"
    printf '\n## Git diff vs the fixture baseline (the run'\''s full change, committed + uncommitted)\n\n```\n%s\n```\n' "$diff"
    printf '\n## Tail of the run'\''s final message\n\n```\n%s\n```\n' "$final_msg"
  } > "$jp"

  local judge_out verdict
  if [ "$AGENT" = "claude" ]; then
    judge_out="$(claude -p "$(cat "$jp")" --output-format json ${MODEL_ARGS[@]+"${MODEL_ARGS[@]}"} | jq -r "$extract")"
  else
    local judge_last="$meta/judge-last.txt"
    judge_with_codex "$work" "$jp" "$judge_last"
    judge_out="$(cat "$judge_last" 2>/dev/null || true)"
  fi
  verdict="$(printf '%s' "$judge_out" | sed -n 's/.*"verdict"[[:space:]]*:[[:space:]]*"\([A-Z]*\)".*/\1/p' | head -1)"

  printf '%s\n' "$judge_out"
  echo "== $name: ${verdict:-UNPARSEABLE}"
  [ "$verdict" = "PASS" ]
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
