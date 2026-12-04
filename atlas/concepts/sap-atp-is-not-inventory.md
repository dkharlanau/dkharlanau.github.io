---

layout: default
title: "SAP ATP Is Not Inventory"
description: "A practical explanation of why SAP available-to-promise is customer commitment logic, not a simple inventory count."
permalink: /atlas/concepts/sap-atp-is-not-inventory/
last_modified_at: 2026-09-29
atlas_section: concepts
domain: SAP operations
subdomain: Sales and fulfillment
concept_type: business concept
sap_area: "SD availability check / ATP"
business_process: Order to cash
status: reviewed
verified: true
level: 2
last_reviewed: 2026-05-06
author: Dzmitryi Kharlanau
article_visual: atp-inventory-promise-context
og_image: /assets/img/articles/atp-inventory-promise-context.webp
og_image_width: 1536
og_image_height: 1024
og_image_alt: "Inventory differs from ATP confirmation: scope, demand and date matter."

tags:
  - order-to-cash
  - sap-sd
  - diagnostics
related:
  - /atlas/concepts/order-to-cash/
  - /atlas/diagnostics/sap-sales-order-block-diagnosis/
  - /services/sap-ams-consulting/
  - /atlas/concepts/sap-stock-exists-not-promisable/
  - /atlas/maps/order-to-cash-map/
robots: index,follow,max-image-preview:large
sitemap: true
---
<nav class="breadcrumbs" aria-label="Breadcrumb">
  <ol>
    <li><a href="/">Home</a></li>
    <li><a href="/atlas/">Knowledge Atlas</a></li>
    <li><a href="/atlas/concepts/">Concepts</a></li>
    <li aria-current="page">SAP ATP Is Not Inventory</li>
  </ol>
</nav>

