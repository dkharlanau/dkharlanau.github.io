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
last_modified_at: '2026-12-29'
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

## Three different signs that a rebuilt index is ready

Suppose the team wants to switch public search to the new index at ten past nine. The Kafka monitor shows that the consumers have caught up. The index writer reports success. Can we now move search to the new index?

I would ask the team to show three different pieces of evidence. The first is that the required stream interval has been resolved. The second is that its effects are in the intended index. The third is that a search request can actually see the expected result there. A green indicator at one of these boundaries says little about the next one.

Return to our seller and product P42. There are two Kafka partitions in this example. A partition is an independently ordered portion of a stream. One has carried the withdrawal of P42. The other has carried a change to a product that is still visible. The rebuild coordinator records a required position for each partition at an agreed source boundary. It does not compare the numbers between partitions. An offset of one hundred in the first partition and ten in the second is not a sign that the first partition is ahead in business time.

The consumer can receive a record and ask OpenSearch to apply it. If the application commits its Kafka position before it has checked the index result, a successful offset commit may conceal unfinished work. The same problem appears when the application uses a bulk request to write many documents at once. Some items in that response can succeed while another fails. A general success message from the worker cannot replace the individual outcomes. A strict version conflict needs investigation or proof that the required state has already been superseded; it is not automatically a reason to skip the event.

I would maintain an application-level record of resolved progress for the candidate index. A position can move forward when the required business effects before it have been accounted for, including an explicitly verified supersession. If a worker finishes later records before an earlier failed item, the progress marker cannot move across that gap. This is different from the consumer's fetch position. It is also not a request to manufacture events for missing numeric offsets: Kafka can skip offset numbers for legitimate reasons. The important thing is the eligible work observed in the defined stream interval.

Now consider the third piece of evidence. Our writer has successfully stored the withdrawal, but a search still returns P42. Search indexes prepare their internal data for queries during a process called refresh. In OpenSearch, a document can be retrieved using its identifier before the new version is visible to a search query. Reading it directly by identifier and searching for it are different operations. For a controlled cutover, we can wait for the relevant refresh, check the actual search path, and compare the result against our agreed snapshot.

Why check a product that should remain visible as well as the withdrawn product? If the search filter is broken and hides every product, P42 will disappear, but the new index is not healthy. The visible product gives us a positive control. We must also know which candidate received the query and which boundary it represents. There is little value in an earlier successful test of yesterday's index.

An alias is a stable name that points to an index. OpenSearch can remove and add the alias in one atomic operation. That avoids a separate interval in which we accidentally point to no index, but it does not make the candidate complete. It is the last step, not the readiness test. A controller must ensure that its evidence still belongs to the cutover it is about to perform. If changes are allowed during that preparation, it must have an explicit handover for later events, including updates that occur after our agreed boundary. For a small controlled trial, we can briefly pause source edits and catch up to a fixed boundary. For a busy marketplace, the business may reject such a pause; we would need a different, tested handover design.

The principle is useful beyond searching products. Before handing traffic to any derived view, distinguish what was received, what was resolved and what can actually be observed by the consuming application. Keep the authority for accepting an order where it belongs, even after all three pieces of evidence agree.

