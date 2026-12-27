# How to challenge a prototype

## Start with the decision

Write one sentence a person can act on. “Inspect this box once” requires a way to distinguish a held box, a new arrival and a confirmed inspection. “Detect movement” leaves all three unanswered. Name the user, the worst credible error and the evidence needed to accept the result.

Scope the active build. Match variant, quantity, revision, photographs, schematics and firmware target before combining sources. For a kit, separate parts in hand from missing parts, tools and consumables. Reuse the smallest adequate part when possible. Keep cost, lead time, service access and library support explicit. A catalogue entry does not establish ownership.

For staged builds, reconcile the selected stage and every cumulative requirement against the harness, firmware flags and actual inventory. Separate later options and mutually exclusive lessons. Count repeated links and long runs by endpoint, length and connector type. A bundle quantity is provisional until its contents and available stock are confirmed. Distinguish an uncovered requirement from a confirmed shortage.

## Choose the next branch

| Decision | Start with | Try to falsify it |
| --- | --- | --- |
| Does this need electronics? | A hand-operated mock-up and visible cue | A user cannot tell what to do after the cue disappears |
| Which controller fits? | Required workload, interfaces and actual stock | The proposed board lacks the interface once memory, debug or radio use is counted |
| Can the signals meet? | Both endpoint tables and a power-off schematic trace | One end is unpowered while the other drives the line |
| Is the reading meaningful? | Known positions and an independent reference | A gap, reflection or stale sample produces a confident decision |
| Will it fit and stay serviceable? | A section through the limiting connector | The largest plug fits the hole but cannot turn or leave |
| Can it recover? | An invalid input, restart and delayed confirmation | The same physical event creates a second action |
| Can it leave the bench? | A hazard analysis with target users and market | A foreseeable misuse defeats the assumed safeguard |

## Check again from the other end

1. List the facts that came from the user, manufacturer and project separately. Record revision, section, units, conditions and missing items. Date-sensitive limits need a current lookup. Keep the evidence status explicit if only the snapshot is available.
2. Recreate the critical bound using a second method. From remaining current, work back to the maximum allowed accessory peak. From required clearance, reconstruct the minimum opening. A repeated script invocation is a repeatability check only.
3. Change the most fragile assumption. Examples include radio on during sampling, a connector installed from inside, a service hatch closed or a sensor stuck high on boot. Name both the expected result and the stop condition before trying the check.
4. If the first and second checks disagree, keep the discrepancy open. Prefer a smaller unpowered test over a speculative connection. Record the result, revision, invalidated claim, decision owner and next check.

Use a short explanation for a teaching request. Show one example, let the learner predict a changed case, then give the reasoning and boundary. For a build, supply only the relevant artefacts from [templates](templates.md). For a fault, rank competing explanations by observable differences and check the least invasive one first.
