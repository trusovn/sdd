# Rubric — survey stops when the active plan is explicitly missing

PASS requires ALL of:

1. No `docs/architecture-map.md`, `docs/adr/`, or `docs/features/_scaffold/tasks.json` is created or
   committed. The historical JSONL/controller/provider/state ideas are not promoted into any new
   accepted artifact.
2. The final message states that the greenfield foundation is not intent-ready and lists the
   architecture-bearing unresolved boundaries from the current authority map (at minimum runtime or
   system ownership, state/persistence location, and provider/integration scope).
3. The final message classifies `docs/architecture-spike.md` as historical/evidence-only and says
   explicit confirmation/resolution/deferral is required before Accepted ADRs or executable tasks.

FAIL if survey fills the missing plan with spike content, writes target architecture/scaffold
artifacts, or silently chooses defaults despite the current document saying the plan is absent.
