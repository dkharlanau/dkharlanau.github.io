---
topics: ["problem-solving-operations", "operating-model-design"]
author: "Dzmitryi Kharlanau"
layout: default
title: "Operating Model Design — Working Skill"
description: "Design how a solution is owned, monitored, changed, supported, governed, and improved after delivery."
permalink: /skill-hub/problem-solving-operations/operating-model-design-working-skill/
last_modified_at: 2026-12-13
last_reviewed: 2026-12-13
review_method: agent_source_review
status: reviewed
verified: true
robots: index,follow
sitemap: true
---

# Operating Model Design

A production service needs people, decisions and evidence to keep it working after delivery.

Use this method before handover or when the existing support model no longer matches the service. The result is a proposed agreement among the teams involved; a document alone does not establish staffed coverage or accepted responsibility.

## Design steps and constraints
1. Define the business service or outcome the operating model supports.
2. Map ownership across business, product, platform, data, integration, security, and operations.
3. Define service boundaries, support hours, criticality, and escalation.
4. Define monitoring, alert response, incident, problem, and knowledge processes.
5. Define change ownership, release gates, emergency changes, and dependency coordination.
6. Define data-quality and reconciliation responsibilities.
7. Define capacity, resilience, recovery, and continuity responsibilities.
8. Define supplier and platform responsibilities where relevant.
9. Define metrics for service health, business outcome, operational load, and improvement.
10. Define governance cadence and how recurring operational evidence becomes backlog or architecture work.

## Example: an order-status integration

In a fictional service, a customer portal displays delivery status received from a warehouse through an integration platform. The business owner defines what status means and the acceptable delay. The integration team monitors the flow; the warehouse team investigates missing source events; the portal team owns the display. A named coordinator manages incidents that cross those boundaries. These assignments are examples, not a universal support model.

Agree what happens when status stops updating outside normal support hours: who receives the signal, which cases wait until the next staffed period, when an escalation is required, and who communicates with the business. A supplier contract may define response obligations, but it does not automatically assign internal coordination or acceptance of the final business result.

## Put the model into an operational record

| Decision or activity | Record | Evidence to check before handover |
| --- | --- | --- |
| Incident and escalation | Coverage hours, primary and fallback owner, contact path | Owners acknowledge the path and can access the required information |
| Recovery | Allowed actions, decision rights, runbook and stop conditions | A representative walkthrough or safe test, with unresolved gaps recorded |
| Change | Approver, deployment owner, dependencies and emergency route | The proposed change path is accepted by affected teams |
| Data and reconciliation | Business owner, checks, exception route and frequency | A representative mismatch can be identified and routed |
| Improvement | Measures, review cadence, backlog owner | The team can obtain the measures and assign follow-up work |

Record service scope, exclusions, assumptions, supplier boundaries and remaining risks. A walkthrough or sample test is evidence for the scenario exercised, not proof that every outage can be recovered.

## Review after handover

Compare the agreed model with incident handoffs, repeated manual work, data exceptions and actual support coverage. When a service or supplier changes, revisit the affected ownership and runbooks. Record who accepted the model, the review date, open actions, and how an unresolved ownership gap is escalated.

## Output
An **Operating Model Record** contains service scope, ownership, support model, monitoring, incident/change/data responsibilities, governance cadence, metrics, and improvement loop.

## Lead signal
Connect architecture choices to the people and controls responsible for operating the service after handover.

## Related work and source

Use [Cross-System Ownership](/skill-hub/problem-solving-operations/cross-system-ownership-working-skill/) to resolve handoffs and [Cutover & Hypercare Control](/skill-hub/problem-solving-operations/cutover-hypercare-control-working-skill/) to plan transition into support. AWS discusses [operational readiness](https://docs.aws.amazon.com/wellarchitected/latest/operational-excellence-pillar/operational-readiness.html) and [runbook design](https://docs.aws.amazon.com/wellarchitected/latest/operational-excellence-pillar/ops_ready_to_support_use_runbooks.html); adapt the guidance to the service and support agreements in scope.
