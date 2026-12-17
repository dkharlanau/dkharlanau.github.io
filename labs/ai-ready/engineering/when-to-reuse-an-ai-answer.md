---
layout: default
title: "When Can You Reuse an AI Answer?"
description: "Test when a saved assistant answer can be reused across policy scope, revisions and time, and when it must be fetched again."
permalink: /labs/ai-ready/engineering/when-to-reuse-an-ai-answer/
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_reviewed: 2026-12-17
last_modified_at: 2026-12-17
review_method: "Editorial read-aloud, RFC 9111 reference and eight executed local checks. No model or live service ran."
evidence_review_mode: selective_or_heuristic
primary_topic: ai-architecture
search_intent: "decide when to reuse a cached AI answer after a policy change"
career_impact: mapped
career_skills: [ai-agents-mcp, ai-evaluation]
hide_global_cta: true
tags: [ai, engineering, caching, business-rules]
# ai-discovery-managed:start
structured_data:
  type: TechArticle
primary_topic: "ai-architecture"
ai_sidecar: "/ai/pages/labs--ai-ready--engineering--when-to-reuse-an-ai-answer.json"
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
# When Can You Reuse an AI Answer?

**Reuse an answer only when the facts that made it correct still apply. A familiar question is not enough.**

Two people ask a collection desk how long the shop will hold an order. The assistant answers the first in less than a second. It had already answered that question earlier that morning and kept a copy. It gives the second person the same answer. Only this time the collection is in another country, where the policy gives customers more time. The assistant was quick, clear and wrong. It reused the words without checking the conditions.

I would start by asking what could change the answer. For this shop, the answer depends on the kind of collection, the market, and which policy is in force. Those are part of the address under which we save the answer. When they still match, we may be able to reuse it. When a new policy takes effect, yesterday's answer doesn't become valid for another hour just because we saved it a few minutes ago.

There's a useful distinction here. An expiry time tells you when you must stop reusing a saved result. It doesn't promise that nothing will change before then. If the assistant can't establish which version is current, I'd rather have it say it couldn't verify the policy than choose the latest answer it remembers. For a public policy guide, start with a simpler option: read the current rule and use a fixed reply. I would only add a cache for finished answers if measuring the fresh path shows a real bottleneck.

The phrase I'd keep is **same question, same conditions, still current**. If you can't check the last two, you don't yet know that you've saved work. You may only have saved time on the wrong answer.

## After listening: change the rule before the clock runs out

**Problem.** A fast saved answer can continue to give yesterday's answer after a policy revision, even though its timer hasn't expired.

**Operating context.** This exercise reuses answers about public collection policies only. Use Python 3.10 or newer; no packages or credentials are needed. The caller supplies a revision it has independently established is current. The key combines topic, market and revision; the timer limits reuse even within the same key.

**Worked example.** At second 59, a repeat of the original request reuses the saved reply. At that same second the same question for another market reads a different record. When the current revision changes, the next request reads the new rule before the original timer expires. A separate run checks expiry at exactly sixty seconds. Another makes the source unavailable after the newer answer expires. The system can no longer verify it. And if the policy changes but the new text can't be loaded yet, even an unexpired answer from the old revision stays out of the reply.

Download [the Python exercise](/assets/examples/ai-policy-cache/policy_cache.py). Run `python3 policy_cache.py` and predict which cases should load, reuse or remain unverified. Then remove the policy revision from the lookup key, leaving the freshness check in place. Run the exercise again. The new-revision case should fail because the timer allows the older reply. Restore the key and explain why checking the revision is a separate step from reading the new rule. Keep that separate from caching the model's input prefix. That can save work processing repeated instructions, but the model still produces an answer; it doesn't make an old reply valid again. In a real pilot I'd compare fresh and reused answers on a small set of questions under a known policy change. I would only count a reuse as a win if the result still matches the current rule.

**Constraints.** The lifetime is a practice value. This is an in-memory demonstration, not a production cache or a way to verify the current revision. Don't apply this public-answer design to personalised responses. For an analogous boundary in web infrastructure, see [RFC 9111 on HTTP caching](https://www.rfc-editor.org/rfc/rfc9111.html); the Python exercise is not an HTTP cache.

**Next:** [Return to Module 4](/labs/ai-ready/video-lessons/#4-engineering-productivity-and-real-adoption).
