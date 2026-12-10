---
layout: default
title: 'SAP IDoc Explained: Structure, Message Types and Processing'
description: 'SAP IDoc explained: message types, basic types, segments, inbound and outbound processing,
  status history, and ALE/EDI use.'
permalink: /atlas/sap/idoc/
atlas_section: sap
domain: SAP operations
subdomain: Document integration
concept_type: integration
sap_area: IDoc
business_process: System integration
status: reviewed
verified: true
last_reviewed: '2026-12-10'
author: Dzmitryi Kharlanau
tags:
- idoc
- edi
- integration
related:
- /atlas/diagnostics/sap-idoc-status-diagnostics/
- /atlas/diagnostics/sap-idoc-diagnostics/
- /atlas/concepts/rest-vs-odata-vs-soap-vs-idoc-vs-events/
robots: index,follow
sitemap: true
last_modified_at: '2026-12-10'
level: 2
content_updated_at: '2026-12-10'
review_method: agent_source_review
search_intent: What is an SAP IDoc and how do its records and processing work?
expert_context:
  enabled: false
source_links:
- title: IDoc Structure
  url: https://help.sap.com/docs/ABAP_PLATFORM_NEW/8f3819b0c24149b5959ab31070b64058/4b38625bad7f74fee10000000a421937.html
- title: Structure of the Control Record
  url: https://help.sap.com/docs/ABAP_PLATFORM_NEW/8f3819b0c24149b5959ab31070b64058/4a45c513ce51044ee10000000a421937.html
- title: Outbound data flow in ALE
  url: https://help.sap.com/docs/SUPPORT_CONTENT/abapconn/3354079753.html
- title: Troubleshooting PEO-ERP integration
  url: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/9c4986bda35f4840ae438960ffbef64d/a3efc4219e234f38a98ce23064bdbdf9.html
---
<nav class="breadcrumbs" aria-label="Breadcrumb">
  <ol>
    <li><a href="/">Home</a></li>
    <li><a href="/atlas/">Knowledge Atlas</a></li>
    <li><a href="/atlas/sap/">SAP</a></li>
    <li aria-current="page">IDoc</li>
  </ol>
</nav>

