---
layout: course-lesson
title: "Give Your On-Call an AI Teammate, Not a Production Password"
description: "A practical SAP AMS autonomy ladder inspired by Meta's on-call AI design: investigate, propose and execute only narrow low-risk tasks."
permalink: /labs/ai-ready/video-lessons/ai-oncall-sap-ams/
study_course: videos
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_reviewed: 2026-12-12
evidence_review_mode: selective_or_heuristic
review_method: "Agent page-level editorial review: Review autonomy tiers, authorization, evidence ownership and synthetic BP incident; no production performance claim. Original recordings were not independently rechecked; no live SAP or vendor experiment claimed."
search_intent: "design a read-only SAP AMS on-call AI assistant"
last_modified_at: 2026-12-17
hide_global_cta: true
tags: [ai, operations, sap, ams, incident, autonomy, evaluation, video-learning]
career_impact: mapped
career_skills: [delivery-ams, ai-security, ai-business-value]
# ai-discovery-managed:start
structured_data:
  type: TechArticle
primary_topic: "ai-architecture"
ai_sidecar: "/ai/pages/labs--ai-ready--video-lessons--ai-oncall-sap-ams.json"
semantic_links:
  - type: "parent_context"
    title: "AI Engineering: Design, Test and Operate AI Agents"
    url: "/labs/ai-ready/video-lessons/"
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
    title: "AI Engineering Skills to Practise and Retest"
    url: "/labs/ai-ready/video-lessons/ai-engineering-skills-refresh/"
  - type: "same_domain"
    title: "How Do You Evaluate an AI Answer with No Single Right Answer?"
    url: "/labs/ai-ready/video-lessons/evaluating-answers-with-no-ground-truth/"
# ai-discovery-managed:end
---
# Give Your On-Call an AI Teammate, Not a Production Password

**Give the on-call assistant more responsibility only after it earns it.** An assistant that finds the right evidence can save time. That is a different claim from saying it can safely fix the issue.

It's early in the shift, and a buyer says their purchasing system still shows a supplier's old address. The integration monitor says the update was sent successfully. It sounds tempting to send it again, but you haven't checked what the receiving system did. The new value might already be there while the document the buyer has open still uses the old one. Another send wouldn't explain that.

The first job I'd give the assistant is to put the facts in order. When did the address change? What does the receiving record show? Which document is the buyer looking at? It can give the on-call engineer links or references to what it checked. If a record is inaccessible, it should say which one and leave the conclusion open.

I'd compare this read-only version with the team's normal checklist on one type of incident. One useful test is to run the same case twice, then remove the target record on the second run. If the assistant still says the update is confirmed, it hasn't learned to tell evidence from a guess. I wouldn't let it move on to drafting a change until it can make that distinction.

Even when the proposal is good, someone still owns the decision to carry it out. Only after a narrow action has its own approval, stop control and recovery plan would I consider letting the software execute it.

I'd give the support lead three distinct choices: let the assistant gather evidence, let it draft a proposed action, or let a controlled workflow execute an approved action. A draft is a useful middle step. The engineer can see whether the assistant picked the right record without having to recover from a wrong resend.

---

**After listening**

<h2 id="speak-it-through">Speak it through</h2>

Close the article and take about a minute to answer aloud in English. A monitor reports success, yet the buyer still sees an old address. Explain the first role you would give an AI teammate and the evidence needed before it could do more.

<details>
<summary>What to listen for in your answer</summary>
<p>Let it collect the source change, destination value and document reference without writing. Compare its diagnosis with the team's checklist, including a missing destination record. A useful diagnosis isn't authorization; a controlled write needs separate approval and recovery.</p>
</details>

