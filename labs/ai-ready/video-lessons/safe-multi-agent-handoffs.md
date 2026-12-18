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

**A timeout tells you the reply is missing, not that the action failed.** If an agent asks another system to do something and hears nothing back, check what happened to the first request before you repeat it.

You're running a workshop tomorrow. A participant says their confirmation email never arrived. The assistant finds the booking, doesn't see a send in yesterday's report and asks the mail service to send a confirmation. Then the service stops responding. Should the assistant try again?

The first request may never have reached the service, or it may still be waiting in a queue. The service could even have sent the email just before the connection dropped. All three situations look like silence to the assistant. To the participant, the difference is another empty inbox or two copies of the same message.

## Decide who gets to act

I'd start with one workflow and give one person or service ownership of sending. The workflow can check the booking, look up the original send, and decide whether the agreed retry policy applies. An agent is useful when the participant's message is unclear. It can work out whether they're asking about confirmation or something else, but that shouldn't let it skip the check before sending.

If you later split the work across helpers because they have different evidence or permissions, keep the send decision in one place. Otherwise two helpers can make the same reasonable decision from the same incomplete evidence.

## What the next person needs to hear

Put yourself on the support desk. “I think it went through” gives you almost nothing to work with. “The send request was made at ten, and we didn't get a reply” tells you what happened. Include the reference and the time of the last check so the next person can look up the request instead of starting over.

If the mail log shows it was sent, don't send again. If it shows the request is still waiting, give it time. A retry is only an option if you can show the first attempt finished without sending, or if the service has a tested way to make repeated requests count as one. When you still can't tell, hand the open question to the service owner.

## One thing to try

Pick a process that matters to you, such as an expense approval or a warehouse update. Where would you look if the receiving system did its work but the reply never came back? For an update from SAP to a warehouse service, I'd trace the original request and then check the delivery record in the receiving system. If that record isn't available, I'd say what we checked and leave the result open. The rule I'd take from the exercise is simple: find the first action before asking anyone to repeat it.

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
  <li><time datetime="2026-12-18">2026-12-18</time><span>Added an English speaking exercise with a new decision to explain and a self-check.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Added an offline Python replay so you can compare checking the original request with a blind retry and count the resulting sends.</span></li>
  <li><time datetime="2026-12-17">2026-12-17</time><span>Added a workshop confirmation example to show why a missing reply is not a reason to send again.</span></li>
</ul>
