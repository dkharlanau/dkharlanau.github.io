---
layout: default
title: "One Deadline for the Whole Request"
description: "Give an AI workflow one time budget, limit retries, and keep enough time to send an honest fallback."
permalink: /labs/ai-ready/engineering/one-deadline-for-the-whole-request/
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_reviewed: 2026-12-17
review_method: "Editorial and primary-source review; seven local cases and invalid input checked, no service calls or latency benchmarks."
evidence_review_mode: selective_or_heuristic
primary_topic: ai-architecture
search_intent: "end-to-end deadline budget and bounded retries for AI tool calls"
career_impact: mapped
career_skills: [ai-agents-mcp, integration-recovery, delivery-testing]
last_modified_at: 2026-12-25
hide_global_cta: true
tags: [ai, engineering, integration, reliability, retries]
# ai-discovery-managed:start
structured_data:
  type: TechArticle
primary_topic: "ai-architecture"
ai_sidecar: "/ai/pages/labs--ai-ready--engineering--one-deadline-for-the-whole-request.json"
entity_mentions:
  - "sap-integration"
semantic_links:
  - type: "same_domain"
    title: "Keep the Meaning When a Tool Changes"
    url: "/labs/ai-ready/engineering/keep-the-tool-contract-stable/"
  - type: "parent_context"
    title: "AI engineering and architecture"
    url: "/labs/ai-ready/"
  - type: "same_domain"
    title: "AI Engineering for Consultants and Systems Analysts"
    url: "/labs/ai-ready/engineering-course/"
  - type: "same_domain"
    title: "AI Engineering 04–06 · Does the receiving desk need an agent?"
    url: "/labs/ai-ready/engineering-course/connected-systems/"
  - type: "same_domain"
    title: "AI Engineering 01–03 · What can the assistant prove?"
    url: "/labs/ai-ready/engineering-course/foundations/"
  - type: "same_domain"
    title: "AI Engineering 10–12 · Would you approve the pilot?"
    url: "/labs/ai-ready/engineering-course/production/"
# ai-discovery-managed:end
---
<nav class="breadcrumbs" aria-label="Breadcrumb"><ol><li><a href="/learn/">Learn</a></li><li><a href="/labs/ai-ready/video-lessons/">AI Engineering</a></li><li aria-current="page">Module 4 build lesson</li></ol></nav>

# One Deadline for the Whole Request

Give the whole request one deadline. Before a tool tries again, check how much time is left and what the user still needs from you. A timeout on one network call and a deadline for an entire business operation answer different questions. Mixing them up can make an AI application slow even when every individual component follows its local rules.

Imagine a warehouse clerk looking at an order before packing it. She wants to know whether the required quantity has actually been reserved for that order. An assistant finds the relevant warehouse policy, asks an application service for the reservation, and then explains what that result means. It has three different things to do, and the clerk needs one useful answer.

Suppose the proposed response deadline is one and a half seconds. The application spends half a second identifying the request and finding the right rule. Then the reservation service takes longer than expected. Its client times out after three hundred and fifty milliseconds. Someone has configured a retry, so the client tries again. That may be a perfectly reasonable response to a short network disruption. But what happens if the next layer also has a retry policy, or if we spend all the remaining time on the second attempt and have no time left to explain the result?

The individual teams own their tools, services and models. The person who is waiting does not experience those boundaries. She experiences the total time between submitting the question and receiving an answer. That is why a deadline belongs to the whole request, not to whichever library happened to start the latest call.

## What exactly are we timing?

A timeout is a duration that limits how long a particular operation may wait under its defined contract. A deadline is the point at which an operation no longer has time to satisfy its original promise. Imagine a train that leaves at five o'clock. If the walk to the station takes longer than usual, the train does not move its departure time. We have less time left for the lift, the ticket barrier and the remaining walk. That is how I think about a propagated deadline.

