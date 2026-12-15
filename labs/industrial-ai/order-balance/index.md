---
layout: default
title: "Four inspections, two good boxes — Reconciling a production order"
description: "Trace rework, scrap, component consumption and goods receipts through a synthetic manufacturing order, with seven runnable Python tests."
permalink: /labs/industrial-ai/order-balance/
study_course: industrial
status: needs_verification
verified: false
robots: noindex,follow
sitemap: false
last_modified_at: 2026-12-15
hide_global_cta: true
career_impact: mapped
career_skills:
  - logistics-production-quality
  - logistics-inventory
  - delivery-testing
tags: [production-orders, manufacturing, reconciliation]
---

# Four inspections, two good boxes

[Course overview](/labs/industrial-ai/) · [Order handover lab](/labs/industrial-ai/order-handover/)

An operator shows me four green entries in a station log and asks why the production order is still short. The entries only prove that four inspection attempts were recorded. One box may have visited the bench twice. Another may have failed. Before looking at configuration, I want to separate the unit, the work performed on it, the material used and the documents posted against the order.

This 30-minute experiment uses Python 3.11 or newer and synthetic records. It is a new full-order fixture based on the wide sensor box from Lab 03, not a continuation of that lab's four observations.

## Follow the material, not just the counter

Order B targets three wide boxes. Its simple BOM calls for one housing and three long clips per box. Operation 0010 assembles the box; 0020 inspects it. Assume all quantities are integer pieces (EA), the order BOM is frozen for this exercise and there is no opening WIP or planned component scrap.

| Unit | First inspection | Later inspection |
|---|---|---|
| B1 | Pass | — |
| B2 | Rework | Pass after repair |
| B3 | Scrap | — |

The repair consumes one additional long clip. A signed workshop record reports three housings and ten long clips used. The goods issue ledger records three housings and nine long clips. Only B1 has a finished-product receipt in the toy inventory ledger.

Before running the code, calculate five quantities: inspection attempts, distinct units, final good units, scrapped units and received units. Then calculate planned component demand and compare it with physical consumption and net posted issues. Which discrepancy belongs to production planning, which to inventory posting and which to execution?

The distinction I find useful is between **deviation from plan** and **disagreement between records**. An extra clip used for a legitimate repair is a deviation from plan. If it has not been posted, there is also a disagreement between the physical and posted quantities. Correcting the second does not remove the first.

## Run the experiment

Save [order_balance.py](/labs/industrial-ai/order-balance/order_balance.py) in your local lab folder, open a terminal in that folder and run:

```sh
python3 order_balance.py
```

The script reconstructs the latest disposition of each unit. A unit in rework may return to inspection; a passed or scrapped unit is terminal in this particular model. Material issue lines have unique identities and signed quantities so a reversal reduces the net posting. The exercise assumes independent, accurate evidence of physical consumption. It does not infer consumption from the sensor.

### Reference run

The exact source file was executed in Python 3.13.5 on Linux on 15 December 2026. All seven tests passed. The file needs no external Python packages.

| Question | Result |
|---|---:|
| Inspection attempts | 4 |
| Distinct boxes | 3 |
| Final good boxes | 2 |
| Scrapped boxes | 1 |
| Open rework | 0 |
| Good quantity still missing against target | 1 |
| Boxes with a goods receipt | 1 |
| Accepted box without receipt | B2 |

The plan requires three housings and nine long clips. Actual use is three and ten. Net issues are three and nine. Both the physical-versus-plan and physical-versus-posted comparison show one additional clip, but for different reasons.

The script also simulates adding the missing issue, reversing an issue and leaving B2 in rework. It rejects a receipt for B3, a duplicate material document line and a pass after a terminal scrap. These are local invariants, not assertions about what every SAP configuration allows.

## Where I would investigate in SAP

I would not ask the warehouse to receive two more boxes merely because the order target is three. First, I would establish which work has been completed and which material movements exist.

