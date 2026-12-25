---
layout: solution-study
breadcrumb_label: Cutover and legacy history
study_sections:
  - id: what-has-to-be-live-on-monday
    label: Data boundary
  - id: architecture
    label: Systems and ownership
  - id: rehearse-a-small-cutover
    label: Migration flow
    exercise: true
  - id: who-can-call-off-the-move
    label: Go-live decision
  - id: study-title
    label: Practice questions
title: SAP S/4HANA cutover and access to legacy orders
description: Plan two trial migrations for open orders and retained history. Scope SAP migration cockpit work
  and define reconciliation, fallback and go-live criteria.
permalink: /labs/solution-architecture-bytes/cutover-and-history/
author: Dzmitryi Kharlanau
content_model: architecture
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_modified_at: '2026-12-25'
last_reviewed: '2026-12-16'
review_method: Agent editorial review of linked product scope and illustrative decisions. No customer deployment,
  delivery metrics or tenant tests are claimed.
search_intent: SAP S/4HANA cutover and access to legacy orders architecture, pilot size and delivery risks
career_impact: mapped
career_skills:
  - delivery-release
  - logistics-master-data
  - lead-readiness
tags:
  - enterprise-architecture
  - sap-s4hana
  - solution-design
hide_global_cta: true
structured_data:
  type: TechArticle
source_links:
  - title: What Data Can Be Migrated?
    url: https://help.sap.com/docs/SAP_S4HANA_CLOUD/d5699934e7004d048c4801b552f3b013/886e1b9bf25245d093a98e0c635818e5.html
  - title: Migrate Data Using Staging Tables
    url: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/29193bf0ebdd4583930b2176cb993268/87ffdbfebd504116b497c02d51ce5b58.html?locale=en-US
  - title: Creating Correction Files
    url: https://help.sap.com/docs/SAP_S4HANA_CLOUD/d5699934e7004d048c4801b552f3b013/682acc3ca592480785cbcc399b12c3e8.html
  - title: UK procurement notice, migration and data cleansing
    url: https://www.find-tender.service.gov.uk/Notice/005545-2022/PDF#page=5
  - title: SD - Sales order (only open SO) — S/4HANA direct transfer
    url: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/29193bf0ebdd4583930b2176cb993268/c421b056ee0640018db02f75741c4da5.html
  - title: Using ILM Retention Warehouse for System Decommissioning
    url: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/8dc87761757b490eb33ef3f608c2f4de/295cb0bdba784096bef0f3fe53924f9f.html
  - title: Enabling and Executing Access to Legacy Data in the RW System
    url: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/8dc87761757b490eb33ef3f608c2f4de/7db7cb266b20403c9c798737ab3e3b22.html
related:
  - /labs/solution-architecture-bytes/migration-reconciliation/
  - /labs/solution-architecture-bytes/selective-bp-replication/
# ai-discovery-managed:start
primary_topic: "sap-architecture-decisions"
ai_sidecar: "/ai/pages/labs--solution-architecture-bytes--cutover-and-history.json"
entity_mentions:
  - "sap-s4hana"
semantic_links:
  - type: "parent_context"
    title: "Solution Architecture Bytes — enterprise solution studies"
    url: "/labs/solution-architecture-bytes/"
  - type: "related_topic"
    title: "Migration reconciliation: prove the load before cutover"
    url: "/labs/solution-architecture-bytes/migration-reconciliation/"
  - type: "related_topic"
    title: "Selective BP replication: send only the customer block change"
    url: "/labs/solution-architecture-bytes/selective-bp-replication/"
# ai-discovery-managed:end
---
# SAP S/4HANA cutover and access to legacy orders

{% include labs/solution-byline.html %}

The principle for moving to a new ERP system is to migrate the business work that must continue, and retain the evidence needed to explain the work that already happened. These are different requirements. We should not recreate every historical document as a new transaction merely because users need to look it up after go-live.
{: .journal-lead}