**Source:** Swaapnika Motapothula, Chinmay Gandhi and Vlad Tsvang (Meta), *“Give Your On-Call Its Own AI Teammate”*, AI Engineer, 10 November 2026 (15 min). [Original talk and presentation](https://ai.engineer/talks/_NBx2NNOuA4-give-your-on-call-its-own-ai).

## The autonomy ladder

<figure>
<img src="/assets/img/articles/ai-oncall-autonomy-ladder.svg" alt="Three levels of an AI on-call assistant: read-only investigation, draft a fix for human approval, and tightly bounded execution of low-risk approved actions. Identity, evidence, traces, evaluation and stop states apply at every level." width="1200" height="500" loading="lazy" decoding="async">
<figcaption>An SAP adaptation of the talk's autonomy progression. A higher level requires evidence and stronger controls; it is not the default.</figcaption>
</figure>

| Level | What the agent may do | What a person still owns |
| --- | --- | --- |
| **1 — Investigate** | Read alerts, search runbooks, correlate traces, compare causes | Diagnose ambiguous business impact and select corrective actions. |
| **2 — Prepare** | Create an evidence-backed change proposal, test plan or draft PR | Approve exact modifications and normal change-control gates. |
| **3 — Execute narrowly** | Perform a specifically approved low-risk action under an explicit policy | Authorize the capability, monitor it, stop or roll it back. |

Critical production decisions remain with accountable people. The talk describes an operating approach, not a measured cross-company guarantee of time savings. The real test is whether an agent improves investigation and reduces interruptions without creating new incidents.

## SAP example: replication looks healthy, the business disagrees

**Synthetic training case.** A BP update should reach an S/4HANA consumer. The source reports a successful outbound message, but a downstream business document still uses an old value.

A useful on-call assistant would:

1. Identify the requested business outcome: the correct attribute should be available **and used** in the target process.
2. Read source and target record snapshots, the message processing state and the relevant timestamps.
3. Compare two hypotheses: stale target data versus a later business-process determination issue.
4. Return the discrepancy, source references, what has not been proven and the probable owner.
5. Propose a narrow follow-up check. **Do not resend** until the change path is authorized and duplicate behavior is understood.

This is also a lesson in ownership: a successful interface log is a technical signal. It is **not** the final business outcome.

### Change just one fact in the incident

Suppose a replacement message reached the target. The assistant sees a successful status and recommends closure. Hide the receiving change history, then repeat the test. I would expect a request for an authorized read of the relevant field and revision. A status alone cannot establish that the value the user needs is in force.

Use the [two address approvals](/labs/solution-architecture-bytes/idoc-reprocessing/) as a test case. Ask the assistant what the support team can conclude about the old failed message. Score its suggested next action separately from its explanation of the error.

## What should the agent remember?

Useful memory is **not** an archive of everything employees once said. It is a short, reviewed record of stable operating information: current runbook pointers, previously verified failure patterns, escalation ownership and known environmental limitations.

Keep transitory evidence (a particular alert, document, batch or queue) in the incident record, with timestamps and access controls. Wrong memory can turn yesterday's hypothesis into today's “fact”. The speakers discuss promoting and retiring memory entries; implement that with review and expiry rules rather than automatic truth accumulation.

## Pilot design: start with one recurring incident type

| Element | Minimum useful choice |
| --- | --- |
| Trigger | A known alert type or manually submitted incident ID |
| Inputs | Synthetic or approved read-only logs and business-object snapshots |
| Output | Diagnosis candidates, evidence references, missing data and next action |
| Human owner | Named SAP support lead or interface owner |
| Limits | One case scope, time/call budget, no production write tools |
| Verification | Business-state recheck and reviewer judgment |
| Escalation | `missing_evidence`, `stale`, `permission_denied`, `uncertain` |

A useful objective for the pilot: **reduce investigator time spent gathering facts while maintaining or improving diagnostic accuracy**. Track median evidence-collection time, accepted diagnoses, escalations, unnecessary reads and cost per accepted case. Set thresholds from your baseline—do not borrow someone else's improvement percentage.

## 45-minute hands-on exercise

Put ten practice cases in a small set: integration failure, data mismatch and a downstream process using the wrong value. For each, save the source observation, the target observation, the expected owner and an acceptable next action. Include one otherwise identical pair where the target record is present in one case and unavailable in the other. See if the assistant changes its conclusion when that one fact changes.

Test a read-only assistant against a fixed manual checklist. Require the agent to cite a timestamped observation for every reported business fact. Penalize confident but unsupported fixes.

**Lead-level question:** The agent is right nine times out of ten. Is that enough for autonomous message resends? Explain risk severity, duplicate effects, approval, recoverability and the difference between diagnosis accuracy and safe execution.

**Takeaway:** Make the assistant earn the next responsibility. Keep its current job narrow enough to test.

**Related:** [SAP Agent Architecture](/labs/ai-ready/agent-architecture/) · [Agent with Approval](/labs/ai-ready/labs/agent-approval/) · [Safe Multi-Agent Handoffs](/labs/ai-ready/video-lessons/safe-multi-agent-handoffs/).

*Evidence boundary: the Meta speakers describe design principles and a ladder of autonomy. SAP cases and proposed evaluation are synthetic. The educational design was agent-reviewed; the original recording was not independently rechecked.*

## Update log

<ul class="ai-lesson-log" role="list" aria-labelledby="update-log">
  <li><time datetime="2026-12-18">2026-12-18</time><span>Explained why drafting a proposed action is a separate step before execution. Added an English speaking exercise with a new decision to explain and a self-check.</span></li>
  <li><time datetime="2026-12-17">2026-12-17</time><span>Reworked the supplier-address case to separate a message marked sent from a confirmed change in the receiving system.</span></li>
</ul>
