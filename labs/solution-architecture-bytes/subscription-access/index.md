---
layout: solution-study
breadcrumb_label: Subscription access after cancellation
study_sections:
- id: problem
  label: Access policy
- id: architecture
  label: Systems and ownership
- id: walkthrough
  label: Replay W7
  exercise: true
- id: pilot-test
  label: Handle uncertainty
- id: study-title
  label: Practice questions
title: Subscription access with Stripe Entitlements and AWS Lambda
description: Design a subscription access service that handles late Stripe events, duplicate deliveries and
  partial failures without reopening a cancelled feature.
permalink: /labs/solution-architecture-bytes/subscription-access/
author: Dzmitryi Kharlanau
content_model: architecture
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_modified_at: '2026-12-16'
last_reviewed: '2026-12-16'
review_method: Agent review of public sources and the proposed design. The scenario and pilot size are illustrative.
  No implementation or measured result is claimed.
search_intent: Subscription access with Stripe Entitlements and AWS Lambda architecture, alternatives, failure
  tests and pilot size
career_impact: mapped
career_skills:
- integration-recovery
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
  date: '2024-04-24'
  organisation: Stripe
  kind: Product announcement
  finding: Stripe introduced an Entitlements API to associate product features with billing plans.
  question: How would a software vendor reconcile its own access records when notifications arrive out of
    sequence?
source_links:
- title: Stripe Sessions · Feature entitlements
  url: https://stripe.com/blog/biggest-updates-sessions-2024
- title: Stripe · Webhook delivery
  url: https://docs.stripe.com/webhooks
- title: Stripe · Active entitlements
  url: https://docs.stripe.com/billing/entitlements
- title: AWS · Lambda with Amazon SQS
  url: https://docs.aws.amazon.com/lambda/latest/dg/with-sqs.html
related:
- /labs/solution-architecture-bytes/catalogue-stream/
- /labs/solution-architecture-bytes/trip-recovery/
# ai-discovery-managed:start
primary_topic: "solution-architecture"
ai_sidecar: "/ai/pages/labs--solution-architecture-bytes--subscription-access.json"
semantic_links:
  - type: "parent_context"
    title: "Solution Architecture Bytes — enterprise solution studies"
    url: "/labs/solution-architecture-bytes/"
  - type: "related_topic"
    title: "Keeping marketplace search current with Kafka and OpenSearch"
    url: "/labs/solution-architecture-bytes/catalogue-stream/"
  - type: "related_topic"
    title: "Rebooking a disrupted trip with Temporal and Python"
    url: "/labs/solution-architecture-bytes/trip-recovery/"
# ai-discovery-managed:end
---
# Subscription access with Stripe Entitlements and AWS Lambda

{% include labs/solution-byline.html %}

At 10:01 the customer loses the export feature. At 10:04 an old notification reaches the application. The support team sees two successful deliveries and a button that should have disappeared.
{: .journal-lead}

[Stripe’s Entitlements announcement]({{ page.source_links[0].url }}) suggests a useful division of work. Billing can describe the features a customer has purchased. The application still has to decide which workshop, account and user may use them.

## Give the billing event a smaller job
{: #problem}

For this example, one billing customer maps to one workspace. Access requires both an active export entitlement and membership with export permission. A second workspace under the same billing customer would change the mapping and the pilot size.

I would use the event as a request to check current state. [Stripe’s webhook guide]({{ page.source_links[1].url }}) describes duplicate and unordered delivery. A unique event ID filters a repeated delivery, but an older event can have a perfectly valid ID of its own.

## Where would I store the answer?
{: #architecture}

The receiving endpoint verifies the notification and acknowledges it after durable queue acceptance. I would put the customer reference and event ID on the queue and keep financial details out of application logs.

{% include labs/solution-architecture.html %}

The worker captures the local revision before fetching [active entitlements]({{ page.source_links[2].url }}). If a concurrent refresh wins, it discards the old result and starts again. The [Lambda and SQS integration]({{ page.source_links[3].url }}) can deliver records more than once. Replaying the complete assignment is easier to reason about than toggling a flag.

The hard choice is how long to trust a cached grant. Suppose the product owner accepts a five-minute window for this pilot. At minute six, block the paid export until a fresh check succeeds. That limits the risk of stale access but can also delay a paying customer. I would count those delays alongside incorrect grants.

## Replay a renewal after the feature ends
{: #walkthrough}

<figure class="atlas-process-map" aria-labelledby="case-flow">
  <figcaption id="case-flow">The product has one protected export capability</figcaption>
  <ol class="atlas-process-map__steps">
    <li><strong>10:00</strong><span>Feature active</span><small>W7 holds revision 40. A worker reads the active feature list and stalls.</small></li>
    <li><strong>10:01</strong><span>Feature ends</span><small>A new worker sees no export entitlement and commits revision 41.</small></li>
    <li><strong>10:04</strong><span>Late write</span><small>The old worker tries to update revision 40. Its condition fails. A fresh read still excludes export.</small></li>
    <li><strong>Support</strong><span>Check the endpoint</span><small>An old browser tab attempts an export. The server rejects it and shows the last successful check.</small></li>
  </ol>
</figure>

{% include labs/solution-choice.html %}

## When “empty” is a dangerous answer
{: #pilot-test}

Interrupt the second page of a feature lookup. An empty list and an incomplete list deserve different records. For this pilot a stale paid export waits for verification, while ordinary document viewing follows its own rule. Agree the permitted age with the product owner.

I would run a scheduled comparison as well. A queue can recover a failed message. It cannot recover a notification the endpoint never received.
