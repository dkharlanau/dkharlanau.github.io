---
layout: solution-study
breadcrumb_label: Process mining for stalled orders
study_sections:
- id: problem
  label: The event model
- id: architecture
  label: Systems and ownership
- id: walkthrough
  label: Split shipment rehearsal
  exercise: true
- id: pilot-test
  label: Failure tests
- id: study-title
  label: Practice questions
title: Finding stalled orders with process mining and SQL
description: Reconstruct orders across warehouse and service records, compare with a SQL baseline, and test
  whether one automated handoff actually saves work.
permalink: /labs/solution-architecture-bytes/order-process-mining/
author: Dzmitryi Kharlanau
content_model: architecture
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_modified_at: '2026-12-24'
last_reviewed: '2026-12-21'
review_method: Agent review of public sources and the proposed design. The scenario and pilot size are illustrative.
  The failure examples and acceptance criteria are proposed for a future pilot.
search_intent: Finding stalled orders with process mining and SQL architecture, alternatives, failure tests
  and pilot size
career_impact: mapped
career_skills:
- ai-business-value
- integration-observability
tags:
- enterprise-architecture
- solution-design
- distributed-systems
- event-driven
hide_global_cta: true
structured_data:
  type: TechArticle
market_signal:
  date: '2026-12-16'
  organisation: MOL Group
  kind: Vendor case study reviewed
  finding: Celonis describes MOL Group examining downstream sales and order processing using process and task
    mining.
  question: Which missed handoff can be automated once teams agree how to reconstruct a split order?
source_links:
- title: Celonis · MOL Group order-to-cash process mining
  url: https://www.celonis.com/solutions/stories/mol-order-to-cash
- title: Microsoft · Process mining data requirements
  url: https://learn.microsoft.com/en-us/power-automate/process-mining-processes-and-data
- title: OCEL 2.0 · Object-centric event log specification
  url: https://www.ocel-standard.org/specification/overview/
related:
- /labs/solution-architecture-bytes/field-installation-orchestration/
- /labs/solution-architecture-bytes/processor-settlement/
# ai-discovery-managed:start
primary_topic: "solution-architecture"
ai_sidecar: "/ai/pages/labs--solution-architecture-bytes--order-process-mining.json"
semantic_links:
  - type: "parent_context"
    title: "Solution Architecture Bytes — enterprise solution studies"
    url: "/labs/solution-architecture-bytes/"
  - type: "related_topic"
    title: "Orchestrating field installations with Salesforce and Camunda"
    url: "/labs/solution-architecture-bytes/field-installation-orchestration/"
  - type: "related_topic"
    title: "Reconciling payouts across payment processors and a bank"
    url: "/labs/solution-architecture-bytes/processor-settlement/"
# ai-discovery-managed:end
---
# Finding stalled orders with process mining and SQL

{% include labs/solution-byline.html %}

Before automating a slow process, establish which business object is waiting, for what reason, and what evidence tells us when the wait began. A process map can make a problem visible. It cannot repair a missing event or prove that a particular person caused a delay.
{: .journal-lead}

Consider order O92. The customer ordered twelve items. The sales application says the order is shipped, the warehouse shows one part still awaiting collection, and support has reopened a customer case. A manager asks the architecture team to automate the delays. The trouble is that each team sees a different unit of work. Sales sees one order. The warehouse sees two shipments. Support sees a case with several activities.

If we build a dashboard that joins everything through the order number, the result could show a convincing bottleneck that does not exist. It could also hide a genuine delay by counting the first shipment as proof that the whole order has left the warehouse.

