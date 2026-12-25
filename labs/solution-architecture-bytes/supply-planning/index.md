---
layout: solution-study
breadcrumb_label: Demand and supply planning
study_sections:
  - id: two-numbers
    label: Demand and capacity
  - id: architecture
    label: Systems and ownership
  - id: release-the-plan
    label: Release flow
    exercise: true
  - id: rehearsal
    label: Change of plan
  - id: study-title
    label: Practice questions
title: "From a promotion forecast in SAP IBP to a plant plan"
description: "Design an SAP IBP and S/4HANA planning pilot. Follow a promotion through demand review, a packing constraint and the release of planned requirements."
permalink: /labs/solution-architecture-bytes/supply-planning/
author: Dzmitryi Kharlanau
content_model: architecture
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_modified_at: '2026-12-25'
last_reviewed: '2026-12-16'
review_method: Agent review of the public evidence and product scope. The scenario and size are illustrative. No client delivery or tenant test is claimed.
search_intent: "From a promotion forecast in SAP IBP to a plant plan architecture, alternatives, risks and pilot size"
career_impact: mapped
career_skills:
  - integration-ownership
  - logistics-inventory
  - lead-decision
tags: [enterprise-architecture, sap-s4hana, solution-design, integration]
hide_global_cta: true
structured_data:
  type: TechArticle
market_signal:
  date: "2026-12-07"
  organisation: "Unilever"
  kind: "Hiring brief"
  finding: "The planner has to turn an agreed forecast into a feasible supply plan across two markets."
  question: "What should reach the plant if Sales expects 1,500 packs and the line can finish 1,200?"
source_links:
  - title: "Unilever · Integrated Planner, Cambodia and Laos"
    url: https://careers.unilever.com/en/job/phnom-penh/integrated-planner/34155/103636711072
  - title: "SAP IBP · What-if analyses"
    url: https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/252c83bbf8184915a56d4cdd0917ef06/aa7171c1f43b4060aeaf57183c648282.html
  - title: "SAP IBP 2611 · Integration with S/4HANA Cloud Public Edition"
    url: https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/da797ae2bf6246d58abd417f24915d55/1a7b8b7f4cec41b080abe5ab219ded15.html?locale=en-US&state=PRODUCTION&version=2611
  - title: "NHS Blood and Transplant · Supply chain planning market engagement"
    url: https://www.find-tender.service.gov.uk/Notice/076276-2025
  - title: SAP S/4HANA Cloud Public Edition · Planning with Final Assembly (40)
    url: https://help.sap.com/docs/SAP_S4HANA_CLOUD/2bba750d1e124e1ea2a039bb1cd9b6c5/3923bf53d25ab64ce10000000a174cb4.html?q=Availability+Check
related:
  - /labs/solution-architecture-bytes/stock-analytics/
  - /labs/solution-architecture-bytes/supplier-collaboration/
# ai-discovery-managed:start
primary_topic: "sap-architecture-decisions"
ai_sidecar: "/ai/pages/labs--solution-architecture-bytes--supply-planning.json"
entity_mentions:
  - "sap-s4hana"
  - "sap-integration"
semantic_links:
  - type: "parent_context"
    title: "Solution Architecture Bytes — enterprise solution studies"
    url: "/labs/solution-architecture-bytes/"
  - type: "related_topic"
    title: "Can a Power BI stock report keep up with SAP transfers?"
    url: "/labs/solution-architecture-bytes/stock-analytics/"
  - type: "related_topic"
    title: "Supplier collaboration across a procurement network"
    url: "/labs/solution-architecture-bytes/supplier-collaboration/"
# ai-discovery-managed:end
---
# From a promotion forecast in SAP IBP to a plant plan

{% include labs/solution-byline.html %}

The principle for supply planning is to preserve the difference between what customers are expected to need and what the network can actually deliver. If a plant cannot produce enough, we should not make the forecast smaller simply to make the numbers agree. A shortage is a business decision waiting to be made, not necessarily a mistake in the forecast.
{: .journal-lead}

Imagine a retailer planning a promotion for next week. In an ordinary week the market buys about one thousand packs of a product. Sales expects the promotion to generate an additional five hundred. The commercial forecast is therefore fifteen hundred packs. The plant can finish only twelve hundred because the available packaging line is already limited. At the planning meeting, somebody suggests sending twelve hundred to SAP so that the plant receives a realistic figure. That sounds sensible, until we ask what the figure represents. Is it the demand we expect from the market, or the amount of production we can currently achieve?

