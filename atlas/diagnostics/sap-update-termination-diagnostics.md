---
layout: default
review_method: agent_editorial_review
content_updated_at: 2026-12-10
search_intent: "What should I check before repeating a failed SAP update request in SM13?"
title: "SAP update terminated in SM13 — can the request be repeated?"
description: "Trace an SAP update termination to the failed module, check which changes reached the database, and decide whether a repeat would duplicate work."
permalink: /atlas/diagnostics/sap-update-termination-diagnostics/
last_modified_at: 2026-12-10
source_links:
  - title: "Update management in SM13"
    url: https://help.sap.com/docs/PRODUCT_ID/979cf1522d164bf7a781796efd8850ee/078cb02dc14d497f9779f7a309c1a7bc.html
  - title: "Repeating canceled updates and restrictions in classic SAP systems"
    url: https://help.sap.com/saphelp_scm700_ehp02/helpdata/EN/dc/d97a32d33b46cc8ff60e26b517b34e/content.htm
atlas_section: diagnostics
domain: SAP AMS
subdomain: SAP AMS operations
concept_type: diagnostic guide
sap_area: "Update requests / SM13"
business_process: "SAP AMS support"
status: reviewed
verified: true
level: 2
last_reviewed: 2026-12-10
author: Dzmitryi Kharlanau
tags:
  - sap-ams
  - update-termination
  - sm13
  - diagnostics
related:
  - /atlas/diagnostics/sap-short-dump-diagnostics/
  - /atlas/diagnostics/sap-lock-enqueue-diagnostics/
  - /atlas/diagnostics/sap-qrfc-trfc-diagnostics/
robots: index,follow
sitemap: true
---
<nav class="breadcrumbs" aria-label="Breadcrumb">
  <ol>
    <li><a href="/">Home</a></li>
    <li><a href="/atlas/">Knowledge Atlas</a></li>
    <li><a href="/atlas/diagnostics/">Diagnostics</a></li>
    <li aria-current="page">SAP Update Termination Diagnostics</li>
  </ol>
</nav>

<article class="section note-detail atlas-page">
  <header class="note-header">
    <p class="eyebrow">Atlas Diagnostic</p>
    <h1>SAP update terminated in SM13 — can the request be repeated?</h1>
    <p class="note-subtitle">The user saw a save fail. Before anyone enters the document again, find out which changes survived.</p>
    <div class="atlas-pill-row">{% include atlas/status-badge.html %}</div>
  </header>

  <div class="note-body">
    <p>In classic ABAP update management, use <code>SM13</code> to find the request for the affected client, user and time. Open its details and read the failed update module and error. A message about an update termination tells you that processing stopped. You still need to establish which business change is missing.</p>
    <h2>Match the request to the save</h2>
    <p>A common problem in reconstructing a failed save is that the user may already have tried again. List the attempts in order, including any successful follow-up. Compare the affected business key and the saved values with the intended change. A document number alone leaves open whether the document exists in the expected state.</p>
    <p>In the classic two-stage model, <a href="https://help.sap.com/saphelp_snc70/helpdata/en/e5/de86f335cd11d3acb00000e83539c3/content.htm">V2 modules run in a separate database transaction after V1 completes</a>. For a V2 failure, verify the main document separately from the dependent result. With a V1 failure, verify what actually persisted before discussing re-entry. The application design determines which changes belong together.</p>
    <h2>What caused the update to stop?</h2>
    <ul>
    <li>If a runtime error accompanied the failure, match the module, user and time to the <a href="/atlas/diagnostics/sap-short-dump-diagnostics/">ABAP short dump</a>. A dump in a different step needs its own explanation.</li>
    <li>If the error names a locked object, compare its exact key with the <a href="/atlas/diagnostics/sap-lock-enqueue-diagnostics/">SM12 owner and lock argument</a>. An existing lock may still protect work in progress.</li>
    <li>If a queue reports <code>WAITUPDA</code>, record the dependent <a href="/atlas/diagnostics/sap-qrfc-trfc-diagnostics/">outbound qRFC unit</a>. Restarting the queue cannot establish whether its prerequisite update succeeded.</li>
    </ul>
    <h2>How a second save changes the risk of a repeat</h2>
    <p><strong>Synthetic example.</strong> At 09:14 a buyer saves a quantity change from 8 to 12. An update terminates. At 09:18 a colleague saves the same item with a revised quantity of 10. The current item shows 10. Repeating the earlier request could conflict with a later business decision.</p>
    <p>Ask the buyer which quantity is now intended and compare the change history and follow-on documents. If the second save never occurred, the current value is still 8 and the first request is eligible for repeat, the application owner can assess a controlled recovery after the error is corrected.</p>
    <h2>Choose one recovery path</h2>
    <p>Some update requests cannot be repeated through SM13. Check the request status and the application procedure with the responsible administrator. Agree who will repeat the request or re-enter the change and keep other attempts on hold. Confirm the final quantity, dependent postings and queue progress. Clearing the error list alone leaves the business question unanswered.</p>

    <h2>SAP documentation</h2>
    <ul>
      <li><a href="https://help.sap.com/docs/PRODUCT_ID/979cf1522d164bf7a781796efd8850ee/078cb02dc14d497f9779f7a309c1a7bc.html">Update management in SM13</a></li>
      <li><a href="https://help.sap.com/saphelp_scm700_ehp02/helpdata/EN/dc/d97a32d33b46cc8ff60e26b517b34e/content.htm">Repeating canceled updates and restrictions in classic SAP systems</a></li>
    </ul>
  </div>

  {% include atlas/author-block.html %}
  {% include atlas/disclaimer.html %}
</article>
