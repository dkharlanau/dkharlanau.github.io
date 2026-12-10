---
layout: default
review_method: agent_editorial_review
content_updated_at: 2026-12-10
search_intent: "How can I tell whether a lock in SAP SM12 is still needed?"
title: "SAP SM12 lock entries — who still owns the lock?"
description: "Match a locked SAP document to an SM12 entry, check active work and pending updates, and decide when an administrator should investigate a stale lock."
permalink: /atlas/diagnostics/sap-lock-enqueue-diagnostics/
last_modified_at: 2026-12-10
source_links:
  - title: "SAP lock management and its connection to the update system"
    url: https://help.sap.com/saphelp_snc700_ehp04/helpdata/en/47/ea39fae97f486ee10000000a42189d/content.htm
  - title: "Risks of deleting an active lock entry"
    url: https://help.sap.com/saphelp_scm700_ehp02/helpdata/en/47/ea5db1e97f486ee10000000a42189d/content.htm
  - title: "Update management in SM13"
    url: https://help.sap.com/docs/PRODUCT_ID/979cf1522d164bf7a781796efd8850ee/078cb02dc14d497f9779f7a309c1a7bc.html
atlas_section: diagnostics
domain: SAP AMS
subdomain: SAP AMS operations
concept_type: diagnostic guide
sap_area: "Enqueue / SM12"
business_process: "SAP AMS support"
status: reviewed
verified: true
level: 2
last_reviewed: 2026-12-10
author: Dzmitryi Kharlanau
tags:
  - sap-ams
  - enqueue
  - sm12
  - lock
  - diagnostics
related:
  - /atlas/diagnostics/sap-update-termination-diagnostics/
  - /atlas/diagnostics/sap-background-job-diagnostics/
  - /atlas/diagnostics/sap-application-log-diagnostics/
robots: index,follow
sitemap: true
---
<nav class="breadcrumbs" aria-label="Breadcrumb">
  <ol>
    <li><a href="/">Home</a></li>
    <li><a href="/atlas/">Knowledge Atlas</a></li>
    <li><a href="/atlas/diagnostics/">Diagnostics</a></li>
    <li aria-current="page">SAP Lock / Enqueue Diagnostics</li>
  </ol>
</nav>

<article class="section note-detail atlas-page">
  <header class="note-header">
    <p class="eyebrow">Atlas Diagnostic</p>
    <h1>SAP SM12 lock entries — who still owns the lock?</h1>
    <p class="note-subtitle">A lock that survives logout can still belong to an update. Check the object and its owner before asking anyone to remove it.</p>
    <div class="atlas-pill-row">{% include atlas/status-badge.html %}</div>
  </header>

  <div class="note-body">
    <p>When SAP reports that another user is editing a document, start with the object in the message. In <code>SM12</code>, compare the client, lock entry, owner and lock argument with the key the user tried to change. Searching only by user can return unrelated locks from other sessions or background work.</p>
    <h2>Is the lock really causing the problem?</h2>
    <p>Read the argument in the context of the lock object. Check which parts identify the document and whether the application protects the whole document or a narrower item. Two users editing different items may still need the same header lock. A technical key can also contain leading zeros or several fields.</p>
    <p>If there is no matching entry, capture the next occurrence with its exact time and message. A brief collision can disappear before support opens the monitor. A database wait or an application status that prevents editing requires different evidence from a live SAP enqueue conflict.</p>
    <h2>The editor has already logged off</h2>
    <p>Ask whether the user saved, canceled or lost the connection. Check whether a <a href="/atlas/diagnostics/sap-background-job-diagnostics/">background job</a> is still processing this object and whether <a href="/atlas/diagnostics/sap-update-termination-diagnostics/">SM13 shows a pending or failed update</a>. Losing the interactive session does not prove that the update finished.</p>
    <p><strong>Synthetic example.</strong> A planner closes an order after saving. A second planner immediately receives a lock message. The lock argument matches the order and an update is still running. Wait for that request to complete, reread the order and check whether the lock clears. Deleting it while the first save is in progress risks conflicting changes.</p>
    <p>If the same key remains blocked after the update completed, the owner has no active work and the application still rejects a fresh attempt, send the observed times and lock details to the administrator. Age alone is a poor reason to remove a lock.</p>
    <h2>What to do when two jobs collide every morning</h2>
    <p>Compare the collision window with the batch schedule and the set of keys each job selects. If two jobs repeatedly work on overlapping ranges, ask their owners to test disjoint selections or a different sequence. Verify that both jobs finish, every expected key is processed once and interactive users can save during the agreed window.</p>

    <h2>SAP documentation</h2>
    <ul>
      <li><a href="https://help.sap.com/saphelp_snc700_ehp04/helpdata/en/47/ea39fae97f486ee10000000a42189d/content.htm">SAP lock management and its connection to the update system</a></li>
      <li><a href="https://help.sap.com/saphelp_scm700_ehp02/helpdata/en/47/ea5db1e97f486ee10000000a42189d/content.htm">Risks of deleting an active lock entry</a></li>
      <li><a href="https://help.sap.com/docs/PRODUCT_ID/979cf1522d164bf7a781796efd8850ee/078cb02dc14d497f9779f7a309c1a7bc.html">Update management in SM13</a></li>
    </ul>
  </div>

  {% include atlas/author-block.html %}
  {% include atlas/disclaimer.html %}
</article>
