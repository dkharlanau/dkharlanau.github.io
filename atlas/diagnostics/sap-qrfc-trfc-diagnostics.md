---
layout: default
title: "SAP qRFC and tRFC Troubleshooting: SMQ1, SMQ2 and SM58"
breadcrumb_label: SAP qRFC and tRFC Diagnostics
source_links:
  - title: SAP SMQ1 and SMQ2
    url: https://help.sap.com/saphelp_snc70/helpdata/EN/76/e12041c877f623e10000000a155106/content.htm?no_cache=true
  - title: SAP ALE troubleshooting
    url: https://help.sap.com/docs/SUPPORT_CONTENT/techtsg/3362710617.html
description: "Choose SMQ1, SMQ2 or SM58 for an SAP RFC delay. Check the first blocked unit, WAITUPDA, SYSFAIL and CPICERR before replaying work."
permalink: /atlas/diagnostics/sap-qrfc-trfc-diagnostics/
last_modified_at: 2026-12-12
content_updated_at: 2026-12-12
schema_updated_at: 2026-11-21
primary_entity: sap-rfc-monitoring
entity_mentions:
  - sap-integration
  - sap-idoc
semantic_links:
  - type: parent_context
    title: SAP Integration Operations and Recovery
    url: /labs/enterprise-context/integration-operations/
  - type: diagnose_with
    title: Interpret SAP IDoc status records
    url: /atlas/diagnostics/sap-idoc-status-diagnostics/
atlas_section: diagnostics
domain: SAP AMS
subdomain: Integration and interfaces
concept_type: diagnostic guide
sap_area: RFC / ALE / integration
business_process: Integration
status: reviewed
verified: true
last_reviewed: '2026-06-13'
author: Dzmitryi Kharlanau
article_visual: qrfc-serialized-backlog
og_image: /assets/img/articles/qrfc-serialized-backlog.webp
og_image_width: 1536
og_image_height: 1024
og_image_alt: "One blocked unit holds three subsequent units in an assumed serialized queue; investigation starts with the blocking error and recovery preserves the sequence."
tags:
- integration
- sap-ale
- diagnostics
- rfc
related:
- /atlas/diagnostics/idoc-aif-integration-diagnostics/
- /atlas/diagnostics/sap-idoc-status-diagnostics/
- /atlas/diagnostics/sap-interface-monitoring-diagnostics/
robots: index,follow,max-image-preview:large
sitemap: true
level: 2
---
<nav class="breadcrumbs" aria-label="Breadcrumb">
  <ol>
    <li><a href="/">Home</a></li>
    <li><a href="/atlas/">Knowledge Atlas</a></li>
    <li><a href="/atlas/diagnostics/">Diagnostics</a></li>
    <li aria-current="page">SAP qRFC and tRFC Diagnostics</li>
  </ol>
</nav>

