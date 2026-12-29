---
layout: default
search_intent: "What does each inbound or outbound IDoc status mean and what should I check next?"
title: "SAP IDoc status codes 02, 03, 30, 51, 53, 56, 64, 68 and 75"
breadcrumb_label: SAP IDoc Status Diagnostics
source_links:
  - title: IDoc records and status codes
    url: https://help.sap.com/docs/SUPPORT_CONTENT/abap/3353524012.html
  - title: Scheduling collected IDocs
    url: https://help.sap.com/docs/ABAP_PLATFORM_NEW/8f3819b0c24149b5959ab31070b64058/4ab8e65abe183199e10000000a421937.html
  - title: SAP inbound IDoc status records
    url: https://help.sap.com/docs/SUPPORT_CONTENT/abapconn/3354079745.html
  - title: SAP IDocs that remain in status 64
    url: https://help.sap.com/docs/SUPPORT_CONTENT/techtsg/3362709543.html
description: "Check inbound and outbound IDoc status in WE02 or WE05. See when to look at dispatch, background processing, the receiver or BD87."
permalink: /atlas/diagnostics/sap-idoc-status-diagnostics/
last_modified_at: 2026-12-29
content_updated_at: 2026-12-29
schema_updated_at: 2026-11-21
primary_entity: sap-idoc-status
entity_mentions:
  - sap-idoc
  - sap-rfc-monitoring
semantic_links:
  - type: parent_context
    title: SAP Integration Operations and Recovery
    url: /labs/enterprise-context/integration-operations/
  - type: diagnose_with
    title: Trace an IDoc from trigger to application posting
    url: /atlas/diagnostics/sap-idoc-diagnostics/
  - type: diagnose_with
    title: Diagnose SAP qRFC and tRFC queues
    url: /atlas/diagnostics/sap-qrfc-trfc-diagnostics/
atlas_section: diagnostics
domain: SAP AMS
subdomain: Integration and interfaces
concept_type: diagnostic guide
sap_area: IDoc / ALE / EDI
business_process: Integration
status: reviewed
verified: true
last_reviewed: '2026-06-13'
author: Dzmitryi Kharlanau
article_visual: idoc-status-evidence
og_image: /assets/img/articles/idoc-status-evidence.webp
og_image_width: 1536
og_image_height: 1024
og_image_alt: "Outbound status 03 means data passed to the port; inbound status 53 means the application document was posted. These are separate directions, not a guaranteed sequence."
tags:
- integration
- sap-ale
- diagnostics
- idoc
related:
- /atlas/diagnostics/idoc-aif-integration-diagnostics/
- /atlas/diagnostics/sap-inbound-processing-diagnostics/
- /atlas/diagnostics/sap-outbound-processing-diagnostics/
- /atlas/diagnostics/sap-idoc-diagnostics/
- /atlas/diagnostics/sap-qrfc-trfc-diagnostics/
robots: index,follow,max-image-preview:large
sitemap: true
level: 2
study_example:
  comparison: true
  anchor: idoc-direction
  name: How can IDoc status 03 coexist with status 51?
  description: Outbound IDoc status 03 records a handoff to the port. The matching inbound IDoc can still show status 51 because
    application posting failed. Trace the same business reference across both systems before interpreting the status numbers.
    The two systems can assign different IDoc numbers.
  citation: https://help.sap.com/docs/SUPPORT_CONTENT/abap/3353524012.html
  reference: IDoc records and status codes
  prompt: Which status record are you reading?
  mode: trace
  stages: Port|Inbound|Posting
  cases:
  - label: Sender 03
    at: 0
    finding: The sender handed the data to the port.
    summary: How do I find the receiving record?
    detail: Use the partner, message type, time window and document reference. Record the inbound IDoc number separately so
      another person can repeat the match.
  - label: Receiver 51
    at: 1
    finding: The inbound record shows an application error.
    summary: Why avoid sending a fresh copy?
    detail: Read the application message and check for any existing document first. Another outbound transmission leaves the
      original posting problem unresolved.
  - label: Receiver 53
    at: 2
    finding: The receiving application reports a posted document.
    summary: What would I verify before closing?
    detail: Open the linked document and compare its business key and items with the request. Any later delivery or billing
      step needs its own evidence.
  related_example: /blog/why-green-interfaces-still-produce-broken-business-processes/#green-order-gap
  related_label: Trace a posted order into warehouse processing
---
<nav class="breadcrumbs" aria-label="Breadcrumb">
  <ol>
    <li><a href="/">Home</a></li>
    <li><a href="/atlas/">Knowledge Atlas</a></li>
    <li><a href="/atlas/diagnostics/">Diagnostics</a></li>
    <li aria-current="page">SAP IDoc Status Diagnostics</li>
  </ol>
