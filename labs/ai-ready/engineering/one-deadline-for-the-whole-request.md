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
last_modified_at: 2026-12-17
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
  - type: "same_domain"
    title: "AI Engineering 07–09 · The scanner lost its reply. What now?"
    url: "/labs/ai-ready/engineering-course/reliable-systems/"
# ai-discovery-managed:end
---
<nav class="breadcrumbs" aria-label="Breadcrumb"><ol><li><a href="/learn/">Learn</a></li><li><a href="/labs/ai-ready/video-lessons/">AI Engineering</a></li><li aria-current="page">Module 4 build lesson</li></ol></nav>

# One Deadline for the Whole Request

**Give the whole request one deadline. Before a tool tries again, check what time is left and what the user still needs from you.**

Suppose you have ten minutes to catch a train. A friend says the lift usually takes two minutes. You wait, it doesn't come, and someone suggests giving it another two minutes. If you also need time to cross the station, the second wait may cost more than the first. The train doesn't give you another ten minutes just because the lift is slow.

An AI application can make the same mistake. The warehouse clerk needs a quick answer about an order. Search spends part of the time finding the relevant rule. The tool spends more trying to read the reservation. When that read times out, a standard retry setting gives it another full turn. Each component thinks it did something reasonable. The clerk has already walked over to the desk because nothing came back.

I'd decide up front when we owe the clerk an answer. Then I'd set aside some time to return a simple message if the read fails. A timeout on a read can be a good reason to try once more, if there is time and the service permits it. A denied read isn't the same thing. Waiting another moment doesn't give the application a permission it didn't have.

Here the useful fallback is “I couldn't verify the reservation,” with a reason the support desk can use. It isn't a verdict about the order. And the retry rule is for reading only; a timeout after a write needs a different recovery plan.

My rule is **one clock, one reserve, one owner for retries**. The clock belongs to the request, the reserve belongs to the reply, and one layer decides whether another attempt still helps.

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
