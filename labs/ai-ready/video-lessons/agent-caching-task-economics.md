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
last_modified_at: 2026-12-24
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

Let's say you're comparing two models for a new support assistant. One generates answers for half the price of the other. The comparison looks straightforward until you ask what happens in the team's workflow after each answer is generated.

I would want to measure the cost of getting a usable result, not only the cost of calling the model. There is a difference between paying for a response and paying to get a piece of work finished.

## Follow the ticket all the way to the warehouse

A customer writes that the filters for order four eighty-two haven't arrived. The assistant understands the message, routes it to the warehouse and produces a short summary. The dashboard counts a successful response.

A clerk opens the ticket. He sees the order number but not the delivery reference. There are two deliveries for this order, one with filters and one with brackets. He has to open the order system and find the delivery before he can investigate it.

Has the assistant finished its assigned work?

That depends on what we originally wanted it to do. If we simply wanted a short summary, the response may have met that requirement. But if we wanted the warehouse to receive a ready-to-investigate ticket, the result is missing an important piece of evidence.

I would ask the business team to define what they accept as a usable ticket. For this example, the warehouse needs the relevant delivery reference, its latest recorded status and evidence that the delivery belongs to the expected order and item. The clerk should be able to see where those observations came from.

Now let's consider the different kinds of request our application may receive.

The first customer provides an exact order and item number. An authorized lookup can find the delivery and verify the relationship. An ordinary service call and some comparison code might be all we need.

A second customer writes that the filters are missing, without providing an item number. A language model could help the application understand which kind of item is being described. We can propose a match, then verify the actual delivery records. If two deliveries contain filters and the note doesn't distinguish them, we should ask a follow-up question.

In the third case the delivery service is down. No improvement in the wording of our answer will reveal its current status. The application needs an appropriate fallback and must report what it cannot establish.

When we compare alternative implementations, I'd want those different kinds of cases included in the trial. If we choose only requests with exact identifiers, we may miss the benefit of a model on more ambiguous questions. If we choose only difficult messages, we might underestimate the value of a simple lookup on ordinary day-to-day work.

There is another useful distinction. A ticket may require an initial model call, a retrieval call, a clarification and a second model call. Those are operations within one case. We should not count each of them as a separate completed result.

Agree when a case is accepted, which evidence must be present, and how to account for unfinished or returned work. A clarification can be exactly the right response at that point, but taking the case further still requires work. Keep a clarification separate from an incorrect guess and from an accepted handoff.

Let's imagine a cheaper model produces short summaries, but the warehouse clerk often repeats the original lookup. A more expensive model might produce better suggestions, or perhaps the application built around it makes the verified delivery record easier to inspect. If that second route needs significantly less review, comparing only the model bills hides the difference we actually care about.

And the improvement might have nothing to do with the model. If the tool already returns the correct evidence but the screen doesn't show it, we could improve the handoff without changing the model at all. I'd identify where the repeated work occurs before spending more on inference.

To compare the routes, record the relevant costs of the services and the work people perform: review, corrections, retries and manual fallback. Use the same assumptions and units for each route. Then divide the total running cost for the cases by the number of results which met the agreed acceptance rule. That gives a cost per accepted result, provided there are accepted results to count. Still show cases left unresolved, so a low cost doesn't hide unfinished work.

You may prefer a delay measure or a count of repeated investigations rather than converting every minute into money. That can also be a useful comparison, particularly in an early pilot where we don't yet have reliable cost information.

There is a reason to keep the case-level observations instead of just collecting a total. Suppose the model helps most on the messages that describe an item in ordinary language, and the lookup-only path works well on the messages with exact identifiers. That suggests a third design: route the unambiguous inputs directly to the existing integration and use the model only when we need language understanding. We can test that routing choice on the same mix of cases, including ones where the distinction isn't obvious.

## Know when the average doesn't matter

Suppose two routes each produce the same number of accepted tickets. One has difficulties primarily on ordinary cases where the team can easily clarify a missing identifier. The other misroutes a critical time-sensitive case.

The averages might not reveal that difference. That is why I would agree in advance which failures should stop a trial, regardless of the average cost. A critical error is not simply an expensive model call that we can offset with cheaper calls elsewhere.

I'd also agree on how the review is performed. If the warehouse carefully checks every manual ticket, but accepts the AI tickets after a quick glance, we no longer have a fair comparison. We might be measuring the decision to reduce review rather than an improvement in the assistant. Keep the same evidence and acceptance standard for both routes, then measure their differences.

Once we have that baseline, we can look for ways to remove unnecessary computation. A common one is caching.

Some model-serving systems can reuse computation for an eligible unchanged prefix of a prompt. Imagine an agent using the same tool descriptions and general instructions every time. The service may be able to reuse part of the processing for that common opening, while still producing a new response for the current ticket. The details depend on the serving implementation, model and exact request.

This is usually called prompt caching. It isn't the same as storing the final answer and returning it again tomorrow.

Suppose yesterday the shipment was still waiting at the carrier. If we reuse yesterday's complete answer today, we may tell the customer the parcel is still waiting even if it has already arrived. And if a different requester lacks access to that shipment, reusing an answer from somebody else's context may disclose information they shouldn't see.

A cache for previously computed answers or data needs its own rules about identity, evidence freshness, scope and invalidation. Before reusing a result, the application needs to establish that it is still applicable to the current request. Prompt-prefix reuse can avoid repeated processing, but it doesn't remove the need to retrieve current, authorized evidence for a new decision.

How would I find out whether caching is worthwhile? Compare runs with the same types of input and the same acceptance rule. Observe where the service or application actually avoided repeated work. Also try a changed shipment status and a requester with different permissions. A high cache-hit statistic is not a business acceptance measure.

The exercise in this lesson shows how to keep the running-cost calculation and critical failure checks separate. It uses practice figures rather than measuring any real provider's bill. With your own system, I would begin with a small representative trial and use actual service observations and reviewer effort.

Think about the warehouse clerk again. The most useful outcome is a ticket that sends him to exactly the right delivery, with the evidence he needs. If a less expensive call leaves him doing the original investigation again, we haven't established an improvement.

When somebody shows you a cheaper model, ask which part of the work will become cheaper and whether the result still meets the same acceptance conditions. That is a question an architect and a business owner can answer together.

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
  <li><time datetime="2026-12-24">2026-12-24</time><span>Reworked the read-aloud narrative for the solo episode; retained the practical lesson and stable URL. <a href="https://github.com/dkharlanau/dkharlanau.github.io/pull/740">Publication record</a>.</span></li>
  <li><time datetime="2026-12-21">2026-12-21</time><span>Focused the walkthrough and speaking exercise on operating cost per accepted ticket and critical misroutes.</span></li>
  <li><time datetime="2026-12-19">2026-12-19</time><span>Rewrote the spoken walkthrough around a delivery ticket.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Expanded the spoken lesson to follow accepted delivery tickets and account for review and rework.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Added an English speaking exercise with a new decision to explain and a self-check.</span></li>
</ul>
