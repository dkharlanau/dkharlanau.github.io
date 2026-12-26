---
layout: course-lesson
title: "Your Self-Hosted LLM Must Learn to Say No"
description: "Practical AI inference admission control: KV cache, overload, deferral, goodput and task priorities, with a synthetic SAP AMS workload."
permalink: /labs/ai-ready/video-lessons/llm-admission-control/
study_course: videos
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_reviewed: 2026-12-12
evidence_review_mode: selective_or_heuristic
review_method: "Agent page-level editorial review: Review inference workload assumptions, overload and fairness; no hardware performance claim. Original recordings were not independently rechecked; no live SAP or vendor experiment claimed."
search_intent: "LLM inference admission control goodput and enterprise workload priorities"
last_modified_at: 2026-12-24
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

A language model gives you a good answer, but it arrives two minutes after you needed it. Is that a successful request?

If you are operating a model service for other applications, the answer changes how you should design that service. We might be tempted to accept every request and put the extra work in a queue. But when people depend on a result before a particular deadline, there are times when refusing work early is more useful than accepting it.

The mechanism that makes this choice is called admission control. We can understand it using a small scheduling problem without running a language model.

## Four requests at the loading dock

Imagine a warehouse with a truck due to leave in three minutes. The dispatcher has a checklist of customs information, and she wants an AI assistant to turn the missing fields into a short, understandable explanation.

The explanation will not authorize the truck to leave. It can help the dispatcher understand which evidence still needs checking. But it only helps if she gets it while she can do something about the problem.

For simplicity, our model service can handle one request at a time. Let's pretend that we know how long each request takes. The explanation for the dispatcher needs two minutes.

Now picture three other requests on the same service. One is a training pack for the next shift. It needs five minutes, but it isn't due for another nine. The second is a stock report that takes two minutes and must be ready in four. The third is a comparison of exports. It needs four minutes and is due in three.

The training request happened to arrive first. If we simply process the queue in arrival order, the training pack finishes in five minutes. By then, the customs deadline and the stock report deadline have already passed. Even a perfect response from the model cannot give those people their time back. In this example, only one of the four requests finishes before its deadline.

Imagine we put these four requests on a desk, on four little cards. If you were the person allocating the service, where would you put the training pack? We don't have to change the model at all to make a different choice.

## Put the decision before the model

Before we rearrange the cards, let's look at what such a decision means inside an application.

A large language model runs on a server that processes the inputs and generates output. That process is called inference. A self-hosted model server has a finite amount of computing capacity, so it cannot always run every job at once. The time required varies with the workload, model configuration, input, output and available resources.

We can put a gateway in front of the serving system. The gateway is able to see which jobs are running, how many are waiting, and what the limits of the service are. A worker takes an admitted job and calls the model server.

The question of whether to put a new job into the system belongs at this gateway. The decision is called admission control. It asks whether we can start the request, allow it to wait, or refuse it because we cannot reasonably serve it under the agreed conditions.

This is different from [access control](/labs/ai-ready/video-lessons/agent-identity-delegation/), which we discussed earlier in the series. The dispatcher may be entirely authorized to see the shipment. The fact that the service is too busy to explain it by the deadline does not change her identity or her permission.

We need two important pieces of information before making a useful admission decision. One is the time the task is expected to require. The other is the time by which it needs to be completed.

In a real system, I would estimate the first from measurements of similar jobs. We might group requests by the model, task type and size of the expected response, then choose a conservative estimate when the request is unusual. It is an estimate, not a guaranteed prediction.

The second comes from the business process. Read the departure time for the selected shipment, for example, and work out how much time remains for the response and subsequent human action. If a request doesn't have a usable deadline, choose an agreed policy for that class of work. Don't infer an exact deadline from the word urgent in a user's prompt.

The gateway also has to account for the jobs it has already accepted. Think about the desk with the four cards. It's possible that each job could finish on time by itself, while several of them could never all finish on time together. A capacity check that only looks at the new request misses those previous commitments.

I'd start with two limits: how many jobs can run concurrently, and how many we are willing to keep waiting. Then I would observe the service and adjust them carefully. An enormous queue can make the application look welcoming at the entrance while creating an enormous wait inside.

## Decide what can wait

Let's move those four cards around.

Start with the dispatcher's explanation. Assuming our two-minute estimate is correct, it finishes in time. Next, start the stock report. Two more minutes pass, and it finishes at minute four.

We can now start the training pack. It takes five minutes, so it finishes at minute nine, just in time.

What about the export comparison? It takes four minutes and its deadline is three minutes away. There isn't a place we can put it in that plan where it meets the deadline. I would tell its owner immediately that the service cannot deliver it in time and offer the agreed manual alternative.

So we have three timely results instead of one, without adding a server or changing the language model.

Of course, real requests rarely behave like the cards on our desk. Suppose the customs explanation unexpectedly takes three minutes instead of two. The stock report would now finish in minute five, and it would be late. In production, deadlines should allow time for uncertain processing, delivering the result and somebody actually using it. Depending on those margins, it might be more honest to refuse one of the requests earlier. We cannot claim that this schedule will always produce three useful answers.

There is a second trap. Suppose our service always gives the highest priority to a new urgent request. The training pack might never start if urgent requests keep arriving. For some types of routine work, we could arrange a scheduled batch window or reserve a share of capacity. I'd look at how each class of work gets served, not just the overall average.

When a request doesn't produce a useful result, I'd like to understand which part of the design was responsible. Was the job refused at the entrance? Did it wait too long? Did it run but take longer than its estimate? The answers lead to different engineering improvements. A faster model may reduce running time, but it won't necessarily correct a poor admission policy.

That's why I'd keep a small operational record: the request reference, admission decision, wait, running time and whether it finished before the required deadline. We don't need to record the entire private prompt to understand those timings.

You can compare arrival order and a deadline-based policy in the exercise on the site. It runs with the known times from our example, so we can understand what the policy does separately from the inference service. In your own system, collect real timings and replay realistic arrivals and deadlines. Check the estimates and fallback choices against what users can actually use. The exercise cannot tell you how fast your chosen model is.

Let me end with the truck. Think about the value of telling the dispatcher, before the three minutes are gone, that the AI service cannot give her an explanation in time and that she should use the approved manual checklist. That is a useful response from the application, even though no inference takes place.

A refusal with a timely alternative can be more valuable than a perfect explanation delivered after the truck leaves.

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
  <li><time datetime="2026-12-24">2026-12-24</time><span>Reworked the read-aloud narrative for the solo episode; retained the practical lesson and stable URL. <a href="https://github.com/dkharlanau/dkharlanau.github.io/pull/740">Publication record</a>.</span></li>
  <li><time datetime="2026-12-21">2026-12-21</time><span>Added a two-worker exercise on when queue priority is not enough and what reserved capacity costs.</span></li>
  <li><time datetime="2026-12-19">2026-12-19</time><span>Rebuilt the spoken lesson around the dispatch replay, showing where the model runs, how the gateway makes its decision and what a longer job changes.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Expanded the spoken lesson with a dispatch deadline, queue priorities and a comparison that counts late and refused work.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Added an English speaking exercise with a new decision to explain and a self-check.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Rewrote the printer example around three choices: start, wait, or decline. Added a four-request Python replay so you can compare how many finish on time.</span></li>
</ul>
