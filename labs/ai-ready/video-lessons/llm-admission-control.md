---
layout: course-lesson
title: "Your Self-Hosted LLM Must Learn to Say No"
description: "Practical AI inference admission control: KV cache, overload, deferral, goodput and task priorities, with an illustrative SAP AMS workload."
permalink: /labs/ai-ready/video-lessons/llm-admission-control/
study_course: videos
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_reviewed: 2026-12-12
evidence_review_mode: selective_or_heuristic
review_method: "Agent page-level editorial review: Review inference workload assumptions, overload and fairness; reviewed version-specific serving limits and added paper-only admission comparisons. No hardware performance claim. Original recordings were not independently rechecked; no live SAP or vendor experiment claimed."
search_intent: "LLM inference admission control goodput and enterprise workload priorities"
last_modified_at: 2026-12-30
hide_global_cta: true
tags: [ai, inference, admission-control, kv-cache, latency, cost, gpu, sap, video-learning]
career_impact: mapped
career_skills: [ai-business-value, ai-evaluation, delivery-observability]
# ai-discovery-managed:start
structured_data:
  type: TechArticle
primary_topic: "ai-architecture"
ai_sidecar: "/ai/pages/labs--ai-ready--video-lessons--llm-admission-control.json"
semantic_links:
  - type: "same_domain"
    title: "Not Every Agent Decision Needs a Language Model"
    url: "/labs/ai-ready/video-lessons/decision-models-before-llms/"
  - type: "parent_context"
    title: "AI Engineering: Design, Test and Operate AI Agents"
    url: "/labs/ai-ready/video-lessons/"
  - type: "same_domain"
    title: "Follow One Request Before You Change the Model"
    url: "/labs/ai-ready/engineering/observability/"
  - type: "same_domain"
    title: "A Cheap Model Can Still Run an Expensive Agent"
    url: "/labs/ai-ready/video-lessons/agent-caching-task-economics/"
  - type: "same_domain"
    title: "Documentation for Humans and Agents: Small, Clear, Verifiable"
    url: "/labs/ai-ready/video-lessons/agent-first-documentation/"
  - type: "same_domain"
    title: "Your AI Agent Used a Token. Who Actually Did the Work?"
    url: "/labs/ai-ready/video-lessons/agent-identity-delegation/"
# ai-discovery-managed:end
---
# Your Self-Hosted LLM Must Learn to Say No

**Principle: admit work only when the service has a credible way to finish it within the time and resource limits that matter.** A request that is technically accepted but cannot produce a useful result in time has not helped the business. We need to distinguish the decision to accept a request from the actual work of running a language model.

Start with the architecture of an inference service. Inference is the process of using a trained model to produce a result from new input. An application sends a request through an interface, often an HTTP API. A gateway can check the identity, task policy and available capacity before the request reaches the serving engine. If the request is allowed to wait, a queue retains it. A scheduler decides when work in that queue can run. A worker runs the model on the available computing resources, and the application receives the result. These responsibilities can live in a single process or several services. They still represent different engineering decisions.

The admission controller is the component that decides whether the system should accept more work under its current conditions. It may accept a request for immediate service, retain it in a bounded queue, or decline it with an explicit next step. This is not a language-model function. The scheduler and serving engine then make decisions about using the resources they manage. One cannot substitute for the other. A queue that schedules jobs efficiently can still contain more work than the service will deliver on time. A gateway that accepts every request does not remove that limit by promising to retry later.

What makes serving a large language model different from many ordinary APIs? In a common autoregressive transformer, there are two important parts of generation. First the model processes the input tokens, which may represent a short question or several pages of context. This part is called prefill. Then the model produces further tokens using the context and the tokens it has already generated. This part is called decode. The engine can retain intermediate attention information in what we call the key-value cache, or KV cache, so it does not need to reconstruct all of that information for each new token.

Think of a translator reading a long brief before starting the answer, then dictating the translation one phrase at a time. Reading the brief and producing the answer require different kinds of time and resources. A real model server can combine parts of different requests into batches, and its memory use depends on the model and serving implementation. The analogy is useful because it explains why two requests can cost very different amounts of work even when both arrive at the same endpoint.

