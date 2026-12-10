---
layout: default
content_updated_at: 2026-12-10
title: SAP Interface Monitoring Diagnostics
description: "A source-backed SAP interface monitoring guide for IDoc and RFC errors, backlog thresholds, blind spots, alert quality, and safe triage."
permalink: /atlas/diagnostics/sap-interface-monitoring-diagnostics/
last_modified_at: 2026-12-03
atlas_section: diagnostics
domain: SAP AMS
subdomain: Integration and interfaces
concept_type: diagnostic guide
sap_area: IDoc / ALE / monitoring
business_process: Integration
status: reviewed
verified: true
last_reviewed: '2026-06-13'
author: Dzmitryi Kharlanau
article_visual: interface-monitoring-coverage
og_image: /assets/img/articles/interface-monitoring-coverage.webp
og_image_width: 1536
og_image_height: 1024
og_image_alt: "A green interface monitor covers explicit status while age, collection freshness, monitoring scope, and the business outcome remain separate evidence questions."
tags:
- integration
- sap-ale
- diagnostics
- monitoring
related:
- /atlas/diagnostics/idoc-aif-integration-diagnostics/
- /atlas/diagnostics/sap-idoc-status-diagnostics/
- /atlas/diagnostics/sap-qrfc-trfc-diagnostics/
robots: index,follow,max-image-preview:large
sitemap: true
level: 2
expert_context:
  enabled: true
  domain: sap-integration
  topics:
    - interface monitoring
    - IDoc and RFC diagnostics
    - incident resolution
  service_url: /labs/enterprise-context/integrations/
  evidence_urls:
    - /atlas/diagnostics/sap-idoc-diagnostics/
    - /atlas/diagnostics/sap-idoc-status-diagnostics/
    - /atlas/diagnostics/sap-qrfc-trfc-diagnostics/
---
<nav class="breadcrumbs" aria-label="Breadcrumb">
  <ol>
    <li><a href="/">Home</a></li>
    <li><a href="/atlas/">Knowledge Atlas</a></li>
    <li><a href="/atlas/diagnostics/">Diagnostics</a></li>
    <li aria-current="page">SAP Interface Monitoring Diagnostics</li>
  </ol>
</nav>

