---
layout: course-lesson
title: "A Cheap Model Can Still Run an Expensive Agent"
description: "Practical AI Engineer lesson: prompt caching, model selection, task economics. Includes source limitations, SAP decisions and measurable exercises."
permalink: /labs/ai-ready/video-lessons/agent-caching-task-economics/
study_course: videos
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_reviewed: 2026-12-12
evidence_review_mode: selective_or_heuristic
review_method: "Agent page-level editorial review: Compare cost per accepted task, cache-prefix constraints, and cross-tenant failure; benchmark remains speaker-reported. Original talk and transcript were not independently rechecked in this pass; no live SAP or vendor experiment claimed."
search_intent: "cost per accepted AI agent task and prompt caching"
last_modified_at: 2026-12-21
hide_global_cta: true
tags: [ai, video-learning, architecture, sap, evaluation]
career_impact: mapped
career_skills: [ai-business-value, ai-evaluation, delivery-observability]
# ai-discovery-managed:start
structured_data:
  type: TechArticle
primary_topic: "ai-architecture"
ai_sidecar: "/ai/pages/labs--ai-ready--video-lessons--agent-caching-task-economics.json"
semantic_links:
  - type: "parent_context"
    title: "AI Engineering: Design, Test and Operate AI Agents"
    url: "/labs/ai-ready/video-lessons/"
  - type: "same_domain"
    title: "Documentation for Humans and Agents: Small, Clear, Verifiable"
    url: "/labs/ai-ready/video-lessons/agent-first-documentation/"
  - type: "same_domain"
    title: "The Agent Was Fine. The Platform Failed."
    url: "/labs/ai-ready/video-lessons/agent-platform-beyond-model-harness/"
  - type: "same_domain"
    title: "How Do You Evaluate an AI Answer with No Single Right Answer?"
    url: "/labs/ai-ready/video-lessons/evaluating-answers-with-no-ground-truth/"
  - type: "same_domain"
    title: "One Changed Cell, One Defensible Decision"
    url: "/labs/ai-ready/video-lessons/evidence-for-every-data-cell/"
  - type: "same_domain"
    title: "Three Graphs Behind a Dependable Agent"
    url: "/labs/ai-ready/video-lessons/graph-engineering-execution-context/"
# ai-discovery-managed:end
---
# A Cheap Model Can Still Run an Expensive Agent

**Compare the full cost of an accepted result.** A model can get cheaper while the work gets more expensive. To see why, follow a delivery ticket past the point where the AI says it is done.

## Follow the ticket all the way to the warehouse

A customer writes, “The filters for order 482 haven't arrived.” The order has two deliveries. One carries the filters, and the other carries the brackets. The warehouse needs the delivery reference and the latest recorded status before it can investigate. A ticket routed to the right queue without the right reference looks complete on an AI dashboard. For the clerk, it is still an open question.

Start with the order service, an API that returns the deliveries linked to an order. If the ticket already has a structured order and item number, code can look up the delivery. If that lookup is the only missing step, build it first. It is easier to test than asking a language model to work out which record to use. Now take a note that says “the filters,” where the item is described in plain language. A large language model, or LLM, can help interpret the note and propose the matching item. It cannot know whether the delivery arrived just by reading what the customer wrote.

The workflow around the model calls the order service. It checks that the proposed reference belongs to this order and that the caller may see it. A clerk can then accept the routed ticket. If both deliveries contain filters and no other detail distinguishes them, the workflow should ask for clarification. Keep that case in the measurement. A careful handoff made because the evidence was missing is different from a wrong route, but it still takes work to finish.

That is where I'd draw the line for the comparison. Count a delivery ticket as accepted when the warehouse can act on it without searching again, using the reference, status and evidence attached by the workflow. Track clarifications and misroutes separately. Use the same rule for the manual process, the lookup-only option and the AI-assisted version. Give each route comparable work, including the awkward cases. Measure review, retries and corrections as well as calls to the model. If a case goes to manual fallback, count the work there too. It should not disappear because it left the AI queue.

