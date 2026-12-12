---
layout: default
title: "Which order owns the last part?"
description: "Use an ESP32 observation, two production orders and a signed quality result to decide what a shift supervisor can report."
permalink: /labs/industrial-ai/order-handover/
study_course: industrial
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_reviewed: 2026-12-12
review_method: "Agent editorial review and independent calculation of component demand and all four clock intervals; cited SAP behavior remains subject to release and access checks."
search_intent: "assign shop floor observations to production orders across shift handover"
last_modified_at: 2026-12-12
hide_global_cta: true
tags: [production-orders, sap-digital-manufacturing, manufacturing]
career_impact: mapped
career_skills:
  - logistics-production-quality
  - integration-patterns
# ai-discovery-managed:start
structured_data:
  type: TechArticle
primary_topic: "sap-production"
ai_sidecar: "/ai/pages/labs--industrial-ai--order-handover.json"
semantic_links:
  - type: "parent_context"
    title: "From Sensor to Enterprise — SAP, ESP32 and the Shop Floor"
    url: "/labs/industrial-ai/"
  - type: "same_domain"
    title: "Production planning and execution in SAP S/4HANA"
    url: "/labs/enterprise-context/production/"
  - type: "same_domain"
    title: "When a machine sends the same event twice"
    url: "/labs/industrial-ai/event-replay/"
  - type: "same_domain"
    title: "When a button lies — Your first virtual factory station"
    url: "/labs/industrial-ai/local-lab/"
  - type: "same_domain"
    title: "Who owns the production truth? — From Sensor to Enterprise"
    url: "/labs/industrial-ai/production-truth/"
  - type: "parent_context"
    title: "SAP and AI learning labs"
    url: "/labs/"
# ai-discovery-managed:end
---
# Which order owns the last part?

An operator changes orders at 10:00. Three seconds later, a message arrives from the small counter on the inspection bench. Which order gets the piece? I know which order is on the screen *now*. I want to know which order was on the bench when the piece passed.

Allow 25 minutes for this lab. The four readings come from a synthetic ESP32 event log. You need a pencil or a spreadsheet. Your goal is to assign a late observation, hold an uncertain one and tell the shift supervisor exactly what evidence would release it.

## Meet the two orders

Our workshop makes sensor boxes. Both versions use the same housing. The mounting clips differ. Each order follows two routing operations. At **0010**, an assembler fits the housing and clips. At **0020**, an inspector checks the fit at work center **CHECK**. The counter sits on bench **BENCH-1**, one physical resource at CHECK.

| Order | Product | Target | Bill of material for one box |
|---|---|---:|---|
| A | Narrow box | 4 EA | 1 housing, 2 short clips |
| B | Wide box | 3 EA | 1 housing, 3 long clips |

