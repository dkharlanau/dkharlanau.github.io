---

layout: default
title: "SAP Sales Order Block Diagnosis"
description: "Diagnose why a sales order cannot reach delivery or billing using status, document flow, and evidence checks."
search_intent: "Why a sales order does not reach delivery or billing in SAP S/4HANA"
structured_data:
  type: TechArticle
last_modified_at: 2026-12-12
permalink: /atlas/diagnostics/sap-sales-order-block-diagnosis/
atlas_section: diagnostics
domain: SAP AMS
subdomain: Sales order support
concept_type: diagnostic guide
sap_area: "SD sales order processing"
business_process: Order to cash
status: reviewed
verified: true
review_method: agent_source_review
level: 2
last_reviewed: 2026-12-12
author: Dzmitryi Kharlanau

tags:
  - order-to-cash
  - sap-sd
  - diagnostics
related:
  - /atlas/diagnostics/sap-output-message-control-diagnostics/
  - /atlas/diagnostics/sap-delivery-block-analysis/
  - /atlas/diagnostics/sap-billing-block-analysis/
  - /atlas/diagnostics/sap-credit-management-diagnostics/
  - /atlas/diagnostics/sap-incompletion-procedure-diagnostics/
  - /atlas/concepts/order-to-cash/
  - /atlas/concepts/sap-atp-is-not-inventory/
  - /services/sap-ams-consulting/
  - /atlas/diagnostics/sap-process-audit/
robots: index,follow
sitemap: true
---
<nav class="breadcrumbs" aria-label="Breadcrumb">
  <ol>
    <li><a href="/">Home</a></li>
    <li><a href="/atlas/">Knowledge Atlas</a></li>
    <li><a href="/atlas/diagnostics/">Diagnostics</a></li>
    <li aria-current="page">SAP Sales Order Block Diagnosis</li>
  </ol>
</nav>