<article class="section note-detail atlas-page">
  <header class="note-header">
    <p class="eyebrow">Atlas Diagnostic</p>
    <h1>SAP qRFC and tRFC troubleshooting</h1>
    <p class="note-subtitle">Use SM58 for transactional RFC, SMQ1 for outbound queues and SMQ2 for inbound queues. Read the oldest blocked unit before you retry.</p>
    <div class="atlas-pill-row">{% include atlas/status-badge.html %}</div>
  </header>

  <div class="note-body">
    {% include article-visual.html %}
    <h2>What does qRFC add to tRFC?</h2>
    <p>Transactional RFC (tRFC) and queued RFC (qRFC) carry many ALE, IDoc, and custom integration calls. qRFC adds queue-based serialization, so an earlier failed unit can hold later work in the same queue. The diagnostic task is to identify the direction, the first blocking unit, and whether the failure belongs to connectivity, authorization, scheduling, serialization, or the target application.</p>
    <p>Use SM59 when an outbound destination or connection is involved, but do not treat a successful destination test as proof that the queued function will execute successfully. Application data, authorization, locks, and queue state can still block the call.</p>

    <h2>Choose the monitor by processing path</h2>
    <table>
      <thead>
        <tr><th>Evidence location</th><th>What it tells you</th><th>First diagnostic question</th></tr>
      </thead>
      <tbody>
        <tr><td>SM58</td><td>Transactional RFC units waiting or in error.</td><td>What does the exact error text say, and is the destination currently reachable?</td></tr>
        <tr><td>SMQ1</td><td>Outbound qRFC queues in the sending system.</td><td>Which first unit is blocking the queue, and which destination owns the next step?</td></tr>
        <tr><td>SMQ2</td><td>Inbound qRFC queues in the receiving system.</td><td>Did the called application fail, or is processing deliberately stopped or waiting?</td></tr>
        <tr><td>SM59</td><td>RFC destination definition and technical tests.</td><td>Does connection and logon work with the configured destination and user?</td></tr>
        <tr><td>Queue scheduler</td><td>Whether eligible queues are registered and processed automatically.</td><td>Is the queue registered, active, and within the intended scheduling scope?</td></tr>
      </tbody>
    </table>

    <h2>What if a process is awaiting an RFC response?</h2>
    <p>Record which screen shows the wait, the caller, the destination and when the call started. The wording alone cannot tell you whether the caller made a synchronous request, sent a transactional unit or used a queue. A synchronous call can be waiting while SM58 and both queue monitors are empty.</p>
    <p>For a synchronous request, ask the receiving team to match the function, user and time to the executing work and check for a <a href="/atlas/diagnostics/sap-lock-enqueue-diagnostics/">lock on the requested object</a> or a <a href="/atlas/diagnostics/sap-short-dump-diagnostics/">runtime error</a>. For a transactional call, trace the transaction ID. For qRFC, identify the queue and its first unfinished unit. If the destination itself fails, collect the <a href="/atlas/diagnostics/sap-rfc-destination-diagnostics/">SM59 test details</a>.</p>

    <h3>Would a second request help?</h3>
    <p>Suppose the receiving team finds a saved order at 10:02 while the caller still shows a wait. Ask for the order reference and match it to the original request. If they match, investigate the missing reply. If the receiver can only say “we have an order for that customer”, the outcome is still open.</p>
    <p>In the <a href="/skill-hub/sap-architecture-course/integration/">lost-response exercise</a>, try recovering the order without its SAP number. For a queued change, add a second test. Can the <a href="/labs/solution-architecture-bytes/idoc-reprocessing/">earlier message overwrite a later correction</a> if someone sends it again outside the queue?</p>

    <h2>Where to check in SAP</h2>
    <ul>
      <li>SM59 — RFC destination configuration and connection test.</li>
      <li>SM58 — tRFC monitor and error log.</li>
      <li>SMQ1 — outbound qRFC queue status.</li>
      <li>SMQ2 — inbound qRFC queue status.</li>
      <li>SM50 / SM66 — work-process evidence when the investigation points to an executing task or resource constraint.</li>
    </ul>

    <h2>Key tables / transactions / objects</h2>
    <ul>
      <li><strong>ARFCSDATA / ARFCSSTATE</strong> — tRFC data and status.</li>
      <li><strong>TRFCQOUT / TRFCQIN</strong> — qRFC queue tables.</li>
      <li><strong>RFCDES</strong> — RFC destination definitions.</li>
    </ul>

    <h2>Diagnostic workflow</h2>
    <ol>
      <li>Identify whether the evidence belongs to tRFC, outbound qRFC, or inbound qRFC. Capture the destination, function module, queue name, timestamps, and business key.</li>
      <li>For an outbound path, test the RFC destination in SM59 to separate basic connection and logon problems from queue or application failures.</li>
      <li>Check SM58 for tRFC errors and read the exact message on the oldest relevant failed entry.</li>
      <li>Check SMQ1 or SMQ2 according to direction. Inspect the first failed unit in the queue rather than a later symptom.</li>
      <li>Verify the RFC user authorization in the target system if the error is authorization-related.</li>
      <li>Check if the queue scheduler is running and if the queue is registered for scheduling.</li>
      <li>Confirm whether the target application already committed a business result before repeating the call.</li>
    </ol>

    <h2>Typical fixes or next actions</h2>
    <ul>
      <li>Repeat the failed tRFC unit only after connectivity, authorization, or application data has been corrected and duplicate-processing risk is understood.</li>
      <li>For qRFC, fix the first failed unit and use the release-appropriate repeat or activation action with the application owner.</li>
      <li>Do not delete or move a queue entry as a routine unblock step. That can break sequence, lose the only recoverable unit, or make later business state inconsistent.</li>
      <li>Use the exact SM59 failure to distinguish destination settings, network availability and logon problems before proposing a configuration change.</li>
      <li>Request a scoped authorization correction only when target-side evidence establishes the missing permission.</li>
      <li>Establish whether the scheduler or queue was intentionally stopped and resolve its ownership and prerequisites before activation.</li>
    </ul>

    <h2>What to capture first</h2>
    <p>Capture the RFC destination, sending and receiving systems, function module, queue name, first failing unit, exact error text, timestamps, business key, and whether other queues or interfaces are affected. For serialized flows, note the oldest blocked unit and queue depth; for authorization errors, record the target-side evidence without exposing credentials.</p>

    <h2>Waiting, application error, or communication error?</h2>
    <p>A long queue is a consequence to explain. Read the state and the first relevant unit before treating every delay as a failed connection. SAP's queue-status documentation distinguishes application failures, dependencies and communication-related states; the exact recovery action depends on direction and release.</p>
    <ul>
      <li><strong>WAITING:</strong> inspect dependencies on other queues. Waiting does not by itself identify a defective payload or failed scheduler.</li>
      <li><strong>WAITUPDA in SMQ1.</strong> The outbound unit depends on an update in the originating transaction. <a href="/atlas/diagnostics/sap-update-termination-diagnostics/">Check that update in SM13</a> before treating the wait as a connection failure. See <a href="https://help.sap.com/docs/SAP_NETWEAVER_700/109c9fd96c53101484f0ceb38844e91e/48c1642f425831ebe10000000a42189b.html">SAP’s queue status definitions</a>.</li>
      <li><strong>SYSFAIL:</strong> read the error associated with the failed unit and involve the application owner. If a dump exists, match it to the failed unit by time and execution context.</li>
      <li><strong>CPICERR:</strong> read the long text. SAP also documents application-triggered retries that use this state, so the label alone does not prove a network fault.</li>
    </ul>
    <p>These distinctions follow <a href="https://help.sap.com/saphelp_autoid2007/helpdata/EN/d9/b9f2407b937e7fe10000000a1550b0/content.htm?no_cache=true">SAP's inbound queue-status documentation</a>. This is legacy documentation; confirm the behavior in the active release. This targeted source check on 12 September 2026 does not replace the page's recorded human review.</p>

    <h2>Interview exercise: one blocked unit, many waiting updates</h2>
    <p><strong>Synthetic case:</strong> four updates belong to one serialized queue. The first has an application error; the next three have not executed. The destination connection test succeeds. Explain why neither the successful test nor the queue length identifies the correction.</p>
    <details class="study-review">
      <summary>Review the diagnostic reasoning</summary>
      <p>The connection test answers a narrower technical question than execution of this business update. Read the first unit's error and business key, then establish whether data, application logic, a lock or another prerequisite explains it. The waiting units are consequences of the assumed order in this example, not three independently diagnosed failures.</p>
      <p>Before controlled recovery, establish the original outcome, the correction, dependencies and owner. Verify both queue progress and the intended business state afterwards. Deleting the first unit to shorten the queue would not prove successful processing.</p>
      <p><strong>Change the condition:</strong> the first unit has no application error and the queue is waiting on another queue. Follow that dependency before proposing a payload correction or scheduler restart.</p>
    </details>

    <h2 id="queue-check-payback">When does a read-only qRFC queue check pay for itself?</h2>
    <p>Suppose a support engineer opens SMQ2 and finds one inbound unit in SYSFAIL with three updates waiting behind it. Today the engineer records the first error, finds the application owner and opens a ticket. Which part would you automate?</p>
    <p><strong>Automate observation and routing.</strong> A read-only monitor can record the queue, first blocked unit, age and error status. Send one ticket to the assigned team when its agreed alert threshold is met. If the same unit is still blocking on the next check, update that ticket. Three waiting updates behind one blocker call for one investigation.</p>
    <p><strong>Keep recovery with the owner.</strong> The application owner reads the error, checks the business document and decides whether a correction and controlled replay are safe. A quiet monitor is insufficient to close the incident. Verify queue progress and the intended business result. The example assigns no automatic restart or deletion rights.</p>

    <h3>Price one scheduled check</h3>
    <p>These are illustrative USD inputs. Count one queue checked at one scheduled interval, including healthy checks. Assume 2,400 checks a year, six minutes per manual check and $60 per engineer-hour. The monitor costs $4,500 to set up, $1,800 a year to run and $0.25 per check. One in four checks still takes eight minutes of human triage. Subsequent repair work is the same in both paths and is excluded.</p>
    <table class="study-table">
      <thead><tr><th scope="col">Year one</th><th scope="col">Calculation</th><th scope="col">Cost</th></tr></thead>
      <tbody>
        <tr><th scope="row">Manual checks</th><td>2,400 × 6 minutes × $1/minute</td><td>$14,400</td></tr>
        <tr><th scope="row">Read-only monitor</th><td>$4,500 setup + $1,800 running cost + $600 usage + $4,800 triage</td><td>$11,700</td></tr>
      </tbody>
    </table>
    <p>The modeled first-year saving is <strong>$2,700</strong>. Each check frees $3.75 of capacity after usage and average triage ($6 − $0.25 − $2). Covering $6,300 in first-year fixed costs takes <strong>1,680 checks a year</strong>. At 200 checks every month, the recurring benefit after running costs is $600 per month. That recovers the $4,500 setup cost in <strong>7.5 months</strong>, assuming steady volume from launch. Realizing a cash saving also depends on how the team uses the released time.</p>
    <p><strong>What changes the decision?</strong> If half the checks need eight minutes of triage, year-one automation costs $16,500, which is $2,100 more than the manual process. Before buying tooling, sample actual check time and the share needing review. Load this example in the <a href="/atlas/concepts/sap-ams-cost-reduction-framework/#queue-example">SAP support automation cost calculator</a> to find your threshold.</p>

    <h2>Safe recovery boundary</h2>
    <p>A restart is justified only when the failure cause is corrected, the original execution outcome is known, and the relevant application owner agrees with the replay path. Deletion requires an explicit recovery and reconciliation decision; it is not a diagnostic shortcut.</p>

    <h2>Official references</h2>
    <ul>
      <li><a href="https://help.sap.com/saphelp_snc70/helpdata/EN/76/e12041c877f623e10000000a155106/content.htm?no_cache=true">SAP: SMQ1 and SMQ2</a></li>
      <li><a href="https://help.sap.com/docs/SAP_NETWEAVER_700/109c9fd96c53101484f0ceb38844e91e/48c1642f425831ebe10000000a42189b.html">SAP: queue status in SMQ1</a></li>
      <li><a href="https://help.sap.com/docs/SUPPORT_CONTENT/techtsg/3362710617.html">SAP: ALE troubleshooting guide</a></li>
    </ul>

    <h2>Boundaries and non-goals</h2>
    <p>This page is a diagnostic frame, not an RFC configuration guide. It does not cover RFC destination setup, SNC configuration, or load balancing. It does not replace SAP's RFC documentation.</p>

    <p class="disclaimer">This is not official SAP documentation and not a replacement for system-specific analysis.</p>

    <h2>Next diagnostic steps</h2>
    <ul>
      <li><a href="/atlas/diagnostics/sap-rfc-destination-diagnostics/">SAP RFC Destination Diagnostics</a> — test connectivity and authorization for the RFC destination.</li>
      <li><a href="/atlas/diagnostics/idoc-aif-integration-diagnostics/">IDoc and AIF Integration Diagnostics</a> — go here when RFC errors appear together with IDoc failures.</li>
      <li><a href="/atlas/diagnostics/sap-interface-monitoring-diagnostics/">SAP Interface Monitoring Diagnostics</a> — use this when multiple interfaces are affected at the same time.</li>
    </ul>

    <h2>Practical checklist</h2>
    <div markdown="1">
