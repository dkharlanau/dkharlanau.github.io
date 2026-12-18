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

**Give an on-call assistant more responsibility only after you have evidence that it can handle the job.** Finding the right record and fixing a production issue are different jobs. I'd make the first one useful before giving the assistant a way to do the second.

## Two screens, two different answers

Imagine you're on support when a buyer calls about a purchase order. The supplier's address was corrected this morning, but the open order still shows the old street. The integration monitor says the update succeeded. The buyer wants to know whether to send the order now, and someone suggests sending the address update again.

Before I touch the integration, I'd ask which screen the buyer is looking at. A transport acknowledgement might mean that the message arrived, not that the target applied the new address. But suppose we read the target supplier record and it already has the correct street. That changes the next step. The open purchase order might keep the address it copied when it was created. In that case, another update to the supplier record might not change the document the buyer actually needs. The target record and the purchase order can disagree without giving us a reason to resend anything.

I'd give the assistant a narrow first job. Collect the reference for the change, the target supplier record and the purchase order the buyer has open. Keep the time of each observation and link back to the source. If one record isn't available, say which one and why it matters. A useful answer could be: “The target supplier record shows the new street. The open order still shows the old one. I haven't confirmed whether changes are meant to update orders that are already open. Please check that with the purchasing owner before sending this order.” That's more helpful than a confident diagnosis that leaves the buyer to guess what is safe.

## Run it beside the current process

I would compare that read-only assistant with what the support team already does. Use a few similar incidents and let someone who knows the process check both sets of answers. Time the work until the engineer has an answer they can use, not just until the assistant sends a reply. If it finds an incident number quickly but the engineer spends five minutes checking that it belongs to the right order, count those five minutes.

Then change one fact at a time. Let the receiving record be current in one case and behind in another. In a third, remove permission to read it. Can the assistant explain why the next owner changes between those cases? Does it ever turn “I couldn't check” into “nothing changed”? Put one ordinary case in the set as well. A system that escalates everything might avoid a wrong answer and still make the support desk slower.

If the support lead sees consistent value, I'd let the assistant draft a proposed action. It could prepare a ticket for the purchasing owner with the evidence and the narrow question they need to answer. It could also suggest a test in a non-production system. A person checks the proposal before it becomes an action. If the draft adds no clarity or takes longer to review than writing the ticket by hand, there is no reason to move further.

## If the team wants to let it act

I'd start with something narrow and easy to stop. For instance, an agreed workflow could create an internal follow-up task for a verified known incident type. Check who owns the task, whether one already exists, and what to do if the task service doesn't reply. Changing a purchase order is a different action, with its own authority, checks and recovery plan. A successful read-only pilot doesn't approve that change.

Before expanding the assistant's role, I'd ask for two things: fewer minutes to useful evidence and no loss of the distinction between a verified fact and a missing record. I'd also ask the on-call lead who can stop the pilot if it starts giving the wrong advice. That's the ladder I'd remember: **gather the evidence, draft the next step, authorize the action.** It's fine to stop on the first or second rung if that's where the system is useful.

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
  <li><time datetime="2026-12-18">2026-12-18</time><span>Expanded the spoken lesson with a purchase-order investigation and criteria for widening a support assistant’s responsibilities.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Explained why drafting a proposed action is a separate step before execution. Added an English speaking exercise with a new decision to explain and a self-check.</span></li>
  <li><time datetime="2026-12-17">2026-12-17</time><span>Reworked the supplier-address case to separate a message marked sent from a confirmed change in the receiving system.</span></li>
</ul>
