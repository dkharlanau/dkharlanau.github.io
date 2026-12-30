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
last_reviewed: 2026-12-30
evidence_review_mode: selective_or_heuristic
review_method: "Agent page-level editorial review: Compare cost per accepted task, cache-prefix constraints, and cross-tenant failure; benchmark remains speaker-reported. Original talk and transcript were not independently rechecked; current provider usage-field semantics checked against official documentation. Prepared accounting exercise, no live SAP or vendor experiment claimed."
search_intent: "cost per accepted AI agent task and prompt caching"
last_modified_at: 2026-12-30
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

**Principle: pay attention to the cost of finishing the work, not the price of generating an answer.** In an AI system, the model is one part of a business process. A cheaper part can make the whole process more expensive if it creates extra work somewhere else.

To compare two implementations, we first need to understand what we are paying for. A large language model reads input and generates output in small units called tokens. A token can be a word, part of a word or another piece of the input. An API provider can charge different rates for the tokens it reads and the tokens it generates. A model's advertised price often describes only one of those rates.

An agent application adds another layer. It gives the model instructions, selects the relevant context and exposes tools that can read information or perform permitted actions. The surrounding software, which we sometimes call a harness, manages those steps and checks their results. One request from a user can therefore cause several model calls, database searches and service calls. If something fails, a retry can consume more resources without completing another case.

We also need to account for the people receiving the result. Their time can cost more than the computation. Before choosing a model or introducing a cache, I'd follow one piece of work from its first request to the point where a colleague can actually use the result. That gives us a way to compare architecture, rather than only compare invoices from model providers.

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

## Compare the work mix before comparing the bill

There is a trap even when both teams calculate the cost per accepted ticket correctly. They may not have received the same kind of work.

Consider the warehouse assistant from our example. Some tickets come with a precise order and item number. Others arrive as short descriptions that need additional investigation. Let us call these exact and ambiguous requests. The second group takes more effort, including checking the proposed delivery with the warehouse system.

Now compare two versions of the assistant. In the first version's hundred tickets, ninety need that extra investigation. In the second version's hundred tickets, only ten do. The second version appears much cheaper per accepted ticket. But should we credit the software for receiving easier questions?

Look at the two groups separately. In this example, both versions resolve all exact requests and four out of five ambiguous requests. The first version costs one euro per exact request and four euros per ambiguous request, including the work on unsuccessful cases. The second version costs two and five euros respectively. The first version is cheaper in both groups, but its overall cost looks higher because it handled far more of the expensive work.

We can compare the versions on a common workload. Take a hundred tickets again, but allocate fifty to each group for both versions. Use the measured cost per incoming ticket and acceptance rate within each group, and calculate the expected total cost and accepted count. The first version now costs about two euros and seventy-eight cents per accepted ticket. The second costs about three euros and eighty-nine cents. The ranking has changed.

There is a statistical idea behind this, often called standardization. We are holding the composition of the workload constant while comparing the observed rates and costs in each category. It is not a new measurement of either system. It is an estimate of what the comparison would look like under those particular workload assumptions.

I would keep the actual costs in the report as well. They tell us what the teams spent. The standardized comparison answers a different question: what might we spend if both versions faced the same mix? Choose the reference mix before seeing which version wins. A representative, paired test on the same requests is preferable when we can run one safely.

The group definition matters, too. If we call a request ambiguous only because a particular model failed to resolve it, the software is determining which group it is measured in. Define the categories from the input and agreed task requirements before making the comparison. If one version has never been tested on ambiguous requests, we cannot estimate its performance there from the other group's numbers.

This is relevant to business decisions well beyond models. A different country, customer population or stage of a process can change the kind of work arriving at an AI service. Report the actual bill, the mix and the within-group results before attributing a saving to a technical change.

## Know when the average doesn't matter

Suppose two routes each produce the same number of accepted tickets. One has difficulties primarily on ordinary cases where the team can easily clarify a missing identifier. The other misroutes a critical time-sensitive case.

