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
last_modified_at: 2026-12-21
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

**Principle: only start work if the answer can still arrive in time to use it.** By the end of this lesson, you should be able to put a small decision in front of a language model: start now, keep the job in a queue, or tell the caller early enough to try another way. The model does not make that decision. The application does.

## Four requests at the loading dock

A truck leaves in three minutes. A dispatcher has already opened the shipment record and needs a short explanation of what is missing from the customs form. A language model, or LLM, can turn the available evidence into a checklist someone can read quickly. It cannot clear the truck for departure. That decision still belongs to the dispatch workflow and the people who run it.

Now add three more requests. The next shift needs a training pack by minute nine. The stock team needs a short report by minute four. Another export needs a four-minute comparison, but the answer is due at minute three. All four arrive together, and for this exercise the model service can handle one request at a time. The training pack happens to arrive first in the list. It would take five minutes.

Before we pick a policy, ask what happens if we run the list in that order. The training pack is fine. The dispatcher is already two minutes past the departure window when the customs check even starts. No component needs to crash for this to happen. Every job can return an answer and only one answer can arrive in time to matter. The model's speed on its own cannot tell us whether the dispatcher was served.

## Put the decision before the model

Follow the customs request through the system. The dispatcher opens the shipment and clicks a button. The dispatch application reads the departure deadline and checks the user's access to the shipment. An agent, if the workflow needs one, is application code that can ask the model for a checklist and call approved tools for missing facts. For this first version, use a fixed workflow: fetch the permitted record, run known checks in code, then ask the model to explain any gaps that need interpretation. If code can already list the missing fields, skip the model.

Before the workflow sends the prompt, it asks the serving gateway for a slot. The gateway is the part of the application that can see how much work is running and waiting. It gets the task type, the time left, a service-time estimate, and the caller's capacity allowance. Those values come from the application and measured operating data, not from a sentence in the prompt. The gateway makes an admission decision: whether the request should enter this shared service at all. The identity check from Lesson 3 answers a different question. You can be allowed to read a shipment and still be told there is no time to run your model request.

If the gate says yes, the worker takes the job and calls the model server. A worker is simply a process that runs one assigned job in this exercise. The server performs inference, meaning it runs the model to produce an output from the request. The worker returns the result to the dispatch application, which shows the checklist alongside the record. For monitoring, the gateway records the request identifier, the reason for the decision and the timestamps; it doesn't need to store the prompt.

## Decide what can wait

The customs request takes two minutes in the replay and is due at minute three. Give it the first slot. The stock report also takes two minutes, so it can wait and finish at minute four. The training pack can follow and finish at minute nine. Remember the other export? At four minutes of work for a three-minute window, it cannot make its deadline even on an idle worker. Decline it now and point its owner to the approved manual route. A backlog is not a solution to that request.

This plan gets three useful results out of four, compared with one out of four in arrival order. But look at how close the stock report comes. If the customs request takes one minute longer, it still makes its deadline, while the stock report no longer fits. Make that prediction before you run the exercise. In practice, reserve time for responses to travel back and for a person to review them. If the estimates are unreliable, don't promise a time to a queued caller that the service has no way to defend.

There's a second catch. What if a fresh customs request arrives every time a slot opens? Moving rush work to the front may be exactly right for this truck and still wrong for the next shift. Try keeping a share of capacity for routine work or explicitly setting hours for the batch. Look at the share of tasks that finish in time for each group. Otherwise you can improve the average and leave one team waiting all day.

The decision I'd carry into a design review is simple: **Can it fit now? Can it fit later? If neither, what can the caller do instead?** Start with a fixed concurrency limit and a small queue. Make it more elaborate only when real measurements show which requests the simple version is failing, and why.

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
  <li><time datetime="2026-12-21">2026-12-21</time><span>Added a two-worker exercise on when queue priority is not enough and what reserved capacity costs.</span></li>
  <li><time datetime="2026-12-19">2026-12-19</time><span>Rebuilt the spoken lesson around the dispatch replay, showing where the model runs, how the gateway makes its decision and what a longer job changes.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Expanded the spoken lesson with a dispatch deadline, queue priorities and a comparison that counts late and refused work.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Added an English speaking exercise with a new decision to explain and a self-check.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Rewrote the printer example around three choices: start, wait, or decline. Added a four-request Python replay so you can compare how many finish on time.</span></li>
</ul>
