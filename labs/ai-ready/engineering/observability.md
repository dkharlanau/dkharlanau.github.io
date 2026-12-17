---
layout: default
title: "Follow One Request Before You Change the Model"
description: "A practical guide to tracing model calls, retrieval, tools, agent steps, latency, cost, versions, failures, and privacy-safe operational telemetry."
permalink: /labs/ai-ready/engineering/observability/
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_reviewed: 2026-12-17
review_method: "Editorial read-aloud, primary OpenTelemetry documentation review, and local trace tests. No telemetry exporter, model, or live system was used."
evidence_review_mode: selective_or_heuristic
primary_topic: ai-architecture
search_intent: "diagnose an AI workflow timeout or retrieval miss with request tracing"
career_impact: mapped
career_skills: [delivery-observability, ai-agents-mcp]
last_modified_at: 2026-12-17
hide_global_cta: true
tags: [ai, observability, tracing, metrics, logs, cost, latency]
# ai-discovery-managed:start
structured_data:
  type: TechArticle
primary_topic: "ai-architecture"
ai_sidecar: "/ai/pages/labs--ai-ready--engineering--observability.json"
semantic_links:
  - type: "same_domain"
    title: "Not Every Agent Decision Needs a Language Model"
    url: "/labs/ai-ready/video-lessons/decision-models-before-llms/"
  - type: "same_domain"
    title: "Your Self-Hosted LLM Must Learn to Say No"
    url: "/labs/ai-ready/video-lessons/llm-admission-control/"
  - type: "parent_context"
    title: "AI engineering and architecture"
    url: "/labs/ai-ready/"
  - type: "same_domain"
    title: "AI Ready — Evals and Reliability"
    url: "/labs/ai-ready/evals-reliability/"
  - type: "same_domain"
    title: "AI Ready — Agent Architecture"
    url: "/labs/ai-ready/agent-architecture/"
  - type: "same_domain"
    title: "AI Engineering for Consultants and Systems Analysts"
    url: "/labs/ai-ready/engineering-course/"
# ai-discovery-managed:end
---
<nav class="breadcrumbs" aria-label="Breadcrumb">
  <ol><li><a href="/labs/ai-ready/">AI Ready</a></li><li><a href="/labs/ai-ready/engineering/">Engineering</a></li><li aria-current="page">Observability</li></ol>
</nav>

# Follow One Request Before You Change the Model

**When an AI workflow gets something wrong, find the first step that couldn't do its job.** A final answer can tell you that the assistant stopped. It rarely tells you where to look.

A warehouse clerk asks if an order is ready to pack. The assistant says it couldn't confirm the reservation. A few minutes later it says the same thing about another order. The two replies sound identical, but they may call for different fixes. On the first request, the assistant found the right instruction and the reservation service didn't answer. On the second request, the search returned no usable instruction, so the application never tried the service.

If I only read the two replies, I'd be tempted to change the prompt. If I follow the two requests, I have better options. For the first, I'd check the reservation service and its timeout. For the second, I'd check what the search was allowed to see and whether the relevant instruction was indexed. Neither case, on its own, shows that the model needs to be replaced.

In a small prototype, I'd give each request an ID and record a few events in one place. In a system where the search, the model and the tool run in separate services, I'd want them to carry the same trace context. A trace groups the steps that belong to one request. Each step is a span, and its parent tells you which part of the operation started it.

The distinction I keep is **found, called, confirmed**. Did the search find usable evidence? Did the tool actually run? Did it return information that supports the answer? A trace gets you to the right question. You still need the source record to answer it.

---

## After listening: diagnose three requests

**Operating context.** Use this exercise when two similar replies lead to different people on call. A search miss goes to the owner of the index or access rules. A timeout goes to the owner of the reservation service.

**Problem and scope.** A missing-evidence response can hide a search failure or a failed service read. This read-only exercise emits compact JSON lines that show which stages ran.

**Constraints.** This is a local replay with no model or real reservations. There is no exporter and no timing data. Use it to check where the flow stops, not to estimate speed or prove how another system behaves.

Save [the Python exercise](/assets/examples/ai-request-trace/trace_packing_request.py) and run these cases in the same directory:

~~~bash
python3 trace_packing_request.py --case complete
python3 trace_packing_request.py --case tool-timeout
python3 trace_packing_request.py --case no-evidence
~~~

**Worked example.** Compare the two incomplete cases. In the timeout trace, search found evidence and the reservation read recorded a timeout. In the search miss, the reservation read is absent. Check the search filter or index first, rather than spending time investigating a service this request never reached.

Before reading the events, predict which traces will include a `reservation.read` step. Both incomplete cases end as `reservation_unverified`. Only the timeout records a read attempt. For the search miss, there should be no model or tool step at all. Find the single trace ID across each run and check which entry is the parent.

Save [the trace tests](/assets/examples/ai-request-trace/test_trace_packing_request.py) next to the exercise and run `python3 -m unittest -v test_trace_packing_request`. The tests check stage order, shared trace identity, parent links and the set of fields this exercise may emit.

### Make the tool choice

Start with JSON log events and one request ID when a prototype runs in one process. Keep stage names and failure reasons stable so you can count and filter them. If only the total error rate matters, a metric is cheaper to inspect than individual traces. If you regularly need to join one request across services, start with the [OpenTelemetry SDK and context propagation](https://opentelemetry.io/docs/concepts/context-propagation/) at those boundaries. Use a [trace and spans](https://opentelemetry.io/docs/concepts/signals/traces/) to record work with parent links, timing and outcome. The exercise is plain JSON, not an OpenTelemetry export.

If the policy, model profile or retrieval configuration can change independently, record its version with the request. Do not put raw prompts, tokens or order records in trace attributes by default. Store only the references you are authorized to retain, and remember that a hash of a predictable identifier may still identify someone. Choose retention and access before collecting more data.

### What the trace can prove

A tool timeout shows that the caller did not get a timely reply. It does not prove what another system did. A missing span in production can also be a sampling or instrumentation gap. Here you can assert that the tool did not run because the local fixture emits every stage explicitly. On a deployed service, verify instrumentation before drawing that conclusion.

**Practice check: the blind handoff.** Show a colleague only the final reply and ask which team they would call. Now give them the two incomplete traces without naming the cases. For each one, ask them to name the first step that did not complete its job, the owner to contact, and one piece of evidence they still need. If they cannot route it, add one diagnostic field, not the whole payload. If they claim the timeout proves the reservation never existed, the handoff still fails.

**Related:** [Module 4: Engineering practice](/labs/ai-ready/video-lessons/#4-engineering-productivity-and-real-adoption) · [What to check after a timeout](/labs/ai-ready/video-lessons/safe-multi-agent-handoffs/) · [Build and Operate](/labs/ai-ready/build-operate/).
