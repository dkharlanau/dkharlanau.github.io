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
last_modified_at: '2026-12-24'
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

A billing event should request a fresh entitlement decision, not directly grant permission to an application user. Subscription management and authorization are related responsibilities, but combining them into a single flag creates a subtle risk whenever events are delayed or arrive more than once.
{: .journal-lead}

Imagine a software product with a paid export feature. A customer belongs to workspace W7 and has an active export entitlement. At ten minutes past ten, a support engineer notices that a user can still export a report even though the entitlement has ended. The integration logs contain two successfully delivered billing notifications. One says the feature ended, the other refers to an earlier renewal. The renewal notification arrived later.

It would be tempting to issue another update that switches the export button off. That might correct the symptom, but it does not solve the architecture problem. The application cannot treat the latest received billing notification as if it were the current subscription state. And even an active subscription does not mean that every member of a workspace is allowed to export its data.

[Stripe's Entitlements announcement]({{ page.source_links[0].url }}) describes a way to associate product features with purchased plans. The product's own application still has to decide how those features relate to its workspaces and users. Our case is intentionally small: one billing customer maps to one workspace, and the application protects one export capability. We can investigate what changes as the model becomes more complicated, without confusing enterprise access management with the billing integration.

## Give the billing event a smaller job
{: #problem}

Start with the question that the export endpoint must answer. Is the person authenticated? Are they still a member of the requested workspace? Does their role permit export? And is the workspace currently entitled to use the paid feature? These are separate conditions. A customer can pay for an export feature while a particular guest user has no right to access the workspace's documents.

Billing owns the paid feature assignment. The application owns workspace membership, roles and the object that is being exported. The protected API has to combine those responsibilities at the point where the action is requested. A front-end button can accurately display the last known available features, but hiding or showing a button is not an authorization mechanism.

There is another important distinction between an event and a state. [Stripe's webhook guide]({{ page.source_links[1].url }}) explains that notifications can be delivered more than once and not necessarily in their original order. An event ID can identify a repeated delivery, but two different events can refer to different observations of the same customer. Timestamps are useful for audit purposes and do not provide a reliable ordering mechanism for all provider events. In particular, they may have the same timestamp.

I would use a notification that concerns subscription features as a signal that our local understanding might be stale. We do not need to translate every event type into an irreversible change of access. Fetch the current active entitlement assignment for the relevant billing customer and reconcile that complete assignment with the application. If the cost or latency of retrieving state is high, coalesce repeated refresh requests in a controlled way, but make sure a newer outstanding request cannot disappear when an older job finishes.

## Where would I store the answer?
{: #architecture}

There are four responsibilities in the proposed design. First is a webhook receiver, which accepts authenticated notifications from the billing provider. Second is a durable work queue for processing refresh requests. Third is a reconciliation worker, responsible for obtaining the billing assignment and updating the local entitlement record. Fourth is a protected application endpoint that checks feature eligibility alongside its own access rules.

The receiver verifies the signature on the original request body using the provider's supported library and the correct endpoint secret. A JSON object that claims to be from Stripe is not proof of its origin. The receiver must also use the correct provider account and test or production context when resolving the event. It should not accept a customer identity from an untrusted browser request as a reason to change a workspace's subscription record.

{% include labs/solution-architecture.html %}

Once the receiver has established that a notification is genuine and belongs to the intended integration, record its stable event identity and arrange durable processing before acknowledging it successfully. If it acknowledges and then loses the only record of the pending refresh, we may never learn about the change. If event deduplication and queue publication occur in separate systems, use a recoverable inbox or another durable transition; do not mark the event as finished while the request can still be lost. The queue payload only needs the information required for reconciliation. Financial records and secret keys do not belong in routine application logs.

The reconciliation worker obtains the customer's [active entitlements]({{ page.source_links[2].url }}) using the billing provider's API. It validates the account-to-workspace mapping and reads the complete result, handling all relevant pages of the response. It then saves the normalized feature assignment, a local reconciliation revision and the time of the last successfully completed check. The local revision identifies a particular change to the application's stored observation; it is not the billing provider's business version.

[AWS Lambda with Amazon SQS]({{ page.source_links[3].url }}) is one possible implementation for such a worker. The queue can redeliver a record. A worker may process a batch and fail on one message. Verify that your configuration handles retries and, where used, partial batch failures correctly. Replaying a complete verified assignment is easier to reason about than toggling a Boolean each time an event arrives. The same operation can be run again without inverting a feature that was already turned off.

There is a race to consider. A worker reads an active assignment from the provider and then is suspended. Another worker reads a newer observation in which export is absent and commits it to the local database. The older worker wakes up and tries to store what it read earlier. If we do not protect that local write, we can reopen the feature.

I would use a conditional update against the local reconciliation revision, or serialize refreshes for the same workspace with a durable, correctly enforced ownership mechanism. For a conditional-update design, the older worker presents the revision it observed before reading the provider; if another refresh has updated that revision, the write fails and it must start again with a fresh provider lookup. This protects our local write from an already superseded local observation. It does not prove that the remote provider response is itself globally consistent or that pagination observed an atomic snapshot. Read the provider's contract and keep a freshness policy and periodic reconciliation. If strict immediate revocation is a requirement, an asynchronous cache alone is not a sufficient guarantee.

## Replay a renewal after the feature ends
{: #walkthrough}

Picture W7 just before the subscription feature expires. At ten o'clock the export feature is active, and the local entitlement revision is forty. An older worker reads that active list and stalls. At one minute past ten, a second worker obtains the current assignment, which no longer includes export. It records revision forty-one.

At four minutes past ten, the earlier renewal notification arrives or the stalled worker resumes. These are two different cases with the same underlying concern. The late notification should initiate a new lookup rather than reapply a historical grant. The stalled worker attempting to save its earlier result should fail its conditional write because the revision has changed. On recovery, it obtains the current assignment and records only a complete accepted observation.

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

The protected export endpoint reads the latest allowed feature state and verifies the user's current membership and permission to export that particular data. It does not trust the browser's button state or treat a valid authentication token as a current paid entitlement. If exports run asynchronously, define at what time authorization is required, including when a completed file can be downloaded. Check again at any business-defined sensitive boundary where access might have been revoked. Keep those rules explicit instead of assuming all long-running operations have the same policy.

## When “empty” is a dangerous answer
{: #pilot-test}

An empty successful entitlement assignment is different from an incomplete response. Suppose the API returns the first page, the worker knows another page is available, and the next request times out. Do not replace the existing entitlement assignment with the partial list. Preserve the last completed observation and record that the refresh was incomplete. In the authorization layer, apply the agreed freshness rule.

This is a product and security choice. For this pilot, assume the product owner accepts a five-minute maximum age for a completed local observation when granting a paid export, subject also to current membership checks. After that age, the feature waits for a successful refresh rather than granting access from potentially stale information. That reduces the exposure to stale access, but it may inconvenience an entitled paying user during a provider outage. High-risk capabilities may require a stricter check; less sensitive document viewing may have a different policy. Decide those requirements before choosing a cache duration.

Test an older notification arriving after cancellation, duplicate delivery, a concurrent refresh, an interrupted paginated read and a user who loses workspace membership while the paid entitlement remains active. Finally, withhold a notification entirely. A scheduled reconciliation against current provider state gives us a way to detect such missed changes, rather than relying on a queue that never received the event.

Measure incorrect grants, incorrectly denied eligible requests, age of the last complete observation and time to recover from a failed refresh. Agree acceptable limits and a rollback or hold decision before extending the pilot to more features. Do not claim immediate revocation from a system that explicitly tolerates a cache window.

My three-part model for this architecture is purchase, permission and freshness. Billing tells us which feature the workspace has purchased. The application tells us who may exercise it. Freshness tells us whether our observation is reliable enough for this particular action. Conflating those three turns normal integration delays into access-control defects.

**After listening: Separate a grant from authorization.** Compare a complete active entitlement list, a partial list following a failed second page and a revoked member with a still-active paid feature. Then replay a worker's old observation after the local revision has changed. The twelve prepared checks covered incomplete results, stale writes, freshness and membership; no Stripe, Lambda, authentication service or concurrent database boundary was tested.

## Update log

- **24 December 2026:** Expanded narrated entitlement reconciliation, duplicate and stale updates, freshness, and independent authorization.
