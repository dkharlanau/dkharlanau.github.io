---
layout: default
title: "MDG Replication: A Read-only AI Pilot"
description: "A proposed offline experiment for distinguishing replication status from business partner usability."
permalink: /research/notes/mdg-replication-ai-pilot/
status: needs_verification
verified: false
robots: noindex,follow
sitemap: false
hide_global_cta: true
tags: ["SAP MDG", "business partner replication", "AI evaluation"]
---

<article class="section note-detail atlas-page">
  <header class="note-header"><h1>MDG replication: a read-only AI pilot</h1><p class="note-subtitle">A proposed experiment, pending technical and editorial review.</p></header>
  <div class="note-body">
  <p>The test question is whether an assistant can distinguish delivery of a message from usability in the requested sales area. The pilot should withhold a conclusion about usability when the target evidence is absent.</p>
  <h2>AI experiment: distinguish replication from an unusable business partner</h2>
  <p><strong>Synthetic diagnostic scenario — not a production finding:</strong> an MDG Business Partner change is activated in the hub, and an outbound replication message is reported as sent. The target may still lack the customer role or sales-area extension required for a sales process. Distinguish (1) source activation, (2) outbound transmission, (3) target inbound application, (4) the relevant BP/customer role, and (5) the intended organisational extension. A successful outbound status alone cannot establish target usability; an extension that was never in the approved scope is not automatically a replication defect.</p>
  <p>Collect a <strong>read-only, time-stamped evidence snapshot</strong> from authorised sources. This JSON is a proposed diagnostic schema with entirely synthetic identifiers, <em>not</em> an SAP API response or evidence from a customer system:</p>
  <pre><code class="language-json">{
  "case_ref": "SYNTH-MDG-001",
  "source_system": "MDG_HUB_EXAMPLE",
  "target_system": "S4_TARGET_EXAMPLE",
  "required_sales_area": "1000/10/00",
  "source_activation": {
    "state": "confirmed",
    "observed_at": "2026-11-07T10:00:00Z",
    "evidence_ref": "approved-source-snapshot-01"
  },
  "outbound_delivery": {
    "state": "reported_sent",
    "message_ref": "synthetic-message-01",
    "evidence_ref": "approved-outbound-log-01"
  },
  "target_inbound_state": "unknown",
  "target_role_state": "not_checked",
  "target_sales_area_state": "not_checked",
  "extension_in_replication_scope": "unconfirmed",
  "next_check": "verify target inbound result and approved sales-area scope",
  "write_allowed": false
}</code></pre>
  <p>First apply deterministic checks to identifiers, source/target timestamps, message correlation, missing evidence and duplicate alerts. Compare event order only when the timestamps and status semantics are comparable. AI may then group recurring causes and suggest the next authorised diagnostic check. Missing inbound evidence must remain <em>unknown</em>: neither the model nor an outbound acknowledgement can prove target posting or supply an unspecified business value.</p>
  <p><strong>Two-week, offline feasibility pilot:</strong> select 30 appropriately de-identified historical cases, including successful replication, target-side data gaps and genuinely failed inbound processing. Have an SAP reviewer label the evidence and root-cause category before comparing a rules-only triage with rules plus AI grouping on the same snapshots. Measure agreement with the reference labels, precision of suggested groups, false escalations, and analyst time to the first useful check; report denominators and the small sample size. Treat any observation of fewer recurring incidents <em>after</em> a future, separately approved control change as a follow-up study, not a proven outcome of this no-write pilot. Stop if source/target states cannot be evidenced, access boundaries fail, or review costs outweigh the benefit.</p>
  <p><strong>SAP interface nuance:</strong> SAP's <a href="https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/6d52de87aa0d4fb6a90924720a5b0549/6fe343fea9b943f4875eb4425f19ed43.html">Data Replication of Business Partner Master Data Using ALE (SAP S/4HANA 2025 FPS01)</a> recommends SOA-based replication for S/4HANA targets because ALE does not comprise all BP-related attributes. This does <em>not</em> prove that any particular absent role or sales-area record was caused by ALE, nor that SOA guarantees target business readiness. Verify the product release, interface mapping, replication filter/scope and inbound application result.</p>
  <p><strong>Review boundary:</strong> this November 2026 section is a proposal pending human technical and editorial approval. The review recorded on 13 June 2026 applies to the earlier article, not to the experiment, example or new SAP-specific interpretation.</p>

  </div>
</article>