**Before you continue**, calculate the planned demand for each component. Which record would you inspect to establish actual consumption? In SAP, a production version links a bill of material (BOM) and a routing. For a real order I would inspect its component and operation details. A material document for a goods issue provides evidence of a posted issue. A pulse at inspection tells me nothing about how many clips the assembler took. [SAP Learning — Production Version](https://learning.sap.com/courses/applying-business-processes-in-production-planning-and-manufacturing-operations/production-version_a243f1ee-fc0d-4bfc-b263-c251276ee9cf) · [SAP Learning — Posting Goods Issues for Production Orders](https://learning.sap.com/courses/manage-production-orders-in-sap-s-4hana-manufacturing/posting-goods-issues-for-production-orders)

## Four pieces, two clocks

The bench log records an actual handover at **10:00:00**. A owns the bench up to that instant. B owns it from that instant onward. One assumption makes this exercise possible. Only one order can run on this bench at a time. The bench log uses the reference clock. The ESP32 clock can be early or late by the amount shown in each row. The gateway records when it receives each message.

For this exercise, a separate test recorder links each observation ID to the inspector’s signed result for that piece. **Fail** means the inspector approved scrap. In a workshop that allows rework, a failed check could require another decision. All four observations are separate pieces. The table covers only the end of one run and the start of another.

| Observation | ESP32 event time | Maximum clock error | Gateway receipt | Inspector’s record |
|---|---|---:|---|---|
| E1 | 09:59:54 | ±1 second | 10:00:03 | Pass |
| E2 | 09:59:59 | ±2 seconds | 10:00:05 | Pass |
| E3 | 10:00:04 | ±1 second | 10:00:06 | Pass |
| E4 | 10:00:08 | ±1 second | 10:00:09 | Fail, scrap approved |

For each row, write down the earliest and latest possible event time. Assign an order only when **every possible time** belongs to that order. Then use the inspector’s record to prepare a proposed yield or scrap quantity. Keep a separate line for a case that needs review.

Try it twice. On the second pass use only the gateway receipt time. The sum of the two orders can still look reasonable. Which order balance would you now trust?

## Check your decision

<details markdown="1">
<summary>Open the worked answer after you have assigned all four pieces</summary>

| Observation | Possible event time | Decision for operation 0020 |
|---|---|---|
| E1 | 09:59:53 to 09:59:55 | A, 1 EA yield. The network delivered it after handover. |
| E2 | 09:59:57 to 10:00:01 | Hold 1 EA. Quality is known. Order ownership is open. |
| E3 | 10:00:03 to 10:00:05 | B, 1 EA yield. |
| E4 | 10:00:07 to 10:00:09 | B, 1 EA scrap. The inspector recorded the disposition. |

The planning totals are **7 housings, 8 short clips and 9 long clips**. For the four observed pieces I would propose **1 EA yield on A** and **1 EA yield plus 1 EA scrap on B**. That leaves **1 EA under review**. Using gateway time would give B three good pieces and one scrap. Comparing the two orders’ planned demand with the inspection count would mix a whole-order plan with a short period of actual work.

I would ask the shift lead to check the unit’s traveler, a paper or electronic record that follows the piece, for an independent order reference. I would keep the original event and record the evidence and reviewer alongside the decision. If the evidence is missing, the case stays open. For a busy line with frequent handovers, scanning the order or unit at inspection may be worth the extra action. I would measure review frequency and operator time before choosing it.

</details>

### One second matters

Suppose a clock check narrows E2’s maximum error to one second. Its latest possible time is now **10:00:00**. I would still leave E2 open. B owns that exact instant. With a proven half-second bound for the observation, the latest possible time becomes 09:59:59.500 and I can assign E2 to A. A clock check performed later needs evidence that its bound also applied when E2 occurred.

## Where SAP fits

In SAP Digital Manufacturing, an operator with the required access can select an order in the Order Production Operator Dashboard (Order POD) and report yield and scrap for a phase or operation. In SAP S/4HANA Cloud Public Edition, SAP documents operation-level time ticket confirmations. Which product owns reporting in a particular design depends on the chosen execution process. Set one owner for submitting a given confirmation. Two independent submissions could report the same piece twice. [SAP Help — Order POD](https://help.sap.com/docs/sap-digital-manufacturing/execution/order-pod) · [SAP Help — Time Ticket Confirmation](https://help.sap.com/docs/SAP_S4HANA_CLOUD/d35113ee62644d3abee1aaec148291d9/a1f8c8c3e63d4dac90c198d1d0506676.html)

The clock rule, inspection log and review line are choices for this simulation. If you have display access in a Public Edition test system, open a permitted test order. Identify the product and quantity, the inspection operation if one exists, its work center, and one component with its unit of measure. If a confirmation exists, compare its order, operation and recorded quantity with the order details. Write down which record answered each question. This optional check requires no posting or access to SAP Digital Manufacturing.

## Defend the design

A supervisor says, “Take the order currently on screen. I need the shift total before lunch.” Give a 30-second answer. Name one quantity you could report now, the one decision that needs evidence, and the person who can resolve it.

Then change one condition. A second bench joins CHECK and runs A while BENCH-1 runs B. A new observation names only CHECK. Can a perfectly accurate clock now identify the order? Sketch the smallest change to the event or shop-floor process that would let you decide. You pass this exercise when a colleague can use your rule on both benches, reproduce all four original decisions and explain what to do with an unresolved piece.

[Continue to Lab 04 — When a machine sends the same event twice](/labs/industrial-ai/event-replay/) to see what happens if the receiver saves E3 and the station never gets the reply.

[Previous lab — When a button lies](/labs/industrial-ai/local-lab/) · [Course overview](/labs/industrial-ai/)
