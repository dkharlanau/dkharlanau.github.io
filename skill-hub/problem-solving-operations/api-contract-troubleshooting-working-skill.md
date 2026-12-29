---
topics: ["problem-solving-operations", "api-contract-troubleshooting"]
author: "Dzmitryi Kharlanau"
layout: default
title: "API Contract Troubleshooting — Working Skill"
description: "Trace an API failure from the caller to the provider. Check request context, authentication, routing, schema and the first broken expectation."
permalink: /skill-hub/problem-solving-operations/api-contract-troubleshooting-working-skill/
last_modified_at: 2026-12-13
last_reviewed: 2026-12-13
review_method: agent_source_review
status: reviewed
verified: true
robots: index,follow
sitemap: true
---

<nav class="breadcrumbs" aria-label="Breadcrumb"><ol><li><a href="/">Home</a></li><li><a href="/skill-hub/">Skill Hub</a></li><li><a href="/skill-hub/problem-solving-operations/">Problem Solving &amp; Operations</a></li><li aria-current="page">API Contract Troubleshooting</li></ol></nav>

<article class="section note-detail atlas-page">
<p class="eyebrow">Working skill / Integration diagnostics</p>
<h1>API Contract Troubleshooting</h1>
<p class="lead">An API issue is rarely solved by staring at the final error. Trace the request from caller to provider and check where the shared contract first stops being true.</p>

<h2>Use when</h2>
<ul>
<li>An API returns 4xx, 5xx, an unexpected payload, or no useful response.</li>
<li>A consumer says an endpoint "stopped working" after a release or mapping change.</li>
<li>The same request works for one caller, environment, object, or version but not another.</li>
<li>Messages are accepted but downstream business processing is wrong.</li>
</ul>

<h2>Required inputs</h2>
<ul>
<li>Caller, provider, environment, endpoint, method, and approximate timestamp.</li>
<li>A sanitized failing request and response.</li>
<li>Expected contract: required headers, parameters, schema, version, and business meaning.</li>
<li>Correlation or trace identifier when available.</li>
<li>A known-good request or consumer for comparison when possible.</li>
</ul>

<h2>Workflow</h2>
<ol>
<li><strong>Define the expected exchange.</strong> State what the caller sends, what the provider should do, and what success means.</li>
<li><strong>Capture the failure safely.</strong> Record the method, path, status, time and correlation ID, plus only the headers or payload fields needed to diagnose it. Exclude credentials, session data and sensitive content; handle retained evidence under the applicable access and retention rules.</li>
<li><strong>Classify the boundary.</strong> Separate client construction, identity, routing, transport, contract validation, provider logic, downstream dependency, and consumer handling.</li>
<li><strong>Check request construction.</strong> Validate method, path, query values, content type, encoding, mandatory headers, and body structure.</li>
<li><strong>Check identity and authorization.</strong> Determine whether the identity was accepted and whether it can perform the requested operation.</li>
<li><strong>Check routing and version.</strong> Verify host, environment, API version, gateway route, proxy rules, and service target.</li>
<li><strong>Check the schema contract.</strong> Compare required and optional fields, data types, enum values, cardinality, nullability, and backward compatibility.</li>
<li><strong>Check business semantics.</strong> A technically valid payload can still violate a business rule, lifecycle rule, ownership rule, or reference-data rule.</li>
<li><strong>Check downstream dependencies.</strong> If the provider accepted the request, trace database, queue, workflow, another API, or business application calls.</li>
<li><strong>Check consumer interpretation.</strong> Confirm the caller handles status codes, empty results, pagination, retries, asynchronous responses, and optional fields correctly.</li>
<li><strong>Compare with known-good evidence.</strong> Change one dimension at a time: caller, identity, payload, environment, version, or business object.</li>
<li><strong>Validate the correction.</strong> Use an approved safe test or existing evidence to check the technical response and business result. Assess side effects before repeating a real request.</li>
</ol>

<h2>Decision rules</h2>
<ul>
<li>Under HTTP semantics, 401 indicates missing or invalid credentials and 403 indicates refusal. A 403 alone does not prove the server established the caller's identity; check the actual gateway and provider evidence.</li>
<li>Do not blame the provider for a 400-class validation failure until the request is checked against the actual contract.</li>
<li>A 200 response is not proof of business success. Validate the intended state change or returned business data.</li>
<li>If only one API version fails, compare the contracts before changing runtime configuration.</li>
<li>If retries can create duplicate side effects, stop automated replay until idempotency behavior is known.</li>
<li>If the provider accepted the request but the result is missing later, switch from API contract troubleshooting to end-to-end flow tracing.</li>
</ul>

<h2>Example: accepted but not completed</h2>
<p>A fictional order API returns HTTP 202 and a tracking identifier. The caller reports success immediately, but the order never appears in the target. Under HTTP semantics, 202 means the request was accepted for processing, not that processing finished. Use the provider's documented status mechanism and the identifier to check the later outcome; a missing status record is an evidence gap until routing, retention, and identifier mapping are checked.</p>
<p>If the downstream process rejected a valid request because a product code was unknown, distinguish that business-data issue from the original transport response. Before submitting again, determine whether an order was already created and what the API promises about idempotency. Use a safe test where possible and confirm the final business state.</p>

<h2>Output</h2>
<p>Produce an <strong>API Contract Troubleshooting Record</strong> with exchange identity, expected contract, failing evidence, boundary classification, hypotheses, checks, first broken contract, action, risk, and validation.</p>

<h2>Quality gates</h2>
<ul>
<li>The failing request and response are captured without secrets.</li>
<li>The expected contract is explicit rather than inferred from memory.</li>
<li>Transport, identity, schema, business semantics, and downstream processing are separated.</li>
<li>The first failing boundary is identified or remaining unknowns are stated.</li>
<li>Retries and side effects are considered before replay.</li>
<li>Validation proves the business result, not only the HTTP response.</li>
</ul>

<h2>Related skills</h2>
<ul>
<li><a href="/skill-hub/problem-solving-operations/evidence-driven-troubleshooting-working-skill/">Evidence-Driven Troubleshooting</a></li>
<li><a href="/skill-hub/problem-solving-operations/authorization-identity-diagnosis-working-skill/">Authorization &amp; Identity Diagnosis</a></li>
<li><a href="/skill-hub/integration-architecture/interface-ownership-working-skill/">Interface Ownership</a></li>
<li><a href="/skill-hub/integration-architecture/integration-observability-working-skill/">Integration Observability</a></li>
<li><a href="/skill-hub/problem-solving-operations/end-to-end-flow-trace-working-skill/">End-to-End Flow Trace</a></li>
<li><a href="/skill-hub/business-analysis/business-rules-discovery-working-skill/">Business Rules Discovery</a></li>
</ul>
<h2>References</h2>
<p><a href="https://www.rfc-editor.org/rfc/rfc9110.html">RFC 9110</a> defines HTTP response semantics; the actual API contract defines its application-specific processing and status mechanism. The <a href="https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html">OWASP Logging Cheat Sheet</a> discusses protecting logs and sensitive data.</p>
</article>
