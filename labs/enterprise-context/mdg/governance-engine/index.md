---
layout: default
title: "Change requests and approval workflows in SAP MDG"
description: "Change Request, workflow, BRFplus, validation, derivation, authority and activation as one controlled MDG process."
permalink: /labs/enterprise-context/mdg/governance-engine/
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_modified_at: 2026-12-27
last_reviewed: 2026-09-03
publication_wave: "sap-mdg-review-2026-09"
review_method: "SAP S/4HANA 2025 FPS01 MDG workflow, change-request, validation and derivation primary sources + page-level factual review"
search_intent: "SAP MDG change request rule based workflow BRFplus validation derivation activation governance"
structured_data:
  type: TechArticle
primary_topic: "sap-mdg"
hide_global_cta: true
career_impact: mapped
career_skills:
  - logistics-mdg
  - logistics-master-data
  - lead-decision
tags: [sap, mdg, change-request, workflow, brfplus, validation, derivation]
source_links:
  - title: "Rule-Based Workflow — SAP S/4HANA 2025 FPS01"
    url: "https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/6d52de87aa0d4fb6a90924720a5b0549/1da96a56e1e8e65ae10000000a44147b.html"
  - title: "Validation and Derivation — SAP S/4HANA 2025 FPS01"
    url: "https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/6d52de87aa0d4fb6a90924720a5b0549/8395e68123e24177982795ca05e127e9.html"
  - title: "Configuration of the Change Request Process — SAP S/4HANA 2025 FPS01"
    url: "https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/6d52de87aa0d4fb6a90924720a5b0549/12dcbc53d7865129e10000000a44176d.html"
  - title: "Configuring the Rule-Based Workflow — SAP S/4HANA"
    url: "https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/6d52de87aa0d4fb6a90924720a5b0549/0818a663212645fab907ff49d4ec0b0b.html"
  - title: "Set Up the Rule-Based Workflow for Supplier — SAP S/4HANA"
    url: "https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/6d52de87aa0d4fb6a90924720a5b0549/df79cc5284084a4ee10000000a423f68.html"
# ai-discovery-managed:start
primary_topic: "sap-mdg"
ai_sidecar: "/ai/pages/labs--enterprise-context--mdg--governance-engine.json"
semantic_links:
  - type: "deep_dive"
    title: "SAP MDG Change Request Type Matrix — Enterprise Context Lab"
    url: "/labs/enterprise-context/mdg/governance-engine/change-request-matrix/"
  - type: "parent_context"
    title: "SAP Master Data Governance — Enterprise Context Lab"
    url: "/labs/enterprise-context/mdg/"
  - type: "same_domain"
    title: "Data governance in SAP"
    url: "/labs/enterprise-context/data-governance/"
  - type: "same_domain"
    title: "SAP MDG Lead Assessment Drills — Enterprise Context Lab"
    url: "/labs/enterprise-context/mdg/assessment/"
  - type: "same_domain"
    title: "Consolidation and the golden record in SAP MDG"
    url: "/labs/enterprise-context/mdg/consolidation/"
  - type: "same_domain"
    title: "SAP MDG Matching & Survivorship — Enterprise Context Lab"
    url: "/labs/enterprise-context/mdg/consolidation/survivorship/"
# ai-discovery-managed:end
---
# Change requests and approval workflows in SAP MDG

