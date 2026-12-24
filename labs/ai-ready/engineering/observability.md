---
layout: default
title: "Follow One Request Before You Change the Model"
description: "A practical guide to tracing model calls, retrieval, tools, agent steps, latency, cost, versions, failures, and privacy-safe operational telemetry."
permalink: /labs/ai-ready/engineering/observability/
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_reviewed: 2026-12-22
review_method: "Editorial read-aloud, primary OpenTelemetry and Prometheus documentation review, local trace and sampling fixtures, and a Python SDK propagation exercise with an in-memory exporter, plus local freshness and overlapping lookup timing exercises. No broker, Collector, model, or live system was used."
evidence_review_mode: selective_or_heuristic
primary_topic: ai-architecture
search_intent: "diagnose an AI workflow timeout or retrieval miss with request tracing"
career_impact: mapped
career_skills: [delivery-observability, ai-agents-mcp]
last_modified_at: 2026-12-25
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

**When an AI workflow gets something wrong, find the first step that could not do its job.** If we cannot follow the request from the user's question to the result, changing the language model is little more than a guess.

Imagine that a warehouse clerk asks an assistant whether an order is ready to pack. The answer appears to be simple: the assistant could not confirm the reservation. A few minutes later it gives the same answer about a different order. We might assume the model is having a bad day. But on the first request the assistant found the right instruction, selected the right tool, and the reservation service failed to respond. On the second request the search returned no usable instruction. The application stopped before it even called the reservation service.

Those two replies sound the same to a user. For an architect they are two completely different incidents. In one case we need to investigate a service call and its time limit. In the other we need to examine the documents, indexing and access rules. Neither incident gives us a reason to choose a different language model.

This is where observability becomes part of the application design. By observability I mean the ability to ask useful questions about the internal behaviour of a system using the information we can collect from it. It requires more than installing a monitoring tool. We have to decide what a successful request means, which components participate in it, and how we recognise an incomplete or incorrect result.

## Four kinds of information, four different questions

I would start by separating metrics, logs, traces and evaluations. They serve related purposes, but I would not expect one to replace all the others.

A metric is a numeric measurement that we can collect and aggregate. If two hundred out of a thousand packing checks timed out, we can measure that proportion. We can also track how long requests take, how many wait in a queue, and how many end with a reason such as missing evidence. The measurement helps us see that there is a problem or a change in behaviour. It rarely explains one particular incident.

A log is a record of an event. For example, the reservation adapter wrote that it started a lookup, then wrote that the lookup reached its time limit. I would give these records consistent names and fields so an engineer can search them. A thousand long sentences are much harder to compare than a thousand records with a stage, an outcome and a reason code. But writing records in separate services does not automatically show us how they belong together.

A trace describes one operation across its steps. Each timed operation in a trace is called a span. A request may start one span for retrieval, another for an LLM call, and a third for a tool call. If a tool itself calls another service, the relevant span can be a child of the tool's span. That relationship helps us understand what started the work and, together with timing information, what the request was waiting for. It does not mean that every span happened strictly after the previous one.

An evaluation checks whether the result satisfies an expectation. Suppose the reservation service replies successfully in twenty milliseconds. It tells us that ten filters have been reserved, but they belong to another order. Our infrastructure metrics look good, and the service trace contains no timeout. We still have a wrong answer. An application that knows the expected order identifier can check that evidence directly. Some quality questions need a prepared reference answer or a domain expert. We should not mark a reply as correct simply because a model or a web service returned something.

I like to think of these four signals as different ways of looking at the same incident. The metric tells me how often to worry. The log helps me read what happened. The trace helps me find where to investigate. The evaluation tells me whether the result could actually be used.

## Follow the request through the architecture

Now suppose we are building a small assistant ourselves. The application receives a question and establishes the caller's identity and the allowed data scope. A retrieval component looks up relevant work instructions. An agent runtime may call a language model to decide which supported tool it needs. The runtime checks the proposed tool call, executes it if allowed, and obtains the response. Finally, the application checks the evidence before returning an explanation.

