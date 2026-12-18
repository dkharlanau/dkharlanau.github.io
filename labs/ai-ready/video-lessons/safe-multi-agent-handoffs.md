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

**Principle: check the first attempt before you repeat an action that can change something.** A timeout tells you that the reply did not arrive in time. It does not tell you that the action failed.

**What you will build:** a small Python replay of a lost reply, with two ways to recover. One checks the original request. The other sends again. You will count the sends and see what the application can honestly report in each case. You need no mail account or AI key.

## The email that might already be on its way

Sam is running a workshop tomorrow. A participant asks, “Did you send my confirmation? I can't find it.” Notice what they did not ask: “Please send another one.” A language model can help Sam tell those requests apart and draft a clear reply. But it has no way to know whether a message left the system unless the application gives it evidence. This is an important difference from Lesson 1. A packing check reads a record. A confirmation send changes something outside the conversation.

Suppose the booking app has already tried to send the message. It waited for the mail service and then timed out. Put yourself in Sam's place for a moment. Would you rather send again or wait? Now imagine the mail service accepted the message just before the connection dropped. Would you make the same choice? The point is that the app sees the same timeout in both situations. Better wording in the prompt won't give it facts the mail service never returned.

Before the first attempt, I would have the booking app save a reference for this particular confirmation. The booking number tells you who and what the message belongs to. The request reference tells you which action you're checking. If the participant later changes sessions and needs an updated confirmation, that's a new action for the same booking. If the first reply was simply lost, keep the original reference. Giving a repeat a new reference makes it much harder to tell whether you've sent the same message twice.

## Decide who gets to act

Here's how I'd split the work. The booking app owns the send decision. It gives one worker, a program that handles the send outside the conversation, the booking and the original request reference. The worker calls the mail service. If the reply is lost, it uses the same reference to check the service's status. The status comes back to the app as data. A language model can turn it into a helpful sentence, but it cannot turn “I don't know” into permission to send.

What should the worker do with the status? If the mail service confirms the send, stop. That does not mean the participant opened or even received the email. It means repeating the same send isn't the right first move. If the service says the send is queued, wait and check again within a limit. If the service confirms it rejected the request before sending, fix the reason first. Sending the same request to an invalid address is not recovery.

The hard case is when there is no matching record, or the worker isn't allowed to see it. Don't turn either result into “nothing happened.” It may take time for a record to show up, or you may be checking from the wrong account. A repeat can be safe if the provider explicitly promises to treat the same request key as the same operation within a known window. That's called idempotency. Think of showing the same claim ticket twice: there is still only one parcel to collect. Writing a reference into our own log doesn't make the provider honor it. If we cannot verify the outcome and we have no such guarantee, leave it unknown and hand it over.

## What the next person needs to hear

Compare two messages Sam could get. “I think the confirmation went out” sounds reassuring, but there is nothing to act on. “The send for booking 42 timed out. I checked for the original request, but this app can't read the provider's log. There has been no retry here. Please check with the mail service before resending.” Now Sam knows which action to look for, why the answer is uncertain, and who should decide next. That is a handoff: the next person gets the state of the work, not just the previous person's guess.

You don't need another agent to make this reliable. One worker can submit, check and hand back an outcome. If you later add a helper that reads booking records or explains the delay, it should use that outcome. It shouldn't gain its own send button. Adding a second opinion is useful when the language is unclear. Adding a second writer doesn't resolve what happened to the first write.

## One thing to try

Before running the exercise, predict the result when the service records a send but the reply never comes back. Checking the original request finds one send. Repeating blindly creates a second one. Now keep the same timeout and take away access to the sending log. The test can still see that one send happened, because it owns the mock records. Sam's app cannot see it and must report “unknown.” The takeaway is simple: **same action, same reference, check before repeating.**

---

## After listening: try it with two mock services

<h3 id="speak-it-through">Speak it through</h3>

Close the article and take about a minute to answer aloud in English. The mail request returned no reply. In one case the provider shows a pending send; in another it confirms the request was rejected before sending. Explain both next steps, then say what changes if status cannot be read.

<details>
<summary>What to listen for in your answer</summary>
<p>Wait on the pending send. For a confirmed rejection, fix the cause and retry only under the agreed policy. When the outcome is unknown, look up the original request or escalate; don't assume that silence is permission to send again.</p>
</details>