## Listen: a change request is an agreement about a change
{: #listen-change-request-contract}

A governed master data change has to pass three different checks: the new data must be valid, the right people must authorise the change, and the system must prove that the approved state became active. They are three different decisions. A perfectly valid value can still be an unauthorised change. An authorised change can fail to become active. Once we understand those differences, it is much easier to design and support SAP Master Data Governance.

Consider a company which sells spare parts across several countries. It already has a customer with orders and invoices in one sales organisation. A new business unit now wants to sell to that customer. The request is to extend the existing customer to the new sales area. In the same request, someone would also like to change the existing customer's payment terms in a company code. Both requests sound reasonable. But the first one is about enabling a new sales relationship, while the second changes a financial condition for an existing relationship. Should the same person approve both?

Start with the decisions the company wants to protect, before discussing the software. The sales data owner may know what distribution channel and shipping conditions the customer needs. The accounting owner may be responsible for payment terms in a particular company code. The central data steward may determine whether we are extending the intended business partner or creating a duplicate. The fact that someone understands one of those topics does not give them authority over the others.

### First, understand what a change request contains

In an SAP MDG central governance process, a change request is the object through which proposed master data changes are processed. During the process, proposed data is held in a staging area rather than immediately becoming the active master data. Once the appropriate process succeeds, activation writes the approved state to the relevant active data area. The exact storage and activation implementation depend on the domain and data model. Use the supported MDG access and activation mechanisms rather than assuming that every domain uses the same database tables.

This is a practical distinction. Suppose a sales order is created while our request is being reviewed. The sales application should not behave as if a proposed new sales area already exists. The business expectation is for it to use the applicable active state. Therefore, when a colleague reports that a requested value is missing from the system, start by establishing whether the request has been submitted, approved and activated. If the data has been activated in the governing system but not received by a downstream ERP, that is another boundary. Distribution is a separate process, which we explore in the [DRF study](/labs/enterprise-context/integrations/drf/).

A change request type is more than a description in a dropdown. It determines the context in which we process a change, including the relevant data model, scope and configured process. Separate types for creation, organisational extension and high-risk changes make sense if they require different decisions or processing. That does not mean creating one type for every field or country. Too many types make routing, testing, training and maintenance difficult. One overly broad type may be worse if it can introduce changes that none of its reviewers can legitimately approve.

### Validation, derivation, workflow and authority

Let's separate four things that people often mix together in a requirements meeting. Validation asks whether data satisfies a rule. Derivation proposes or calculates a value from defined inputs. Workflow determines where the request goes and what step happens next. Authorisation establishes whether a particular user is allowed to perform the action. These responsibilities interact, but we should not implement one by pretending it is another.

For a sales area extension, suppose the business has defined that a shipping condition must be present. A validation rule can check its presence and supported values. If the company has approved a reliable mapping from a particular sales area and customer group to a default shipping condition, a derivation can provide that default. It is still possible that the mapping is missing or that the proposed input is not eligible. An unknown result must not be replaced with a convenient default merely because a required field is empty.

Now the request also changes existing payment terms. That part of the proposed change belongs with the appropriate accounting decision owner. A workflow decision can determine the responsible group using the relevant organisational scope and change type. It should not itself calculate the new payment terms. It is also not enough to hide the payment terms field in a sales user's screen. That may improve usability, but the relevant backend scope and action permissions must also prevent unauthorised changes through other supported entry points.

There is an important question here about organisational grain. Payment terms in the sales area and payment terms in the company code are different business data contexts. A rule based only on a customer number may not distinguish them. A validation or agent selection should include the precise entity and organisational key needed for that particular decision. For example, the fact that a person can approve accounting changes for one company code does not make them an approver for another. Agree with the business owner which data context matters rather than guessing from a field label.

The content of a change matters just as much as its organisational scope. Take the customer in our example. Its active company code record contains payment terms of thirty days. The sales team submits an extension without mentioning those terms. The existing field should remain untouched. Now consider a different request, in which somebody deliberately clears the terms. That is a financial change, even though the proposed value is empty.

A form or integration can make both requests look the same if it represents them as an empty field. That is dangerous. If our workflow only sends a request to accounting when the proposed value is non-empty, the request to clear the terms could bypass accounting completely.

I would write this requirement as three separate intentions: keep the existing value, set a new value, or clear the value. These are our design concepts, not names of standard MDG action codes. In the clear case, first establish whether an empty value is allowed for that company code and process. If not, block activation through the applicable validation. If it is allowed, the change still requires the financial authority under our proposed policy.

How can a developer recognise the difference? Inspect the change request's applicable data scope, the active record, the proposed state and the supported way the entry channel represents changed fields. Verify what an omitted field and an explicit initial value actually mean in that channel. Do not assume that a full staging snapshot is itself a list of requested changes. When the intent cannot be determined, ask for clarification rather than deriving a new value or interpreting silence as permission. The [delta-aware merge pattern](/atlas/sap/development-patterns/delta-aware-merge/) explains the same distinction at an integration boundary. Here it determines which business owner must decide.

In the rule-based workflow documented for SAP MDG, SAP Business Workflow runs the process. BRFplus decision tables can determine the new status, next step and expected agents. BRFplus is the Business Rule Framework plus. It lets us express rules in a form such as a decision table, with conditions and results, rather than bury every routing choice inside workflow code. A rule might take the request type, previous step and action, and return the next process step and agent group. That group might be resolved using the configured agent selection mechanism. The workflow still creates and processes the work items. BRFplus is not the work item itself. In our case, the routing logic should use the established financial change scope, not the presence of a non-empty value. The input may need to be determined through a supported context or agent-selection extension; it is not necessarily a standard decision-table column.

The [configuration guide for rule-based workflow](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/6d52de87aa0d4fb6a90924720a5b0549/0818a663212645fab907ff49d4ec0b0b.html) describes setting up the request type, workflow steps and decision-table entries. The details and available rule capabilities depend on the specific domain, mode and release. For data checks and derivations, start with the domain-specific supported facilities in the existing SAP references on this page. For example, SAP documents [data quality validation rules during change request processing](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/6d52de87aa0d4fb6a90924720a5b0549/6abc0fa0d6ef46f5b10f5c923e1f650e.html) for classic mode. You enable them for the relevant request steps in Customizing, then define a rule for the data domain. Do not choose BRFplus for every problem merely because it is already used by the workflow.

### What happens when approval arrives?

The sales owner approves our request, but accounting has not yet reviewed the proposed change. A single green approval status cannot establish that both decisions are complete. Keep evidence of the change each person actually approved. Depending on the configured process, we can arrange decisions sequentially or in parallel. A parallel process needs a defined rule for combining the outcomes. If the sales decision is approved and the accounting decision is rejected, do not infer that the whole request can proceed just because one workflow branch succeeded.

There is also a difference between reviewing a change and approving everything that may later appear in the request. Suppose the accounting owner sees a proposed payment term of thirty days and approves it. After that, the requester changes the value to sixty days. Can the old approval still be used? In this design it cannot; the change needs to follow the agreed review process again. Confirm how the chosen MDG workflow and editing restrictions enforce this, especially during revision steps. If a process deliberately permits a late edit, identify which changes require another approval and how that is enforced.

We also need to consider changes outside this particular request. Someone may alter active master data while the request is being reviewed. If our request was prepared against an earlier state, even a perfectly approved proposal may no longer be safe to activate unchanged. Verify the standard locks, consistency and snapshot behaviour for the domain. SAP's [supplier workflow configuration documentation](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/6d52de87aa0d4fb6a90924720a5b0549/df79cc5284084a4ee10000000a423f68.html) distinguishes an activation option that bypasses snapshot differences. I would not select it simply to make a failing activation green. A difference can be a legitimate warning that the active object is no longer in the state originally reviewed.

The business needs a policy for changed active data. In a simple case, return the request for review against the current record. In a more advanced case, evaluate whether the changed data actually overlaps with the approved intent and whether the supported process permits a safe merge. That may save time on independent updates but is harder to verify. For the first implementation, I prefer an explicit stop and review over an optimistic overwrite that could erase somebody else's authorised change.

### How to build and assess the process

Start the design with a small business process drawing, not a large inventory of SAP configuration screens. Draw the request scope, staging, validation and derivation, workflow and decision, final checks, activation and downstream distribution. For every arrow, explain what its successful completion means and what should happen if it fails. Then identify the systems, roles and supported technology responsible for each boundary.

In the relevant MDG environment, define the request types and the required workflow steps in Customizing, select a supported workflow template, and configure the rule-based workflow if it fits the domain. Design the business decision table before populating the corresponding BRFplus objects. For our example, record the sales extension and accounting changes as two defined approval scopes. Determine whether we should use a single request with multiple scoped approvals or separate requests. A combined route can avoid repeated preparation and provide one coordinated release, but a dispute in accounting may delay the sales extension. Separate requests can move independently, but we must consider sequencing and whether the new sales area relies on related financial data. This is a choice about the business lifecycle, not a rule that one workflow is always better.

Write a short statement for every data rule that its owner can understand. Include the entity, organisation, inputs, possible outcomes, severity and a few examples. Take the shipping condition rule. Which sales area needs it? Which group determines its value? What if the source input is missing? Does the rule produce a warning for a steward to investigate, or a blocking error? Who can maintain the mapping, and how is a change to the mapping reviewed? The answer determines which supported implementation and execution point to use. If data can enter through a different supported channel, check that the control still applies.

Then test approval routing separately from data validation. For example, when the sales area is extended and there is no financial change, only the sales authority is required under our proposed policy. If accounting terms are changed or legitimately cleared too, both required reviews apply. A reviewer assigned to the wrong company code cannot satisfy the accounting decision. An absent agent, unexpected action or contradictory workflow result must be visible as an exception rather than silently allowing activation. Include an unassigned agent case in addition to ordinary approved and rejected requests.

### A failed activation is not a rejected request

Finally, consider the case where both appropriate reviewers approve the request, but activation fails. It might be a final validation error, concurrent change or another technical failure. The treatment depends on the actual configured error path and what is found in the logs. The distinction we must keep is what the business decided and what the application achieved. If a technical error is represented in the user interface by a rejected terminal status in a particular scenario, preserve the actual failure reason as well; the business reviewers did not necessarily reject the proposal.

Here is how to explain the diagnostic sequence in an interview. First identify the change request and its type. Check the proposed entity and organisational scope. Inspect the validation messages, the current workflow step, the decision history and assigned work item. If a decision is missing, find out why the correct agent was not determined or why the work is still pending. If it was approved but activation failed, check the activation evidence and the active data. Do not force activation or mark it successful to close the ticket. Reconcile the actual active record first, correct the underlying cause through the approved process and recheck any affected authority. A later distribution failure requires its own diagnosis, not another approval by default.

Measure this process using separate indicators: time awaiting a business decision, validation failures, requests returned for revision and activation failures. Measure them by request type and scope. An average end-to-end duration alone cannot tell whether the problem is bad source data, a missing approver or technical recovery. The operations team needs that distinction if it is going to improve the solution.

The short memory aid is valid, authorised, active. Ask three questions for every governed change: Is the proposed state valid under the data rules? Has the appropriate person authorised this particular change? Can we prove the approved state became active? If we can answer them separately, we have a much clearer discussion with a developer, data steward, auditor or interviewer.

## After listening: trace the governance workflow

Three mechanisms are often mixed together:

- **Validation**: is this data state allowed?
- **Derivation**: what value can be calculated from trusted inputs?
- **Workflow**: who can decide, and where does the change go next?

Keeping these contracts separate makes MDG easier to test and support.

```text
Business intent
→ Change Request Type
→ Data Scope
→ Validate / Derive
→ Workflow Step
→ Agent / Authority
→ Decision
→ Final Check
→ Activation
→ Evidence
```

SAP S/4HANA 2025 FPS01 documents the MDG rule-based workflow as a BRFplus-driven process that determines change-request status, next step and expected agents from runtime inputs. The change request type controls which data can be processed, while validation and derivation have domain-specific implementation options. [Rule-Based Workflow](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/6d52de87aa0d4fb6a90924720a5b0549/1da96a56e1e8e65ae10000000a44147b.html), [Change Request Process](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/6d52de87aa0d4fb6a90924720a5b0549/12dcbc53d7865129e10000000a44176d.html), and [Validation and Derivation](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/6d52de87aa0d4fb6a90924720a5b0549/8395e68123e24177982795ca05e127e9.html).

## How I design change-request types

I split CR types when the **business purpose, scope, risk, authority or lifecycle** is materially different. Creating a Material, extending it to one plant and changing a regulated attribute are not automatically the same governance process.

A good CR type has a clear answer for:

- which data can be changed;
- which checks run before approval;
- which decisions need human authority;
- who can approve them;
- what rejection means;
- what final completeness means;
- what happens after activation failure.

The exact predefined CR types, workflow steps and rule technology available depend on the MDG domain and release. Do not copy a domain-specific workflow template as a universal MDG standard.

## Rule catalog

Every important validation or derivation should record business statement, grain, inputs, output/message, execution point, owner, severity and positive/negative tests. A BRFplus object without a business owner is only technical debt with a nicer UI.

SAP's current documentation also recommends the dedicated validation-rule and derivation-scenario capabilities where available for the domain instead of assuming direct BRFplus is always the preferred implementation. This is a useful clean-design boundary: choose the supported rule mechanism for the domain, then keep the business rule itself explicit and testable.

## Workflow smell checklist

- One universal workflow for every domain change.
- Five approvals where only one person has a real decision right.
- Approver used as a manual data-quality engine.
- Derivation duplicated in UI, backend and integration mapping.
- Activation error routed as if the approver rejected the request.
- A warning used for a state that should never become active.

## Assessment example

If asked about a new rule, I explain **where the rule belongs, who owns it, what evidence proves it, and how the workflow reacts to failure**. That shows architecture rather than configuration memory.

A Lead-level answer should also separate a business rejection from a technical activation failure. SAP's current change-request process documentation includes dedicated activation and rollback/error steps; the operating model should preserve that distinction rather than sending every failure back to an approver.

## Design deep dives

- [Change Request Type Matrix](/labs/enterprise-context/mdg/governance-engine/change-request-matrix/) — select CR patterns by purpose, entity scope, risk, authority, volume and recovery path.
- [BRFplus Rule Catalog](/labs/enterprise-context/mdg/governance-engine/brfplus-rules/) — keep workflow routing, validation, derivation, authorization and duplicate rules explicit and testable.
- [Material entity map](/labs/enterprise-context/mdg/domains/material/entity-map/) and [Business Partner entity map](/labs/enterprise-context/mdg/domains/business-partner/entity-map/) — connect process scope back to real technical entities and business grains.
- [MDG Lead Assessment Drills](/labs/enterprise-context/mdg/assessment/) — apply these contracts under rollout and incident pressure.

### Rehearse a scoped change before configuration

This Python model tests a design policy, not MDG internals. It models the scope and intent of a sales-area extension, and explicit approval evidence for the exact proposed request. The payment action states whether the field should be kept, set or cleared; the example deliberately separates a missing value from a request to remove it. The optional clear policy is a teaching assumption, not a claim about whether a particular SAP company code accepts blank payment terms. The decision records and active-write result are trusted inputs here; a real implementation obtains these from authenticated workflow and active-area evidence, with the applicable supported consistency controls. The default mapping is illustrative and not a recommended universal shipping condition.

```python
from dataclasses import dataclass, replace

@dataclass(frozen=True)
class Request:
    partner: str
    sales_area: str
    company_code: str
    shipping_condition: str | None
    payment_terms: str | None
    active_version: int
    payment_action: str = "keep"

@dataclass(frozen=True)
class Decision:
    role: str
    scope: str
    reviewed: Request
    outcome: str

defaults = {("sales-2", "repair"): "standard"}

def derive(sales_area, group):
    return defaults.get((sales_area, group))

def required(request):
    roles = {("sales", request.sales_area)}
    if request.payment_action != "keep":
        roles.add(("accounting", request.company_code))
    return roles

def activation_readiness(request, decisions, current_version, active_write_ok, allow_clear=False):
    if request.shipping_condition not in {"standard", "express"}:
        return "validation error"
    action, value = request.payment_action, request.payment_terms
    if action == "keep":
        valid_terms = value is None
    elif action == "set":
        valid_terms = value in {"30 days", "60 days"}
    elif action == "clear":
        valid_terms = value is None and allow_clear
    else:
        valid_terms = False
    if not valid_terms:
        return "validation error"
    if current_version != request.active_version:
        return "active state changed"
    relevant = [d for d in decisions if d.reviewed == request
                and (d.role, d.scope) in required(request)]
    if any(d.outcome == "reject" for d in relevant):
        return "business rejected"
    approved = {(d.role, d.scope) for d in relevant if d.outcome == "approve"}
    if not required(request) <= approved:
        return "decision pending"
    if not active_write_ok:
        return "activation failed"
    return "active write observed"

r = Request("customer-7", "sales-2", "company-A", derive("sales-2", "repair"),
            None, 4)
s = Decision("sales", "sales-2", r, "approve")
assert derive("sales-2", "repair") == "standard"
assert derive("sales-2", "unknown") is None
assert activation_readiness(r, [], 4, True) == "decision pending"
assert activation_readiness(r, [s], 4, True) == "active write observed"
assert activation_readiness(r, [replace(s, scope="sales-3")], 4, True) == "decision pending"
assert activation_readiness(r, [s], 5, True) == "active state changed"
assert activation_readiness(r, [s], 4, False) == "activation failed"
assert activation_readiness(r, [replace(s, outcome="reject")], 4, True) == "business rejected"
assert activation_readiness(replace(r, shipping_condition=None), [s], 4, True) == "validation error"
combined = replace(r, payment_terms="30 days", payment_action="set")
sales = replace(s, reviewed=combined)
accounting = Decision("accounting", "company-A", combined, "approve")
assert activation_readiness(combined, [sales], 4, True) == "decision pending"
assert activation_readiness(combined, [sales, accounting], 4, True) == "active write observed"
assert activation_readiness(combined, [sales, replace(accounting, scope="company-B")], 4, True) == "decision pending"
assert activation_readiness(combined, [sales, replace(accounting, outcome="reject")], 4, True) == "business rejected"
assert activation_readiness(combined, [sales, accounting, replace(accounting, outcome="reject")], 4, True) == "business rejected"
edited = replace(combined, payment_terms="60 days")
assert activation_readiness(edited, [sales, accounting], 4, True) == "decision pending"
assert activation_readiness(edited, [replace(sales, reviewed=edited), accounting], 4, True) == "decision pending"
assert activation_readiness(edited, [replace(sales, reviewed=edited), replace(accounting, reviewed=edited)], 4, True) == "active write observed"
# An empty value may express a requested removal, not a missing input.
clearing = replace(r, payment_action="clear")
clear_sales = replace(s, reviewed=clearing)
clear_accounting = Decision("accounting", "company-A", clearing, "approve")
assert activation_readiness(clearing, [clear_sales], 4, True, True) == "decision pending"
assert activation_readiness(clearing, [clear_sales, clear_accounting], 4, True, True) == "active write observed"
assert activation_readiness(clearing, [clear_sales, clear_accounting], 4, True) == "validation error"
assert activation_readiness(clearing, [s, clear_accounting], 4, True, True) == "decision pending"
assert activation_readiness(clearing, [clear_sales, accounting], 4, True, True) == "decision pending"
assert activation_readiness(clearing, [clear_sales, replace(clear_accounting, scope="company-B")], 4, True, True) == "decision pending"
assert activation_readiness(clearing, [clear_sales, replace(clear_accounting, outcome="reject")], 4, True, True) == "business rejected"
assert activation_readiness(clearing, [clear_sales, clear_accounting], 5, True, True) == "active state changed"
assert activation_readiness(clearing, [clear_sales, clear_accounting], 4, False, True) == "activation failed"
assert activation_readiness(replace(r, payment_terms="30 days"), [], 4, True) == "validation error"
assert activation_readiness(replace(r, payment_action="set"), [], 4, True) == "validation error"
assert activation_readiness(replace(clearing, payment_terms="30 days"), [], 4, True, True) == "validation error"
assert activation_readiness(replace(r, payment_action="unknown"), [], 4, True) == "validation error"
print("30 illustrative governance checks passed")
```

Thirty checks cover the original missing defaults, validity, rejection, scope, late edits, active-state changes and technical activation failure scenarios, plus explicit keep, set and clear intent. A permitted clear still requires the right accounting decision; an impermissible or inconsistent request cannot pass validation. The exercise distinguishes approval from observed activation; no actual SAP system, concurrent update or authorisation service is being exercised. Try an accounting approval bound to the earlier payment terms, then compare with a fresh approval of the edited request. The earlier approval must not satisfy the new review. Explain to a colleague why an intentionally empty field may need more approval than a field left out of an extension.

## Update log

- 27 December 2026: Clarified how an omitted field differs from an explicitly cleared field, and why this changes approval scope. Extended the local governance policy exercise from 17 to 30 checks; reviewed SAP's public rule-based workflow and validation documentation. No SAP system tested.

- 25 December 2026: Added an interview-oriented spoken explanation of change-request purpose, staged versus active data, validation, derivation, approval scope, version changes and activation failure. Added 17 locally executed governance checks; retained existing design references and checklist.
