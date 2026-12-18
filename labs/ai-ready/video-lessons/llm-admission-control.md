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
last_modified_at: 2026-12-17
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

**Decide whether to start a request by asking whether it can still finish in time.** A model server can accept every request and still fail the people who need it most. A successful response that arrives after someone has made the decision may be worth no more than an honest refusal sent early.

## What the warehouse needs before the truck leaves

Picture a warehouse near the end of a shift. One person needs a short explanation of a failed dispatch before a truck leaves. In the background, another team is generating summaries for tomorrow's stock review. Both use the same language model service. If the service takes requests in arrival order, today's dispatch can sit behind dozens of summaries. Nothing has crashed. The service might finish every request and still miss the one deadline that mattered.

I'd start by separating two measurements. How long does the model take once it starts? How long does the person wait from the time they ask until they get an answer they can use? The second includes time in the queue, plus any lookups and follow-up calls the application has to make. If the truck is leaving in three minutes, a model call that could finish in two minutes doesn't help if the request has already waited for two.

The check at the entrance is called admission control. It decides what to start, what can wait and what needs another route. It's easier to see with a shared printer. Suppose a dispatch document takes two minutes and is due in three. Start it first. A second job takes two minutes and is due in four. It can wait for the first, but leaves no time to spare in this simple example. Tomorrow's training pack can wait. A fourth job needs four minutes and is due in three. Even an idle printer couldn't make it in time. The useful response to that request is to say so now, not after it has waited in the queue.

## Put priority in the application

A model request isn't as predictable as a print job. Some responses are long, some need to read another service, and the system has to estimate how much time remains. I'd start with limits the application controls: how many requests can run together, how long they may wait, and which types can use a reserved share of capacity. The dispatch job gets its priority from what the workflow knows about the task. A request shouldn't move to the front because somebody typed “urgent” into a box.

For the background summaries, postponing work might be fine as long as people can see when it will resume. For a dispatch request that can't be served in time, I'd return a clear status and offer the next approved route, such as opening the standard incident checklist. A smaller model might help if the team has already checked that it can handle that specific job. I wouldn't silently replace a model and turn a questionable answer into a time-saving statistic.

There's another trade-off. If we keep moving new support work ahead of everything, tomorrow's stock review might never finish. Give long-running work its own share or let a waiting job gain priority within the limits the team has agreed. Then check whether the policy helped the people it was intended to help without making everybody else's waiting time unpredictable.

## Measure the result people could use

I'd replay the same busy stretch twice, once with the original queue and once with the proposed limits. Start with sample arrivals, durations and deadlines. Record what finished in time, what finished too late and what was turned away. Keep refused jobs in the comparison. Otherwise a policy can appear to perform better simply because it dropped the cases it struggled with. Look at the two groups separately, and try one burst that lasts longer than expected.

That tells me whether the queue policy is worth testing with real operating measurements. It doesn't tell me what capacity a particular model server will provide in production. The shortcut I'd keep is **start, wait, or redirect while there is still time to act.** If you can't name the point when a result stops being useful, decide that with the person who needs it before optimizing the queue.

---

**After listening**

<h2 id="speak-it-through">Speak it through</h2>

Close the article and take about a minute to answer aloud in English. A batch queue is full. A short urgent job can still finish on time if it starts now, while another request cannot meet its deadline even on an idle worker. Tell a product manager how you would handle the two.

<details>
<summary>What to listen for in your answer</summary>
<p>Apply a priority set by the application, not by wording in the request. Start the feasible urgent job if it fits without violating the policy; decline the impossible deadline early. Check deadline misses and whether lower-priority work still gets served.</p>
</details>

**Source:** [Harshul Jain (Audible) and Parv Khatri (SAP), "Your Self-Hosted LLM Needs to Say No"](https://www.youtube.com/watch?v=ntVpbyDTYaQ), AI Engineer, 9 November 2026 (52 min). [Searchable transcript](https://ainotes.us/summary/your-self-hosted-llm-needs-to-say-no-harshul-jain-parv-khatri-audible-sap) · [Talk overview](https://aietalks.com/talks/your-self-hosted-llm-needs-to-say-no).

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

The talk discusses HTTP responses as practical signals. Do not assume a single status code, retry header or provider extension has universal semantics across all LLM frameworks.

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

*Evidence boundary: presentation examples and reported performance come from the speakers. The SAP workload, sample request contract, experiment and decision are original synthetic learning material. The written exercise was checked locally on a fixed queue and a one-minute duration change. The original recording was not independently rechecked.*

## Update log

<ul class="ai-lesson-log" role="list" aria-labelledby="update-log">
  <li><time datetime="2026-12-18">2026-12-18</time><span>Expanded the spoken lesson with a dispatch deadline, queue priorities and a comparison that counts late and refused work.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Added an English speaking exercise with a new decision to explain and a self-check.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Rewrote the printer example around three choices: start, wait, or decline. Added a four-request Python replay so you can compare how many finish on time.</span></li>
</ul>
