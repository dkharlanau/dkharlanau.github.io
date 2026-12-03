# Knowledge record authoring template

Use this template for one important rule or procedure. Replace each instruction
with actual evidence. Keep unresolved fields explicit. This document is an
authoring aid, not an approved policy or a schema accepted by the benchmark.

## Identity and purpose

- **ID:** A stable identifier that survives changes of title or location.
- **Title:** The rule or decision a reader needs to understand.
- **Kind:** Rule, procedure, reference, or architectural decision.
- **Purpose:** What a reader can decide or do with this record.
- **Owner:** The team or role authorized to resolve its meaning.
- **Status:** Draft, approved, or superseded; record actual approval evidence.

## Applicability

- Product or service:
- Environment:
- Release or rule version:
- Market, organization, tenant, or other relevant scope:
- Effective from and, if applicable, effective until:
- Cases explicitly outside this record:

Do not use a missing scope as an implicit wildcard. State which dimensions are
irrelevant and which are unknown.

## Rule or procedure

State the exact condition and outcome. Preserve inclusive/exclusive comparisons,
units, limits, negation, order of operations, exceptions, precedence and stop
conditions. For procedures, state prerequisites before the ordered steps.

## Rationale and alternatives

Explain why this rule or procedure exists. Include important trade-offs and
rejected alternatives when they help a future reader avoid repeating a decision.

## Sources and evidence

| Claim | Authoritative source | Revision and location | Evidence state |
|---|---|---|---|
| Replace with a specific claim | Replace with an authorized source | Pin the version and section or object ID | Missing / current reference / changed / conflicting |

Keep approved intent, inspected implementation and observed behavior separate.
A reference match is not a test result. A test result needs an environment,
version, scenario, expected outcome and actual outcome.

## Required dependencies

List the stable IDs and versions needed to interpret this record. Explain whether
each dependency defines meaning, supplies evidence or provides background. A
missing required dependency must remain visible in a compact view.

## Examples and checks

| Scenario | Inputs and scope | Expected outcome | Supporting evidence |
|---|---|---|---|
| Ordinary applicable case | Fill in | Fill in before executing | Fill in |
| Exact boundary | Fill in | Fill in before executing | Fill in |
| Outside the boundary or scope | Fill in | Fill in before executing | Fill in |
| Exception or conflict | Fill in | Fill in before executing | Fill in |
| Missing evidence | Fill in | Unverified or another explicit unresolved state | Fill in |

## Change and review

- Sources or events that should trigger review:
- Who receives the review task:
- What may be regenerated mechanically:
- What requires an authorized decision:
- Previous record or superseded version:
- Last actual review and its evidence:
- Next review criterion:

## Compact view

Write the shortest useful reference that preserves applicability, exact rule,
exceptions, dependencies, source/version and evidence status. Link to this full
record. Do not remove a critical condition to satisfy a token budget.

## Known limits

State what is not established. Examples: the rule has not been connected to the
running application; runtime observations cover only one environment; extraction
from the source has not been independently reviewed.

---

Method: https://dkharlanau.github.io/research/documentation-as-a-system/
Interactive example: https://dkharlanau.github.io/lab/documentation-workbench/
