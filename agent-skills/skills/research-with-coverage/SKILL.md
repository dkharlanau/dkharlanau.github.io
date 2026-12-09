---
name: research-with-coverage
description: Research and compare software, enterprise applications, integrations, and technical options with explicit coverage checks. Use for substantial capability comparisons, fit-gap analysis, completeness or equivalence claims, missing-feature investigations, and source-based architecture decisions where an omitted function could change the recommendation. Build a scoped inventory, trace data and scenarios to services and screens in both directions, seek counterevidence, and separate confirmed behavior from unknowns. Do not impose the full workflow on simple factual lookups.
---

# Research with Coverage

## Purpose

Produce a decision whose important claims can be traced to evidence. Treat the inventory of what must be checked as a separate deliverable from the search results.

## Use when

Apply the workflow to substantial technical comparisons and investigations where missing one capability could change a decision. Scale the artifacts to the task.

## Do not use when

Skip the full workflow for a simple factual lookup, a stylistic rewrite, or an already bounded one-step check. Never use it to imply certification or global completeness.

## Required inputs

Establish the decision, alternatives, intended users, mandatory scenarios, product/app IDs, edition/release/patch, deployment, roles, UI variant/adaptation, relevant configuration, lifecycle state, and observation date. Mark missing context as unknown. Derive a sensible initial scope and continue independent work; ask only for missing facts that could change the decision.

## Workflow

### 1. Bound the decision

- Separate display, search, create, edit, delete, export, mass processing, and navigation to another application. Record external navigation as a workaround.
- Define an inventory version, inclusion rule, exclusions with reasons, and evidence access limits. Treat “all” as a scope claim requiring an enumerated population.
- Identify mandatory capabilities and useful extras. Record which decision each mandatory capability can change.

### 2. Build independent inventories

Create three lists with stable IDs and provenance:

1. **Scenarios:** user tasks, operations, roles, organizational levels, lifecycle states, and significant exceptions.
2. **Data and behavior:** business objects, relationships, identity mappings, categories, validity, configuration, derived values, validations, and lifecycle rules. Use tables/entities as discovery anchors where appropriate.
3. **Product surfaces:** documented features, actual screens/sections/actions, services/API entities, navigation targets, authorization controls, and extension boundaries.

Use different discovery routes: a process/domain model, authoritative schema or metadata, and product documentation or observed UI. A second paraphrase of the same model-generated list is not independent coverage. Mark model-generated inventory candidates as hypotheses until checked.

Reconcile synonyms without merging different concepts. Expand critical families enough to expose direction, category, cardinality, validity, organizational level, active/draft/staging state, and identity conversion when relevant. List excluded neighboring families. Do not promise every physical table in a product.

### 3. Trace data and scenarios to the product

For each scoped capability, trace **scenario and operation → business meaning → storage/entity or behavior → service → UI/action → authorization → observable result**.

- Create one row per capability × alternative × relevant scope. Split rows when read/write, role, category, release, or lifecycle state differ.
- Identify a concrete test for the required behavior using synthetic or appropriately sanitized data.
- Record missing links as `unknown`; use `not_applicable` only with a reason.
- Do not infer UI coverage from a table row, API entity, CDS view, OData metadata, or app title. Do not infer write authorization from a visible button.

### 4. Trace the product back to scenarios and data

Start independently from relevant screens, actions, service entities, and documented features. Map them back to their business meaning, scenario, operation, role, data/behavior, and evidence.

- Find forward orphans: required data/scenarios without a verified product surface.
- Find reverse orphans: product surfaces without a mapped requirement or understood data meaning.
- Resolve each orphan or classify it as a scoped gap, workaround, exclusion with reason, or unresolved item.
- Check whether apparent coverage is only a special subset, another direction/category, another organizational level, or navigation into another app.
- Distinguish active storage from staging/change-request behavior, and standard behavior from a role or adaptation variant.

