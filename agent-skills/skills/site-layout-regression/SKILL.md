---
name: site-layout-regression
description: Verify a local Jekyll article or shared reading component after a layout change, including responsive connectors, deep links, keyboard order and no-script behavior. Use when comparing real rendered routes before and after an edit.
---
# Site layout regression

## Purpose
Catch visual regressions on the reader's route with reproducible local evidence.

## Use when
Typography, spacing, controls, tables, diagrams or sticky headers change.

## Do not use when
Only a static mockup is available and a live interaction result is requested.

## Required inputs
The affected route, local source checkout, existing build tools and comparison revision if available.

## Workflow
In the site repository, run `python3 scripts/site_map.py <route-or-file>` first for an unfamiliar change. Use the short plan to select owner files. Keep the full map on disk.

1. Capture a baseline before editing. Use separate build directories for concurrent work. For the knowledge site run `python3 scripts/site_review.py visual <route>`. Inspect the saved route and console summary. Use the [manual method](references/method.md) in another project.
2. Check the narrowest view, a working keyboard path and a state with missing evidence. Change width after selection. Verify that the diagram still agrees with the visible answer.
3. For comparisons, open the first answer, Tab to the next and press Enter without closing the first. At 320 × 640 confirm that the selected heading clears the sticky header and the answer begins in view. Repeat with a pointer. An exclusive group can remove the content above the focused control and leave it offscreen. Capture the open state before scrolling again.
4. Rerun the local command on the candidate. Compare matched screenshots, then run applicable site checks. Inspect related controls for shared style changes. For registered worked examples, run `node tests/study_examples.browser.mjs` against the rebuilt site and check the open images in `reports/local-review/examples/`.

## Decision rules
A clean overflow check can miss a clipped internal rail. Inspect the image. A failed build invalidates the new comparison. Keep the original failures visible in the report. Do not deploy from this workflow.

## Output format
Give the route, browser, widths, states, changed behavior and paths to proof. Report physical-device and assistive-technology coverage separately.

## Quality gates
Check focus visibility, anchor clearance, readable text and the actual target after navigation. Include both the working path and any failures.

## References
[Method](references/method.md) · [Record](references/templates.md) · [Example](references/examples.md)
