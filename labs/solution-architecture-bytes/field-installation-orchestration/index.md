---
layout: solution-study
breadcrumb_label: Field installation orchestration
study_sections:
- id: problem
  label: Dispatch rule
- id: architecture
  label: Systems and ownership
- id: walkthrough
  label: Replay F42
  exercise: true
- id: pilot-test
  label: Failure tests
- id: study-title
  label: Practice questions
title: Orchestrating field installations with Salesforce and Camunda
description: Use Salesforce and Camunda to connect permits, equipment and installer bookings. Rehearse a withdrawn
  permit after an appointment is confirmed.
permalink: /labs/solution-architecture-bytes/field-installation-orchestration/
author: Dzmitryi Kharlanau
content_model: architecture
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_modified_at: '2026-12-24'
last_reviewed: '2026-12-16'
review_method: Agent review of public sources and the proposed design. The scenario and pilot size are illustrative.
  The failure examples and acceptance criteria are proposed for a future pilot.
search_intent: Orchestrating field installations with Salesforce and Camunda architecture, alternatives, failure
  tests and pilot size
career_impact: mapped
career_skills:
- integration-ownership
- integration-recovery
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
  organisation: thermondo
  kind: Vendor case study reviewed
  finding: Camunda reports that thermondo connects Salesforce cases and field work items with a workflow that
    coordinates approvals and installations.
  question: Who owns the response when a booked installer can no longer enter the site?
source_links:
- title: Camunda · thermondo and Salesforce
  url: https://camunda.com/case-studies/thermondo/
- title: Camunda · BPMN user tasks
  url: https://docs.camunda.io/docs/components/modeler/bpmn/user-tasks/
- title: Camunda · Process instance migration
  url: https://docs.camunda.io/docs/components/concepts/process-instance-migration/
related:
- /labs/solution-architecture-bytes/order-process-mining/
- /labs/solution-architecture-bytes/integration-cutover/
# ai-discovery-managed:start
primary_topic: "solution-architecture"
ai_sidecar: "/ai/pages/labs--solution-architecture-bytes--field-installation-orchestration.json"
semantic_links:
  - type: "parent_context"
    title: "Solution Architecture Bytes — enterprise solution studies"
    url: "/labs/solution-architecture-bytes/"
  - type: "related_topic"
    title: "Finding stalled orders with process mining and SQL"
    url: "/labs/solution-architecture-bytes/order-process-mining/"
  - type: "related_topic"
    title: "Migrating an order integration with one live writer"
    url: "/labs/solution-architecture-bytes/integration-cutover/"
# ai-discovery-managed:end
---
# Orchestrating field installations with Salesforce and Camunda

{% include labs/solution-byline.html %}

A reservation is not permission to act. Many business processes fail because a provisional arrangement gradually starts to look like an unconditional commitment. The architecture needs to keep those two states separate, especially when a decision made by an external party can change.
{: .journal-lead}

Imagine a customer has booked an electricity upgrade for Friday morning. They have taken the day off work. The installer has reserved the equipment and assigned a crew. On Thursday, the office responsible for site approval withdraws the permit. The appointment is still on the calendar. The sales support team sees a confirmed booking in its customer service application. The crew sees the visit in its schedule.

Which of these systems gives permission to begin work? The calendar cannot answer that question. Neither can a successful customer notification. The current permit decision is authoritative for permission. The appointment tells us what the company has promised, not whether it is allowed to fulfil that promise under today's conditions.