### 5. Build the evidence ledger

- Give each material claim an evidence ID, source/artifact, precise supporting passage or observation, retrieval date, applicability, and limitation.
- Prefer primary documentation, specifications, and reproducible observations. Open the relevant source; a search snippet or model summary is not proof of the full claim.
- Distinguish a KBA preview from its unread resolution. Never imply access to a protected section that was not read.
- Keep capability status separate from evidence status. A documented feature can remain locally untested; a local observation can remain unexplained at product level.
- Bound absence claims to the evidence. “Not found in the inspected screen” does not establish “unsupported in every release.” Silence in documentation does not prove absence.
- Retain conflicting evidence until scope or testing resolves it.

### 6. Try to disprove the recommendation

- Search for limitations, missing sections, known issues, alternate terminology, restricted categories, and release changes for critical capabilities.
- Seek the strongest counterexample to both support and absence claims, including evidence naming an alternative that complicates the preferred conclusion.
- Investigate permissions, adaptations, configuration, navigation context, empty data, validity, category/direction, release, and active/staged data as possible explanations. Do not assume a cause.
- For display-only designs, separate hidden edit controls from backend read-only authorization.
- Use an independent reviewer when available. Provide raw scope, inventories, sources, and observations; ask them to find unsupported claims and missing cases without your preferred answer.

### 7. Close coverage honestly

- Reconcile every included item and mandatory scenario. Resolve omissions or label them; never turn a blank into “same as the other app.”
- Report inventory version, discovery routes, exclusions, unresolved items, and environment limits.
- If reporting a fraction, define its denominator and “checked.” Separate checked rows from supported rows; a confirmed absence is checked but unsupported.
- Stop when the bounded decision is supported or additional progress requires unavailable evidence. State how remaining uncertainty could change the result.

## Decision rules

- Use capability statuses: `supported`, `partial`, `not_observed`, `unsupported_in_scope`, `unknown`, `not_applicable`.
- Use `not_observed` for a scoped local symptom such as a missing section whose cause or support boundary is unresolved. Reserve `unsupported_in_scope` for an explicitly bounded unsupported finding supported by applicable documentation or a decisive acceptance test; never promote local nonvisibility into a product-wide absence claim.
- Use evidence statuses: `documented`, `observed`, `documented_and_observed`, `inferred`, `unknown`, `conflicting`.
- Reject a candidate that demonstrably fails a mandatory acceptance criterion, including unsupported behavior or partial support that does not meet the requirement. If a workaround can close the gap, evaluate its cost, limits, and acceptance explicitly before recommending the combined solution.
- Withhold an unqualified suitability, replacement, or equivalence claim when unknown/conflicting evidence could change that claim or the candidate being selected. Continue useful work with a conditional decision and a resolving test. Do not withhold a supported recommendation for candidate B merely because irrelevant evidence about discarded candidate A remains unknown.
- Never infer completeness, numerical confidence, or reduced error probability from source count, search duration, table count, or model agreement.
- Preserve the strongest unresolved counterevidence in the conclusion.

## Output format

Lead with the decision, conditions, and blocking gaps. Follow with scope, comparison matrix, source-linked evidence, forward/reverse reconciliation, and remaining tests. Use [references/templates.md](references/templates.md) and the CSV headers in `assets/` when structured artifacts help.

## Quality gates

Check that every mandatory scenario has a row for every alternative; concepts remain distinct; claims match their sources and scope; both trace directions are reconciled; unknowns affect the conclusion; and planned tests are not described as executed. Publish only public or synthetic examples. Do not turn a user's incident into a personal anecdote without authorization.

## References

- Read [references/method.md](references/method.md) for discovery independence, evidence boundaries, and bounded completeness.
- Read [references/templates.md](references/templates.md) for the output contract and final audit.
- Read [references/examples.md](references/examples.md) for SAP BP/Fiori investigation anchors and an example outside SAP.
