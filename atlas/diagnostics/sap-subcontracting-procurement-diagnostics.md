---
layout: default
title: "SAP Subcontracting Procurement Diagnostics"
description: "Trace SAP subcontracting provision, component consumption, supplier stock, goods receipt and invoice valuation before correcting an exception."
permalink: /atlas/diagnostics/sap-subcontracting-procurement-diagnostics/
atlas_section: diagnostics
domain: SAP AMS
subdomain: Procurement and logistics
concept_type: diagnostic guide
sap_area: "MM special procurement"
business_process: Procure to pay
search_intent: "Diagnose SAP subcontracting component provision and consumption mismatches"
last_modified_at: 2026-12-08
status: needs_verification
verified: false
last_reviewed: 2026-06-05
author: Dzmitryi Kharlanau

tags:
  - procure-to-pay
  - sap-mm
  - diagnostics
  - special-procurement
related:
  - /atlas/diagnostics/sap-purchase-order-creation-diagnostics/
  - /atlas/diagnostics/sap-material-document-diagnostics/
  - /atlas/diagnostics/sap-consignment-procurement-diagnostics/
robots: noindex,follow
sitemap: false
---
<nav class="breadcrumbs" aria-label="Breadcrumb">
  <ol>
    <li><a href="/">Home</a></li>
    <li><a href="/atlas/">Knowledge Atlas</a></li>
    <li><a href="/atlas/diagnostics/">Diagnostics</a></li>
    <li aria-current="page">SAP Subcontracting Procurement Diagnostics</li>
  </ol>
</nav>

