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
last_modified_at: '2026-12-16'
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

The buyer approved ten boxes at €48 each. By the time the order reached the seller, the price was €51. Which number belongs in the confirmation email?
{: .journal-lead}

I would put the two emails side by side in the workshop. The first says that the distributor approved a purchase. The second asks the manufacturer to supply it. The €30 difference is small enough for a person to overlook and large enough to expose who can commit each company.

## Define the commercial boundary
{: #define-the-commercial-boundary}

My first requirement is a list of people who can buy for each sold-to account and ship-to location. A login gives me a person. I still need their organisation, purchasing rights and approval limit. I would give the same person a second account during the security test and try to open the first account’s saved cart after switching.

The seller owns the offer and its expiry. For this pilot a change to a quoted unit, price or currency goes back to the buyer. Sales owns exceptions. If a contract obliges the seller to honour an earlier price, record that policy and pass the agreed reference through to the sales process.

## What binds the approval to the order?
{: #architecture}

I would start the interface review with two totals on the screen. The buyer approved €480. SAP can price the basket today at €510. Which of those numbers will the seller be able to defend tomorrow?

{% include labs/solution-architecture.html %}

A second simulation still leaves a gap before creation. I would change the price inside that gap. If the target cannot enforce the approved terms, stop automatic submission and send D17 to Sales for review.

## Choose the application boundary
{: #choose-the-application-boundary}

I would start with the distributor’s existing storefront. SAP describes [B2B user roles]({{ page.source_links[0].url }}) and [checkout approvals]({{ page.source_links[1].url }}). Check the versions actually deployed together. For a Public Edition backend, compare [sales order simulation]({{ page.source_links[2].url }}) with [order creation]({{ page.source_links[3].url }}) using the same partners, quantities and units. The simulation is useful for display. My design still checks what the seller accepted.

A custom service in SAP Cloud Application Programming Model (CAP) is an option for a dated quote or exception flow. The downside is the responsibility for retaining versions, checking account permissions on every request and answering support calls when a quote expires at checkout. I would leave catalogue and cart management with commerce.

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

The buyer’s purchase order number alone may repeat across accounts. I would keep a submission key with its account and version, then demonstrate how support finds the ERP document after a timeout. If the interface cannot correlate a lost response, put the request on hold. A blind retry risks selling twice.

## Prove the design with a buyer
{: #prove-the-design-with-a-buyer}

I would ask the sales desk for last week’s spreadsheet orders and separate exact repeats from negotiations. Replay one of each. Interrupt the response after SAP accepts the repeat order. Have the buyer refresh the page and ask a different service agent to find the outcome without developer access.

Count the orders completed without an email and the minutes Sales spends on price exceptions. If negotiated lines dominate, I would fund quote handling before expanding the catalogue. I would also test the [shared credit decision](/labs/solution-architecture-bytes/credit-capacity/) with a simultaneous order from a different channel.
