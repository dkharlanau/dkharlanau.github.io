---
layout: solution-study
breadcrumb_label: Field service to billing
study_sections:
  - id: what-counts-as-a-completed-job
    label: Dispatch scope
  - id: architecture
    label: Systems and ownership
  - id: follow-the-van-and-the-invoice
    label: Visit flow
    exercise: true
  - id: the-part-comes-back-on-monday
    label: Billing correction
  - id: study-title
    label: Practice questions
title: From field service dispatch to billing in SAP S/4HANA
description: Trace two field visits through SAP Field Service Management, Cloud Integration and S/4HANA. Scope
  a pilot for actual work, corrections and billing.
permalink: /labs/solution-architecture-bytes/field-service-billing/
author: Dzmitryi Kharlanau
content_model: architecture
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_modified_at: '2026-12-25'
last_reviewed: '2026-12-16'
review_method: Agent editorial review of linked product scope and illustrative decisions. No customer deployment,
  delivery metrics or tenant tests are claimed.
search_intent: From field service dispatch to billing in SAP S/4HANA architecture, pilot size and delivery risks
career_impact: mapped
career_skills:
  - sales-billing
  - integration-patterns
  - integration-recovery
tags:
  - enterprise-architecture
  - sap-s4hana
  - solution-design
hide_global_cta: true
structured_data:
  type: TechArticle
source_links:
  - title: Integration with SAP Field Service Management
    url: https://help.sap.com/docs/SAP_S4HANA_CLOUD/6ef7f849fed34f95adfc449f29835255/eb4920859bdd4f4ab8581bfe366ab2d3.html
  - title: Billing of Service Transactions
    url: https://help.sap.com/docs/SAP_S4HANA_CLOUD/adbae5bcd5994f159bf2847a11397b61/6dbc27b83bff4dcc9dac0631df46b226.html
  - title: United Utilities, field service planning requirement
    url: https://www.find-tender.service.gov.uk/Notice/078893-2025/PDF#page=1
  - title: SAP S/4HANA Inbound Events Confirmation
    url: https://help.sap.com/docs/SAP_FIELD_SERVICE_MANAGEMENT/fsm_integration/s4-inbound-events-confirmation.html
  - title: Creating a Credit Memo Request with Reference to a Service Invoice
    url: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/c9b5e9de6e674fb99fff88d72c352291/d522f0151e2f461894673460e0feb198.html
related:
  - /labs/solution-architecture-bytes/offline-mobile-operations/
  - /labs/solution-architecture-bytes/returns-and-repair/
# ai-discovery-managed:start
primary_topic: "sap-architecture-decisions"
ai_sidecar: "/ai/pages/labs--solution-architecture-bytes--field-service-billing.json"
entity_mentions:
  - "sap-s4hana"
semantic_links:
  - type: "parent_context"
    title: "Solution Architecture Bytes — enterprise solution studies"
    url: "/labs/solution-architecture-bytes/"
  - type: "related_topic"
    title: "Offline mobile operations around SAP S/4HANA"
    url: "/labs/solution-architecture-bytes/offline-mobile-operations/"
  - type: "related_topic"
    title: "Customer returns and in-house repair in SAP S/4HANA"
    url: "/labs/solution-architecture-bytes/returns-and-repair/"
# ai-discovery-managed:end
---
# From field service dispatch to billing in SAP S/4HANA

{% include labs/solution-byline.html %}

The principle of this study is that completed work and permission to charge for it are two different facts. When we build a field service solution, we need to keep them separate, even if the technician finishes everything in one mobile application. That separation determines what the systems exchange, where we approve corrections, and how we explain a customer invoice several weeks later.
{: .journal-lead}

Think about a technician who visits a factory twice to repair a pump. The first visit lasts forty-five minutes. She identifies a fault and requests a replacement motor. On Friday she returns with the motor, spends seventy-five minutes on site and discovers that the original motor can be repaired. She closes the visit and takes the replacement away unused. On Monday the replacement is back in the store. What should the customer pay for? Two visits, perhaps, but not necessarily the spare motor. It depends on the service agreement, the approved time and the material evidence.

This is a useful kind of problem for studying enterprise architecture because each team can be doing its job correctly while the end-to-end process is wrong. The dispatcher can have an extremely good schedule. The technician's mobile application can show both tasks as finished. The inventory system can later receive the motor back, and the billing system can still charge the customer for it. We should not try to fix that by asking one team to maintain the status of everything. Instead, we need to make the decisions and the evidence behind them visible.

There is a real business requirement behind the exercise. [United Utilities described a need to replace field planning and scheduling for above-ground assets]({{ page.source_links[2].url }}). The two visits, quantities and SAP landscape below are a worked design case, not a claim about that organisation's implementation or results.