<article class="section note-detail atlas-page">
  <header class="note-header">
    <p class="eyebrow">Atlas Integration</p>
    <h1>SAP IDoc explained: structure, message types and processing</h1>
    <p class="note-subtitle">A durable SAP message container for asynchronous application-to-application data exchange.</p>
    <div class="atlas-pill-row">{% include atlas/status-badge.html %}</div>
  </header>

  <div class="note-body">
    <p>An IDoc, or Intermediate Document, is a structured SAP message used to move business data between application processes. The format is deliberately separate from the way the application stores the same data internally. That makes an IDoc useful as an interface contract: the sender prepares a message in a known structure, the receiver processes that structure, and both sides can track what happened to the message.</p>
    <p>For an investigation, start with one message and the expected business result. Record the sender-side IDoc number, business reference and receiver; the receiver may use a different IDoc number.</p>

    <h2>Business meaning and technical structure are separate</h2>
    <p>Two terms are easy to mix up. The <strong>message type</strong> describes the business meaning of the exchange. The <strong>basic type</strong> describes the technical IDoc structure used to carry it. A basic type is built from segments, and each segment contains fields for part of the business data.</p>

    <p>An individual IDoc is an instance of that structure. Its control record carries technical and routing information, its data records carry segment data, and SAP stores status information about processing. Status history belongs to the system recording it; SAP documents that status information is not forwarded as part of the IDoc data itself. Separate status processing may be used.</p>

    <h2>Outbound and inbound processing form two halves of the exchange</h2>
    <p>In outbound processing, an SAP application prepares the data, creates an IDoc, and dispatches it according to the configured distribution and partner settings. In inbound processing, the receiving SAP system stores the IDoc and then invokes application processing to turn the message into the corresponding business result.</p>

    <p>This is normally an asynchronous model. The sending business process does not need to behave like a synchronous API call that waits for the remote application to complete all of its work. ALE uses this model for distribution between logical systems, while EDI scenarios use the IDoc interface as a boundary between SAP application data and messages exchanged with external partners or subsystems.</p>

    <h2>Configuration tells SAP where a message belongs</h2>
    <p>The structure alone is not enough. Partner profiles describe how a particular sender or receiver participates in the exchange. Ports describe the communication endpoint or medium. Distribution settings and, in ALE scenarios, message types and filters determine which data should be sent to which logical system.</p>

    <p>That is why an apparently simple question such as “Why was no IDoc created?” can belong to several layers. The application may not have triggered the interface, the distribution rule may not select the receiver, or the outbound configuration may be incomplete. Once the IDoc exists, a different set of questions starts: was it dispatched, received, and posted successfully?</p>

    <h2>Status history is part of the interface, not an afterthought</h2>
    <p>IDoc processing records technical and application progress as statuses. A status should therefore be read in context rather than memorized as a universal error code list. Some statuses describe outbound processing, others inbound processing, and the useful next step depends on where the message currently is in the flow.</p>

    <p>For support work, connect evidence from each system rather than assuming the sender sees every downstream step. In SAP's documented example, outbound status 03 means the data was passed to the port; an IDoc may still be absent from the receiving system. Receiver evidence is needed to establish whether application processing occurred. Reprocessing should follow that diagnosis; repeatedly restarting a failed IDoc without understanding the failed layer can reproduce the same error.</p>

    <h2>IDoc still has a clear place beside APIs and events</h2>
    <p>IDoc is not a lower layer underneath OData, SOAP, or business events, and those technologies do not automatically replace it. They are different interface styles. IDocs remain relevant where an established SAP business interface, asynchronous distribution, EDI exchange, or durable message-level processing fits the process. A new integration should choose its interface deliberately rather than treating age alone as an architectural decision.</p>

    <h2>Source references</h2>
    <ul>
      <li>SAP Help Portal — <a href="https://help.sap.com/docs/ABAP_PLATFORM_NEW/8f3819b0c24149b5959ab31070b64058/4b38625bad7f74fee10000000a421937.html">IDoc Structure</a>.</li>
      <li>SAP Help Portal — <a href="https://help.sap.com/docs/ABAP_PLATFORM_NEW/8f3819b0c24149b5959ab31070b64058/4a45c513ce51044ee10000000a421937.html">Structure of the Control Record</a>.</li>
      <li>SAP Support — <a href="https://help.sap.com/docs/SUPPORT_CONTENT/abapconn/3354079753.html">Outbound data flow in ALE</a>.</li>
      <li>SAP Help Portal — <a href="https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/9c4986bda35f4840ae438960ffbef64d/a3efc4219e234f38a98ce23064bdbdf9.html">Troubleshooting PEO-ERP integration</a>.</li>
    </ul>

    <h2>Scope and verification limitations</h2>
    <p>An AI agent reviewed this page against the linked sources on 10 December 2026; no live SAP system was tested. Exact message types, basic types, ports, triggering mechanisms, middleware paths, and reprocessing procedures depend on the business interface and SAP release. This page explains the durable IDoc model rather than a configuration recipe for one scenario.</p>
  </div>

  <aside class="atlas-meta-panel atlas-record">
    <details class="atlas-record-info"><summary>Article details</summary>
    <dl>
      <div><dt>Process</dt><dd>System integration</dd></div>
      <div><dt>SAP area</dt><dd>IDoc</dd></div>
    </dl>
    </details>
  </aside>

  <section class="atlas-related">
    <h2>Related pages</h2>
    <ul>
      <li><a href="/atlas/diagnostics/sap-idoc-status-diagnostics/">IDoc status diagnostics</a> — interpret statuses and choose a next check.</li>
      <li><a href="/atlas/diagnostics/sap-idoc-diagnostics/">IDoc diagnostics</a> — trace a specific message through processing.</li>
      <li><a href="/atlas/concepts/rest-vs-odata-vs-soap-vs-idoc-vs-events/">REST, OData, SOAP, IDocs and events</a> — compare interface roles.</li>
    </ul>
  </section>

  {% include atlas/author-block.html %}
  {% include atlas/disclaimer.html %}
</article>
