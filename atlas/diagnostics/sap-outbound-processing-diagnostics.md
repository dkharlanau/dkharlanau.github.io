---
layout: default
review_method: agent_editorial_review
content_updated_at: 2026-12-10
search_intent: "How do I check why SAP did not dispatch a collected outbound IDoc in status 30?"
title: "Outbound IDoc stuck in status 30 or missing after 03?"
description: "Check WE20 and the RSEOUT00 job for collected outbound IDocs. After status 03, trace the port handoff to the actual receiver before resending."
permalink: /atlas/diagnostics/sap-outbound-processing-diagnostics/
source_links:
  - title: "IDoc direction and status ranges"
    url: https://help.sap.com/docs/SUPPORT_CONTENT/sapclass/3363506673.html
  - title: "Scheduling IDoc transfer to the communication layer"
    url: https://help.sap.com/docs/ABAP_PLATFORM_NEW/8f3819b0c24149b5959ab31070b64058/4ab8e65abe183199e10000000a421937.html
  - title: "IDoc records and status codes"
    url: https://help.sap.com/docs/SUPPORT_CONTENT/abap/3353524012.html
  - title: "Checking an IDoc transfer by tRFC"
    url: https://help.sap.com/docs/ABAP_PLATFORM_NEW/8f3819b0c24149b5959ab31070b64058/4ab7bfd56dbe6d8be10000000a42189c.html
atlas_section: diagnostics
domain: SAP AMS
subdomain: Integration and interfaces
concept_type: diagnostic guide
sap_area: IDoc / ALE / outbound
business_process: Integration
status: reviewed
verified: true
last_reviewed: 2026-12-10
author: Dzmitryi Kharlanau
tags:
- integration
- sap-ale
- diagnostics
- outbound
related:
  - /atlas/diagnostics/sap-idoc-status-diagnostics/
  - /atlas/diagnostics/sap-background-job-diagnostics/
  - /atlas/diagnostics/sap-qrfc-trfc-diagnostics/
  - /atlas/diagnostics/sap-btp-cloud-integration-diagnostics/
  - /atlas/diagnostics/sap-inbound-processing-diagnostics/
robots: index,follow
sitemap: true
level: 2
last_modified_at: 2026-12-10
---
<nav class="breadcrumbs" aria-label="Breadcrumb">
  <ol>
    <li><a href="/">Home</a></li>
    <li><a href="/atlas/">Knowledge Atlas</a></li>
    <li><a href="/atlas/diagnostics/">Diagnostics</a></li>
    <li aria-current="page">SAP Outbound Processing Diagnostics</li>
  </ol>
</nav>

<article class="section note-detail atlas-page">
  <header class="note-header">
    <p class="eyebrow">Atlas Diagnostic</p>
    <h1>Outbound IDoc stuck in status 30 or missing after 03?</h1>
    <p class="note-subtitle">Your next check depends on whether the sender created the IDoc, collected it for dispatch or already handed it to the port.</p>
    <div class="atlas-pill-row">{% include atlas/status-badge.html %}</div>
  </header>

  <div class="note-body">
    <p>In the sending SAP system, search <code>WE02</code> or <code>WE05</code> with direction 1 (outbound), receiver, message type and the relevant date range. Direction 2 selects inbound messages. Read the status history of the matching record. In this flow, <strong>30</strong> means ready for dispatch and <strong>03</strong> records the handoff to the port.</p>
    <h2>Why was no outbound IDoc created?</h2>
    <p>Check the source document and the event expected to create the message. For classic Message Control, inspect the output record and processing log. Other applications may use change pointers, a scheduled extract or a different output framework. Use the <a href="/atlas/diagnostics/sap-ale-distribution-model-diagnostics/">ALE distribution model</a> when it determines the receivers. When the problem occurs before IDoc creation, a dispatch job has nothing to send.</p>
    <h2>Status 30 and the collection window</h2>
    <p>Open the outbound parameters in <code>WE20</code> for this receiver and message type. When the partner profile collects IDocs, <code>RSEOUT00</code> normally dispatches the selected records later. Compare the creation time with the next eligible <a href="/atlas/diagnostics/sap-background-job-diagnostics/">SM37 job run and variant</a>. Check whether that run actually selected the partner and message type.</p>
    <p><strong>Synthetic example.</strong> A collection runs at 14:00 and 14:15. An IDoc created at 14:02 is still at 30 at 14:07. That fits the schedule. At 14:20 the same observation deserves a closer look. Did the 14:15 run start, and did its selection include this partner? If the profile specifies immediate transfer, investigate that processing path instead of assuming a scheduled delay.</p>
    <h2>Status 03 and an empty receiver search</h2>
    <p>Check which port and route the sender used. For tRFC, take the transaction ID from the status details where available and check <a href="/atlas/diagnostics/sap-qrfc-trfc-diagnostics/">SM58 in the sending system</a>. For a middleware route, follow the <a href="/atlas/diagnostics/sap-btp-cloud-integration-diagnostics/">receiver step in the processing log</a>. A successful port handoff alone cannot confirm the order was posted.</p>
    <p>Ask the receiver to <a href="/atlas/diagnostics/sap-inbound-processing-diagnostics/">search inbound records</a> using the partner pair, business reference and time window. The receiver can assign its own IDoc number. If it already has the message, follow its <a href="/atlas/diagnostics/sap-idoc-status-diagnostics/">inbound status</a> and application result. Reduce the risk of a duplicate by reconciling previous attempts and agreeing how the receiver will recognize a resend.</p>

    <h2>SAP documentation</h2>
    <ul>
      <li><a href="https://help.sap.com/docs/SUPPORT_CONTENT/sapclass/3363506673.html">IDoc direction and status ranges</a></li>
      <li><a href="https://help.sap.com/docs/ABAP_PLATFORM_NEW/8f3819b0c24149b5959ab31070b64058/4ab8e65abe183199e10000000a421937.html">Scheduling IDoc transfer to the communication layer</a></li>
      <li><a href="https://help.sap.com/docs/SUPPORT_CONTENT/abap/3353524012.html">IDoc records and status codes</a></li>
      <li><a href="https://help.sap.com/docs/ABAP_PLATFORM_NEW/8f3819b0c24149b5959ab31070b64058/4ab7bfd56dbe6d8be10000000a42189c.html">Checking an IDoc transfer by tRFC</a></li>
    </ul>
  </div>

  {% include atlas/author-block.html %}
  {% include atlas/disclaimer.html %}
</article>
