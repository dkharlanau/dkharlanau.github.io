---
topics: ["problem-solving-operations", "cutover-hypercare-control"]
author: Dzmitryi Kharlanau
layout: default
title: "SAP cutover checks before reopening an interface"
description: "Decide when to reopen an SAP interface after a customer load. Compare a missing run with a passing one, then check the first order through hypercare."
permalink: /skill-hub/problem-solving-operations/cutover-hypercare-control-working-skill/
last_modified_at: 2026-12-12
last_reviewed: 2026-12-12
status: reviewed
verified: true
review_method: agent_source_review
review_scope: "Both outcomes were reproduced with the synthetic Cutover Graph plan. The order, queues and handover below are an illustrative operating procedure."
robots: index,follow
sitemap: true
search_intent: "When can an SAP interface reopen after a migration cutover?"
structured_data:
  type: TechArticle
teaches: "Verify the run behind a checkpoint and define a business test for reopening."
related:
  - /skill-hub/problem-solving-operations/delta-cutoff-control-working-skill/
  - /skill-hub/problem-solving-operations/data-reconciliation-working-skill/
source_links:
  - title: "Customer checkpoint, dependencies and approvals"
    url: https://github.com/dkharlanau/cutover-graph/blob/10d5036f9b5d5f6ab41224ba82506741ece81fb5/examples/checkpoint-cutover.json
  - title: "Synthetic reconciliation run and observation time"
    url: https://github.com/dkharlanau/cutover-graph/blob/10d5036f9b5d5f6ab41224ba82506741ece81fb5/examples/external-evidence/passed-reconciliation.json
  - title: "Cutover Graph rehearsal and expected results"
    url: https://github.com/dkharlanau/cutover-graph#rehearse-the-customer-cutover
inline_provenance: true
# ai-discovery-managed:start
primary_topic: "sap-data-migration"
ai_sidecar: "/ai/pages/skill-hub--problem-solving-operations--cutover-hypercare-control-working-skill.json"
semantic_links:
  - type: "related_topic"
    title: "Why a delta load can miss a late commit"
    url: "/skill-hub/problem-solving-operations/delta-cutoff-control-working-skill/"
  - type: "related_topic"
    title: "SAP migration reconciliation when row counts match"
    url: "/skill-hub/problem-solving-operations/data-reconciliation-working-skill/"
# ai-discovery-managed:end
---
<nav class="breadcrumbs" aria-label="Breadcrumb">
  <ol>
    <li><a href="/">Home</a></li>
    <li><a href="/machine/">Machine</a></li>
    <li><a href="/skill-hub/">Skill Hub</a></li>
    <li><a href="/skill-hub/problem-solving-operations/">Problem Solving &amp; Operations</a></li>
    <li aria-current="page">Cutover and hypercare</li>
  </ol>
</nav>

<article class="section note-detail atlas-page">
  <header class="note-header">
    <p class="eyebrow">Working skill · <a rel="author" href="/about/">Dzmitryi Kharlanau</a></p>
    <h1>SAP cutover checks before reopening an interface</h1>
    <p class="note-subtitle">Keep the interface on hold until the team can tie the reconciliation result to the final load, account for queued changes and name the person authorized to release it. Then follow one controlled transaction through the receiving process.</p>
  </header>

  <div class="note-body">
    <h2 id="which-run">“Reconciliation passed.” Which run?</h2>
    <p>Imagine a customer migration. At 23:05 the business owner approves the result. A minute later the data lead signs off. The next line in the plan says <code>open-interfaces</code>.</p>
    <p>I would ask the data lead to open the result behind that line. In the <a href="/lab/#cutover-graph">Cutover Graph</a> example, the approvals are dated 30 August. The referenced reconciliation was generated on 26 August.</p>
    <p>Four days may be fine for a frozen population. Four minutes may be too long if the source still accepts changes. I need the extract identifier and the <a href="/skill-hub/problem-solving-operations/delta-cutoff-control-working-skill/">last accepted delta</a> to decide which situation we have.</p>

    <h2 id="rehearsal">Run the same checkpoint twice</h2>
    <p>The <a href="{{ page.source_links[2].url }}">synthetic rehearsal</a> starts with a snapshot taken while reconciliation is running. The later plan marks it done. Both approvals and the reference to the run are present in both tests.</p>
    <ol>
      <li><strong>Leave the run out of the registry.</strong> The plan alone would release <code>open-interfaces</code>. The verified report shows <code>readiness_hold</code>. Only the load is complete. The interface has an unresolved dependency.</li>
      <li><strong>Supply the matching passing run.</strong> The report moves to <code>planned_execution</code>. Two of three tasks are complete and the interface is eligible to start. Nothing has been opened.</li>
    </ol>
    <p>The reference answers “Which result did we look at?” The digest lets us compare the file with a retained copy. Neither answers “Did somebody change the customer after that extract?” A report can render successfully during a hold. Read its mode and the list of executable tasks.</p>

    <h2 id="release-record">What I would put in the cutover log</h2>
    <ul>
      <li><strong>Data lead.</strong> Record the final source position, target load ID and <a href="/skill-hub/problem-solving-operations/data-reconciliation-working-skill/">key and value reconciliation</a>. List unresolved customers, the owner of each exception and the transactions they can affect.</li>
      <li><strong>Integration owner.</strong> Account for messages already sent, acknowledged, waiting and rejected. Identify the last accepted order reference and the first queued one. Check how a duplicate is recognized before replay.</li>
      <li><strong>Release owner.</strong> Record the decision, time, permitted scope and stop condition. Agree who can pause inbound traffic and what happens to documents already posted. Closing a connection leaves those documents in place.</li>
    </ul>
    <p>If the affected customers can be isolated reliably, the business owner may consider a limited release. If the queue cannot separate them, I would hold that flow. A list of exceptions in a spreadsheet cannot enforce a routing rule.</p>

    <h2 id="first-order">The first order is a better test than an empty queue</h2>
    <p>For an approved test order, trace the external reference to one SAP order, the intended customer and the expected items. If the flow includes warehouse execution, check the downstream acknowledgement as well. A drained queue with a rejected warehouse request is still a <a href="/blog/why-green-interfaces-still-produce-broken-business-processes/">missing business result</a>.</p>
    <p>Change one condition. The order exists in SAP but the sender timed out. Pause that replay and look up the existing document by its external reference. Sending the same order again is exactly the action that could create a second one.</p>

    <h2 id="hypercare">When can hypercare end?</h2>
    <p>One order proves one path. During the agreed observation period, reconcile eligible orders by channel against accepted, rejected and still-pending references. Check the oldest pending order, repeat failures and duplicate postings through a representative peak and the next scheduled batch. Agree thresholds before release.</p>
    <p>I would hand over when normal support can explain the remaining backlog, find the owner of each material exception and demonstrate the recovery procedure. If the same correction still depends on a person from the migration team, keep that issue open with an owner and a due date.</p>

    <h2 id="sources">Sources and scope</h2>
    <ul>
      {% for source in page.source_links %}
      <li><a href="{{ source.url | escape }}">{{ source.title | escape }}</a></li>
      {% endfor %}
    </ul>
    <p>Agent review on <time datetime="2026-12-12">12 December 2026</time>. {{ page.review_scope | escape }}</p>
  </div>
</article>
