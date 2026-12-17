---
layout: course-lesson
title: "Before You Add Another AI Agent"
description: "A spoken introduction to choosing a workflow, one bounded AI agent or several specialists, with a clear test for when to add complexity."
permalink: /labs/ai-ready/video-lessons/agent-harness-rebuild/
study_course: videos
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_reviewed: 2026-12-12
evidence_review_mode: selective_or_heuristic
review_method: "Agent page-level editorial review: Review orchestration alternatives, completion gates and synthetic SAP diagnostic contract; product history remains speaker-reported. Original talk and transcript were not independently rechecked in this pass; no live SAP or vendor experiment claimed."
search_intent: "choose single or multi-agent harness architecture for SAP support"
last_modified_at: 2026-12-17
hide_global_cta: true
tags: [ai, agents, harness, memory, evaluation, architecture, video-learning]
career_impact: mapped
career_skills: [ai-agents-mcp, ai-evaluation, ai-readiness]
# ai-discovery-managed:start
structured_data:
  type: TechArticle
primary_topic: "ai-architecture"
ai_sidecar: "/ai/pages/labs--ai-ready--video-lessons--agent-harness-rebuild.json"
semantic_links:
  - type: "parent_context"
    title: "AI Engineering: Design, Test and Operate AI Agents"
    url: "/labs/ai-ready/video-lessons/"
  - type: "parent_context"
    title: "AI engineering and architecture"
    url: "/labs/ai-ready/"
  - type: "same_domain"
    title: "A Cheap Model Can Still Run an Expensive Agent"
    url: "/labs/ai-ready/video-lessons/agent-caching-task-economics/"
  - type: "same_domain"
    title: "Documentation for Humans and Agents: Small, Clear, Verifiable"
    url: "/labs/ai-ready/video-lessons/agent-first-documentation/"
  - type: "same_domain"
    title: "The Agent Was Fine. The Platform Failed."
    url: "/labs/ai-ready/video-lessons/agent-platform-beyond-model-harness/"
  - type: "same_domain"
    title: "How Do You Evaluate an AI Answer with No Single Right Answer?"
    url: "/labs/ai-ready/video-lessons/evaluating-answers-with-no-ground-truth/"
# ai-discovery-managed:end
---
# Before You Add Another AI Agent

Decide what a finished case looks like before you decide how many agents to build. If the checks always follow the same steps, a workflow may be enough. If the next check depends on what you find, start with one agent and give it a clear finish line. Add a specialist only when you can name a separate judgment it needs to make.

At 8:54, six minutes before her first project meeting, Maya gets a message from IT: “Your access request is complete.” She clicks the link. The workspace says, “You don’t have access.”

Put those two messages next to each other. Which one do you believe?

I’d believe both, at least for now. They come from different systems and may describe different things. The request system knows that a step was finished. The workspace decides whether Maya can get in. Before I draw an AI architecture, I want to know what the word *complete* means in each place.

## What would you actually check?

Say I’m working the support ticket. I’d look at the account named in the request, then at the account Maya’s browser is using, and finally at the workspace membership. Suppose the invitation went to her work account, but her browser opened it under a personal account. That gives me something concrete to tell her: “Switch accounts and try the link again.” I still wouldn’t close the ticket as fixed until she can get in or we have another agreed way to confirm it.

Now take away the membership list. The same explanation might still sound convincing, but there’s a piece I can’t check. I can tell Maya about the account mismatch if I verified it. I can’t promise that switching accounts will get her in. The workspace owner can check that last piece. This is a useful handover: it says what we know, what we don’t, and who can answer the remaining question.

## Where would I put the AI?

If the same checks work in the same order for every ticket, I’d write a workflow. It can look up the three records and compare the account details. The model doesn’t need to guess which account was invited.

Real tickets are rarely that tidy. Someone writes, “The link worked on Friday, now it takes me to the wrong place,” and attaches two screenshots. One agent could make sense of the description and choose which approved check to run first. The software around it keeps the ticket open, records which checks ran and blocks anything that would grant access. That surrounding software is what engineers mean by a *harness*. It keeps the rules in one place even when the path through the case changes.

I’d consider another agent if it could answer a question the first one shouldn’t be allowed to answer directly. For example, the identity team might expose a narrow check that confirms whether two account records belong to the same person without sharing either record. I’d try that as a regular service first. A second agent makes sense only if its part of the job also needs judgment.

Here’s the test I’d use: give both designs the same ticket, then remove access to the membership list. Which design tells Maya something useful without pretending it verified the fix? Can the support analyst trace the answer back to the records? Does the extra agent reduce the work for the team, or just add another message to read?

Here’s where I’d use this in SAP. The warehouse team says a delivery change isn’t showing up. I’d check the delivery in SAP, the outbound event or API call in the integration monitor, and the delivery record the warehouse system actually uses. If a workflow can run those lookups the same way every time, I’d automate them as ordinary steps. I’d use AI where a support note is unclear and an analyst needs help deciding which check to run next.

That’s the conversation I want before anyone asks, “How many agents should we build?” Show me where the case ends, and then show me what the extra agent adds.

---

## After listening: compare three designs

**Problem and operating context.** This is support triage, not account administration. The goal is to explain why access is blocked and identify the next owner without granting access or passing private account records between teams. For a fair comparison, hold these constraints constant across designs: the same permitted fields, the same lookup budget, and no account changes.

Use the same practice cases for a fixed workflow, one bounded agent, and three specialists. Try a valid work account with confirmed membership, an invitation opened under a different account, and a case where permission to read membership is withheld. Decide the expected outcomes before running either agent design. Count supported conclusions, unsupported claims, tool calls, elapsed time, and cases that need a human. Do not grant access or use live identity records for the exercise.

The same comparison works for an SAP order in a test environment that didn’t reach the next system: check the order, its master data and the integration trace; preserve each source reference. Keep permissions and the finish condition outside the model. Separate agents can be justified by real ownership or access boundaries, not just different job titles in a diagram.

**Source:** [Fuad Ali (Arize AI), “We Kept Rebuilding Our AI Agent. Here’s What Survived” (AI Engineer)](https://www.youtube.com/watch?v=YIhvrvHtonk) · [Searchable transcript](https://ainotes.us/summary/we-kept-rebuilding-our-ai-agent-here-s-what-survived-fuad-ali-arize-ai). Arize’s experience is speaker-reported and specific to that system. These are teaching examples, not results from a live project. The original recording was not independently rechecked.

**Related:** [Agent Architecture](/labs/ai-ready/agent-architecture/) · [Evals and Reliability](/labs/ai-ready/evals-reliability/) · [Memory and State](/labs/ai-ready/engineering/memory-state/) · [Standard Agents](/labs/ai-ready/standard-agents/).
