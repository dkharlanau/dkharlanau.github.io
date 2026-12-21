---
layout: default
title: "From Sensor to Enterprise — SAP, ESP32 and the Shop Floor"
description: "An independent hands-on engineering course connecting physical sensors, manufacturing processes, SAP Digital Manufacturing and industrial AI."
permalink: /labs/industrial-ai/
study_course: industrial
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_reviewed: 2026-12-12
review_method: "Agent editorial review of the curriculum, linked lesson descriptions and explicit planned versus tested boundaries; earlier cited source checks retained, no new hardware or SAP validation."
search_intent: "industrial IoT SAP manufacturing and ESP32 practical course"
last_modified_at: 2026-12-21
hide_global_cta: true
career_impact: mapped
career_skills:
  - logistics-production-quality
  - integration-patterns
  - ai-evaluation
tags:
  - manufacturing
  - industrial-iot
  - industrial-ai
  - sap-digital-manufacturing
# ai-discovery-managed:start
structured_data:
  type: TechArticle
primary_topic: "sap-production"
ai_sidecar: "/ai/pages/labs--industrial-ai.json"
semantic_links:
  - type: "deep_dive"
    title: "Which order owns the last part?"
    url: "/labs/industrial-ai/order-handover/"
  - type: "deep_dive"
    title: "When a machine sends the same event twice"
    url: "/labs/industrial-ai/event-replay/"
  - type: "deep_dive"
    title: "When a button lies — Your first virtual factory station"
    url: "/labs/industrial-ai/local-lab/"
  - type: "deep_dive"
    title: "Who owns the production truth? — From Sensor to Enterprise"
    url: "/labs/industrial-ai/production-truth/"
  - type: "same_domain"
    title: "Production planning and execution in SAP S/4HANA"
    url: "/labs/enterprise-context/production/"
  - type: "parent_context"
    title: "SAP and AI learning labs"
    url: "/labs/"
# ai-discovery-managed:end
---
# From Sensor to Enterprise

*Building Smart Factories with SAP, IoT and AI*

A production order is one piece short. On the shop floor, the counter shows one piece too many. I usually see this problem from the SAP side. Here I want to follow a single part from the inspection bench to the order and find out where the numbers part company.

I am learning this by building a small workshop model. I use synthetic orders and readings, publish the experiments, and record which results come from software, a physical board or an SAP test system.

Suppose the bench counted ten pieces and SAP shows nine. I would ask for the serial numbers before asking anyone to add one. A second reading of piece 7 and a missed reading of piece 8 can cancel out at the bench. The difference of one may belong to a completely different piece.

Try this on paper with three lists. The traveler records 1 through 10. The bench records 1 through 7, then 7 again, 9 and 10. The order record covers 1 through 9. Which discrepancy would you investigate with the operator and which with the person reporting production? Carry those lists into the [event replay lab](/labs/industrial-ai/event-replay/).

## Start here

