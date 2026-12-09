# Output contract

Use these structures proportionally. A small comparison can use Markdown; a substantial comparison benefits from linked inventories and evidence records.

## Scope record

Record decision; alternatives; user roles; mandatory tasks; exact product/app IDs; edition/release/patch; configuration or UI variant; active/draft/staging context; observation date; inventory version; inclusion rule; exclusions; access limits.

When the environment cannot be inspected, label the work a documentation comparison. Do not label behavior locally verified.

## Inventory

Give every item an ID, family, business meaning, discovery source, inclusion decision, required operation, relevant dimensions, and linked scenario/data/surface IDs. Retain exclusions with reasons. Keep unidentified items visible until resolved.

Use stable IDs such as `SCN-01`, `DATA-01`, and `SURF-01`, or another consistent convention.

## Capability matrix

Use one row per capability × alternative × relevant scope. For a readable report, pivot alternatives into adjacent columns without losing evidence references.

| Field | Meaning |
|---|---|
| Capability ID and scenario | The user task being evaluated |
| Mandatory | Whether the decision depends on this task |
| Alternative and environment | Exact product/app/release/role/variant context |
| Data or behavior | Meaning, technical anchor, significant dimensions |
| Operation | Display, search, create, edit, delete, export, mass action, navigation |
| Service and surface | Verified endpoint and screen/action, or explicit unknown |
| Authorization | Relevant permission and what was checked |
| Capability status | Supported, partial, not observed, unsupported in scope, unknown, not applicable |
| Evidence status | Documented, observed, both, inferred, unknown, conflicting |
| Evidence IDs | Claims supporting this specific row |
| Boundary | Restrictions, workarounds, applicability limits |
| Remaining test | Concrete test or `none` with justification |

Distinguish local symptoms from support findings. Use `not_observed` when an inspected section or operation is not visible and the cause or support boundary remains unresolved. Use `unsupported_in_scope` only for an explicitly bounded unsupported finding, established by applicable documentation or a decisive acceptance test with stated preconditions. Neither label establishes product-wide absence. Preserve competing explanations and separate a failed acceptance criterion from uncertainty about its cause.

## Evidence ledger

For each evidence record, include the exact claim, source URL or sanitized artifact, primary/secondary source classification, evidence type, what was actually read, applicability, date, short paraphrase or permitted quotation, limitations, counterevidence IDs, and affected matrix rows.

A source about one application cannot prove another application's behavior unless it explicitly covers it. A source about a contact relationship cannot prove support for all relationship categories.

## Reconciliation summary

Report separately:

1. Required scenarios without a supported end-to-end path.
2. Data/behavior items without an understood UI/service mapping.
3. UI/service items without an understood business/data mapping.
4. Unknown, conflicting, excluded, and not-applicable items with reasons.

Do not hide mandatory gaps inside an average score. If using counts, show both the unit and denominator, for example: “12 of 14 scoped scenario–app combinations have resolved evidence; 9 are supported, 3 are unsupported, and 2 remain unknown.” This does not measure the entire product.

## Conditional decision

> Alternative A meets the documented requirements for tasks 1–3. Replacement remains undecided because mandatory task 4 has conflicting evidence. Run test T4 in the named release and user role; success would permit replacement, while failure requires retaining the existing route or an extension.

If the evidence already establishes failure, reject the candidate for the defined scope rather than disguising failure as uncertainty:

> Alternative A fails mandatory task 4 in the evaluated scope, so it does not meet the requirement. Alternative B meets all mandatory criteria and can be selected. Consider A only as part of a separately evaluated solution whose workaround closes the gap at an accepted cost.

Apply uncertainty blockers to the claim being made. Unknowns about a discarded candidate need not prevent recommending a fully supported candidate; they can still prevent claiming complete equivalence between both.

For each test, specify preconditions, synthetic test data, action, observable pass/fail result, user role, and the decision affected. Do not call a planned test executed.

## Final audit

- Does every mandatory task have a row for every alternative?
- Did both inventory passes find anything the other missed?
- Are related but distinct concepts still separate?
- Does each source support the exact claim and applicable release?
- Are capability and evidence statuses distinct?
- Is any absence claim broader than its evidence?
- Is the strongest counterevidence visible?
- Are unresolved mandatory items reflected in the main conclusion?
- Are completeness claims bounded to a named inventory and scope?