<article class="section note-detail atlas-page">
  <header class="note-header">
    <p class="eyebrow">Atlas Diagnostic</p>
    <h1>SAP interface monitoring diagnostics</h1>
    <p class="note-subtitle">A coverage-first workflow for missed failures, growing backlogs, false alerts, and unmonitored business paths.</p>
    <div class="atlas-pill-row">{% include atlas/status-badge.html %}</div>
  </header>

  <div class="note-body">
    <h2>Which failure could this monitor miss?</h2>
    <p>For a single missing transaction, <a href="/atlas/diagnostics/sap-integration-diagnostics-hub/">choose a monitor from the message or document you have</a>. For a recurring gap, compare the event that should have raised an alert with the events the monitor actually collects.</p>
    <p>Interface monitoring must detect more than explicit error states. Messages can remain in technically valid intermediate statuses, queues can grow without a hard failure, and one healthy component can hide a broken end-to-end business path. The diagnostic task is to compare the failed flow with the monitor's actual scope, status selection, age and volume thresholds, collection health, business context, and alert ownership.</p>
    <p>For Cloud Integration log levels, message identifiers and Cloud ALM correlation, see the <a href="/atlas/sap/integration-monitoring/">Cloud Integration monitoring guide</a>.</p>
    <p>Suppose a message was processed twice and only one sales order should exist. Use the external order reference and target document count alongside the two technical message IDs.</p>

    {% include article-visual.html %}

    {% include atlas/expert-context.html %}

    <h2>Four questions behind a green monitor</h2>
    <table>
      <thead>
        <tr><th>Question</th><th>Evidence</th><th>What green does not prove</th></tr>
      </thead>
      <tbody>
        <tr><td>Status</td><td>Which explicit success, warning, or error states are selected?</td><td>That valid intermediate states are progressing on time.</td></tr>
        <tr><td>Age</td><td>How old is the oldest waiting message, queue entry, or unconfirmed hand-off?</td><td>That a low count is harmless or that throughput is normal.</td></tr>
        <tr><td>Coverage and freshness</td><td>Which systems, interfaces, partners, filters, and time windows are included, and when did collection last succeed?</td><td>That the dashboard contains the failed path or current data.</td></tr>
        <tr><td>Outcome</td><td>Which receiver-side record or business object confirms the expected result?</td><td>That a technically completed component produced the intended business state.</td></tr>
      </tbody>
    </table>
    <p>Treat these as independent controls. A monitor can answer the status question correctly while missing an aged backlog, using stale collection data, excluding one route, or stopping before the application outcome.</p>

    <h2>Error monitoring versus backlog monitoring</h2>
    <table>
      <thead>
        <tr><th>Control</th><th>What it should detect</th><th>Evidence to retain</th></tr>
      </thead>
      <tbody>
        <tr><td>Error-state monitoring</td><td>Application and technical failures such as failed IDoc, RFC, queue, or middleware processing.</td><td>Status, exact error, interface path, business key, and first-failure time.</td></tr>
        <tr><td>Backlog monitoring</td><td>Messages that remain in an intermediate or ready state beyond a meaningful age, even when no error status exists.</td><td>Oldest message age, queue depth, throughput baseline, and trend.</td></tr>
        <tr><td>End-to-end correlation</td><td>A sender-side success with no corresponding receiver-side processing or business result.</td><td>Message or correlation ID, sender and receiver timestamps, and application outcome.</td></tr>
        <tr><td>Monitor health</td><td>Stopped collectors, failed jobs, stale dashboards, and delayed data collection.</td><td>Last successful collection, job log, collection delay, and configuration change.</td></tr>
        <tr><td>Alert ownership</td><td>Whether a detected condition reaches a team that can act within the required business time.</td><td>Owner, severity rule, runbook, acknowledgement, and escalation time.</td></tr>
      </tbody>
    </table>

    <h2>Common symptoms</h2>
    <ul>
      <li>Business users report missing data before the monitoring team is aware.</li>
      <li>Monitoring dashboard shows green status but IDocs are stuck in error.</li>
      <li>Alert fatigue from false positives causes real failures to be ignored.</li>
      <li>New interface went live but was not added to monitoring scope.</li>
      <li>Monitoring job fails or runs too slowly to catch issues in time.</li>
    </ul>

    <h2>Likely causes</h2>
    <ul>
      <li><strong>Monitoring scope gap:</strong> the monitoring job or tool only checks specific message types, partners, or status codes, missing others.</li>
      <li><strong>Threshold mismatch:</strong> a count-only rule misses one critical message, while a status-only rule misses aged intermediate messages and slow-growing backlogs.</li>
      <li><strong>Job failure or delay:</strong> the monitoring background job failed, was not scheduled, or runs infrequently.</li>
      <li><strong>Wrong monitoring object:</strong> the tool watches one component or queue depth but not the corresponding application status and receiver-side result.</li>
      <li><strong>New interface not onboarded:</strong> the interface was deployed without updating the monitoring configuration.</li>
    </ul>

    <h2>Where to check in SAP</h2>
    <ul>
      <li>SM37 — background job log for monitoring jobs.</li>
      <li>WE02 / WE05 — IDoc status overview to compare with monitoring results.</li>
      <li>SMQ1 / SMQ2 — qRFC queue status if queue monitoring is used.</li>
      <li>SM58 — tRFC error log.</li>
      <li>SLG1 — a relevant application or collector log where the monitored process writes one.</li>
    </ul>

    <h2>Key tables / transactions / objects</h2>
    <ul>
      <li><strong>EDIDC / EDIDS</strong> — IDoc control and status.</li>
      <li><strong>TRFCQOUT / TRFCQIN</strong> — qRFC outbound and inbound queue tables.</li>
      <li><strong>TBTCO</strong> — background job status.</li>
    </ul>

    <h2>Diagnostic workflow</h2>
    <ol>
      <li>Describe the failed business flow from sender through transport and middleware to receiver application. Capture message type, partner or endpoint, business key, and expected timing.</li>
      <li>Find the actual message or queue evidence in WE02/WE05, SM58, SMQ1/SMQ2, the middleware monitor, and the receiver application as applicable.</li>
      <li>Compare that evidence with the monitor's configured systems, interfaces, partners, status selection, time frame, and collection filters.</li>
      <li>Test both explicit error rules and backlog rules based on age, count, throughput, and business criticality.</li>
      <li>Verify monitor health: last collection time, SM37 or collector log, stale-data indicators, and recent configuration changes.</li>
      <li>Confirm that new or changed interfaces are included in scope and that end-to-end correlation reaches the receiver-side outcome.</li>
      <li>Review alert routing, severity, owner, runbook, acknowledgement, and escalation time with the team that operates the flow.</li>
    </ol>

    <h2>Typical fixes or next actions</h2>
    <ul>
      <li>Expand scope according to a maintained critical-interface inventory, including sender, receiver, channel, message type, and owner.</li>
      <li>Add age-based backlog detection alongside explicit error-state monitoring; tune thresholds by business impact and expected volume.</li>
      <li>Fix or reschedule the monitoring background job.</li>
      <li>Add new interfaces to monitoring as part of the deployment checklist.</li>
      <li>Correlate transport success with receiver processing and the intended business outcome where the platform supports it.</li>
      <li>Reduce false positives by improving filters, context, and ownership rather than suppressing broad categories of failures.</li>
    </ul>

    <h2>What to capture first</h2>
    <p>Capture the end-to-end interface path, message or correlation ID, message type, partner or endpoint, business key, first-failure time, oldest backlog age, queue depth, expected versus actual alert, last successful monitor collection, and recent deployment or configuration changes. A green dashboard alongside failed messages is evidence to test scope, collection freshness, thresholds, and end-to-end coverage—not proof of one cause.</p>

    <h2>Interview exercise: the green dashboard</h2>
    <p><strong>Synthetic case.</strong> A business order is missing. The interface dashboard is green, but its last successful collection was 47 minutes ago. The rule checks explicit error states only. A receiver-side message has remained in a valid intermediate status for 55 minutes; the expected processing time is 15 minutes.</p>
    <ol>
      <li>State precisely what the green dashboard proves.</li>
      <li>Name the two monitoring controls that already failed in this case.</li>
      <li>Choose the next technical check and the business-outcome check.</li>
      <li>Define the evidence required before any retry.</li>
    </ol>
    <details class="study-review">
      <summary>Review the reasoning</summary>
      <p>The dashboard proves only that its last collected data contained no selected explicit error state. It does not prove current collection health or timely progress. The first control gap is freshness: 47-minute-old data cannot support a current green conclusion. The second is age-based backlog detection: a message waiting 55 minutes has breached the stated 15-minute expectation even though its status is technically valid.</p>
      <p>Correlate the business key or message identifier to the receiver-side record, inspect its status history and the responsible job, queue, or application log, then verify whether the expected business object exists in the required state. Before retrying, establish the cause, current application outcome, affected scope, ordering dependency, and duplicate risk.</p>
    </details>

    <h2>Official references</h2>
    <ul>
      <li><a href="https://support.sap.com/en/alm/solution-manager/expert-portal/monitoring-of-integration-scenarios/idoc-channel.html">SAP: IDoc Channel monitoring guidance</a></li>
      <li><a href="https://help.sap.com/docs/sap-btp-guidance-framework/integration-architecture-guide/end-to-end-integration-monitoring">SAP: end-to-end integration monitoring</a></li>
      <li><a href="https://help.sap.com/docs/cloud-alm/applicationhelp/monitoring-messages">SAP Cloud ALM: monitoring messages</a></li>
      <li><a href="https://help.sap.com/docs/cloud-alm/applicationhelp/configuring-integration-monitoring">SAP Cloud ALM: configuring integration monitoring</a></li>
    </ul>

    <h2>Boundaries and non-goals</h2>
    <p>This page is a diagnostic frame, not a product-specific configuration guide. Exact data collectors, status mappings, correlation capabilities, and alert routes vary across SAP Solution Manager, SAP Focused Run, SAP Cloud ALM, middleware products, releases, and third-party tools. Confirm the available monitor and release-specific behavior in the relevant product documentation.</p>

    <p class="disclaimer">This is not official SAP documentation and not a replacement for system-specific analysis.</p>
  </div>

  <aside class="atlas-meta-panel atlas-record">
    <details class="atlas-record-info"><summary>Sources and article details</summary>
    <dl>
      <div><dt>Process</dt><dd>Integration</dd></div>
      <div><dt>SAP area</dt><dd>IDoc / ALE / monitoring</dd></div>
    </dl>
    <p><strong>Sources.</strong> <a href="https://support.sap.com/en/alm/solution-manager/expert-portal/monitoring-of-integration-scenarios/idoc-channel.html">SAP IDoc Channel monitoring guidance</a>, <a href="https://help.sap.com/docs/sap-btp-guidance-framework/integration-architecture-guide/end-to-end-integration-monitoring">SAP end-to-end integration monitoring guidance</a>, and <a href="https://help.sap.com/docs/cloud-alm/applicationhelp/monitoring-messages">SAP Cloud ALM message monitoring</a>.</p>
    <p><strong>Date checked.</strong> 2026-09-12</p>
    <p><strong>Confidence.</strong> high for monitoring-design principles; medium for tool-specific coverage, which depends on product, release, and landscape configuration.</p>
    <p><strong>Related reading.</strong> <a href="/atlas/diagnostics/sap-idoc-status-diagnostics/">sap idoc status diagnostics</a></p>
    <p><strong>Practical implication.</strong> Monitor both explicit failures and aged intermediate states, then correlate each alert to a business flow and a recovery owner.</p>
    </details>
  </aside>

  <section class="atlas-related">
    <h2>Related Atlas Pages</h2>
    <ul>
      <li><a href="/atlas/diagnostics/idoc-aif-integration-diagnostics/">IDoc processing and AIF visibility</a></li>
      <li><a href="/atlas/diagnostics/sap-idoc-status-diagnostics/">SAP Idoc Status Diagnostics</a></li>
      <li><a href="/atlas/diagnostics/sap-qrfc-trfc-diagnostics/">SAP Qrfc Trfc Diagnostics</a></li>
    </ul>
  </section>

  {% include atlas/expert-cta.html %}
  {% include atlas/author-block.html %}
  {% include atlas/disclaimer.html %}
</article>