[Lesson 01 — Who owns the production truth?](/labs/industrial-ai/production-truth/) is a first worked case and executable exercise. No hardware or SAP account is required. Try [the repair and retest exercise](/labs/industrial-ai/production-truth/#count-the-part-not-the-inspection) to explain why four inspections can release just two parts.

[Lab 02 — When a button lies](/labs/industrial-ai/local-lab/) prepares a local Python environment and tests a virtual factory station. Compare five raw edges, two accepted observations and a filter that loses both intended events. No equipment is required.

[Lab 03 — Which order owns the last part?](/labs/industrial-ai/order-handover/) puts you at the inspection bench during a change of orders. Decide which pieces the shift supervisor can report and what to do with one uncertain piece. Allow 25 minutes and try it on paper.

[Lab 04 — When a machine sends the same event twice](/labs/industrial-ai/event-replay/) gives you a station log, a lost reply and an order change. Use Python and SQLite to recover the count after a restart, then explain which pieces still need evidence.

In Lab 04, [replay a delayed sensor reading](/labs/industrial-ai/event-replay/#a-fresh-message-is-not-a-fresh-measurement). Decide whether a newly received message is evidence of the station’s current state. Then [check what a window average leaves out](/labs/industrial-ai/event-replay/#keep-the-peak-and-the-gap).

The course is designed for an enterprise consultant or developer with little electronics experience. Allow roughly 16–24 weeks of part-time work. Progress depends on the evidence of skills, not the number of pages read.

## One workshop, many engineering questions

Imagine a small workshop assembling 100 parts. A sensor observes items at a station. An execution system tracks accepted units, scrap and rework. An enterprise system plans the order and records its business consequences. An analytics service explains production losses. An AI assistant helps an engineer investigate a problem.

These are separate responsibilities. We will first simulate them, then use an isolated low-voltage ESP32 prototype, and finally explore SAP integration if suitable access is available. A local execution model is not SAP Digital Manufacturing.

## The skills behind the technology

| Skill | Observable ability |
|---|---|
| Systems thinking | Trace upstream and downstream effects, feedback and ownership |
| First principles | Derive what a measurement or state transition means rather than copy a configuration |
| Diagnostic thinking | Form competing hypotheses and choose evidence that distinguishes them |
| Experimental design | Control variables, collect repeatable results and state uncertainty |
| Architectural judgment | Compare options by failure behavior, cost, latency, security and maintainability |
| Economic thinking | Estimate downtime, yield, rework and value without overstating a prototype |
| AI engineering | Compare rules with models using representative tests, not impressive demos |
| Technical communication | Explain the same system to an operator, consultant, developer and manager |

## Curriculum

| Module | Learn and decide | Practical work | Skill gate |
|---|---|---|---|
| 01. The production truth | Discrete/process manufacturing, ERP, MES/MOM, SCADA, PLC, ownership | Model an order and reconcile station observations | Diagnose a disagreement between counts |
| 02. From plan to order | MRP, BOM, routing, work center, capacity, consumption and receipt | Model an assembly order with material and quality dependencies | Trace changes and reconcile quantities |
| 03. SAP Digital Manufacturing | SFC, resources, POD, data collection, nonconformance, execution | Simulate dispatch, start, complete, scrap and rework; repeat in DM if available | Trace a unit and distinguish order, operation and SFC |
| 04. Make a signal useful | ESP32, Arduino framework, C/C++, GPIO, ADC, PWM, timing | Simulate a button or optical sensor and debounce it | Count correctly despite bounce and explain sampling |
| 05. Can we trust the sensor? | Units, accuracy, precision, calibration, sampling and noise | Compare measured or simulated temperature/vibration | Report uncertainty and aliasing risk |
| 06. Messages from machines | MQTT, OPC UA, Modbus, RS485, QoS, authorization | Send observations to a local broker and explore simulated OPC UA | Explain redelivery, latency and reconnect behavior |
| 07. When the network fails | ESP-IDF, FreeRTOS, watchdogs, buffers, edge vs cloud | Build bounded buffering and replay | Account for loss, delay and duplicates after outage |
| 08. Connect to SAP | Assets, shop floor systems, Production Connector and Cloud Connector | Design a read-only integration and local adapter | Separate documented SAP contracts from hypotheses |
| 09. Make data trustworthy | Event schemas, identity, timestamps, quality, lineage, idempotency | Store and replay events in SQLite | Prove duplicate delivery does not alter business totals |
| 10. The machine that exists in software | Digital twins, state machines, stale readings and simulation limits | Implement a station twin and fault injection | Reconstruct state; reject impossible transitions |
| 11. Automate with boundaries | Production Process Designer, POD Designer, service calls, recovery | Design a gated confirmation workflow | Recover from partial failure without double posting |
| 12. What did production lose? | OEE, availability, performance, quality, downtime, SPC | Calculate losses for a synthetic shift | Defend denominators and explain misleading metrics |
| 13. Industrial AI without hype | Thresholds, features, anomaly detection, vision, leakage and drift | Compare a rule and model on separated data runs | Measure false alarms, misses and detection lead time |
| 14. A diagnostic copilot | Agents, MCP, tools, permissions, context, evaluations | Read-only assistant over events and synthetic manuals | Pass no-evidence and adversarial cases; never control machinery |
| 15. Industrial security and safety | IT/OT boundaries, segmentation, identities, risk and change control | Threat model and isolated authorization tests | Demonstrate deny-by-default and safe offline behavior |
| 16. Build the whole system | Reliability, cost, observability, testing, operations and scale | Deliver an integrated capstone, runbook and demo | Explain trade-offs, show failure tests and unresolved risks |

## Three practice tracks

**A — Software first.** Python, local event broker, SQLite, simulation and synthetic data. Start now, including on macOS. Reproducible examples must specify dependencies, commands and expected results.

**B — A physical station.** An ESP32 development board, USB power, a button or suitable low-voltage sensor. Start with the Arduino framework; move to ESP-IDF and FreeRTOS when timing, reliability or device lifecycle justify it. No mains wiring, real industrial control or safety-critical experiments.

**C — SAP sandbox.** First establish product, release, entitlement, scope, role, permitted test data and available communication arrangements. SAP S/4HANA Cloud Public Edition and SAP Digital Manufacturing are separate products; access to one does not establish access to the other. SAP documents their cloud-to-cloud integration via Communication Management. Machine connectivity is a separate path; the documented Production Connector is Windows-based and supports MQTT and OPC UA. Check the exact release, installation prerequisites and authorization before use. No production changes, real client data or secrets.

## Engineering challenges

Each substantial lesson will include a practical problem, a mental model, an experiment, at least one failure case, a design decision, a transfer task and a clear evidence gate. Readers should be able to explain why a solution works and when it should change.

Examples: why does the station count 101 objects when the order requires 100? What if a message arrives twice? Is a temperature threshold sufficient, or does a model provide measurable benefit? What does a sensor observation prove about product quality?

## Capstone: Personal Smart Factory

Build a small station that emits observations; create a state model and event store; reconcile production quantities; visualize losses; compare rule-based and AI diagnostics; then document an optional SAP adapter. Keep the local and SAP-tested paths distinct. An AI recommendation requires human review and cannot directly actuate machinery or post enterprise transactions.

Evidence includes source code, synthetic fixtures, reproducible commands, observed results, failed tests, architecture decisions, a cost model and a demo. Planned work is not a completed experiment.

## Sources and next steps

These primary sources establish the SAP learning and integration starting points, checked on 2026-12-05. Product behavior may depend on version and configuration.

- [Applying SAP Digital Manufacturing](https://learning.sap.com/learning-journeys/applying-sap-digital-manufacturing)
- [Manufacturing operations and shopfloor execution](https://learning.sap.com/courses/applying-business-processes-in-manufacturing-operations-and-shopfloor-execution)
- [Configuring manufacturing execution in S/4HANA Cloud Public Edition](https://learning.sap.com/courses/configuring-sap-s-4hana-cloud-public-edition-manufacturing-execution)
- [Machine integration in SAP Digital Manufacturing](https://learning.sap.com/courses/implementing-machine-integration-in-sap-digital-manufacturing)
- [Configuring machine integration](https://learning.sap.com/courses/configuring-machine-integration-in-sap-digital-manufacturing)
- [SAP Help: Public Edition integration](https://help.sap.com/docs/sap-digital-manufacturing/integration-guide/integration-with-sap-s-4hana-cloud)
- [SAP Help: Production Connector](https://help.sap.com/docs/PRODUCTION_CONNECTOR/4e745bf0056e451c85002c21a51d2ebc/c3ea282aa19940f58bcbd43b885c025b.html)
- [ESP-IDF FreeRTOS overview](https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-reference/system/freertos.html)

Related study: [SAP Enterprise](/labs/enterprise-context/) and [AI Ready Architecture](/labs/ai-ready/). These remain the owners of general SAP and AI concepts; this course applies them to manufacturing.
