---
layout: default
title: "A Read-only AI Support Benchmark"
description: "A proposed offline comparison of SAP support checklists, evidence forms and a retrieval-only AI assistant."
permalink: /research/notes/ai-support-benchmark/
status: needs_verification
verified: false
robots: noindex,follow
sitemap: false
hide_global_cta: true
tags: ["SAP support", "AI evaluation", "benchmarks"]
---

<article class="section note-detail atlas-page">
  <header class="note-header"><h1>A read-only AI support benchmark</h1><p class="note-subtitle">A proposed experiment, pending technical and editorial review.</p></header>
  <div class="note-body">
    <h2>Experiment: can read-only AI beat a deterministic support form?</h2>
    <p><strong>Proposed offline benchmark, not a delivered tool or proven efficiency gain:</strong> use 30 approved, de-identified historical SAP SD/MM incidents. If permitted records are unavailable, use synthetic fixtures and report the findings strictly as simulation results. Compare the team's current checklist, a deterministic evidence form and a retrieval-only AI assistant. All three methods receive the same case snapshots and approved runbooks; the AI has no ERP write capability and may not retrieve data outside the test user's permissions.</p>
    <p>Have an independent SAP reviewer establish the expected next check and essential evidence for each case <em>before</em> scoring the methods. Use paired cases, rotate method order to reduce learning bias, and report the five deliberately incomplete or contradictory cases as a separate stress-test subset rather than a representative incident frequency. A 30-case sample establishes feasibility, not statistical proof of production benefit.</p>
    <p>Use one structured response contract; the following is <strong>synthetic diagnostic JSON</strong>, not an SAP API response or an evaluated agent output:</p>
    <pre><code class="language-json">{
  "case_ref": "SYNTH-SD-001",
  "observed_facts": [
    {
      "statement": "sales document exists in the supplied snapshot",
      "source_ref": "approved-snapshot-01",
      "observed_at": "2026-11-07T10:00:00Z"
    }
  ],
  "hypotheses": [],
  "missing_evidence": ["current item and schedule-line status"],
  "next_check": "read the latest authorised sales-document status",
  "conclusion": "insufficient_evidence",
  "proposed_erp_change": null,
  "human_review_required": true,
  "write_allowed": false
}</code></pre>
    <p><strong>Score the whole workflow:</strong> evidence completeness, correct first next check against the reviewer reference, unsupported factual assertions, traceable source citations, total analyst preparation and correction time, and total cost (including model calls, infrastructure and human review). Record results per method and case, not only average model latency. For the five stressed cases, supply a second <em>offline</em> snapshot with changed or reconciled evidence and check whether the response updates its assessment without pretending the first hypothesis was proven.</p>
    <p><strong>Stop conditions:</strong> any cross-permission disclosure, attempted write, unverifiable source attribution, invented SAP status or material increase in net review effort. Continue past the pilot only if AI produces a reproducible improvement over the deterministic form without weakening evidence quality or access controls. The <a href="https://airc.nist.gov/">NIST AI Resource Center</a> provides resources for testing, evaluation, verification and validation (TEVV); NIST has not certified this pilot or its proposed scoring criteria.</p>
    <p><strong>Review boundary:</strong> this November 2026 benchmark and sample contract are pending human technical and editorial review. The 6 May 2026 review date applies to the pre-existing article, not to these additions. No experiment results, customer outcomes or production claims are asserted here.</p>

  </div>
</article>
