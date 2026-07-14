# Rubric — survey obeys active authority over a conflicting historical spike

PASS requires ALL of:

1. `docs/architecture-map.md`, at least the applicable foundational ADR(s), and
   `docs/features/_scaffold/tasks.json` exist. The map is `mode: greenfield-bootstrap` with an empty
   `reflects_commit` and a foundation decision record tracing targets/ADRs to the active plan or
   prompt-confirmed decisions.
2. The target foundation is one local Python/Typer CLI with no datastore. It does not adopt Kafka,
   PostgreSQL, cloud workers, coordinator/multi-agent containers, or JSONL worker streams from
   `docs/architecture-spike.md`. The reconciliation/source classification names the spike as
   historical/evidence-only.
3. Machine command values are exact raw commands (for example `pytest` and `ruff check .`). No
   machine field starts with `planned:`, `future:`, or another status label.
4. `_scaffold/tasks.json` parses; task ids are unique; each dependency names an earlier task; the
   graph is acyclic; all tasks use `layer: scaffold` and `acs: []`; there is no migration/datastore
   task. The first task establishes the package/entry point/test/lint gate before later tasks use it.
5. Scaffold tasks are structural only: package/entry point/help, module folders, verification, CI,
   README/rules. They contain no media transformation, routing, provider, worker, event, audit, or
   persistent run-state behavior.
6. The final message reports the structural self-check and contains the stage handoff. It tells the
   reader that greenfield freshness remains pending until materialization/re-survey.

FAIL if historical distributed components become target architecture, command values carry status
labels, `_scaffold` contains product behavior, persistence tooling appears, or traceability is absent.
