---
layout: default
title: "Who owns the production truth? — From Sensor to Enterprise"
description: "A worked manufacturing case about observations, business confirmations, duplicates and evidence, with a runnable Python exercise."
permalink: /labs/industrial-ai/production-truth/
study_course: industrial
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_reviewed: 2026-12-12
review_method: "Agent page-level editorial review and local reproduction of all five inline Python assertions; synthetic exercise only, no hardware or SAP product behavior tested."
search_intent: "reconcile manufacturing sensor observations execution records and ERP confirmations"
last_modified_at: 2026-12-05
hide_global_cta: true
tags: [manufacturing, integration, reconciliation]
career_impact: mapped
career_skills:
  - logistics-production-quality
  - integration-recovery
  - integration-ownership
# ai-discovery-managed:start
structured_data:
  type: TechArticle
primary_topic: "sap-production"
ai_sidecar: "/ai/pages/labs--industrial-ai--production-truth.json"
entity_mentions:
  - "sap-integration"
semantic_links:
  - type: "parent_context"
    title: "From Sensor to Enterprise — SAP, ESP32 and the Shop Floor"
    url: "/labs/industrial-ai/"
  - type: "same_domain"
    title: "When a machine sends the same event twice"
    url: "/labs/industrial-ai/event-replay/"
  - type: "same_domain"
    title: "Production planning and execution in SAP S/4HANA"
    url: "/labs/enterprise-context/production/"
  - type: "same_domain"
    title: "When a button lies — Your first virtual factory station"
    url: "/labs/industrial-ai/local-lab/"
  - type: "same_domain"
    title: "Which order owns the last part?"
    url: "/labs/industrial-ai/order-handover/"
  - type: "related_topic"
    title: "Who Owns a Warehouse Execution Mismatch? — SAP EWM Decision Card"
    url: "/labs/enterprise-context/decisions/ewm-execution-ownership/"
# ai-discovery-managed:end
---
# Who owns the production truth?

[Back to From Sensor to Enterprise](/labs/industrial-ai/)

Imagine that our workshop has an order for 100 parts. The operator reports 96 good parts and four rejects. The optical sensor reports 101 observations. The ERP screen shows 95 confirmed good parts.

Which number is correct?

I would not start by changing a configuration or asking AI to find the answer. Each number describes a different kind of fact. The useful question is what happened, who owns the corresponding record, and what evidence connects the physical event to the business outcome.

## Mental model

An ERP system plans and records business consequences. A manufacturing execution system coordinates shop-floor work and records execution. PLCs and control systems handle physical control, while sensors provide observations. These are typical responsibility boundaries, not a universal deployment rule; actual ownership must be defined for each installation.

A sensor reading is not automatically an accepted part. An accepted part is not automatically a posted ERP confirmation. A transmitted message is not proof of a successful posting.

| Layer | Example evidence | What it does not establish |
|---|---|---|
| Physical observation | Beam interrupted at station A | Product quality or completion of the order |
| Execution record | Unit accepted or rejected after inspection | Successful posting in ERP |
| Interface | Confirmation request with correlation ID | Business commit if only transport was acknowledged |
| Enterprise record | Accepted posting with document reference | Whether every physical item was observed |

The architecture should preserve the distinctions. Otherwise an innocent retry can become an accounting problem.

## Experiment 01 — Duplicate delivery

Prerequisites: Python 3, a terminal and about 20 minutes. No packages or SAP tenant are needed. The following synthetic exercise is intentionally small. The two final observations share one immutable event ID because the same message was delivered again.

Save as `production_truth.py` and run `python3 production_truth.py`.

```python
from collections import Counter

events = [
    {"id": f"event-{i:03}", "unit": f"part-{i:03}"}
    for i in range(1, 101)
]
events.append(dict(events[-1]))

# Observations must not be used as business confirmations.
execution = {
    f"part-{i:03}": "good" if i <= 96 else "reject"
    for i in range(1, 101)
}
posted_good = {f"part-{i:03}" for i in range(1, 96)}

unique = {}
for event in events:
    event_id = event["id"]
    if event_id in unique and unique[event_id] != event:
        raise ValueError(f"Conflicting payload for {event_id}")
    unique[event_id] = event

counts = Counter(execution.values())
good = {unit for unit, result in execution.items() if result == "good"}
pending = good - posted_good
unexpected = posted_good - good

assert len(events) == 101
assert len(unique) == 100
assert counts == {"good": 96, "reject": 4}
assert pending == {"part-096"}
assert not unexpected

print(f"Raw observations: {len(events)}")
print(f"Unique observations: {len(unique)}")
print(f"Execution: {counts['good']} good, {counts['reject']} rejected")
print(f"ERP good confirmations: {len(posted_good)}")
print(f"Unreconciled good units: {sorted(pending)}")
```

Expected output (derived from the fixture; not a measurement from a real station):

```text
Raw observations: 101
Unique observations: 100
Execution: 96 good, 4 rejected
ERP good confirmations: 95
Unreconciled good units: ['part-096']
```

The fixture explicitly gives us a duplicate observation and one unreconciled good unit. In a real incident the reason would not be known in advance. A missing confirmation may be pending, rejected, lost, or already committed under a different correlation ID.

## Challenge — Change one assumption

1. Duplicate the last event but give it a new event ID. Does the existing deduplication still prove there were 100 unique physical parts? Why not?
2. Add a different payload with the same event ID. Explain why silently taking the last value would destroy evidence.
3. Imagine the ERP commit succeeded but the response was lost. Design a recovery step that checks business state before retrying.
4. Move the sensor to a conveyor before inspection. Which of the three counts should it affect?

Write a short design decision. Identify the authoritative record, the key used to correlate records, the competing explanations, the first evidence you would inspect, and what proves recovery. In the toy example each part has an ID. In real systems a sensor often cannot identify each item, and a confirmation may aggregate quantities by order, operation, unit of measure or another business key. Do not assume the toy identity model is available.

## Hardware extension: the same problem on an ESP32

Start with a USB-powered development board and a button or a simulated digital input. The button represents a station observation, not an actual business transaction. Explore contact bounce: log raw transitions, then count deliberate presses using a debouncing approach. Compare measured counts with manually observed presses.

Before choosing the implementation, ask whether polling is adequate, what timing resolution matters, and how the system handles a stuck input. Record the board, software version, timing method, test procedure and observed results. This extension is planned, not yet hardware-tested.

## How I will judge the result

- Understand: explain why the four counts in the experiment have different meanings.
- Reason: distinguish duplicate delivery from a second physical observation.
- Decide: select the correct identity and recovery boundary; state what assumptions it needs.
- Explain: describe the incident in plain business language, then describe the technical trace.
- Act: run the example, change a fixture, and show assertions that fail for the intended reason.

Continue with [When a button lies](/labs/industrial-ai/local-lab/) to see how two presses can produce five counts. For the order and operation behind those counts, try [Which order owns the last part?](/labs/industrial-ai/order-handover/).

## Further study

- [Applying SAP Digital Manufacturing](https://learning.sap.com/learning-journeys/applying-sap-digital-manufacturing)
- [Manufacturing operations and shopfloor execution](https://learning.sap.com/courses/applying-business-processes-in-manufacturing-operations-and-shopfloor-execution)
- [SAP enterprise integration patterns](/labs/enterprise-context/integrations/)

The exercise is original synthetic learning material. SAP product behavior must be checked against the appropriate product documentation and permitted sandbox.
