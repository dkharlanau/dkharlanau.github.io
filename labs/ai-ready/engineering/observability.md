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
last_modified_at: 2026-12-22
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

- **22 December 2026:** Added a timeline exercise on overlapping tool calls and the work that delays the reply.

- **21 December 2026:** Added a practice case on distinguishing service health from missing or stale telemetry.

- **21 December 2026:** Added a local OpenTelemetry exercise that checks whether a queue worker can link its trace to the sending span.

- **21 December 2026:** Added a guide to choosing metrics, logs, traces and evaluations, with an exercise on sampling and safe event fields.

- **20 December 2026:** Added a Python exercise on identifying the missing historical inputs before a decision replay.

**Related:** [Module 4: Engineering practice](/labs/ai-ready/video-lessons/#4-engineering-productivity-and-real-adoption) · [What to check after a timeout](/labs/ai-ready/video-lessons/safe-multi-agent-handoffs/) · [Build and Operate](/labs/ai-ready/build-operate/).