<article class="section note-detail atlas-page">
  <header class="note-header">
    <p class="eyebrow">Atlas Diagnostic</p>
    <h1>SAP sales order block diagnosis</h1>
    <p class="note-subtitle">A sales order can exist and still be unable to move. The useful question is not “why is the order blocked?” but “which control stops the next business step?”</p>
    <div class="atlas-pill-row">{% include atlas/status-badge.html %}</div>
  </header>

  <div class="note-body">
    <p>If the order is complete but its confirmation is missing, follow the <a href="/atlas/diagnostics/sap-output-message-control-diagnostics/">sales output diagnostic</a> to separate output determination from transmission.</p>
    <h2>Start with the next expected step</h2>
    <p>“Blocked order” is a user description, not a diagnosis. Before looking for configuration, define what should happen next. Should the order receive a confirmation, appear in the delivery due list, create a delivery, become billable, or pass a commercial approval?</p>
    <p>This changes the investigation. A delivery block, a credit decision, missing mandatory data, a rejected item, and a custom workflow can all stop progress, but they are different controls with different owners.</p>

    <h2>Separate the main paths</h2>
    <div class="decision-table">
      <table>
        <thead><tr><th>What you see</th><th>What it usually means</th><th>First evidence to check</th></tr></thead>
        <tbody>
          <tr><td>The order is incomplete</td><td>Required business data is missing or inconsistent.</td><td>Header and item incompletion status, missing fields, partner/material/customer context.</td></tr>
          <tr><td>Credit status prevents processing</td><td>A credit or risk control needs a decision or release.</td><td>Credit status, check result, exposure context, release ownership.</td></tr>
          <tr><td>Delivery cannot be created</td><td>A delivery block, due-date issue, confirmation problem, or delivery-relevant status may stop fulfilment.</td><td>Header/item block fields, schedule lines, confirmed quantity/date, delivery status.</td></tr>
          <tr><td>Billing cannot continue</td><td>A billing block or missing billing relevance may be active.</td><td>Billing block, document flow, billing status, reference document.</td></tr>
          <tr><td>The standard statuses look normal</td><td>The stop may come from workflow, compliance, enhancement, interface logic, or a business rule outside the obvious SD fields.</td><td>Messages, change history, workflow/status evidence, enhancement or integration traces used in this landscape.</td></tr>
        </tbody>
      </table>
    </div>

    <h2>A diagnostic sequence that keeps the scope small</h2>
    <ol>
      <li><strong>Capture one concrete example.</strong> Record order, item, customer, material, sales area, requested date, user message, and the business step that should happen next.</li>
      <li><strong>Read the document flow and statuses.</strong> Find the last successful step. Check header, item, and schedule-line status rather than treating the order as one object.</li>
      <li><strong>Look for explicit controls.</strong> Check incompletion, credit status, delivery or billing blocks, rejection reasons, and relevant approvals.</li>
      <li><strong>Check the data behind the control.</strong> A block can be correct while the data that triggered it is wrong. Customer, material, partner, plant, shipping, pricing, and credit data are common examples.</li>
      <li><strong>Check what changed.</strong> Compare a working order with the failing one and review recent master-data, configuration, workflow, or interface changes.</li>
      <li><strong>Test the proposed correction against the next step.</strong> The incident is not solved because a field changed. It is solved when the expected process can continue and the control still behaves correctly.</li>
    </ol>

    <h2>What not to do</h2>
    <p>Do not remove a block simply to see whether the order moves. In production, that “test” can create a delivery, invoice, credit exposure, or compliance problem. First identify why the control exists and who owns the release decision.</p>
    <p>Also avoid using authorization analysis as a generic pre-check. If a user actually receives an authorization failure during an attempted action, tools such as SU53 can help analyse that failed check. They do not explain why a business block was set in the first place.</p>

    <h2>Evidence worth putting into the ticket</h2>
    <ul>
      <li>Order and item, exact symptom, and the next expected business result.</li>
      <li>Relevant header, item, and schedule-line statuses.</li>
      <li>Block or incompletion reason and whether it was set manually or by process logic, where this is known.</li>
      <li>Customer, material, plant, dates, confirmed quantity, and credit context when relevant.</li>
      <li>Document flow before and after the stopped point.</li>
      <li>A comparable working document if one exists.</li>
      <li>The owner who can approve a release when the block represents a business control.</li>
    </ul>

    <h2>Illustrative case: an order without a delivery</h2>
    <p>Assume an order item was saved but a delivery run did not create the expected delivery. In this synthetic case, first check the processing message, delivery relevance and the schedule line's date and confirmed quantity. Then check for delivery, credit or incompletion controls. A saved order alone does not tell you which check failed; the comparison is a diagnostic starting point, not a claim about a real incident.</p>
    <p>If a delivery block is found, capture its reason and level and involve the owner before release. In the SAP ERP process documented for delivery prerequisites, header-block effectiveness depends on its delivery-type assignment, while a schedule-line block is handled differently. The applicable behavior depends on the target release and configuration.</p>

    <h2>Sources</h2>
    <ul>
      <li><a href="https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/e296651f454c4284ade361292c633d69/da10a6023e7346e782606398e4674350.html?version=2021.000">SAP Help: sales order fulfillment monitoring</a> — S/4HANA 2021 issue categories and schedule-line details.</li>
      <li><a href="https://help.sap.com/docs/SAP_ERP_SPV/072e1e902dfa4546970c7966a47c42da/571bbf53d25ab64ce10000000a174cb4.html?version=6.18.24">SAP Help: prerequisites for processing deliveries</a> — ERP 6.0 EHP8 delivery-block behavior.</li>
      <li><a href="https://help.sap.com/docs/ABAP_PLATFORM_NEW/c6e6d078ab99452db94ed7b3b7bbcccf/526716b3439b11d1896f0000e8322d00.html?version=202210.latest">SAP Help: analyzing authorization checks</a> — scope of the last failed check in SU53.</li>
    </ul>
    <p>Applications, controls and available displays vary by release and deployment. Do not infer local configuration or a real production outcome from the example.</p>

    <h2>The practical distinction</h2>
    <p>A good support result is not “block removed.” It is “the blocking control was identified, its trigger was understood, the correct owner accepted the action, and the order reached the expected next step.” That small change in wording prevents a surprising amount of bad troubleshooting.</p>

    <h2>Where to continue</h2>
    <ul>
      <li><a href="/atlas/maps/order-to-cash-map/">Order to Cash Map</a> for the wider document and control chain.</li>
      <li><a href="/atlas/diagnostics/sap-delivery-block-analysis/">SAP Delivery Block Analysis</a> when delivery creation is the exact stopped step.</li>
      <li><a href="/atlas/diagnostics/sap-billing-block-analysis/">SAP Billing Block Analysis</a> when billing is the first missing result.</li>
      <li><a href="/atlas/diagnostics/sap-credit-management-diagnostics/">SAP Credit Management Diagnostics</a> when the evidence points to credit or risk control.</li>
    </ul>
  </div>

  <aside class="atlas-meta-panel atlas-record">
    <details class="atlas-record-info"><summary>Article details</summary>
    <dl>
      <div><dt>Process</dt><dd>Order to cash</dd></div>
      <div><dt>SAP area</dt><dd>Sales order processing</dd></div>
    </dl>
    </details>
  </aside>

  <section class="atlas-related">
    <h2>Related Atlas Pages</h2>
    <ul>
      <li><a href="/atlas/concepts/order-to-cash/">Order to Cash</a></li>
      <li><a href="/atlas/concepts/sap-atp-is-not-inventory/">SAP ATP Is Not Inventory</a></li>
      <li><a href="/services/sap-ams-consulting/">SAP AMS consulting</a></li>
      <li><a href="/atlas/diagnostics/sap-process-audit/">SAP Process Audit</a></li>
    </ul>
  </section>

  {% include atlas/author-block.html %}
  {% include atlas/disclaimer.html %}
</article>