There are also different ways to measure the time. The time to first token is the elapsed time until the generation begins to become visible to the consumer, from the defined request-start point. The time between output tokens tells us about the pace of the continuing response. The time when the complete usable result reaches the application is yet another measurement. For a support engineer who must read a proposed investigation and check its evidence, the first visible word is not completion. We can improve one of these timings while making another worse.

So when we discuss capacity, do not ask only how many requests the server can handle. Ask how much input work is waiting, what output and memory commitments are already active, and how long the business can wait for the finished result.

## Four requests at the loading dock

Let us put this principle into a small enterprise example. A shipment has a departure deadline in three minutes. The dispatcher needs a short explanation of missing customs information. The explanation will not authorize the shipment to leave; it helps the responsible person identify which evidence to check. A manual checklist remains available. If the result arrives just after departure, a technically correct answer may no longer be useful.

We will simplify the model service to a single worker that cannot interrupt a job after it starts. In this paper example all four requests arrive together. The time estimates are known exactly, and the deadlines represent the latest completion times we are willing to accept. Imagine that they already leave room for the next business action. None of these figures is a measured inference speed.

The customs explanation needs two minutes and is due at minute three. The training pack for the next shift takes five minutes and is due at minute nine. A stock report takes two minutes and must be ready at minute four. A comparison of exports takes four minutes but is due at minute three.

The training pack happens to be first in the arrival order, followed by the others. If the system simply accepts the queue and runs it in that order, the first result is ready at minute five. By then the customs and stock deadlines have passed. All four requests were valid work, but only one would be completed in time. We could celebrate the number of requests accepted at the gateway, although the business received three results too late.

Look at the export comparison separately. Even on a completely free worker, four minutes of service cannot fit into a three-minute window. A faster embedding tool or a larger queue would not fix that arithmetic under these assumptions. The proper outcome is an early decline or an agreed alternative, not another promise to complete later.

## Put the decision before the model

How do we turn that reasoning into an application? At the entrance, I would first confirm the requester and the permitted task. Access control and admission control answer separate questions. The requester may be allowed to see the shipment, but the inference service may still be unable to perform the work in time. Refusing because capacity is unavailable does not imply that the permission check failed.

The request contract should identify its task class, the tenant or application responsible for it, the relevant time limit, and a maximum permitted output. The gateway can estimate the size of the input using the tokenizer of the model and the actual message format. A token count obtained before adding system instructions, retrieved material or tool definitions may not represent the request that will reach the model. The rule needs to account for the complete prepared input, not just the sentence the user typed.

We cannot know the exact future generation length, so we need a bounded maximum and measurements from related workloads. A request for a short category label is not the same as one that asks for an extensive report. Estimate time and resource demand using the relevant model and input/output ranges. The estimate does not establish a guarantee. If the model or context-building process changes, collect the corresponding timings again.

A simple gateway can maintain two independent ceilings. One limits the number of outstanding requests, including queued and active work. The other limits the amount of prompt work waiting for prefill. The distinction becomes useful even with a small number of requests. Suppose the service has two outstanding jobs, and it allows three. The first is processing a six-thousand-token prompt. The second is already generating its answer. It no longer needs the original prefill work, but it is still an active request and may occupy cache memory.

Give the prefill accounting an illustrative limit of nine thousand tokens. A new four-thousand-token prompt fits under the request-count ceiling, because it would be the third request. But adding it to the six thousand already counted would exceed the prefill budget. A different request with a two-thousand-token prompt would fit both of those limits. It might still fail a memory check, a tenant quota or a deadline check. Neither of the two limits tells us everything.

There is a particularly interesting detail in a real serving engine. While a long prompt is processed in parts, the frontend may not have an accurate current view of how much processing remains. If we do not have reliable progress information, we may deliberately keep counting the whole prompt until the prefill phase has ended. Even if five thousand of its six thousand tokens have been processed, the conservative counter can still charge six thousand. This avoids treating uncertain capacity as free. It can also refuse a request that the engine might actually have been able to handle. That is a choice to measure, not a strategy to accept without question.

