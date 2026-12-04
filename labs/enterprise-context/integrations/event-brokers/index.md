---
layout: default
title: "Kafka vs RabbitMQ — Architecture Decision Guide for SAP and Logistics"
description: "Compare Kafka and RabbitMQ for SAP and logistics integrations, including message routing, acknowledgement, replay and recovery."
permalink: /labs/enterprise-context/integrations/event-brokers/
status: needs_verification
verified: false
robots: noindex,follow
sitemap: false
last_modified_at: 2026-12-03
last_reviewed: 2026-11-22
review_method: "Official Apache Kafka 4.4, RabbitMQ 4.x and SAP Integration Suite product documentation; architectural judgement requires project validation"
content_model: technical_guide
hide_global_cta: true
career_impact: mapped
career_skills:
  - integration-patterns
  - integration-recovery
  - integration-ownership
tags: [kafka, rabbitmq, amqp, sap-event-mesh, integration-architecture, logistics, architecture-decisions]
structured_data:
  type: TechArticle
  primary_topic: sap-integration
semantic_links:
  - type: part_of
    title: "SAP Integration Architecture"
    url: "/labs/enterprise-context/integrations/"
  - type: deep_dive
    title: "Apache Kafka Practical Lab"
    url: "/labs/enterprise-context/integrations/kafka/"
  - type: deep_dive
    title: "RabbitMQ Practical Lab"
    url: "/labs/enterprise-context/integrations/rabbitmq/"
  - type: related_topic
    title: "SAP Integration Operations"
    url: "/labs/enterprise-context/integration-operations/"
source_links:
  - title: "Apache Kafka introduction"
    url: "https://kafka.apache.org/44/getting-started/"
  - title: "RabbitMQ developer documentation"
    url: "https://www.rabbitmq.com/docs"
  - title: "RabbitMQ protocol guide"
    url: "https://www.rabbitmq.com/docs/protocols"
  - title: "SAP Cloud Integration adapter overview"
    url: "https://help.sap.com/docs/cloud-integration/sap-cloud-integration/introduction"
  - title: "SAP Integration Suite RabbitMQ adapter"
    url: "https://help.sap.com/docs/integration-suite/sap-integration-suite/rabbitmq-adapter"
---
<nav class="breadcrumbs" aria-label="Breadcrumb"><ol><li><a href="/">Home</a></li><li><a href="/labs/">Labs</a></li><li><a href="/labs/enterprise-context/">SAP Enterprise</a></li><li><a href="/labs/enterprise-context/integrations/">Integrations</a></li><li aria-current="page">Event Brokers</li></ol></nav>
<div class="research-canvas broker-lab">
<header class="research-canvas__hero lab-intro" data-reveal>
<div class="research-canvas__hero-copy"><h1>Kafka or RabbitMQ for an SAP integration?</h1>
      <p>Replay and work distribution solve different problems. Compare what happens to a delivery event when a consumer falls behind or a processing job fails.</p>
