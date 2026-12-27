---
layout: solution-study
breadcrumb_label: Returns and repair depot
study_sections:
  - id: which-pump-belongs-to-whom
    label: Depot intake
  - id: architecture
    label: Systems and ownership
  - id: two-paths-through-the-depot
    label: Document flow
    exercise: true
  - id: when-the-labels-move
    label: Recovery test
  - id: study-title
    label: Practice questions
title: Customer returns and in-house repair in SAP S/4HANA
description: Follow two serialised products through inspection, credit and paid repair. Compare depot options and
  scope an SAP returns and service pilot.
permalink: /labs/solution-architecture-bytes/returns-and-repair/
author: Dzmitryi Kharlanau
content_model: architecture
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_modified_at: 2026-12-27
last_reviewed: '2026-12-16'
review_method: Agent editorial review of linked product scope and illustrative decisions. No customer deployment,
  delivery metrics or tenant tests are claimed.
search_intent: Customer returns and in-house repair in SAP S/4HANA architecture, pilot size and delivery risks
career_impact: mapped
career_skills:
  - sales-o2c
  - logistics-production-quality
  - lead-decision
tags:
  - enterprise-architecture
  - sap-s4hana
  - solution-design
hide_global_cta: true
structured_data:
  type: TechArticle
source_links:
  - title: Customer Returns Processing
    url: https://help.sap.com/docs/SAP_S4HANA_CLOUD/a376cd9ea00d476b96f18dea1247e6a5/ef17554b70b946e588cf4fb378fa4622.html
  - title: Repair Quotation
    url: https://help.sap.com/docs/SAP_S4HANA_CLOUD/adbae5bcd5994f159bf2847a11397b61/b0927d12a0c44b25a35aefbec44485e2.html
  - title: Creating Returns Orders with Reference
    url: https://help.sap.com/docs/SAP_S4HANA_CLOUD/a376cd9ea00d476b96f18dea1247e6a5/cf078fc14bc44240b137269aba1f1787.html
  - title: Customer Compensation
    url: https://help.sap.com/docs/SAP_S4HANA_CLOUD/a376cd9ea00d476b96f18dea1247e6a5/436368e8646443988837608bb121e92d.html
  - title: Prepare and Release for Billing
    url: https://help.sap.com/docs/s4hana-cloud-best-practices/in-house-repair-3xk-br/prepare-and-release-for-billing
related:
  - /labs/solution-architecture-bytes/field-service-billing/
  - /labs/solution-architecture-bytes/enterprise-document-management/
# ai-discovery-managed:start
primary_topic: "sap-architecture-decisions"
ai_sidecar: "/ai/pages/labs--solution-architecture-bytes--returns-and-repair.json"
entity_mentions:
  - "sap-s4hana"
semantic_links:
  - type: "parent_context"
    title: "Solution Architecture Bytes — enterprise solution studies"
    url: "/labs/solution-architecture-bytes/"
  - type: "related_topic"
    title: "From field service dispatch to billing in SAP S/4HANA"
    url: "/labs/solution-architecture-bytes/field-service-billing/"
  - type: "related_topic"
    title: "Document management for 65,000 users: architecture and sizing"
    url: "/labs/solution-architecture-bytes/enterprise-document-management/"
# ai-discovery-managed:end
---
# Customer returns and in-house repair in SAP S/4HANA

{% include labs/solution-byline.html %}

The principle for a repair depot is simple: the unit that moves through the warehouse must remain connected to the individual decision about that unit. Receiving a product, deciding who owns it, approving compensation and agreeing to repair it are different events. We cannot allow the convenience of receiving several products together to become the basis of a financial decision.
{: .journal-lead}

Imagine a customer sending two identical industrial pumps in the same crate. One pump was delivered recently, remains unopened, and is being returned under the agreed commercial terms. The second has been in service for several years. It no longer works, and the customer wants to know the cost of repairing it. Give the pumps the serial references P21 and P22. The crate is C14. The delivery driver sees one shipment. The warehouse sees two individual objects. The businesses involved may ultimately pay money in opposite directions: the manufacturer may compensate the customer for P21, while the customer may pay the manufacturer for repairing P22.

