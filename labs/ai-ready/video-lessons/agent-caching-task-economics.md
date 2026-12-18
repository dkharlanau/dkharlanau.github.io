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
last_modified_at: 2026-12-17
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

**Count the cost of a result someone can use.** The price of a model call is only one part of the work. You also pay for the calls that go nowhere and for the person who has to finish the job.

Take a delivery ticket that says, “This order didn't arrive.” A low-cost assistant sends it to the warehouse queue, but leaves out the delivery reference. The queue looks right, so the answer seems finished. The warehouse worker now has to search for the order, check whether the customer has another open delivery, and sometimes send the ticket back. A second assistant costs more to run. It uses the original order reference to find the delivery and includes a link the worker can open. The first assistant was cheaper at the point where the software stopped. The second may be cheaper at the point where the worker can act.

To find out, I would give both assistants the same batch of tickets and agree in advance on what counts as usable. A correct queue is a start. The worker also needs to open the right delivery and see why the ticket came to them. Count the reviewer time and the attempts that failed, even if those attempts don't earn credit for a completed task.

The decision depends on where the cost is. If most of the time goes into filling in a reference we already have, a simple lookup might save more than a different model. If repeated instructions are the expensive part, I would test whether we can reuse them without sharing customer information. Either way, the comparison ends when the next person can do their job, not when the assistant stops talking.

But a cheaper result is not the same as a good investment. Say we compare the new assistant with the work the team already does. We handle two hundred similar tickets per month, and both routes produce one hundred and eighty answers the warehouse can use. The new route saves ten hours after review, failed attempts and handoffs. At sixty euros an hour, that's six hundred euros of possible capacity value. It isn't six hundred euros back in the budget. If only half of that time can be used for work we would otherwise have to pay for or leave undone, I would count three hundred euros as economic value and show the assumption.

Now put that beside the bill. The assistant costs two hundred euros each month to run, and the setup cost is a thousand. After six months, the estimated value is eighteen hundred euros, and the investment has cost twenty-two hundred. We are four hundred euros short, even though every month looks better once the system is running. At that same rate it would take ten months to recover the setup cost. If the team has no use for the freed time, the economic case gets weaker. If we can show a reduction in paid overtime, I would report that separately as a cash effect. I would never count the same hour as both.

There's one result I would not trade away for that saving. If the new route sends an urgent delivery to the wrong queue and the baseline does not, I would stop to find out why, even if the average looks good. Keep the same definition of an accepted ticket, look at failures separately, and ask the team where the freed hours actually went. That's the difference between timing a task and making a case for investment.

---

**After listening**

<h2 id="speak-it-through">Speak it through</h2>

Close the article and take about a minute to answer aloud in English. An AI pilot frees ten hours a month but changes no salaries or overtime. Explain how you would present the result, the costs you would subtract, and what result could make you stop even with a positive estimate.

<details>
<summary>What to listen for in your answer</summary>
<p>Report the hours as capacity; assign value only to the share that can be put to useful work. Report cash effects separately and don't count the same hour twice. Compare with setup and operating costs at the same quality bar; a serious new misroute can stop the pilot regardless of return.</p>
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

**Working formula:** cost per accepted case = (model + tools + hosting + rework cost) / accepted cases. State the period and dataset. Do not divide by all calls if most calls did not produce an accepted business result.

## Calculate the return on an AI pilot

Start with the actual alternative: today's process, or a simpler workflow you could deploy instead. Compare like-for-like case volumes and difficulty. If possible, alternate comparable tickets between routes, or replay the same de-identified cases with different reviewers to reduce learning effects. Measure from intake to an accepted result, include manual fallback and every retry, and report the accepted count and critical misses separately. The study [Generative AI at Work](https://doi.org/10.1093/qje/qjae044) uses issues resolved per hour as a productivity measure. That is a useful example of measuring completed work; its reported gains are not inputs to this exercise.

For this short, undiscounted practice case:

- **Monthly economic benefit** = (baseline minutes − pilot minutes) ÷ 60 × cost per hour × share of saved time put to use.
- **Incremental cost over the period** = one-time setup + months × recurring cost. Include only additional costs here: evaluation and integration during setup, then tools, hosting, maintenance and monitoring as applicable. If reviewer time is already in the pilot minutes, do not add it again.
- **Economic ROI** = (benefit over the period − incremental cost) ÷ incremental cost. Show cash savings separately; a capacity estimate is not a payroll saving. Simple payback is setup cost divided by positive monthly net benefit, assuming a steady run rate. It is not a discounted forecast or a promise.

Download [the calculator](/assets/examples/ai-roi/ai_roi.py) and [the editable warehouse inputs](/assets/examples/ai-roi/warehouse.json) to the same folder. Run with Python 3, without network access or an AI account:

~~~bash
python3 ai_roi.py warehouse.json
~~~

The default case should show ten hours freed, EUR 300 of valued capacity per month, EUR 400 of negative value over six months, **−18.2% economic ROI** and a ten-month simple payback. Now change `usable_share` from 0.5 to 0 and to 1. Expect no payback in the first case and approximately +63.6% six-month ROI in the second. Leave the numbers unchanged and set `critical_quality_pass` to false. The estimate stays the same, but the quality gate fails. The calculator checks reported inputs; it cannot verify the quality of a real pilot.

For an actual pilot, track minutes, quality and cost for a comparable batch before estimating monthly volume. Keep observed results separate from forecasts. For longer or uneven cash flows, compare discounted incremental cash flows as well; don't annualize a good week.

## Understand the prompt-cache boundary

Many providers reuse a sufficiently stable **prefix** of a repeated prompt. Their match rules, minimum eligible size, price and expiration differ. A stable prefix helps only when the serving provider actually supports caching for your configuration.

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

How much review time would A have to save to draw level? I get about **9 minutes 20 seconds** out of 24. I would time the review before negotiating a better token price. The comparison assumes the same acceptance rule and comparable case difficulty. Separately cost what happens to the 20 and 10 unresolved cases.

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
  <li><time datetime="2026-12-18">2026-12-18</time><span>Added an English speaking exercise with a new decision to explain and a self-check.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time> <span>Added a worked AI investment decision and an editable local calculator for economic return, payback and a separate quality gate.</span></li>
</ul>
