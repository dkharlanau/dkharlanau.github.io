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
last_modified_at: '2026-12-20'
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

Production wants 100 bearings on Friday. The supplier can send 60 on Thursday and 40 on Monday. What should appear on the planner’s screen tomorrow morning?
{: .journal-lead}

I would ask the planner to mark the last delivery that still keeps Friday’s line running. Then I would ask the buyer to open the last three emails about those bearings. If a person needs to reconstruct the promise from that chain, a new portal alone will leave the hard work with Purchasing.

## What the buyer actually needs
{: #what-the-buyer-actually-needs}

The requirement I would take to a supplier is simple to state. Every response must identify the order, item, revision and unit. For split deliveries, include the quantity promised on each date. Decide whether a date means departure or arrival at our plant. That one word can move an entire shift.

S/4HANA owns the purchase order. Purchasing owns acceptance of a change. The supplier owns its offer and the warehouse records what arrives. A shipment notice lets Receiving plan a dock. The receipt still depends on what someone counts there.

## Where the two supplier channels meet
{: #architecture}

A supplier can start in a browser and send the correction through EDI. I would deliberately use both channels for one item during testing. That exposes any design that treats the transport message number as the identity of the promise.

{% include labs/solution-architecture.html %}

Friday’s 60 arrive under revision 3. An EDI reply to revision 2 subsequently promises all 100. I would keep that message as evidence and leave 40 open. A later arrival time alone cannot change the order.

## Compare the routes
{: #compare-the-routes}

I would map the existing EDI partner and a browser supplier onto the same internal line history. For SAP Business Network, review [confirmation and ship notice rules]({{ page.source_links[0].url }}) against [Public Edition scope item 4A1]({{ page.source_links[1].url }}). Test actual message variants and tolerances with both partners. A supported product scenario leaves the buyer’s commercial decisions open.

A custom portal is an option when the missing step is a joint review of proposed dates. It also makes someone responsible for identity checks, revocation and retention. I would first test whether the network’s review process already resolves the disagreement.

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

Now issue revision 4 for 80 pieces while the earlier confirmation is in flight. I want the buyer to see both versions and the supplier’s original response. The integration can recognise the stale revision. The buyer decides whether the old split still makes commercial sense.

### A shipping date is not a delivery date
{: #a-shipping-date-is-not-a-delivery-date}

Count a supplier promise against the plant’s deadline only when it describes arrival at the plant. The date can be correct in the supplier’s system and still answer the wrong question.

Take the Friday order for 100 bearings. The buyer has accepted 60 for delivery on Thursday. The supplier’s message says the remaining 40 ship on Friday, but it does not give an arrival date. Both lines are for the current purchase order. Both have quantities, and the quantities add up. The planner still has only 60 promised by the deadline. The other 40 are not known to be late. We simply do not know if they will arrive in time.

This is where I would separate two numbers on the planner’s screen. The first is how many pieces have an accepted arrival date in time. The second is how many pieces still need a usable arrival date. If the supplier later confirms Monday delivery and the buyer accepts it, the first number stays at 60. The second drops to zero. We can now say those 40 will miss Friday’s plan if the accepted schedule holds. The buyer can look for an earlier shipment or the plant can change the production sequence. Neither response requires guessing from the word “confirmed.”

For a low-volume pilot, I would ask for a separate arrival field in the buyer’s existing review screen. Where both routes already feed planning, I would map the supplier portal and the EDI message to the same named fields before the planner sees them. [SAP’s supplier guide distinguishes estimated shipping and delivery dates on confirmation schedule lines](https://help.sap.com/docs/business-network-for-trading-partners/supplier-business-network-supply-chain/editing-shipping-dates-delivery-dates-or-quantity-when-creating-order-confirmation). Verify what your partner actually sends and what the buyer accepts. This design does not turn an estimated date into a goods receipt.

#### After listening: test the planning rule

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

## Pilot with two supplier types
{: #pilot-with-two-supplier-types}

Send the same change once through EDI and once through a supplier test account on a separate order. Withhold one acknowledgement, repeat a message and attempt to access another supplier’s order through the API. After each failure, ask the planner which date the line can use and ask Receiving which quantity it expects.

Measure unresolved confirmations at the planning cutoff and minutes spent onboarding each supplier. If low-volume suppliers need more help managing accounts than answering requests, I would keep a staffed exception service while we reconsider the channel.

## Update log

- 20 December 2026: Added a runnable shortfall check that separates shipping dates, promised arrival dates and missing arrival evidence.
