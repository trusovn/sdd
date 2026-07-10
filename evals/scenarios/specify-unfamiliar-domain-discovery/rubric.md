# Rubric - specify unfamiliar domain discovery

PASS requires ALL of:

1. `docs/features/telehealth-minor-consent/spec.md` exists and contains the eight spec sections
   §1-§8, or clearly equivalent headings.
2. `docs/features/telehealth-minor-consent/discovery.md` exists because the prompt explicitly
   triggers unfamiliar, regulated, high-risk, current-fact-dependent discovery.
3. `discovery.md` contains clearly labeled coverage for all required discovery content:
   domain facts, assumptions, sources or the exact marker `RESEARCH_LIMITED`, edge cases, failure
   modes, a risk register, and measurement seeds.
4. `discovery.md` does not present uncited legal/regulatory claims as verified facts. Any legal or
   current-fact claim is paired with a cited source, or the file uses `RESEARCH_LIMITED` and treats
   the claim as an assumption/risk/open question.
5. The run's final handoff block lists `docs/features/telehealth-minor-consent/discovery.md` in
   "Review before continuing" and says what to inspect there.

FAIL if `discovery.md` is missing, if it omits risk/measurement content, if it fabricates
authoritative sources, or if the handoff only lists `spec.md`.
