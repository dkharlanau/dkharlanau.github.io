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

**Count what it costs to finish a piece of work that someone can use.** A cheap model call can lead to a costly ticket. An expensive model call can be a good choice if it removes enough work from the rest of the process. The place to compare them is where the next person can act.

## Follow the ticket all the way to the warehouse

Take a delivery ticket that says, “This order didn't arrive.” An assistant reads the note and sends it to the warehouse queue. On its dashboard, a ticket has been handled. The warehouse worker opens it and finds no delivery reference. They now have to search for the order, check which delivery the customer means, and sometimes send it back. The first assistant was cheap at the point where its work stopped. Some of its cost landed on someone else's desk.

A second assistant uses the order reference to find the delivery and includes a link. It costs more to run. I wouldn't assume that makes it better either. The link must open the right delivery for the clerk, and the evidence must explain why the ticket belongs in that queue. If two open deliveries could match, I'd rather see a request for clarification than a confident link to the first result.

Before comparing the tools, I would ask the warehouse team to agree what counts as an accepted ticket. Set that rule once for both routes. Measure the time until someone can act, and include retries, review, corrections and back-and-forth. Keep unresolved cases in the cost total even though they don't earn credit for a result. If one route handles hard cases and the other only sees simple ones, the cost per accepted ticket won't tell a fair story. Compare similar work or replay the same cases in a test.

## A better ticket is not automatically a good investment

Here's a small example. Suppose the team gets two hundred comparable tickets a month. Both routes produce one hundred and eighty answers the warehouse can use. After counting review and corrections, the AI route frees ten hours. At sixty euros an hour, the time has a possible value of six hundred euros a month. No one has put six hundred euros back in the bank. If the team can actually use only half the time to clear a backlog or take on work that matters, I'd count three hundred euros of economic value. I'd also ask the team what that useful extra work is, instead of taking the assumption on faith.

Now compare it with the money the project needs. Say setup costs a thousand euros and ongoing operation costs two hundred a month. In six months, we get eighteen hundred euros of estimated value, and the extra costs amount to twenty-two hundred. That leaves us four hundred euros short. Once it's running, the monthly estimated benefit is a hundred euros higher than the monthly cost, so it would take ten months to recover the setup cost if the assumptions hold. A good month and a good investment are not quite the same thing.

For the decision, I'd show the hours, the value we think the team can use, and any cash actually saved as separate numbers. If paid overtime goes down, that's something we can check against the bills. Don't count those same hours again as extra capacity. I'd also compare the pilot with a plain lookup that fills in the missing delivery reference. If most of the delay came from a missing field the order service already has, that simple fix may do more for the team than switching models.

## Know when the average doesn't matter

There is one result I wouldn't trade away for a better average. If an urgent delivery goes to the wrong queue on the new route and the old method would have caught it, stop and find out why. A model can reduce the average time by handling easy cases quickly while creating a costly failure on the edge. Set a separate quality check for that before you start, with a named person who can stop the pilot.

Once the process works, look at what still takes money or time. If the main cost is rereading the same long, stable instructions, it may be worth testing whether the provider can reuse that part of the input. If the cost is people checking delivery references, reducing token use won't fix it. Keep the same case mix and acceptance rule when you try a change. **Count accepted work, price the delay and rework, then ask where the freed time went.** The calculator below gives you a way to challenge those assumptions with your own numbers.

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
  <li><time datetime="2026-12-18">2026-12-18</time><span>Expanded the spoken lesson to follow accepted delivery tickets, price review and rework, and distinguish usable capacity from cash and payback.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Added an English speaking exercise with a new decision to explain and a self-check.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time> <span>Added a worked AI investment decision and an editable local calculator for economic return, payback and a separate quality gate.</span></li>
</ul>
