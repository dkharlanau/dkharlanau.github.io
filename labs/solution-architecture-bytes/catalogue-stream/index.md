---
layout: solution-study
breadcrumb_label: Search after a product withdrawal
study_sections:
- id: problem
  label: Publication rule
- id: architecture
  label: Systems and ownership
- id: walkthrough
  label: Replay P42
  exercise: true
- id: pilot-test
  label: Acceptance test
- id: study-title
  label: Practice questions
title: Keeping marketplace search current with Kafka and OpenSearch
description: A seller withdraws a listing while search is catching up. Trace the database change, event delivery,
  index rebuild and final checkout decision.
permalink: /labs/solution-architecture-bytes/catalogue-stream/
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
search_intent: Keeping marketplace search current with Kafka and OpenSearch architecture, alternatives, failure
  tests and pilot size
career_impact: mapped
career_skills:
- integration-patterns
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
  date: '2026-03-04'
  organisation: Amplitude
  kind: Engineering account
  finding: Amplitude describes the difficulty of keeping a separate search index aligned with frequently changing
    source data.
  question: How can a marketplace stop an older product version returning during an index rebuild?
source_links:
- title: Amplitude and AWS · Keeping a search index in sync
  url: https://aws.amazon.com/blogs/big-data/how-amplitude-implemented-natural-language-powered-analytics-using-amazon-opensearch-service-as-a-vector-database/
- title: Debezium · Outbox Event Router
  url: https://debezium.io/documentation/reference/stable/transformations/outbox-event-router.html
- title: OpenSearch · External document versioning
  url: https://docs.opensearch.org/latest/api-reference/document-apis/index-document/
related:
- /labs/solution-architecture-bytes/subscription-access/
- /labs/solution-architecture-bytes/trip-recovery/
# ai-discovery-managed:start
primary_topic: "solution-architecture"
ai_sidecar: "/ai/pages/labs--solution-architecture-bytes--catalogue-stream.json"
semantic_links:
  - type: "parent_context"
    title: "Solution Architecture Bytes — enterprise solution studies"
    url: "/labs/solution-architecture-bytes/"
  - type: "related_topic"
    title: "Subscription access with Stripe Entitlements and AWS Lambda"
    url: "/labs/solution-architecture-bytes/subscription-access/"
  - type: "related_topic"
    title: "Rebooking a disrupted trip with Temporal and Python"
    url: "/labs/solution-architecture-bytes/trip-recovery/"
# ai-discovery-managed:end
---
# Keeping marketplace search current with Kafka and OpenSearch

{% include labs/solution-byline.html %}

A seller withdraws listing P42 at 09:04. I still have it open in a browser tab. If I press Buy at 09:05, which service gets the last word?
{: .journal-lead}

[Amplitude’s account of synchronising search]({{ page.source_links[0].url }}) made me think about the cost of a stale result. Their example concerns analytics. In my marketplace example, an old result can turn into an order.

## Two writes that belong together
{: #problem}

I would store the withdrawal and a small outbox row in the same PostgreSQL transaction. Give the message an event ID, a merchant ID, the listing ID, revision 18 and the new visibility state. A failed commit leaves neither change behind. Publication to Kafka happens later.

With the [Debezium outbox router]({{ page.source_links[1].url }}), I would use a stable listing key that includes the merchant. The consumer applies the business revision at the index boundary. Two sellers may both call a product P42. Losing the merchant in the key is more serious than a delayed update.

## What happens between a seller edit and a search hit?
{: #architecture}

The catalogue owns whether a sale may proceed. I would keep the search document small enough to rebuild from a snapshot and the change stream.

{% include labs/solution-architecture.html %}

[OpenSearch external versioning]({{ page.source_links[2].url }}) lets me reject an older version while the newer document exists. I would keep revision 18 as a hidden document through the replay window. If I erase the only record of 18, a rebuild from 17 can look perfectly reasonable.

I would give the index writer permission to update the search index only. For a failure test, send P42 from two merchants and retry the first withdrawal under the second merchant’s identity. The integration must quarantine the mismatch. The catalogue owner needs both keys to investigate it.

There is a cost to my choice. A hidden document takes space and every public query must exclude it. I would enforce that filter at the search interface and test autocomplete as well as the results page.

## Rebuild the index while a withdrawal is in flight
{: #walkthrough}

<figure class="atlas-process-map" aria-labelledby="case-flow">
  <figcaption id="case-flow">The order of receipt is a poor guide to publication order</figcaption>
  <ol class="atlas-process-map__steps">
    <li><strong>Snapshot</strong><span>P42 at 17</span><small>A fresh index starts with the item visible. Keep it out of public traffic.</small></li>
    <li><strong>Seller</strong><span>Revision 18</span><small>The withdrawal commits. Capture the stream position for the rebuild.</small></li>
    <li><strong>Consumer</strong><span>18, then 17</span><small>Apply the hidden state and reject the late snapshot write. Compare the new index with the live catalogue.</small></li>
    <li><strong>Checkout</strong><span>Old browser tab</span><small>Revalidate the item with the catalogue at order acceptance. Decline a withdrawn listing.</small></li>
  </ol>
</figure>

{% include labs/solution-choice.html %}

## The number I would put beside search latency
{: #pilot-test}

Measure the delay from the catalogue commit to the last visible search hit. Separately count accepted orders for withdrawn revisions. The first tells Operations how stale discovery can get. A single occurrence of the second stops my pilot.

I would also interrupt the change feed until its retained history runs out. If the rebuild cannot bridge the gap from the snapshot, discard the candidate index, take a new consistent snapshot and reconcile before switching traffic.