The averages might not reveal that difference. That is why I would agree in advance which failures should stop a trial, regardless of the average cost. A critical error is not simply an expensive model call that we can offset with cheaper calls elsewhere.

I'd also agree on how the review is performed. If the warehouse carefully checks every manual ticket, but accepts the AI tickets after a quick glance, we no longer have a fair comparison. We might be measuring the decision to reduce review rather than an improvement in the assistant. Keep the same evidence and acceptance standard for both routes, then measure their differences.

Once we have that baseline, we can look for ways to remove unnecessary computation. A common one is caching.

Some model-serving systems can reuse computation for an eligible unchanged prefix of a prompt. Imagine an agent using the same tool descriptions and general instructions every time. The service may be able to reuse part of the processing for that common opening, while still producing a new response for the current ticket. The details depend on the serving implementation, model and exact request.

This is usually called prompt caching. It isn't the same as storing the final answer and returning it again tomorrow.

Suppose yesterday the shipment was still waiting at the carrier. If we reuse yesterday's complete answer today, we may tell the customer the parcel is still waiting even if it has already arrived. And if a different requester lacks access to that shipment, reusing an answer from somebody else's context may disclose information they shouldn't see.

A cache for previously computed answers or data needs its own rules about identity, evidence freshness, scope and invalidation. Before reusing a result, the application needs to establish that it is still applicable to the current request. Prompt-prefix reuse can avoid repeated processing, but it doesn't remove the need to retrieve current, authorized evidence for a new decision.

## Count the input once

There is a practical problem I would address before building a cost dashboard for several model providers. Two APIs can use the same field name and mean quite different things by it.

Take a model call that contains twelve thousand input tokens. Six thousand belong to a prefix that the service reuses from an existing cache. Another two thousand are new material that the service writes to the cache. The remaining four thousand are ordinary input. Those three groups account for all twelve thousand tokens. The model also generates five hundred output tokens.

The difference matters because reading an existing cache and creating a new cache entry can have different prices. In this example, let's use prepared rates of ten units of currency per million ordinary input tokens, one for cached reads, fifteen for writing a cache entry and forty for output. I am not quoting the price of a particular model.

The ordinary input costs four cents. The reads cost just over half a cent, the writes three cents, and the output two cents. The total is nine point six cents. We can reproduce that calculation later with the lesson's small Python example.

Now imagine an integration that reads twelve thousand from a field named input tokens. It charges all twelve thousand at the ordinary input rate and then adds the cache charges. We would report seventeen point six cents for the same call. We counted the eight thousand cached-read and cache-write tokens twice.

Another provider might put only the four thousand ordinary tokens in its input field and report the other categories separately. This time we need to add the three categories to calculate the total number of input tokens. Subtracting the cached categories again would make the ordinary input count negative.

<figure>
  <img src="/assets/img/articles/agent-token-accounting.svg" alt="Two input reports describe the same 12,000 tokens: 4,000 ordinary, 6,000 cache reads and 2,000 cache writes. One reports an inclusive total and the other reports separate categories. Both normalize to the same three disjoint categories." width="440" height="560" loading="lazy" decoding="async">
  <figcaption>Normalize the meaning of the usage fields before multiplying by the rates.</figcaption>
</figure>

This is a real difference in the documentation for current model APIs. The OpenAI prompt caching guide describes an input total with separate details for cache activity on supported models. Anthropic's Messages API describes ordinary input, cache creation and cache reads as separate counts. Both providers also document different cache-write durations and associated pricing. We should not assume that a single flat rate covers every kind of write.

I would put a small adapter between each provider's response and our own cost ledger. The adapter translates the usage fields into explicitly defined, mutually exclusive categories. It retains the model identifier, service tier, cache duration where relevant, request reference and the tariff version that applies to the call. Unknown fields or an unsupported pricing arrangement need investigation, not a guessed zero charge. When a provider reports a total plus a breakdown, check that the breakdown accounts for the total. Keep the original report available for reconciliation.