## The number I would put beside search latency
{: #pilot-test}

Start with one group of sellers and a small test catalogue. Rehearse a withdrawal followed by a late update, a duplicate with a conflicting payload, two sellers using the same listing identifier and the switch to a rebuilt index. Test all public discovery paths, not only the main results page. Use a prepared old browser view and verify that the purchase is rejected after withdrawal unless the separate business reservation policy explicitly allows it.

Two measurements answer different questions. First, measure how long public search remains stale after a committed change, including the delay to refresh the index. Indexing a document successfully does not necessarily mean it is immediately visible to search. Second, count business acceptance decisions that incorrectly allow withdrawn listings under the agreed rules. A short search delay is an operational target. An incorrect purchase acceptance is a critical failure that should stop the pilot. Improving the first measurement does not compensate for the second.

The core lesson is that a derived read model can be temporarily behind without becoming the authority for business decisions. Version the changes, retain enough evidence to rebuild safely, and enforce the actual purchase conditions at their owner. That is a much stronger architecture than simply trying to make every search update arrive faster.

**After listening: Rebuild after a withdrawal.** Build a prepared state record for seller A's P42 at revision seventeen and apply a withdrawal at eighteen. Replay seventeen, repeat eighteen with the same state, repeat eighteen with a conflicting state, and try another seller's identity. Work out which version remains visible and why checkout must independently check authority. Thirteen prepared projection and acceptance checks passed in a local sequential model, not in Kafka, OpenSearch or a real marketplace.

### Separate the stream receipt from search readiness

In this offline extension, the coordinator has a fixed, held source boundary. The approved plan requires a resolved **exclusive** position of 121 for partition 0 and 9 for partition 1. A resolved position is application-owned evidence that eligible work before it has been accounted for. It is not a Kafka fetch or commit position, and arbitrary numeric offset gaps are not evidence of missing records.

The fixture assumes trusted receipts from the chosen candidate index and a controlled, fixed handover boundary. The refresh observation concerns that same candidate and interval. The two search observations are taken after refresh via the intended search path: seller A's P42 must not appear and a known control listing must still appear. The boundary flag stands in for a coordinator guarantee, not a locking mechanism. A real cutover must hold the appropriate coordination control until the switch, or reissue and revalidate the plan before performing it.

Save as `index_readiness.py` and run `python3 index_readiness.py`.

~~~python
"""An offline cutover receipt model; not Kafka/OpenSearch client code."""
from dataclasses import dataclass, replace
from itertools import product

@dataclass(frozen=True)
class Plan:
    candidate: str = "catalogue-v2"
    fence: str = "cutover-7"
    # Exclusive positions, in independent partitions.
    target: tuple = ((0, 121), (1, 9))

@dataclass(frozen=True)
class Receipt:
    candidate: str = "catalogue-v2"
    fence: str = "cutover-7"
    # Trusted application evidence of complete resolved prefixes,
    # not broker fetch/commit offsets.
    resolved: tuple = ((0, 121), (1, 9))
    refresh_ok: bool = True
    probe_candidate: str = "catalogue-v2"
    probe_fence: str = "cutover-7"
    withdrawn_hit: bool = False
    control_hit: bool = True
    # The coordinator still holds this controlled source boundary.
    boundary_held: bool = True

def positions(rows):
    out = {}
    for partition, position in rows:
        if (type(partition) is not int or partition < 0 or
                type(position) is not int or position < 0 or partition in out):
            return None
        out[partition] = position
    return out

def ready(plan, proof):
    target, resolved = positions(plan.target), positions(proof.resolved)
    if not target or resolved is None or resolved.keys() != target.keys():
        return "hold: scope"
    if (proof.candidate, proof.fence) != (plan.candidate, plan.fence):
        return "hold: receipt identity"
    if proof.boundary_held is not True:
        return "hold: boundary released"
    # Fixed fence exercise: records beyond the held plan are not part of
    # this receipt. A changed boundary needs a new plan.
    if any(resolved[p] != target[p] for p in target):
        return "hold: unresolved or changed interval"
    if proof.refresh_ok is not True:
        return "hold: refresh not established"
    if (proof.probe_candidate, proof.probe_fence) != (plan.candidate, plan.fence):
        return "hold: probe identity"
    if proof.withdrawn_hit is not False or proof.control_hit is not True:
        return "hold: search behavior"
    return "eligible for guarded switch"

def checks():
    plan, good = Plan(), Receipt()
    cases = [
        ({}, "eligible for guarded switch"),
        ({"resolved": ((1,9),(0,121))}, "eligible for guarded switch"),
        ({"resolved": ((0,120),(1,9))}, "hold: unresolved or changed interval"),
        ({"resolved": ((0,121),(1,8))}, "hold: unresolved or changed interval"),
        ({"resolved": ((0,122),(1,9))}, "hold: unresolved or changed interval"),
        ({"resolved": ((0,121),)}, "hold: scope"),
        ({"resolved": ((0,121),(1,9),(2,3))}, "hold: scope"),
        ({"resolved": ((0,121),(1,8),(1,9))}, "hold: scope"),
        ({"resolved": ((0,121),(1,9.0))}, "hold: scope"),
        ({"resolved": ((0,121),(True,9))}, "hold: scope"),
        ({"candidate":"catalogue-v1"}, "hold: receipt identity"),
        ({"fence":"cutover-6"}, "hold: receipt identity"),
        ({"boundary_held":False}, "hold: boundary released"),
        ({"boundary_held":None}, "hold: boundary released"),
        ({"refresh_ok":False}, "hold: refresh not established"),
        ({"refresh_ok":None}, "hold: refresh not established"),
        ({"probe_candidate":"catalogue-v1"}, "hold: probe identity"),
        ({"probe_fence":"cutover-6"}, "hold: probe identity"),
        ({"withdrawn_hit":True}, "hold: search behavior"),
        ({"control_hit":False}, "hold: search behavior"),
        ({"withdrawn_hit":None}, "hold: search behavior"),
        ({"control_hit":None}, "hold: search behavior"),
        ({"withdrawn_hit":0}, "hold: search behavior"),
        ({"control_hit":1}, "hold: search behavior"),
    ]
    for changes, want in cases:
        result = ready(plan, replace(good, **changes))
        assert result == want, (changes, result)
    combinations = 0
    for complete, fresh, hidden, control, held in product((False, True), repeat=5):
        proof = replace(good,
            resolved=good.resolved if complete else ((0,120),(1,9)),
            refresh_ok=fresh, withdrawn_hit=not hidden, control_hit=control,
            boundary_held=held)
        want = complete and fresh and hidden and control and held
        assert (ready(plan, proof) == "eligible for guarded switch") == want
        combinations += 1
    print(f"{len(cases)} named checks and {combinations} combined cases passed")

if __name__ == "__main__":
    checks()
~~~

The expected output is `24 named checks and 32 combined cases passed`. Reordered partition receipts still permit a guarded switch. One unfinished partition, a receipt from another generation, uncertain refresh, a previous-generation probe, a missing positive control or a released boundary holds the switch. A matching receipt is only eligibility in this local model, not an actual alias mutation or complete proof of production readiness. The model does not implement a snapshot, Kafka offset processing, source locks, version conflict reconciliation, cluster operations, checkout, cache invalidation or a live search query.

References for implementation: [Kafka consumer positions](https://kafka.apache.org/42/javadoc/org/apache/kafka/clients/consumer/KafkaConsumer.html), [OpenSearch bulk item results](https://docs.opensearch.org/latest/api-reference/document-apis/bulk/), [refresh](https://docs.opensearch.org/latest/api-reference/index-apis/refresh/), [real-time Get Document API](https://docs.opensearch.org/latest/api-reference/document-apis/get-documents/) and [atomic alias management](https://docs.opensearch.org/latest/api-reference/index-apis/alias/). These document distinct behaviors of the tools, not a built-in cross-system cutover guarantee.

## Update log

- **29 December 2026:** Added a spoken cutover explanation separating resolved stream progress, refresh and search behavior, with 56 offline fixture checks. No Kafka, OpenSearch or real marketplace run claimed.
- **24 December 2026:** Expanded narrated projection versioning, withdrawal markers, rebuild boundaries and authoritative checkout.