<article class="section note-detail atlas-page">
  <header class="note-header">
    <p class="eyebrow">Atlas Diagnostic</p>
    <h1>SAP subcontracting procurement diagnostics</h1>
    <p class="note-subtitle">A first-pass structure for finding why subcontracting components are not issued, finished goods are not received, or costs are misallocated.</p>
    <div class="atlas-pill-row">{% include atlas/status-badge.html %}</div>
  </header>

  <div class="note-body">
    <p><em>Author: Dzmitryi Kharlanau. Editorial review of this revision is pending.</em></p>

    <h2>Problem: the supplier has the parts, but the receipt fails</h2>
    <p>A subcontractor reports that 40 assemblies are ready. SAP cannot post the receipt because a component is missing, even though purchasing says that all parts were shipped. The first question is not whether the BOM is wrong. It is whether the required stock exists for the right supplier and whether the planned consumption describes the work actually completed.</p>

    <h2>Follow the material and the money</h2>
    <p>In standard stock subcontracting, the purchase order (PO) uses item category L and contains the components to be supplied. These may come from a bill of materials (BOM) or be entered manually. The PO component list is the operational plan for that order; today's BOM is not proof of what was agreed earlier. See <a href="https://learning.sap.com/courses/detailing-subcontracting-and-supplier-consignment/outlining-subcontracting_af403e3e-188d-4dbb-bde1-632253739fa6">SAP Learning: Outlining Subcontracting</a>.</p>
    <ol>
      <li><strong>Plan and order:</strong> MRP or a buyer creates demand for the assembly; purchasing confirms the supplier, plant, quantity, component list and service price.</li>
      <li><strong>Provide components:</strong> standard movement 541 transfers company-owned components to stock held for the subcontractor (special stock O). It is not component consumption. A separate delivery may support the physical shipment.</li>
      <li><strong>Receive the assembly:</strong> standard goods receipt 101 records the finished product; component consumption (543) reduces stock held for that supplier. Check both lines, not just the receipt header.</li>
      <li><strong>Verify the supplier invoice:</strong> the supplier normally charges for subcontracting work. The assembly's valuation also considers the components consumed. FI/CO must distinguish the service price, component value and any valuation difference; the exact accounts and amounts depend on price control and account determination.</li>
    </ol>
    <p>SAP documents these stock events in <a href="https://help.sap.com/docs/SAP_S4HANA_CLOUD/0e602d466b99490187fcbb30d1dc897c/857bfa75f4c3453bacf512c3f9a1a970.html">Subcontracting (Public Edition)</a> and describes the receipt, supplier stock and invoice sequence in <a href="https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/fe39e10a9a864a8f8dc9537704f0fa13/4f13b953495bb44ce10000000a174cb4.html">Subcontracting (S/4HANA Inventory Management)</a>. If the assembly is needed for a sales order or production, confirm its actual usable stock and availability separately before promising a delivery.</p>

    <h2>Diagnostic workflow: find the first failed control</h2>
    <ol>
      <li><strong>Check the order.</strong> Read the PO item, component quantities, units, plant, supplier, receipt quantity and change history. Confirm the current order component list against the approved production requirement. Do not assume a later BOM change was copied to an existing order.</li>
      <li><strong>Check provision.</strong> Match the supplier's receipt evidence to material documents, including reversals, and the supplier-specific stock balance. Stock at another supplier, plant, batch or in quality inspection is not proof of usable stock here. A delivery message alone does not prove a posting. Components purchased directly for the subcontractor can also arrive into supplier stock without a separate 541 from your warehouse; check that PO's receipt. See <a href="https://learning.sap.com/courses/inventory-management-and-physical-inventory-in-sap-s-4hana/performing-the-process-of-subcontracting">SAP Learning: Performing the Process of Subcontracting</a>.</li>
      <li><strong>Check consumption.</strong> Read the exact posting error if receipt failed. If it succeeded, compare the component lines and net consumption (including reversals and adjustments) with the supplier's confirmed usage. Check the component unit and batch. SAP allows component quantity correction during the receipt where needed; see <a href="https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/91b21005dded4984bcccf4a69ae1300c/b591e33c19fc4bd7a07959bab5eb13d8.html">How to Post a Goods Receipt with Subcontracting</a>.</li>
      <li><strong>Check financial evidence.</strong> Read PO history, the material and accounting documents, and supplier invoice. Do not treat the difference between total assembly inventory value and supplier invoice as an invoice defect. Check the agreed service price and component valuation separately, and involve FI/CO for unexpected account postings.</li>
    </ol>
    <p>For classic GUI systems, ME23N and MMBE can help with order and stock context; use material-document display and the subcontracting cockpit for the posted movements. MIGO is a posting tool, not a safe way to reproduce an error in production. Use display-only access for diagnosis. Public Edition uses the available Fiori apps and business roles; do not assume classic transaction or direct table access.</p>

    <h2>Synthetic example: 120 parts sent does not mean 120 parts consumed</h2>
    <p>Assume a PO for 60 assemblies with two components per assembly, one supplier and one plant, no other movements, no batch restrictions and a common unit of measure. Provision of 120 components is posted. A partial receipt of 40 assemblies records consumption of 80 components. SAP now shows 40 components held for the supplier. The subcontractor later confirms that 84 were used, with 36 physically remaining.</p>
    <p>The four-component difference is a consumption issue, not missing provision. Sending or posting another 120 components would hide the difference. Under these assumptions, an approved subsequent adjustment of four additional components should bring the recorded balance from 40 to 36. If the supplier had instead confirmed consumption of 80, the remaining 40 would be normal stock for the next partial receipt, not a defect.</p>
    <p>For a separate simplified value illustration, assume a service price of EUR 5 per assembly and a component value of EUR 2 each, ignoring tax, other charges and price differences. The initial receipt of 40 assemblies combines EUR 200 of service value and EUR 160 of component value. A EUR 200 service invoice is therefore not short by EUR 160. This is a value illustration, not a universal journal-entry template.</p>

    <h2>Three solution paths</h2>
    <ol>
      <li><strong>Missing provision:</strong> when the supplier has physically received the components but SAP has no matching posting, warehouse and purchasing reconcile the shipment and stock before authorizing the missing transaction. If the parts never arrived, arrange supply rather than inventing a receipt. Verify the supplier-specific usable stock and avoid duplicating a direct-delivery receipt.</li>
      <li><strong>Wrong planned components:</strong> purchasing and engineering confirm the intended component list and correct the PO or BOM through the approved change process. Test future and existing orders separately. Review any receipts already posted before changing the plan.</li>
      <li><strong>Real usage variance after receipt:</strong> obtain the supplier's usage confirmation, check existing corrections, then have authorized inventory staff process the subsequent adjustment. If the original receipt itself is wrong, assess reversal and reposting with FI/CO and downstream owners. SAP provides <a href="https://help.sap.com/docs/SAP_S4HANA_CLOUD/32da8359c8ee4e8b8e8c5e15cacba5aa/79824a704b7742ff8252c0c8575fbea3.html">Post Subsequent Adjustment (F5476)</a> in the documented cloud context. Check availability in your release.</li>
    </ol>
    <p>Do not change movement types, add fictitious stock, or release an invoice simply to close the ticket. Confirm the supplier balance, net consumption, assembly receipt, accounting impact and invoice status after an approved correction.</p>

    <h2>AI experiment: classify the exception before opening SAP</h2>
    <p>In ten working days, prepare 40 synthetic cases with stable row IDs: PO components, provision and consumption movements, supplier count and usage notes, invoice service price, units and dates. Include ten cases with legitimate partial receipts or direct delivery, ten with incomplete or contradictory evidence, and twenty with confirmed errors. An MM reviewer freezes the expected next check and defect labels before testing.</p>
    <p><strong>Baseline:</strong> a spreadsheet calculates signed stock movements at supplier, plant, component and applicable batch level, normalizes units, and uses fixed rules to suggest a next check or mark evidence missing. <strong>AI-assisted:</strong> use the same calculations and a local or approved chat model to group the supplier notes with evidence rows and explain the next read-only check. The model must not calculate or change stock itself. No SAP connection is needed.</p>
    <p>Compare correct next checks across all 40 cases, false positives among the ten legitimate cases, missed defects among the twenty confirmed errors, and correct abstention among the ten incomplete cases. Record total analyst time including correction of AI output. A pilot passes only if median review time falls by at least 20%, with no increase in false positives or missed defects and no unsafe recommendation. Stop immediately for invented evidence, disclosure of restricted data or advice to post without approval. The MM reviewer owns classification; inventory and FI/CO owners authorize any real correction. These are proposed targets, not measured results.</p>

    <h2>Boundaries and transfer exercise</h2>
    <p>This guide covers ordinary stock subcontracting, not repair subcontracting, external processing of production operations, by-products or customer special stock. Local negative-stock rules, warehouse integration, stock types, valuation and posting authorizations need separate checks. Try the example again with 120 components purchased directly for the supplier. Which evidence proves provision now, and which checks remain unchanged?</p>
    <p class="disclaimer">This is not official SAP documentation and not a replacement for system-specific analysis.</p>
  </div>

  <aside class="atlas-meta-panel atlas-record">
    <details class="atlas-record-info"><summary>Article details</summary>
    <dl>
      <div><dt>Process</dt><dd>Procure to pay</dd></div>
      <div><dt>SAP area</dt><dd>MM special procurement</dd></div>
    </dl>
    </details>
  </aside>

  <section class="atlas-related">
    <h2>Related Atlas Pages</h2>
    <ul>
      <li><a href="/atlas/diagnostics/sap-purchase-order-creation-diagnostics/">SAP Purchase Order Creation Diagnostics</a></li>
      <li><a href="/atlas/diagnostics/sap-material-document-diagnostics/">SAP Material Document Diagnostics</a></li>
      <li><a href="/atlas/diagnostics/sap-consignment-procurement-diagnostics/">SAP Consignment Procurement Diagnostics</a></li>
    </ul>
  </section>

  {% include atlas/author-block.html %}
  {% include atlas/disclaimer.html %}
</article>