A scan that says the crate arrived does not tell us which decision belongs to each pump. If the warehouse creates one returns record and the service team creates one repair record without identifying the individual units, the documents may seem complete. But a replacement label, another operator or a customer who changes their mind could expose a serious problem. Which pump has been inspected? Which unit can we release? Which document justifies the money that has been billed? Our design should make those questions easy to answer.

## Which pump belongs to whom?
{: #which-pump-belongs-to-whom}

I would start the process at the receiving desk. The customer may provide a return authorisation number or a repair request before the shipment arrives. That reference represents their intention. It is useful, but it does not prove which products are physically inside the crate. The depot needs to record the actual arrival, including discrepancies between the expected and received units. Each unit needs its own intake identity, separate from the shipment identity. If we receive P21 again several months later for an entirely different purpose, it should have a different intake identity even though it is the same physical pump.

There is another subtlety here. A serial number identifies a physical instance in an agreed identification scheme. It is not automatically unique across every manufacturer, product family or business unit. Use the product reference and serial together where that is the supported identity, and establish what customer, commercial reference and depot location belong to this intake. If the plate is unreadable, give the unknown object a temporary custody reference, record the problem and put it in a controlled inspection area. A temporary label means we can account for the object, not that we know its original identity. Do not invent the serial from a similar pump in the same crate.

Think about what a clerk actually does. The clerk identifies the shipment, looks at both objects, verifies their labels and records two receipts at the appropriate business granularity. For a serialised product in SAP, check the product master, serial number profile and supported serial assignment in the relevant plant and process. For an object that is not serialised, a quantity and inspection split may be sufficient for some returns. If two otherwise identical units have different conditions or ownership, however, we still need a way to distinguish them in the depot. What matters is that the inspection and the resulting decision refer to exactly the goods observed.

It is also worth defining custody and ownership separately. Our depot may physically hold a customer's machine while the customer retains ownership. A return that will become company stock is a different situation. The receiving area cannot decide by itself that every delivered item is immediately available for sale. The logistics and finance process must determine the appropriate stock and valuation treatment. Agree with the process owners what is allowed before inspection, what evidence transfers ownership where applicable, and when a commercial compensation decision can be made.

SAP S/4HANA Cloud Public Edition documents [customer returns processing]({{ page.source_links[0].url }}), including the receiving, inspection, follow-up and refund responsibilities. SAP also describes [creating returns orders with reference](https://help.sap.com/docs/SAP_S4HANA_CLOUD/a376cd9ea00d476b96f18dea1247e6a5/cf078fc14bc44240b137269aba1f1787.html), where the relevant item data and refund control support the subsequent process. The selected returns type, stock settings, country requirements and customer agreement determine the actual behaviour. I would not promise that every arrival can automatically post to a particular stock type or that the configuration allows compensation at every point in the process.

## Where a shared intake splits in two
{: #architecture}

Now we can describe the system responsibilities. The shared depot intake keeps the physical evidence, including the shipment, individual intake references, observed serials and custody location. The sales process owns the return request and the commercially eligible compensation. The service process owns the repair object, diagnosis, quotation and repair work. The logistics process owns the recorded stock movements and physical release. Finance owns the authorised financial documents and relevant reconciliation. We may use standard SAP applications for several of these responsibilities in the same system. Keeping responsibilities distinct does not require building five microservices.

{% include labs/solution-architecture.html %}

P21 follows the returns path. In this example, the original sale can be identified and the inspector finds the pump to be unopened and acceptable under the agreed return policy. That provides the evidence for the next logistics decision and the refund review. It does not mean that an inspector is authorised to release a credit memo. SAP's [Customer Compensation documentation](https://help.sap.com/docs/SAP_S4HANA_CLOUD/a376cd9ea00d476b96f18dea1247e6a5/436368e8646443988837608bb121e92d.html) distinguishes compensation from the logistical treatment, including supported inspection-based and valuation scenarios. In the pilot, follow the returns order, receipt, inspection, subsequent logistical step and refund document in the actual configured process. Some decisions can occur earlier than inspection in other scenarios; here we deliberately require inspection before refund release.

P22 follows the in-house repair path. A service specialist identifies the equipment or repair object and records the diagnosis. Suppose an inspection reveals a worn seal, and the customer receives an offer for a repair costing one hundred and eighty euros. The quote defines the work, price basis, scope and other conditions. A customer who asks for a quote has not necessarily agreed to the repair. For this example, the requested diagnosis is separately authorised, but replacing the seal requires acceptance of the offer. SAP describes [repair quotations]({{ page.source_links[1].url }}) and the follow-up repair order processing after acceptance. Verify the exact scenario and existing diagnosis order in the target release; the quotation's acceptance can create or update the relevant repair order rather than always creating a new one.

I would define how the acceptance is captured. Suppose we issue version one for one hundred and eighty euros. Later we discover a different defect and issue version two for three hundred euros. If a customer sends an email saying they accept, we need to establish which offer they accepted. The repair scope and commercial authorisation need to refer to the same terms. A generic accepted flag on the customer or the repair object is insufficient. The application should prevent work on the revised scope from being authorised by an earlier acceptance, except where clearly permitted by the agreement and the documented process. Keep original and revised offers and their decision evidence.

Our common model should therefore preserve the links among the observed unit, intake occurrence, inspection, returns item or repair object, relevant commercial reference, authorisations and subsequent documents. A crate number is still useful for tracking the shipment and arranging logistics. It is not an entitlement to compensation or permission to repair. Similarly a service order number should not be used as proof the unit is already available for collection. The warehouse needs the actual release instruction and identification evidence.

## Two paths through the depot
{: #two-paths-through-the-depot}

<figure class="atlas-process-map" aria-labelledby="case-flow">
  <figcaption id="case-flow">One crate, two financial outcomes</figcaption>
  <ol class="atlas-process-map__steps">
    <li><strong>Intake</strong><span>Crate C14</span><small>The clerk records serials P21 and P22 against the customer and original references.</small></li>
    <li><strong>Inspection</strong><span>Two decisions</span><small>The inspector approves P21 for return and sends P22 to diagnosis. Both remain traceable to C14.</small></li>
    <li><strong>Sales and service</strong><span>Credit and quote</span><small>The refund clerk releases the eligible credit. Service records a quote for P22 and waits for consent.</small></li>
    <li><strong>Depot release</strong><span>Separate evidence</span><small>The depot sees the stock decision for P21 and the repair or collection instruction for P22.</small></li>
  </ol>
</figure>

{% include labs/solution-choice.html %}

There are two practical designs worth comparing. The first uses separate standard SAP processes with a small, controlled common intake worklist. The operator assigns each object to its correct process and records the corresponding document reference. This is relatively easy to introduce when there are modest volumes and a well-defined receiving desk. The downside is the manual effort and risk of transcription or misassignment. I would use scans and a read-back check where supported, rather than ask the operator to type several identifiers from memory.

The second option introduces an intake application that manages the custody records and calls supported interfaces to create or update the appropriate SAP business process. It could handle larger shipment volumes and provide a consistent operator experience across returns and repairs. But we have now added an integration boundary that needs its own identity mapping, permission controls and recovery. It must know whether a remote operation completed, not merely whether a request was sent. Before selecting this approach, verify released APIs and the target edition's capabilities. I would start with the controlled shared worklist, measure the number and effort of manual handoffs, and automate only if our results justify that investment.

When automating, beware of double scanning. Scanning the same label twice does not represent two arrivals. For an intake application, use a stable occurrence and item reference and record a distinct attempt reference for each delivery or scan message. At the local persistence boundary, a unique key and a transaction can prevent two accepted intake rows for the same receipt. If a scan is repeated with a different product or serial for that same identity, hold it for review. A later legitimate return of the same pump must remain possible. Do not deduplicate on serial alone.

A remote creation call presents another difficulty. The integration may submit a new returns item or repair object and lose the response after SAP commits the change. If we cannot prove whether the remote operation succeeded, do not blindly create a second one. Reconcile against supported document references and the actual receiving system. Only use a documented safe replay mechanism where the interface provides one. A local uniqueness constraint cannot guarantee that a business operation has occurred exactly once in another system.

Let's return to the economics. Assume the refund clerk approves a credit of four hundred euros for P21. The customer declines the one hundred and eighty euro offer for P22. Under the agreed example policy we do not perform the quoted repair. The depot arranges the permitted return to the customer, including the agreed responsibility for collection costs. The already authorised credit for P21 is unaffected. A correct implementation gives us two independently understandable histories linked to C14. We must not make the return of the second pump depend on reopening the credit for the first.

If the customer instead accepts the offer, the repair team follows the approved service scope. The recorded effort and parts, or the agreed fixed-price items, feed the relevant billing process, as described in SAP's [prepare and release for billing example](https://help.sap.com/docs/s4hana-cloud-best-practices/in-house-repair-3xk-br/prepare-and-release-for-billing). Actual billing and physical return are separate actions; a repair object showing completed work is not itself permission to ship or proof that the customer has collected it. Define any payment, quality inspection and release conditions with the actual owners. Do not assume that one release policy is universal.

## When the labels move
{: #when-the-labels-move}

Here is my favourite acceptance test for this case. After inspection, exchange the removable depot labels between the two pumps. At the release desk, ask the clerk to scan both the intake label and the actual serial plate. If the plate and intake evidence do not agree, the system should hold that object rather than present a reassuring green button. An authorised second review should establish the correct association. Preserve the earlier observation and the correction, including who made it and why. If a plate is unreadable, do not substitute its last recorded value for a fresh observation without following the agreed exception process.

This is where an identity correction and a business correction diverge. If an operator simply changes the intake's serial from P21 to P22 after a credit was posted, the financial history may appear to refer to the wrong unit. First find out which actual unit was inspected and which downstream documents were created. Agree the correction and any required reversal or adjustment with the relevant process owner. Recover the identity evidence without silently rewriting the basis of an issued financial document. If the correct physical unit cannot be established, keep the uncertainty visible and hold further affected actions.

For a small pilot, I would agree five requirements with the depot, sales, service and finance owners. Every physical item must remain traceable to an intake occurrence. An unidentified or conflicting unit must be held for resolution. Compensation and repair require independent scoped decisions. A changed offer requires acceptance of the applicable terms. Release must depend on the correct unit and the documented release policy, including recovery after uncertain posting. Rehearse two products in one shipment, duplicate scans, unreadable or swapped labels, a revised quotation, and a declined repair after another item's credit. Inspect the actual document flow and stock and financial outcomes against those requirements, rather than accepting a dashboard screenshot.

The principle is useful beyond pump repairs. It applies equally to returns of leased devices, equipment warranties and individual machines brought to a workshop. My memory cue is custody, identity, decision, release. Custody tells us what arrived. Identity tells us which object it is. The decision tells us what we may do to that object under the relevant agreement. Release confirms what actually happened when it left the process. If those four answers are available independently, we can automate the depot with much better control and explain the outcome to the customer.

## After listening: test the custody and decision boundary

[Who can release the €400 credit for P21?](/decisions/#refund) Decide before looking at the code. Keep the pump, the amount and the inspection result fixed. Change only the time of release.

Suppose the inspector has written authority for this return type up to and including €400, valid until noon. All other release conditions are met. At 11:58 the inspector records the inspection. At 12:03 the credit is still waiting. If policy requires authority at release, route it to the refund clerk. The earlier inspection remains usable.

For a control, try release at 11:59. The delegation now covers the inspector. In both runs, ask for the decision time, the policy version and the identity of the person releasing the credit. The model below takes those decisions as inputs. It cannot establish whether a delegation was valid.

This small Python model uses prepared values and explicit inspection, quote and release references. The refund amount and approval policy are illustrative. It distinguishes receipt and identity from a scoped financial or repair proposal; the decisions and instructions are trusted inputs in the example. A real implementation obtains them from authenticated business authorities and supported document flows. The in-memory ledger does not implement durable transactions, real inventory movement, credit posting, concurrency or remote replay.

```python
from dataclasses import dataclass, replace
from decimal import Decimal

@dataclass(frozen=True)
class Intake:
    ref: str
    crate: str
    customer: str
    product: str
    serial: str | None
    purpose: str

ledger = {}

def receive(item):
    old = ledger.get(item.ref)
    if old is not None:
        return "retry" if old == item else "conflict"
    ledger[item.ref] = item
    return "received" if item.serial else "identity hold"

def identity(item, actual_product, actual_serial):
    return (item.serial is not None
            and item.product == actual_product
            and item.serial == actual_serial)

@dataclass(frozen=True)
class Inspection:
    item: Intake
    result: str

@dataclass(frozen=True)
class Quote:
    item: Intake
    revision: int
    work: str
    price: Decimal

def refund_candidate(item, inspection, approved):
    if item.purpose != "return" or not item.serial:
        return None
    if inspection != Inspection(item, "eligible") or not approved:
        return None
    return Decimal("400")

def repair_decision(item, quote, accepted, declined):
    if item.purpose != "repair" or not item.serial or quote.item != item:
        return "hold"
    if accepted == quote and declined == quote:
        return "conflict"
    if declined == quote:
        return "collection review"
    if accepted == quote:
        return "repair authorised"
    return "await decision"

def release(item, actual_product, actual_serial, instruction):
    if not identity(item, actual_product, actual_serial):
        return "identity hold"
    if instruction != item:
        return "release hold"
    return "eligible for release review"

p21 = Intake("I-1", "C14", "customer-A", "pump", "P21", "return")
p22 = Intake("I-2", "C14", "customer-A", "pump", "P22", "repair")
assert receive(p21) == "received"
assert receive(p22) == "received"
assert receive(p21) == "retry"
assert receive(replace(p21, serial="P22")) == "conflict"
assert len(ledger) == 2
assert receive(replace(p21, ref="I-later", crate="C28")) == "received"
unknown = replace(p21, ref="I-3", serial=None)
assert receive(unknown) == "identity hold"
assert not identity(unknown, "pump", "P21")
assert identity(p21, "pump", "P21")
assert not identity(p21, "other-product", "P21")
assert not identity(p21, "pump", "P22")
inspected = Inspection(p21, "eligible")
assert refund_candidate(p21, inspected, True) == Decimal("400")
assert refund_candidate(p21, Inspection(p22, "eligible"), True) is None
assert refund_candidate(p21, inspected, False) is None
assert refund_candidate(p22, Inspection(p22, "eligible"), True) is None
quote = Quote(p22, 1, "seal", Decimal("180"))
revised = replace(quote, revision=2, work="seal and shaft", price=Decimal("300"))
assert repair_decision(p22, quote, None, quote) == "collection review"
assert refund_candidate(p21, inspected, True) == Decimal("400")
assert repair_decision(p22, revised, quote, None) == "await decision"
assert repair_decision(p22, revised, revised, None) == "repair authorised"
assert repair_decision(p22, revised, revised, revised) == "conflict"
assert repair_decision(p21, quote, quote, None) == "hold"
assert release(p22, "pump", "P21", p22) == "identity hold"
assert release(p22, "pump", "P22", p21) == "release hold"
assert release(p22, "pump", "P22", p22) == "eligible for release review"
print("24 illustrative custody and decision checks passed")
```

All 24 illustrative checks should pass. A legitimate later arrival of the same serial is not a duplicate. An unknown serial or a mismatch between actual plate and label prevents release; inspection of another unit does not justify compensation, and an old quote cannot authorise newly proposed work. A declined repair leaves the other unit's eligible credit unchanged. Four deliberately faulty variants that ignore product, inspection identity, quote revision or release scope were rejected. No actual SAP transactions or devices were tested.

## Update log

- 2026-12-27 · Added a timed delegation exercise for the inspector and the refund clerk.
- 25 December 2026: Expanded the spoken study on individual custody, identity, stock and financial decisions, quotation revision and recovery; added 24 local evidence checks.