We can then attach each call to the business case that caused it. If the model returns tool instructions, the tool executes and the next model call includes its result, both calls belong to that case. The same applies to a failed attempt that must be retried. Do not sum a session total and its individual calls as though they were different purchases.

Caching is valuable only if the saved computation is actually reused under the relevant terms. A new cache write on every attempt can be more expensive than ordinary input. A low read price doesn't help if most requests miss the cache. Conversely, a high read rate doesn't justify sending material the task never needs.

For a trial, I would collect the provider's actual usage breakdown and the price that applies to it, not count the characters of the request ourselves. We can use an ordinary spreadsheet or a small program to check the arithmetic. Then compare those estimated charges with the invoiced service usage, and keep service fees, hosting and reviewer effort alongside them. This is how a token-level observation becomes useful evidence for a business architecture decision.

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

### After listening: compare both versions on the same workload
{: #compare-on-the-same-workload }

Here are the prepared values from the spoken example. Total cost includes unsuccessful work; the groups are assigned using the incoming request, not the model's result.

<div class="table-scroll study-table study-table--stacked" tabindex="0" role="region" aria-label="Observed workload and cost by request group">
  <table class="study-table__table" role="table">
    <thead role="rowgroup">
      <tr role="row">
        <th role="columnheader" scope="col">Request group</th>
        <th role="columnheader" scope="col">Version A</th>
        <th role="columnheader" scope="col">Version B</th>
      </tr>
    </thead>
    <tbody role="rowgroup">
      <tr role="row">
        <th role="rowheader" scope="row">Exact</th>
        <td role="cell" data-label="Version A">10 incoming<br>10 accepted<br><strong>EUR 10 total</strong></td>
        <td role="cell" data-label="Version B">90 incoming<br>90 accepted<br><strong>EUR 180 total</strong></td>
      </tr>
      <tr role="row">
        <th role="rowheader" scope="row">Ambiguous</th>
        <td role="cell" data-label="Version A">90 incoming<br>72 accepted<br><strong>EUR 360 total</strong></td>
        <td role="cell" data-label="Version B">10 incoming<br>8 accepted<br><strong>EUR 50 total</strong></td>
      </tr>
    </tbody>
  </table>
</div>

The observed ratios are EUR 370 / 82 (about EUR 4.51) and EUR 230 / 98 (about EUR 2.35). To compare a common reference mix, multiply each group's **cost per incoming case** and **accepted fraction** by the reference number of incoming cases. Sum those two quantities separately and divide. Do not average each group's cost per accepted case using incoming-case weights: the group acceptance rates differ.

Save this standard-library example as `case_mix.py` and run `python3 case_mix.py`. Costs are in integer euro cents; use exact fractions before presenting rounded numbers.

~~~python
from fractions import Fraction as F

# (incoming cases, accepted cases, total cost in cents)
A = {"exact": (10, 10, 1000), "ambiguous": (90, 72, 36000)}
B = {"exact": (90, 90, 18000), "ambiguous": (10, 8, 5000)}

def compare(rows, target):
    if not target or any(type(n) is not int or n < 0
                         for n in target.values()):
        raise ValueError("invalid target")
    if not sum(target.values()):
        raise ValueError("empty target")
    total_cost, total_accepted = F(0), F(0)
    for group, weight in target.items():
        if not weight:
            continue
        if group not in rows:
            raise ValueError("missing group")
        n, accepted, cents = rows[group]
        if (any(type(v) is not int for v in (n, accepted, cents))
                or not (n > 0 and 0 <= accepted <= n and cents >= 0)):
            raise ValueError("invalid observation")
        total_cost += F(cents, n) * weight
        total_accepted += F(accepted, n) * weight
    ratio = total_cost / total_accepted if total_accepted else None
    return total_cost, total_accepted, ratio

assert compare(A, {"exact": 10, "ambiguous": 90}) == (
    37000, 82, F(37000, 82))
assert compare(B, {"exact": 90, "ambiguous": 10}) == (
    23000, 98, F(23000, 98))
target = {"exact": 50, "ambiguous": 50}
assert compare(A, target) == (25000, 90, F(25000, 90))
assert compare(B, target) == (35000, 90, F(35000, 90))
assert compare(A, {"exact": 100, "ambiguous": 0}) == (10000, 100, 100)
assert compare(A, {"exact": 0, "ambiguous": 100}) == (40000, 80, 500)
assert compare({"exact": (1, 0, 25)}, {"exact": 2}) == (50, 0, None)
assert compare({"exact": (1, 1, 25)}, {"exact": 2, "absent": 0}) == (50, 2, 25)
for rows, mix in [
    ({"exact": (1, 1, 10)}, target),
    ({"exact": (0, 0, 0)}, {"exact": 1}),
    ({"exact": (2, 3, 10)}, {"exact": 1}),
    (A, {"exact": -1}),
    (A, {"exact": 0}),
]:
    try:
        compare(rows, mix)
    except ValueError:
        pass
    else:
        raise AssertionError("invalid comparison accepted")
print("13 workload comparison checks passed")
~~~

The common mix gives A EUR 250 / 90 and B EUR 350 / 90. Change the reference mix to match an expected demand profile and compare again. The no-accepted case has a real cost but no cost-per-accepted ratio; a missing group with positive demand is not zero-cost work.

The method is a deterministic illustration, not a measured vendor benchmark or an estimate with statistical confidence bounds. It assumes the group-specific cost and acceptance behavior transfer to the reference workload. Shared queues, congestion, changed review effort, hidden case difficulty and sample uncertainty can violate that assumption. Predefine groups and weights, retain actual results, inspect acceptance and critical failures by group, and run a representative paired trial where feasible. A spreadsheet, SQL group-by query or ordinary Python is sufficient; no language model is needed to calculate this comparison.

For the statistical idea of applying common population weights, see the [CDC explanation of direct age adjustment](https://www.cdc.gov/nchs/hus/sources-definitions/age-adjustment.htm). The example here applies the same fixed-composition idea separately to cost and acceptance, not the CDC's health-statistics calculation.

### Normalize a model usage report before calculating cost

The following prepared example uses integer millionths of a currency unit. The four rates are prepared teaching values, not provider tariffs. Each cache write in this exercise belongs to one known price category. Production adapters must split writes by the actual priced duration and other pricing dimensions, and must account for all applicable service charges.

The example deliberately uses abstract report formats, not complete provider API payloads. Refer to the [OpenAI prompt caching guide](https://developers.openai.com/api/docs/guides/prompt-caching) and [Anthropic prompt caching guide](https://platform.claude.com/docs/en/build-with-claude/prompt-caching) for current usage-field definitions and pricing scope. Inspect the actual model and response format. OpenAI's [cache diagnostics](https://developers.openai.com/api/docs/guides/prompt-caching/diagnostics) can help investigate unexpected misses on supported models; diagnostics are not billing evidence by themselves.

Save as `token_accounting.py` and run with Python 3.10 or later. No account, API access or live inference is required.

~~~python
from dataclasses import dataclass


@dataclass(frozen=True)
class Usage:
    ordinary: int
    read: int
    write: int
    output: int


def normalize(kind, input_count, read, write, output):
    # None, negative, fractional and boolean counts are invalid.
    counts = (input_count, read, write, output)
    if any(type(value) is not int or value < 0 for value in counts):
        raise ValueError("invalid usage count")
    if kind == "inclusive":
        ordinary = input_count - read - write
        if ordinary < 0:
            raise ValueError("breakdown exceeds input total")
    elif kind == "separate":
        ordinary = input_count
    else:
        raise ValueError("unknown accounting contract")
    return Usage(ordinary, read, write, output)


def charge_micro(usage):
    return (10 * usage.ordinary + usage.read
            + 15 * usage.write + 40 * usage.output)


a = normalize("inclusive", 12000, 6000, 2000, 500)
b = normalize("separate", 4000, 6000, 2000, 500)
assert a == b == Usage(4000, 6000, 2000, 500)
assert charge_micro(a) == 96000
assert charge_micro(normalize("separate", 12000, 6000, 2000, 500)) == 176000
assert charge_micro(normalize("inclusive", 12000, 0, 0, 500)) == 140000
assert charge_micro(normalize("inclusive", 12000, 0, 8000, 500)) == 180000
assert charge_micro(normalize("inclusive", 12000, 8000, 0, 500)) == 68000
for args in [
    ("inclusive", 100, 99, 2, 0),
    ("inclusive", 100, None, 0, 0),
    ("separate", -1, 0, 0, 1),
    ("separate", True, 0, 0, 1),
    ("unknown", 100, 0, 0, 1),
]:
    try:
        normalize(*args)
    except ValueError:
        pass
    else:
        raise AssertionError("invalid usage accepted")
print("11 accounting checks passed; no provider call.")
~~~

Both report formats produce the same 96,000 millionths, or 0.096 currency units. Compare an ordinary uncached call with an 8,000-token write: the write increases this call's cost from 0.140 to 0.180, while a later full read costs 0.068. A write followed by a read costs 0.248 rather than 0.280 for two ordinary calls, under these exact prepared assumptions. Do not infer a saving from a quoted read discount alone. The calculation excludes other service and business costs; use the existing accepted-case exercise to include them.

## A 45-minute spreadsheet exercise

Record for 20 practice cases: model ID, ordinary input tokens, cache-read tokens, separately priced cache writes, output, number of turns, tool fees, wall time, accepted/rejected outcome and minutes of human intervention. Use actual provider prices from the date of your evaluation; do not paste an old tariff into a permanent design.

Compare four configurations: original prompt, stable prefix, smaller retrieved evidence, and smaller model for exact classification. Re-run the same set of cases with known expected outcomes after each change.

Draw three charts: **cost per accepted result**, **correctness by failure category**, and **P95 time to accepted result**. Reject any cost optimization that passes fewer high-severity incidents.

**Architect challenge:** A prompt-cache change reduces model spend by 60%, but cached context is accidentally reused across customers. Is it a success? Which boundary failed?

**Takeaway:** Before you change the model, find the most expensive step between the first request and an accepted result.

Related: [Token Economics](/labs/ai-ready/build-operate/#token-economics) · [Agent Architecture](/labs/ai-ready/agent-architecture/) · [Talk source](https://aietalks.com/talks/without-caching-your-ai-agent-costs-10x-more).

**Source boundary:** The headline cost comparison is reported by Artificial Analysis; formulas and SAP experiments are independent teaching proposals.

*Editorial review covers the educational reasoning and practice examples. Speaker reports are not independent findings; no live SAP experiment was performed.*

## Update log

<ul class="ai-lesson-log" role="list" aria-labelledby="update-log">
  <li><time datetime="2026-12-30">2026-12-30</time><span>Opened with the task-cost principle and model, token, agent and harness responsibilities; added a provider-neutral accounting example that handles inclusive and separate usage reports without double counting.</span></li>
  <li><time datetime="2026-12-30">2026-12-30</time><span>Added a fixed-workload comparison to explain why raw cost per accepted case can reverse a within-group comparison. Prepared local examples, not a provider benchmark.</span></li>
  <li><time datetime="2026-12-24">2026-12-24</time><span>Reworked the read-aloud narrative for the solo episode; retained the practical lesson and stable URL. <a href="https://github.com/dkharlanau/dkharlanau.github.io/pull/740">Publication record</a>.</span></li>
  <li><time datetime="2026-12-21">2026-12-21</time><span>Focused the walkthrough and speaking exercise on operating cost per accepted ticket and critical misroutes.</span></li>
  <li><time datetime="2026-12-19">2026-12-19</time><span>Rewrote the spoken walkthrough around a delivery ticket.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Expanded the spoken lesson to follow accepted delivery tickets and account for review and rework.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Added an English speaking exercise with a new decision to explain and a self-check.</span></li>
</ul>