In the December 2026 documentation for vLLM version zero point thirty-six, we can see this distinction implemented through separate limits for outstanding requests and prompt-token backlog. The serving process exposes metrics to observe admissions and rejections. Its scheduler has additional settings for active sequences and the amount of work in a scheduling step. Those controls are useful building blocks, but they do not know our shipment deadline or our organization's rules for prioritizing users. Our application still has to determine which result would be useful and which alternative is permitted.

For transformer serving, consider the KV cache and memory footprint as separate constraints too. The two-thousand-token request might fit a prefill budget yet ask for such a long output that the engine could not serve it with the other active requests. A prefix-cache hit may reduce actual input computation, but a gateway should not assume a hit occurred without evidence. And a configured token limit is not a portable measurement of GPU memory. The actual cost depends on the model architecture, cache implementation, data type, output length and concurrent work.

This is why I prefer to build a small admission policy before adding a complicated scheduler. Start with bounded queues and known task classes. Use measurements to decide whether a long input, a burst or a long generation is the main problem. In an engine that supports chunked prefill, splitting long input processing into smaller steps can make it easier to share computation with ongoing generation. That changes a scheduling trade-off; it does not make capacity unlimited or guarantee a particular latency. Compare the result against the same workload rather than assuming that a different engine setting is an improvement.

## Decide what can wait

Return to the four requests at the loading dock. Start the customs explanation first. Under our exact paper assumptions, it finishes at minute two. Then start the stock report, which finishes at minute four. The training pack can run next and finish at minute nine. The export comparison cannot meet its own deadline, so decline it immediately and offer the approved alternative.

Now we get three timely results out of four original requests instead of one. The fourth remains visible in the denominator. We have not acquired another GPU or improved the model. We have made a different decision about the workload. If we counted only accepted requests, the second policy would appear to achieve one hundred percent success while hiding the business task it could not serve.

Try changing one assumption. The customs explanation takes three minutes rather than two. It still meets its deadline, but the stock report now finishes at minute five and misses its own. The training pack also becomes late under that same order. The schedule was feasible under its estimates, not under every possible execution time. An admission policy needs room for uncertainty and the time required to deliver a result to the application. A real design might decline one request earlier, adjust the workload, or use an authorized manual alternative.

Now consider a new urgent request that arrives while the training pack is running. Moving it to the top of the queue cannot make the current job stop. We would need a serving capability that can actually interrupt work, a slot reserved for the urgent class, or sufficient spare capacity. Preemption means interrupting a job and making it eligible to resume or recompute later. It has a cost and depends on the particular serving engine. Do not assume that a business priority flag itself will give a request immediate execution. The separate two-worker exercise after listening demonstrates this issue without a real GPU.

We should also protect the work that we have already accepted. If every new urgent request is put in front of the training pack, the training pack may never finish. Reserve a share of capacity for lower-priority work where the service commitments justify it. Consider per-tenant limits, fair queueing, or dedicated batch times. A class of work should not monopolize the shared pool merely because its client repeatedly marks every request urgent. The trusted priority comes from the application policy, not the prompt.

What should the caller see when the service refuses? If the gateway retains a job in a queue, return a durable reference and a way to learn its state. If it does not retain the request, tell the caller clearly. An overloaded server may respond with a temporary refusal and suggest waiting before another attempt. The caller has to check whether there is still time, whether retrying is permitted, and whether another operation is already running. A requested delay is not a promise of future capacity. A tight loop that resubmits declined requests can make the overload worse.

This also matters when an agent performs several operations to complete one task. Suppose the model call uses the whole business time budget before the agent even reaches a necessary read tool. The first model response might satisfy the inference endpoint's latency target, although the complete support investigation cannot finish in time. Use the original task deadline across its steps. Do not give each tool call a fresh full time budget. When the operation has an uncertain effect, follow the earlier recovery rules rather than automatically starting over.

How would I evaluate the policy? Count all eligible arrivals, the completed tasks that were actually useful and finished within their deadline, and the visible reasons for declines or delays. Useful completions per unit of time are often called goodput. It is a different measure from raw token throughput or the percentage of accepted jobs that finish. Keep the service-level fraction of all arrivals separate from the rate of useful completions. Compare priority groups and tenants so the average does not hide starvation. Record the queue delay, model service time, first output, full task completion, and cost per accepted business result.

