---
layout: default
review_method: agent_editorial_review
content_updated_at: 2026-12-10
search_intent: "How do I trace a canceled SAP job to the right ABAP dump in ST22?"
title: "How to read an ABAP short dump in ST22"
description: "Find the dump for a failed SAP transaction or job, read the termination point and call stack, and decide what to reproduce before assigning a fix."
permalink: /atlas/diagnostics/sap-short-dump-diagnostics/
last_modified_at: 2026-12-10
source_links:
  - title: "Analyzing ABAP runtime errors in ST22"
    url: https://help.sap.com/docs/SAP_NETWEAVER_AS_ABAP_752/c238d694b825421f940829321ffa326a/4ec385946e391014adc9fffe4e204223.html
  - title: "Runtime error details, source extract and active calls"
    url: https://help.sap.com/docs/ABAP_PLATFORM_NEW/6d9d967c861d4f78b5b90a4fe9b7d2e7/7ca808df191e4fc6bf502d8dd80dd477.html
atlas_section: diagnostics
domain: SAP AMS
subdomain: SAP AMS operations
concept_type: diagnostic guide
sap_area: "ABAP runtime errors / ST22"
business_process: "SAP AMS support"
status: reviewed
verified: true
level: 2
last_reviewed: 2026-12-10
author: Dzmitryi Kharlanau
tags:
  - sap-ams
  - abap
  - st22
  - runtime-error
  - diagnostics
related:
  - /atlas/diagnostics/sap-background-job-diagnostics/
  - /atlas/diagnostics/sap-update-termination-diagnostics/
  - /atlas/diagnostics/sap-application-log-diagnostics/
robots: index,follow
sitemap: true
---
<nav class="breadcrumbs" aria-label="Breadcrumb">
  <ol>
    <li><a href="/">Home</a></li>
    <li><a href="/atlas/">Knowledge Atlas</a></li>
    <li><a href="/atlas/diagnostics/">Diagnostics</a></li>
    <li aria-current="page">SAP Short Dump Diagnostics</li>
  </ol>
</nav>

<article class="section note-detail atlas-page">
  <header class="note-header">
    <p class="eyebrow">Atlas Diagnostic</p>
    <h1>How to read an ABAP short dump in ST22</h1>
    <p class="note-subtitle">When several dumps have the same error name, the execution context tells you which one explains the failed step.</p>
    <div class="atlas-pill-row">{% include atlas/status-badge.html %}</div>
  </header>

  <div class="note-body">
    <p>Open <code>ST22</code> in the ABAP system where the code ran. Narrow the search to the failure time, client and execution user. Match the program and call path before using a dump to explain a failed transaction. A shared batch user can own several unrelated failures in the same minute.</p>
    <h2>Which dump belongs to the reported problem?</h2>
    <p>For a canceled job, take the actual step time, program and user from the <a href="/atlas/diagnostics/sap-background-job-diagnostics/">SM37 job log</a>. For an RFC call, check where the failing function ran. Searching only the calling system can miss a dump in the receiver. For a save that failed during update processing, start from the <a href="/atlas/diagnostics/sap-update-termination-diagnostics/">update request in SM13</a>.</p>
    <p>If you find no match, check the time zone, client, access and retention window. An application can also reject a document without a runtime error. In that case, follow the <a href="/atlas/diagnostics/sap-application-log-diagnostics/">application log</a> or the message returned to the caller.</p>
    <h2>Read the dump in three passes</h2>
    <ol>
    <li><strong>What failed?</strong> Read the runtime error, exception if present and error analysis. Record the condition that stopped execution. Keep the exact error name so another developer can find comparable runs.</li>
    <li><strong>Where did it fail?</strong> Inspect the terminating statement in its surrounding source. Identify the operation and what it expected from its input. The highlighted line may be the first place invalid data became visible. Trace the value back to its caller before assigning a cause.</li>
    <li><strong>How did it get there?</strong> Follow Active Calls/Events back to the caller that supplied the value or selected the records. Look for the first difference from a successful execution of the same business operation.</li>
    </ol>
    <h2>Two jobs, one conversion error</h2>
    <p><strong>Synthetic example.</strong> Two imports terminate in the same conversion routine. One reads prices from a file. The other reads quantities from an interface. The failed job step names the file import. Its call stack reaches the price parser, and a sanitized test row reproduces the error only when the decimal separator changes.</p>
    <p>That result gives the interface owner a precise test. Compare the agreed file format with the parser setting. If the same row also fails in the expected format, investigate the conversion logic with development. Changing a system-wide number format would affect unrelated work.</p>
    <h2>What to send to development</h2>
    <p>Include the dump reference, release, first relevant caller, minimal sanitized input, expected result and actual failure. A dump can expose business data in variable values. Reduce that disclosure risk by sharing a sanitized reproduction and keeping the full export in the approved support channel. After correction, test both the failing row and a previously valid row, then reconcile the resulting documents before repeating the original job.</p>

    <h2>SAP documentation</h2>
    <ul>
      <li><a href="https://help.sap.com/docs/SAP_NETWEAVER_AS_ABAP_752/c238d694b825421f940829321ffa326a/4ec385946e391014adc9fffe4e204223.html">Analyzing ABAP runtime errors in ST22</a></li>
      <li><a href="https://help.sap.com/docs/ABAP_PLATFORM_NEW/6d9d967c861d4f78b5b90a4fe9b7d2e7/7ca808df191e4fc6bf502d8dd80dd477.html">Runtime error details, source extract and active calls</a></li>
    </ul>
  </div>

  {% include atlas/author-block.html %}
  {% include atlas/disclaimer.html %}
</article>