I would instrument those boundaries rather than record every line of code. At the application entry point, give the operation a stable request or trace identity. For the retrieval span, record its outcome, the index or approved version used, the duration and the number of usable results. For the model call, record the model identifier, prompt configuration version, reported token usage, timing and completion state where available. For a tool call, record the operation name, the attempt number, the duration and the result classification. At the output boundary, keep an application outcome and the evaluation state.

The records should distinguish a proposed tool call from an executed one. The LLM might generate arguments for a reservation lookup, but the runtime rejects them because the user has no access to that order. Our trace should say that the proposed call was denied, not that the reservation service failed. A tool may return a reference to a business operation that must be checked later. Do not log a completed business effect just because we sent a request.

If everything runs inside a small Python application, the first version does not need a complex platform. I would use structured JSON logs with a single request ID and a few clear stages. The point is to make the flow understandable and checkable. When the application starts calling several separate services, or sends a task to a queue, I would use OpenTelemetry to propagate trace context rather than asking each team to invent its own correlation convention. The worker receives the context through supported message metadata and records its part of the operation. A worker that retries a request should create a distinct attempt while preserving the business identity of the operation.

OpenTelemetry provides common instrumentation and transport conventions. Its SDK is the part that an application uses to produce telemetry. A Collector is a different component: it receives, processes and forwards those measurements. The place where we query the traces, metrics or logs is another part of the architecture. We can use a trace backend such as Jaeger, a metrics system such as Prometheus, and a dashboard that reads them. If we need detailed LLM observability, Langfuse is one example of a platform that understands model generations, nested observations, token usage and evaluation scores. These tools can complement each other; installing two of them does not mean we should export the same trace twice to the same destination.

I would start with the integrations the team already operates. For a developer assistant, a hook around a model or tool call can record which operation started and finished, and an OpenTelemetry-aware application can preserve the context inside the operation. But a hook that only sees process start and exit cannot establish that every internal model call or tool result was captured. Test one known request through the actual instrumentation path. Look for each expected span, its parent, the outcome and what is absent. That is much more useful than a screenshot of a dashboard with a few green charts.

## Track a useful number without collecting every possible detail

One common mistake is to put every helpful identifier into a metric. Think of a metric named packing requests. We want to compare it by operation and outcome. At first that sounds innocent: three operations and four outcomes create at most twelve combinations. Add three controlled deployment profiles and the application can emit at most thirty-six combinations of those three labels.

Now suppose someone adds the request ID because they want to open a particular request from the dashboard. There are six hundred requests, each with a different ID. Even if every request had the same outcome, the metrics system would see six hundred different label combinations. As requests continue to arrive, that number keeps growing. We have changed an aggregate measurement into a poorly designed request database.

Prometheus stores a separate time series for each distinct label combination. Other metric systems also need aggregation state for attributes. This is why the number of distinct combinations, called cardinality, affects memory, storage, cost and query performance. Histograms, service instances and other attached dimensions can multiply the actual backend series count beyond our application-level estimate.

Instead of storing the request ID in a metric label, keep it in the permitted trace or structured event. A dashboard can show that a particular operation is failing more often. An engineer can use the appropriate trace query, or a supported exemplar reference, to investigate a particular request. Not every identifier we can observe has to become a dimension for aggregation.

I would define allowed values for the operation, the outcome and the profile. Values that do not match the contract are grouped into a clearly named other or review category, depending on their meaning. If the application receives an unexpected outcome, it must not quietly classify that outcome as successful. A new deployment profile should become a deliberate addition to the measurement contract rather than a new series caused by a spelling mistake or a unique build hash on every request.

An SDK limit can help protect the application when too many combinations reach its metric stream. OpenTelemetry describes an overflow aggregation for this situation. The total across the stream can still be meaningful, while individual attribute filters may undercount because some measurements no longer retain the original attribute combination. I would monitor overflow and test what a grouped query means under the team's actual configuration. I would not treat a cardinality limit as a replacement for sensible labels.

## Know what your dashboard cannot prove

For any AI service, there are three practical questions I would want to answer: is it available, is its result usable, and are we spending time and resources where they make a difference?

