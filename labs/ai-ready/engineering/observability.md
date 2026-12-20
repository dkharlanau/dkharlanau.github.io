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
last_modified_at: 2026-12-20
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

## Could you replay the decision, or only read the reply?
{: #check-the-replay-inputs}

**Before you call a result reproducible, check that you can still open the inputs that produced it.**

At the end of a shift, two packing requests show the same reply: “Not ready.” The trace tells you that the assistant called the reservation tool. It even tells you which prompt was used. But the question from support is more specific: did the business rule reject the reservation, or did the assistant read the wrong field?

The prompt tells the language model how to interpret the request. The tool schema tells the application what a valid tool response looks like. The tool implementation makes the actual lookup, and the saved response tells you what that lookup returned at the time. Finally, the application's rule decides whether the order can be packed. Each part can change without the others changing. If yesterday's tool returned a quantity before holds and today's tool returns a quantity after holds, opening today's tool does not settle yesterday's question.

I would keep a small record with a reference to each version. In production, a trace can point to that record using a run ID. Prompt and rule versions can point to a release, and the tool schema and adapter can point to their own versioned artifacts. A saved tool result needs separate access and retention rules. If you are not allowed to keep it, do not copy it into the logs to make a replay pass. Say which check is no longer possible.

### After listening: check the replay inputs

Use Python 3 to compare the run's references with the artifacts still available to a support engineer. This version checks references only; it never calls the warehouse. Save as `check_replay.py` and run `python3 check_replay.py`.

~~~python
from copy import deepcopy

PARTS = ("request", "model_config", "prompt", "rule",
         "tool_schema", "tool_adapter", "evidence")

def gaps(run, available):
    missing = []
    for part in PARTS:
        revision = run.get(part)
        if not revision:
            missing.append(f"{part}: not recorded")
        elif revision not in available.get(part, set()):
            missing.append(f"{part}: {revision} not available")
    return missing

run = dict(zip(PARTS, ("request-41", "model-config-2", "prompt-4",
                       "rule-3", "schema-1", "adapter-8", "result-41")))
run["reply"] = "Not ready"
available = {part: {run[part]} for part in PARTS}
current_only = deepcopy(available)
current_only["tool_schema"] = {"schema-2"}
expired = deepcopy(available)
expired["evidence"] = {"live-result"}
not_recorded = {k: v for k, v in run.items() if k != "rule"}
new_adapter = deepcopy(available)
new_adapter["tool_adapter"] = {"adapter-9"}

assert gaps(run, available) == []
assert gaps(run, current_only) == ["tool_schema: schema-1 not available"]
assert gaps(run, expired) == ["evidence: result-41 not available"]
assert gaps(not_recorded, available) == ["rule: not recorded"]
assert gaps(run, new_adapter) == ["tool_adapter: adapter-8 not available"]
assert gaps({**run, "reply": "Ready"}, current_only) == gaps(run, current_only)
print("6 checks passed")
~~~

Before you run it, predict whether the new schema makes the old run replayable. The answer is no. Now remove the schema from `PARTS` and rerun. The check for the missing old schema should fail. Restore the list and explain why a matching reply is not evidence that both runs followed the same path.

A real replay also needs to resolve those references, check that the saved artifacts belong to the run, and run the allowed parts in isolation. You can use a recorded model proposal to replay the application's decision without asking a live model to repeat itself. Rerunning model inference is a different experiment: even with the recorded inputs, the wording may differ. Never let a replay perform the original write again.

**Say it out loud:** “The trace shows the path. The versions let me rebuild it. The saved reply proves neither by itself.”

## Update log

- **20 December 2026:** Added a Python exercise on identifying the missing historical inputs before a decision replay.

**Related:** [Module 4: Engineering practice](/labs/ai-ready/video-lessons/#4-engineering-productivity-and-real-adoption) · [What to check after a timeout](/labs/ai-ready/video-lessons/safe-multi-agent-handoffs/) · [Build and Operate](/labs/ai-ready/build-operate/).