Imagine two systems that have already run on the same set of cases. One has the lower model bill, but the reviewers spend longer checking which delivery the model chose. The other spends more on the model and shows the clerk the exact record that supports the route, so review takes less time. Which one is cheaper? Put the human work and the running costs in the same calculation, then divide by the number of results that passed the acceptance rule. If the review screen explains the difference, try improving the screen before buying a larger model.

## Know when the average doesn't matter

Now suppose the cheaper route sends a time-sensitive ticket to the wrong warehouse. That misroute can stop the pilot even when the average cost falls. Agree on critical failures and who can stop the rollout before seeing the numbers. Compare acceptance counts, but look at the cases behind them too. Two routes can both accept a hundred and eighty tickets while failing on very different orders.

Only then would I tune the model. If the bill comes from processing the same long instructions each time, check whether your provider can reuse work on the stable opening of the request. This is prompt caching. When a request matches an eligible opening, the service can reuse earlier computation for that part. It still generates a new answer. The current delivery status must still come from an allowed source. If an application instead serves yesterday's whole answer, it may tell the clerk that a delivery is in transit even though it was received this morning. That is a different design choice with different checks.

If most of the time is spent looking up references or reviewing uncertain matches, a better cache may barely move the result. Improve the slow part, run the same cases again, and check that you have not lost the difficult tickets along the way. A useful way to remember the decision is: **count what finished, find where the time went, and keep a separate reason to stop.**

---

**After listening**

<h2 id="speak-it-through">Speak it through</h2>

Close the article and take about a minute to answer aloud in English. An AI pilot cuts model spend, but reviewers need more time to verify delivery references. Explain how you would compare the cost per accepted ticket and name a failure that could stop rollout.

<details>
<summary>What to listen for in your answer</summary>
<p>Compare comparable batches under the same acceptance rule. Add model, tool, review and manual fallback costs, then divide by accepted tickets. Check critical misroutes separately and agree who can stop rollout.</p>
</details>

**Problem to measure.** A low token bill can hide costly follow-up. Use the same definition of an accepted case across both designs, and keep retry and reviewer time in the comparison.