**Build the flow.** Save the action reference before calling the mail service. Give the worker separate submit and lookup functions. Route a timeout to lookup, not back to submit. Return the request reference, the known status and the next owner to the app. If the worker cannot read the provider's status, return unknown and keep the original reference. The Python example keeps records in memory so you can see the decisions. A real app needs persistent storage for the reference and authorized status access.

**Problem to reproduce.** The mail service records the send but drops its reply. Run one lookup using the original request ID, then confirm that the service received no second send. If the lookup is unavailable, the caller must leave the outcome open.

**Scope and constraints.** Use this exercise when the assistant can initiate an external action, such as sending a confirmation email. Use mock records only. If access to the mail log is denied, the assistant must leave the outcome unknown; it must not treat missing access as proof the email was never sent.

**Example.** The mock mail service records one send for request 42, then drops the reply. The expected result is one send and a confirmed outcome only after a permitted lookup finds that record. If the lookup is unavailable, the result stays unknown and the send count stays at one.

Download [confirmation-replay.py](/labs/ai-ready/video-lessons/examples/confirmation-replay.py), open a terminal in the same folder and run:

~~~bash
python3 confirmation-replay.py
~~~

Before running it, predict the send count in two cases. First, the service records the send but loses the reply. Reading the record should confirm one send. Second, the same lookup is denied. The system should report an unknown outcome, still with one send. The script can count the send because it owns the practice records; a denied caller cannot see that count.

In the file, follow `replay`, then `MailLog.submit`, then `after_timeout`. Look for the point where the worker stops waiting but a send is already in the list. The trace below reports the final status plus the test's own count, not what a caller with a denied lookup could know.

~~~text
reply lost after send: confirmed; sends=1
same timeout, lookup denied: unknown; sends=1
no record for this request: unknown; sends=0
reply lost, blind retry: confirmed; sends=2
~~~

Compare both with a blind retry after the same lost reply. It records two sends for the same booking. Then check the case with no matching record: another booking exists, but it cannot confirm this one. Five local tests check the outcomes and counts. The script uses only Python and makes no network requests. It does not test your mail provider, concurrent helpers or how long real records take to appear.

[HTTP 202 Accepted](https://www.rfc-editor.org/rfc/rfc9110.html#section-15.3.3) is not confirmation of completed processing. If the flow uses SAP Cloud Integration, [Monitor Message Processing](https://help.sap.com/docs/integration-suite/sap-integration-suite/monitor-message-processing) can help trace the request. Verify the business result in the receiving system or its authoritative status endpoint.

### Check the assumption before releasing a retry

Suppose Sam changes the address on booking 42 while the first send is still unconfirmed. A colleague suggests trying again with the original request key and the new address. Would you allow it?

Not as a retry. The key identifies one action with one set of inputs. If you change the address, you cannot rely on a guarantee for repeating the same action. The app should keep the first outcome open and have the authorized owner decide whether to start a new send with a new reference. In a real implementation, save the message version and an internal recipient reference with the request so the worker can detect that the inputs have changed. Avoid putting raw addresses or message text in a general-purpose application log. That comparison is a release check for the production design, not behavior implemented by this mock.

**Further reading.** The four handover habits adapt Girish Konda’s SAFE proposal from his AI Engineer talk, [Your Sub-Agents Are a Distributed System. Treat Them Like One](https://ainotes.us/summary/your-sub-agents-are-a-distributed-system-treat-them-like-one-girish-konda). It is a design heuristic, not a delivery guarantee. These examples are for practice. The original recording was not independently rechecked.

**Related:** [Agent Architecture](/labs/ai-ready/agent-architecture/) · [Standard Agents](/labs/ai-ready/standard-agents/) · [ERP Agent Gateway](/labs/business-ai/erp-agent-gateway/).

## Update log

<ul class="ai-lesson-log" role="list" aria-labelledby="update-log">
  <li><time datetime="2026-12-18">2026-12-18</time><span>Started with what the learner will build, followed one confirmation through the app and worker, and showed the exact replay results.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Expanded the read-aloud lesson to follow a timed-out action through service status, safe retry, ownership, handoff and verification.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Added an English speaking exercise with a new decision to explain and a self-check.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Added an offline Python replay so you can compare checking the original request with a blind retry and count the resulting sends.</span></li>
  <li><time datetime="2026-12-17">2026-12-17</time><span>Added a workshop confirmation example to show why a missing reply is not a reason to send again.</span></li>
</ul>
