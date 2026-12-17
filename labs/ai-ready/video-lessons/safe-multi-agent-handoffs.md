---
layout: course-lesson
title: "Before You Ask an AI Agent to Try Again"
description: "A spoken lesson on AI workflows, safe handovers and what to check when an action loses its reply."
permalink: /labs/ai-ready/video-lessons/safe-multi-agent-handoffs/
study_course: videos
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_reviewed: 2026-12-12
evidence_review_mode: selective_or_heuristic
review_method: "Agent page-level editorial review: Review unknown write outcomes, reconciliation, typed handoff and shared fanout budget; not a consistency guarantee. Original recordings were not independently rechecked; no live SAP or vendor experiment claimed."
search_intent: "safe multi agent handoffs idempotency and SAP replication recovery"
last_modified_at: 2026-12-17
hide_global_cta: true
tags: [ai, agents, distributed-systems, consistency, idempotency, sap, video-learning]
career_impact: mapped
career_skills: [ai-agents-mcp, integration-recovery, integration-ownership]
# ai-discovery-managed:start
structured_data:
  type: TechArticle
primary_topic: "ai-architecture"
ai_sidecar: "/ai/pages/labs--ai-ready--video-lessons--safe-multi-agent-handoffs.json"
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
    title: "Before You Add Another AI Agent"
    url: "/labs/ai-ready/video-lessons/agent-harness-rebuild/"
  - type: "same_domain"
    title: "Your AI Agent Used a Token. Who Actually Did the Work?"
    url: "/labs/ai-ready/video-lessons/agent-identity-delegation/"
# ai-discovery-managed:end
---
# Before You Ask an AI Agent to Try Again

If an AI agent gets no reply after asking another system to act, treat the outcome as unknown. Check what happened to the first request before you repeat it. The agent may have stopped waiting even though the other system was still working. That’s how you end up sending the same email twice.

Imagine you’re running a workshop. It starts tomorrow, and one participant says their confirmation email never arrived. You ask an AI assistant to check the booking.

The assistant gives the work to three helpers. One finds the booking. Another sees no confirmation in yesterday’s report. The third asks the mail service to send it again. Then the service stops responding.

Here’s the decision: do you send another email?

You might want to. The participant is waiting. But all you know right now is that you didn’t get a reply from the mail service. The service might never have received the request. It might have sent the email just before the connection dropped. Or it might have queued the email and hit a problem later. The silence sounds the same in all three cases.

That’s the idea behind a *distributed system*: several parts do work on their own and send messages to each other. One part can stop responding while another keeps working. Giving each part an AI assistant doesn’t change that.

## Decide who gets to act

Let’s go back a step. A workflow is a set of steps you decide in advance. In this case, you can say: first check the booking, then check the mail log, and only consider another send when you know what happened to the first one. An agent is useful when the next step takes some judgment. It can read a messy support request or make sense of a thread where people use different words for the same problem.

You can use both in the same system. Let an agent work out what the participant is asking. Let the workflow enforce what has to be checked before anything goes out. You probably don’t need three agents for this booking. If you do split the work, give each helper a narrow job and be clear about which one, if any, can change something outside the conversation.

## What the next person needs to hear

Think about what you’d want in a handover if you took over the support desk. “I think it went through” gives you almost nothing to work with. “I asked the mail service to send it at ten. The request has a reference number, but I didn’t get a reply” tells you exactly where to look.

That leads to four useful habits. Say where the evidence came from and when it was checked. Keep a reference for any action you tried, so you can look it up without sending it again. Put a shared limit on how many checks the helpers can make, so they don’t all hammer the same service. And name the outcome plainly: confirmed, waiting, or still unknown. If yesterday’s report is all you have, say so. It can’t tell you what happened this morning.

In this case, check the mail service for the original request. If it shows the email was sent, stop. If it shows the request is still queued, wait. If you can confirm the first attempt is finished and never sent anything, follow the agreed retry policy. If you still can’t tell, tell the person what you know and hand the decision to whoever owns the service. A reference number helps you investigate; it only prevents duplicates if the receiving system actually uses it to do that.

That one distinction gives the whole team a better question to ask. An analyst can define what counts as proof. A developer can make that proof easy to look up. And a project manager can ask for a status update within thirty seconds without promising a second send within thirty seconds.

## One thing to try

Take a workflow you know. It could be an expense approval, a warehouse update, or a password-reset email. Pick the moment when a request leaves one system and enters another. Now imagine the other system did the work, but the reply never came back. Where would you look for proof? What would you tell the user while you’re checking?

Now take an SAP workflow that requests an update from a warehouse service. The API can say it accepted the request before the warehouse has applied it. And if the reply goes missing altogether, we know even less. Before asking for another update, I’d trace the original request in the integration monitor and check the delivery in the warehouse system. If I still can’t tell whether it was applied, I’d give the integration owner the request reference and what I found, without asking the agent to send it again.

If you remember one line, make it this: **Before you repeat the action, look for the first one.**

---

## After listening: try it with two mock services

**Scope and constraints.** Use this exercise when the assistant can initiate an external action, such as sending a confirmation email. Use mock records only. If access to the mail log is denied, the assistant must leave the outcome unknown; it must not treat missing access as proof the email was never sent.

**Example.** The mock mail service records one send for request 42, then drops the reply. The expected result is one send and a confirmed outcome only after a permitted lookup finds that record. If the lookup is unavailable, the result stays unknown and the send count stays at one.

Have one mock service return the status of a message and another simulate a send. Start with a normal send. Then make the send succeed but hide its reply. Add two more cases: a helper gives a diagnosis with no source, and two helpers both ask to retry. Check that a plausible guess is not reported as fact and that the same operation does not send twice. When you don’t have a reliable answer, returning “unknown” is an acceptable result.

[HTTP 202 Accepted](https://www.rfc-editor.org/rfc/rfc9110.html#section-15.3.3) is not confirmation of completed processing. If the flow uses SAP Cloud Integration, [Monitor Message Processing](https://help.sap.com/docs/integration-suite/sap-integration-suite/monitor-message-processing) can help trace the request. Verify the business result in the receiving system or its authoritative status endpoint.

**Further reading.** The four handover habits adapt Girish Konda’s SAFE proposal from his AI Engineer talk, [Your Sub-Agents Are a Distributed System. Treat Them Like One](https://ainotes.us/summary/your-sub-agents-are-a-distributed-system-treat-them-like-one-girish-konda). It is a design heuristic, not a delivery guarantee. These examples are for practice. The original recording was not independently rechecked.

**Related:** [Agent Architecture](/labs/ai-ready/agent-architecture/) · [Standard Agents](/labs/ai-ready/standard-agents/) · [ERP Agent Gateway](/labs/business-ai/erp-agent-gateway/).