## What counts as a completed job?
{: #what-counts-as-a-completed-job}

Start with the words people use in a workshop. Dispatch will say the job is completed when the technician is available for another assignment. The service manager may mean that the repair has been verified and the technician's report approved. Stores needs to know what was issued, what was actually consumed and what has been returned. Finance uses yet another definition: there is an eligible business transaction which can be charged according to an agreed contract. Ask each group what it needs to prove before using the word completed.

These are not successive names for one global status. A technician can be available before the material return is checked. A manager may approve the time and decline a material charge. Finance can issue a bill for some items while another item is disputed, if the contract and system configuration allow that. We have several decisions with different owners, evidence and timing. That is why putting a single completed flag on the order, synchronising it to every system and hoping for consistency is not enough.

For this pilot, S/4HANA owns the released service order, including the customer, authorised work and the commercial basis of the service. SAP Field Service Management, also named Field Service and Asset Management in newer SAP documentation, handles planning, dispatch and field execution. The technician records actual work, including the time and material facts that will be reviewed. Cloud Integration carries data between the service systems. It can transform a field service activity into the representation required by the receiving system, but it should not become the owner of the customer's commercial agreement. In the office, approved service confirmations and material evidence contribute to the billing decision.

SAP describes the [integration with SAP Field Service Management]({{ page.source_links[0].url }}) and the exchange of service and maintenance data through Cloud Integration. The supported process depends on the S/4HANA edition, selected service or maintenance scenario and configuration. In particular, a maintenance confirmation is not automatically a billable service confirmation. Before committing to an implementation, locate the integration package for the actual scenario and examine the supported mappings. I would demonstrate one time confirmation and one material confirmation in the relevant systems before making promises about the full process.

When we discuss the mobile client, include the case where the technician loses internet access. She can finish a task locally and synchronise the report later. The office has not received that report yet. Now suppose the visit completion arrives before the approved effort or material facts. If we treat the status alone as approval to bill, we can release an incomplete charge. The receiving application needs a way to recognise which required evidence it has received and which is missing. SAP documents an [inbound event confirmation mechanism](https://help.sap.com/docs/SAP_FIELD_SERVICE_MANAGEMENT/fsm_integration/s4-inbound-events-confirmation.html) for a supported connector scenario that handles pending actuals before releasing completion notifications. Study that mechanism before inventing a parallel integration. Even when it applies, receiving the completion does not replace checking the contract.

## Which visit lines belong on the bill?
{: #architecture}

Let's look at the shape of the data. I want to be able to identify order S88, visit V1, the effort line from that visit, and a revision of that effort. When the second visitor reports seventy-five minutes, it is a separate line with its own identity. A message identifier identifies the delivery attempt. It is not the identifier of the time a technician spent on a pump. If the mobile application or integration platform sends a replacement message following a restart, the business identity should still be available.

{% include labs/solution-architecture.html %}

We can now distinguish three cases that look very similar in a monitoring tool. We receive the seventy-five minute line twice. We receive a second legitimate line for some additional work. Or the manager corrects the original line to sixty-five minutes. The first is a retry, the second is another business fact, and the third is a revision of an existing fact. A rule that simply rejects every repeated visit reference would lose the additional work. A rule that sums every accepted message would double the original time. A rule that always accepts the newest arrival would allow an old message delayed in a queue to replace the correction.

A reasonable interface contract uses a stable source key with the company or integration scope where necessary, the service order and actual line identifiers, and an authoritative revision or equivalent source change identity. Agree precisely what a revision means. If the source does not provide comparable revision numbers, do not manufacture them out of arrival timestamps. Use a supported change sequence, version token, or read-back of the authoritative record and explicitly handle disagreement. The approved content of a revision must be bound to the approval. If a technician changes an approved line, the new value must not quietly inherit the old approval.

In our example, imagine the office has accepted forty-five minutes on V1 and seventy-five on V2. That gives one hundred and twenty minutes. Now the manager approves a correction to sixty-five for the second visit. The total becomes one hundred and ten. A later delivery of the seventy-five minute revision should add nothing and should not undo the correction. If the same source line and revision reappear with a different quantity, there is a conflict to investigate. This is quite different from an ordinary retry. We should also check that a replay for another business unit cannot alter S88 just because its order number happens to be the same.

On the receiving side I would use the supported application APIs and their business references for the actual posting. If an adapter has to maintain an intake ledger, keep the key, revision, content fingerprint, approval reference and resulting service document reference there. It needs a durable transaction and uniqueness constraint for its own intake, not merely a cache in an integration worker. If a request to S/4HANA times out after the remote system commits a confirmation, an empty HTTP response does not mean the confirmation was never created. Search using the supported reference or reconcile the target records before sending another create request. The intake ledger and the remote service transaction are not one database transaction.

## Follow the van and the invoice
{: #follow-the-van-and-the-invoice}

<figure class="atlas-process-map" aria-labelledby="case-flow">
  <figcaption id="case-flow">Order S88 requires two visits and one customer bill</figcaption>
  <ol class="atlas-process-map__steps">
    <li><strong>Service office</strong><span>Order S88</span><small>Send the released work and site reference to dispatch. Limit the technician’s permissions to assigned work.</small></li>
    <li><strong>Dispatch</strong><span>Visit V1</span><small>A technician diagnoses the fault in 45 minutes and schedules a second visit.</small></li>
    <li><strong>Field service</strong><span>Visit V2</span><small>Record 75 minutes and the part’s actual use. Retain the visit reference on each approved line.</small></li>
    <li><strong>Billing review</strong><span>120 minutes</span><small>Match approved effort to the order. Hold the motor line until stores confirms the return.</small></li>
  </ol>
</figure>

Now we can make the commercial example more concrete. Suppose, purely for the exercise, the customer pays sixty euros per hour for approved service effort and two hundred euros for the replacement motor if installed. The total approved effort before correction is two hours, so the labour is one hundred and twenty euros. The motor is reserved and taken from the store, but it never becomes a part fitted to the customer's equipment. There should be no motor charge under this particular contract. When the correction brings the time down to one hundred and ten minutes, the labour amount becomes one hundred and ten euros. We are assuming a simple minute-based calculation without tax or rounding complications; a real pricing procedure may use another unit, minimum charge, warranty or travel policy.

{% include labs/solution-choice.html %}

An inventory reservation says what we intend to use. An issue to the van says that stock moved. A technician's material report says what they claim to have used. A documented return gives us evidence of a part that came back, ideally linked to the allocation or serialised item where relevant. Those observations do not have the same meaning. An issued part can be consumed later or returned. The return of a different motor would not establish what happened to the one assigned to S88. A stock balance alone cannot establish whether the customer received the replacement. At the billing boundary we need the appropriate consumption or return evidence, linked to the exact service item, with a process for discrepancies.

One design option is to wait until all visits and all material claims have been resolved before releasing the entire order for billing. That is easy to explain and makes a single complete bill a natural goal. But a disputed spare part may then hold up otherwise approved service effort for weeks. Another option is to release eligible items independently and keep an exception for the unresolved ones. That reduces the waiting time, but the customer may receive several billing documents. It also requires a precise definition of which lines have already been billed, a policy for grouping them and a way to reconcile the remaining items. The choice depends on the contract, customer expectations and supported billing configuration, not just on the complexity of the integration flow.

In the standard SAP service billing flow, the [release for billing]({{ page.source_links[1].url }}) creates billing document requests for eligible items, which then enter the billing due list. The service order, confirmation, billing document request and invoice are different objects. Follow their document references in the relevant edition and scenario. Do not use a successful middleware delivery as proof that a billing document exists. A useful pilot takes one correct visit all the way to the bill, then traces it back from the bill to the approved source. Start with a single time-and-material agreement, two visits, one issued spare, and the agreed reference mapping. Specify what must be available at billing, who approves effort and material, how duplicate actuals behave, and how corrections are authorised. Then rehearse the same flow with a timeout, a late report and a declined material claim.

## The part comes back on Monday
{: #the-part-comes-back-on-monday}

The important question is when the correction is discovered. If billing has not been released, the approved correction can change the eligible calculation before the customer is charged. If billing has already taken place, changing the value on the visit is not enough. The invoice is a separate issued document. We must preserve the original evidence and use the applicable authorised billing correction procedure, with references to what has already been billed. SAP documents [credit memo requests referencing a service invoice](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/c9b5e9de6e674fb99fff88d72c352291/d522f0151e2f461894673460e0feb198.html), for example. Check which correction or cancellation process applies to the actual edition, country, transaction and billing status with Finance.

Imagine the original invoice included one hundred and twenty euros for time and two hundred for the motor. Once the corrected effort and the matched return are approved, the eligible service amount in this example is one hundred and ten euros. The difference is two hundred and ten euros. That is the value our reconciliation should explain; it is not permission for an integration worker to post a credit memo for that amount on its own. Finance may need to apply the relevant tax, accounting and document procedures. If the correction is sent twice, we must avoid a second financial adjustment. If it is pending, we need to know that the original document is still outstanding, not falsely display an already corrected balance.

There is a variation worth keeping in mind. Suppose the whole repair costs a fixed five hundred euros upon acceptance. The effort and material reports are still important for cost, margin, inventory and service history. But one hundred and ten minutes does not directly determine a customer charge of one hundred and ten euros. The commercial trigger has changed. We might even require a signed acceptance of a particular milestone. That is why I would inspect actual contract variants before proposing a universal bill-from-visit algorithm. Ask for time-and-material, fixed-price and warranty examples and the associated correction policy. It is much cheaper to discover these differences in a workshop than after deploying an interface.

For acceptance, choose evidence for each boundary separately. Show that V1 and V2 are correctly identified, that a replay leaves the total unchanged, that an approved correction changes the total only once, and that the unused part is not marked chargeable merely because it left the store. Show what happens when evidence is missing. Verify that the billing document request and invoice have the expected references, and demonstrate a correction that retains the issued invoice. Include a deliberately interrupted integration attempt and determine which team can reconcile it without giving that team new billing privileges. The result should be a trace from the work done on the factory floor to the amount explained on the customer's document.

When I remember this architecture, I use three verbs: perform, confirm, charge. The technician performs the work. Operational owners confirm the evidence, including the actual quantities. The commercial process determines what can be charged and releases it through its own controls. A return does not erase a prior issue, a correction does not erase an issued invoice, and a completion signal does not authorise all three decisions. Once those boundaries are clear, choosing the middleware, mobile application and billing integration becomes a much more manageable problem.

## After listening: trace the approved actuals

Use a small in-memory Python model to examine the identity and approval requirements. The approved record is passed explicitly to show that approval must match the actual; in production it comes from an authenticated authority. The calculation assumes one euro per minute and a single identified replacement part. No concurrent database, remote posting, SAP configuration or credit memo API is simulated.

```python
from dataclasses import dataclass, replace
from decimal import Decimal

@dataclass(frozen=True)
class Actual:
    scope: str
    order: str
    visit: str
    line: str
    revision: int
    minutes: int

    def key(self):
        return self.scope, self.order, self.visit, self.line

ledger = {}

def accept(actual, approved_actual):
    if actual != approved_actual:
        return "approval required"
    prior = ledger.get(actual.key())
    if prior:
        if actual.revision < prior.revision:
            return "old"
        if actual.revision == prior.revision:
            return "retry" if actual == prior else "conflict"
    ledger[actual.key()] = actual
    return "accepted"

def minutes_for(scope, order):
    return sum(a.minutes for a in ledger.values()
               if (a.scope, a.order) == (scope, order))

def part_charge(allocated, returned, consumed, approved):
    if not approved or (returned is not None and returned != allocated):
        return None
    if returned == allocated and consumed is False:
        return Decimal("0")
    if returned is None and consumed is True:
        return Decimal("200")
    return None

def eligible(scope, order, part_amount):
    if part_amount is None:
        return None
    return Decimal(minutes_for(scope, order)) + part_amount

v1 = Actual("company-A", "S88", "V1", "effort", 1, 45)
v2 = Actual("company-A", "S88", "V2", "effort", 1, 75)
assert accept(v1, v1) == "accepted"
assert accept(v2, v2) == "accepted"
assert accept(v2, v2) == "retry"
assert minutes_for("company-A", "S88") == 120
v2r2 = replace(v2, revision=2, minutes=65)
assert accept(v2r2, v2) == "approval required"
assert minutes_for("company-A", "S88") == 120
assert accept(v2r2, v2r2) == "accepted"
assert accept(v2, v2) == "old"
assert minutes_for("company-A", "S88") == 110
conflict = replace(v2r2, minutes=90)
assert accept(conflict, conflict) == "conflict"
other = replace(v2r2, scope="company-B")
assert accept(other, other) == "accepted"
assert minutes_for("company-A", "S88") == 110
extra = replace(v2r2, line="extra", minutes=5, revision=1)
assert accept(extra, extra) == "accepted"
assert minutes_for("company-A", "S88") == 115
ledger.pop(extra.key())
assert part_charge("motor-1", None, None, True) is None
assert part_charge("motor-1", "motor-2", False, True) is None
assert part_charge("motor-1", "motor-1", True, True) is None
assert part_charge("motor-1", "motor-1", False, False) is None
assert part_charge("motor-1", None, True, True) == Decimal("200")
returned = part_charge("motor-1", "motor-1", False, True)
assert returned == Decimal("0")
assert eligible("company-A", "S88", None) is None
assert eligible("company-A", "S88", returned) == Decimal("110")
issued_invoice = Decimal("320")
assert issued_invoice - eligible("company-A", "S88", returned) == Decimal("210")
assert issued_invoice == Decimal("320")
print("24 illustrative checks passed")
```

These 24 checks cover revision ordering, duplicate and conflicting deliveries, approval changes, business scope, extra effort, mismatched returns, unresolved or contradictory material evidence and the difference between the issued invoice and eligible amount. The last amount is for reconciliation only. The program cannot issue or modify an invoice.

## Update log

- 25 December 2026: Expanded the spoken study on dispatch, approval, actuals, material return and billing correction. Added a locally executed 24-check evidence model.
