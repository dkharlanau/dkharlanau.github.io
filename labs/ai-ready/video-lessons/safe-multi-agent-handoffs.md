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

**A timeout means you stopped waiting for the reply. It doesn't tell you whether the action happened.** Before asking an AI assistant to try again, give the application a way to find out what happened to the first request. That matters whenever the action changes something outside the conversation.

## The email that might already be on its way

Imagine you're helping to run a workshop tomorrow. A participant says their confirmation email never arrived. The assistant finds the booking and asks the mail service to send a confirmation. The service doesn't reply before the assistant's time limit. For the person operating the system, there's now an awkward choice. If you do nothing, a participant may show up without confirmation. If you send again, they may get two messages and wonder whether there are two bookings.

From the assistant's side, several events look exactly the same. The request might not have reached the mail service. It might be waiting in a queue. The mail service might even have recorded a send just before the connection dropped. The assistant received no answer in all three cases. A model can explain these possibilities, but it can't choose among them by reading the timeout message.

I would prepare for that before sending the first email. Give this send a reference and record the booking and operation it belongs to. Keep the same reference in the request and in the application record. If the connection drops, the next step is to look for that reference in the service that owns the send. It helps to know what the status actually means. For example, “accepted” might mean only that the service took the job into its queue. Even “sent” in a provider's log does not tell you that the person opened the email. For our decision, the question is narrower: should we ask the service to send the same confirmation again?

## Decide who gets to act

If the service confirms that the original request was sent, there's no reason to repeat it in this flow. If it's still queued, wait and check again within a limit agreed with the service owner. If it was rejected before any send, check the reason first. A bad address doesn't become a good address on the second attempt. If you can fix the cause and the team's policy allows another attempt, then a retry might make sense.

The harder case is when you still can't get an answer. Some services let you send the same request again with the same key and guarantee, for that operation and for a defined period, that the repeat won't cause a second effect. The term for that is idempotency. Think of handing over the same claim ticket twice. You still expect only one parcel to be handed out. Don't assume that sending a reference makes the service behave this way. Find out whether it actually enforces the guarantee, and what happens when the key is older than the period it remembers. If you have neither a reliable status nor a guarantee for a repeat, keep the outcome open and send the case to someone who can check it.

This is why I would give the send decision to one part of the application. A second assistant may be useful for reading booking records or answering the participant's question, but it shouldn't have a separate route to send the email. Two assistants following the same reasonable instructions can both decide to act on the same incomplete information. The application needs one place where the evidence, permission and retry rule meet.

## What the next person needs to hear

A good handoff says what was tried and what's still unknown. Try reading these two messages aloud. “I think it went through.” Now try: “I requested the workshop confirmation at ten. The mail service didn't reply. I have the request reference, but I haven't confirmed a send. Please check that request before trying again.” The second version gives the next person somewhere to start. It also leaves room for them to disagree when they have better evidence.

## One thing to try

I would put that same distinction into a test. Make the mail service record a send and then drop the reply. The assistant should check the original request, and the service should show one send, not two. Next, remove access to the status record. The result should be unknown, with no additional send. Finally, try a clear rejection before sending, so you can check that your rule doesn't block every legitimate recovery.

You can carry the same test over to a warehouse update. Imagine a change sent from SAP to a separate warehouse service. Check whether the receiving system applied the original update instead of treating the sender's silence as proof that nothing happened. What counts as confirmation will depend on the process. The rule I'd keep is the same: **find the first action before you repeat it.** Once you can say that clearly, explain who owns the decision when the evidence runs out.

---

## After listening: try it with two mock services

<h3 id="speak-it-through">Speak it through</h3>

Close the article and take about a minute to answer aloud in English. The mail request returned no reply. In one case the provider shows a pending send; in another it confirms the request was rejected before sending. Explain both next steps, then say what changes if status cannot be read.

<details>
<summary>What to listen for in your answer</summary>
<p>Wait on the pending send. For a confirmed rejection, fix the cause and retry only under the agreed policy. When the outcome is unknown, look up the original request or escalate; don't assume that silence is permission to send again.</p>
</details>

**Problem to reproduce.** The mail service records the send but drops its reply. Run one lookup using the original request ID, then confirm that the service received no second send. If the lookup is unavailable, the caller must leave the outcome open.

**Scope and constraints.** Use this exercise when the assistant can initiate an external action, such as sending a confirmation email. Use mock records only. If access to the mail log is denied, the assistant must leave the outcome unknown; it must not treat missing access as proof the email was never sent.

**Example.** The mock mail service records one send for request 42, then drops the reply. The expected result is one send and a confirmed outcome only after a permitted lookup finds that record. If the lookup is unavailable, the result stays unknown and the send count stays at one.

Download [confirmation-replay.py](/labs/ai-ready/video-lessons/examples/confirmation-replay.py), open a terminal in the same folder and run:

~~~bash
python3 confirmation-replay.py
~~~

Before running it, predict the send count in two cases. First, the service records the send but loses the reply. Reading the record should confirm one send. Second, the same lookup is denied. The system should report an unknown outcome, still with one send. The script can count the send because it owns the practice records; a denied caller cannot see that count.

Compare both with a blind retry after the same lost reply. It records two sends for the same booking. Then check the case with no matching record: another booking exists, but it cannot confirm this one. Five local tests check the outcomes and counts. The script uses only Python and makes no network requests. It does not test your mail provider, concurrent helpers or how long real records take to appear.

[HTTP 202 Accepted](https://www.rfc-editor.org/rfc/rfc9110.html#section-15.3.3) is not confirmation of completed processing. If the flow uses SAP Cloud Integration, [Monitor Message Processing](https://help.sap.com/docs/integration-suite/sap-integration-suite/monitor-message-processing) can help trace the request. Verify the business result in the receiving system or its authoritative status endpoint.

**Further reading.** The four handover habits adapt Girish Konda’s SAFE proposal from his AI Engineer talk, [Your Sub-Agents Are a Distributed System. Treat Them Like One](https://ainotes.us/summary/your-sub-agents-are-a-distributed-system-treat-them-like-one-girish-konda). It is a design heuristic, not a delivery guarantee. These examples are for practice. The original recording was not independently rechecked.

**Related:** [Agent Architecture](/labs/ai-ready/agent-architecture/) · [Standard Agents](/labs/ai-ready/standard-agents/) · [ERP Agent Gateway](/labs/business-ai/erp-agent-gateway/).

## Update log

<ul class="ai-lesson-log" role="list" aria-labelledby="update-log">
  <li><time datetime="2026-12-18">2026-12-18</time><span>Expanded the read-aloud lesson to follow a timed-out action through service status, safe retry, ownership, handoff and verification.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Added an English speaking exercise with a new decision to explain and a self-check.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Added an offline Python replay so you can compare checking the original request with a blind retry and count the resulting sends.</span></li>
  <li><time datetime="2026-12-17">2026-12-17</time><span>Added a workshop confirmation example to show why a missing reply is not a reason to send again.</span></li>
</ul>
