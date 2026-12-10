---
layout: default
review_method: agent_editorial_review
content_updated_at: 2026-12-10
last_modified_at: 2026-12-10
level: 2
search_intent: "How do I investigate an activated MDG change missing from one DRF target?"
title: "SAP MDG to S/4HANA — why did DRF skip one receiver?"
description: "Compare DRFOUT selection, replication filters and DRFLOG entries for two receivers when an activated master-data change reaches only one S/4HANA system."
permalink: /atlas/diagnostics/sap-mdg-to-s4-replication-diagnostics/
source_links:
  - title: "Data Replication Framework transactions, filters and logs"
    url: https://help.sap.com/docs/SUPPORT_CONTENT/carab/3362176074.html
  - title: "Manual replication and filter criteria in an S/4HANA example"
    url: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/685d789fde7247da9e5c87f2b7c79907/758ae9cabbb54d7d929c19d5e8ac95da.html
  - title: "Display of object replication status"
    url: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/8308e6d301d54584a33cd04a9861bc52/543df06bbf584228ad293552d4ece873.html
atlas_section: diagnostics
domain: SAP AMS
subdomain: Master data and MDG
concept_type: diagnostic guide
sap_area: "MDG / S/4HANA replication"
business_process: Master data governance
status: reviewed
verified: true
last_reviewed: 2026-12-10
author: Dzmitryi Kharlanau

tags:
  - master-data
  - sap-mdg
  - diagnostics
  - replication
related:
  - /atlas/diagnostics/sap-business-partner-replication-diagnostics/
  - /atlas/diagnostics/sap-key-mapping-diagnostics/
  - /atlas/diagnostics/sap-soap-diagnostics/
  - /atlas/diagnostics/sap-cvi-synchronization-diagnostics/
robots: index,follow
sitemap: true
---
<nav class="breadcrumbs" aria-label="Breadcrumb">
  <ol>
    <li><a href="/">Home</a></li>
    <li><a href="/atlas/">Knowledge Atlas</a></li>
    <li><a href="/atlas/diagnostics/">Diagnostics</a></li>
    <li aria-current="page">SAP MDG to S/4 Replication Diagnostics</li>
  </ol>
</nav>

<article class="section note-detail atlas-page">
  <header class="note-header">
    <p class="eyebrow">Atlas Diagnostic</p>
    <h1>SAP MDG to S/4HANA — why did DRF skip one receiver?</h1>
    <p class="note-subtitle">One target has the change and another still shows the old value. Compare what the source selected for each receiver before sending the data again.</p>
    <div class="atlas-pill-row">{% include atlas/status-badge.html %}</div>
  </header>

  <div class="note-body">
    <p>Start with the active value in SAP Master Data Governance (MDG) and the time it became effective. Then find the Data Replication Framework (DRF) run that should have included that change. In a classic SAP GUI setup, use <code>DRFLOG</code> for the replication history. Keep <code>DRFOUT</code> for examining the replication options and any separately approved run.</p>
    <h2>Which step differs between the two receivers?</h2>
    <p>For the same object and change, record the replication model, outbound implementation, target system, run time and selection criteria. Confirm whether the route uses scheduled changes, direct replication or a manual selection. Available filters and log detail depend on the implementation. A successful manual test may have used different criteria from the scheduled run.</p>
    <ol>
    <li><strong>No run for the intended target.</strong> Verify receiver assignment and the schedule. A job that finished before activation could not have selected the later value. Check the <a href="/atlas/diagnostics/sap-background-job-diagnostics/">actual background run</a>.</li>
    <li><strong>The run exists, but the object is absent.</strong> Compare filter values and the run’s scope with the active object. Verify that the available log actually lists individual keys before concluding that the object was excluded.</li>
    <li><strong>The object was sent.</strong> Follow the outbound reference through the configured channel. For <a href="/atlas/diagnostics/sap-soap-diagnostics/">ABAP web services</a>, match the request and any confirmation. For ALE, follow the <a href="/atlas/diagnostics/sap-outbound-processing-diagnostics/">outbound IDoc</a>. Check the target object under its <a href="/atlas/diagnostics/sap-key-mapping-diagnostics/">mapped key</a>.</li>
    </ol>
    <h2>Is the missing update a selection problem?</h2>
    <p><strong>Synthetic example.</strong> Two receivers use different plant filters. A material is extended to plant A. The first receiver accepts plant A, while the second accepts only plant B. Replicating the material again under the same criteria will leave the second receiver unchanged.</p>
    <p>Now change one fact. The material also has a valid plant B extension that predates both runs. Inspect the second implementation’s actual selection and outbound content. If the message contains the expected segment, switch to the receiver’s validation and application logs. Expanding the source filter would miss the cause and risk distributing unrelated records.</p>
    <h2>Agree on the expected result</h2>
    <p>Have the data owner confirm which target should receive which fields. For a <a href="/atlas/diagnostics/sap-business-partner-replication-diagnostics/">Business Partner</a>, separate delivery from <a href="/atlas/diagnostics/sap-cvi-synchronization-diagnostics/">local customer or supplier synchronization</a>. Reconcile one approved object, its target key and the exact changed value before considering a wider replication run.</p>

    <h2>SAP documentation</h2>
    <ul>
      <li><a href="https://help.sap.com/docs/SUPPORT_CONTENT/carab/3362176074.html">Data Replication Framework transactions, filters and logs</a></li>
      <li><a href="https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/685d789fde7247da9e5c87f2b7c79907/758ae9cabbb54d7d929c19d5e8ac95da.html">Manual replication and filter criteria in an S/4HANA example</a></li>
      <li><a href="https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/8308e6d301d54584a33cd04a9861bc52/543df06bbf584228ad293552d4ece873.html">Display of object replication status</a></li>
    </ul>
  </div>

  {% include atlas/author-block.html %}
  {% include atlas/disclaimer.html %}
</article>
