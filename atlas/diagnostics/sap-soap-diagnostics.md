---
layout: default
review_method: agent_editorial_review
content_updated_at: 2026-12-10
last_modified_at: 2026-12-10
search_intent: "Why is a failed SAP SOAP request missing from SRT_MONI?"
title: "SRT_MONI or SRT_ELOG? Finding an SAP SOAP failure"
description: "Choose the ABAP web service monitor for a synchronous fault or an asynchronous message. Trace a timeout before asking the sender to retry."
permalink: /atlas/diagnostics/sap-soap-diagnostics/
source_links:
  - title: "Monitoring ABAP web service messages"
    url: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/7b5bc94d359f4d74843a659b5d35bb36/b389c0c71e1444c0a075996cdf94df6a.html
  - title: "Displaying the web service error log"
    url: https://help.sap.com/docs/SAP_NETWEAVER_AS_ABAP_752/684cffda9cbc4187ad7dad790b03b983/c154dae3daa84deda5ba3de46425832f.html
atlas_section: diagnostics
domain: SAP AMS
subdomain: Integration
concept_type: diagnostic guide
sap_area: "SOAP / Web services / proxies"
business_process: "Integration operations"
status: reviewed
verified: true
level: 2
last_reviewed: 2026-12-10
author: Dzmitryi Kharlanau
tags:
  - sap-ams
  - soap
  - web-services
  - proxy
  - integration
related:
  - /atlas/diagnostics/sap-btp-cloud-integration-diagnostics/
  - /atlas/diagnostics/sap-business-partner-replication-diagnostics/
  - /atlas/diagnostics/sap-application-log-diagnostics/
robots: index,follow
sitemap: true
---
<nav class="breadcrumbs" aria-label="Breadcrumb">
  <ol>
    <li><a href="/">Home</a></li>
    <li><a href="/atlas/">Knowledge Atlas</a></li>
    <li><a href="/atlas/diagnostics/">Diagnostics</a></li>
    <li aria-current="page">SAP SOAP Diagnostics</li>
  </ol>
</nav>

<article class="section note-detail atlas-page">
  <header class="note-header">
    <p class="eyebrow">Atlas Diagnostic</p>
    <h1>SRT_MONI or SRT_ELOG? Finding an SAP SOAP failure</h1>
    <p class="note-subtitle">Start with how the service replies. A caller waiting for an immediate answer leaves a different trail from a message queued for later processing.</p>
    <div class="atlas-pill-row">{% include atlas/status-badge.html %}</div>
  </header>

  <div class="note-body">
    <p>For an ABAP web service, use <code>SRT_MONI</code> to look for persisted asynchronous messages. For a synchronous failure, start with the caller’s response and <code>SRT_ELOG</code>. The error log can also contain asynchronous errors. An empty message monitor is quite possible after a synchronous fault.</p>
    <h2>Did the problem reach the provider?</h2>
    <p>Identify the operation, consumer, provider, client and time including the time zone. Check where the endpoint actually points. A reverse proxy may have returned an HTTP error before the request reached the ABAP runtime. If the route includes <a href="/atlas/diagnostics/sap-btp-cloud-integration-diagnostics/">SAP Cloud Integration</a>, compare the receiver call in the integration flow with the provider log.</p>
    <p>For a synchronous call, keep the fault code, sanitized fault text and any request identifier. Match them to the service and timestamp in the provider’s error log. Check the log retention period and your selection before ruling out an earlier error.</p>
    <h2>An asynchronous request has two questions</h2>
    <ol>
    <li>Can you find the persisted message for this operation and receiver? Inspect its processing state and any related errors. If an ordered sequence is involved, check whether an earlier message is still outstanding.</li>
    <li>What did the application do with it? Follow the business reference to the expected object. Where the service contract defines a separate confirmation, trace that message independently. <a href="/atlas/diagnostics/sap-business-partner-replication-diagnostics/">Business Partner replication</a> is one example.</li>
    </ol>
    <h2>A timeout with a document on the other side</h2>
    <p><strong>Illustrative case.</strong> A caller times out after submitting a creation request. There is no entry in SRT_MONI. The provider finds a document with the same external reference and creation time. Before requesting a retry, compare the sender, operation, item values and any earlier attempts. A reference reused by another sender can produce a convincing false match.</p>
    <p>If the document matches, investigate why the reply failed to reach the caller. If a provider fault instead shows the request was rejected before posting, resolve that fault and agree how to retry. If neither can be established, keep the outcome open and involve the application owner. The next step is to reconcile the original request against the receiver’s records. Until then, a retry carries a risk of creating a second document.</p>

    <h2>SAP documentation</h2>
    <ul>
      <li><a href="https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/7b5bc94d359f4d74843a659b5d35bb36/b389c0c71e1444c0a075996cdf94df6a.html">Monitoring ABAP web service messages</a></li>
      <li><a href="https://help.sap.com/docs/SAP_NETWEAVER_AS_ABAP_752/684cffda9cbc4187ad7dad790b03b983/c154dae3daa84deda5ba3de46425832f.html">Displaying the web service error log</a></li>
    </ul>
  </div>

  {% include atlas/author-block.html %}
  {% include atlas/disclaimer.html %}
</article>
