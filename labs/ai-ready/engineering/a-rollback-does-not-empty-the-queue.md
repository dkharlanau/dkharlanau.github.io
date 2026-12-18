---
layout: default
title: "A Rollback Does Not Empty the Queue"
description: "Decide what happens to queued AI drafts after a rollback, and test which items can move forward."
permalink: /labs/ai-ready/engineering/a-rollback-does-not-empty-the-queue/
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_reviewed: 2026-12-18
last_modified_at: 2026-12-18
review_method: "Editorial read-aloud, Temporal reference and six offline cases plus a negative control. No model ran."
evidence_review_mode: selective_or_heuristic
primary_topic: ai-architecture
search_intent: "handle queued AI drafts after rolling back a release"
career_impact: mapped
career_skills: [ai-agents-mcp, ai-evaluation]
hide_global_cta: true
tags: [ai, engineering, release, queues]
# ai-discovery-managed:start
structured_data:
  type: TechArticle
primary_topic: "ai-architecture"
ai_sidecar: "/ai/pages/labs--ai-ready--engineering--a-rollback-does-not-empty-the-queue.json"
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
# A Rollback Does Not Empty the Queue

**When you roll back an AI release, decide what happens to work that started before the rollback. New requests and queued work follow different paths.**

Imagine a help desk that drafts replies when customers ask about delivery delays. When many requests arrive at once, it saves the work in a queue. The assistant prepares the draft later, and a separate step puts it in front of an adviser.

On Monday morning, the team changes its prompt. By lunchtime, someone notices that the new prompt sometimes gives customers a delivery date the carrier has not confirmed. The team switches new requests back to the old version. Then one more draft with an invented date appears. Where did it come from? It had already been prepared by the new version and was waiting for the adviser.

A release has at least two decisions here. One controls where new work goes; that’s the routing decision. The other controls whether previous work can move to the next step. For a planned upgrade, it may be fine to let existing work finish with the version that started it. For a known defect, I would hold affected drafts before they reach an adviser. If the input is still valid and nothing has been sent, we can prepare a fresh draft with the previous version. If a reply was already sent, a new draft is not a rollback. Someone needs to check what the customer actually received.

I would keep this small: record the version that produced the draft and make the last step check whether that version can still be used. Put the version on the draft itself. If all you have is the version number on the deployment screen, you don't know which one produced the item in front of you.

Picture two doors. **Routing closes the front door. The release check guards the back door.** A rollback may need both.

## After listening: roll back with work still in the queue

**Problem.** A rollback changes the version for new requests, but a draft created by the faulty version may still reach an adviser.

**When to use it.** Use the release check when work can outlive a deployment. If a request and its review finish together and nothing waits for later, a separate queue guard may add no value.

**Practice.** Download [the Python exercise](/assets/examples/ai-queued-rollout/queued_rollout.py). Run `python3 queued_rollout.py` with Python 3.10 or later. Compare the new request's version with the version recorded on a queued draft. Predict what happens for an older draft, a faulty draft that has not reached the adviser, a draft with no version, and a reply that has already been sent. Then remove the check for withdrawn versions. The faulty queued draft will pass even though routing is back on the old version.

**Constraints.** The example checks one transition without concurrency or external systems. In a real workflow the check and release must be coordinated so an operator cannot withdraw a version in the gap between those steps without the release logic noticing. If sending already started and its outcome is unknown, reconcile the send first; do not blindly prepare and send a second reply. This exercise cannot prove that a real queue is drained or that a message was delivered.

[Temporal's workflow versioning documentation](https://docs.temporal.io/develop/typescript/workflows/versioning) describes how existing workflows can continue on a pinned version while new ones are routed elsewhere. The draft release check in this exercise is a separate application rule, not a feature claimed for Temporal.

**Next:** [Return to Module 4](/labs/ai-ready/video-lessons/#4-engineering-productivity-and-real-adoption).
