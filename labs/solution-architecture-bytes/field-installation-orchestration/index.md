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
last_modified_at: '2026-12-16'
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

The customer has taken Friday off for an installation. A supplier has reserved the equipment and the crew is on the calendar. On Thursday afternoon, the permit office withdraws approval. Which record changes first?
{: .journal-lead}

[Camunda’s thermondo case study]({{ page.source_links[0].url }}) describes how the company connects installation workflows with Salesforce cases. I’m using an electricity upgrade as the example here. The permit register owns permission to work. The scheduling system owns the booking. The customer’s case needs to explain the gap when those two records disagree.

## A booking is a promise with conditions
{: #problem}

The scheduler can reserve a provisional slot while a permit is pending. Confirming the slot and releasing the crew require a currently valid approval and the right equipment. Decide which of those transitions actually sends a message or changes a booking. Ask the customer service owner to agree how an approval withdrawal is described to the customer.

Give each external decision a revision. If a withdrawal arrives late, an older approval cannot make the appointment ready again. Recheck the permit at dispatch and route cases with stale evidence to a coordinator. A late reply must have somewhere to go even after the original workflow timer has expired.

## Where Salesforce ends and the workflow begins
{: #architecture}

Salesforce holds the customer case. The workflow tracks parallel requirements and deadlines. The scheduling integration records the permit and equipment revisions and asks the scheduling system to act. [Camunda user tasks]({{ page.source_links[1].url }}) can put a reschedule decision in a human work queue. I would assign it to the team that can reach the crew and the customer.

{% include labs/solution-architecture.html %}

The arrows trace the decision to the scheduler. The receipt comes back by operation reference and updates the workflow, which projects a customer-facing status. A CRM outage can leave the customer status behind. The dispatch risk comes from using that stale projection to release a blocked job. Restrict booking permission to the adapter and make any operator override visible in the case.

## A crew is due at eight
{: #walkthrough}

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

## Change the process with jobs already waiting
{: #pilot-test}

Run a pilot in one region against a manual scheduling queue. Count unnecessary visits and cases without an owner. Measure time blocked on external approval separately from time waiting for an internal reschedule. Rehearse a lost reply after the scheduler updates the booking and the same withdrawal delivered twice.

Deploy a revised process while F42 waits for the coordinator. The safer choice for a pending reschedule may be to finish on the original version. Decide which cases justify migration. [Camunda’s migration documentation]({{ page.source_links[2].url }}) describes constraints on moving active instances. Rehearse the exact waiting state before choosing. Pause the rollout if the change loses the task or cancels the booking twice.