- [ ] Collect RFC destination, function module, queue name, and SM58/SMQ1/SMQ2 status. **Synthetic example:** destination TEST_DEST_01, queue Q_1234567890.

- [ ] Test the RFC destination in SM59 and capture the connection or authorization error.

- [ ] Check SM58 for failed tRFC entries and read the error text before restarting.

- [ ] Check SMQ1/SMQ2 for a persistent error, waiting, or manually stopped state and identify the first blocking unit.

- [ ] Verify the RFC user authorization in the target system if authorization is suspected.

- [ ] Confirm the queue scheduler is running and the queue is registered for scheduling.

- [ ] Safety limit: do not repeat, delete, or move a failed unit until the underlying cause, original outcome, and recovery owner are documented.
</div>
  </div>

  <aside class="atlas-meta-panel atlas-record">
    <details class="atlas-record-info"><summary>Sources and article details</summary>
    <dl>
      <div><dt>Process</dt><dd>Integration</dd></div>
      <div><dt>SAP area</dt><dd>RFC / ALE / integration</dd></div>
    </dl>
    <p><strong>Sources.</strong> <a href="https://help.sap.com/saphelp_snc70/helpdata/EN/76/e12041c877f623e10000000a155106/content.htm?no_cache=true">SAP guidance for SMQ1 and SMQ2</a>, <a href="https://help.sap.com/docs/SAP_NETWEAVER_700/109c9fd96c53101484f0ceb38844e91e/48c1642f425831ebe10000000a42189b.html">SAP qRFC queue status guidance</a>, and the <a href="https://help.sap.com/docs/SUPPORT_CONTENT/techtsg/3362710617.html">SAP ALE troubleshooting guide</a>.</p>
    <p><strong>Date checked.</strong> 2026-08-11</p>
    <p><strong>Confidence.</strong> high for monitor purpose and recovery boundaries; medium for status handling that depends on the application and release.</p>
    <p><strong>Related reading.</strong> <a href="/atlas/diagnostics/sap-rfc-destination-diagnostics/">sap rfc destination diagnostics</a></p>
    <p><strong>Practical implication.</strong> Identify direction and the first blocking unit before restarting anything; a healthy destination does not rule out an application or serialization failure.</p>
    </details>
  </aside>

  <section class="atlas-related">
    <h2>Practise with an incident</h2>
    <p>A team wants a blocked queue cleared immediately. Read the <a href="/datasets/incident-lab/#qrfc-queue">synthetic case</a>, identify the first failed unit and explain which later changes could be affected. Check your reasoning in the <a href="/agent-tools/incident-lab/#qrfc-queue-blocked">draft browser exercise</a>.</p>

    <h2>Related Atlas Pages</h2>
    <ul>
      <li><a href="/atlas/diagnostics/idoc-aif-integration-diagnostics/">Idoc Aif Integration Diagnostics</a></li>
      <li><a href="/atlas/diagnostics/sap-interface-monitoring-diagnostics/">SAP Interface Monitoring Diagnostics</a></li>
      <li><a href="/atlas/diagnostics/sap-rfc-destination-diagnostics/">SAP RFC Destination Diagnostics</a></li>
    </ul>
    <p>For recurring queue stalls, start by recording the queue age and the first blocking unit. The application owner can use those details to check whether replay is safe. Use the <a href="/atlas/concepts/sap-ams-cost-reduction-framework/#first-year-cost">SAP support automation cost calculator</a> to compare the cost of monitoring and human review with the time spent checking queues manually.</p>
  </section>

  {% include atlas/author-block.html %}
  {% include atlas/disclaimer.html %}
</article>

{% include resource-measurement.html %}
