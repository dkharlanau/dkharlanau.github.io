---
layout: default
title: "SAP batch determination: freshness is a customer promise, not a sort rule"
description: "Design customer-specific minimum remaining shelf life in S/4HANA Cloud, distinguish batch eligibility from FIFO and test the order-to-delivery boundary."
permalink: /labs/solution-architecture-bytes/batch-freshness-policy/
author: "Dzmitryi Kharlanau"
content_model: architecture
status: needs_verification
verified: false
robots: noindex,follow
sitemap: false
last_modified_at: 2026-12-14
search_intent: "SAP S/4HANA Cloud Public Edition batch determination minimum remaining shelf life percentage by customer"
career_impact: mapped
career_skills: [lead-decision, integration-cleancore, delivery-testing]
tags: [sap-s4hana, batch-management, logistics, master-data, solution-architecture]
hide_global_cta: true
structured_data:
  type: TechArticle
---
# SAP batch determination: freshness is a customer promise, not a sort rule

A warehouse has enough stock for an order, but the stock is not necessarily suitable for that customer. The distinction matters when different customers accept different remaining shelf lives.

A [SAP Community question from 29 March 2026](https://community.sap.com/t5/enterprise-resource-planning-q-a/batch-determination-enhancement-with-shelf-life-freshness-control-75/qaq-p/14360897) reports a domestic sales requirement in S/4HANA Public Cloud: selected customer channels need a configurable freshness threshold, initially 75%, during order entry. Other channels retain FIFO. The requester proposes a BP channel field and later reports difficulty exposing it. This is a public reported requirement, not an independently verified customer implementation. I reviewed the indexed question and follow-ups; direct opening of the discussion was unavailable.

## The requirement changes the meaning of available stock

I would separate three decisions: which stock is eligible, which eligible batch to consume first, and when the business makes its promise. FIFO sorts stock; it does not exclude an unsuitable batch. Even FEFO (first expiry, first out) is a sequence, not a minimum shelf-life guarantee.

Consider a synthetic order for 20 units of a product with a 100-day total shelf life. Batch A has 30 units and 80 days remaining today; batch B has 30 units and 95 days remaining. Assume equal total shelf lives. The customer needs at least 75% at delivery, ten days from now. A will then have 70% and B 85%. The stock position is 60 units today, but only 30 meet this example's delivery-date policy. On the order date both qualify. No stock change is needed for a batch to become unsuitable.

For this illustration, freshness = 100 × (expiry date minus reference date) / total shelf-life days. Define date arithmetic, inclusive threshold, actual versus material-level total life, and rounding before implementation. A missing expiry or zero denominator is an exception. This calculation is a proposed business model, not a reproduction of SAP's algorithm.

## Discovery questions

- Does the contract require freshness at order creation, goods issue, delivery date or actual customer receipt? How should delays, partial shipments and rescheduling change the decision?
- Is the policy tied to sold-to, ship-to, sales area, customer group, material, or a combination? Is the BP field actually required, or merely a proposed implementation? Who owns effective dates and exceptions?
- Must the order reserve a specific batch or only promise eligible quantity? Is batch splitting acceptable? Who owns stock assignment when EWM or an external WMS is involved?
- What should happen when no batch qualifies: reject, backorder, propose a later receipt, or ask for a documented commercial exception? Is a manual override permitted?
- Which sales channels, APIs, countries, returns and stock-transfer processes are in scope? How accurate are production and expiration dates, and how are corrections audited?

## Implementation options and trade-offs

**Standard first: selection before sorting.** SAP's [batch search strategy documentation for Public Edition](https://help.sap.com/docs/SAP_S4HANA_CLOUD/2bba750d1e124e1ea2a039bb1cd9b6c5/16feb753128eb44ce10000000a174cb4.html?locale=en-US&state=PRODUCTION&version=2608.500) identifies the standard percentage characteristic LOBM_RLZ_PROZ, days characteristic LOBM_RLZ and reference delivery-date characteristic LOBM_LFDAT. This is a better first investigation than inventing a stored freshness field that becomes stale every day. [KBA 3649063](https://userapps.support.sap.com/sap/support/knowledge/en/3649063) describes the Public Edition SD setup: search procedure by sales area/document type (101102), automatic determination switches by order or delivery item category (102171/102172), and sales search strategies. Inspect the available condition-table keys, selection class, sort sequence and strategy records in the target configuration. The documentation gives customer/material and customer/material/plant as example keys; it does not establish that an arbitrary custom BP field can participate. A standard customer-specific record or an existing supported grouping could avoid development, but maintaining thousands of individual records may be expensive. Verify administration and transport rules.

The [determination process](https://help.sap.com/docs/SAP_S4HANA_CLOUD/61e246f4b34c4e1790d8b7651c0b40a8/0dfeb753128eb44ce10000000a174cb4.html) chooses the first applicable strategy and does not continue to later strategies. Therefore do not assume that a general FIFO fallback will automatically run when a strict strategy matches but no eligible batch is available. Test exactly that case. Keep non-strict channels in their own explicit strategy scope.

**Determine at delivery.** SAP [documents delivery-time determination](https://help.sap.com/docs/SAP_S4HANA_CLOUD/32da8359c8ee4e8b8e8c5e15cacba5aa/55feb753128eb44ce10000000a174cb4.html) as appropriate for expiry-sensitive selection and batch splits, and notes restrictions on changing a batch copied from an order. Delivery-time selection avoids freezing the physical batch too early and lets the warehouse work with a fresher stock picture. It is insufficient alone if the order must make a binding freshness-qualified promise; a generic ATP result is not evidence of qualified ATP. Prove the actual confirmation semantics before offering that guarantee.

**Released extension.** If the key/date/policy cannot be represented, inspect released custom fields, condition-table extensions and relevant validation hooks for the exact deployment. A local check could enforce eligibility at the appropriate process boundary if the hook exposes batch, policy and reference date. Avoid assuming a Community suggestion means a field is available in condition determination. If a required hook is absent, change the process or the promise, not the database.

**External allocation or policy service.** An established non-SAP WMS or allocation service may already own stock-level selection; a BTP application is another candidate where several order channels need a shared policy. This can support cross-warehouse optimization, but creates a consistency problem between policy, available quantity, reservations and physical picking. A service that only recommends a batch cannot guarantee the order or goods issue. Avoid a second allocation owner and avoid synchronous remote calls inside ERP commit logic. If the final authorized transaction cannot reject an ineligible substitution, this architecture is incomplete.

Decision rule: start with supported search strategy keys and the dynamic percentage characteristic. Use delivery-time selection when the commercial promise permits it. Add a released extension or external allocation owner only for a demonstrated gap and only when the final commitment can be verified. If changing the date from order entry to delivery changes acceptance, obtain explicit business agreement rather than treating the dates as interchangeable.

## Architecture, integration contracts and ownership

Sales owns customer-specific commercial requirements; quality owns batch dates and allowed exceptions; master-data governance owns customer classification and approved policy maintenance. ERP owns order and delivery identity. The actual inventory execution owner (ERP, EWM or WMS, depending on scope) owns physical allocation. One system must serialize competing reservations for the same stock; a stale read model is not that system.

A conceptual request to an external allocator includes request ID, order/item/version, customer and ship-to references, material, plant, quantity/unit, required receipt date, policy ID/version and reservation expiry. A reply returns decision ID, eligible quantities, batch IDs if assigned, expiry evidence, snapshot version and reservation state. These are proposed fields, not released SAP API parameters. Validate released order/delivery and stock interfaces in the actual release before building. A date or policy change invalidates a stale decision unless the signed policy explicitly grandfathers it.

Flow: order intent → policy and stock eligibility → authoritative reservation or explicitly provisional response → delivery selection → pick confirmation → final policy check before the agreed irreversible step → shipment evidence. If an order is cancelled, release the reservation idempotently. Reconcile uncertain replies with the allocation owner before repeating a command.

## Identity and security

Use named policy administrators, restricted sales-area and plant access, approved exception roles and audit history for policy changes. Warehouse operators should not be able to weaken a customer threshold to complete picking. Authenticate integrations as scoped service identities; authorize objects on the server and do not accept a caller-supplied policy override. Keep customer identifiers and batch evidence out of unrestricted telemetry. For manual batches, SAP [documents a configurable check against selection criteria](https://help.sap.com/docs/SAP_S4HANA_CLOUD/32da8359c8ee4e8b8e8c5e15cacba5aa/22feb753128eb44ce10000000a174cb4.html?locale=en-US); confirm that it actually blocks the relevant UI, API and warehouse paths in the target scope.

## Capacity and effort assumptions

As a synthetic sizing example, 24,000 order lines/day with 25% arriving in 30 minutes gives 3.33 lines/s average in that window. A sixfold peak is 20 lines/s. If 50 candidate batches are inspected per line, that is up to 1,000 candidate evaluations/s, not necessarily 1,000 database requests. Measure batch count distribution, index/selectivity, reservation lock time, p95 decision latency and failed confirmations; do not infer product capacity from this arithmetic. A test must include concurrent orders for one hot material, not just evenly distributed products.

Allow roughly 3–5 person-days for a standard-fit prototype with access to a configured tenant, SD/QM experts and test stock; 10–20 for a limited configuration/extension rollout with regression tests; 30–60 or more for a new allocation integration with durable reservations, recovery and monitoring. These are illustrative planning ranges, excluding licenses, procurement, country rollout and master-data cleanup. Re-estimate after the first proof.

## Failure scenarios and first proof

1. Configure a representative strict and ordinary customer using supported keys. Test 74%, 75%, 76%, missing dates and different total shelf lives. Verify selection evidence and sorting independently; record the search strategy and selection criteria.
2. Use the worked A/B example and move delivery ten days forward after order creation. Verify re-evaluation or a controlled hold. Test partial delivery and a split across two eligible batches.
3. Try a manual substitution, direct API submission and warehouse pick against an ineligible batch. Inspect actual saved order, delivery and goods movement state rather than a screen warning.
4. Submit two simultaneous orders for the last 30 eligible units; there must not be two binding promises for the same stock. If only ordinary ATP is confirmed, record that limitation and design a business fallback.
5. Change the policy or expiry after reservation; test cancellation, duplicate requests, lost acknowledgements and a WMS outage. Recover via reconciliation, never by silently weakening freshness.
6. Have sales, quality and warehouse owners sign a matrix of reference dates, exception handling and commitment boundaries. Compare observed throughput with the agreed service target.

A useful transfer exercise: the customer now requires at least 30 remaining days regardless of total shelf life. What changes in the strategy and data contract, and what remains unchanged in the reservation architecture? The selection criterion changes; ownership of the physical stock and proof of the promise do not.

## Related patterns, sources and limitations

[P01 standard-first fit](/labs/solution-architecture-bytes/patterns/#p01), [P09 concurrency](/labs/solution-architecture-bytes/patterns/#p09), [P10 semantic adapter](/labs/solution-architecture-bytes/patterns/#p10), [P14 authoritative ownership](/labs/solution-architecture-bytes/patterns/#p14), [P17 evidence gate](/labs/solution-architecture-bytes/patterns/#p17) and [P18 authorization](/labs/solution-architecture-bytes/patterns/#p18) explain the reusable decisions. Compare [credit capacity](/labs/solution-architecture-bytes/credit-capacity/): a favorable read is not a reservation of a scarce resource.

Evidence checked 14 December 2026: indexed public SAP Community question and replies, SAP Help for Public Edition 2608 and public KBA 3649063. Direct Community access and a tenant were unavailable; the standard characteristic and configuration path are documented, but customer-channel field availability, date semantics, reservation behavior and final enforcement are unverified. The workload and effort are synthetic. This page remains a noindex review candidate. Return to the [business request register](/labs/solution-architecture-bytes/business-requests/#br-030).
