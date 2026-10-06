# Project Direction: SDD Implementation Extension

Status: draft; confirmed owner choices and source proposals are separated below.

Source: owner conversation, `README.md`, and `IMPLEMENT-EXTENSION-PLAN.md`.

## Direction at a glance

- Problem: The existing implementation workflow needs stronger ways to establish readiness, prove behavior, recover safely, and keep reusable contract descriptions accurate. The extension plan identifies these needs; it does not establish how often existing runs fail.
- Desired experience: An owner can trust that completed work has meaningful evidence, that unavailable checks remain visible, and that interruptions or corrections preserve their work. This extends the existing SDD project rather than replacing its purpose.
- First useful proof — recommendation: Use the extended workflow on a bounded change in a real repository. Show that it proves the requested behavior, preserves existing owner work, keeps applicable shared contract descriptions accurate, and hands off the result for independent review. If required evidence is unavailable, show an honest blocked handoff instead of a completion claim.

The project already provides value. This proof concerns the extension, not validation of the original project idea.

## How this should work in practice

These stories express the proposed extension scope in owner-facing terms.

| Situation | What should happen | When the owner must step in |
|---|---|---|
| Normal | An agent takes an existing task, checks that it is ready, gathers evidence that would catch credible mistakes, makes the change, and completes required checks. It updates applicable descriptions of shared contracts and leaves an understandable record for independent review. | When a new requirement, scope decision, or authorization is needed. Merging remains the owner's choice. |
| Recovery | A check fails or a run is interrupted. The agent preserves prior work and review findings, explains what remains incomplete, and resumes or restores only changes attributable to its run. Corrections receive fresh required review. | When mixed ownership makes restoration unsafe, requirements conflict, or a required capability is unavailable. |
| Must stop | The workflow cannot prove a required outcome, separate its changes from owner work, obtain required independent review, or reconcile implementation with the approved task. It leaves a bounded partial result and names the missing decision or evidence. | The owner or designated authority resolves the requirement, permission, ownership, or planning gap. The agent must not conceal it by marking the task complete. |

## Priorities and conflict rule

1. Thoroughness — owner-confirmed: prefer a well-supported result over speed or lower effort.
2. Protect owner work and preserve approved requirements — proposed supporting priority.
3. Keep the extension native to the existing SDD workflow and proportionate to the task — proposed supporting priority.

Conflict rule: Speed and convenience must yield when they would weaken required evidence or leave material uncertainty hidden. Thoroughness does not authorize broader product scope, overwriting owner work, or running checks without required permission. The order of the supporting priorities remains subject to owner confirmation.

## Scope

### In scope

- Extend the existing implementation workflow with readiness and ownership checks.
- Make evidence appropriate to the work: changed behavior, already satisfied behavior, refactoring, and documentation need truthful, meaningful checks.
- Check the capabilities actually needed to prove a result rather than assuming all integration checks depend on containers.
- Support progressive verification, safe recovery, and corrections that retain prior findings.
- Keep established descriptions of reusable contracts synchronized with the implementation, where the target repository already requires them.
- Preserve historical observations so later investigation can distinguish what happened from hypotheses about why.
- Align the existing agents, supporting documentation, and focused evaluations with the extension.

### Not in scope

- Replace the existing SDD purpose or redesign upstream planning stages.
- Introduce another task or requirements system, an external skill dependency, or a new separately invoked skill.
- Invent a contract registry for a repository that has not established one.
- Build cross-feature analytics, invent quality scores, or claim unsupported causes or cost measurements.
- Automatically merge the resulting change.

## Boundaries

### Trust

- Trusted as governing inputs: owner decisions and applicable repository/task requirements. The existing task and acceptance criteria remain the requirements source; new evidence guidance cannot add requirements.
- Fallible: generated tests, implementation summaries, author self-checks, stale documentation, and reports from isolated workers. They need evidence at the relevant boundary and required independent review.
- A successful structural check alone does not prove that the workflow behaves correctly. Unavailable or skipped checks must remain visible.
- No additional security or regulatory assurance target is established by these sources. Downstream planning must ask before claiming one.

### Intervention and decision ownership

- May proceed without asking: routine, safely attributable implementation decisions within approved scope and existing authorization; focused checks and applicable documentation updates under repository rules.
- Must ask or stop: ambiguous requirements, inseparable ownership overlap, missing required evidence or review, conflicts between planned and actual behavior, or changes that need new shared infrastructure or expanded scope.
- Existing authorization governs expensive or live checks. Thoroughness does not substitute for permission.
- Owner-controlled changes: the project purpose, priority order, scope, requirements, evidence obligations, intervention boundaries, and merge decision.
- An implementation author cannot provide the independent acceptance verdict for their own work. Updating contract descriptions is not acceptance.

## Direction ledger

### Confirmed decisions

- This remains the existing SDD project described in the README.
- Thoroughness wins over speed and effort.
- The project already has value; the current goal is to extend it.
- `IMPLEMENT-EXTENSION-PLAN.md` identifies the current scope of change.

### Recommendations awaiting approval

- Use the bounded real-repository proof described above to demonstrate the extension's value.
- Adopt the supporting priority order above. The extension plan proposes its constituent boundaries, but the owner has not explicitly ranked them.
- Treat the plan's detailed execution mechanisms as proposals to assess against this direction, rather than independently approved owner decisions.

### Assumptions

- The README remains evidence of the existing project purpose, as confirmed by the owner. Its detailed runtime and compatibility claims have not been audited in this direction exercise.
- This document governs the implementation extension; it does not rebaseline unrelated parts of SDD.

### Unresolved direction questions

- Which real change or repository should demonstrate the first useful proof? This prevents selecting the owner-facing demonstration, but does not change the stated extension scope.
- Is the proposed supporting priority order acceptable? Until confirmed, downstream work cannot use that order to resolve a conflict between preserving existing workflow behavior and stronger evidence requirements; it must bring the conflict back to the owner.

## Contract for technical planning

- Technical work must cite the direction outcome, scenario, priority, or boundary it advances.
- Technical work may choose implementation details within confirmed direction and approved scope.
- It must preserve requirements, ownership, evidence, independent-review, and intervention boundaries.
- It must distinguish technical recommendations from owner-approved choices; this draft does not make every mechanism in the extension plan approved.
- If useful work requires new behavior, a changed priority, a different assurance level, trust assumption, intervention rule, or wider scope, return a plain-language direction delta for owner approval before making that work implementation-ready.

## Source notes

- `README.md` supplies the existing guided, artifact-based development purpose, repository adaptation, independent review, verification, and owner-controlled merge boundary. Its future-directions list is explicitly exploratory and is not added to this scope.
- `IMPLEMENT-EXTENSION-PLAN.md` is explicitly marked proposed. It supplies the current extension scope and proposed safety/evidence boundaries. Its file map, execution sequence, settings, and evaluation procedures remain technical proposals rather than direction decisions.
- The README's blanket test-first and container-based integration descriptions differ from the extension's proposed evidence routes and capability checks. The plan explicitly proposes aligning those descriptions; they should not be read as two simultaneously governing completion rules.
- No implementation, feasibility audit, or behavioral evaluation was performed during this direction extraction.