<article class="section note-detail atlas-page">
  <header class="note-header">
    <p class="eyebrow">Atlas Concept</p>
    <h1>SAP ATP is not inventory</h1>
    <p class="note-subtitle">ATP is promise logic. Inventory is stock visibility. Confusing the two creates bad support tickets and bad customer commitments.</p>
    <div class="atlas-pill-row">{% include atlas/status-badge.html %}</div>
  </header>

  <div class="note-body">
    {% include article-visual.html %}
    <h2>Core idea</h2>
    <p>Available-to-promise answers a commitment question: what quantity can the business responsibly promise to a customer, and when? It is not the same as asking what quantity exists physically in a plant or warehouse.</p>
    <p>Conceptually, an ATP result is shaped by eligible stock and receipts minus relevant requirements, evaluated for a date and document context. The actual categories are not universal: SAP uses the checking group and checking rule to determine the scope of availability check, including which stocks, receipts, issue elements, and requirements are considered.</p>

    <h2>Inventory question versus ATP question</h2>
    <table>
      <thead><tr><th>Inventory asks</th><th>ATP asks</th></tr></thead>
      <tbody>
        <tr><td>What quantity is recorded in this stock category and location?</td><td>What quantity can this demand confirm, on which date, under this checking scope?</td></tr>
        <tr><td>What is physically or financially present now?</td><td>Which current and future supply/requirements are eligible for the calculation?</td></tr>
        <tr><td>Where is the stock and what status does it have?</td><td>Can this document, customer, channel, or priority consume it?</td></tr>
        <tr><td>Has inventory changed?</td><td>Has supply, demand, allocation, protection, or the requested date changed?</td></tr>
      </tbody>
    </table>

    <h2>Why the distinction matters</h2>
    <p>Many support issues start with a user seeing stock in one report while the sales order confirms less than expected. The first useful question is not whether ATP is wrong. It is which supply and demand elements the check is allowed to consider for this material, location, requested date, and document context.</p>
    <p>Classic availability checking and advanced ATP do not have identical capabilities. Where advanced ATP functions are active, product allocation, supply protection, backorder processing, and alternative confirmation can further shape or reassign confirmations. Treat those as explicit controls, not invisible adjustments.</p>

    <h2>Diagnostic sequence</h2>
    <ol>
      <li>Capture the sales document/item, material, plant and storage location if applicable, requested quantity/date, and confirmed quantity/date.</li>
      <li>Identify the material checking group and the checking rule used by the business process. Confirm the resulting scope of check rather than relying on a remembered default.</li>
      <li>Review the eligible stock and receipt elements by date. Record which supply is included, excluded, delayed, or outside the check horizon.</li>
      <li>Review requirements and existing commitments that consume the available quantity. Use the same segment, location, and time context as the original check.</li>
      <li>If aATP is active, inspect product allocation, supply protection, backorder processing, or alternative confirmation evidence relevant to the item.</li>
      <li>Repeat or simulate the check only after the original context is reproducible, then compare the new confirmation with the documented cause.</li>
    </ol>

    <h2>Evidence for a useful ATP incident</h2>
    <ul>
      <li>Material, plant, storage location or stock segment, document/item, sales area, and requirement class where relevant.</li>
      <li>Requested and confirmed quantities/dates before and after the issue.</li>
      <li>Checking group, checking rule, scope of check, and availability result.</li>
      <li>Relevant supply and demand elements with dates, plus any active allocation or protection object.</li>
      <li>The inventory report and selection criteria used for comparison.</li>
    </ul>

    <h2>A small example: reconcile the quantities before changing the check</h2>
    <p>Use this synthetic exercise to explain the distinction in an interview. Assume 100 units are recorded now, only 80 belong to the stated check scope, and 50 of those units are already consumed by relevant demand. Assume no additional eligible receipts before the requested date and no other active controls. Within this deliberately simplified model, 30 units remain against a new request for 40.</p>
    <p>The ten-unit gap describes the example; it does not identify a configuration defect. The excluded 20 units and the existing 50 units of demand require separate evidence. This arithmetic is not an SAP ATP formula and must not be reused without those assumptions.</p>
    <details class="study-review">
      <summary>Practise the explanation, then open the review</summary>
      <p><strong>Question:</strong> which two observations would you request before proposing a change to the confirmation?</p>
      <p>First reconcile the inventory selection with the check scope: material, location, category and date. Then inspect the eligible supply and consuming requirements in that same context. A larger inventory total does not establish that those units can satisfy this demand.</p>
      <p><strong>Change the condition:</strong> 25 additional units are due tomorrow while the customer requests delivery today. Explain which scheduling and eligibility facts you need before promising a quantity or date. A receipt quantity alone cannot establish a customer delivery date.</p>
    </details>

    <h2>Before changing the promise</h2>
    <p>Do not diagnose ATP from stock quantity alone. Diagnose the promise result from its time, location, document, supply, demand, and prioritization context. Changing the scope may improve one confirmation while weakening other commitments, so configuration changes require process ownership and regression evidence.</p>

    <h2>Boundaries and non-goals</h2>
    <p>This page explains the diagnostic distinction; it is not a configuration recipe. Release level, classic versus advanced ATP, fulfilment sourcing, external order management, industry functions, and custom enhancements can change the applicable monitor and calculation. Confirm the active architecture before using transaction-level advice.</p>
    <p>For the deeper design view — PAC, Product Allocation, Supply Protection, BOP, ABC, Supply Creation-Based Confirmation, configuration layers, APIs and operational evidence — continue to the <a href="/labs/enterprise-context/atp/">ATP / aATP Enterprise Context Lab</a>.</p>

    <h2>Official references</h2>
    <ul>
      <li><a href="https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/f132c385e0234fe68ae9ff35b2da178c/d0960a564b52fb37e10000000a44147b.html">SAP: scope of availability check</a></li>
      <li><a href="https://help.sap.com/docs/SAP_S4HANA_CLOUD/32da8359c8ee4e8b8e8c5e15cacba5aa/10e9ab50bc27406296b0b78eff3f9fba.html">SAP: checking rules for the product availability check</a></li>
      <li><a href="https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/f132c385e0234fe68ae9ff35b2da178c/e541e617043545a0bb60e5067d037046.html">SAP: supply protection integration with product availability check</a></li>
    </ul>
  </div>

  <aside class="atlas-meta-panel atlas-record">
    <details class="atlas-record-info"><summary>Sources and article details</summary>
    <dl>
      <div><dt>Process</dt><dd>Order to cash</dd></div>
      <div><dt>SAP area</dt><dd>Availability check / ATP</dd></div>
      <div><dt>Reviewed</dt><dd>06 May 2026</dd></div>
    </dl>
    <p><strong>Sources.</strong> <a href="https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/f132c385e0234fe68ae9ff35b2da178c/d0960a564b52fb37e10000000a44147b.html">SAP scope of availability check</a>, <a href="https://help.sap.com/docs/SAP_S4HANA_CLOUD/32da8359c8ee4e8b8e8c5e15cacba5aa/10e9ab50bc27406296b0b78eff3f9fba.html">SAP ATP checking rules</a>, and <a href="https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/f132c385e0234fe68ae9ff35b2da178c/e541e617043545a0bb60e5067d037046.html">SAP supply protection integration</a>.</p>
    <p><strong>Date checked.</strong> 2026-08-11</p>
    <p><strong>Confidence.</strong> high for the checking-group/rule/scope relationship; medium for the result of any customer-specific ATP design.</p>
    <p><strong>Related reading.</strong> <a href="/atlas/concepts/sap-stock-exists-not-promisable/">sap stock exists not promisable</a></p>
    <p><strong>Practical implication.</strong> Compare the ATP result with its included supply, demand, date, location, and prioritization rules—not with a standalone stock total.</p>
    </details>
  </aside>

  <section class="atlas-related">
    <h2>Related Atlas Pages</h2>
    <ul>
      <li><a href="/labs/enterprise-context/atp/">ATP / aATP Enterprise Context Lab</a></li>
      <li><a href="/atlas/concepts/order-to-cash/">Order to Cash</a></li>
      <li><a href="/atlas/concepts/sap-stock-exists-not-promisable/">SAP Stock Exists but Is Not Promisable</a></li>
      <li><a href="/atlas/maps/order-to-cash-map/">Order to Cash Map</a></li>
      <li><a href="/atlas/diagnostics/sap-sales-order-block-diagnosis/">SAP Sales Order Block Diagnosis</a></li>
    </ul>
  </section>

  {% include atlas/author-block.html %}
  {% include atlas/disclaimer.html %}
</article>
