---
layout: solution-study
breadcrumb_label: Network stock dashboard
study_sections:
  - id: stock-definition
    label: What counts
  - id: architecture
    label: Systems and ownership
  - id: cutoff
    label: Data flow
    exercise: true
  - id: late-receipt
    label: Late corrections
  - id: study-title
    label: Practice questions
title: "Can a Power BI stock report keep up with SAP transfers?"
description: "Plan an inventory reporting platform with Microsoft Fabric, Power BI and SAP S/4HANA. Trace a transfer through mismatched refreshes and a failed data load."
permalink: /labs/solution-architecture-bytes/stock-analytics/
author: Dzmitryi Kharlanau
content_model: architecture
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_modified_at: '2026-12-28'
last_reviewed: '2026-12-16'
review_method: Agent review of the public evidence and product scope. The scenario and size are illustrative. No client delivery or tenant test is claimed.
search_intent: "Microsoft Fabric inventory reporting with SAP S/4HANA, Power BI design and pilot size"
career_impact: mapped
career_skills:
  - integration-observability
  - logistics-inventory
tags: [enterprise-architecture, sap-s4hana, solution-design, integration]
hide_global_cta: true
structured_data:
  type: TechArticle
market_signal:
  date: "2026-12-09"
  organisation: "Unilever"
  kind: "Hiring brief"
  finding: "An Italian planning team needs to balance stock and packaging capacity across warehouses and external partners."
  question: "How can a planner tell whether 40 cartons are in transit or counted at both sites?"
source_links:
  - title: "Unilever · Stock Balancing and Repacking Planning Specialist, Italy"
    url: https://careers.unilever.com/en/job/rome/stock-balancing-and-repacking-planning-specialist-italy/34155/104384187072
  - title: "Microsoft Fabric · OData connector capabilities"
    url: https://learn.microsoft.com/en-us/fabric/data-factory/connector-odata-overview
  - title: "Microsoft Fabric · How Direct Lake works"
    url: https://learn.microsoft.com/fabric/fundamentals/direct-lake-how-it-works
  - title: "South West London ICB · Technology Enablement contract details"
    url: https://www.find-tender.service.gov.uk/Notice/012646-2026
  - title: SAP Help · Stock Transport Order with Delivery via Shipping
    url: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/2d95c3180a974e0aad07556ee4d28e94/f960b6531de6b64ce10000000a174cb4.html
related:
  - /labs/solution-architecture-bytes/supply-planning/
  - /labs/solution-architecture-bytes/migration-reconciliation/
# ai-discovery-managed:start
primary_topic: "sap-architecture-decisions"
ai_sidecar: "/ai/pages/labs--solution-architecture-bytes--stock-analytics.json"
entity_mentions:
  - "sap-s4hana"
  - "sap-integration"
semantic_links:
  - type: "parent_context"
    title: "Solution Architecture Bytes — enterprise solution studies"
    url: "/labs/solution-architecture-bytes/"
  - type: "related_topic"
    title: "From a promotion forecast in SAP IBP to a plant plan"
    url: "/labs/solution-architecture-bytes/supply-planning/"
  - type: "related_topic"
    title: "Migration reconciliation: prove the load before cutover"
    url: "/labs/solution-architecture-bytes/migration-reconciliation/"
# ai-discovery-managed:end
---
# Can a Power BI stock report keep up with SAP transfers?

{% include labs/solution-byline.html %}

The principle for reporting stock across several locations is to establish what the quantity means and which point in time it represents before adding it to another quantity. A dashboard can refresh every minute and still produce a wrong balance if the underlying observations describe different stages of the same movement.
{: .journal-lead}

Imagine a distributor that owns one hundred cartons in warehouse A. An external packing partner, warehouse B, has none. Forty cartons leave A at twenty past nine in the morning and arrive at B at eleven. No purchase, sale or confirmed loss has taken place during that transfer. The company still owns one hundred cartons under the agreed assumptions. But at eleven the dashboard suddenly displays one hundred and forty. A's most recent extract says one hundred. The partner's most recent receipt says forty. Every individual record looks plausible. The error is in the way we bring them together.

A [public planning role at Unilever]({{ page.source_links[0].url }}) was a reference for stock balancing and work with external repackers. A [South West London contract notice]({{ page.source_links[3].url }}) provides a separate example of ambitious reporting targets that need to be demonstrated rather than assumed. The two warehouses, transfer and quantities in our case are an architecture exercise, not claims about either organisation's systems.

