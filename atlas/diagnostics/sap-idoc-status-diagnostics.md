---
layout: default
title: "SAP IDoc Status Codes: 03, 51, 53, 56 and 64"
breadcrumb_label: SAP IDoc Status Diagnostics
source_links:
  - title: SAP inbound IDoc status records
    url: https://help.sap.com/docs/SUPPORT_CONTENT/abapconn/3354079745.html
  - title: SAP IDocs that remain in status 64
    url: https://help.sap.com/docs/SUPPORT_CONTENT/techtsg/3362709543.html
description: A source-backed SAP IDoc guide for statuses 51, 53, 56, 64, 75, 02, and 03, with safe checks before reprocessing.
permalink: /atlas/diagnostics/sap-idoc-status-diagnostics/
last_modified_at: 2026-11-17
content_updated_at: 2026-12-10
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
    <p class="note-subtitle">A status-led workflow for locating an IDoc failure without confusing transport success with application success.</p>
    <div class="atlas-pill-row">{% include atlas/status-badge.html %}</div>
  </header>

  <div class="note-body">
    {% include article-visual.html %}
    <h2>Core idea</h2>
    <p>An IDoc status is a checkpoint in either the inbound or outbound flow. It does not, by itself, prove that the intended business document exists in the receiving application. Start with direction and full status history, use the current status to select the next monitor, and reprocess only after the underlying cause is understood.</p>

    <h2>What the common IDoc statuses mean</h2>
    <p>For example, outbound status 03 records a port handoff. Inbound status 53 records application posting. They describe different directions. Neither status alone establishes that two messages refer to the same business event. Use the <a href="#status-handover">handover exercise</a> to test the distinction.</p>
    <table>
      <thead>
        <tr><th>Status</th><th>Direction and meaning</th><th>First evidence to check</th></tr>
      </thead>
      <tbody>
        <tr><td>51</td><td>Inbound: application document was not posted.</td><td>Read the detailed status text and application log; correct the data, configuration, or business-rule failure before using BD87.</td></tr>
        <tr><td>53</td><td>Inbound: application document was posted.</td><td>Open the referenced business object and review status history if the expected result still appears missing.</td></tr>
        <tr><td>56</td><td>Inbound: IDoc was added with errors, often during partner or profile checks.</td><td>Read the exact status message, then check the partner profile and control-record values.</td></tr>
        <tr><td>64</td><td>Inbound: IDoc is ready to be passed to the application.</td><td>Check the WE20 processing mode and, for background processing, the RBDAPP01 job, variant, and authorization in SM37.</td></tr>
        <tr><td>75</td><td>Inbound: IDoc is in an inbound qRFC queue.</td><td>Inspect the related inbound queue in SMQ2 before treating it as an IDoc control-record problem.</td></tr>
        <tr><td>02</td><td>Outbound: error while passing data to the port.</td><td>Check the port, RFC destination, connection, and status message.</td></tr>
        <tr><td>03</td><td>Outbound: data was passed to the port successfully.</td><td>If the receiver has no message, use the TID and SM58 or the relevant downstream monitor; status 03 is not receiver-side posting confirmation.</td></tr>
      </tbody>
    </table>

    <h2>Common symptoms</h2>
    <ul>
      <li>IDoc stuck in status 64 and not processed.</li>
      <li>IDoc in status 51 with application error text that is not immediately clear.</li>
      <li>IDoc in status 56 after a partner or profile check fails.</li>
      <li>Inbound IDoc in status 53 while a user cannot find the expected business result; inspect the referenced object before concluding that posting failed.</li>
      <li>Outbound IDoc in status 03 but the partner reports it never arrived.</li>
    </ul>

    <h2>Likely causes</h2>
    <ul>
      <li><strong>Application or data failure:</strong> status 51 points to inbound application posting, so the detailed status message is more useful than the numeric code alone.</li>
      <li><strong>Partner or profile mismatch:</strong> status 56 can result when the inbound partner, message type, or process code cannot be resolved as configured.</li>
      <li><strong>Processing backlog:</strong> status 64 can remain when background collection is configured but RBDAPP01 is missing, delayed, incorrectly filtered, or unauthorized.</li>
      <li><strong>Queued inbound processing:</strong> status 75 means the IDoc is waiting in an inbound qRFC path; the blocking evidence is normally in SMQ2.</li>
      <li><strong>Outbound transport failure:</strong> status 02 points to the port or its underlying technical connection. Status 03 means the port handoff succeeded, not that the receiver posted the business object.</li>
    </ul>

    <h2>Where to check in SAP</h2>
    <ul>
      <li>WE02 / WE05 — IDoc list and detailed display with status history.</li>
      <li>BD87 — status monitoring and controlled reprocessing where applicable.</li>
      <li>SM58 — tRFC error log if the IDoc uses RFC.</li>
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

    <h2>Typical fixes or next actions</h2>
    <ul>
      <li>Reprocess the IDoc with BD87 after correcting the underlying master data or configuration issue.</li>
      <li>Correct the RBDAPP01 schedule, variant, or authorization when background processing is configured and status 64 accumulates.</li>
      <li>Correct the partner profile or port configuration if the IDoc fails at the profile layer.</li>
      <li>Resolve the first failed qRFC unit before retrying an IDoc that remains in status 75.</li>
      <li>If a resend is required, agree the replacement scope, correlation keys, original outcome and duplicate handling with the source and application owners first.</li>
    </ul>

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
    <p><strong>Related reading.</strong> <a href="/atlas/diagnostics/idoc-aif-integration-diagnostics/">idoc aif integration diagnostics</a></p>
    <p><strong>Practical implication.</strong> Treat the latest status as a processing checkpoint, then confirm the direction, full status history, and business outcome before retrying the IDoc.</p>
    </details>
  </aside>

  <section class="atlas-related">
    <h2>Practise with an incident</h2>
    <p>Use the <a href="/datasets/incident-lab/#idoc-status-51">synthetic Incident Lab cases</a> to practise identifying missing evidence, ownership and approval boundaries. Open the <a href="/agent-tools/incident-lab/#idoc-status-51-vendor-master">matching browser exercise</a> to compare your reasoning with the case notes. The exercise is a review candidate.</p>

    <h2>Related Atlas Pages</h2>
    <ul>
      <li><a href="/atlas/diagnostics/idoc-aif-integration-diagnostics/">Idoc Aif Integration Diagnostics</a></li>
      <li><a href="/atlas/diagnostics/sap-inbound-processing-diagnostics/">SAP Inbound Processing Diagnostics</a></li>
      <li><a href="/atlas/diagnostics/sap-outbound-processing-diagnostics/">SAP Outbound Processing Diagnostics</a></li>
    </ul>
    <p>If the same status 51 error keeps returning, group it by message type and affected process before automating any recovery. A read-only check can collect this evidence while the recovery owner decides whether to reprocess the IDoc. Use the <a href="/atlas/concepts/sap-ams-cost-reduction-framework/#first-year-cost">SAP support automation cost calculator</a> to compare time saved on triage with setup, maintenance and exception review.</p>
  </section>

  {% include atlas/author-block.html %}
  {% include atlas/disclaimer.html %}
</article>

{% include resource-measurement.html %}
