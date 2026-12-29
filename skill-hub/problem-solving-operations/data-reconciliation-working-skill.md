---
topics: ["problem-solving-operations", "data-reconciliation"]
author: Dzmitryi Kharlanau
layout: default
title: "SAP migration reconciliation when row counts match"
description: "Compare customer keys, credit limits and totals in an SAP migration. Reproduce a three-row load with one missing customer and one unexpected target record."
permalink: /skill-hub/problem-solving-operations/data-reconciliation-working-skill/
last_modified_at: 2026-12-12
last_reviewed: 2026-12-12
status: reviewed
verified: true
review_method: agent_source_review
review_scope: "The counts and differences were reproduced from the synthetic CSV files and YAML controls. The example does not represent a live SAP system."
robots: index,follow
sitemap: true
search_intent: "How do I reconcile an SAP customer migration when the row counts match?"
structured_data:
  type: TechArticle
teaches: "Check key coverage and separate a population gap from a value mismatch."
related:
  - /skill-hub/problem-solving-operations/delta-cutoff-control-working-skill/
  - /skill-hub/problem-solving-operations/cutover-hypercare-control-working-skill/
source_links:
  - title: "Customer migration extracts and YAML controls"
    url: https://github.com/dkharlanau/reconciliation-as-code/tree/94d1d095a3072edb758214a32467a85d03bafcbd/examples/customer-migration
  - title: "Reconciliation as Code specification"
    url: https://github.com/dkharlanau/reconciliation-as-code/blob/94d1d095a3072edb758214a32467a85d03bafcbd/docs/specification.md
inline_provenance: true
# ai-discovery-managed:start
primary_topic: "sap-data-migration"
ai_sidecar: "/ai/pages/skill-hub--problem-solving-operations--data-reconciliation-working-skill.json"
semantic_links:
  - type: "related_topic"
    title: "Why a delta load can miss a late commit"
    url: "/skill-hub/problem-solving-operations/delta-cutoff-control-working-skill/"
  - type: "related_topic"
    title: "SAP cutover checks before reopening an interface"
    url: "/skill-hub/problem-solving-operations/cutover-hypercare-control-working-skill/"
# ai-discovery-managed:end
---
<nav class="breadcrumbs" aria-label="Breadcrumb">
  <ol>
    <li><a href="/">Home</a></li>
    <li><a href="/machine/">Machine</a></li>
    <li><a href="/skill-hub/">Skill Hub</a></li>
    <li><a href="/skill-hub/problem-solving-operations/">Problem Solving &amp; Operations</a></li>
    <li aria-current="page">Data reconciliation</li>
  </ol>
</nav>

<article class="section note-detail atlas-page">
  <header class="note-header">
    <p class="eyebrow">Working skill · <a rel="author" href="/about/">Dzmitryi Kharlanau</a></p>
    <h1>SAP migration reconciliation when row counts match</h1>
    <p class="note-subtitle">Compare the business keys in both directions before you compare values. A missing customer and an unexpected one cancel each other out in the row count. They can even cancel each other out in the total.</p>
  </header>

  <div class="note-body">
    <h2 id="three-customers">Which customer did we load?</h2>
    <p>Take a synthetic customer migration to SAP S/4HANA. The source has three customers. The target has three. The migration report is correct. Now ask the sales team to place an order for customer <code>10003</code>.</p>
    <p>That is where I would start the review. Can we find the customer in the target using the reference the next interface will send?</p>
    <p>In this example each source customer should have one target row. The extract keeps the old number in <code>LEGACY_ID</code>. The agreed rule trims spaces and leading zeros, so <code>00010001</code> matches <code>10001</code>. If leading zeros carry meaning in your system, that same rule can collapse two different customers. Check uniqueness before and after normalization.</p>
    <ul>
      <li><strong>10001</strong> matches. Its credit limit stays at 10,000.</li>
      <li><strong>10002</strong> exists on both sides. Its credit limit moves from 25,000.00 to 25,000.50. The control allows a difference of 0.01. The name change raises a separate warning.</li>
      <li><strong>10003</strong> has a source limit of 5,000 and no matching target row.</li>
      <li><strong>10004</strong> appears only in the target, with a limit of 1,000. The files alone cannot tell us whether this is a local customer, a mapping problem or a load outside the agreed scope.</li>
    </ul>

    <h2 id="explain-the-balance">Can you explain the whole difference?</h2>
    <p>There is one limitation in this calculation. The files contain no currency field, so I am assuming a single currency. On real extracts I would first group by currency and the organizational level that owns the limit.</p>
    <p>The source totals 40,000.00. The target totals 36,000.50. You can explain the entire change in one line.</p>
    <p><code>−5,000.00 + 1,000.00 + 0.50 = −3,999.50</code></p>
    <p>Suppose somebody offers to reload 10003. Even if that adds exactly 5,000, we end up 1,000.50 above the source. I would give the mapping owner the two unmatched keys and ask the credit owner to explain the 0.50 separately. Neither team needs to wait for the other to start.</p>

    <h2 id="run-the-check">Reproduce the result</h2>
    <p>From a checkout of <a href="/lab/#reconciliation-as-code">Reconciliation as Code</a> with the CLI installed, run the same specification twice if you want to compare a correction. Keep each run in a separate directory.</p>
    <pre><code>rac validate examples/customer-migration/reconciliation.yaml
rac run examples/customer-migration/reconciliation.yaml --evidence build/before.json --report build/before.md</code></pre>
    <p>Expect exit code <code>1</code>. The row count passes. Coverage, the credit limit and its control total fail. The name check is a warning. The toolkit quick run uses <code>--no-fail-on-diff</code> so you can inspect the report even when controls fail. Read the evidence status before using the result in a decision.</p>

    <h2 id="changed-keys">What if two old customers became one Business Partner?</h2>
    <p>Change the comparison. Ask for the approved <a href="/atlas/diagnostics/sap-key-mapping-diagnostics/">source-to-target mapping</a>, including source system and object type. Check that each old key resolves to the intended partner. Then compare the required roles and organizational data at their own level. A merge alone tells us nothing about whether two credit limits should be added together.</p>
    <p>Keep the extract identifiers, <a href="/skill-hub/problem-solving-operations/delta-cutoff-control-working-skill/">cutoff</a>, key rule, exception decisions and rerun result together. The <a href="/skill-hub/problem-solving-operations/cutover-hypercare-control-working-skill/">cutover owner</a> needs to know exactly which population the passing run covered.</p>

    <h2 id="sources">Sources and scope</h2>
    <ul>
      {% for source in page.source_links %}
      <li><a href="{{ source.url | escape }}">{{ source.title | escape }}</a></li>
      {% endfor %}
    </ul>
    <p>Agent review on <time datetime="2026-12-12">12 December 2026</time>. {{ page.review_scope | escape }}</p>
  </div>
</article>