</nav>

<article class="section note-detail atlas-page">
  <header class="note-header">
    <p class="eyebrow">Atlas Diagnostic</p>
    <h1>SAP IDoc status codes</h1>
    <p class="note-subtitle">Check the direction first. A sender can show status 03 while its receiver still has an application error.</p>
    <div class="atlas-pill-row">{% include atlas/status-badge.html %}</div>
  </header>

  <div class="note-body">
    <p>For cross-team coordination after an IDoc failure, see <a href="/scenarios/idoc-api-integration-failures-ownership/">who owns an SAP integration incident</a>.</p>
    {% include article-visual.html %}
    <h2>How to check an IDoc status in SAP</h2>
    <p>In <code>WE02</code> or <code>WE05</code>, enter the IDoc number or narrow the selection by partner, message type and time. Open the control record and check the direction. <strong>1 is outbound and 2 is inbound.</strong> Expand the status records and read the full message for the first error as well as the latest status.</p>
    <p>For a sender and receiver pair, match the business reference, partners and timestamps. The systems can assign different IDoc numbers. Try the <a href="#status-handover">handover exercise</a> if the two teams report different results.</p>

    <h2>Inbound and outbound IDoc status codes</h2>
    <table>
      <thead>
        <tr><th>Status</th><th>Direction and meaning</th><th>First evidence to check</th></tr>
      </thead>
      <tbody>
        <tr><td>51</td><td>Inbound: application document was not posted.</td><td>Read the detailed status text and application log; correct the data, configuration, or business-rule failure before using BD87.</td></tr>
        <tr><td>53</td><td>Inbound: application document was posted.</td><td>Open the referenced business object and review status history if the expected result still appears missing.</td></tr>
        <tr><td>56</td><td>Inbound: IDoc was added with errors, often during partner or profile checks.</td><td>Read the exact status message, then check the partner profile and control-record values.</td></tr>
        <tr><td>64</td><td>Inbound: IDoc is ready to be passed to the application.</td><td>Check the WE20 processing mode and, for background processing, the RBDAPP01 job, variant, and authorization in SM37.</td></tr>
        <tr><td>68</td><td>Inbound processing ended with an error and no further processing is planned.</td><td>Read the earlier error and find out why processing stopped. Check for a replacement document before considering recovery.</td></tr>
        <tr><td>75</td><td>Inbound: IDoc is in an inbound qRFC queue.</td><td>Inspect the related inbound queue in SMQ2 before treating it as an IDoc control-record problem.</td></tr>
        <tr><td>30</td><td>Outbound IDoc ready for dispatch.</td><td>For collected IDocs, <a href="/atlas/diagnostics/sap-outbound-processing-diagnostics/">check the WE20 output mode and RSEOUT00 selection</a> against the dispatch window.</td></tr>
        <tr><td>02</td><td>Outbound: error while passing data to the port.</td><td>Check the port, RFC destination, connection, and status message.</td></tr>
        <tr><td>03</td><td>Outbound: data was passed to the port successfully.</td><td>If the receiver has no message, use the TID and SM58 or the relevant downstream monitor; status 03 is not receiver-side posting confirmation.</td></tr>
      </tbody>
    </table>