A healthy service can produce poor answers. A report of five successful responses will not tell us that one was based on the wrong order. A model that uses fewer tokens might make more tool calls or need more retries. For cost and speed comparisons, measure the full operation, and include the relevant workload mix. Report model usage separately from the cost of the entire workflow; an estimate using token counts and a versioned price table is not the same as an actual provider invoice. At the application boundary count the requests that end with each defined outcome. Keep the evaluation states separate, including requests that were not assessed.

Traces can be expensive to store, particularly if we record large inputs and outputs. Sampling can help us keep useful examples without retaining every trace. But if our policy deliberately retains more failed requests than successful ones, the failure proportion in the saved traces is not the failure rate of all the requests. Use the boundary measurements for that calculation. Test the telemetry pipeline as well: an empty error chart is not reassurance when the exporter has stopped sending data.

I would also decide what should never enter ordinary telemetry. A complete prompt may contain customer information or commercial records. A tool result may include sensitive data. Even an identifier that looks harmless might expose something when combined with another record. Begin with allowed fields, control who can view the records, and review retention and the destination before enabling richer capture. If a regulated process needs a separate audit trail, sampled diagnostic traces cannot replace it.

The memory cue I use is **found, called, confirmed**. Did retrieval find usable evidence? Did the application actually execute the intended operation? Did the evidence support the result? Add four signals around those questions and a small set of stable measurements, and even a modest AI service becomes much easier to understand. When the next incident arrives, we can choose a specific investigation rather than immediately blame the LLM.

---

