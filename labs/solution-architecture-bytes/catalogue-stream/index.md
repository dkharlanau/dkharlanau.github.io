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
last_modified_at: '2026-12-24'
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

Search should help a customer discover a product. It should not decide whether the customer is still allowed to buy that product. This distinction between a read model and the system that owns a business decision becomes important when we have to serve millions of search requests while the catalogue keeps changing.
{: .journal-lead}

Imagine a seller who withdraws a product listing called P42 at four minutes past nine. A customer found the listing a few minutes earlier and still has the product page open in a browser tab. At five minutes past nine, the customer presses Buy. The search index has not processed the withdrawal yet. According to the document in that index, P42 is visible and available.

Should the marketplace accept the order? A fast search response is not proof that the product is still available. Unless the business deliberately offers a separate reservation that guarantees availability, the service that accepts the order must check the current catalogue decision. This is where the responsibility of an architectural component becomes more important than its technology.

[Amplitude's account of synchronising search]({{ page.source_links[0].url }}) describes how a separate search index can support analytical queries while the underlying source data keeps changing. Their example concerns analytics. Our marketplace example uses the same general problem of keeping derived views current, but the consequence of an old view is different. A recommendation or search result could lead to a purchase that the seller no longer intends to fulfil.

## Two writes that belong together
{: #problem}

Begin with a simple catalogue service. It maintains the listing identity, seller, visibility, description and a business change revision. A database transaction updates the authoritative listing. Search is a separate view because the marketplace needs suitable indexing and fast discovery.

We need a reliable way to tell the index when a document changes. One tempting implementation saves the withdrawal to the catalogue, then publishes an event directly to a message broker. What happens if the database commits successfully but the application stops before publication? The authoritative record is now withdrawn, but the search service may never hear about it. Reversing the order has the opposite risk: an event can describe a withdrawal that the catalogue transaction later rolls back.

I would store the listing change and an outbound event in the same local PostgreSQL transaction. That is the transactional outbox pattern. Once the transaction commits, a connector can read the recorded event and publish it. A failed transaction leaves neither change behind. This does not make publication instantaneous or prevent the connector from delivering a message again. It gives the catalogue a durable record of the change that needs to reach other components.

A [Debezium outbox router]({{ page.source_links[1].url }}) can convert committed outbox records into messages for Kafka. Keep the event identity, the seller identity, the listing identity, the business revision and the resulting visibility state. Use a stable key that represents the listing within its seller scope. P42 may be unique for a seller but not across the marketplace. If two sellers use the same local identifier, their records must not overwrite one another.

Kafka can maintain an ordered record sequence within a partition. Keying related events correctly helps keep one listing's changes together. But a rebuild can also receive data from an older database snapshot, a worker can retry, and multiple delivery paths can introduce observations that do not arrive in the same order as the business changes. I would not rely on message arrival time alone to decide which listing state is current. The application needs an authoritative, increasing revision for that listing.

## What happens between a seller edit and a search hit?
{: #architecture}

The catalogue service owns the authoritative state. The event relay and Kafka transport committed changes. An index writer consumes those changes and builds a search document that is suitable for discovery. The search API reads the document from OpenSearch. And checkout is a separate business operation that must use the current catalogue result when accepting a purchase.

{% include labs/solution-architecture.html %}

Suppose P42 is currently at revision seventeen and visible. The seller withdraws it, producing revision eighteen with visibility disabled. The index writer receives eighteen and applies its hidden state. A delayed revision seventeen arrives afterwards. What should happen? The document needs a version check that rejects seventeen even though it arrived later.

[OpenSearch external versioning]({{ page.source_links[2].url }}) supports indexing with an explicit version and a policy that accepts a strictly greater version, or a greater-or-equal version. I would prefer strict version comparison for this case. A duplicate of the same revision should have the same meaning, and an unexpected different payload with that same revision is a conflict to investigate. Blindly accepting equal-version writes can hide an inconsistent producer. Neither Kafka offsets nor wall-clock times are automatically equivalent to the listing's business revision.

A withdrawal also raises a storage question. If we physically delete the index document and forget its last version, what prevents a stale snapshot of revision seventeen from recreating a visible document? The new index may know nothing about eighteen. I would keep a minimal hidden record or a durable record of the withdrawn listing's latest revision until the replay and rebuild conditions make removal safe. This is sometimes called a tombstone: a small marker saying a record is no longer visible at a particular revision. Here I mean a business-state marker with its revision, not the special null-valued Kafka record used by log compaction. A hidden record is not a new public product; filter it out at the search boundary, including autocomplete, suggestions and any export that exposes listings.

There is a design choice here. Keeping state markers and validating every query takes storage and implementation effort. Deleting records immediately is simpler, but then the rebuild needs a separate authoritative revision history that prevents an older state returning. For a store with a tiny catalogue and simple search needs, a database-backed query may provide a better starting point than operating a separate index and streaming pipeline. The need for richer search, higher throughput or independent scaling could justify the index. A separate search system introduces a consistency problem that must have an owner.

The index writer should have the minimum permissions needed to update its index, not access to modify the catalogue or create an order. Validate that the seller and listing identity in the event agree with the trusted routing context and the target document key. If the identities disagree, quarantine the event for the catalogue integration owner. Even if the sender produced a well-formed event, a cross-seller overwrite is a serious security and data-integrity error.

## Rebuild the index while a withdrawal is in flight
{: #walkthrough}

Return to P42. We want to build a new search index without interrupting the marketplace. We begin with a consistent snapshot of the catalogue at a known boundary in the change stream. P42 appears in that snapshot at revision seventeen and visible. The new index is not yet serving public traffic.

While the snapshot is being loaded, the seller withdraws P42. The catalogue transaction commits revision eighteen and the outbox event records that change. The index writer consumes eighteen. A slower snapshot-loading worker then attempts to write seventeen. The revision check must prevent the older visible state from replacing the withdrawal.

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

The difficult part is showing that the candidate index has every change it needs. A rebuild must have a consistent source snapshot and a corresponding change-stream boundary. The catch-up process must cover the complete interval after that boundary, including withdrawals. If the stream no longer retains some of the necessary events, version comparison does not recreate missing information. Discard the candidate, obtain a new consistent snapshot with a usable boundary, and reconcile before switching the search traffic. A low queue depth does not by itself prove that the rebuild is complete.

Now consider the customer who still has the old page open. The index writer may have done everything correctly and the customer's browser may remain stale. Checkout checks the authoritative catalogue state at acceptance. We must not put an unguarded network call between a check and a later unconditional order creation, because a withdrawal can occur during that gap. The order-acceptance design needs a defined business boundary: for example, an atomic validation and reservation in the authoritative service, or a documented reservation contract that determines how withdrawal affects existing reservations. If current eligibility cannot be established, do not silently accept from the search result.

## The number I would put beside search latency
{: #pilot-test}

Start with one group of sellers and a small test catalogue. Rehearse a withdrawal followed by a late update, a duplicate with a conflicting payload, two sellers using the same listing identifier and the switch to a rebuilt index. Test all public discovery paths, not only the main results page. Use a prepared old browser view and verify that the purchase is rejected after withdrawal unless the separate business reservation policy explicitly allows it.

Two measurements answer different questions. First, measure how long public search remains stale after a committed change, including the delay to refresh the index. Indexing a document successfully does not necessarily mean it is immediately visible to search. Second, count business acceptance decisions that incorrectly allow withdrawn listings under the agreed rules. A short search delay is an operational target. An incorrect purchase acceptance is a critical failure that should stop the pilot. Improving the first measurement does not compensate for the second.

The core lesson is that a derived read model can be temporarily behind without becoming the authority for business decisions. Version the changes, retain enough evidence to rebuild safely, and enforce the actual purchase conditions at their owner. That is a much stronger architecture than simply trying to make every search update arrive faster.

**After listening: Rebuild after a withdrawal.** Build a prepared state record for seller A's P42 at revision seventeen and apply a withdrawal at eighteen. Replay seventeen, repeat eighteen with the same state, repeat eighteen with a conflicting state, and try another seller's identity. Work out which version remains visible and why checkout must independently check authority. Thirteen prepared projection and acceptance checks passed in a local sequential model, not in Kafka, OpenSearch or a real marketplace.

## Update log

- **24 December 2026:** Expanded narrated projection versioning, withdrawal markers, rebuild boundaries and authoritative checkout.
