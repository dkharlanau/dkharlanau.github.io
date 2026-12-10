---
layout: default
review_method: agent_editorial_review
content_updated_at: 2026-12-10
search_intent: "How do I trace a completed SAP CPI message to the receiver using the MPL and correlation ID?"
title: "SAP Cloud Integration shows Completed. Where is the document?"
description: "Use the message processing log in SAP Cloud Integration to follow one iFlow execution, match the receiver request and check for a missing or duplicate posting."
permalink: /atlas/diagnostics/sap-btp-cloud-integration-diagnostics/
last_modified_at: 2026-12-10
source_links:
  - title: "Monitor message processing"
    url: https://help.sap.com/docs/integration-suite/sap-integration-suite/monitor-message-processing
  - title: "Using IDs to filter messages"
    url: https://help.sap.com/docs/integration-suite/sap-integration-suite/using-ids-to-filter-messages
  - title: "Reading the message processing log"
    url: https://help.sap.com/docs/cloud-integration/sap-cloud-integration/checking-out-message-processing-log
atlas_section: diagnostics
domain: SAP AMS
subdomain: Integration
concept_type: diagnostic guide
sap_area: "SAP BTP Cloud Integration"
business_process: "Integration operations"
status: reviewed
verified: true
level: 2
last_reviewed: 2026-12-10
author: Dzmitryi Kharlanau
tags:
  - sap-ams
  - btp
  - cloud-integration
  - cpi
  - integration
related:
  - /atlas/diagnostics/idoc-aif-integration-diagnostics/
  - /atlas/diagnostics/sap-soap-diagnostics/
  - /atlas/diagnostics/sap-odata-service-diagnostics/
  - /atlas/diagnostics/sap-idoc-status-diagnostics/
robots: index,follow
sitemap: true
---
<nav class="breadcrumbs" aria-label="Breadcrumb">
  <ol>
    <li><a href="/">Home</a></li>
    <li><a href="/atlas/">Knowledge Atlas</a></li>
    <li><a href="/atlas/diagnostics/">Diagnostics</a></li>
    <li aria-current="page">SAP BTP Cloud Integration Diagnostics</li>
  </ol>
</nav>

<article class="section note-detail atlas-page">
  <header class="note-header">
    <p class="eyebrow">Atlas Diagnostic</p>
    <h1>SAP Cloud Integration shows Completed. Where is the document?</h1>
    <p class="note-subtitle">The integration flow finished. The receiving team still needs a way to find the order, invoice or master-data change.</p>
    <div class="atlas-pill-row">{% include atlas/status-badge.html %}</div>
  </header>

  <div class="note-body">
    <p>Open <strong>Monitor Message Processing</strong> in the correct tenant. Filter by the integration flow and a narrow time range. Select the execution that corresponds to the missing business event and inspect its message processing log (MPL). <strong>Completed</strong> describes that execution. What it proves about delivery depends on the steps in the flow and the receiver’s response contract.</p>
    <h2>Which identifier should you send to the receiver?</h2>
    <ul>
    <li>The <strong>Message ID</strong> locates an individual processing log. Two attempts for the same order can have different IDs.</li>
    <li>A <strong>Correlation ID</strong> helps find related messages where the scenario carries that correlation across processing steps. Inspect the receiver on each entry. One group can cover multiple destinations.</li>
    <li>An <strong>Application ID</strong>, when the flow supplies one, can help locate a business reference. Check its meaning with the flow owner before treating it as a unique order key.</li>
    </ul>
    <p>Give the receiving team a reference they can actually search for. Pair the outbound business key with the receiver, operation, time zone and any identifier returned by the adapter. Keep payloads and credentials out of shared tickets.</p>
    <h2>Why one order can have two delivery outcomes</h2>
    <p><strong>Synthetic example.</strong> A flow distributes order 4701 to a warehouse and an archive. The archive team finds a completed message at 10:03. The symptom reported by operations concerns the other destination. The warehouse has no picking request. Match 4701 to the warehouse branch and inspect the endpoint and response for that branch. Evidence from the archive cannot settle the warehouse question.</p>
    <p>If the warehouse call returned an acceptance reference, use it to find the receiving message. An <a href="/atlas/diagnostics/idoc-aif-integration-diagnostics/">inbound IDoc with status 51</a> moves the investigation to application posting. An <a href="/atlas/diagnostics/sap-soap-diagnostics/">asynchronous SOAP request</a> needs its own message history. For an <a href="/atlas/diagnostics/sap-odata-service-diagnostics/">OData batch</a>, read the result of the operation that should have created the request.</p>
    <h2>What to do when the log says Failed</h2>
    <p>Find the failing step and determine whether any receiver call already ran. A mapping error before the first send and a timeout after the receiver accepted work have different recovery risks. Check each destination that may already have acted. Reconcile the number of warehouse requests against the expected order lines before authorizing a replay, especially when the same flow also writes to the archive.</p>

    <h2>SAP documentation</h2>
    <ul>
      <li><a href="https://help.sap.com/docs/integration-suite/sap-integration-suite/monitor-message-processing">Monitor message processing</a></li>
      <li><a href="https://help.sap.com/docs/integration-suite/sap-integration-suite/using-ids-to-filter-messages">Using IDs to filter messages</a></li>
      <li><a href="https://help.sap.com/docs/cloud-integration/sap-cloud-integration/checking-out-message-processing-log">Reading the message processing log</a></li>
    </ul>
  </div>

  {% include atlas/author-block.html %}
  {% include atlas/disclaimer.html %}
</article>
