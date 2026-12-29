---
topics: ["problem-solving-operations", "delta-cutoff-control"]
author: Dzmitryi Kharlanau
layout: default
title: "Why a delta load can miss a late commit"
description: "Trace a row that falls between two successful delta loads. Test a timestamp watermark, handle a late commit and decide when a replay is safe."
permalink: /skill-hub/problem-solving-operations/delta-cutoff-control-working-skill/
last_modified_at: 2026-12-12
last_reviewed: 2026-12-12
status: reviewed
verified: true
review_method: agent_source_review
review_scope: "The example follows the documented PostgreSQL timestamp and Read Committed rules. SAP extractors and other databases can use different delta mechanisms."
robots: index,follow
sitemap: true
search_intent: "Why can an incremental load miss a committed row even with adjacent timestamp windows?"
structured_data:
  type: TechArticle
teaches: "Separate event time from commit visibility and choose a replay boundary."
related:
  - /skill-hub/problem-solving-operations/data-reconciliation-working-skill/
  - /skill-hub/problem-solving-operations/cutover-hypercare-control-working-skill/
source_links:
  - title: "PostgreSQL transaction isolation and Read Committed visibility"
    url: https://www.postgresql.org/docs/current/transaction-iso.html
  - title: "PostgreSQL date and time functions, including CURRENT_TIMESTAMP"
    url: https://www.postgresql.org/docs/current/functions-datetime.html
inline_provenance: true
# ai-discovery-managed:start
primary_topic: "sap-integration"
ai_sidecar: "/ai/pages/skill-hub--problem-solving-operations--delta-cutoff-control-working-skill.json"
semantic_links:
  - type: "related_topic"
    title: "SAP migration reconciliation when row counts match"
    url: "/skill-hub/problem-solving-operations/data-reconciliation-working-skill/"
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
    <li aria-current="page">Delta loads and cutoffs</li>
  </ol>
</nav>

<article class="section note-detail atlas-page">
  <header class="note-header">
    <p class="eyebrow">Working skill · <a rel="author" href="/about/">Dzmitryi Kharlanau</a></p>
    <h1>Why a delta load can miss a late commit</h1>
    <p class="note-subtitle">Adjacent time windows can miss a row if the timestamp used for selection is older than the moment the row becomes visible. Check how the source assigns that timestamp before you advance the watermark.</p>
  </header>

  <div class="note-body">
    <h2 id="missing-change">Where did the change at 09:59 go?</h2>
    <p>Assume a custom integration feeds customer changes into SAP. The staging database is PostgreSQL. A source transaction writes <code>changed_at = CURRENT_TIMESTAMP</code>. A separate connection reads committed changes. All times below are UTC.</p>
    <ol>
      <li><strong>09:59</strong> — The source transaction begins and changes a customer. PostgreSQL uses the transaction start time for <code>CURRENT_TIMESTAMP</code>.</li>
      <li><strong>10:00</strong> — The extractor reads rows with <code>changed_at &gt;= 09:00</code> and <code>changed_at &lt; 10:00</code>. The transaction is still open. Under Read Committed an ordinary SELECT cannot see its change.</li>
      <li><strong>10:02</strong> — The transaction commits. The stored timestamp is still 09:59.</li>
      <li><strong>11:00</strong> — The next run starts its selection at 10:00. The change is now visible and already too old for the filter.</li>
    </ol>
    <p>Both jobs can finish successfully. Every extracted row can reach SAP. Even the source-to-target reconciliation can pass if it starts from the two files. The customer never made it into either file.</p>
    <p>I would ask for one more comparison. Read the current source version for that customer independently of the delta filter. Which version did the receiver apply? That question moves the investigation back to the extraction boundary.</p>

    <h2 id="watermark">Which watermark would I trust?</h2>
    <p>First check whether the source supplies a durable change cursor with documented commit visibility, ordering, retention and restart rules. Record its position with the last accepted batch. A larger document number alone gives me no assurance about commit order.</p>
    <p>Where only timestamps are available, replay an overlap that covers the agreed delay and reconcile older changes independently. A five-minute lookback catches the example above. A transaction starting at 09:54 and committing at 10:02 still escapes it. Without a reliable upper bound, an overlap reduces risk while a periodic comparison detects what remains.</p>
    <p>Changing the end condition to “less than or equal” only changes who selects a row stamped exactly 10:00. It cannot recover the invisible 09:59 change.</p>

    <h2 id="replay">What happens if the receiver already applied the change?</h2>
    <p>Suppose SAP accepted version 7, the acknowledgement was lost and version 8 has since arrived. A replay of version 7 must leave version 8 intact. For a current-state feed I would check the object key, the source version and the target’s update rule. For a posting, use a stable operation reference and verify the posted document before retrying. A second posting can have a real financial effect.</p>
    <p>For each run, keep the previous accepted position, proposed next position, selection rule, time zone, extracted keys, applied versions, rejects and replay outcome. Track the position read separately from the position accepted. Advance the latter only after required checks pass or unresolved work is durably recorded for recovery under the agreed policy.</p>

    <h2 id="last-delta">The last delta before cutover</h2>
    <p>At the freeze, ask who can still commit an earlier transaction. Let the source owner account for open work and queued updates. Then take an independent snapshot or a supported final change position, <a href="/skill-hub/problem-solving-operations/data-reconciliation-working-skill/">reconcile the customer keys and values</a> and retain the result for the <a href="/skill-hub/problem-solving-operations/cutover-hypercare-control-working-skill/">interface release decision</a>.</p>
    <p>With a standard SAP extractor, check the actual provider’s delta and recovery contract before adapting this design. The PostgreSQL example explains one failure mechanism in a custom feed.</p>

    <h2 id="working-record">Delta control record</h2>
    <pre><code>Flow and source owner
Business cutoff and open transactions
Selection field, precision and time zone
Inclusive start and exclusive end
Accepted position before the run
Read position and proposed next position
Late arrivals and replay key
Extracted / applied / rejected / still pending
Independent reconciliation and exception owner
Decision, accepted position and recovery point</code></pre>

    <h2 id="sources">Sources and scope</h2>
    <ul>
      {% for source in page.source_links %}
      <li><a href="{{ source.url | escape }}">{{ source.title | escape }}</a></li>
      {% endfor %}
    </ul>
    <p>Agent review on <time datetime="2026-12-12">12 December 2026</time>. {{ page.review_scope | escape }}</p>
  </div>
</article>
