---
layout: solution-study
breadcrumb_label: Supplier collaboration
study_sections:
  - id: what-the-buyer-actually-needs
    label: Purchase terms
  - id: architecture
    label: Systems and ownership
  - id: compare-the-routes
    label: Network and EDI
  - id: design-the-response-loop
    label: Revision flow
    exercise: true
  - id: pilot-with-two-supplier-types
    label: Partner test
  - id: after-listening
    label: Exercises after listening
  - id: study-title
    label: Practice questions
title: Supplier collaboration across a procurement network
description: Connect purchase orders, supplier confirmations and shipment notices across SAP Business Network and
  EDI. Scope a two-supplier pilot and test stale revisions.
permalink: /labs/solution-architecture-bytes/supplier-collaboration/
author: Dzmitryi Kharlanau
content_model: architecture
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_modified_at: '2026-12-27'
last_reviewed: '2026-12-16'
review_method: Agent editorial review of linked product scope and illustrative decisions. No customer deployment,
  delivery metrics or tenant tests are claimed.
search_intent: Supplier collaboration across a procurement network architecture, pilot size and delivery risks
career_impact: mapped
career_skills:
  - integration-patterns
  - logistics-p2p
  - lead-decision
tags:
  - enterprise-architecture
  - sap-s4hana
  - solution-design
hide_global_cta: true
structured_data:
  type: TechArticle
source_links:
  - title: Order Confirmation and Ship Notice Rules
    url: https://help.sap.com/docs/business-network-for-supply-chain/business-network-buyer-administration/order-confirmation-and-ship-notice-rules
  - title: Automation of Order-to-Invoice with SAP Business Network (4A1)
    url: https://help.sap.com/docs/SAP_S4HANA_CLOUD/a376cd9ea00d476b96f18dea1247e6a5/d23ebfaee1f6406e894c77d6577e793a.html
related:
  - /labs/solution-architecture-bytes/selective-bp-replication/
  - /labs/solution-architecture-bytes/transport-network/
# ai-discovery-managed:start
primary_topic: "sap-architecture-decisions"
ai_sidecar: "/ai/pages/labs--solution-architecture-bytes--supplier-collaboration.json"
entity_mentions:
  - "sap-s4hana"
semantic_links:
  - type: "parent_context"
    title: "Solution Architecture Bytes — enterprise solution studies"
    url: "/labs/solution-architecture-bytes/"
  - type: "related_topic"
    title: "Selective BP replication: send only the customer block change"
    url: "/labs/solution-architecture-bytes/selective-bp-replication/"
  - type: "related_topic"
    title: "Transport network integration with SAP S/4HANA"
    url: "/labs/solution-architecture-bytes/transport-network/"
# ai-discovery-managed:end
---
# Supplier collaboration across a procurement network

{% include labs/solution-byline.html %}

A supplier confirmation should tell the buyer what the supplier is promising against a particular purchase order, not simply tell us that a message arrived. That principle belongs at the centre of a procurement integration because the difference between receiving a document and receiving a usable promise can determine whether a production line has enough material.
{: .journal-lead}

Consider a plant that needs one hundred bearings on Friday. Its supplier can deliver sixty on Thursday and forty on Monday. The purchasing application receives a confirmation. On a simple dashboard the order turns green. At the planning meeting, everyone assumes that the full quantity will be there. On Friday morning, forty bearings are missing. The supplier never actually promised them for Friday. The problem is how the buyer interpreted the response.

Before choosing an integration platform, ask the planner one practical question. Which quantity can we include in Friday's production plan, and which quantity still requires a decision? That question gives us a much better starting point than a requirement to connect all suppliers to a new portal.