Trace the failure backward. If the request never ran, examine admission and estimated capacity. If it waited too long, examine the queue, scheduling and competing commitments. If it started promptly but ran too long, examine actual workload, output limits and serving resources. If the model completed but its answer could not be used, investigate the task's quality or downstream process. Different failures call for different changes.

The mental model is the front door, the waiting room and the workshop. The front door decides what the business can accept. The waiting room protects the order and age of accepted work. The workshop spends real computation and memory. Before increasing the number of people admitted through the front door, work out which of those three places is limiting the useful outcome.

---

**After listening**

<h2 id="speak-it-through">Speak it through</h2>

Close the article and take about a minute to answer aloud in English. A batch queue is full. A short urgent job can still finish on time if it starts now, while another request cannot meet its deadline even on an idle worker. Tell a product manager how you would handle the two.

<details>
<summary>What to listen for in your answer</summary>
<p>Apply a priority set by the application, not by wording in the request. Start the feasible urgent job if it fits without violating the policy; decline the impossible deadline early. Check deadline misses and whether lower-priority work still gets served.</p>
</details>

**Source:** [Harshul Jain (Audible) and Parv Khatri (SAP), "Your Self-Hosted LLM Needs to Say No"](https://www.youtube.com/watch?v=ntVpbyDTYaQ), AI Engineer, 9 November 2026 (52 min). [Searchable transcript](https://ainotes.us/summary/your-self-hosted-llm-needs-to-say-no-harshul-jain-parv-khatri-audible-sap) · [Talk overview](https://aietalks.com/talks/your-self-hosted-llm-needs-to-say-no).

## Build the decision before you connect a model

In the dispatch case, the dispatcher uses the shipment application. The application checks access and sends the deadline and task class to the gateway. Only a scheduled job reaches the worker, which calls the model server and returns the result to the application. Put the gate inside the application if one client owns all the traffic. Give it a shared view of slots when several applications use the same serving pool.

Start with a replay in Python; no packages, GPU, key or model server are needed. When moving to a real gateway, make capacity reservation and queue insertion atomic so two requests cannot both take the last slot. Recheck deadline and capacity when taking an item from the queue; enforce a queue age and output limit separately. Record estimated and actual completion times and the reason for any decline. Start with these measurements before adding a more complex scheduler.

If the gateway exposes an HTTP interface, define three distinct outcomes. A service that retains a queued job should return a job identifier and a way to check its state. If it does not retain the job, don't give the caller the impression it will run. HTTP [429](https://www.rfc-editor.org/rfc/rfc6585.html#section-4) is for rate limiting; temporary service overload may be reported as [503](https://www.rfc-editor.org/rfc/rfc9110.html#section-15.6.4). Even if the server suggests when to retry, the caller should stop when there is no longer enough time.

## Why request counts are misleading

Two requests may look identical to a rate limiter but impose very different GPU load.

- A short question with a 100-token response has a different serving cost from a 12,000-token context followed by a long generated report.
- A generation uses a **KV cache** to retain attention-related state across tokens. Its memory demand depends on the model, token counts, batching and serving implementation.
- The server does not know the final generated length at the moment of acceptance.
- A paused or interrupted agent can retry, generating bursts that defeat a simple average requests-per-second budget.

This explains why **request rate** alone is a weak capacity signal. A workload-aware admission policy may consider estimated tokens, model/tenant, active sessions, queue pressure, memory limits, deadlines and priority.

<figure>
<img src="/assets/img/articles/llm-admission-gate.svg" alt="Urgent SAP incident diagnosis and bulk data labelling reach a model admission controller that checks priorities, session and KV-memory budgets, and queue pressure. Requests are admitted to GPU inference, deferred for later retry, or rejected before allocation." width="1200" height="510" loading="lazy" decoding="async">
<figcaption>Admit, defer and reject are distinct operating decisions. Early rejection protects capacity but can also reduce completed work if the policy is too aggressive.</figcaption>
</figure>

### Paper exercise: admission by count and by prompt backlog
{: #check-two-admission-limits}

<figure>
  <img src="/assets/img/articles/llm-two-admission-limits.svg" width="340" height="382" loading="lazy" decoding="async" alt="Two outstanding requests: one prefill prompt of 6,000 tokens and one decoding job. A third request of 4,000 tokens fits the three-request ceiling but exceeds the 9,000-token prefill limit. A separate 2,000-token candidate fits both example limits. Neither result checks memory or task deadline."/>
  <figcaption>The request ceiling and prompt backlog ceiling protect different things. A result that passes both is eligible for further checks, not automatically a safe commitment.</figcaption>
</figure>

**Version-specific example, reviewed 30 December 2026.** The [vLLM 0.36.0 serving reference](https://docs.vllm.ai/en/v0.36.0/cli/serve/#schedulerconfig) documents two API-server admission limits: `--max-num-queued-reqs` counts outstanding waiting and running requests across the ranks managed by that server process; `--max-num-queued-tokens` limits accounted prompt tokens in the prefill phase. Both are documented as returning HTTP 503 when the relevant limit prevents admission. Despite the first flag's name, it is not simply the length of a waiting queue. The second may count a partially processed prompt conservatively at its original length until prefill completes. The engine's [scheduling controls](https://docs.vllm.ai/en/stable/configuration/optimization/) and memory limits are separate. Verify the installed release and its documented behavior instead of copying flags from a different version.

The documentation describes a rule of thumb using a latency target and measured prefill throughput to size a backlog cap. That is a planning relationship, not a proof of the time to first token, particularly with mixed requests, contention, changes in cache hits and partial prefill accounting. Measure the actual latency distribution and rejection reasons. The [0.36.0 metrics reference](https://docs.vllm.ai/en/v0.36.0/usage/metrics/) documents `/metrics`, including `vllm:admission_rejections` and the first-token and inter-token latency histograms. Combine these measurements with your own task outcome and deadline record, without logging confidential prompt content.

This offline model deliberately resembles only the two accounting limits, not the vLLM scheduler. It uses prepared snapshots of outstanding requests; all are for one serving pool. A request still in prefill contributes its full prompt length, even if a progress field says some tokens have been processed. A decoding request contributes to the count but not to the prefill total. No computation, cache allocation, batching, preemption, routing or actual deadline is simulated. The exact limits of three requests and nine thousand prompt tokens are teaching values, not recommended server settings.

Save as `two_limits.py` and run `python3 two_limits.py`. Each candidate is an independent decision against the supplied snapshot; this function does not reserve a slot. A real admission service needs an atomic snapshot/reservation update or another demonstrated concurrency mechanism.

~~~python
def screen(outstanding, candidate_tokens, request_cap=3, prefill_cap=9000):
    if (type(candidate_tokens) is not int or candidate_tokens <= 0
            or type(request_cap) is not int or request_cap < 1
            or type(prefill_cap) is not int or prefill_cap < 1):
        raise ValueError("positive integer limits and prompt size required")
    seen, backlog = set(), 0
    for request_id, phase, prompt, processed in outstanding:
        if (request_id in seen or phase not in {"prefill", "decode"}
                or type(prompt) is not int or prompt <= 0
                or type(processed) is not int or not 0 <= processed <= prompt):
            raise ValueError("invalid outstanding request")
        seen.add(request_id)
        # Deliberately charge the full prompt until its phase changes.
        if phase == "prefill":
            backlog += prompt
    issues = []
    if len(outstanding) + 1 > request_cap:
        issues.append("request ceiling")
    if backlog + candidate_tokens > prefill_cap:
        issues.append("prefill ceiling")
    return tuple(issues)


busy = (("P", "prefill", 6000, 0), ("D", "decode", 1000, 1000))
partial = (("P", "prefill", 6000, 5000), busy[1])
done_prefill = (("P", "decode", 6000, 6000), busy[1])

assert screen(busy, 4000) == ("prefill ceiling",)
assert screen(busy, 2000) == ()
assert screen(busy, 3000) == ()       # exactly the example bound
assert screen(busy, 3001) == ("prefill ceiling",)
assert screen(partial, 4000) == ("prefill ceiling",)
assert screen(done_prefill, 4000) == ()
assert screen(busy, 100, request_cap=2) == ("request ceiling",)
assert screen(busy, 4000, request_cap=2) == ("request ceiling", "prefill ceiling")
assert screen((), 9000) == ()
assert screen((), 9001) == ("prefill ceiling",)
assert screen(busy + (("X", "decode", 50, 50),), 100) == ("request ceiling",)
print("11 two-limit admission checks passed")
~~~

The empty tuple means neither of these two illustrative limits rules out the candidate. It is not an admission decision covering all capacity and business constraints. In particular, the model does not reserve output memory or check whether a result can still meet the task deadline. The original four-request replay and the reserved-worker exercise below answer different questions. They remain necessary for understanding the operational policy.


## The three decisions

| Decision | What it means | When it helps | What can go wrong |
| --- | --- | --- | --- |
| **Admit** | Accept now; reserve or schedule serving capacity | Enough capacity for useful work within its deadline | A long generation consumes more resources than expected |
| **Defer** | Ask the caller to try later or wait in a bounded queue | The task is valid but not urgent; capacity may return | A delayed task misses a business deadline |
| **Reject** | Decline now without allocating GPU memory | A request cannot be served acceptably under current constraints | Over-rejection hurts availability and customer experience |

A queue can hide missed deadlines. Limit its size and how long a task can wait. Tell the caller which refusals are temporary, and bound retries so they don’t add another burst. If a late result is useless, say so rather than keeping the caller waiting.

## Why the SLA belongs to the task, not only the model endpoint

Consider two workloads on the same private inference cluster.

**Task A — SAP AMS incident triage.** An on-call engineer needs a summary of a failed interface and the next authorized read. It must be useful during active support.

**Task B — Batch master-data classification.** A scheduled job labels 20,000 synthetic product descriptions. Most outputs can be processed later without business damage.

If Task B launches hundreds of concurrent LLM calls, raw first-in-first-out scheduling may slow Task A just when it matters. But Task A should not get unlimited priority either: a noisy tenant can monopolize the cluster.

The correct architecture separates **business priority**, **per-tenant budget**, **data sensitivity** and **operational deadline**. Those are policy inputs, not intuitive judgments by a chat model.

### An illustrative workload contract

~~~json
{
  "workload": "synthetic-sap-incident",
  "tenant": "sap-ams-demo",
  "priority": "high",
  "deadline_ms": 10000,
  "estimated_input_tokens": 3000,
  "max_output_tokens": 400,
  "requested_concurrency": 1,
  "fallback": "defer_or_human",
  "production_data": false
}
~~~

This is a training example, **not** a vLLM, SAP BTP or cloud-provider API. Enforce policy at the serving gateway. Do not assume a prompt saying “urgent” is a trustworthy priority signal.

## Check which requests the policy completes

A policy that accepts only easy requests may report excellent latency and high success among *accepted* requests, while neglecting most users.

Measure the complete workload, including work that was deferred or rejected.

| Metric | Useful question |
| --- | --- |
| **SLA goodput** | How many useful tasks finish within their deadline per unit time? Report the fraction of all arrivals meeting the SLA separately. |
| **P95 time to first token (TTFT)** | How long do admitted requests wait before the first visible output? |
| **End-to-end task completion** | Did the SAP investigation finish in time, not just one model call? |
| **Rejection/defer rate** | How many valid requests never ran or missed a useful window? |
| **Fairness by tenant and task** | Did bulk or high-priority traffic starve the rest? |
| **GPU/cache utilization** | Are we preserving capacity without unacceptable idle time? |
| **Cost per useful completed task** | Did the policy improve business value rather than a vanity throughput metric? |

The speakers present experimental results, including a notable latency improvement under selected admission policies. These are **speaker-reported demonstrations** with particular workloads and hardware, not portable capacity targets for SAP projects. Reproduce the baseline using your own traffic before claiming savings.

## SAP architecture options

**Option 1 — Fully managed LLM provider.** The provider operates the serving fleet. Your application still needs task budgets, concurrency controls, retries, and degradation handling. You may not control admission inside its inference engine.

**Option 2 — Self-hosted model behind a gateway.** You control model placement, hardware, capacity policy, data routing and performance measurements. You also own GPU operations, scaling, upgrades, failures and cost. This is appropriate only when data residency, predictable throughput, latency, or economics justify it.

**Option 3 — Hybrid routing.** Small/low-risk work can run on one model or local serving tier; exceptional or complex investigations may use an approved alternative. The selection must respect data policies and cost limits; fallback cannot silently send private SAP data to an unauthorized provider.

For a first SAP AI pilot, **a hosted model with clear task budgets may be simpler**. Self-hosting is a product and operating-model decision, not an automatic security or cost advantage.

## Try it: replay four requests on one worker

Download [admission-queue.py](/labs/ai-ready/video-lessons/examples/admission-queue.py) to a folder, open a terminal there and run:

~~~bash
python3 admission-queue.py
~~~

All four requests arrive together; the worker can run one at a time and cannot pause a job once it starts. The training pack takes five minutes and is due at minute nine. The customs form takes two and is due at three. Stock takes two and is due at four. The late export takes four and is due at three. Predict the outcomes before you run the script.

With first-in, first-out, the training pack finishes on time; the other three miss their deadlines. The second policy starts the customs form, queues stock and training, and declines the late export. It finishes three of the four original jobs on time, not three out of three. The declined request stays in the count. Here, “queue” means the service holds a job. It does not tell the caller to keep retrying.

Now change the customs form from two to three minutes. The customs form still meets its deadline, but stock can no longer finish by minute four. The script also checks this variation. If capacity estimates are uncertain, leave room for that uncertainty rather than promising every queued result. This is a fixed batch with known durations, not a production model server or a GPU benchmark.

## A priority label cannot free a busy worker

**Principle:** If an urgent task cannot wait for a running job to finish, queue priority is not enough. Check whether you need capacity it can actually use.

The problem is that a shared queue cannot interrupt work that has already started. Suppose an internal support assistant shares two workers with a team classifying product descriptions. At nine o’clock, two long classification jobs take both workers. A minute later, an engineer asks for a summary of a failed interface. The request goes to the front of the queue. It still has to wait: the workers cannot interrupt their current jobs. By the time a worker is free, the engineer’s decision window has passed.

Now keep one worker free for incident work. The summary can start when the engineer asks for it, but one classification job has to wait. On a quiet morning, that trade-off is easy to miss. If there is no incident, the reserved worker remains empty and the batch takes longer for no immediate benefit.

I would start with a shared queue if measured job times are short enough. Consider a reserved slot when a late reply has a clear cost and ordinary jobs can occupy all workers longer than the incident can wait. A third option is to let batches borrow the slot for short work that can finish in time. But once long work starts, calling that capacity “reserved” does not make it available.

The thing to remember is that priority decides who goes next. It cannot decide when next becomes possible.

### After listening: compare two workers with one reserved slot

Save this as `reserved_slot.py` and run `python3 reserved_slot.py`. Both batch jobs arrive at minute zero and each takes eight minutes. The incident arrives at minute one, takes one minute and is due by minute three. Both policies have two workers and jobs cannot be interrupted. At the incident’s arrival, it is the next request to run, even when it has to wait.

~~~python
def finishes(reserve, include_incident=True):
    free_at = [0, 0]
    batch_slots = [0] if reserve else [0, 1]

    def place(arrival, duration, slots):
        slot = min(slots, key=lambda i: (free_at[i], i))
        free_at[slot] = max(arrival, free_at[slot]) + duration
        return free_at[slot]

    first = place(0, 8, batch_slots)
    second = place(0, 8, batch_slots)
    incident = place(1, 1, [0, 1]) if include_incident else None
    return first, second, incident

assert finishes(False) == (8, 8, 9)
assert finishes(True) == (8, 16, 2)
assert finishes(False)[2] > 3
assert finishes(True)[2] <= 3
assert finishes(False, False) == (8, 8, None)
assert finishes(True, False) == (8, 16, None)
print("Six capacity checks passed")
~~~

Try letting both batch jobs start in both modes. The reserve policy should then fail its deadline check. For a different decision, move the incident deadline to minute nine. Both policies now meet it on this input. Would you still reserve capacity?

For an analogy in a real service, [AWS Lambda reserved concurrency](https://docs.aws.amazon.com/lambda/latest/dg/configuration-concurrency.html) can keep part of an account’s concurrency for one function, even when it is not used. This exercise does not run Lambda or an inference engine. In a real model service a worker slot is only an approximation: check GPU memory, batching, the length of requests and whether your serving stack can actually interrupt work.

## Take it further: test burst traffic

Start with **synthetic arrivals**, not real customer records. Design three types of requests: urgent incident, ordinary support question, and batch data classification.

1. Generate a 100-request trace: include long/short contexts, high/low priority and a burst of 30 calls within a short window.
2. Simulate a server with a fixed number of concurrent slots and bounded queue. Estimate service time per task from input/output token categories.
3. Compare **FIFO**, **fixed concurrency only**, and **priority + deadline + defer/reject**.
4. Count tasks that finish within their individual deadlines. Include rejected and deferred arrivals in the denominator; report fairness separately.
5. Repeat with urgent traffic tripled. Verify that the policy still honors per-tenant caps.
6. Challenge the design: what happens if every client marks itself urgent, or if the model's output is much longer than estimated?

You can perform this exercise with a spreadsheet or a short Python script before deploying any inference engine. The goal is to expose trade-offs in an inspectable simulation.

### Decision record to produce

~~~text
Decision: Add bounded admission at the serving gateway.
Business reason: Protect support-triage deadlines during batch bursts.
Inputs: Authenticated tenant, task class, quota, token estimate, queue pressure.
Controls: Per-tenant limits, maximum queue age, retry contract, audit.
Fallback: Defer batch; show explicit overload to support user when needed.
Proof: Task goodput, P95 TTFT, rejects, fairness and cost versus FIFO.
Open risk: Long generation may exceed its estimated memory budget.
~~~

## Explain it in a two-minute architecture interview

*“I would not solve inference overload by simply increasing rate limits or adding GPUs. First, I would characterize the workload: prompt length, output tokens, concurrent sessions, deadlines and tenant priority. Then I would compare bounded queues, workload-aware admission, and extra capacity against the same trace. For urgent SAP investigations, I would protect a measured latency objective without starving routine workloads. I would also define how clients handle deferral or rejection. Only after these results would I decide whether self-hosting and additional GPU spend are justified.”*

**A harder question:** What if rejecting 20% of requests improves P95 model latency but causes 10% of business incidents to miss their resolution SLA? Which metric should decide the architecture?

**Takeaway:** Count late, deferred and declined tasks too. A fast model response only helps if the whole task finishes in time.

**Related:** [Agent Architecture](/labs/ai-ready/agent-architecture/) · [Token Economics](/labs/ai-ready/build-operate/#token-economics) · [Evals and Reliability](/labs/ai-ready/evals-reliability/) · [AI On-Call for SAP AMS](/labs/ai-ready/video-lessons/ai-oncall-sap-ams/).

*Evidence boundary: presentation examples and reported performance come from the speakers. The SAP workload, sample request contract, experiment and decision are original synthetic learning material. The written exercise was checked locally on a fixed queue and a one-minute duration change. This does not establish real throughput, response quality or fairness under a continuous load. The original recording was not independently rechecked.*

## Update log

<ul class="ai-lesson-log" role="list" aria-labelledby="update-log">
  <li><time datetime="2026-12-30">2026-12-30</time><span>Rebuilt the read-aloud explanation around admission before inference, prefill and decode, job count versus prompt backlog, task deadlines and version-specific serving controls. Added a checked two-limit example.</span></li>
  <li><time datetime="2026-12-24">2026-12-24</time><span>Reworked the read-aloud narrative for the solo episode; retained the practical lesson and stable URL. <a href="https://github.com/dkharlanau/dkharlanau.github.io/pull/740">Publication record</a>.</span></li>
  <li><time datetime="2026-12-21">2026-12-21</time><span>Added a two-worker exercise on when queue priority is not enough and what reserved capacity costs.</span></li>
  <li><time datetime="2026-12-19">2026-12-19</time><span>Rebuilt the spoken lesson around the dispatch replay, showing where the model runs, how the gateway makes its decision and what a longer job changes.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Expanded the spoken lesson with a dispatch deadline, queue priorities and a comparison that counts late and refused work.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Added an English speaking exercise with a new decision to explain and a self-check.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Rewrote the printer example around three choices: start, wait, or decline. Added a four-request Python replay so you can compare how many finish on time.</span></li>
</ul>
