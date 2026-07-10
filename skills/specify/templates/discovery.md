---
status: Draft
owner: "<feature owner>"
updated_at: "<today YYYY-MM-DD>"
trigger: "<unfamiliar-domain | regulated | high-risk | current-facts | material-assumptions>"
---

# Discovery - <slug>

<!-- instruction:
Write this artifact only when the specify discovery gate fires. Keep it factual and planning-oriented:
what must be true about the domain, what is uncertain, what can fail, and what should be measured.
If authoritative/current research was needed but unavailable, write the exact marker RESEARCH_LIMITED
under Sources and explain the missing verification. Do not invent citations. -->

## 1. Why Discovery Was Needed

<!-- instruction: 2-4 bullets naming the trigger(s): unfamiliar domain, regulation/standards,
high-risk assumptions, safety/security/privacy impact, operational failure risk, or current
external facts. -->

- <trigger and why it affects planning>

## 2. Domain Facts

<!-- instruction: facts the spec/design/tests must respect. Prefer authoritative/current sources.
Use "Fact / Source / Planning impact" rows. -->

| Fact | Source | Planning impact |
|---|---|---|
| <domain rule or workflow norm> | <citation or RESEARCH_LIMITED> | <scope/design/test consequence> |

## 3. Assumptions To Carry Forward

<!-- instruction: assumptions that are not yet facts. Every assumption needs an owner and a
decision point so downstream stages know when to validate or revisit it. -->

| Assumption | Why it matters | Owner | Revisit by |
|---|---|---|---|
| <assumption> | <impact if wrong> | <role/name> | <stage/date> |

## 4. Sources

<!-- instruction:
List authoritative sources used, with access date when relevant, or write:
RESEARCH_LIMITED - <what could not be verified and why>.
Keep competitive research out unless it directly establishes a domain fact. -->

- <source title> - <URL/path/query>, accessed <YYYY-MM-DD>, supports <facts>

## 5. Edge Cases

<!-- instruction: domain edge cases, not implementation exceptions. -->

| Edge case | Expected product behavior | Where it should appear |
|---|---|---|
| <case> | <business response> | <spec AC / NFR / open question / later test> |

## 6. Failure Modes

<!-- instruction: operational/product failures and how they show up. These seed spec §6.1, §8,
design risks, and test planning. -->

| Failure mode | User/business impact | Detection signal | Mitigation seed |
|---|---|---|---|
| <failure> | <impact> | <metric/log/support signal> | <prevention or response idea> |

## 7. Risk Register

<!-- instruction: include only risks that should survive into downstream planning. Severity is
High/Medium/Low. Status is Open/Accepted/Mitigated. -->

| Risk | Severity | Trigger | Mitigation or next decision | Owner | Status |
|---|---|---|---|---|---|
| <risk> | <High/Medium/Low> | <what makes it real> | <action or decision> | <role/name> | <Open/Accepted/Mitigated> |

## 8. Measurement Seeds

<!-- instruction: early candidates for spec §7. They are seeds, not final KPIs; keep them
observable and connect each to a risk, assumption, or success claim. -->

| Signal | Why it matters | Possible source/event | Baseline known? | Decision it informs |
|---|---|---|---|---|
| <metric or qualitative signal> | <risk/assumption/success claim> | <instrumentation or review source> | <yes/no/TBD> | <ship/iterate/stop decision> |
