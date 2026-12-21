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
last_modified_at: '2026-12-21'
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

Order O92 appears in three reports. Sales calls it shipped. The warehouse shows one carton still waiting. Support reopened the customer’s case this morning. Which of these teams should get the automation budget?
{: .journal-lead}

[Celonis’s MOL Group account]({{ page.source_links[0].url }}) describes looking for inefficiencies in order processing. This proposal starts with one returns-free order family and traces where an apparent delay accumulates. The useful result could be one automatic task or a decision to fix poor event capture first.

## Choose the unit before computing a delay
{: #problem}

I want the warehouse owner to define a handoff that can fail. For this example, a shipment exception needs a fulfilment coordinator after a missed collection. Track orders, shipment lines and support cases separately. One order can ship in two parts and one support case can reopen. A single flat join can turn one scan into two events or make two shipments look like one.

For a case-based tool, start with the shipment as the case ID and preserve explicit links to orders and tickets in the warehouse. [Power Automate’s ingestion guidance]({{ page.source_links[1].url }}) describes case, activity and timestamp inputs. An object-centric approach such as [OCEL]({{ page.source_links[2].url }}) fits if several object types must remain peers. Before choosing either option, reconstruct known examples in SQL and ask operators to identify the step that actually needed action.

## Use source events to test one intervention
{: #architecture}

For each integration, keep manual handling as the baseline and collect a stable event ID, source timestamp, ingestion timestamp and source reference. Check permissions on the underlying case records. A dashboard can show elapsed time without displaying private ticket text. I would make the process owner inspect actual event sequences before enabling a trigger.

{% include labs/solution-architecture.html %}

Use two clocks. Operational wait measures time between the actual collection deadline and action. Data delay measures time between the source event and its arrival in analytics. The main risk is that a late feed makes timely collections look like exceptions. Give the notification a freshness requirement and a named manual fallback.

## Reconstruct O92 before changing the process
{: #walkthrough}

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

## Measure what changes on the floor
{: #pilot-test}

Select documented cases with a split shipment, consolidated pickup, late scan and reopened support case. Two coordinators reconstruct each manually. Check whether the event model preserves quantities and distinct transitions. Move the warehouse clock across a daylight-saving change and remove a segment of the feed. Test whether the exception rule pauses when the evidence is stale.

Run the notification in observation mode and compare it with the coordinator’s queue. Review duplicate tasks, unnecessary escalations and late handoffs missed. Turn on task creation for one queue only when the owners can agree which timestamp starts the wait. Use rules for this first trigger. The pilot should show whether the intervention reduces repeat touches and waiting without creating another inbox to check.

## Count the shipment, not the join
{: #count-the-shipment-not-the-join}

**Principle: Count each fact at the level where it belongs, then link it to other records.**

Go back to order O92. Both shipments have now been collected, with six units in each. The customer case has two entries: it was opened and then reopened. If you join the collections to the case history by order number, each collection appears twice. Your report says twenty-four units left the warehouse. Nobody entered a wrong quantity. The query changed what one row meant.

A common patch is to sum distinct quantities. This time the report goes too far in the other direction. Both collections contain six units, so it counts just six. Same quantity, different shipment. The useful question is not “Have I seen this number before?” It is “Which business fact does this row represent?”

I would start with a warehouse measure that the team can check on its own: one row per collected shipment in this example. If the question is “How many units were collected for orders whose cases reopened?”, use the support history to select orders, not to repeat shipment rows. If the question changes to “Which shipment caused the case to reopen?”, the order number alone cannot answer that. We need a link to the shipment or a way for the coordinator to record it. A more capable process-mining tool cannot recover a link no one captured.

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

## Update log

- **21 December 2026:** Added a local SQL comparison that shows how case history inflates shipment totals, and why summing distinct quantities is not a fix.