## What the buyer actually needs
{: #what-the-buyer-actually-needs}

A purchase order is a request under agreed commercial terms. The supplier's confirmation describes how the supplier intends to fulfil that request. An advance shipping notice describes an upcoming or actual shipment. A goods receipt records the quantity the receiving organisation actually receives and accepts into its process. These documents are related, but none is a substitute for the others.

In our example, the purchase order has one item for one hundred bearings with delivery requested by Friday. The confirmation needs to describe the split delivery in enough detail for the planner to use it. The first schedule line represents sixty pieces arriving on Thursday. The second represents forty pieces arriving on Monday. A schedule line is simply a portion of the order quantity linked to a date and the relevant item. We should preserve those portions rather than combining them into a single quantity and the earliest date.

There are several details that often disappear when a team maps documents only by matching field names. A supplier might count boxes while we count pieces. A date might describe when a truck leaves the supplier or when it reaches our plant. Two items may have the same material number but different receiving sites. And a confirmation might refer to an earlier version of the order. Without enough business context, even perfectly valid numbers cannot safely inform the production plan.

Start by agreeing a small common contract with the first suppliers. It includes the buyer and supplier relationship, order and item, the buyer's order revision, quantity with its unit, the receiving location and the meaning of each date. The confirmation identity and its own version identify the supplier's proposal. The order revision identifies the request that the proposal answers. These are separate identifiers because either side can make a change.

The contract should also define the meaning of an absent field. If the supplier cannot provide an arrival date, we should see that uncertainty rather than silently using the shipping date. If it sends only the changed schedule line, the integration needs to know whether this is a partial update or a replacement of the whole schedule. A partial message must not erase a previously accepted line. A replacement must not be added on top of the old quantity.

S/4HANA owns the buyer's purchase order in this design. Purchasing owns acceptance of a changed proposal, although well-defined tolerances may allow some decisions to be automated. The supplier owns the information about its promise. Receiving owns the actual receipt. The planning view should be derived from the appropriate accepted commitments, alongside the receipt information, rather than reflecting the last document that entered an integration queue.

## Where the two supplier channels meet
{: #architecture}

The next decision is where to translate incoming partner documents into those agreed concepts. Our large supplier may already use Electronic Data Interchange, or EDI, to exchange structured business documents. A smaller supplier may be able to answer an order with a browser. These are different ways to communicate, but the underlying purchase is the same.

{% include labs/solution-architecture.html %}

Keep partner-specific mappings at the edge of the integration. The adapter checks the identity of the sender, the expected document structure and the supported units and date formats. It then sends a normalised proposal into one internal review and acceptance process. That process checks the order, item, version and relationship. It decides whether the proposal can proceed under the agreed rules or needs Purchasing to review it.

Why not let each adapter update the ERP directly? Imagine a supplier responds online and its ERP sends the same confirmation later through EDI. The two transmissions have different message numbers. If both adapters independently add the sixty and forty pieces to the expected receipts, we have doubled the commitment. Storing one record for each message gives us a good transport history, but it does not give us a reliable business history.

Retaining the raw messages matters here. Associate their transport identifiers with a stable supplier confirmation reference. Where the partner supports an explicit confirmation version or operation, use it as part of the business identity. If a repeated reference has exactly the same meaning, it can be acknowledged without adding another promise. If it has a different quantity or date but carries the same version, we need to investigate the conflict. Where we cannot reliably identify the same operation across channels, we should hold it for review rather than guess from matching totals.

The database can enforce uniqueness for the agreed business identity, while a separate attempt identifier traces each delivery. The acceptance operation should check the current order revision and the authorised buyer at the place where the change becomes effective. A queue gives us useful buffering and retry options; it does not by itself enforce this rule.

## Compare the routes
{: #compare-the-routes}

With SAP Business Network, the first step is to review the [confirmation and ship notice rules]({{ page.source_links[0].url }}) against the business process, including the actual buyer settings and supplier capabilities. SAP's [scope item 4A1]({{ page.source_links[1].url }}) describes the supplier-side order-to-invoice integration. It helps identify the corresponding supplier sales order, confirmation and shipment events. It is not proof that our buyer's procurement scenario is configured, and it is not a substitute for testing the relevant edition and process scope.

The advantage of a shared network for the buyer is that it can offer common document exchange and collaboration capabilities across partners. The supplier does not necessarily need to implement a separate browser application for every buyer. But using a network still requires agreement about message variants, onboarding identities, transaction rules and what constitutes an accepted deviation.

An EDI route is worth keeping where it already reliably connects the supplier's order management system to purchasing. [SAP's EDI document-flow documentation](https://help.sap.com/docs/business-network-for-trading-partners/edi-configuration/about-edi-document-flow) describes the translation and routing involved. We would confirm the actual partner mappings rather than assuming that all confirmations carry identical schedule detail. It may be cheaper to improve the existing mapping for that partner than to migrate it to a different transport.

A custom portal can be useful when a specific workflow is genuinely missing. For example, the buyer and supplier might need to compare two proposed delivery schedules while the supplier cannot provide that negotiation through the available route. Before commissioning a new application, test whether the existing network supports the interaction under the relevant configuration. A portal gives us control of the screen, but it also creates a responsibility for supplier access, revocation, audit history, accessibility and support. Those tend to become permanent costs.

The design goal is therefore one shared interpretation of a supplier promise, not necessarily one channel for every supplier. Evaluate the alternatives against how much manual work they remove, how consistently they preserve the required information and how easily someone can resolve an exception.

## Design the response loop
{: #design-the-response-loop}

<figure class="atlas-process-map" aria-labelledby="case-flow">
  <figcaption id="case-flow">Read this order from the plant’s point of view</figcaption>
  <ol class="atlas-process-map__steps">
    <li><strong>Purchasing</strong><span>PO 81, revision 3</span><small>The plant asks for 100 bearings by Friday. The supplier receives the revision.</small></li>
    <li><strong>Supplier</strong><span>60 now, 40 later</span><small>The integration stores two schedule lines. It acknowledges receipt of the proposal.</small></li>
    <li><strong>Planner</strong><span>Short by 40</span><small>Purchasing reviews the production risk and accepts the split or requests another option.</small></li>
    <li><strong>Receiving</strong><span>Shipment of 60</span><small>A notice references the first accepted line. The open balance stays visible.</small></li>
  </ol>
</figure>

{% include labs/solution-choice.html %}

Let us return to the one hundred bearings. When the supplier proposes sixty early and forty late, the first acknowledgement should say that the document was received. It does not mean that Purchasing has accepted the delivery schedule. The planner should be able to see that a proposal is waiting for a decision, while the currently accepted schedule remains visible with its status.

If the buyer accepts the split, the planner can see the sixty promised in time and the forty promised late. If the supplier sends a ship notice for the sixty, Receiving can prepare for that shipment. The notice should reference the appropriate order item and shipment; a notice does not increase the accepted order quantity or prove that the material is already in inventory.

Now change the order to eighty pieces under revision four. The supplier's earlier full confirmation for revision three arrives after that change. The integration must not apply it just because it arrived last. It belongs in the history with an explanation that it refers to an earlier request. The planner should see that the changed item needs a current decision. The buyer may agree with the supplier to carry some commitments forward, but that needs a defined rule or a new acceptance.

This distinction matters when the supplier has already shipped sixty pieces before the change. We cannot pretend that a new order revision cancels a truck on the road or reverses a receipt. We must reconcile the accepted change with shipments and receipts already in progress. Define which states allow a change and what creates an exception. Never remove the physical history to make the new order appear tidy.

There are product rules that can retain earlier confirmations for unchanged lines on a change order. SAP documents such behaviour in [confirmations and change orders](https://help.sap.com/docs/business-network-for-trading-partners/cxml-solutions/confirmations-and-change-orders). That can be useful when one item changes and ten other items do not. I would test the exact configuration rather than either clearing every line or silently carrying every old promise forward. Our small exercise uses the conservative rule that a changed item must be reconfirmed.

Suppose an acknowledgement is lost after the response has been stored. The supplier sends the response again. Its status should remain the same, and the receiving system should return the recorded outcome or allow a lookup of it. If the same business reference with the same version contains different terms, keep both records as evidence rather than making the most recently received message the winner. This gives an operator a stable explanation even during recovery.

### A shipping date is not a delivery date
{: #a-shipping-date-is-not-a-delivery-date}

Count a supplier promise against the plant's deadline only when it describes arrival at the plant. The date can be correct in the supplier's system and still answer the wrong question.

Take the Friday order for one hundred bearings. The buyer has accepted sixty for delivery on Thursday. The supplier's message says the remaining forty ship on Friday, but it does not give an arrival date. Both lines are for the current purchase order. Both have quantities, and the quantities add up. The planner still has only sixty promised by the deadline. The other forty are not known to be late. We simply do not know if they will arrive in time.

For the planner, three numbers are more useful than one: the pieces promised in time, the pieces promised too late, and the pieces with no usable arrival date. If the supplier later confirms Monday delivery and the buyer accepts it, the first number stays at sixty. The third drops from forty to zero, and the second rises to forty. We now understand the expected shortfall. Purchasing can search for an alternative or production can change its sequence without guessing from the word confirmed.

A low-volume pilot can begin in the buyer's existing review screen. Make the three quantities visible there. Where both channels feed planning, map shipping and arrival dates into separate named fields. [SAP's supplier guide distinguishes estimated shipping and delivery dates on confirmation schedule lines](https://help.sap.com/docs/business-network-for-trading-partners/supplier-business-network-supply-chain/editing-shipping-dates-delivery-dates-or-quantity-when-creating-order-confirmation). An estimated arrival is still a promise for planning, not a guarantee and not a goods receipt. That is why our planning view and the warehouse's inventory view have different responsibilities.

## Pilot with two supplier types
{: #pilot-with-two-supplier-types}

For the first pilot, I would choose a high-volume supplier with a stable EDI process and a lower-volume supplier who uses a browser. Give both the same business requirements and comparable, separate purchase orders. Ask each partner to confirm a split delivery, then send a correction and a shipment notice. Compare the planner's view, the purchasing history and the receiving expectations. Do not judge the pilot by the number of documents successfully transmitted.

The more revealing part of the pilot is what happens when things go wrong. Repeat a confirmation after a lost acknowledgement. Delay a response to a changed item until the newer order revision has been issued. Send a response with an ambiguous unit or no arrival date. Check that one supplier cannot access another supplier's order using a direct request, regardless of what the browser displays. Finally, compare the quantity expected at the dock with what is really received. The warehouse may count fifty-nine pieces even when the shipping notice said sixty.

Collect two kinds of measures. For the business, how many quantities remain unresolved at the planning cutoff, how early Purchasing learns about an expected shortage and how much time the team spends resolving it. For operations, where acknowledgements wait, which partners have stale or invalid responses, and whether a repeated message causes an extra change. Compare with the current process on similar orders before claiming a benefit. A staffed exception path may be worth keeping while low-volume suppliers learn the new process.

The reason to introduce this architecture is that a buyer should be able to explain the current expectation from real evidence. My memory cue is request, promise, shipment, receipt. Each has an owner and a different purpose. Attach the right version and identity to each, and the plant has a defensible reason for deciding what it can make on Friday.

## After listening
{: #after-listening}

Before trying the code, tell the story of the one hundred bearings in your own words. What did the buyer request, what did the supplier promise, what did the planner accept, and what did the warehouse observe? These four questions are deliberately different. The first exercise tests the date interpretation. The second tests whether the accepted promise remains correct when messages arrive through different channels or an order changes.

### After listening: test the planning rule

Use one current purchase-order item and its accepted, non-overlapping schedule lines. This check assumes whole pieces, one receiving site, and dates already expressed in the plant’s calendar. The plant has agreed that Friday is inclusive. For a shift-based deadline, use the actual local time and time zone instead. Keep unaccepted offers, stale revisions and warehouse receipts outside these inputs.

Read each case before running it. Record quantity promised by the deadline, quantity promised after it, and quantity with no arrival date. Save the example as `arrival_check.py` and run `python3 arrival_check.py`. It needs no SAP system or extra packages.

```python
from datetime import date


def split_by_arrival(lines, deadline):
    on_time = late = unknown = 0
    for quantity, _ships_on, arrives_on in lines:
        if arrives_on is None:
            unknown += quantity
        elif arrives_on <= deadline:
            on_time += quantity
        else:
            late += quantity
    return on_time, late, unknown


thursday = date(2027, 1, 7)
friday = date(2027, 1, 8)
monday = date(2027, 1, 11)
first = (60, None, thursday)

cases = [
    ([first, (40, friday, None)], (60, 0, 40)),
    ([first, (40, friday, monday)], (60, 40, 0)),
    ([first, (40, thursday, friday)], (100, 0, 0)),
    ([(100, None, friday)], (100, 0, 0)),
    ([(100, None, None)], (0, 0, 100)),
]
for lines, expected in cases:
    actual = split_by_arrival(lines, friday)
    assert actual == expected, (lines, expected, actual)
print(f"{len(cases)} planning checks passed")
```

The script should print five passes. As a negative control, replace `arrives_on` in the condition with `arrives_on or _ships_on` by adding `arrives_on = arrives_on or _ships_on` before the first condition. The very first case must fail: the planner would count all 100 by Friday without an arrival date for 40. The check tests the planning rule, not SAP configuration or actual supplier performance.

Before moving on, explain the Friday decision in one sentence without using the word “confirmed.” Say what the plant can plan on and what the buyer still needs to ask.

### After listening: protect the accepted schedule

This example tests the revision and business-identity boundary rather than the arrival calculation. The scope and buyer permission are trusted inputs to the exercise, not values that a supplier can grant. Assume whole pieces, one item, one confirmation reference per order revision and complete replacement schedules. Real partner routes may support partial updates and over- or under-delivery tolerances; those require explicit additional rules.

Save the code as `confirmation_boundary.py` and run `python3 confirmation_boundary.py`. Before running, predict whether the second message from EDI creates another promise, whether a conflicting replay can replace the accepted schedule, and whether a response issued before a changed order can affect the new plan.

```python
"""Illustrative local state model, not a SAP adapter or a transactional service."""
from dataclasses import dataclass, replace

@dataclass(frozen=True)
class Proposal:
    supplier: str
    order: str
    item: str
    revision: int
    reference: str
    version: int
    unit: str
    quantities: tuple[int, ...]
    arrivals: tuple[str | None, ...]

class Ledger:
    def __init__(self):
        self.scope = ("S1", "PO81", "10")
        self.revision, self.requested = 3, 100
        self.seen = {}
        self.pending = None
        self.accepted = None

    def receive(self, p, channel):
        # Authenticated supplier identity and ERP order revision are assumed inputs.
        # This pilot supports full replacement schedules, not partial updates.
        if (p.supplier, p.order, p.item) != self.scope:
            return "wrong-scope"
        if p.revision != self.revision:
            return "stale-or-unknown-revision"
        if not p.reference or p.version < 1:
            return "missing-identity"
        if (p.unit != "PC" or len(p.quantities) != len(p.arrivals)
                or not p.quantities or any(q <= 0 for q in p.quantities)
                or sum(p.quantities) != self.requested):
            return "invalid-schedule"
        key = (p.reference, p.version, p.revision)
        if key in self.seen:
            return "repeat" if self.seen[key] == p else "conflict"
        # The pilot assumes one confirmation reference per order item revision.
        prior = [old for old in self.seen.values() if old.revision == self.revision]
        if prior and any(old.reference != p.reference for old in prior):
            return "needs-correlation"
        if prior and p.version < max(old.version for old in prior):
            return "older-confirmation"
        self.seen[key] = p
        self.pending = p
        return "pending"

    def accept(self, p, buyer_permitted):
        if not buyer_permitted or p.revision != self.revision or p != self.pending:
            return False
        self.accepted = p
        self.pending = None
        return True

    def revise(self, revision, quantity):
        # Only the changed item is modelled. Preserve history and reset its plan.
        assert revision > self.revision
        self.revision, self.requested = revision, quantity
        self.pending = self.accepted = None

    def planned(self):
        if self.accepted is None:
            return None
        return sum(self.accepted.quantities)

if __name__ == "__main__":
    l = Ledger()
    p = Proposal("S1", "PO81", "10", 3, "CF7", 1, "PC", (60, 40), ("Thu", "Mon"))
    assert l.receive(p, "portal") == "pending"
    assert l.planned() is None
    assert l.receive(p, "edi") == "repeat"
    assert l.receive(replace(p, quantities=(70, 30)), "edi") == "conflict"
    assert l.receive(replace(p, supplier="S2"), "edi") == "wrong-scope"
    assert l.receive(replace(p, order="PO82"), "edi") == "wrong-scope"
    assert l.receive(replace(p, item="20"), "edi") == "wrong-scope"
    assert l.receive(replace(p, unit="BOX"), "edi") == "invalid-schedule"
    assert l.receive(replace(p, quantities=(60,)), "edi") == "invalid-schedule"
    assert l.receive(replace(p, reference=""), "edi") == "missing-identity"
    assert l.receive(replace(p, reference="CF8"), "edi") == "needs-correlation"
    assert not l.accept(p, False)
    assert l.accept(p, True)
    assert l.planned() == 100
    p2 = replace(p, version=2, quantities=(80, 20))
    assert l.receive(p2, "edi") == "pending"
    assert l.accepted == p
    assert l.accept(p2, True)
    assert l.planned() == 100 and l.accepted.quantities == (80, 20)
    assert l.receive(p, "portal") == "repeat" and l.accepted == p2
    l.revise(4, 80)
    assert l.planned() is None and len(l.seen) == 2
    assert l.receive(p2, "edi") == "stale-or-unknown-revision"
    assert not l.accept(p2, True)
    p3 = replace(p2, revision=4, version=1, quantities=(80,), arrivals=("Fri",))
    assert l.receive(p3, "portal") == "pending"
    assert l.accept(p3, True) and l.planned() == 80
    print("24 illustrative confirmation boundary assertions passed")
```

The script checks twenty-four assertions. To challenge the identity check, include the route in the confirmation key: the replay from EDI will no longer be recognised. To challenge revision control, remove the revision check from receive: the old response is no longer classified correctly. These checks demonstrate selected behaviours in a sequential, in-memory model. They do not validate SAP transaction rules, security, concurrency, transport, a real supplier, partial updates or receipts. Actual acceptance must be guarded within the authoritative business operation, and historical shipments and receipts must be retained independently.

## Update log

- 20 December 2026: Added a runnable shortfall check that separates shipping dates, promised arrival dates and missing arrival evidence.
- 24 December 2026: Expanded the spoken architecture explanation of supplier commitments, partner channels, revision handling, and acceptance; preserved the arrival-date exercise and added a 24-assertion confirmation boundary exercise.

- 27 December 2026: Moved the complete pilot and closing reasoning before the recording boundary, with both runnable exercises grouped after listening. Retested the original examples; no supplier or SAP tenant tested.
