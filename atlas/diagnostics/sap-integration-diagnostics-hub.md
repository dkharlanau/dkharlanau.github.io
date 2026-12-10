---
layout: default
review_method: agent_editorial_review
content_updated_at: 2026-12-10
level: 2
search_intent: "Which SAP transaction or monitor can locate a missing interface message?"
title: "Which SAP monitor should I open for a missing message?"
description: "Choose a first check for an IDoc, queued RFC, SOAP request, OData call or SAP Cloud Integration flow. Trace the missing handoff with one business reference."
permalink: /atlas/diagnostics/sap-integration-diagnostics-hub/
last_modified_at: 2026-12-10
source_links:
  - title: "IDoc direction and status ranges"
    url: https://help.sap.com/docs/SUPPORT_CONTENT/sapclass/3363506673.html
  - title: "Queue status in SMQ1 and table ARFCRSTATE"
    url: https://help.sap.com/docs/SAP_NETWEAVER_700/109c9fd96c53101484f0ceb38844e91e/48c1642f425831ebe10000000a42189b.html
  - title: "Monitoring ABAP web service messages"
    url: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/7b5bc94d359f4d74843a659b5d35bb36/b389c0c71e1444c0a075996cdf94df6a.html
  - title: "SAP Gateway troubleshooting tools"
    url: https://help.sap.com/docs/ABAP_PLATFORM_NEW/68bf513362174d54b58cddec28794093/052ffe50645c741ae10000000a423f68.html
  - title: "Monitor message processing"
    url: https://help.sap.com/docs/integration-suite/sap-integration-suite/monitor-message-processing
atlas_section: diagnostics
domain: SAP AMS
subdomain: Integration
concept_type: diagnostic guide
sap_area: "IDoc / AIF / RFC / ALE"
business_process: "Integration operations"
status: reviewed
verified: true
last_reviewed: 2026-12-10
author: Dzmitryi Kharlanau
tags:
  - sap-ams
  - integration
  - idoc
  - qrfc
related:
  - /atlas/diagnostics/sap-idoc-status-diagnostics/
  - /atlas/diagnostics/sap-qrfc-trfc-diagnostics/
  - /atlas/diagnostics/idoc-aif-integration-diagnostics/
  - /atlas/diagnostics/sap-btp-cloud-integration-diagnostics/
  - /atlas/diagnostics/sap-soap-diagnostics/
  - /atlas/diagnostics/sap-odata-service-diagnostics/
  - /atlas/diagnostics/sap-interface-monitoring-diagnostics/
robots: index,follow
sitemap: true
---
<nav class="breadcrumbs" aria-label="Breadcrumb">
  <ol>
    <li><a href="/">Home</a></li>
    <li><a href="/atlas/">Knowledge Atlas</a></li>
    <li><a href="/atlas/diagnostics/">Diagnostics</a></li>
    <li aria-current="page">SAP Integration Diagnostics Hub</li>
  </ol>
</nav>

