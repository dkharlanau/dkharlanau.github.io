---
topics: ["problem-solving-operations", "batch-queue-troubleshooting"]
author: "Dzmitryi Kharlanau"
layout: default
title: "Batch & Queue Troubleshooting — Working Skill"
description: "A cross-domain method for diagnosing scheduled jobs, queues, asynchronous workers, retries, stuck messages, duplicate processing, and delayed execution."
permalink: /skill-hub/problem-solving-operations/batch-queue-troubleshooting-working-skill/
last_modified_at: 2026-12-13
last_reviewed: 2026-12-13
review_method: agent_source_review
status: reviewed
verified: true
robots: index,follow
sitemap: true
---

<nav class="breadcrumbs" aria-label="Breadcrumb"><ol><li><a href="/">Home</a></li><li><a href="/skill-hub/">Skill Hub</a></li><li><a href="/skill-hub/problem-solving-operations/">Problem Solving &amp; Operations</a></li><li aria-current="page">Batch &amp; Queue Troubleshooting</li></ol></nav>

<article class="section note-detail atlas-page">
<p class="eyebrow">Working skill / Asynchronous operations</p>
<h1>Batch &amp; Queue Troubleshooting</h1>
<p class="lead">Scheduled and asynchronous processing creates distance between cause and symptom. Diagnose the flow as states: created, eligible, scheduled, picked up, processed, retried, completed, failed, or dead-lettered.</p>
<p>These are diagnostic categories, not a universal queue lifecycle. A scheduled job may have no message or dead-letter queue, and acknowledgement, ordering, timeout, and retry semantics depend on the product and configuration.</p>

<h2>Use when</h2>
<ul>
<li>A scheduled job did not run, failed, or finished without the expected business result.</li>
<li>A queue grows, messages remain pending, or processing is delayed.</li>
<li>Retries create duplicate work or the same item fails repeatedly.</li>
<li>One worker, partition, business object, or time window behaves differently from the rest.</li>
</ul>

<h2>Required inputs and constraints</h2>
<ul>
<li>Job, queue, worker, topic, subscription, or process identity.</li>
<li>Expected schedule or trigger and expected processing result.</li>
<li>Timestamp, failing item or correlation ID, and current processing state.</li>
<li>Execution logs, retry history, dependency health, and recent changes when available.</li>
<li>Known retry, timeout, ordering, idempotency, and dead-letter rules.</li>
</ul>

<h2>Workflow</h2>
<ol>
<li><strong>Define the unit of work.</strong> State what item should move and what successful completion means.</li>
<li><strong>Map the lifecycle.</strong> Write the states from creation to completion and identify the expected transition for the failing item.</li>
<li><strong>Check creation and eligibility.</strong> Confirm the item exists and meets the conditions to be scheduled or queued.</li>
<li><strong>Check scheduling or enqueue.</strong> Verify trigger time, event, scheduler, routing key, partition, priority, or queue destination.</li>
<li><strong>Check pickup.</strong> Confirm a worker or job instance received the item. If not, inspect capacity, locks, paused consumers, subscriptions, and routing.</li>
<li><strong>Check execution.</strong> Capture the first error, timeout, dependency failure, validation failure, or business exception.</li>
<li><strong>Check retry behavior.</strong> Record retry count, delay, backoff, poison-message handling, and whether retry is safe.</li>
<li><strong>Check ordering and locks.</strong> Look for blocked predecessors, locks, serialization, partition hotspots, or one long-running item.</li>
<li><strong>Check completion and acknowledgement.</strong> A process may finish business work but fail to acknowledge, commit, update status, or emit the next event.</li>
<li><strong>Compare a healthy item.</strong> Compare lifecycle timestamps and state transitions, not only final status.</li>
<li><strong>Recover safely.</strong> Reprocess only after duplicate and side-effect risk is understood.</li>
<li><strong>Validate throughput.</strong> Confirm the failed item, backlog trend, new items, and downstream result.</li>
</ol>

<h2>Decision rules</h2>
<ul>
<li>If the expected item is absent, verify the identifier and observation window, then inspect creation and routing before assuming that a consumer failed.</li>
<li>If items are queued but never picked up, inspect consumer availability, routing, capacity, and locks before application logic.</li>
<li>If one item repeatedly blocks others, isolate poison-message or ordering behavior before increasing capacity.</li>
<li>Do not mass-retry messages until idempotency and duplicate side effects are understood.</li>
<li>If backlog grows while throughput is stable, compare arrival rate with processing capacity before treating individual errors as the main cause.</li>
<li>If processing completes but downstream state is missing, inspect commit, acknowledgement, event publication, or next-step handoff.</li>
</ul>

<h2>Example: the order was created twice</h2>
<p>In a fictional order integration, a worker receives a message, creates an order in the target, and then loses connectivity before the queue acknowledges completion. The message is delivered again. The queue's redelivery alone does not show whether a second order was created: compare the business key, target-side transaction record, timestamps, and delivery attempts first.</p>
<p>If the first order exists, follow the approved duplicate-handling procedure and check whether the consumer can safely recognise the same business operation. If the outcome is uncertain, reconcile with the target owner before replay. A transport-level delivery guarantee does not by itself prove that an external business side effect occurred exactly once.</p>

<h2>Read backlog alongside arrival and completion rates</h2>
<p>Compare the same time window and unit of work: incoming items, successfully completed items, oldest pending age, retries, and items diverted for investigation. A rising backlog can mean arrivals exceed completions even if workers are healthy; a small backlog with an old item can point to a stuck exception. Counters may count attempts rather than unique business operations, so check the platform's metric definitions before drawing a conclusion.</p>

<h2>Output</h2>
<p>Produce a <strong>Batch &amp; Queue Troubleshooting Record</strong> with unit of work, expected lifecycle, current state, timestamps, backlog, first failed transition, retry and idempotency rules, dependencies, recovery action, and throughput validation.</p>

<h2>Quality gates</h2>
<ul>
<li>The lifecycle and current state are explicit.</li>
<li>The first failed transition is identified or missing evidence is listed.</li>
<li>Retry history is captured before manual replay.</li>
<li>Duplicate, ordering, and idempotency risks are considered.</li>
<li>Recovery validates both the item and the queue or job health.</li>
<li>Backlog and throughput are measured when delay is the symptom.</li>
</ul>

<h2>Related skills</h2>
<ul>
<li><a href="/skill-hub/problem-solving-operations/evidence-driven-troubleshooting-working-skill/">Evidence-Driven Troubleshooting</a></li>
<li><a href="/skill-hub/problem-solving-operations/api-contract-troubleshooting-working-skill/">API Contract Troubleshooting</a></li>
<li><a href="/skill-hub/integration-architecture/integration-observability-working-skill/">Integration Observability</a></li>
<li><a href="/atlas/diagnostics/sap-btp-cloud-integration-diagnostics/">SAP Cloud Integration: completed flow, missing document</a></li>
<li><a href="/skill-hub/problem-solving-operations/procedure-design-working-skill/">Procedure / Runbook Design</a></li>
</ul>
<h2>Platform references</h2>
<p>For concrete examples of platform-specific behaviour, see <a href="https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-visibility-timeout.html">Amazon SQS visibility timeouts</a> and <a href="https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-available-cloudwatch-metrics.html">SQS metric definitions</a>. Google Cloud documents the scope of <a href="https://docs.cloud.google.com/pubsub/docs/exactly-once-delivery">Pub/Sub exactly-once delivery</a> and distinguishes redelivery from duplicate publishing. Use the documentation for the actual broker and consumer in your incident.</p>
</article>