## Draw the journey before choosing the refresh rate
{: #stock-definition}

Start with a surprisingly difficult question: what do we mean by stock? The warehouse supervisor may want to know how many cartons are physically present and available for picking. The planner wants to know how many the network can expect to have, including goods travelling between locations. Finance needs to know which legal entity owns the goods, when accounting events happened and how the material is valued. Those are not necessarily the same balances.

For the transfer in our example, the distributor retains ownership throughout the journey. At nine in the morning, A has one hundred cartons and B has none. After dispatch, the physical balance at A is sixty, and forty are in transit. After receipt, sixty are at A and forty at B. The physical site total is only sixty during the journey, but the quantity accounted for across the entire network is still one hundred.

In SAP, inventory movements such as goods issue and goods receipt can be represented through different stock transfer procedures. SAP Help's [Stock Transport Order with Delivery via Shipping]({{ page.source_links[4].url }}) explains how the receiving plant's stock in transit is used in the documented scenario before receipt. Verify the actual process, movement types, stock categories, valuation and organisational boundaries in your selected deployment. A transfer between legal entities might have different accounting and ownership implications. We should not generalise our internal network quantity rule to every possible STO process.

First, give the reporting measure a declared grain. A row may represent a material, batch, plant, storage location, stock type, legal owner and unit of measure at a particular time. The exact key depends on the business question. A partner's warehouse location must be mapped to the appropriate business identity. If the source reports stock in cartons and the partner reports individual pieces, use an approved conversion that is valid for the product and relevant version. Summing the two numbers without a matching unit produces a meaningless result, even when the timestamps match.

Another distinction is availability. Forty cartons travelling to B are not physically available for immediate picking at B. Forty cartons received at B may then require a quality check or be reserved for an existing order. The network balance is useful for planning, but it is not a promise to a customer. Order confirmation belongs in the appropriate S/4HANA availability process. Label the analytical measure so that its limits are clear. That prevents someone using a beautifully rendered report as an unofficial replacement for an operational control.

## Which balance is safe to publish?
{: #architecture}

The architecture needs separate responsibilities for source acquisition, retained data, reconciliation and report publication. SAP provides the authoritative stock and material movement evidence for the relevant source process. The external packing partner provides its agreed receipt and correction records. The integration layer collects those records through supported interfaces. The analytical platform retains the original input and derives a scoped, reconciled balance. Power BI presents that balance and its freshness to the appropriate audience.

{% include labs/solution-architecture.html %}

Start the pilot with one product, two locations and one transfer workflow. Verify the source's available stock extract and movement evidence. For the partner, define a contract that includes the partner identity, transfer reference and line, material or product mapping, quantity and unit, event time, revision and whether the record is a confirmation or a correction. File delivery alone is not a business receipt. An empty file is not necessarily proof of zero stock.

For the SAP side, an OData service may be a suitable acquisition route if the exact deployed interface exposes the required data at the correct grain and supports a reproducible extraction. Microsoft documents the [Fabric Data Factory OData connector]({{ page.source_links[1].url }}). Before choosing it, verify the authentication options, supported endpoint and network route, paging behaviour, data types, filters, retrieval limits and whether the source offers a reliable way to establish incremental completeness. A connector being available does not mean every SAP OData endpoint supplies a transactionally consistent multi-page snapshot or a usable change feed. Test the actual service.

An alternative is a supported scheduled export placed in a controlled landing area with a manifest. A manifest records the scope, data boundary, expected files and their identities. It can help make completeness and reprocessing more explicit. The cost may be more batch latency and management of files. For a small reporting need, a direct supported SAP report or a single-source extract with appropriate controls may be simpler than a new data platform. I would choose Fabric when there is a justified need to combine, retain and transform data across sources, not simply because we want an attractive chart.

In a lakehouse, a common design separates original acquired data from cleaned and reconciled business data. Store the received batches with their source reference, extract time, data coverage boundary and version. Preserve the difference between the time a movement happened, the time it was recorded in the source, and when the analytical platform received it. A warehouse might record an event at eleven and transmit the file at noon. The time on the file does not tell us that the observation represents noon.

We need a common cutoff for publication. Suppose our report promises a complete balance through eleven. We must establish that the relevant source records are available for the scope and that their coverage is sufficient through that cutoff. A source's most recent successful connection is not evidence that its records are complete. If the SAP extract covers only the period through nine, we cannot treat eleven as a complete common boundary just because the partner sent a fresh file. The acquisition contract must tell us what completeness means and whether a source provides a consistent snapshot, a complete sequence or another verifiable position.

## Where 140 comes from
{: #cutoff}

<figure class="atlas-process-map" aria-labelledby="case-flow">
  <figcaption id="case-flow">The same 40 cartons appear at both sites in a mixed snapshot</figcaption>
  <ol class="atlas-process-map__steps">
    <li><strong>Warehouse A</strong><span>09:00 · 100</span><small>The last available extract predates the loading of the van.</small></li>
    <li><strong>Transfer T8</strong><span>09:20 · 40 leave</span><small>The dispatch exists in SAP but its extract is late.</small></li>
    <li><strong>Partner B</strong><span>11:00 · 40 arrive</span><small>The receipt file reaches the lakehouse first. Simply summing both snapshots would give 140.</small></li>
    <li><strong>Published balance</strong><span>60 + 40 = 100</span><small>Wait for the dispatch evidence. Publish the aligned balance with a common cutoff.</small></li>
  </ol>
</figure>

{% include labs/solution-choice.html %}

Let's trace the calculation more carefully. The last available SAP extract was made before the forty cartons left A. The partner's receipt message arrives at the analytical platform before the corresponding dispatch evidence. If we sum the latest balance or derived quantity for each site independently, we add the forty at B to one hundred at A. This is how one hundred and forty appears without a single carton being manufactured or purchased.

A reconciled presentation can be built using a verified opening snapshot and movements after that boundary, or compatible snapshots that include appropriate transit information. Do not sum a stock snapshot with movements that are already included in it. For our exercise, use a verified opening balance of one hundred and a defined set of movements from that point onward. Match each transfer to its confirmed dispatch and receipt observations up to the requested cutoff. The exact movement identity must include the relevant source, document and line, with appropriate references to the transfer and revision. Repeated delivery of an identical observation must not repeat the quantity effect.

At ten, if all sources are known to be complete through ten, the report can show sixty at A and forty in transit. At eleven, after the confirmed receipt, it should show sixty at A and forty at B. If the necessary dispatch evidence is missing, a receiving observation alone cannot prove the full network position. Keep the last complete version published and show the late source. A partial view may be useful for internal investigation, clearly identified as incomplete. It should not replace the authoritative analytical balance with a total that appears reconciled.

Publication is a separate action after loading. A failed acquisition might leave a table empty, or a transformation could write only one location before failing. Never make the missing location look like zero. Build the complete candidate version in a controlled staging area. Verify scope, units, movements and control totals before publishing the accepted version. If the report has several related tables, it must use one compatible publication version rather than accidentally combining a newer movement table with an older balance table.

Power BI is the semantic and presentation layer, not the source of inventory truth. Its semantic model defines relationships and measures that business users query. With Import mode, the model maintains an imported copy that is refreshed according to the configured process. Direct Lake can query suitable Fabric data with framing metadata that determines the relevant underlying table versions. Microsoft describes [Direct Lake framing and refresh behaviour]({{ page.source_links[2].url }}). Direct Lake may reduce some analytical refresh work, but it does not establish a valid common business cutoff between independent upstream systems. Manage the publication boundary independently and verify how the chosen semantic model exposes only the intended compatible dataset. If automatic framing exposes intermediate writes, design a controlled publish mechanism and test it rather than assuming all related tables advance atomically.

For a small network, compare a simple scheduled Import model with a reconciled data platform using Direct Lake. Estimate data volumes, freshness requirements, capacity, support cost, security and failure recovery. If the partner sends reliable hourly data, a report refreshed every ten seconds may be of little practical value. The target should describe the maximum age of the last complete business balance and how users discover a delayed source. Measure it from the actual source boundary through the published report, not from the time the visual was refreshed.

## What if only 38 arrive?
{: #late-receipt}

At noon the partner explains that the original receipt of forty was incorrect: only thirty-eight cartons were counted. This is a correction to the earlier observation. It is not an additional receipt of thirty-eight. We must be able to identify the observation being revised, retain the old version and derive the updated view.

For the updated report, sixty remain at A and thirty-eight are confirmed at B. The difference of two needs investigation. Perhaps they remain in transit, perhaps the receiving count is wrong, or perhaps there was a loss. The analytical application should preserve the two as an unresolved quantity associated with the transfer, not silently add them to available stock or write them off. Finance and the accountable operational owner decide the confirmed business and accounting treatment. The earlier balance of one hundred was the published interpretation of the evidence available then. Preserve that version, so a planner who acted at eleven thirty can later explain the decision.

This introduces two useful clocks in the analytical history. One is the business-effective time of the receipt. The other is the time the correction became known to the reporting system. We might reconstruct a corrected historical balance for eleven using evidence received at noon, while also retaining what the report actually showed at eleven thirty. Both views are useful and answer different questions. A report needs to identify which view and publication version it is presenting.

There is a small but important trap when we implement this design. A revision number helps us determine the current value, but it does not tell us whether every copy of that revision agrees. Consider three deliveries of the partner's receipt. The first says forty cartons. The second corrects the count to thirty-eight. The third comes from a delayed file and claims that the first revision actually said thirty-nine. It uses the same receipt reference and the same first revision number.

We cannot resolve that disagreement simply by selecting revision two. A source has given us two different statements under one identity. If the program looks only at the most recent revision it has seen, the result may depend on which file arrived first. That is an uncomfortable property for a reconciliation process. Run the same files in a different order and the balance might either be accepted or rejected.

I would separate two jobs in the transformation. The evidence store checks all known copies of an observation before they can become part of an accepted balance. For this purpose, the keys are source, receipt identity and revision. A second copy of the first revision with exactly the same business content is a retry. Two copies with different quantities are a conflict. The store keeps both arrivals for investigation, but a repeat arrival does not change when the underlying warehouse event happened. Only after those checks does the calculation layer choose the highest revision known at the agreed knowledge time. That layer is responsible for making the balance, not for deciding which version of a disputed record to believe.

The distinction matters when a correction appears to change the event time itself. The report for eleven must not include a receipt that really occurred at eleven thirty. Our small pilot permits quantity corrections to a particular receipt, but it fixes the receipt's effective time. If the partner sends a new revision with a different effective time, we stop and ask for the source's explicit reversal or correction procedure. A broader contract could support time corrections, but then it must replace the entire old observation and recalculate the affected historical period. Filtering delivery records by eleven before recognising their revisions can leave the old receipt in a report where it no longer belongs.

Notice that the earlier report is still a different question. At eleven thirty, if the contradictory file is not yet known, we can reproduce the previously accepted balance from the evidence and source coverage available at that earlier point. At noon, with a new conflict, the candidate is blocked. Neither a faster Power BI refresh nor a more expensive capacity can decide that conflict. A reconciled data version carries its business cutoff, knowledge boundary, source coverage evidence and the selected business records. If a publication is blocked, keep the previously accepted version and expose the reason. A planner should see the date of that version instead of mistaking a green refresh indicator for a fresh, trusted stock position.

Finally, test the actual consumer boundary. A partner's account should only see the permitted site and records. The organisation's planner may be authorised to see the network view. Apply the relevant security in the data access and semantic model layers, and verify report sharing, export behaviour, cached data, direct access paths and permission changes for the chosen platform. A hidden visual filter is not an access control. If the partner can reach the underlying dataset through another permitted route, a restricted dashboard alone will not protect the records.

Before agreeing a publication schedule, rehearse the delayed dispatch and duplicate receipt. Then try an incorrect unit, a partial load, a missing source and a corrected receipt. Confirm that control totals agree at the right grain as well as at network level. Keep the last complete version on failure, with its timestamp clearly visible. Measure actual freshness and query performance using the selected data platform and capacity before claiming that it can meet a service objective.

The memory cue is scope, time, movement and version. Establish which stock counts, align the evidence at the agreed cutoff, follow each movement only once, and preserve the published version and its corrections. If the numbers look wrong, those four questions often reveal the problem before anyone starts counting the warehouse again.


## After listening: reconcile one transfer at a declared cutoff

Prepare one product, one transfer, two locations and a verified opening balance. Use one unit (cartons). The source coverage values in the fixture are supplied by a separately established acquisition contract: the latest event or the time a connection ran is not a valid substitute. The times are ordered same-day clock labels for this example, not arithmetic durations. Coverage must have been established by the supplied knowledge boundary; the fixture does not derive it. A receipt revision replaces the quantity of a full observation, not an additional movement. The effective time and source identity are fixed for each event in this particular contract. A later revision with a different event time is rejected, rather than silently filtered out.

Save the following as `stock_cutoff.py` and run `python3 stock_cutoff.py`.

```python
from dataclasses import dataclass, replace

@dataclass(frozen=True)
class Movement:
    source: str
    event_id: str
    revision: int
    transfer: str
    material: str
    unit: str
    kind: str
    quantity: int
    occurred: int
    known: int

dispatch = Movement("SAP", "D8", 1, "T8", "P1", "CARTON", "dispatch", 40, 920, 1130)
receipt = Movement("partner", "R8", 1, "T8", "P1", "CARTON", "receipt", 40, 1100, 1105)
correction = replace(receipt, revision=2, quantity=38, known=1200)
# The example has one verified opening (A=100, B=0) and one transfer.
# Source coverage is supplied by a separately verified acquisition contract.
def balance(events, coverage, cutoff, knowledge_time):
    if set(coverage) != {"SAP", "partner"} or any(v < cutoff for v in coverage.values()):
        return "incomplete", None
    if knowledge_time < cutoff:
        return "incomplete", None
    revisions = {}
    identities = {}
    for e in events:
        if e.known > knowledge_time:
            continue
        if (e.known < e.occurred or type(e.quantity) is not int or e.quantity < 0
                or type(e.revision) is not int or e.revision < 1):
            return "conflict", None
        if (e.transfer, e.material, e.unit) != ("T8", "P1", "CARTON"):
            return "scope mismatch", None
        if (e.source, e.kind) not in {("SAP", "dispatch"), ("partner", "receipt")}:
            return "scope mismatch", None
        key = (e.source, e.event_id)
        # This contract permits quantity corrections, not effective-time changes.
        if key in identities and identities[key] != e.occurred:
            return "conflict", None
        identities[key] = e.occurred
        version_key = (*key, e.revision)
        if version_key in revisions:
            prior = revisions[version_key]
            if replace(e, known=prior.known) != prior:
                return "conflict", None
            continue
        revisions[version_key] = e
    chosen = {}
    for e in revisions.values():
        if e.occurred > cutoff:
            continue
        key = (e.source, e.event_id)
        if key not in chosen or e.revision > chosen[key].revision:
            chosen[key] = e
    ds = [e for e in chosen.values() if e.kind == "dispatch"]
    rs = [e for e in chosen.values() if e.kind == "receipt"]
    if len(ds) > 1 or len(rs) > 1:
        return "conflict", None
    if rs and not ds:
        return "incomplete", None
    sent = ds[0].quantity if ds else 0
    received = rs[0].quantity if rs else 0
    if sent > 100 or received > sent or (rs and rs[0].occurred < ds[0].occurred):
        return "conflict", None
    unresolved = sent - received if rs else 0
    in_transit = sent if not rs else 0
    result = (100 - sent, received, in_transit, unresolved)
    return "complete", result

def publish(previous, candidate):
    return candidate[1] if candidate[0] == "complete" else previous

assert balance([], {"SAP":900,"partner":900}, 900, 900) == ("complete", (100,0,0,0))
assert balance([dispatch], {"SAP":1000,"partner":1000},1000,1130) == ("complete",(60,0,40,0))
assert balance([dispatch,receipt], {"SAP":900,"partner":1100},1100,1105) == ("incomplete",None)
assert balance([receipt], {"SAP":1100,"partner":1100},1100,1105) == ("incomplete",None)
assert balance([dispatch,receipt], {"SAP":1100,"partner":1100},1100,1130) == ("complete",(60,40,0,0))
assert balance([dispatch,receipt,replace(receipt,known=1110)], {"SAP":1100,"partner":1100},1100,1130) == ("complete",(60,40,0,0))
assert balance([dispatch,receipt,correction], {"SAP":1100,"partner":1100},1100,1130) == ("complete",(60,40,0,0))
assert balance([dispatch,receipt,correction], {"SAP":1100,"partner":1100},1100,1200) == ("complete",(60,38,0,2))
assert balance([correction,receipt,dispatch], {"SAP":1100,"partner":1100},1100,1200) == ("complete",(60,38,0,2))
assert balance([dispatch,receipt,replace(receipt,quantity=38)], {"SAP":1100,"partner":1100},1100,1130) == ("conflict",None)
assert balance([dispatch,replace(receipt,event_id="R9",quantity=41)], {"SAP":1100,"partner":1100},1100,1130) == ("conflict",None)
assert balance([dispatch,receipt,replace(receipt,event_id="R10")], {"SAP":1100,"partner":1100},1100,1130) == ("conflict",None)
assert balance([dispatch,replace(receipt,unit="PIECE")], {"SAP":1100,"partner":1100},1100,1130) == ("scope mismatch",None)
assert balance([dispatch,replace(receipt,material="P2")], {"SAP":1100,"partner":1100},1100,1130) == ("scope mismatch",None)
assert balance([dispatch,replace(receipt,transfer="T9")], {"SAP":1100,"partner":1100},1100,1130) == ("scope mismatch",None)
assert balance([dispatch,replace(receipt,source="SAP")], {"SAP":1100,"partner":1100},1100,1130) == ("scope mismatch",None)
assert balance([dispatch,replace(receipt,occurred=910)], {"SAP":1100,"partner":1100},1100,1130) == ("conflict",None)
assert balance([replace(dispatch,quantity=101)], {"SAP":1100,"partner":1100},1100,1130) == ("conflict",None)
assert balance([dispatch,receipt], {"SAP":1100},1100,1130) == ("incomplete",None)
assert balance([dispatch,receipt], {"SAP":1100,"partner":1100},1100,1059) == ("incomplete",None)
assert publish((100,0,0,0),("incomplete",None)) == (100,0,0,0)
assert publish((100,0,0,0),("complete",(60,40,0,0))) == (60,40,0,0)
assert sum(balance([dispatch,receipt,correction], {"SAP":1100,"partner":1100},1100,1200)[1]) == 100
assert 100 + receipt.quantity == 140
# A later revision must not hide contradictory evidence at an older revision.
from itertools import permutations
conflicting_old = replace(receipt, quantity=39, known=1140)
exact_retry = replace(receipt, known=1140)
moved_cutoff = replace(correction, occurred=1130)
coverage = {"SAP":1100, "partner":1100}
prior_view = ("complete",(60,40,0,0))
corrected = ("complete",(60,38,0,2))
assert balance([dispatch,receipt,correction,conflicting_old],coverage,1100,1130) == prior_view
for order in permutations([dispatch,receipt,correction,conflicting_old]):
    assert balance(order,coverage,1100,1200) == ("conflict",None)
for order in permutations([dispatch,receipt,correction,exact_retry]):
    assert balance(order,coverage,1100,1200) == corrected
for order in permutations([dispatch,receipt,moved_cutoff]):
    assert balance(order,coverage,1100,1200) == ("conflict",None)
assert balance([dispatch,receipt,moved_cutoff],coverage,1100,1130) == prior_view
assert balance([dispatch,receipt,replace(correction,revision=0)],coverage,1100,1200) == ("conflict",None)
assert balance([dispatch,receipt,replace(correction,revision=True)],coverage,1100,1200) == ("conflict",None)
assert balance([dispatch,receipt,replace(correction,quantity=38.0)],coverage,1100,1200) == ("conflict",None)
assert balance([dispatch,receipt,replace(correction,quantity=True)],coverage,1100,1200) == ("conflict",None)
assert balance([dispatch,receipt,replace(correction,known=1050)],coverage,1100,1200) == ("conflict",None)
assert publish(prior_view[1],balance([dispatch,receipt,correction,conflicting_old],coverage,1100,1200)) == prior_view[1]
assert balance([dispatch,receipt],{"SAP":1059,"partner":1100},1100,1200) == ("incomplete",None)
print("24 original examples and 63 additional revision-history checks passed")
```

Expected: 24 original examples and 63 additional revision-history checks passed. A mixed snapshot could display 140 cartons. A verified opening balance plus the confirmed dispatch and receipt gives 60 at A and 40 at B. The correction to 38 at B leaves 2 unresolved, not 2 additional available cartons. The publication based on evidence known at 11:30 continues to show the earlier receipt. The revised view after noon uses the later evidence. Every permutation of the same four deliveries with a contradictory original revision blocks the candidate, and every permutation with an exact retry yields the same corrected balance. A changed event time is not part of this quantity-correction contract. Missing coverage, mismatched unit or transfer scope, conflicting revisions and incomplete target movements prevent publication. The original 24 checks remain in the exercise.

This is a small sequential model, not an implementation of SAP stock accounting, Fabric Data Factory, Delta table transactions, Direct Lake framing or Power BI security. Validate the source feed's real coverage, replenishment and returns, reversal and correction semantics, partner access, actual data pipelines and semantic model against the agreed test environment before using the report for operational decisions.

## Update log

- 28 December 2026: Clarified immutable receipt identity, quantity revisions, historical knowledge boundaries and how to prevent order-dependent reconciliation. Preserved all 24 original example checks and added 63 revision-history checks.
- 25 December 2026: Expanded the spoken stock analytics study on business scope, common cutoff, complete publication, late corrections, Import versus Direct Lake and access checks. Added 24 locally executed illustrative checks.