[Celonis's MOL Group case study]({{ page.source_links[0].url }}) describes using process and task mining in order processing to identify variants and operational rework. It is a vendor account of that organisation's work, not proof that another warehouse will get the same results. I would use that as a research signal and ask a smaller question: can we reconstruct an order's delivery history well enough to design one useful intervention?

## Choose the unit before computing a delay
{: #problem}

Process mining begins with events. An event is a recorded occurrence, such as an order acceptance, a planned collection, a confirmed pickup, or the creation of an exception task. Unlike a current status, an event lets us reconstruct what happened over time. If a system only says that an order is shipped today, that does not tell us how long it remained blocked yesterday. We need the relevant historical observations.

A traditional case-based process-mining tool groups events under one case identifier. [Microsoft's process-mining data requirements]({{ page.source_links[1].url }}) explain the need for a case identifier, an activity name and timestamps. Choose the identifier that relates to the question we are trying to answer. If we want to find missed collections, shipment identity is a sensible starting point. Each shipment has its own planned time and actual collection event. The order identity still provides context, particularly if the order is split into two deliveries.

A support case is different. It may refer to the entire order, or the customer may be calling about a specific shipment. If it is linked only at order level, we can identify shipments belonging to an order with a reopened case, but we cannot say which shipment caused that case to reopen.

An object-centric model keeps relationships among different types of objects instead of forcing everything into one artificial case. The [OCEL event-log specification]({{ page.source_links[2].url }}) describes a standard representation for object-centric event logs. One event may be associated with more than one object, and the objects can have relationships of their own. For instance, a pickup may concern several shipment lines and their parent orders. A ticket may relate to one order without being linked to each of its physical cartons.

I would choose between these approaches based on the question, not on the size of the tool. For one well-understood handoff, a small SQL view over the shipment event history can be easier to explain and maintain. If the team needs to investigate interactions among orders, equipment, deliveries and service cases across many process variants, an object-centric tool may be worth the integration effort. The architecture choice depends on whether the existing information actually contains the relationships we need.

## Use source events to test one intervention
{: #architecture}

The first component is an ingestion layer. It receives or extracts historical events from the order, warehouse and service systems. It stores where each record came from and gives it a stable source-scoped event identity. Preserve the source timestamp, the time the analytics service received the event and the business objects it concerns. A repeated delivery of the same event should not produce another collection on the dashboard.

The second component is the event model. It might use tables for orders, shipments, cases, events and their relationships. Normalize the activity names that are genuinely equivalent, but keep the original source event type. Different systems may use the word shipped to mean different things. For example, one application might use it when a delivery document is posted, while the warehouse may use it when a carrier physically collects the goods. Those are different operational steps; renaming both to one generic event could conceal the delay between them.

The third component is the analytical view. It computes a duration or detects a missing handoff. A source team needs to agree on which event starts and ends that duration. For our missed-collection example, it begins at the applicable scheduled collection deadline and ends when the required coordinator accepts or resolves the exception, depending on the measurement we choose. Record that definition before comparing teams or time periods.

{% include labs/solution-architecture.html %}

Now we need two separate clocks. The operational clock tells us when something happened in the source system. The ingestion clock tells us when our analytics service learned about it. Suppose a shipment was collected at eleven fifty, before a noon deadline. A network outage delays the scan record until two in the afternoon. At one, the analytics service has not observed a pickup. That is an information gap, not necessarily a missed collection.

Do not trigger a task on that missing event without checking freshness. A useful source contract might provide a completed reporting interval, an ingestion checkpoint or a heartbeat indicating that the relevant partition is healthy and complete enough for the intended decision. A timestamp on the latest received event alone does not prove that every earlier event arrived. If the feed is incomplete or its freshness requirement is exceeded, mark the result unknown and return it to the agreed manual process.

The final component is a controlled intervention. For the first pilot I would use an explicit rule to open a coordinator task when a documented deadline has passed, required evidence is current, no collection is confirmed and no task for that handoff is already active. The rule should identify which shipment and which collection attempt it concerns. A reopened customer case does not by itself mean that the shipment missed its pickup. Also plan for a failure after the trigger has accepted the case but before the coordinator task is confirmed. Use the same handoff reference for a safe retry and reconcile whether a task already exists. If the task system cannot confirm the outcome, the manual fallback must show the unresolved handoff rather than quietly treating it as processed. An LLM might later summarize permitted case notes or assist an investigation, but the first trigger does not need a model. Scope the event data and task access to the responsible teams; avoid copying sensitive case content into shared analytical logs.

## Reconstruct O92 before changing the process
{: #walkthrough}

Let us follow the two shipments for O92. Shipment A contains six units and is collected in the morning. Shipment B contains the remaining six units and its collection is scheduled for noon. When the deadline passes with no confirmed event for B, check whether the warehouse integration is current for this collection. If it is, the intervention can open one exception task for B. If it is not, the coordinator follows the manual procedure rather than relying on an incomplete dashboard.

<figure class="atlas-process-map" aria-labelledby="case-flow">
  <figcaption id="case-flow">One order, two shipments and a reopened case</figcaption>
  <ol class="atlas-process-map__steps">
    <li><strong>Morning</strong><span>Shipment A collected</span><small>Count the first collection once and preserve its line quantities.</small></li>
    <li><strong>Noon</strong><span>Shipment B misses collection</span><small>Open a coordinator task only if the shipping feed is current.</small></li>
    <li><strong>Afternoon</strong><span>Customer calls again</span><small>Link the reopened case to O92. Keep its activity separate from Shipment A.</small></li>
    <li><strong>Reload</strong><span>Warehouse event arrives late</span><small>Rebuild by source time and flag elapsed periods whose evidence was incomplete.</small></li>
  </ol>
</figure>

{% include labs/solution-choice.html %}

In the afternoon, the customer calls again and support reopens the case. Does that prove that shipment B caused the new call? It does not. The customer might be asking about the invoice or the items in A. If a coordinator confirms that the case concerns B, capture that relationship for future analysis. Otherwise keep the case associated with the parent order and leave the causal interpretation open.

Now let a late warehouse event arrive. If it confirms that B was collected in time, the historical process view needs to be corrected using the source time. The fact that the notification was raised at one o'clock remains true. Preserve that prior observation, identify why it was made and reconcile the already-created task with the new evidence. Rewriting yesterday's timeline should not hide the actual false alert that somebody had to handle.

## Measure what changes on the floor
{: #pilot-test}

A pilot begins with a representative set of orders that includes split shipments, consolidated pickups, late scans and repeated case reopenings. Have operators reconstruct a sample from source records before showing them the proposed process-mining results. If two operators disagree, resolve which event represents the business step before evaluating the automation.

Run the proposed notification in observation mode. Compare what it would have sent with the coordinator's actual queue and the verified outcome. Count missed legitimate exceptions, duplicate tasks and unnecessary alerts. If the feed was unavailable at the time, record that separately from a confirmed missed collection. Include a daylight-saving boundary using timezone-aware observations and check the result against the agreed business calendar.

The business measure I would use is whether the intervention reduces unresolved handoffs and repeated manual work. A shorter observed average can come from excluding cases with missing evidence, from a changed mix of orders, or from simply shifting work to another queue. Compare like-for-like outcomes and keep the rates of unsuitable alerts and missing observations visible. Stop the automated trigger if the evidence becomes unreliable. A team that has agreed exactly one measurable handoff has a better starting point than a company-wide automation programme that cannot explain its event model.

## Count the shipment, not the join
{: #count-the-shipment-not-the-join}

One last example shows why the identity of the row matters. Both shipments of O92 have now been collected: six units in A and six in B. There are two events in the customer case history, opened and reopened. Join every shipment to every customer case event by order number and each shipment appears twice. The sum becomes twenty-four. The warehouse did not double its physical collection; the join doubled the rows.

A tempting repair is to sum distinct quantities. Both shipments have equal quantities, so that gives six, not twelve. It is the wrong fix because it removes equal values instead of repeated business facts. Start with one record per collected shipment and use the support history as a filter when the question is how many units were collected for orders whose cases reopened. If you need to know which shipment caused the reopening, find the explicit linkage or ask the coordinator. A larger model cannot supply a source fact that has not been captured.

Keep three words from this design: object, event, clock. Which object is waiting? Which event tells us the handoff occurred? Which clock measures the process rather than the arrival of the data? When those are clear, the choice of process-mining tool and the first automation become much easier to justify.

### After listening: make the wrong number appear

This practice uses Python 3 and its built-in SQLite module. Save the code as `shipment_totals.py` and run `python3 shipment_totals.py`. Predict all three numbers first. The collection table assumes a single collected total per shipment. If your source stores several legitimate collection lines, define and preserve their line IDs before rolling them up.

```python
import sqlite3

db = sqlite3.connect(":memory:")
db.executescript("""
CREATE TABLE collection (
    shipment TEXT PRIMARY KEY, order_id TEXT, units INTEGER
);
CREATE TABLE case_event (order_id TEXT, activity TEXT);
INSERT INTO collection VALUES ('A','O92',6), ('B','O92',6), ('C','O93',9);
INSERT INTO case_event VALUES ('O92','opened'), ('O92','reopened');
""")

join = """
FROM collection AS c JOIN case_event AS e ON e.order_id = c.order_id
"""
inflated = db.execute("SELECT SUM(c.units) " + join).fetchone()[0]
collapsed = db.execute("SELECT SUM(DISTINCT c.units) " + join).fetchone()[0]
reopened_units = """
SELECT COALESCE(SUM(c.units), 0) FROM collection AS c
WHERE EXISTS (
    SELECT 1 FROM case_event AS e
    WHERE e.order_id = c.order_id AND e.activity = 'reopened'
)
"""
def total():
    return db.execute(reopened_units).fetchone()[0]

correct = total()
assert (inflated, collapsed, correct) == (24, 6, 12)
db.execute("INSERT INTO case_event VALUES ('O92','reopened')")
assert total() == 12
db.execute("INSERT INTO case_event VALUES ('O93','opened')")
assert total() == 12
db.execute("INSERT INTO case_event VALUES ('O93','reopened')")
assert total() == 21
db.execute("DELETE FROM case_event")
assert total() == 0
print(inflated, collapsed, correct)
```

The expected first line is `24 6 12`. A second reopening for O92 must not change the total; a reopening for O93 adds its nine units. [SQLite's aggregate documentation](https://www.sqlite.org/lang_aggfunc.html) explains why `DISTINCT` here filters equal input values rather than matching shipment identities. This checks the query on example records, not on a warehouse feed or process-mining vendor.

**Teach it back:** Which key would you need if a coordinator wants to know which of the two six-unit shipments was discussed?

**After listening: Separate event time from data availability.** A noon pickup deadline passes, but the trustworthy source checkpoint covers only eleven forty. Decide whether the system should open an automatic exception or send the case to manual review. At two in the afternoon a pickup recorded before noon arrives. Reconstruct both the operational timeline and what the intervention knew when it ran. Eight additional prepared checks passed in a local model using an assumed complete-through checkpoint; real feed completeness must be proved separately.

## Update log

- **21 December 2026:** Added a local SQL comparison that shows how case history inflates shipment totals, and why summing distinct quantities is not a fix.
- **24 December 2026:** Expanded the narrated event model, object identity, freshness and intervention test; preserved the SQL practice and added late-event reasoning.
