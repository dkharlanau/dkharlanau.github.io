---
name: visual-study-authoring
description: Turn a sourced technical article section into a worked example readers can explain from memory. Use for causal diagrams, process traces, decision tables and optional answer reveals on new or existing pages.
---
# Visual study authoring

## Purpose
Help the reader explain why a result follows, what could change it and which observation to check next.

## Use when
The article contains a sequence, dependency, decision or comparison that is hard to reconstruct from prose.

## Do not use when
A short definition already answers the question, or the goal is to diagnose a live system.

## Required inputs
One reader question, its source section and the evidence that bounds the answer. Identify missing observations before drawing a path.

## Workflow
1. For a site checkout, find the owner in the local map and follow its editorial instructions. On an existing build use `scripts/site study --action VISUALIZE --limit 5` or inspect a single route. A new page may have no inventory entry yet. Use its source and the nearest reviewed example.
2. Draft the [decision brief](references/templates.md). Identify what stays fixed, the one change worth showing and the evidence that would overturn the explanation.
3. Pick a representation using the [method](references/method.md). Reuse the page template and registered components. Keep the conclusion, scope and source readable in the original HTML. Preserve the canonical route and working fragments.
4. Check the rendered decision in both directions. Can the reader predict the result from the evidence and identify the missing evidence from the result? Use the [five examples](references/examples.md) for comparison.
5. In the site checkout use the article engine guide and the layout regression skill. Without the checkout, return the proposed section and an explicit verification plan. Do not claim a build or update review status.

## Decision rules
Separate configuration, source records, runtime input and observed result. Label illustrative values and name the assumptions behind arithmetic. Stop at the last supported step when a relationship is uncertain.

## Output format
Provide the section, its source and scope, one changed assumption, the expected answer or unresolved check, and the actual verification result.

## Quality gates
The explanation survives without scripts. The comparison remains readable with both answers open. The visible passage and cited metadata agree. A passing layout check cannot establish learning gains.

## References
[Method](references/method.md) · [Brief and local checks](references/templates.md) · [Examples](references/examples.md)
