---
layout: solution-study
breadcrumb_label: B2B order portal
study_sections:
  - id: define-the-commercial-boundary
    label: Buyer permissions
  - id: architecture
    label: Systems and ownership
  - id: choose-the-application-boundary
    label: Commerce or CAP
  - id: handle-the-order-lifecycle
    label: Order flow
    exercise: true
  - id: prove-the-design-with-a-buyer
    label: Failure test
  - id: study-title
    label: Practice questions
title: B2B order portal connected to SAP S/4HANA
description: Design a distributor portal with contract prices, buyer approvals and real SAP order references. Scope
  a pilot and test a lost checkout reply.
permalink: /labs/solution-architecture-bytes/b2b-order-portal/
author: Dzmitryi Kharlanau
content_model: architecture
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_modified_at: '2026-12-24'
last_reviewed: '2026-12-16'
review_method: Agent editorial review of linked product scope and illustrative decisions. No customer deployment,
  delivery metrics or tenant tests are claimed.
search_intent: B2B order portal connected to SAP S/4HANA architecture, pilot size and delivery risks
career_impact: mapped
career_skills:
  - sales-o2c
  - integration-patterns
  - lead-decision
tags:
  - enterprise-architecture
  - sap-s4hana
  - solution-design
hide_global_cta: true
structured_data:
  type: TechArticle
source_links:
  - title: Composable storefront user roles
    url: https://help.sap.com/docs/SAP_COMMERCE_COMPOSABLE_STOREFRONT/d1ca9a1517f847a5b57b4e08400807c1/21f67311643240c29f88ee781227289b.html
  - title: B2B Checkout and Order Process
    url: https://help.sap.com/docs/SAP_COMMERCE_CLOUD_PUBLIC_CLOUD/7e47d40a176d48ba914b50957d003804/8ac2500f8669101493e69e1392b970fd.html?locale=en-us
  - title: Sales Order - Simulate (A2X, OData V2)
    url: https://help.sap.com/docs/SAP_S4HANA_CLOUD/03c04db2a7434731b7fe21dca77440da/b64937ce2692427594ee794ad033b8b3.html?locale=en-US&state=PRODUCTION&version=2608.500
  - title: Operations for Sales Order (A2X, OData V2)
    url: https://help.sap.com/docs/SAP_S4HANA_CLOUD/03c04db2a7434731b7fe21dca77440da/17f4a94ed364458ba96b399d43fd1779.html
related:
  - /labs/solution-architecture-bytes/credit-capacity/
  - /labs/solution-architecture-bytes/supplier-collaboration/
# ai-discovery-managed:start
primary_topic: "sap-architecture-decisions"
ai_sidecar: "/ai/pages/labs--solution-architecture-bytes--b2b-order-portal.json"
entity_mentions:
  - "sap-s4hana"
semantic_links:
  - type: "parent_context"
    title: "Solution Architecture Bytes — enterprise solution studies"
    url: "/labs/solution-architecture-bytes/"
  - type: "related_topic"
    title: "SAP credit management: who owns the available credit?"
    url: "/labs/solution-architecture-bytes/credit-capacity/"
  - type: "related_topic"
    title: "Supplier collaboration across a procurement network"
    url: "/labs/solution-architecture-bytes/supplier-collaboration/"
# ai-discovery-managed:end
---
# B2B order portal connected to SAP S/4HANA

{% include labs/solution-byline.html %}

A B2B order portal must preserve the commercial agreement behind a request, not just transfer the contents of a shopping cart into ERP. A buyer may approve a price, the seller may calculate a different price, and the resulting order may have further conditions. Our architecture has to tell those events apart, even when the checkout screen looks simple.
{: .journal-lead}

Imagine a distributor buying ten boxes of filters for a customer installation. The portal shows forty-eight euros per box. The buyer gets the purchase approved for four hundred and eighty euros. By the time the seller processes the request, its current price is fifty-one euros per box. The amount is now five hundred and ten euros. Which figure should appear in the confirmation email? If the system creates an order for the higher amount and calls it approved, it may have changed the purchase that the buyer authorised.

I would put the original offer, the buyer's approval and a proposed seller confirmation side by side in a workshop. The purpose is not to make the three documents identical. It is to establish which system and person have authority over each of them, and what should happen when they no longer agree.