[Camunda's thermondo case study]({{ page.source_links[0].url }}) describes the use of workflow orchestration alongside Salesforce to coordinate home electrification installations. It is a vendor-published account of a particular organisation, not a guarantee that adopting the same software produces the same result. The case I want to examine is a smaller design: how can one organisation coordinate equipment, people, external approval and customer expectations when each of them has a separate owner?

## A booking is a promise with conditions
{: #problem}

I would start by mapping the decisions that take place before an installation. At first, the sales or service team opens a customer case. We know what the customer has requested but we do not necessarily know that the work can take place. The equipment may be in stock, the crew may be available, and the permit may still be pending. These pieces of information can change independently.

The scheduling system could offer a provisional slot, which reserves capacity for a limited period. That may be useful while the approval is being processed, particularly when crews are busy. It is not yet a reason to tell the customer that the work will definitely happen. Confirming an appointment requires an agreed set of conditions. Releasing the crew for work is a separate decision and requires those conditions to be valid at that time.

The distinction is important because the business may decide to reserve capacity earlier than it confirms the appointment. An expired provisional reservation can be released. A confirmed booking is different: changing it affects a customer who made plans around the promised time. That is a business exception, not merely a change in a status field.

I would capture a stable installation identity and track the external decisions with their revisions. A permit issued on Wednesday might be revision five, and a withdrawal on Thursday might be revision six. If a delayed copy of the earlier approval arrives after the withdrawal, the workflow must not treat the old message as permission. Use the authoritative permit revision, not the arrival order or the most optimistic status. If the source cannot provide ordered revisions, retrieve its current decision before permitting dispatch and explicitly document the time or reliability limits of that approach.

There is still a gap between checking a permit and releasing a crew. A withdrawal could arrive just after the check. The actual operating policy therefore needs a final dispatch gate and a clear way to stop or recall the crew. We must agree what happens when the permit service cannot be reached; without reliable current evidence, the job should remain on hold for an authorised coordinator rather than being released on a stale cached approval. Site-specific safety requirements and legal prerequisites stay with the responsible professionals, not with the workflow engine.

## Where Salesforce ends and the workflow begins
{: #architecture}

The first system is the customer relationship management application, or CRM. In this case, we use Salesforce to represent the customer case, the requested work, contact information and customer-facing status. The second system is the external permit register. It owns the permission decision. The equipment availability service owns the reservation or allocation of equipment. The scheduling record is the scheduling system, which owns the booking and the assignment of installers.

Between these systems, a workflow engine can manage the sequence and the waiting states. It knows which decisions have arrived, which timers are active, and which human task is open. It should not create another authoritative permit register or pretend that its current picture of the booking is identical to the scheduler's record.

The workflow can be represented using Business Process Model and Notation, usually called BPMN. Imagine a process that waits for permit approval and equipment availability while a provisional slot is reserved. A decision checks the required conditions. When they are satisfied, a service task requests booking confirmation. A message event or another reliable integration mechanism brings back the actual scheduler's response. If the timer expires or an approval is withdrawn, the workflow routes to an exception state.

{% include labs/solution-architecture.html %}

There is a human decision in that exception state. [Camunda user tasks]({{ page.source_links[1].url }}) allow a process to wait for work assigned to a person. In this case, give the coordinator the current permit decision, booking reference, equipment reservation and customer contact details available under their role. The coordinator may need to reschedule the visit, release equipment, or notify the customer after checking which action has actually completed. The task should have an owner and a deadline. A task left in an anonymous queue is not an adequate operational fallback.

I would let a scheduling adapter submit booking changes using an operation reference tied to the installation and intended action. A booking confirmation and a cancellation need different references. A retry of the same cancellation retains its original reference. The adapter records what it asked the scheduler to do and which response it received. If the scheduler does not support a reliable duplicate-protection contract or lookup after an uncertain response, an exception remains open for a coordinator; we do not assume that another call is harmless.

Why maintain a separate workflow at all? If an existing scheduling application already coordinates approvals, equipment and human exception tasks, it may be the simplest option. A separate orchestrator is justified when several independent systems need durable coordination across long waits and decisions, and the company does not want every integration to implement those responsibilities differently. The choice is between a concentrated process state that is easier to inspect and the additional integration and operational work required to keep that state synchronized with the source systems.

## A crew is due at eight
{: #walkthrough}

Return to installation F42. On Wednesday, the permit reaches revision five, with approval. The equipment has been reserved, and the scheduler confirms Friday at eight. We save the booking reference and show that result in the CRM. The customer makes arrangements based on the confirmed appointment.

On Thursday, the permit office withdraws approval at revision six. The workflow receives the update and immediately moves F42 into a blocked dispatch state. It opens a coordinator task to resolve the confirmed booking and the equipment reservation. Notice what we have not done yet: we have not claimed that the scheduler cancelled the booking, because the scheduling system owns that outcome.

<figure class="atlas-process-map" aria-labelledby="case-flow">
  <figcaption id="case-flow">A provisional slot becomes a customer commitment</figcaption>
  <ol class="atlas-process-map__steps">
    <li><strong>Wednesday</strong><span>Permit revision 5 approved</span><small>Confirm the slot when equipment and crew agree. Save the booking reference.</small></li>
    <li><strong>Thursday</strong><span>Revision 6 withdraws approval</span><small>Block dispatch. Open a reschedule task with current booking details.</small></li>
    <li><strong>Retry</strong><span>Old approval reappears</span><small>Ignore the older revision. Keep the work blocked and retain both events.</small></li>
    <li><strong>Friday</strong><span>Scheduler reply was lost</span><small>Look up the requested change by reference. Tell the customer what has actually been confirmed.</small></li>
  </ol>
</figure>

{% include labs/solution-choice.html %}

Now the older approval arrives again. The recorded permit revision is already six, so the new arrival cannot reopen the release gate. The coordinator then submits a reschedule request. The scheduler changes the booking, but the acknowledgement is lost. The workflow should not blindly request another change; it should reconcile that operation using its stable reference or send the uncertain action for review. The customer-facing status must distinguish that the installation is blocked from whether a new appointment is confirmed.

Suppose the CRM is temporarily unavailable. This does not restore permission to travel to the site. The workflow keeps the dispatch hold, makes the exception visible in the operational queue and retries the customer-status projection when the CRM returns. The projection is a view of the process, not the sole control preventing unsafe dispatch. An authorised operator cannot use a CRM status to bypass the permit decision.

## Change the process with jobs already waiting
{: #pilot-test}

An installation may take weeks or months to complete. The organisation changes its processes during that period. Imagine that a new workflow definition introduces another equipment validation after a confirmed booking. What happens to F42, which is already waiting for the coordinator? A new start would lose the relationship to the existing booking and might open another task.

[Camunda's process instance migration documentation]({{ page.source_links[2].url }}) describes how running instances can be moved to a different process definition, subject to mapping and supported-state constraints. Before choosing migration, ask whether the original instance can finish under its present process while the new version handles new requests. If a new safety or operational control must apply to open cases, design and test the transition explicitly: preserve the current task, the booking reference, recorded decisions and the owner. Do not assume that deploying a model automatically repairs work already in flight.

For a pilot, try one region and a small set of installation cases. Rehearse an approval withdrawal after confirmation, a delayed earlier approval, an expired provisional reservation, a lost scheduling response and a process version change with an active coordinator task. Compare the workflow's results with the manual scheduling queue. Measure unnecessary crew visits, currently blocked cases without an owner, time waiting for external approvals and the additional time the organisation takes to resolve exceptions. A shorter average process duration is not enough if it comes from releasing crews that should not travel.

The principle applies well beyond installations. Whenever an organisation coordinates an appointment, reservation or external approval, separate three things: permission, promise and outcome. What allows us to act now? What have we already promised? What actually happened in the system responsible for the action? Keep those answers independent and a disruption becomes a managed business exception rather than a chain of contradictory status changes.

**After listening: Trace a conditional appointment.** Review F42 with permit five approved, permit six withdrawn, a delayed repeat of five and an unconfirmed reschedule response. Identify which decision blocks dispatch, who owns the booking outcome and who should contact the customer. A local sequential state model passed thirteen prepared permit, stale-event and uncertain-booking checks. This did not run a real scheduler, test a live permit service or establish safety of an actual site.

## Update log

- **24 December 2026:** Expanded the narrated permit, booking and dispatch decision, exception ownership and workflow-version migration case.