In [Without Caching, Your AI Agent Costs 10x More](https://aietalks.com/talks/without-caching-your-ai-agent-costs-10x-more), George Cameron (Artificial Analysis) discusses task-level benchmarks and prompt-cache effects. The reported cost comparison concerns a particular workload, not a normal multiplier for every agent.

## What did one accepted answer cost?

Start with one model and one path through the workflow. For each case, record the model and tool cost, the time spent reviewing it, and whether it passed the agreed check. Give unresolved cases a status of their own; their cost belongs in the total, even though they don't add to the accepted count.

For one accepted case, separate:

| Cost driver | What you must observe | How to improve |
| --- | --- | --- |
| Repeated stable prompt/context | Cache read vs regular input tokens | Keep stable tool and policy definitions in a shared prefix |
| Changing case evidence | New input tokens per step | Retrieve just relevant fields and passages |
| Model reasoning and output | Total output tokens | Put deterministic checks in code, stop when evidence suffices |
| Repeated failed attempts | Retry count and cause | Fix tool errors, add budgets and honest stop states |
| Tool and infrastructure cost | API, storage, search, sandbox, compute | Choose simpler read paths and shared infrastructure where safe |
| Human correction | Minutes per case | Improve grounding, UI and acceptance criteria |

**Working formula:** cost per accepted case = (model + tools + hosting + review + rework) / accepted cases. State the period and dataset. Include the costs of unresolved and manually handled cases in the numerator.

## Understand the prompt-cache boundary

Many providers reuse a sufficiently stable **prefix** of a repeated prompt. Their match rules, minimum eligible size, price and expiration differ. A stable prefix helps only when the serving provider supports caching for your configuration. For a concrete implementation, see [Claude's prompt caching documentation](https://platform.claude.com/docs/en/build-with-claude/prompt-caching). Its usage response distinguishes cache reads and writes; use the measured counts and check current terms rather than assuming every eligible request is a hit.

~~~text
Stable: tool contracts + system policy + domain definitions
Variable: user request + current SAP facts + retrieved messages
  -> cache the stable part where supported
  -> validate or minimize the variable part
~~~

Avoid putting volatile timestamps or case IDs at the beginning of the stable section; this may destroy reuse. Conversely, do not cache secrets or cross-tenant data in an unsafe shared scope. The provider's isolation guarantees and data policy matter more than a cache-hit percentage.

## The failure of "choose the cheapest model"

**Practice case: three choices for a support workflow**

- Model A costs less per call but needs many retries and regularly misses one required source.
- Model B costs more per call but needs fewer steps and consistently returns an evidence-backed result.
- Model C is excellent at classification but weak at final causal explanations.

Keep B as the baseline if it gives you the most reliable complete result. If the records show that B spends most of its time on simple lookups, try a fixed check first. Use A for extraction or C for routing only if the smaller step gives you the same usable evidence. Keep B for diagnosis that needs several sources. On the same set of tickets, check whether the new path cuts cost per accepted result without losing urgent cases or increasing review time. If it doesn't, keep the simpler path.

### How much review time would close the gap?

Suppose A costs EUR 12 for a batch of 100 cases and B costs EUR 24. The team accepts 80 answers from A and 90 from B. These are example figures, not a measured benchmark. Include retries and tools in both prices.

A needs 24 minutes of review. B needs six. At EUR 1 per minute the cost per accepted answer is EUR 36 / 80 = **EUR 0.45** for A and EUR 30 / 90 = **EUR 0.33** for B, rounded. Now suppose a better evidence display saves A four minutes. A still costs EUR 0.40 per acceptance.

How much review time would A have to save to draw level? I get about **9 minutes 20 seconds** out of 24. I would time the review before negotiating a better token price. The comparison assumes the same acceptance rule and comparable case difficulty. The numerator must already include all work measured for the batch, including work spent on those unresolved cases. If follow-up is needed after the measurement window, report its estimated cost separately rather than silently omitting it or counting it twice.

## A 45-minute spreadsheet exercise

Record for 20 practice cases: model ID, cached input tokens, uncached input, output, number of turns, tool fees, wall time, accepted/rejected outcome and minutes of human intervention. Use actual provider prices from the date of your evaluation; do not paste an old tariff into a permanent design.

Compare four configurations: original prompt, stable prefix, smaller retrieved evidence, and smaller model for exact classification. Re-run the same set of cases with known expected outcomes after each change.

Draw three charts: **cost per accepted result**, **correctness by failure category**, and **P95 time to accepted result**. Reject any cost optimization that passes fewer high-severity incidents.

**Architect challenge:** A prompt-cache change reduces model spend by 60%, but cached context is accidentally reused across customers. Is it a success? Which boundary failed?

**Takeaway:** Before you change the model, find the most expensive step between the first request and an accepted result.

Related: [Token Economics](/labs/ai-ready/build-operate/#token-economics) · [Agent Architecture](/labs/ai-ready/agent-architecture/) · [Talk source](https://aietalks.com/talks/without-caching-your-ai-agent-costs-10x-more).

**Source boundary:** The headline cost comparison is reported by Artificial Analysis; formulas and SAP experiments are independent teaching proposals.

*Editorial review covers the educational reasoning and practice examples. Speaker reports are not independent findings; no live SAP experiment was performed.*

## Update log

<ul class="ai-lesson-log" role="list" aria-labelledby="update-log">
  <li><time datetime="2026-12-21">2026-12-21</time><span>Focused the walkthrough and speaking exercise on operating cost per accepted ticket and critical misroutes.</span></li>
  <li><time datetime="2026-12-19">2026-12-19</time><span>Rewrote the spoken walkthrough around a delivery ticket.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Expanded the spoken lesson to follow accepted delivery tickets and account for review and rework.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Added an English speaking exercise with a new decision to explain and a self-check.</span></li>
</ul>