## Define the commercial boundary
{: #define-the-commercial-boundary}

The first requirement is to identify who may buy for which business. A user can log into a portal using a legitimate identity and still have no right to buy for a particular sold-to account or ship-to location. The application needs to establish those relationships, the purchasing limit, and the approval process that applies to the selected organisation.

For example, a user works for two divisions. Both divisions buy the same filters, but each has negotiated different commercial terms. The user opens a saved basket in the first division and then switches to the second. Changing the account in the browser must not change the identity of the original basket, give access to a quote intended for the other division, or carry the other division's price into checkout. Even if the same human is allowed to use both contexts, the records and permissions remain scoped separately.

The application should read the currently authorised account relationship from a trusted server-side source and apply it to every basket, quote and order lookup. A user interface filter can make the correct items easier to find, but it is not an access control. We should test a direct request for a record from another organisation as well as the ordinary navigation flow.

The seller owns the commercial offer and the conditions under which it remains valid. The buyer controls who can accept it and what they may spend. In our pilot we assume that a change to price, unit, currency or another material term requires renewed buyer approval. A valid contract may instead require the seller to preserve an earlier price; Sales must define that policy and the suitable reference to the commercial agreement. The software should implement the agreed rule, not invent one.

To make this manageable, I would map the buyer's purchasing roles and thresholds first. SAP describes [user roles]({{ page.source_links[0].url }}) and [the B2B checkout process]({{ page.source_links[1].url }}), including configured conditions requiring buyer or merchant approval. These are useful capabilities, but we still need to test the real account hierarchy, purchasing permissions and the version of Commerce that is deployed.

## What binds the approval to the order?
{: #architecture}

{% include labs/solution-architecture.html %}

A reliable approval needs a stable object to approve. If someone approves whatever happens to be inside a mutable cart, how can we later explain which purchase they permitted? I would create a dated quote or submission version and retain the precise terms attached to that version. The buyer can continue using the cart and revise the quantities. But the earlier approval must remain associated with what it actually covered.

For this example, the approval refers to ten boxes of a named product, a unit price of forty-eight euros, the currency, sold-to and ship-to accounts, and the quote version and expiry. An actual order may have many lines, different price components, tax, freight, delivery conditions or other relevant commercial terms. I would ask Sales and Procurement which changes require renewed approval before we finalise the interface.

Do not rely on the total alone. Suppose the portal replaces ten boxes with twenty individual units and changes the unit price. The same total might be possible while the physical purchase is quite different. If two quotes have the same price but refer to different products or delivery addresses, they cannot share an approval just because the amount matches. The approval needs to bind to the relevant commercial scope.

The same reasoning applies to units and currency. Store monetary values in a well-defined representation, such as decimal amounts or minor units where the currency and scale are explicit. Do not use a binary floating-point comparison to decide whether a monetary change has occurred. Agree which prices are net or gross and which additional costs are included. Align the portal and ERP representations instead of comparing a number whose meaning is unclear.

A contract reference and a simulation help us establish expected terms. But the critical moment is order creation. Imagine that a second simulation still returns forty-eight euros just before the call to create the order. Another change takes effect between those requests. If the seller's authoritative order service cannot enforce the approved quote or reject a different result before commitment, we cannot promise that a pre-check made the creation safe. I would look for a supported transactional constraint, a valid guaranteed quote reference, or a controlled seller-review route that prevents unintended acceptance. Do not create a changed order and quietly treat its cancellation as a normal approval mechanism.

## Choose the application boundary
{: #choose-the-application-boundary}

For a distributor that already has a storefront, my first choice is to reuse its organisation, product, cart and purchasing features. Building another complete portal creates another copy of those responsibilities. If the missing capability is a verified seller price, the first integration may be a well-defined service from the current portal to the seller's ERP. If the missing capability is multi-step quote negotiation, then quote handling may justify a larger design.

SAP documents a [Sales Order simulation service]({{ page.source_links[2].url }}) for S/4HANA Cloud Public Edition. The documented service can calculate information for a proposed order without saving that order. Its pricing results depend on what is included in the request. I would connect a test client with the actual partners, materials, units and relevant pricing inputs, and compare the simulation with documented [creation operations]({{ page.source_links[3].url }}). Check the communication scenario, API version, supported fields and customer-specific configuration in the target system. The fact that there is a simulation endpoint does not mean the offer is reserved or that a subsequent create call must give the same result.

A custom extension built with the SAP Cloud Application Programming Model, or CAP, may be suitable when the standard storefront cannot handle the seller's dated quote or exception process. It would own the approval snapshot, current submission state and reconciliation worklist only if those responsibilities are missing from existing systems. CAP does not remove the requirement for supported backend operations, transactional rules or business permissions. A custom application also introduces ongoing maintenance, audit and availability responsibilities. I would scope those before selecting a particular technology.

In practice I would separate four records even if they happen to live within one application: the current basket, the seller's offer, the buyer's approved purchase request, and the accepted ERP order. The portal can display a single flow to the customer, but the meanings must stay different.

## Handle the order lifecycle
{: #handle-the-order-lifecycle}

<figure class="atlas-process-map" aria-labelledby="case-flow">
  <figcaption id="case-flow">What the distributor should see for request D17</figcaption>
  <ol class="atlas-process-map__steps">
    <li><strong>Storefront</strong><span>Quote Q8</span><small>The buyer sees ten boxes and an expiry time. Keep the unit and currency with the price.</small></li>
    <li><strong>Buyer approval</strong><span>Approved at €480</span><small>Bind the approval to the account, ship-to and quote version.</small></li>
    <li><strong>Sales interface</strong><span>Terms changed</span><small>A new total of €510 sends D17 back for consent. Record a fresh approval.</small></li>
    <li><strong>S/4HANA</strong><span>Order accepted</span><small>After acceptance, return the order number. Show later deliveries and invoices against it.</small></li>
  </ol>
</figure>

{% include labs/solution-choice.html %}

Return to request D17. A seller offers quote Q8, and the buyer approves it for four hundred and eighty euros. At submission, the service sees a different price. Under our exercise policy, do not create an order. Instead, return a revised offer that identifies precisely what changed, and wait for a new approval. If the seller has an agreed policy and supported way to preserve Q8, use that path rather than unnecessarily forcing the buyer to approve unchanged terms.

Now consider the normal case. Terms match, authorisation is valid, the seller's operation enforces the agreement, and we submit the request. SAP creates an order, but the portal does not receive the response. The customer sees a spinner and refreshes the page. This is a familiar integration failure, but its commercial effect matters: a second submission could mean double the product, double the credit exposure, and two shipments.

Use a stable submission identifier scoped to the buyer's account and purchase version. Persist the intention before sending, and recognise an identical retry at the portal. A customer purchase-order reference can be useful for reconciliation, but it may repeat across customers and the target system may not enforce its uniqueness. Do not assume that adding a UUID to a request gives the ERP system an idempotent create operation. Establish which supported reference can actually identify the accepted document in that system.

If the result is uncertain, retrieve the order by a reliable reference under the correct account and compare the accepted terms. When the result is established, display the real document number. If no reliable conclusion can be reached, preserve the request and send an exception to Sales or authorised support. The absence of an order in a delayed search is not conclusive proof that it was never created. Reprinting an existing confirmation is a different operation from creating another order.

Once an order is accepted, the customer may still be waiting for allocation, delivery or an invoice. A portal that displays accepted as delivered will create a stream of avoidable support questions. Show each state from the system that owns it, and distinguish a customer request identifier from an authoritative order number.

## Prove the design with a buyer
{: #prove-the-design-with-a-buyer}

Start with a narrow pilot: one buyer organisation, a small catalogue, one currency and a defined pricing policy. Choose a repeat order and a negotiated order as the first acceptance scenarios. A buyer in a second account should not be able to view the first account's quote, even if the reference happens to be identical. Demonstrate that a price change after approval cannot create a purchase outside the approved scope. Change the unit but preserve the total. Revoke the buyer's purchasing permission before submission. Simulate a lost response after accepted creation and ask an authorised support user to recover it without creating a second sale.

I would also test the [shared credit decision](/labs/solution-architecture-bytes/credit-capacity/) with a simultaneous request from a different channel. A storefront's buyer budget is not necessarily the seller's credit exposure. Both must be checked under their own business policies, especially if the same seller also accepts orders from other channels.

Measure how many repeat orders finish without email, how much time Sales spends on exceptions, and how long an uncertain request remains unresolved. Do not measure success simply by the number of requests sent to ERP. If the first pilot shows that negotiated purchases dominate, the priority may be reliable quote handling, not a larger catalogue or a more expressive AI assistant.

The mental model is **offer, approval, acceptance**. The seller states the terms, the buyer authorises a specific purchase, and the authoritative sales system establishes what was accepted. When those three facts remain separate, the customer and the support team can explain a purchase even if the price changes or the network fails.

## After listening: test a changing quote

Use quote Q8 for ten boxes at 48 EUR. The buyer approves that exact version and the authorised account. Try changing the price to 51 EUR, changing the unit while keeping the total at 480 EUR, and trying the same purchase under a different account. None should be treated as the originally approved request. Then model a lost response after submission and explain what reference or evidence would establish that the order has already been created. These are local reasoning checks, not tests of real SAP Commerce, ERP or commercial commitments.

## Update log

- **24 December 2026:** Expanded the spoken case with scoped buyer authority, immutable quote approval, pricing and creation boundaries, checkout recovery and pilot acceptance criteria.