<a class="research-canvas__button" href="#decision-matrix">Compare the behavior <span class="material-symbols-outlined" aria-hidden="true">arrow_downward</span></a></div>
<details class="research-canvas__signal lab-reference"><summary>Decision sequence</summary>
<div class="research-canvas__signal-line"><strong>Meaning</strong><small>Event or command?</small></div>
<div class="research-canvas__signal-line"><strong>Shape</strong><small>Stream or queue?</small></div>
<div class="research-canvas__signal-line"><strong>Failure</strong><small>Retry and replay</small></div>
<div class="research-canvas__signal-line"><strong>Fit</strong><small>SAP integration owner</small></div>
<em>Comparison concerns conventional RabbitMQ queues; RabbitMQ Streams differ.</em></details></header>
<section class="research-canvas__boundary" data-reveal><span class="material-symbols-outlined" aria-hidden="true">compare_arrows</span>
<p><strong>Memory rule:</strong> Kafka is strongest when independent consumers need a retained event history and controlled replay. RabbitMQ queues are often simpler when a producer needs work routed to consumers with acknowledgements and failure queues.</p>
<p><strong>Not a binary choice:</strong> API calls, IDocs, SAP Event Mesh or Advanced Event Mesh, Cloud Integration, scheduled files, and plain database transactions may be a better fit. Streaming is not automatically better architecture.</p></section>
<section class="research-canvas__inventory" id="decision-matrix" data-reveal><header><h2>Kafka logs and RabbitMQ queues</h2><p>Use the matrix to decide which behavior you need. The table focuses on Kafka's event-log model and RabbitMQ's conventional queue model.</p></header>
<div class="table-scroll study-table study-table--compact"><table class="study-table__table"><thead><tr><th scope="col">Design dimension</th><th scope="col">Apache Kafka</th><th scope="col">RabbitMQ queues</th></tr></thead><tbody>
<tr><th scope="row">Primary model</th><td>Append records to partitioned logs</td><td>Route messages into queues for delivery</td></tr>
<tr><th scope="row">Typical question</th><td>“What happened, and who else wants to read it?”</td><td>“Who should perform this task?”</td></tr>
<tr><th scope="row">Reading</th><td>Consumers manage positions (offsets) in retained logs</td><td>Consumers receive and acknowledge deliveries</td></tr>
<tr><th scope="row">Subscribers</th><td>Each consumer group reads at its own pace</td><td>Bind one queue per subscriber to give each its own copy</td></tr>
<tr><th scope="row">Work sharing</th><td>Consumers share topic partitions inside one group</td><td>Multiple consumers compete for deliveries from one queue</td></tr>
<tr><th scope="row">Replay</th><td>A natural feature within configured retention limits</td><td>Not the usual queue model; consider RabbitMQ Streams or a separate event archive</td></tr>
<tr><th scope="row">Ordering</th><td>Within a partition; key and consumer behavior matter</td><td>Queue ordering and effective processing order depend on concurrency, priority, requeues and topology</td></tr>
<tr><th scope="row">Failed processing</th><td>Retries, error streams, pause/seek and offset handling are designed by the application</td><td>Acks, negative acks, dead-letter exchange and queue policies support recovery</td></tr>
<tr><th scope="row">Scaling constraint</th><td>Partition count, broker capacity, client throughput and group rebalance</td><td>Queue type, number of consumers, prefetch, routing and broker capacity</td></tr>
<tr><th scope="row">Operations and cost</th><td>Storage/retention, partitions, replication, lag and schema governance</td><td>Queue length, message age, consumers, DLQ, publisher confirms and queue replication</td></tr>
</tbody></table></div>
<p><strong>Scope warning:</strong> RabbitMQ Streams also offer retained, replayable data. That feature makes RabbitMQ broader than this simple comparison. Kafka and RabbitMQ are not the same class of platform in every deployment or protocol mode.</p></section>
<section class="research-canvas__inventory" id="cases" data-reveal><header><h2>Four integration cases</h2><p>These are synthetic decision cases, not claims about a particular customer landscape.</p></header>
<div class="ecg-decision-columns">
<div><h3>Shipment visibility for many consumers</h3><p>External tracking, BI and an anomaly detector must independently consume status history. New services may rebuild state from past events. <strong>Prefer Kafka</strong> if retained replay and consumer independence justify the platform. Confirm the SAP event source first.</p></div>
<div><h3>Render an ASN document in background</h3><p>One worker processes each job; failures need retry and DLQ, without a historical stream requirement. <strong>Prefer a work queue such as RabbitMQ</strong> if a broker is needed, or a simpler managed job service if one already exists.</p></div>
<div><h3>Create a customer in S/4HANA</h3><p>The caller needs a clear application result, duplicate protection and authority checks. <strong>Start with a released API or established SAP integration pattern</strong>, not a broker solely because “asynchronous” sounds modern. An async queue may still mediate load if business acceptance is asynchronous.</p></div>
<div><h3>Distribute Business Partner changes</h3><p>First examine the supported S/4HANA/MDG replication path, filtering and receivers. DRF, APIs, IDocs and event services may apply by scenario. <strong>Do not substitute Kafka for source-side business ownership</strong>; a broker transports the contract, not master-data governance.</p></div></div>
<p><strong>Critical question:</strong> what does the producer consider success? Accepted for delivery, processed by a consumer, or committed as a business object? Define these separately in the interface contract.</p></section>
<section class="research-canvas__inventory" id="sap-landscape" data-reveal><header><h2>Where SAP Integration Suite fits</h2><p>Treat products as layers of the architecture, not synonyms.</p></header>
<div class="research-route-list">
<a href="/labs/enterprise-context/integrations/"><span>SAP</span><strong>S/4HANA source or receiver</strong><small>Owns business rules, released APIs and available events. Edition, release, configuration and data determine what can be emitted or changed.</small><i class="material-symbols-outlined" aria-hidden="true">hub</i></a>
<a href="/labs/enterprise-context/integrations/api-management/"><span>API</span><strong>API Management</strong><small>Controls published APIs, authentication, quotas and visibility. It does not replace a broker or business processing.</small><i class="material-symbols-outlined" aria-hidden="true">settings_ethernet</i></a>
<a href="/labs/enterprise-context/integrations/"><span>INT</span><strong>SAP Cloud Integration</strong><small>Routes and transforms payloads, applies mappings and handles connectivity. Kafka and RabbitMQ adapters have documented feature and tenant boundaries.</small><i class="material-symbols-outlined" aria-hidden="true">settings_input_component</i></a>
<a href="/labs/enterprise-context/integrations/"><span>EVT</span><strong>SAP Event Mesh / Advanced Event Mesh</strong><small>Related SAP event-messaging offerings; compare their own capabilities, scope, plans, protocols and operations rather than assuming a one-to-one replacement.</small><i class="material-symbols-outlined" aria-hidden="true">hub</i></a></div>
<p><strong>Example flow — events:</strong> released SAP event / API → supported integration route → Kafka topic → tracking group + analytics group. <strong>Example flow — work:</strong> SAP-released message → Cloud Integration → RabbitMQ exchange → ASN worker queue → file status callback. These are designs to validate, not default SAP configuration.</p></section>
<section class="research-canvas__inventory" id="worksheet" data-reveal><header><h2>Seven questions before you choose a broker</h2><p>Write the answers before the architecture diagram.</p></header>
<ol>
<li><strong>Business meaning:</strong> is the payload a fact that occurred, a command to do work, or an application response?</li>
<li><strong>Consumers:</strong> how many systems need it now, and will new independent consumers arrive later?</li>
<li><strong>History:</strong> must a new consumer replay days or months of events? What is the retention and legal/privacy boundary?</li>
<li><strong>Ordering:</strong> is strict per-business-object order necessary? Which key identifies that object? How is stale data rejected?</li>
<li><strong>Delivery semantics:</strong> may duplicates occur? What event/message ID enables idempotency? What is the final commit point?</li>
<li><strong>Operations:</strong> who monitors consumer lag or queue age, investigates DLQ records, replays messages, and reconciles application state?</li>
<li><strong>Economics:</strong> do the business value and reuse justify an additional platform, security model, operations team and runtime cost?</li></ol>
<p><strong>Decision record:</strong> “Given requirement X, choose Y because of A/B. Accept trade-off C. Revisit this choice when condition D changes.” This is more defensible than “Kafka scales better.”</p></section>
<section class="research-canvas__inventory" id="acceptance" data-reveal><header><h2>Broker failure and recovery tests</h2><p>A broker demo is not an end-to-end acceptance test.</p></header>
<div class="table-scroll study-table study-table--compact"><table class="study-table__table"><thead><tr><th scope="col">Test</th><th scope="col">Pass condition</th><th scope="col">Owner / evidence</th></tr></thead><tbody>
<tr><th scope="row">Producer timeout or unavailable broker</th><td>No silent loss; event is retried or recovered through a defined source mechanism</td><td>Source + integration owner; source log/outbox and publish result</td></tr>
<tr><th scope="row">Consumer crashes before commit</th><td>Redelivery is safe; external action remains idempotent</td><td>Consumer owner; event ID and target state</td></tr>
<tr><th scope="row">Invalid schema or unexpected value</th><td>Record is quarantined with cause, alert and recovery procedure</td><td>Contract owner; error payload metadata without secrets</td></tr>
<tr><th scope="row">Message backlog rises</th><td>Meaningful thresholds detect delayed business outcomes</td><td>Operations; lag or queue age and SLA</td></tr>
<tr><th scope="row">Replay or manual requeue</th><td>Recovered events are traceable and do not duplicate business effects</td><td>Recovery owner; reconciliation of source and target</td></tr>
<tr><th scope="row">Schema change</th><td>Old and new consumers behave as agreed under a compatibility policy</td><td>Producer + consumer owners; contract tests</td></tr>
</tbody></table></div>
<p><strong>Red flag:</strong> “We have exactly-once delivery because Kafka / RabbitMQ supports it.” The full chain may still be at-least-once. Validate source transaction, publish confirmation, offsets/acks, receiver commit and retry together.</p></section>
<section class="research-canvas__inventory" id="practice" data-reveal><header><h2>Try both brokers</h2><p>Run the two exercises with the same synthetic delivery reference and compare their outcomes.</p></header>
<div class="research-route-list">
<a href="/labs/enterprise-context/integrations/kafka/"><strong>Kafka — Publish, consume and replay</strong><small>Start Kafka 4.4, create three partitions, send keyed delivery events and read them from two consumer groups.</small></a>
<a href="/labs/enterprise-context/integrations/rabbitmq/"><strong>RabbitMQ — Route, acknowledge and dead-letter</strong><small>Start RabbitMQ 4.x, publish through a topic exchange, consume one queue and inspect a deliberately rejected message.</small></a></div>
<h3>Explain the trade-off</h3>
<p><strong>30-second version:</strong> “I would use Kafka when we need a retained event history with several independent consumers. RabbitMQ queues are a good option when workers need tasks routed, acknowledged and retried. For SAP, I would first confirm the released interface and ownership of the business process. Then I would design idempotency, monitoring and recovery. The broker alone does not guarantee business success.”</p>
<p><strong>Follow-up interview case:</strong> The tracking team wants Kafka, but the actual requirement is to generate one PDF per delivery and notify SAP when it is ready. Defend either choice using expected traffic, replay, failure recovery, operating cost, and existing platform investments.</p></section>
<section class="research-canvas__inventory" id="sources" data-reveal><header><h2>Sources and version scope</h2><p>The matrix is an authored design comparison, not a vendor benchmark. Actual performance, price, availability and product support depend on the deployment.</p></header>
<ul><li><a href="https://kafka.apache.org/44/getting-started/" target="_blank" rel="noopener">Apache Kafka 4.4 documentation</a> and <a href="https://kafka.apache.org/44/getting-started/quickstart/" target="_blank" rel="noopener">quickstart</a>.</li>
<li><a href="https://www.rabbitmq.com/docs" target="_blank" rel="noopener">RabbitMQ 4.4 documentation</a>, <a href="https://www.rabbitmq.com/docs/protocols" target="_blank" rel="noopener">protocols</a>, and <a href="https://www.rabbitmq.com/docs/confirms" target="_blank" rel="noopener">acknowledgements</a>.</li>
<li><a href="https://help.sap.com/docs/cloud-integration/sap-cloud-integration/introduction" target="_blank" rel="noopener">SAP Cloud Integration adapter overview</a> and <a href="https://help.sap.com/docs/integration-suite/sap-integration-suite/rabbitmq-adapter" target="_blank" rel="noopener">RabbitMQ adapter</a>.</li>
<li><a href="/labs/enterprise-context/integrations/">Existing SAP Integration Architecture</a> for SAP Event Mesh, Advanced Event Mesh, IDocs, DRF and other patterns.</li></ul>
<p>Checked against official documentation on 22 November 2026. The examples are synthetic and not proof of a live SAP implementation. Human and hands-on verification pending.</p></section>
<div class="research-canvas__support" data-reveal><p><a href="/labs/enterprise-context/integrations/">Integration Architecture</a> · <a href="/labs/enterprise-context/integration-operations/">Integration Operations</a></p></div></div>
