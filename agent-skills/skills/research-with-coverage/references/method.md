# Method boundaries

## Independent discovery

Build inventories from different evidence routes so the same omission is less likely to remain invisible in every list. This is a design principle, not a measured probability guarantee.

Use scenario/process descriptions to discover required behavior. Use schema, Dictionary, released API metadata, configuration, and lifecycle descriptions to discover concepts and data dimensions. Use exact product documentation and actual screens to discover exposed capabilities.

Keep each inventory's provenance. Different assistants using the same source and prompt do not create independent evidence. A model-generated table list is a starting hypothesis, not the system's authoritative schema.

Use a domain family to bound work before enumerating physical tables. A list of every table still misses calculated fields, validation rules, external services, authorization, workflow, and UI behavior. Include those when the decision requires them.

## What each evidence layer establishes

| Evidence | Establishes within its scope | Does not establish by itself |
|---|---|---|
| Schema/table definition | Storage structure and keys | An app's display or edit support |
| Existing data row | Persistence of that record | UI exposure, visibility to a role, or valid business state |
| API/CDS/OData metadata | Declared service contract | Installed app usage or complete UI support |
| Successful service read | That request returned data in its tested context | A particular screen displays it |
| Screenshot | Visible state for that user and context | Universal product availability, persistence, or backend authorization |
| Reproducible UI test | Observed task behavior in that setup | Every release, role, category, or data shape |
| Product documentation | Documented behavior for the stated scope | Activation and behavior in an uninspected installation |
| KBA preview | The publicly visible symptom and environment | Its protected cause or resolution |

## Negative claims

Increase claim strength only when evidence supports it:

1. “The inspected view did not show this section.”
2. “The tested user could not perform task T under preconditions P.”
3. “The release-specific documentation excludes capability C.”

These claims are different, not automatic steps on one proof ladder. A missing section can reflect data, navigation, role, configuration, adaptation, or product scope. Test the relevant possibilities without presenting an untested explanation as fact.

Record an unexplained local nonvisibility symptom as `not_observed`. Reserve `unsupported_in_scope` for an explicitly bounded unsupported finding. A decisive test can establish that a candidate fails an acceptance criterion in the tested setup even when its root cause remains unknown; report both facts without widening the claim.

Keep precise counterevidence. A vendor note naming an app in a relationship-related issue blocks a universal “this app has no relationship functionality” claim, even if the note does not prove the particular section the user needs.

## Bounded completeness

Define the checked universe as scenario × capability × alternative × relevant context. Avoid a full combinatorial expansion when dimensions do not affect the decision; explain representative sampling and its limits.

Close both mappings:

- Every in-scope scenario/data family has a classified path to a surface or a recorded gap.
- Every relevant surface has an understood scenario/data mapping or a recorded uncertainty.

Report unresolved mandatory items separately. “12 of 14 scoped combinations resolved” describes progress within the inventory. It does not prove that the inventory contains every important product capability. Report how the inventory was built and what it excludes.

If a new material family appears during review, version the inventory and reopen affected conclusions. Preserve the previous assumptions so the decision is reviewable.

## Proportionate stopping

Prioritize capabilities that can change the decision. Continue low-cost research that resolves known gaps, but do not expand indefinitely into unrelated schema families. When evidence is unavailable, finish the useful report with explicit conditions and a small validation plan. Do not conceal uncertainty or block unrelated completed findings.

Distinguish rejection from an unresolved decision. Reject a candidate with a known mandatory failure unless an explicitly evaluated workaround meets the acceptance criterion. Hold a recommendation for unresolved evidence only when it can change the selected candidate or the claim being made. A proven candidate can be recommended while irrelevant questions about a discarded alternative remain open.