The distinction drives the design of the whole integration. A [planning role at Unilever]({{ page.source_links[0].url }}) was used as a public reference for the connection between forecast, stock and execution. A separate [market engagement by NHS Blood and Transplant]({{ page.source_links[3].url }}) illustrates interest in modelling alternatives across a supply network. Our promotion, quantities and plants are a design case; they are not claimed details of either organisation's systems or operations.

## The price of making the numbers agree
{: #two-numbers}

Demand planning estimates what the market is likely to require at a particular time. Supply planning examines how that demand can be met using the available inventory, production resources, suppliers and distribution network. Execution is where we authorise and carry out activities such as buying components, producing goods and shipping orders. These responsibilities need to work together, but they do not have to produce identical numbers at every moment.

For this example, suppose there is no opening inventory, no inbound transfer and no firm customer order yet. The demand is fifteen hundred packs, while feasible output is twelve hundred. We can explain the difference clearly: three hundred packs are at risk. If we had two hundred sellable packs already at the right location, the calculation would look different. Supply might cover fourteen hundred, leaving one hundred short. But inventory has to be genuinely available for this market and period. Stock reserved for another customer or arriving after the promotion cannot be counted twice.

I would retain the ordinary forecast of one thousand and the estimated promotional uplift of five hundred separately. If the promotion is cancelled, we can remove the uplift without destroying the underlying estimate. Also preserve the assumptions behind it. For example, which stores participate, whether the retail price changes, how similar promotions performed and whether stockouts affected the historical figures. We may not know the exact uplift until the promotion happens. That uncertainty belongs in planning, not in an unlabelled adjustment of the production quantity.

There is a subtle trap when we review results later. Suppose we deliver twelve hundred packs, all stores sell out and the sales history records twelve hundred. If the original forecast was changed to twelve hundred because of limited production, the revised estimate appears perfectly accurate. But the company may have lost demand from customers who visited an empty shelf. Observed sales are not necessarily the demand we would have seen with sufficient stock. I would keep the original forecast, later revisions, actual sales and evidence of stockouts separately. We cannot measure the exact lost demand just from the difference between forecast and sales, but we can avoid treating the constrained sales history as an unquestioned forecast target.

SAP Integrated Business Planning, or IBP, provides planning capabilities that can support this type of supply-chain decision. In suitable configured planning processes, planners work with key figures such as forecasts, projected quantities and planned supply, and can evaluate alternative conditions. SAP describes [what-if analyses and scenarios]({{ page.source_links[1].url }}) for exploring alternatives without automatically changing operational data. The available scenario and release mechanisms depend on the planning area and application. A scenario is a place to investigate a possibility, not an instruction to the factory.

The planning team might compare several options. One is to obtain additional packaging capacity at Plant A, accepting an agreed cost or schedule change. Another is to move part of the quantity to a second plant if equipment, component availability, product quality, transport and timing allow it. A third is to negotiate a smaller promotion or a later delivery with the commercial owner. The commercially best choice might not be the one with the highest production volume, especially when the additional supply costs more than the expected contribution or arrives too late. Leave the original demand and the proposed decision visible even if the organisation ultimately revises its commercial commitment.

## Which quantity crosses into S/4HANA?
{: #architecture}

The architecture depends on the purpose of the interface. In SAP S/4HANA, a planned independent requirement, usually called a PIR, represents planned demand that is not directly tied to a particular customer order. It can be used as an input to demand management and material planning, depending on the planning strategy. It is not a production order, a customer promise or proof that a plant has available capacity.

{% include labs/solution-architecture.html %}

For our first pilot, the interface carries the approved commercial demand to S/4HANA as planned independent requirements. SAP's [IBP 2611 integration documentation for S/4HANA Cloud Public Edition]({{ page.source_links[2].url }}) describes the use of SAP Cloud Integration flows to transfer relevant data into IBP and return demand planning results as PIRs. A pilot should verify the exact supported package, direction, planning area, configured key figures, integration authorisations and relevant business process scope. An integration flow is a supported means of moving the selected data; it does not decide which planning figure the business should release.

If Plant A is responsible for all fifteen hundred packs, the approved PIR allocation for that plant and week is fifteen hundred. The capacity analysis shows twelve hundred feasible and three hundred unresolved. The planner can then examine the supply proposals and take the appropriate action. Material requirements planning, or MRP, calculates required supply based on planning inputs, stock, existing receipts and other relevant conditions. It can propose planned orders or procurement requirements. Do not assume that the existence of a planned order means the line has enough capacity or that it is authorised for execution. The configured planning and scheduling approach must address those questions.

A different company might choose to release an approved supply programme rather than a demand plan. In that case the quantity of twelve hundred could be appropriate at the production boundary. But the target would represent an agreed supply decision, not the original demand, and the supported integration contract would need to be designed accordingly. This architecture cannot simply change a PIR payload from fifteen hundred to twelve hundred and claim it has released the supply programme. The business meaning, target object, owner and acceptance test would be different.

I would define the data grain before designing the integration. A planning figure can be maintained at product, market, location and period level, while the target demand record might need a material, plant, requirements type, version and date. The target's actual keys and semantics depend on the selected SAP process. A mapping has to establish which source planning values correspond to which permitted target records. If the demand is maintained in packs and the target uses pieces, agree the conversion and rounding rules. If a marketing week spans two planning periods in the target, agree how to allocate it rather than accidentally duplicating the full value in each period.

When a product identifier or plant mapping is missing, place the affected release in a visible exception state. Do not invent a material or assign all demand to a default plant. Record the planning area, selected version, release identity, source snapshot boundary and mapping version. These are important for later reconciliation and for deciding what a repeat release is allowed to change.

## One promotion, two plants and one release
{: #release-the-plan}

<figure class="atlas-process-map" aria-labelledby="case-flow">
  <figcaption id="case-flow">Promotion P7 before any production order is released</figcaption>
  <ol class="atlas-process-map__steps">
    <li><strong>Sales</strong><span>1,500 packs</span><small>Keep the base of 1,000 and the promotional uplift of 500 separately.</small></li>
    <li><strong>Supply review</strong><span>1,200 feasible</span><small>Model the packaging limit. Record the missing 300 and name the buyer who will seek capacity.</small></li>
    <li><strong>Planning lead</strong><span>Approve version 3</span><small>Freeze the demand figure, week, unit and plant allocation. Keep the alternative private.</small></li>
    <li><strong>S/4HANA</strong><span>Read back demand</span><small>Reconcile requirements by plant and week. Review proposed supply against the capacity gap.</small></li>
  </ol>
</figure>

{% include labs/solution-choice.html %}

For a pilot, I would define an approved release manifest. It says that promotion P7, version three, contains fifteen hundred packs for a specified product, planning period and plant allocation. The business owner approves the demand figure. The planning lead authorises the version that can be transferred to the operational system. The integration service is allowed to deliver that selected release only, not all the hypothetical alternatives in the planning area.

Use the supported IBP and S/4HANA integration mechanism and verify how it creates, changes or replaces the relevant PIR records. There is a significant difference between sending a new desired requirement of thirteen hundred and sending a delta of minus two hundred. If we send a complete desired value to an interface that interprets it as an incremental change, we may increase demand every time we repeat the release. If the endpoint expects a change but we overwrite a broader scope, we may remove unrelated requirements. Verify the actual contract, including how zero quantities, deleted keys, inactive versions and previously released requirements are handled.

Now suppose the approved allocation changes. Plant B can produce two hundred packs in time. The new demand allocation is thirteen hundred at Plant A and two hundred at B. The total is still fifteen hundred. Assuming the old feasible output at A remains twelve hundred and B can deliver its two hundred, there is now capacity for fourteen hundred. The remaining shortage is one hundred. The second plant offers capacity, but it does not create additional commercial demand.

The interface must not simply send the new Plant B requirement and leave the old Plant A requirement unchanged. That would temporarily or permanently create seventeen hundred packs of demand. In the opposite direction, if it reduces A to thirteen hundred and fails to create B's two hundred, the operational system would contain only thirteen hundred. We do not want either incomplete state to be used for an uncontrolled planning or production release.

I would use an approved release identity, a precise scope and expected key-level values for both plants. When the integration mechanism cannot guarantee a single atomic change across them, record the incomplete release explicitly. Block the dependent operational release for the affected scope until the expected values are read back from the target. For recovery, compare the actual state to the desired version and apply the missing supported change under the agreed policy. Repeating a complete desired-state request is safe only if the endpoint and recovery procedure have been demonstrated to support it; a lost response may conceal an already applied change. Preserve version ordering too. An older delayed release should not overwrite the newer approved allocation.

Reconcile each relevant material, plant, planning period, unit and target requirement identity against the manifest. The total alone cannot reveal that both hundred-pack quantities arrived at the wrong plant or week. Also verify that earlier allocations that should be replaced or removed are no longer active. If a system retains earlier planning versions for history, distinguish them from the version actually used by the planning run. Keep a traceable business owner for exceptions rather than treating every mismatch as a retryable technical fault.

## A second plant offers 200 packs
{: #rehearsal}

A meaningful pilot should repeat the promotion case under changed conditions. Begin with the first approved version and confirm fifteen hundred packs of demand at Plant A. Change the plan to thirteen hundred at A and two hundred at B. Introduce a failure in each of the two legs separately. Confirm the system recognises an incomplete release, detects both overstatement and understatement, and does not allow the affected execution process to proceed as though reconciliation had succeeded. Resolve the missing changes and prove the final values by reading the relevant target records. This is more valuable than a demonstration where every integration message arrives on time.

One more test is important. Imagine a customer places an actual order for three hundred packs against the forecast. If the planning strategy is intended to consume that forecast with matching sales orders, the remaining forecast should reduce under the configured consumption rules. In a simplified same-period example, three hundred of the original fifteen hundred becomes firm order demand and twelve hundred remains as forecast demand. The relevant total is still fifteen hundred, rather than eighteen hundred. SAP's [Planning with Final Assembly strategy forty documentation]({{ page.source_links[4].url }}) provides a relevant Public Edition example. The actual consumption is determined by the material's planning strategy, requirements types, dates, periods and applicable configuration. Do not impose the simplified formula on every strategy.

If the order is for a different material or a date outside the permitted consumption window, the forecast may not be consumed in the same way. Make the test case explicit and read back the actual relevant requirements and planning result. An additional customer order can require genuinely additional supply. It is not always a duplicate merely because the commercial forecast already exists.

Finally, the customer commitment is a separate operation. When the retailer asks for a confirmed delivery quantity, check the supported availability and confirmation process under the agreed rules. The planner's fifteen hundred packs of demand and fourteen hundred packs of feasible supply do not independently prove that a particular customer's order can be confirmed for fourteen hundred. Other orders, allocations and timing may affect the result. I would keep the remaining one hundred in the supply exception list, and make sure the commercial and production owners agree on the next decision.

The memory cue is demand, supply, release, execution. Demand tells us what the market may need. Supply tells us what we can currently provide. Release identifies which agreed planning version goes to an operational boundary. Execution is the authorised business work that follows. An architect who preserves those four meanings can explain a shortage, diagnose an incomplete interface update and defend why the plant receives a particular number. That is much more useful than simply knowing how to copy a key figure from one SAP system to another.


## After listening: reconcile an approved planning release

Prepare one product, a single promotion, one planning week and two plants. Keep demand and supply capability separate. The test assumes packs in all records, no other firm orders at the start, no opening or inbound stock in the central case, and a selected consumption policy for the same matching bucket. For the extra-stock illustration, assume the stock is timely, unreserved and available for the complete planning scope. The manifest is a small desired-state contract, not an SAP API payload.

Save the following as `planning_release.py` and run `python3 planning_release.py`.

```python
from dataclasses import dataclass, replace

@dataclass(frozen=True)
class Plan:
    promotion: str
    version: int
    material: str
    week: str
    unit: str
    base: int
    uplift: int
    allocation: tuple
    capacity: tuple
    approved: bool

v3 = Plan("P7", 3, "P100", "W1", "PACK", 1000, 500,
          (("A", 1500),), (("A", 1200),), True)
v4 = replace(v3, version=4, allocation=(("A", 1300), ("B", 200)),
             capacity=(("A", 1200), ("B", 200)))

def demand(p):
    return p.base + p.uplift

def shortage(p, opening=0):
    # Only timely, unreserved stock eligible for this whole scope.
    usable = sum(min(q, dict(p.capacity).get(plant, 0)) for plant, q in p.allocation)
    return max(0, demand(p) - usable - opening)

def manifest(p, current_version):
    if not p.approved or p.version < current_version:
        return None
    if len(dict(p.allocation)) != len(p.allocation):
        return None
    if any(q <= 0 for _, q in p.allocation) or sum(q for _, q in p.allocation) != demand(p):
        return None
    return {(p.promotion, p.material, plant, p.week, p.unit): q for plant, q in p.allocation}

def compare(expected, observed):
    # Observed contains only active records in the reconciled release scope.
    if expected is None:
        return "hold unapproved release"
    if len(observed) != len(dict(observed)):
        return "hold duplicate target"
    actual = dict(observed)
    if set(actual) != set(expected):
        return "hold scope mismatch"
    if actual != expected:
        return "hold quantity mismatch"
    return "eligible for operational review"

def demand_after_consumption(forecast, firm, eligible):
    # Same bucket, matching demand and declared consumption strategy only.
    consumed = min(forecast, firm) if eligible else 0
    return forecast - consumed, firm, forecast - consumed + firm

assert demand(v3) == 1500
assert shortage(v3) == 300
assert shortage(v3, 200) == 100
assert demand(v4) == 1500
assert shortage(v4) == 100
assert manifest(replace(v4, approved=False), 3) is None
assert manifest(v3, 4) is None
assert manifest(replace(v4, allocation=(("A", 1200), ("B", 200))), 3) is None
assert manifest(replace(v4, allocation=(("A", 1300), ("A", 200))), 3) is None
assert manifest(replace(v4, allocation=(("A", 1600), ("B", -100))), 3) is None
m3, m4 = manifest(v3, 3), manifest(v4, 3)
a = ("P7", "P100", "A", "W1", "PACK")
b = ("P7", "P100", "B", "W1", "PACK")
assert m3 == {a: 1500}
assert m4 == {a: 1300, b: 200}
assert compare(m4, [(a, 1500), (b, 200)]) == "hold quantity mismatch"
assert compare(m4, [(a, 1300)]) == "hold scope mismatch"
assert compare(m4, [(a, 1300), (b, 200)]) == "eligible for operational review"
assert compare(m4, [(a, 200), (b, 1300)]) == "hold quantity mismatch"
assert compare(m4, [(a, 1300), (b[:-2] + ("W2", "PACK"), 200)]) == "hold scope mismatch"
assert compare(m4, [(a, 1300), (b[:-1] + ("PIECE",), 200)]) == "hold scope mismatch"
assert compare(m4, [(a, 1300), (b, 200), (b, 200)]) == "hold duplicate target"
assert compare(m4, [(a, 1300), (b, 200), (("P7", "P100", "C", "W1", "PACK"), 1)]) == "hold scope mismatch"
assert compare(None, []) == "hold unapproved release"
assert demand_after_consumption(1500, 300, True) == (1200, 300, 1500)
assert demand_after_consumption(1500, 300, False) == (1500, 300, 1800)
assert demand_after_consumption(1500, 1700, True) == (0, 1700, 1700)
print("24 illustrative planning release checks passed")
```

Expected: 24 illustrative planning release checks passed. The commercial forecast remains 1,500, with a shortage of 300 in the first case and 100 after Plant B adds 200 timely packs. Both incomplete and excessive target releases are blocked, as are the right total in the wrong plants, weeks or units, duplicate active records and an older or unapproved release. With the declared matching-consumption rule, an order for 300 leaves 1,200 residual planned demand; 1,500 + 300 would double count that quantity. Seven deliberately faulty variants failed the checks.

In this exercise, eligibility means the scoped manifest matches the observed active records, not permission to release production. It does not call IBP, S/4HANA, real planning algorithms or production scheduling. The selected SAP requirement keys, actual consumption behaviour, transaction boundaries, recovery after a partial update, concurrent edits, planning authorisations and availability confirmations need verification in the real configured test landscape.

## Update log

- 25 December 2026: Expanded the spoken promotion planning study on demand versus feasible supply, approved PIR release, two-plant reconciliation, consumption and customer confirmation. Added 24 locally executed illustrative checks.