In one application process I would use a monotonic clock for measuring elapsed time. A monotonic clock is suitable for this purpose because ordinary corrections to the system's calendar clock do not make elapsed time run backwards. Python, for example, has monotonic timing functions. If the process starts with a budget of fifteen hundred milliseconds, we can calculate its deadline once on that clock and derive the remaining time before each action. We do not pretend that a timestamp on a different server shares the same clock reference.

Across service boundaries, use a protocol or an agreed mechanism that carries the remaining budget. The gRPC documentation describes how deadlines can be passed to downstream calls and why the remaining duration matters when machines have different clocks. Some implementations propagate deadlines automatically and others need particular configuration. Verify the client and server behaviour instead of assuming that a parameter in the first call reaches every dependency. The next service should not grant itself a fresh full budget simply because it received a new request.

Where does the language model fit? The model may interpret the user's question, choose a tool or explain a returned observation. These are activities that can consume part of the budget. The application around the model, often called a harness, should own the timing contract. It decides whether to call the model and how much time to allow for retrieval, a tool or a final response. A model can suggest another attempt, but it does not get to increase the original deadline. It may not even know the current time or the true state of pending calls.

## Spend the budget before asking for another attempt

Let us work through a small design with fifteen hundred milliseconds for the entire request. We reserve the final two hundred milliseconds for sending a useful fallback or completed answer. That leaves thirteen hundred milliseconds for the work that provides evidence, starting from the beginning of the request.

By the time we reach the reservation service, we have already spent five hundred. Eight hundred milliseconds remain before the reply reserve. We cap each call to the reservation service at three hundred and fifty milliseconds. The first call times out after using that full allowance. We now have four hundred and fifty milliseconds left for evidence work. We allow forty milliseconds of backoff before retrying, leaving four hundred and ten. A second call of up to three hundred and fifty fits. If the second read uses its full cap and returns valid evidence, the total evidence work finishes at twelve hundred and forty milliseconds. There is still sixty milliseconds before the reply reserve begins.

Now imagine the earlier search took longer and we have already spent eight hundred milliseconds before trying the reservation service. At the beginning of the first read we have five hundred milliseconds left for evidence work. After the first timeout only one hundred and fifty remain. Our planned backoff takes forty, leaving one hundred and ten. In this exercise the service needs at least one hundred and twenty milliseconds of useful call budget, so the retry is not allowed. We should stop and prepare a response. If the earlier work had taken seven hundred and ninety milliseconds instead, the retry would fit exactly at the boundary.

These are illustrative settings, not measured service times. The minimum useful call duration is a design threshold that should be validated with real observations, not a universal property of a reservation service. The reply reserve should also reflect the real response path, including validation, serialization, networking and any required final model inference. If a model call cannot be completed reliably in the reserve, I would keep a deterministic fallback available. The assistant can honestly say that the reservation could not be verified without generating another elaborate explanation.

The interesting part is what happens when actual execution does not match the budget calculation. A pause requested for forty milliseconds can take longer if the worker is busy. A remote client may report a timeout later than intended, or a cancelled dependency may continue doing work. The timer is a policy, not proof that the process stopped exactly when it should. Before starting the next call, measure the clock again. When a response arrives, check whether it still fits the deadline and the applicable evidence policy. Do not count late success as an on-time result simply because it came back with a successful status.

Imagine the first read ends at eleven hundred and forty milliseconds, leaving one hundred and sixty for more evidence work. The application expects forty milliseconds of backoff, so it plans a retry with one hundred and twenty left. But the pause consumes fifty instead. At eleven hundred and ninety, only one hundred and ten remain. The earlier decision to retry is no longer valid. Recheck the actual remaining time, and choose the fallback instead. This is a useful boundary to test because a design that only subtracts planned durations will miss it.

## When a retry is useful, and when it becomes a problem

A retry is appropriate when there is a plausible temporary failure, the operation is allowed to be repeated, and enough time remains for a useful attempt. A denied read tells us something different. The application does not have permission to obtain the reservation under the current context. Repeating it with the same identity does not solve the access problem. Changing the identity to obtain it would break the permission boundary. In that situation stop the operation, preserve the evidence of denial in the appropriate internal record, and send an authorised explanation.