## Choose what to track
{: #choose-what-to-track}

**Principle: choose the signal by the decision it must support.** Think about who will look at the data and what they can do next. A warehouse team needs to know whether it can trust the packing check. An engineer on call needs to know where the check stopped. Those are not the same question.

Suppose five people ask whether an order is ready to pack. Two requests time out at the reservation service. A third gets a quick reply, but the answer is based on a reservation for a different order. All five users see a message. If the dashboard only counts messages sent, everything looks fine.

Start with a **metric** when you need to know how often something happens. Count every finished request in the exercise, then count the ones that timed out. You could use a latency histogram, which groups durations into ranges, to see whether the slowest requests are getting slower. Neither signal tells you what went wrong inside one particular request.

Use a **structured log** to record something that happened. For the packing check, I would start with a request ID, a short stage name, an outcome and a reason code. A small service can write these as JSON lines and group them by the request ID. That is cheaper to build than running a separate tracing platform. Once the request crosses a web service, a queue and a worker, it becomes harder to read the path from separate logs. That is when a **trace** earns its place. The application uses the same trace context across those boundaries. The agent runtime can record the model call and each tool call as separate spans, so you can see whether the wait was inside the model, in the queue or at the reservation service.

Even a complete trace does not prove that the answer was correct. Use an **evaluation** for that: compare the answer with an explicit rule or with a trusted record. In this case, was the reservation for the order that the user asked about? Let the application make that check in code when it has both identifiers. Save the result, not the full order. If the evidence is missing, say the answer was not checked. Don't count it as correct. Keep any legally or operationally required audit record separate: sampled traces are not an audit trail.

I would start a pilot with a request outcome counter, a duration metric and a small set of structured events. Add distributed tracing if incidents cross process boundaries. Don't add another dashboard until you know which person will use it and what they will do when it changes.

**Remember:** a metric tells you how often, a log tells you what happened, a trace shows the path, and an evaluation checks the result.

### After listening: build a small tracking contract

1. **Choose one boundary.** At the application, emit one terminal outcome per finished request. In production, track requests that start but never finish separately; a crashed worker cannot be relied on to write its final event. Start by counting timeouts over finished requests, not over exported traces.
2. **Assign a tool to each job.** Use Python logging with JSON fields in a single service. For a distributed system, use the [OpenTelemetry SDK and propagation](https://opentelemetry.io/docs/concepts/context-propagation/) in the application and worker. A [Collector](https://opentelemetry.io/docs/collector/) can receive, process and export telemetry; it is not the database or dashboard. Use [Prometheus](https://prometheus.io/docs/practices/naming/) for operational metrics and a trace backend such as [Jaeger](https://www.jaegertracing.io/docs/2.dev/architecture/apis/) or your existing managed backend. Across a queue, carry context in supported message metadata and include the worker's handling span. Test with one known request before relying on the trace.
3. **Limit what you keep.** Use metrics labels with a small set of possible values, such as the operation and outcome. Never use an order ID or trace ID as a metric label. Use a separate, authorized lookup if support needs to relate a trace to a business record. Start with allowlisted fields and keep prompts, tool payloads, credentials and customer data out of routine telemetry. Set retention, reader access and a cost budget before expanding coverage. Watch for dropped exports: silence can mean telemetry failed.
4. **Sample traces, not your denominator.** [Head sampling](https://opentelemetry.io/docs/concepts/sampling/) makes an early choice, before the trace outcome is known. Tail sampling can keep slow or failed traces after seeing enough of the request, but it needs buffering and may still miss late or dropped spans. Count all outcomes at the application boundary in this design. A sample that keeps more failures is useful for diagnosis, not for estimating the overall failure rate.

Copy this exercise into `tracking_contract.py` and run `python3 tracking_contract.py`. These are prepared outcomes, not live telemetry or an OpenTelemetry configuration. Before you run it, predict the timeout rate in the full set and the timeout share among the saved traces. Then explain why one fast reply failed the quality check despite a successful transport result.

~~~python
from collections import Counter

runs = [
    dict(trace_id="a", outcome="ok", evaluation="pass", prompt="private"),
    dict(trace_id="b", outcome="timeout", evaluation="unchecked"),
    dict(trace_id="c", outcome="ok", evaluation="wrong_order"),
    dict(trace_id="d", outcome="timeout", evaluation="unchecked"),
    dict(trace_id="e", outcome="ok", evaluation="pass"),
]

def measure(rows):
    return len(rows), Counter(row["outcome"] for row in rows)

def keep_trace(row, selected):
    return row["outcome"] == "timeout" or row["trace_id"] in selected

def safe_event(row):
    fields = ("trace_id", "outcome", "evaluation")
    return {key: row[key] for key in fields}

request_count, outcomes = measure(runs)
traces = [safe_event(row) for row in runs if keep_trace(row, {"a"})]
assert (request_count, outcomes["timeout"]) == (5, 2)
assert (len(traces), sum(t["outcome"] == "timeout" for t in traces)) == (3, 2)
assert len([r for r in runs if r["outcome"] == "ok"
            and r["evaluation"] == "wrong_order"]) == 1
assert Counter(r["evaluation"] for r in runs)["unchecked"] == 2
assert all(set(t) == {"trace_id", "outcome", "evaluation"} for t in traces)
assert measure(runs) != measure(traces)
print("Timeout rate: 2/5. Timeout share in traces: 2/3.")
print("Six checks passed.")
~~~

For a failure rehearsal, replace the metrics input with the saved traces and rerun the script. The rate rises from two in five to two in three, even though nothing about the application changed. Then change the event projection to keep the whole row. The field check should fail. These tests show what the fixture counts and emits, not whether a production system drops telemetry or protects sensitive data end to end.

### Give metrics a label budget
{: #give-metrics-a-label-budget}

Use this exercise after the tracking contract above. It illustrates a metrics design that retains all recorded outcomes while limiting the application-supplied label combinations. The three dimensions are operation, outcome and deployment profile. Their allowed categories bound the count to 36 distinct combinations. Actual backend series may be multiplied by resource labels, service instances, histogram buckets or exporter behaviour. No real metric SDK or backend is involved here.

Read [Prometheus metric and label naming](https://prometheus.io/docs/practices/naming/), the [OpenTelemetry metrics SDK specification](https://opentelemetry.io/docs/specs/otel/metrics/sdk/) and the [metric cardinality guide](https://opentelemetry.io/blog/2026/cardinality-limits-in-opentelemetry/) before choosing actual instrument and stream settings. For model observations, see [Langfuse's tracing data model](https://langfuse.com/docs/observability/data-model) and [OpenTelemetry integration](https://langfuse.com/integrations/native/opentelemetry). Verify supported fields, destination, sampling, privacy and SDK version in your own environment; no Langfuse deployment is required for this exercise.

Save the following as `metric_label_budget.py`. Before running `python3 metric_label_budget.py`, predict the number of unique combinations when a request identifier is a label, and the maximum when we use the three controlled dimensions.

~~~python
"""Local label counting exercise; not an SDK implementation or benchmark."""
from collections import Counter
from itertools import product

OPERATIONS = {"packing", "reservation"}
OUTCOMES = {"ok", "timeout", "missing_evidence"}
PROFILES = {"stable", "pilot"}

def labels(row):
    _, operation, outcome, profile = row
    return (
        operation if operation in OPERATIONS else "other",
        outcome if outcome in OUTCOMES else "review",
        profile if profile in PROFILES else "other",
    )

def fixture():
    combinations = list(product(sorted(OPERATIONS), sorted(OUTCOMES), sorted(PROFILES)))
    rows = [(f"r{i}", *combinations[i % len(combinations)]) for i in range(600)]
    rows.extend([
        ("r600", "unexpected-operation", "timeout", "stable"),
        ("r601", "packing", "future-outcome", "pilot"),
        ("r602", "reservation", "missing_evidence", "unique-build-hash"),
    ])
    return rows

def count(rows):
    return Counter(labels(row) for row in rows)

if __name__ == "__main__":
    rows = fixture()
    safe = count(rows)
    per_request = Counter((row[0], *labels(row)) for row in rows)
    status = Counter()
    for (_, outcome, _), n in safe.items():
        status[outcome] += n
    assert len(rows) == 603
    assert len(per_request) == 603
    assert len(safe) == 15
    assert len(safe) <= 3 * 4 * 3
    assert sum(safe.values()) == len(rows)
    assert all(op in OPERATIONS | {"other"} for op, _, _ in safe)
    assert all(outcome in OUTCOMES | {"review"} for _, outcome, _ in safe)
    assert all(profile in PROFILES | {"other"} for _, _, profile in safe)
    assert status["ok"] == 200
    assert status["timeout"] == 201
    assert status["missing_evidence"] + status["review"] == 202
    assert labels(rows[601]) == ("packing", "review", "pilot")
    print(f"{len(rows)} requests, {len(safe)} bounded combinations, {len(per_request)} request-ID combinations")
    print("12 checks passed")
~~~

The result is 603 requests, 15 observed bounded label combinations and 603 combinations when request ID is included. All outcomes are counted. The 201 missing-evidence outcomes and one unexpected outcome remain visible as separate categories; none contributes to the 200 successful outcomes. This checks the arithmetic and application-side label projection, not real memory consumption, exporter behavior, a model or provider costs.

Try four deliberate mistakes: pass raw operation names, pass raw outcome values, pass raw profile names, and classify an unknown outcome as successful. Each fails at least one assertion. In production I would also monitor SDK overflow and dropped exports, test the exact aggregation/query path, and ensure the permission and retention policy for trace lookup is implemented. A trace identifier is useful for correlation but must not be an unbounded metric label.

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

## Follow a task after it leaves the request
{: #trace-across-the-queue}

**Principle: verify that the trace survives the handoff, not just that both services emit spans.**

The warehouse assistant can check a reservation before it replies, or it can put the check on a queue for later. In the second design, the reply only tells the clerk the check was accepted. A worker, a program that picks up jobs from the queue, runs the check after that reply. It may run on a different machine. A language model could help write the message to the clerk, but it does not carry the trace or decide whether the reservation covers the order.

Suppose a worker records a reservation check, but you can't find it from the request that scheduled it. One possibility is that the sender never attached the trace context. Another is that the queue or a message adapter dropped it. Adding more span names won't settle either question. First follow one known message and check whether the worker can point to the exact sending span.

A short request that waits for another service will often use a parent and child span in the same trace. For this queued check, the worker starts its own trace and adds a **span link**, a reference to the sending span. It can start later and take a different amount of time without extending the duration of the clerk's web request. A link records a relationship; it does not combine the traces. This is especially useful when one worker handles a batch with several origins. Check whether your trace viewer can follow links before relying on them during an incident.

I would keep the job's business identifier separate from this telemetry. A trace link helps you find the work; it does not stop duplicates, confirm a reservation or authorize an action. If the link is missing, investigate the instrumentation and look up the job in the application. Don't conclude from the missing link that the worker never ran.

**Remember:** send the context with the job; check the link where the job runs.

### After listening: check the handoff with OpenTelemetry

Use Python 3 and the [OpenTelemetry Python SDK](https://opentelemetry.io/docs/languages/python/propagation/). The sender writes W3C trace context into message metadata. The example serializes that metadata to stand in for a queue. The worker reads it into an empty context so it cannot accidentally inherit the sender's active span in this single-process exercise. The SDK writes to a local in-memory exporter, not a Collector or a network service. The sample has no model, broker or business-system connection.

Save the code as `queue_trace.py`. In a fresh Python virtual environment, run `python -m pip install opentelemetry-sdk==1.39.0`, then `python queue_trace.py`. The version is pinned to reproduce this exercise, not a production version recommendation. The demo records every span so you can inspect the result.

~~~python
import json

from opentelemetry.context import Context
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import SimpleSpanProcessor
from opentelemetry.sdk.trace.export.in_memory_span_exporter import (
    InMemorySpanExporter,
)
from opentelemetry.sdk.trace.sampling import ALWAYS_ON
from opentelemetry.trace import Link, SpanKind, get_current_span
from opentelemetry.trace.propagation.tracecontext import (
    TraceContextTextMapPropagator,
)

provider = TracerProvider(sampler=ALWAYS_ON)
export = InMemorySpanExporter()
provider.add_span_processor(SimpleSpanProcessor(export))
sender = provider.get_tracer("packing.sender")
worker = provider.get_tracer("packing.worker")
propagator = TraceContextTextMapPropagator()


def send():
    metadata = {}
    with sender.start_as_current_span(
        "enqueue packing check", kind=SpanKind.PRODUCER
    ):
        propagator.inject(metadata)
    return json.dumps(metadata)


def process(envelope):
    incoming = propagator.extract(json.loads(envelope), context=Context())
    origin = get_current_span(incoming).get_span_context()
    links = [Link(origin)] if origin.is_valid else []
    with worker.start_as_current_span(
        "check packing reservation",
        context=Context(),
        kind=SpanKind.CONSUMER,
        links=links,
    ) as span:
        span.set_attribute("packing.outcome", "needs_review")


envelope = send()
process(envelope)
process("{}")
process(json.dumps({"traceparent": "not-a-trace-context"}))

sent, joined, missing, invalid = export.get_finished_spans()
assert set(json.loads(envelope)) == {"traceparent"}
assert joined.parent is None
assert joined.context.trace_id != sent.context.trace_id
assert len(joined.links) == 1
assert joined.links[0].context.trace_id == sent.context.trace_id
assert joined.links[0].context.span_id == sent.context.span_id
assert not missing.links and not invalid.links
assert all(
    dict(span.attributes) == {"packing.outcome": "needs_review"}
    for span in (joined, missing, invalid)
)
print("One linked worker span; two unlinked worker spans.")
print("The packing outcome did not change.")
~~~

Before running it, predict what the exporter will show for valid, missing and malformed metadata. Only the valid case links to the exact sending span; all three worker attempts still record the same outcome. Remove the sender's injection and run it again. The metadata check should fail. Restore injection, then remove the link from the worker span. Now the metadata passes, but the test for the downstream link fails.

When you replace the stand-in with a real broker, perform the same comparison with the actual client libraries and inspect the result in your trace backend. Prefer existing instrumentation where it preserves the context you need. Avoid adding prompts, credentials or order records to message metadata for tracing. See the [OpenTelemetry messaging conventions](https://opentelemetry.io/docs/specs/semconv/messaging/messaging-spans/) for how process spans relate to message creation contexts.

## When a quiet dashboard tells you nothing
{: #notice-missing-telemetry }

**Check that the signal arrived before you interpret what it says.** A zero on a dashboard can mean there were no failures. An empty space can mean your monitoring system never heard from the service. If the dashboard turns both into zero, you will not know which situation you are in.

Imagine a packing assistant that is quiet overnight. In one case it received no requests. In another, the warehouse was busy but its telemetry stopped reaching the dashboard. A request counter cannot tell these cases apart on its own. A small test message, sent on a schedule even when nobody is packing orders, gives you something you can expect to see.

There are two questions worth keeping separate. Can a user complete a basic operation? And are the measurements reaching the place where you read them? For the first, use a probe: a small check outside the service that calls a read-only endpoint and checks the response. For an AI workflow, that could be a request for a known packing rule in a test workspace. A health endpoint is cheaper, but it cannot tell you whether retrieval is working. Neither check tells you whether the model handles everyone else's questions well.

For the second question, send a heartbeat, a small signal that arrives regularly whether or not the service has traffic. Send it along the same route as the signal you care about. If you're checking live metrics, use the same metric export route, not a separate log that might keep arriving while metrics fail. Stamp the heartbeat when it is created. A retry may deliver an old heartbeat after a delay; a recent delivery does not make the measurement recent.

This changes what you do when a dashboard looks empty. If the probe passes but the heartbeat disappears, investigate the telemetry path before changing your model. If the probe fails but the heartbeat arrives, start with the service path. If both disappear, investigate both and report that visibility is limited. A probe that never ran is not a failed probe, just as a missing heartbeat is not proof that the service went down.

### After listening: check the signal path

Start with two checks that do not depend on the same route. Run a read-only probe from outside the service and record its result separately from the app's telemetry export. Send a heartbeat from the app through its OpenTelemetry metric path. In production, start with a fixed heartbeat interval and set the alert window using the observed export delays. Then watch for stale timestamps as well as absent series. [Prometheus has an absence check](https://prometheus.io/docs/prometheus/latest/querying/functions/#absent_over_time), but absence alone will not catch an old heartbeat whose value is still being returned. [The Collector's internal telemetry](https://opentelemetry.io/docs/collector/internal-telemetry/#use-internal-telemetry-to-monitor-the-collector) can help you check queue buildup, receive failures and data flow once you've noticed the gap.

The example below represents both observations as age in seconds. It uses a 90-second limit for illustration, not as a production default. Run it with Python 3; there's no service or model to start. Notice that a stale probe is unknown, while a recent failed probe is a specific answer.

~~~python
def assess(probe_ok, probe_age, heartbeat_age, limit=90):
    def fresh(age):
        return age is not None and 0 <= age <= limit

    service = "unknown"
    if fresh(probe_age) and probe_ok is not None:
        service = "responding" if probe_ok else "failed"
    visibility = "current" if fresh(heartbeat_age) else "missing or stale"
    return service, visibility


# Quiet night: no user traffic, but both checks are current.
assert assess(True, 15, 20) == ("responding", "current")
# The service answers while the telemetry route goes silent.
assert assess(True, 15, None) == ("responding", "missing or stale")
# An old heartbeat arrives just now; its creation time is still old.
assert assess(True, 15, 120) == ("responding", "missing or stale")
# The probe reports a service failure even though metrics still arrive.
assert assess(False, 12, 20) == ("failed", "current")
# Yesterday's success and a missing heartbeat tell us little about now.
assert assess(True, 900, None) == ("unknown", "missing or stale")
# A future timestamp is not evidence of freshness.
assert assess(True, 15, -5) == ("responding", "missing or stale")
assert assess(None, 15, 90) == ("unknown", "current")
print("Seven checks passed: service status and visibility stay separate.")
~~~

Before you look at the assertions, explain what you would investigate when the probe works but the heartbeat is late. Then make the code accept any heartbeat that exists, regardless of age. The third case should fail. In a real pilot, repeat the experiment by interrupting the telemetry path without stopping the service and check that the right alert reaches the person on call. The Python exercise checks the decision rule, not the delivery of that alert.

## Find what the reply is waiting for

**Start with what holds up the reply, not with the sum of the calls.** Two lookups can run during the same second. The user waits through that second once, even if both tools are busy the whole time.

A warehouse clerk asks whether an order is ready to pack. The application starts two checks at the same time: a stock lookup and a reservation lookup. Stock comes back after 70 milliseconds. The reservation takes 110. Both are needed, so the application waits for the reservation before it can make the decision. It then checks the business rule and asks a language model to explain the result. An audit task also starts in the background, but in this design the reply does not wait for it. If your rules require the audit to finish first, it is no longer background work for this request.

Suppose the whole request takes 160 milliseconds. Adding the two lookup durations gives you 180, before you even count the model. Nothing is wrong with the clock. The two tools were working at the same time. Now ask a more useful question: if stock finishes 40 milliseconds sooner, when can the application start the next step? In this case, no sooner. Make the reservation 50 milliseconds faster and the next step moves by 40, not 50. Stock is now the last result to arrive. That is why the place to look can change after the first fix.

The application code tells you which results it actually waits for. The trace tells you when they arrive. You need both. A long background span is still useful when you investigate tool load, but its duration alone doesn't explain this reply. Likewise, the 50 milliseconds between the lookup join and the end of the request are not automatically model time. Instrument the rule check and the model call before making that claim. Remember it this way: the slowest required result holds this gate, not necessarily the whole system.

### After listening: compare two timelines

Start with the caller's timestamps on a single clock: record request start and end, each tool call, the point where both results are available, and the model call. Structured events are enough for a single process. If those operations cross services, use [OpenTelemetry spans](https://opentelemetry.io/docs/specs/otel/trace/api/#span) and a trace viewer such as Jaeger. Look at the caller's wait spans first rather than subtracting timestamps from different machine clocks. A parent-child relationship describes how operations are related; it does not, by itself, prove the reply waits for a child. OpenTelemetry allows a child span to outlive its parent.

Copy the example into `lookup_gate.py` and run `python3 lookup_gate.py`. It uses fixed timestamps, in milliseconds, from one caller's clock. Only the two required lookups are checked against the reply window; the audit can finish later. The exercise compares changes at one explicit wait point with two independent reads. In a longer workflow, follow each dependency and measure the reply again rather than applying this shortcut to every span.

~~~python
def measure(reply, spans, required):
    start, end = reply
    if not required or end <= start:
        raise ValueError("Invalid reply window or empty gate")
    if any(name not in spans for name in required):
        raise ValueError("Missing required timing")
    waits = [spans[name] for name in required]
    if any(not start <= first <= last <= end for first, last in waits):
        raise ValueError("Required timing is outside the reply window")
    return end - start, max(last for _, last in waits) - start


required = ("stock", "reservation")
base = {"stock": (0, 70), "reservation": (0, 110), "audit": (0, 220)}
assert measure((0, 160), base, required) == (160, 110)
assert measure((0, 160), dict(base, stock=(0, 30)), required) == (160, 110)
assert measure((0, 120), dict(base, reservation=(0, 60)), required) == (120, 70)
assert measure((0, 160), dict(base, reservation=(40, 110)), required) == (160, 110)

for bad in ({"stock": (0, 70)}, dict(base, reservation=(0, 170))):
    try:
        measure((0, 160), bad, required)
    except ValueError:
        pass
    else:
        raise AssertionError("Invalid gate timing was accepted")
print("Six checks passed: overlap, gating and incomplete timing.")
~~~

Before running it, say which lookup you would speed up and why. Then replace the latest required finish with the sum of required durations. The first case should fail. The last valid case is another trap: when the reservation starts late, the duration of the longest call no longer tells you when the gate opens. These checks verify how the timeline is interpreted. They do not benchmark a model, warehouse service or trace exporter.

## Update log

- **25 December 2026:** Expanded the spoken observability foundations, architecture and tool choices; added a local metric label-budget exercise. Preserved earlier practice and review history.

- **22 December 2026:** Added a timeline exercise on overlapping tool calls and the work that delays the reply.

- **21 December 2026:** Added a practice case on distinguishing service health from missing or stale telemetry.

- **21 December 2026:** Added a local OpenTelemetry exercise that checks whether a queue worker can link its trace to the sending span.

- **21 December 2026:** Added a guide to choosing metrics, logs, traces and evaluations, with an exercise on sampling and safe event fields.

- **20 December 2026:** Added a Python exercise on identifying the missing historical inputs before a decision replay.

**Related:** [Module 4: Engineering practice](/labs/ai-ready/video-lessons/#4-engineering-productivity-and-real-adoption) · [What to check after a timeout](/labs/ai-ready/video-lessons/safe-multi-agent-handoffs/) · [Build and Operate](/labs/ai-ready/build-operate/).