Imagine an industrial supplier moving to SAP S/4HANA over a weekend. On Friday, a customer has an order for ten pumps. Six have already been shipped. The warehouse expects to deliver the remaining four on Monday. The same customer calls in on Monday to ask for a copy of an invoice issued last year. A project manager who says that both documents need to be migrated has not yet distinguished the two business needs. The remaining delivery is an obligation the company must fulfil. The invoice is evidence of a completed transaction that someone needs to retrieve. The new system should not behave as if we are selling those ten pumps again.

This is a good example of why migration is an architecture problem, not only a data loading problem. We need to decide where future transactions will take place, what happens to obligations in progress, which documents are retained, who may read them, and what proof the business requires before it agrees to switch. The [public research register](/labs/solution-architecture-bytes/market-demand/#md-008) raises the importance of repeatable migration work and the ability to [explain historical amounts](/labs/solution-architecture-bytes/market-demand/#md-009). The separate [procurement notice]({{ page.source_links[3].url }}) includes migration and cleansing work. Our order quantities and rehearsal below are design examples, not claims about a real buyer's implementation.

## What has to be live on Monday?
{: #what-has-to-be-live-on-monday}

I would start with the process owners rather than a list of database tables. Sales explains which orders remain unfulfilled, which prices and dates are contractually agreed and what follow-on documents exist. Logistics explains inventory, delivery preparation, goods movement and work in progress. Finance identifies receivables, accounting balances and billing obligations. The records owner establishes which historical data must be accessible, which may be removed under the applicable retention policy and what evidence must remain. Each of these teams has a reason to need different data.

Now inspect our order for ten pumps. The customer has already received six. Perhaps those six were invoiced, or perhaps the invoice is still pending. That makes a difference. We cannot calculate the remaining business work from the open quantity field alone. We need the associated delivery and invoice state, the units of measure, any remaining reservations, pricing or credit commitments and the commercial decision on the remaining quantity. Recreating the entire order for ten in the new system could cause a second delivery of six units, while moving only four without a clear link could hide the original contract and accounting history.

SAP's documentation for [what can be migrated using the S/4HANA Cloud Public Edition migration cockpit]({{ page.source_links[0].url }}) distinguishes initial operational data from historical transactional data. It also describes the restriction on orders with follow-on documents and the need to resolve partly delivered sales orders in the source. The [open sales order direct-transfer object for S/4HANA 2025 FPS01](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/29193bf0ebdd4583930b2176cb993268/c421b056ee0640018db02f75741c4da5.html) has specific source selection conditions for not-yet-processed orders. These are not interchangeable migration approaches. Always verify the exact target edition, release, object and supported source state before fixing the scope.

For the example, I would put the partially delivered order in an explicit exception worklist, not include it as an ordinary cockpit record. The business might complete and close the remainder in the source before migration, or, subject to the supported process and commercial approval, close the old remaining obligation and create a new target document only for the remaining work. The second option needs a reference linking the old obligation to the new one, a reconciliation of what was already delivered or billed, and a clear decision about pricing and stock. Another option, if the organisation supports a controlled coexistence period, is to complete the old order in the legacy system while accepting new business in the target. That adds operational complexity and ongoing dependencies; in every option define exactly which system may fulfil the remaining four. None of these alternatives means using the migration cockpit to copy unsupported document flow.

For an eligible order that has not been processed, we can prepare the relevant migration object with its mapped customer, product, organisational data, schedule and pricing information allowed by the selected migration procedure. Validate the prerequisites and dependent objects first. For a closed order that is needed only for retrieval, preserve the historical information and its context under a suitable read-only access arrangement. There may still be a separate open receivable relating to that invoice which needs to be handled through the appropriate accounting scope. In that case, migrate or otherwise resolve the receivable under the applicable supported process rather than generating a second sales invoice to make its history look complete.

## Which records get a new SAP identity?
{: #architecture}

The architecture has three separate responsibilities. First, the new operational system receives the eligible master and transactional data required for business continuity. Second, the migration process keeps a controlled record of how source identities and states became target records or exceptions. Third, the retained history service keeps the authorised historical documents and their business context available without enabling new postings on those documents.

{% include labs/solution-architecture.html %}

When a source order becomes a new SAP order, the document number may change. We need a source-to-target cross-reference, scoped by the source system, business entity and document identity as appropriate. A number that is unique in one legacy application may not be unique in another. The cross-reference should identify the relevant item when the cutover operates at item level, and distinguish a migrated open transaction from a manually resolved continuation of a partially processed transaction. A shared customer name or document amount cannot establish that correspondence.

For a closed invoice, design the retrieval path around the original issued document, the customer and organisational scope at the relevant point in time, the currency and the historical context needed to explain it. For example, the new customer number may be different from the legacy one, or several old customers may have been consolidated. We can maintain a reviewed search relationship from the new partner to relevant old references. But the user's permission to open one new customer record must not automatically authorise access to every old invoice linked to it. The history service still evaluates the applicable historical document permissions and retention policy at the time of retrieval.

How should we implement this retention service? Keeping a restricted legacy application online for a limited period may be the quickest route when the original user interface and information are important, but it preserves dependencies on the old platform, expertise and security maintenance. An archive or dedicated history service may allow the old system to be retired, but the project must preserve the required documents, their relationships and relevant context, and verify actual retrieval. SAP documents the [ILM Retention Warehouse approach to decommissioning](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/8dc87761757b490eb33ef3f608c2f4de/295cb0bdba784096bef0f3fe53924f9f.html) and [access to legacy data in that warehouse](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/8dc87761757b490eb33ef3f608c2f4de/7db7cb266b20403c9c798737ab3e3b22.html). It is one option where applicable, not a component I would assume is available in every architecture or license. Compare the cost of running the old environment to the time and validation required for a supported archival solution.

Historically accurate retrieval requires more than copying invoice totals. Suppose the product description changes after cutover or the company modifies its pricing rules. Someone investigating the historical invoice wants to see the original amounts and the context that produced them, not a recalculation with today's commercial conditions. Retention, legal holds, permissions and destruction decisions need an accountable records owner. I would not assign a universal retention duration in an architecture example, because it depends on the applicable records, organisation and legal obligations. At acceptance, test both an authorised retrieval and a user whose scope has been revoked. A read-only archive is not a public archive.

## Rehearse a small cutover
{: #rehearse-a-small-cutover}

<figure class="atlas-process-map" aria-labelledby="case-flow">
  <figcaption id="case-flow">Two rehearsals with the same selection rules</figcaption>
  <ol class="atlas-process-map__steps">
    <li><strong>Legacy sales</strong><span>Snapshot T1</span><small>Record source keys and open quantities by unit. Log further changes from the cutoff.</small></li>
    <li><strong>Staging</strong><span>Translate references</span><small>Load approved partners before orders. Preserve the old and new keys and every reject reason.</small></li>
    <li><strong>S/4HANA</strong><span>40 eligible orders</span><small>Check quantity and value by currency and partner. Investigate every missing or extra line.</small></li>
    <li><strong>History service</strong><span>20 closed orders</span><small>Rebuild the link from the new customer number. Test a restricted user and a real retrieval task.</small></li>
  </ol>
</figure>

{% include labs/solution-choice.html %}

For a first trial I would prepare forty eligible open orders and twenty closed orders required for history. Also include the partly processed order in the exception worklist. Save a manifest of the selected source keys, item keys, statuses, organisational scope, quantities and units, values and currencies, relevant mapping version, and the snapshot time. Preserve the reason for each excluded or unresolved order. The source selection should be reproducible. Total record count without the actual source identities is insufficient, because one missing order and an extra closed order can produce the same total.

SAP documents [migration using staging tables]({{ page.source_links[1].url }}) for the referenced on-premise context, and [the correction-file workflow]({{ page.source_links[2].url }}) for the Public Edition context. The preparation and load approach must match the actual migration object and product version. In a supported staging design, use the supplied template or staging structure rather than constructing target tables from assumptions. Correct rejected input in a controlled manner and preserve the connection to the original record and rejection. The supported migration object has its own lifecycle; do not assume resubmitting the same input after an uncertain create operation is safe. For a fresh trial, use a clean approved test target or develop and verify the object-specific restart procedure.

A validation step should compare the expected and actual source membership represented by target mappings, detect duplicate mappings and then compare the relevant values. For the operational set compare open quantities by item and unit and any agreed values by currency and other required scope. Do not add pieces, boxes and kilograms without an approved conversion rule. Do not compare a new document's recalculated value with the old order by blindly demanding equality if the approved migration process is supposed to derive a different field or price. Agree the expected transformations and acceptance criteria in advance. The more detailed [migration-reconciliation study](/labs/solution-architecture-bytes/migration-reconciliation/) covers key-level evidence and mismatch handling.

For history, verify a separate manifest. For selected invoices and order records, test that the original reference, party, historical totals, currency and associated document evidence can actually be retrieved. Compare the required archive material, not only the index entries. Test a user with insufficient scope and a user with access revoked after an earlier successful retrieval. Confirm that retrieval is read-only and does not produce a live order or invoice. A successful migration of open transactions does not prove that historical invoices are accessible.

The second trial should deliberately change source state between the rehearsals. A clerk cancels one previously eligible order and creates a different order with the same quantity and value. Rebuild the selection at the agreed boundary or reconcile a supported change mechanism. The new trial must not retain the cancelled order or omit the newly eligible one. This illustrates why data selection is part of the cutover design. If changes may occur after the final snapshot, define which operations must be frozen, which are logged and reconciled, where new customer requests wait, and which team proves that the final target state corresponds to the agreed cutoff. An event log or delta feed only helps if completeness and ordering can actually be established.

## Who can call off the move?
{: #who-can-call-off-the-move}

A cutover runbook should specify actions, dependencies, owners and decision criteria. The release lead needs the measured time taken by the migration, reconciliation and business verification—not just the loading step—to determine whether the available window is sufficient. Define in advance which unresolved operational exceptions can be accepted through a documented, owned continuity plan and which are a stop condition. The partly processed order with no agreed disposition is such a stop in our example. A missing historical record required for operational or mandatory purposes also needs an explicit resolution; a green migration dashboard is not permission to ignore it.

Before releasing the new system, rehearse a fallback and make the authority boundary explicit. If no new live target transactions have been accepted, it may still be possible to resume the legacy process after the agreed checks and controlled reset or isolation of the target load. The old system must be in a state suitable for resuming, and queued customer requests and any external actions must be reconciled. Once the target starts accepting new live orders, a return to the source is much more difficult. Those orders, any shipments, accounting movements and other effects must be accounted for. Turning the old portal back on does not reverse the reality of what happened in the target.

I would ask the release lead to explain the fallback using one prepared test order. Which system has accepted it? What downstream action took place? Can it be transferred back using a supported and reconciled procedure without duplicating the obligation? If not, a safe plan may require holding new work and recovering forward in the new system rather than a simple switch back. That is a decision for the agreed release authority, based on actual evidence and the business's tolerance for interruption and risk.

The short memory aid is continue, retain, reconcile, release. Continue the remaining business obligations, retain the original evidence, reconcile what belongs where, then release processing only when the agreed conditions are met. A well-designed cutover does not simply move records successfully. It makes clear what must remain true about the business on Monday morning.

## After listening: reconcile the obligation and history separately

This prepared Python model uses one simplified order line per source order, an explicit exception category, and scoped keys. The pilot avoids partially processed documents in the operational load, rather than simulating the actual migration object. The continuation function represents a proposed single-owner policy for the remaining quantity; it does not close or recreate orders. Historical access, retention and target actions are supplied as trusted test facts. No real SAP, financial posting, archive, security service, concurrent processing or fallback is executed.

```python
from dataclasses import dataclass, replace
from decimal import Decimal

@dataclass(frozen=True)
class Order:
    source: str
    company: str
    number: str
    quantity: int
    delivered: int
    unit: str
    amount: Decimal
    currency: str
    closed: bool
    follow_on: bool

    def key(self):
        return self.source, self.company, self.number

def classify(order):
    if order.closed:
        return "history"
    if order.follow_on or order.delivered != 0:
        return "resolution"
    return "operational"

def manifest(orders):
    return {o.key(): (o.quantity, o.unit, o.amount, o.currency)
            for o in orders if classify(o) == "operational"}

def reconcile(expected, observed):
    # Each observation uses a verified old-to-new reference.
    keys = [key for key, value in observed]
    actual = dict(observed)
    if len(keys) != len(set(keys)):
        return "duplicate mapping"
    if set(expected) != set(actual):
        return "membership mismatch"
    if expected != actual:
        return "value mismatch"
    return "match"

def continuation(partial, assigned_source, assigned_target):
    if classify(partial) != "resolution":
        return False
    remaining = partial.quantity - partial.delivered
    # This pilot does not split remaining work between two systems.
    return remaining >= 0 and (assigned_source, assigned_target) in {
        (remaining, 0), (0, remaining)
    }

def retrieve(order, approved_keys, retained):
    return classify(order) == "history" and order.key() in approved_keys and retained

def fallback(new_target_operations, source_ready, queued_work_reconciled):
    if new_target_operations:
        return "recover or reconcile target effects"
    if not source_ready or not queued_work_reconciled:
        return "hold"
    return "eligible for authorised fallback"

open1 = Order("legacy-A", "A100", "O1", 8, 0, "EACH",
              Decimal("80"), "EUR", False, False)
partial = replace(open1, number="O2", quantity=10, delivered=6, follow_on=True)
closed = replace(open1, number="O3", closed=True, delivered=8, follow_on=True)
assert classify(open1) == "operational"
assert classify(partial) == "resolution"
assert classify(closed) == "history"
assert classify(replace(open1, follow_on=True)) == "resolution"
assert continuation(partial, 4, 0)
assert continuation(partial, 0, 4)
assert not continuation(partial, 0, 10)
assert not continuation(partial, 4, 4)
assert not continuation(partial, 2, 2)
m = manifest([open1, partial, closed])
assert set(m) == {open1.key()}
assert reconcile(m, list(m.items())) == "match"
assert reconcile(m, list(m.items()) * 2) == "duplicate mapping"
assert reconcile(m, [(closed.key(), m[open1.key()])]) == "membership mismatch"
assert reconcile(m, [(open1.key(), (8, "BOX", Decimal("80"), "EUR"))]) == "value mismatch"
assert reconcile(m, [(open1.key(), (8, "EACH", Decimal("80"), "USD"))]) == "value mismatch"
replacement = replace(open1, number="O4")
m2 = manifest([replace(open1, closed=True), replacement, partial, closed])
assert sum(x[2] for x in m.values()) == sum(x[2] for x in m2.values())
assert reconcile(m2, list(m.items())) == "membership mismatch"
assert retrieve(closed, {closed.key()}, True)
assert not retrieve(closed, set(), True)
assert not retrieve(closed, {closed.key()}, False)
assert not retrieve(open1, {open1.key()}, True)
assert fallback([], True, True) == "eligible for authorised fallback"
assert fallback([], False, True) == "hold"
assert fallback([], True, False) == "hold"
assert fallback(["new-target-order"], True, True) == "recover or reconcile target effects"
print("25 illustrative cutover and history checks passed")
```

All 25 illustrative checks should pass. A partially delivered order has four units remaining under the prepared assumptions, not ten. A cancelled order and replacement with the same money cannot pass key-level reconciliation; existing or revoked history access is checked separately. Fallback eligibility requires a ready source, reconciled queued work and no new target business operations. Five deliberately faulty implementations that ignore follow-on processing, outstanding quantity, membership, permissions or new target operations failed the checks.

## Update log

- 25 December 2026: Expanded the spoken cutover study on open-order eligibility, partial fulfilment, retained history, reconciliation and fallback authority. Added 25 locally executed illustrative checks.