<article class="section note-detail atlas-page">
  <header class="note-header">
    <p class="eyebrow">Atlas Diagnostic Hub</p>
    <h1>Which SAP monitor should I open for a missing message?</h1>
    <p class="note-subtitle">Start from the last record you can identify. Use its key to find the next record on the actual route.</p>
    <div class="atlas-pill-row">{% include atlas/status-badge.html %}</div>
  </header>

  <div class="note-body">
    <p>For a design decision, compare <a href="/atlas/concepts/rest-vs-odata-vs-soap-vs-idoc-vs-events/">SAP integration interfaces</a> and <a href="/atlas/concepts/synchronous-vs-asynchronous-integration/">synchronous and asynchronous processing</a>.</p>
    <p>When the last confirmed handoff is unclear, <a href="/atlas/diagnostics/sap-middleware-ownership-diagnostics/">trace the sender, runtime and receiver evidence</a>. Before a resend, use the <a href="/atlas/diagnostics/sap-integration-error-handling-diagnostics/">retry decision guide</a>.</p>
    <p>Ask the sender for one example, the intended receiver and the time including the time zone. Then ask what “sent” means in this case. A saved order, an outbound message number and a reply from the receiver give you three different places to start.</p>
    <h2>Choose by the record in front of you</h2>
    <div class="decision-table"><table><thead><tr><th>What you have</th><th>First check</th><th>What to take to the next team</th></tr></thead><tbody>
    <tr><td>A document with no outgoing IDoc</td><td>Trace the <a href="/atlas/diagnostics/sap-outbound-processing-diagnostics/">output trigger and outbound selection</a>. For ALE distribution, check the <a href="/atlas/diagnostics/sap-ale-distribution-model-diagnostics/">receiver model</a>.</td><td>Expected recipient, message type and trigger result</td></tr>
    <tr><td>An IDoc number</td><td>Read the <a href="/atlas/diagnostics/sap-idoc-status-diagnostics/">direction and status history in WE02</a>. If the same IDoc is missing in AIF, check <a href="/atlas/diagnostics/idoc-aif-integration-diagnostics/">how AIF is configured</a>.</td><td>Partner pair, business key and first unexplained status</td></tr>
    <tr><td>An RFC transaction or queue</td><td>Use <a href="/atlas/diagnostics/sap-qrfc-trfc-diagnostics/">SM58 for tRFC, SMQ1 or SMQ2 for qRFC</a>. For a failed connection check the <a href="/atlas/diagnostics/sap-rfc-destination-diagnostics/">RFC destination</a>.</td><td>Destination, transaction ID or first waiting unit and error text</td></tr>
    <tr><td>An integration flow run</td><td>Find the receiver step in the <a href="/atlas/diagnostics/sap-btp-cloud-integration-diagnostics/">Cloud Integration message processing log</a>.</td><td>Receiver, application reference and response</td></tr>
    <tr><td>An ABAP SOAP fault or message ID</td><td>Choose <a href="/atlas/diagnostics/sap-soap-diagnostics/">SRT_ELOG or SRT_MONI</a> from the service interaction.</td><td>Operation, caller, time and message reference</td></tr>
    <tr><td>A failed OData operation</td><td>Read the response and <a href="/atlas/diagnostics/sap-odata-service-diagnostics/">match the Gateway and back-end logs</a>.</td><td>Method, resource, failing operation and transaction ID if available</td></tr>
    </tbody></table></div>
    <h2>The same symptom can have two starting points</h2>
    <p><strong>Synthetic example.</strong> A warehouse cannot find a delivery. The sender shows an outbound IDoc with status 30. Look for its dispatch run. Now suppose the receiver can instead show the matching inbound IDoc with an application error. Read that error with the receiving team. Requesting another delivery message would add a second attempt before anyone understands the first.</p>
    <p>The table assumes you know which technology carried the message. A business reference alone is not a unique message ID. If the team cannot identify the channel, compare a successful transfer for the same partner and document type. If failures repeatedly escape detection, use the <a href="/atlas/diagnostics/sap-interface-monitoring-diagnostics/">interface monitoring guide</a> to decide which missing event or delay should raise an alert.</p>

    <h2>SAP documentation</h2>
    <ul>
      <li><a href="https://help.sap.com/docs/SUPPORT_CONTENT/sapclass/3363506673.html">IDoc direction and status ranges</a></li>
      <li><a href="https://help.sap.com/docs/SAP_NETWEAVER_700/109c9fd96c53101484f0ceb38844e91e/48c1642f425831ebe10000000a42189b.html">Queue status in SMQ1 and table ARFCRSTATE</a></li>
      <li><a href="https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/7b5bc94d359f4d74843a659b5d35bb36/b389c0c71e1444c0a075996cdf94df6a.html">Monitoring ABAP web service messages</a></li>
      <li><a href="https://help.sap.com/docs/ABAP_PLATFORM_NEW/68bf513362174d54b58cddec28794093/052ffe50645c741ae10000000a423f68.html">SAP Gateway troubleshooting tools</a></li>
      <li><a href="https://help.sap.com/docs/integration-suite/sap-integration-suite/monitor-message-processing">Monitor message processing</a></li>
    </ul>
  </div>

  {% include atlas/author-block.html %}
  {% include atlas/disclaimer.html %}
</article>