A successful read can also give us a negative business result. If the service reports that there is no reservation, or that the reserved quantity is insufficient, that is different from an unavailable service. Interpret it according to the actual service contract. An unknown outcome cannot be converted into a shortage simply because both prevent the clerk from packing. The next action for a shortage is different from the next action for an unavailable data source.

There is a second reason to choose one retry owner. Imagine an application makes its first call and allows one retry. Underneath it, the client library independently allows one retry. A service called by that library does the same again. Under a simplified worst-case nesting, three layers that each allow two attempts can produce eight calls to the deepest service from one original request. The user only sent one question. More requests can make an already overloaded dependency even slower.

I would normally decide which layer has enough information to choose a useful retry and make that policy clear to the other layers. The network layer may still have transport behaviour required by its protocol, so inspect the actual client configuration and instrumentation. Backoff and jitter can reduce the risk that many clients retry together. Jitter means adding variation to the wait rather than making every client repeat at the same instant. Neither mechanism creates additional time or authority to repeat a business action. Each attempt must still fit within the original deadline and the capacity policy.

A write introduces a harder question. What if an application created a maintenance notification or changed a sales order, but the connection closed before the response arrived? That does not mean the change was rolled back. A deadline describes how long the caller is willing to wait, not whether the side effect happened. An uncertain write requires a supported reconciliation or idempotency contract, not the read-retry pattern from this lesson. The existing safe handoff lesson explores that different problem.

## Decide what happens when the deadline passes

Suppose the reservation reply finally arrives after the user deadline. In an interactive request, I would not send a second answer pretending it was the original timely response. We have to decide whether the late result can be retained for an authorised later operation, or discarded. A new user request may have a new evidence requirement. An old answer cannot be substituted blindly when the order's status or the user's permissions may have changed.

Some tasks are too long to solve under a useful interactive deadline. A batch reconciliation over thousands of records might legitimately need minutes. Instead of keeping a user waiting behind an open network connection, I would consider a durable background job with a short acknowledgement, a job identifier and an independently defined completion and recovery policy. The user can see that the work is pending. We are changing the service contract, not secretly extending the original interactive deadline. If the system fails after acknowledging durable acceptance, it needs a way to recover that accepted work.

To implement the interactive pattern, use deadline propagation, per-call limits and cooperative cancellation where the available clients support them. A downstream application has to handle cancellation in its own work. Stopping the waiting caller may not stop a spawned worker or remote transaction. Measure how often cancellation is actually honoured. Record requests that were stopped before an attempt, those that reached a timeout, those that failed validation and those with late results. Also record the total rate of useful and timely answers. A team can reduce its reported latency simply by dropping more difficult requests, so latency on completed responses alone is not enough.

I would test the simplest case with no live model and no remote service. The original small exercise already shows when a retry fits using fixed durations. The additional practice introduces a prepared clock observation after backoff and after a call returns, so we can distinguish a planned retry from a permitted operation at the time it actually starts. Later, use a controlled integration test to see whether the chosen client honours its cancellation contract and whether downstream work stops. The prepared clock is not a production latency benchmark.

My mental model is one clock, one reserve, one owner for retries. The clock tells us whether another step is still useful. The reserve protects the user's final answer. The retry owner prevents each component from assuming it may spend somebody else's time. If we cannot verify the reservation in the agreed time, the honest outcome is an unverified reservation with the appropriate next step. The application does not become more intelligent by continuing to call tools after it can no longer fulfil the original promise.
---

## After listening: build a tiny time budget

**Operating context.** Use this pattern for a person waiting on an interactive request that crosses a few services. A background batch has a different deadline: it can report a job reference now and retry later under its own run policy. Do not make the person wait for that batch.

