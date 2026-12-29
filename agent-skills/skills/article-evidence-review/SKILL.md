---
name: article-evidence-review
description: Locate a Labs article or SAP mechanism and check evidence, release scope, assessment links and missing dependencies before editing. Use for local knowledge site maintenance, not diagnosis of a live SAP system.
---
# Article evidence review

## Purpose
Find the smallest set of source records that can support the requested edit.

## Use when
A reader needs to reconstruct a determination or challenge the source of a result.

## Do not use when
The task is to run a business transaction or certify a configuration.

## Required inputs
A route, title, skill or mechanism ID. Work from the repository root.

## Workflow
In the site repository, run `python3 scripts/site_map.py <route-or-file>` first for an unfamiliar change. Use the short plan to select owner files. Keep the full map on disk.

1. With the site checkout, run `python3 scripts/site_review.py find <terms>` and `python3 scripts/site_review.py brief <route>`. Use `--step ID` for the single mechanism in question. Read its source block and cited records.
2. Compare the actual document input, master data, configuration and observable output. Check the related interview question before proposing new material. Record one alternative that produces the same visible result and the first observation that could distinguish it.
3. For Pricing or Sales Order run `python3 scripts/site_review.py check <slug>`. Follow the repository's publication checks for broader changes. In a portable skill copy without the site scripts, use the supplied article and [manual method](references/method.md).

## Decision rules
Treat the compact brief as a pointer. Verify external facts when necessary. Keep unknown results unknown. A synthetic case never establishes a customer's outcome. Send only the unresolved question and necessary public evidence to any further review.

## Output format
Name the route, decision, evidence IDs, scope, uncertainty and next check. When the task includes a worked example, pass those facts and the alternative to visual-study-authoring. Keep long logs local.

## Quality gates
Require a traceable source for each changed rule. Report unexecuted checks and contradictory evidence. No publication is implied.

## References
[Method](references/method.md) · [Brief](references/templates.md) · [Worked example](references/examples.md)