| Question | Evidence to inspect |
|---|---|
| What was required? | Order component quantities, units of measure, operation assignments and target quantity |
| What actually happened? | Operation confirmations, inspection or disposition evidence and rework history |
| What was posted as consumed? | Net component goods issues, reversals and any unresolved posting errors |
| What entered stock? | Finished-product goods receipts and reversals; relevant stock category and quality status |

SAP S/4HANA operation confirmations can include yield, scrap, rework and activities. SAP S/4HANA Cloud Public Edition documentation also describes configuration-dependent backflushing and automatic goods receipt. In a real design, I would check whether goods movements are coupled to confirmation, whether they succeeded and which system is responsible for recovery. A confirmation and a material document answer different questions even if one business action creates both.

This is not a simulator of SAP confirmation arithmetic, valuation, batch management, serial-number handling or goods-movement error processing. It uses one simple final inspection state per unit and an individual receipt identity; a real ERP order may report aggregate quantities. A real reversal needs a documented reference and authorization. The toy ledger only models its signed quantity effect.

SAP Digital Manufacturing can exchange execution results and material movement information with S/4HANA. That does not mean both systems should independently initiate the same posting. Choose one posting authority for each effect and verify the integration contract before implementation.

## Change the problem

Keep the original source and work on a copy.

1. Add a new issue line for one long clip. Predict which difference disappears and which remains.
2. Remove B2's final pass. What changes in the good quantity and open rework? Should a receipt for B2 now be accepted by this model?
3. Add a valid replacement box B4 that passes. Extend the independent consumption record by one housing and three clips. Do not change the original order target. Decide whether the extra material consumption is justified and what posting evidence is still missing.
4. Imagine the station has no unit identifier. Can the four inspection attempts alone prove that two good boxes exist? Design the smallest additional shop-floor record you need and explain its cost to the operator.

For the last question, compare a unit scan, a controlled batch counter with independent rework logging and a manual reconciliation. A scan can provide stronger correlation but adds equipment and operator actions; aggregate counting may work for homogeneous flow but cannot prove individual rework identity. The decision depends on the required traceability and the cost of errors.

You pass when you can reproduce the seven tests, predict the effect of the replacement box and explain in one minute why the order can be short even when the inspection count is above target. No AI model is necessary for this reconciliation. An assistant could help prepare an investigation, but the quantities and permitted postings need deterministic evidence.

## Experiment boundaries

- Software: executed against the synthetic fixture on Linux; macOS instructions are not independently tested.
- ESP32: the existing bench sketch counts signals; it does not identify individual boxes, determine disposition or establish component use. No physical board run is claimed here.
- SAP Digital Manufacturing: no tenant or integration run.
- SAP S/4HANA Cloud Public Edition: documentation reviewed; no order inspected or posting executed. An optional authorized display-only exercise is to compare one test order's component, operation, confirmation and material movement records.

## Primary sources

Checked 15 December 2026:

- [SAP Learning — Posting Confirmations for Production Orders](https://learning.sap.com/courses/manage-production-orders-in-sap-s-4hana-manufacturing/posting-confirmations-for-production-orders): operation quantities and confirmation context.
- [SAP Help — Goods Movements for Confirmation (Public Edition 2608)](https://help.sap.com/docs/SAP_S4HANA_CLOUD/2bba750d1e124e1ea2a039bb1cd9b6c5/2d01e2ba9e0e4058bd46cda3c2086bcb.html?locale=en-US): conditions for automatic goods movements.
- [SAP Learning — Exploring the Integration of SAP Digital Manufacturing with SAP S/4HANA](https://learning.sap.com/courses/discovering-sap-digital-manufacturing/exploring-the-integration-of-sap-digital-manufacturing-with-sap-s-4hana_b2ffd41c-64b9-4f73-a802-8528562e2cb7): execution and ERP information flows.

[Continue with event replay](/labs/industrial-ai/event-replay/) · [SAP production planning and execution](/labs/enterprise-context/production/)