{% include study-comparison.html %}

    <h2>Why 30 and 64 can both look stuck</h2>
    <p>Both can be ordinary waiting states. For 30 the sender still needs to dispatch the IDoc. For 64 the receiver already has it and application processing is pending. If background processing is configured, compare the relevant <a href="/atlas/diagnostics/sap-background-job-diagnostics/">SM37 run, step and selection</a> with the IDoc creation time. A completed job that selected another partner tells you little about this record.</p>

    <h2>Can I reprocess a status 51 IDoc in BD87?</h2>
    <p>First read the application error and check for an existing business document. For example, if the message reports a missing customer sales area, confirm which sales area the order requires and whether that extension now exists. For an eligible IDoc, the responsible operator can then use BD87 under the local recovery procedure. Verify the new status and the document reference before processing more records.</p>
    <p>If WE02 shows the failed IDoc and the AIF search is empty, <a href="/atlas/diagnostics/idoc-aif-integration-diagnostics/">check the AIF assignment and processing role</a>. A second copy from the sender can make the original error harder to trace.</p>

    <h3>What if a replacement IDoc already reached status 53?</h3>
    <p>I would pause before selecting the original in BD87. A customer can have two approved address changes on the same morning. Establish which change the replacement carried, check the receiver’s change history and ask which address should be valid now. The original failure may still be visible after the work is complete.</p>
    <p>Try the <a href="/labs/solution-architecture-bytes/idoc-reprocessing/">three-message reprocessing case</a>. Then give the same evidence to a <a href="/labs/ai-ready/video-lessons/ai-oncall-sap-ams/">read-only support assistant</a>. Can it explain why an open error and a correct address can coexist?</p>

    <h2>Where to check in SAP</h2>
    <ul>
      <li>WE02 / WE05 — IDoc list and detailed display with status history.</li>
      <li>BD87 — status monitoring and controlled reprocessing where applicable.</li>
      <li>SM58 — check the sending system when the route uses tRFC.</li>
      <li>SMQ1 / SMQ2 — qRFC queues if queued RFC is involved.</li>
      <li>SLG1 — application log for detailed error messages.</li>
    </ul>

    <h2>Key tables / transactions / objects</h2>
    <ul>
      <li><strong>EDIDC</strong> — IDoc control record.</li>
      <li><strong>EDIDS</strong> — IDoc status records.</li>
      <li><strong>EDID4 / EDID3</strong> — IDoc data records (version-dependent).</li>
    </ul>

    <h2>Diagnostic workflow</h2>
    <ol>
      <li>Identify the IDoc number and the current status from WE02 or WE05.</li>
      <li>Read the status text and any error messages in the status history.</li>
      <li>Confirm whether the IDoc is inbound or outbound; the same diagnostic language cannot be applied safely across both directions.</li>
      <li>Map the current status to one layer: inbound partner/profile, inbound application, background or qRFC backlog, or outbound port and transport.</li>
      <li>For status 51, use the detailed status message and the relevant application log to identify the data, configuration, or business-rule failure.</li>
      <li>For status 64, compare the WE20 processing mode with the RBDAPP01 schedule, selection variant, job log, and authorization.</li>
      <li>For status 75, inspect the inbound qRFC queue in SMQ2 and identify the first blocking entry. Continue with the <a href="/atlas/diagnostics/sap-qrfc-trfc-diagnostics/">qRFC and tRFC diagnostic</a> when the queue needs further investigation.</li>
      <li>For status 02, check the port and underlying destination. For status 03 with a missing receiver message, trace the TID through SM58 or the applicable middleware and receiver monitor. The <a href="/atlas/diagnostics/sap-idoc-diagnostics/">end-to-end IDoc diagnostic</a> helps locate the first unconfirmed handoff.</li>
      <li>Confirm the business result before closing the incident: document number, application log, receiver acknowledgement, or another system-specific proof.</li>
    </ol>

    <h2>What to capture first</h2>
    <p>Before routing the issue, capture the IDoc number, direction, message type, sender and receiver partner, timestamps, current status, full status history, and exact error text. Record whether the failure is isolated or part of a backlog. For status 03, include the transaction ID when available; for status 53, include the referenced application document.</p>

    <h2>Reusable evidence checklist</h2>
    <p><a href="/assets/downloads/sap-idoc-evidence-checklist.txt" download>Download the IDoc evidence checklist</a> to record the business symptom, message correlation, recovery boundary, and verification of the outcome. It includes a clearly labelled synthetic example; adapt the checks to your landscape and keep customer details out of public copies.</p>

    <h2>Safe reprocessing boundary</h2>
    <p>Do not use BD87, restart an RFC entry, or request a resend merely to see whether the error clears. First establish whether the original message already produced a business object, whether sequencing matters, and which team owns the failing layer. This avoids duplicate documents and hides fewer intermittent failures.</p>

    <h2 id="status-handover">Practise a status handover</h2>
    <p><strong>Synthetic interview case:</strong> one team reports an outbound IDoc in status 03. Another reports an inbound IDoc in status 53. A user says the order is missing. You have not established that the two IDocs refer to the same business message.</p>
    <p>Explain what you can conclude now, the evidence needed to correlate the records, and the next check if they do belong to the same message.</p>
    <details class="study-review">
      <summary>Review the evidence boundary</summary>
      <p>The status meanings describe different directions. They do not establish a source-to-target match. Compare sender, receiver, message type, business reference and timing, plus landscape-specific correlation evidence. Do not assume equal IDoc numbers across systems.</p>
      <p>If the records correspond, follow the inbound object reference and inspect the expected business state. A user selection, follow-on process or object mismatch can explain the reported absence without establishing a failed posting. The exact cause remains a question for the evidence.</p>
      <p><strong>Change the condition:</strong> the inbound message actually has status 51. The next check moves to its detailed application error and relevant data. It still does not justify an immediate resend from the source.</p>
    </details>

    <h2>Official references</h2>
    <ul>
      <li><a href="https://help.sap.com/docs/SUPPORT_CONTENT/sapclass/3363506673.html">IDoc direction and status ranges</a></li>
      <li><a href="https://help.sap.com/docs/SUPPORT_CONTENT/abap/3353524012.html">IDoc records and status codes</a></li>
      <li><a href="https://help.sap.com/docs/ABAP_PLATFORM_NEW/8f3819b0c24149b5959ab31070b64058/4ab8e65abe183199e10000000a421937.html">Scheduling IDoc transfer to the communication layer</a></li>
      <li><a href="https://help.sap.com/docs/SUPPORT_CONTENT/abap/3353526603.html">IDoc reprocessing in BD87</a></li>
      <li><a href="https://help.sap.com/docs/SUPPORT_CONTENT/abapconn/3354079745.html">SAP: inbound data flow in ALE and inbound IDoc status records</a></li>
      <li><a href="https://support.sap.com/en/alm/solution-manager/expert-portal/monitoring-of-integration-scenarios/idoc-channel.html">SAP: IDoc Channel monitoring guidance</a></li>
      <li><a href="https://help.sap.com/docs/SUPPORT_CONTENT/techtsg/3362710617.html">SAP: ALE troubleshooting guide</a></li>
      <li><a href="https://help.sap.com/docs/SUPPORT_CONTENT/techtsg/3362709543.html">SAP: IDocs that remain in status 64</a></li>
    </ul>

    <h2>Boundaries and non-goals</h2>
    <p>This page is a diagnostic frame, not an IDoc configuration guide. It does not cover partner profile setup, port configuration, or AIF mapping. It does not replace SAP's IDoc documentation.</p>

    <p class="disclaimer">This is not official SAP documentation and not a replacement for system-specific analysis.</p>
  </div>

  <aside class="atlas-meta-panel atlas-record">
    <details class="atlas-record-info"><summary>Sources and article details</summary>
    <dl>
      <div><dt>Process</dt><dd>Integration</dd></div>
      <div><dt>SAP area</dt><dd>IDoc / ALE / EDI</dd></div>
    </dl>
    <p><strong>Sources.</strong> <a href="https://help.sap.com/docs/SUPPORT_CONTENT/abapconn/3354079745.html">SAP inbound IDoc status records</a>, <a href="https://support.sap.com/en/alm/solution-manager/expert-portal/monitoring-of-integration-scenarios/idoc-channel.html">SAP IDoc Channel monitoring guidance</a>, and the <a href="https://help.sap.com/docs/SUPPORT_CONTENT/techtsg/3362710617.html">SAP ALE troubleshooting guide</a>.</p>
    <p><strong>Date checked.</strong> 2026-08-11</p>
    <p><strong>Confidence.</strong> high for standard status meanings; medium for landscape-specific routing and custom status handling.</p>
    <p><strong>Related reading.</strong> <a href="/atlas/diagnostics/idoc-aif-integration-diagnostics/">IDoc monitoring in AIF</a></p>
    <p><strong>Practical implication.</strong> Treat the latest status as a processing checkpoint, then confirm the direction, full status history, and business outcome before retrying the IDoc.</p>
    </details>
  </aside>

  <section class="atlas-related">
    <h2>Practise with an incident</h2>
    <p>In the <a href="/datasets/incident-lab/#idoc-status-51">synthetic case</a>, a vendor change is missing after status 51. Decide which application details you need before using BD87. Compare your answer with the <a href="/agent-tools/incident-lab/#idoc-status-51-vendor-master">draft browser exercise</a>.</p>

    <h2>Related Atlas Pages</h2>
    <ul>
      <li><a href="/atlas/diagnostics/idoc-aif-integration-diagnostics/">Why WE02 and AIF can show different results</a></li>
      <li><a href="/atlas/diagnostics/sap-inbound-processing-diagnostics/">SAP Inbound Processing Diagnostics</a></li>
      <li><a href="/atlas/diagnostics/sap-outbound-processing-diagnostics/">SAP Outbound Processing Diagnostics</a></li>
    </ul>
    <p>If the same status 51 error keeps returning, group it by message type and affected process before automating any recovery. A read-only check can collect this evidence while the recovery owner decides whether to reprocess the IDoc. Use the <a href="/atlas/concepts/sap-ams-cost-reduction-framework/#first-year-cost">SAP support automation cost calculator</a> to compare time saved on triage with setup, maintenance and exception review.</p>
  </section>

  <p>For message types, basic types and the role of status records, see <a href="/atlas/sap/idoc/">SAP IDoc structure and processing</a>.</p>

  {% include atlas/author-block.html %}
  {% include atlas/disclaimer.html %}
</article>

{% include resource-measurement.html %}