**Problem and constraints.** Independent per-call timeouts do not cap total wait. In this exercise the whole request gets 1,500 milliseconds. Keep 200 for a fallback, cap each tool read at 350, wait 40 before retrying, and only start an attempt when at least 120 milliseconds remain for it. The example does not sleep, call a model, write to an external service or measure these numbers. The second read succeeds by construction if there is enough time to try it.

Download [the local Python exercise](/assets/examples/ai-deadline-budget/retry_budget.py). Before each command, calculate whether there is enough time to retry. The first read times out unless you pass a different result.

~~~bash
python3 retry_budget.py --spent 500
python3 retry_budget.py --spent 800
python3 retry_budget.py --spent 790
python3 retry_budget.py --spent 500 --first denied
~~~

**Expected result.** With 500 already spent, there is enough time for retry. With 800 spent, there are 150 milliseconds left for the retry and its pause, which is ten milliseconds short. With 790 spent, the example is exactly at the boundary and allows a retry capped at 120 milliseconds. A denied read stops after one attempt regardless of the remaining time.

### Choose the implementation

In one application, calculate deadlines with a monotonic clock and pass a capped timeout to the client for each call. Do not use a fresh full timeout after every attempt. For service-to-service calls, check how your client sends the remaining budget and how downstream code handles cancellation. The [gRPC deadline guide](https://grpc.io/docs/guides/deadlines/) explains propagation and language differences. Start with a clear retry owner at one layer; retries at several layers can multiply load. Use backoff and jitter where needed to avoid many clients retrying together. [Amazon Builders' Library](https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/) explains the trade-offs.

In production, reserve time for the reply path, check the clock again after waiting and stop work when it is no longer useful. The reserve is not a guarantee if an outbound call ignores its timeout or a dependency doesn't cancel. Pick limits from service measurements and the user's tolerance, not the numbers in this example.

**Practice check.** What should an assistant say if the retry doesn't fit? Report that the reservation could not be verified. Do not tell the clerk the stock is short: that's a different result.

**Related:** [Before You Ask an AI Agent to Try Again](/labs/ai-ready/video-lessons/safe-multi-agent-handoffs/) covers unknown outcomes for writes. [Module 4: Engineering practice](/labs/ai-ready/video-lessons/#4-engineering-productivity-and-real-adoption) covers operating decisions and handoffs.


## After listening: observe the clock again

This second local fixture is different from the first fixed-duration exercise. It supplies the elapsed times actually observed in a prepared request clock, including the first tool response, the actual backoff duration and a second response. The deadline for evidence work is 1,300 ms of a 1,500 ms request, with a 200 ms reply reserve. The response does not create a reservation; a valid `found` fixture only models reading a record, and `not_reserved` models an authoritative negative read. In practice the application would additionally validate the order identity, evidence, freshness and permission before answering. This simulator does not sleep, measure real latency, execute a model, implement transport cancellation, or test actual SAP or network behaviour.

```text
request deadline: 1500 ms
    evidence work until 1300 ms
      initial lookup -> capped tool read -> classify result
      timeout -> check planned pause + minimum retry
              -> observe actual clock after pause
              -> retry only if still useful
      denied / valid result -> no retry
    reserved reply path: 200 ms
```

Save as `observed_budget.py` and run `python3 observed_budget.py` with Python 3.10 or newer.

```python
from dataclasses import dataclass

TOTAL, RESERVE, LIMIT, MIN_CALL, BACKOFF = 1500, 200, 350, 120, 40

@dataclass(frozen=True)
class Observation:
    duration: int
    outcome: str

def decide(spent, first, paused, second):
    deadline = TOTAL - RESERVE
    if (type(spent) is not int or not 0 <= spent <= TOTAL
        or type(paused) is not int or paused < 0
        or any(type(o.duration) is not int or o.duration < 0
               or o.outcome not in {"found","not_reserved","denied","timeout"}
               for o in (first, second))):
        return "invalid fixture", (), spent
    limits = []
    def attempt(now, observation):
        if now > deadline:
            return "reply reserve breached", now
        allowance = deadline - now
        if allowance < MIN_CALL:
            return "insufficient time", now
        cap = min(LIMIT, allowance)
        limits.append(cap)
        end = now + observation.duration
        if end > deadline:
            return "reply reserve breached", end
        if observation.duration > cap:
            return "call cap breached", end
        if observation.outcome == "found":
            return "reservation read", end
        if observation.outcome == "not_reserved":
            return "not reserved", end
        return observation.outcome, end

    result, now = attempt(spent, first)
    if result != "timeout":
        return result, tuple(limits), now
    if deadline - now < BACKOFF + MIN_CALL:
        return "retry cannot fit", tuple(limits), now
    # The observed pause may run longer than the requested 40 ms.
    now += paused
    result, now = attempt(now, second)
    return result, tuple(limits), now

def checks():
    count = 0
    timeout = Observation(350,"timeout")
    found = Observation(100,"found")
    def check(actual, expected):
        nonlocal count
        assert actual == expected, (actual,expected)
        count += 1

    check(decide(500,timeout,40,found),("reservation read",(350,350),990))
    check(decide(800,timeout,40,found),("retry cannot fit",(350,),1150))
    check(decide(790,timeout,40,found),("reservation read",(350,120),1280))
    check(decide(790,timeout,50,found),("insufficient time",(350,),1190))
    check(decide(790,timeout,40,Observation(120,"found")),
          ("reservation read",(350,120),1300))
    check(decide(790,timeout,40,Observation(121,"found")),
          ("reply reserve breached",(350,120),1301))
    check(decide(500,Observation(360,"found"),40,found),
          ("call cap breached",(350,),860))
    check(decide(800,Observation(501,"found"),40,found),
          ("reply reserve breached",(350,),1301))
    check(decide(500,Observation(30,"denied"),40,found),("denied",(350,),530))
    check(decide(500,Observation(30,"not_reserved"),40,found),("not reserved",(350,),530))
    check(decide(500,found,40,found),("reservation read",(350,),600))
    check(decide(1181,timeout,40,found),("insufficient time",(),1181))
    check(decide(1180,Observation(120,"found"),40,found),("reservation read",(120,),1300))
    check(decide(500,timeout,40,timeout),("timeout",(350,350),1240))
    check(decide(500,timeout,500,found),("reply reserve breached",(350,),1350))
    check(decide(500,Observation(20,"timeout"),40,found),("reservation read",(350,350),660))
    check(decide(500,Observation(20,"timeout"),40,Observation(351,"found")),
          ("call cap breached",(350,350),911))
    check(decide(500,timeout,-1,found),("invalid fixture",(),500))
    check(decide(500,Observation(10,"error"),40,found),("invalid fixture",(),500))
    check(decide(1400,timeout,40,found),("reply reserve breached",(),1400))
    check(decide(1501,timeout,40,found),("invalid fixture",(),1501))
    print(f"{count} checks passed")

if __name__=="__main__":
    checks()
```

Expected: `21 checks passed`. With 790 ms previously spent, the first attempt ends at 1,140 ms. A 40 ms pause allows a 120 ms retry; a 50 ms pause leaves only 110 ms so it stops. A result received beyond the call cap or evidence deadline is explicitly classified, not counted as timely success. Nine deliberately faulty variants were rejected in local checks. A pre-existing overrun or delayed pause can already breach the reply reserve; the application should report that limitation rather than pretend it still guarantees a timely answer.

The [Python monotonic clock documentation](https://docs.python.org/3/library/time.html#time.monotonic) explains the elapsed-time clock. The gRPC and AWS documentation linked above describes deadlines, propagation, cancellation, retry ownership and backoff. Verify the real transport and downstream cancellation before applying these illustrative limits to production.

## Update log

- 25 December 2026: expanded the spoken narrative on shared deadlines, actual clock observations after backoff, nested retry ownership, read versus uncertain write, and interactive versus background contracts. Preserved the original fixed-budget exercise and added a tested observed-clock fixture. Reviewed gRPC, AWS and Python primary documentation; no live service, SAP or model test was performed.
