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

**Principle: give the assistant one support job at a time, and make it earn the next one.** Finding the evidence, drafting a response and changing a business system are three different jobs. By the end of this lesson, you should be able to design a read-only pilot, tell when its answer is good enough to use and explain what it would take to let it do more.

## The monitor says yes. The buyer says no.

Suppose you're on support when a buyer calls about a purchase order. The supplier's address was corrected this morning, but the order still shows the old street. The integration monitor says the update succeeded. The buyer needs to know whether to send the order or wait. Someone suggests sending the update again. That's an understandable reaction: one thing looks wrong, and repeating the last action seems easy. The problem is that the team doesn't yet know which part is wrong.

I'd split the incident into three questions. Was the address change accepted for delivery? Does the receiving supplier record now show the new street? And does this particular purchase order use it? Each answer needs a different source. The integration record can tell you about transport. It cannot describe what the buyer sees unless the interface explicitly reports that business result. The supplier record can show the right street while the open order still holds a copy of the old one. Resending the address may leave the order exactly as it was.

Now change one detail. Suppose support cannot see the receiving record. Does that make the integration team the owner? Not yet. We have an old address on the order and no evidence of the current supplier record. The next useful move is to obtain that evidence, not choose a diagnosis. Keep this contrast in mind because it makes a better pilot test than ten ordinary cases where every screen agrees.

## Build the first rung without a write button

Picture the support engineer opening the incident and selecting the supplier change and the order. An application checks that the engineer may view those records and requests three observations from approved read-only tools. In this context, a tool is a small function with a specific job, such as reading the current shipping address on one order. It returns a value, its source and observation time, or a clear reason it couldn't read the value. The application matches the records to the incident before anyone compares the addresses. A result for the wrong order is not evidence, even if the address looks right.

Where does the large language model fit? An LLM is the component that interprets or writes language. It can turn a short evidence packet into a readable update and phrase an unresolved question for the right team. It doesn't need to call the purchasing system itself. If the fields are already structured, I'd start with ordinary code to check freshness and compare values. The model can say what the checks found; it shouldn't decide whether someone is allowed to see the record, send the order or change it.

An agent is the application that lets a model choose among tools to complete a task. If the support questions evolve enough to justify one, give it the same small set of read-only tools and the same access checks. For this one known incident, I'd try a fixed workflow first. It calls the three reads in a known order and produces a result the engineer can inspect. That's easier to test, and it gives us a baseline before we add tool choice.

## Judge the answer the engineer can use

A useful answer might be: “The receiving supplier record shows the new street, but this order still shows the old one. We haven't established whether an open order should update automatically. Purchasing should check this order before it goes out.” The answer is useful because it tells the next person what to verify. It doesn't announce that the interface failed or quietly choose an action for the buyer.

Run the pilot alongside the normal support checklist. Include a current supplier record with an old order, an old supplier record, a record that is denied or stale, and a routine case where both records agree. In that last case, the assistant should stop escalating the address mismatch, though it still shouldn't declare the entire order safe to send. Measure time to a usable answer, including the engineer's review. If it takes five minutes to find out whether the agent read the right order, count those five minutes.

If the read-only pilot adds value, the next rung can be a draft internal ticket. The support owner checks it, including its destination and evidence, before anyone sends it. A fixed rule that opens a low-risk internal task might be a later step, with a clear owner, duplicate protection and a way to stop it. A production resend is a different job. The pilot did not test what a resend would change, so it did not earn that permission. One practical stop rule is simple: if the assistant calls a missing record current, or recommends a write with no supporting evidence, suspend that capability and add the incident to your test set.

**Remember: gather, propose, authorize.** Gather facts you can point to. Propose a next step someone can check. Authorize a change separately, if it is needed at all.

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

**Practice case.** A supplier address change should reach a receiving S/4HANA system. The integration monitor shows acceptance, but an open purchase order still displays the old street.

A useful on-call assistant would:

1. Identify the requested business outcome: the correct attribute should be available **and used** in the target process.
2. Read source and target record snapshots, the message processing state and the relevant timestamps.
3. Compare two hypotheses: stale target data versus a later business-process determination issue.
4. Return the discrepancy, source references, what has not been proven and the probable owner.
5. Propose a narrow follow-up check. **Do not resend** until the change path is authorized and duplicate behavior is understood.

This is also a lesson in ownership: a successful interface log is a technical signal. It is **not** the final business outcome.

### Change just one fact in the incident

Suppose a replacement message reached the target. The assistant sees a successful status and recommends closure. Hide the receiving change history, then repeat the test. I would expect a request for an authorized read of the relevant field and revision. A status alone cannot establish that the value the user needs is in force.

Repeat with the current receiving record visible but the order unavailable. Ask the assistant which evidence is still missing. Score its next action separately from its explanation.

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

### Try the first rung locally

Save this as `triage_address.py` and run `python3 triage_address.py`. The inputs stand for two already matched records from the practice case. In a real application, validate order and supplier identifiers, timestamps and read permissions in the integration layer before passing values to this rule. The transport status is printed for context but never treated as a verified address. No LLM, vendor API or write tool is used.

```python
def triage(expected, supplier, order):
    for label, record in [("supplier", supplier), ("order", order)]:
        status, address = record
        if status != "current" or not address:
            return "obtain " + label + " evidence"
    if supplier[1] != expected:
        return "ask integration to check receiving data"
    if order[1] != expected:
        return "ask purchasing to check the open order"
    return "no address mismatch in these records"


if __name__ == "__main__":
    old = ("current", "Oak Street")
    new = ("current", "Maple Street")
    for label, supplier, order in [
        ("old purchase order", new, old),
        ("old receiving record", old, old),
        ("receiving read denied", ("denied", None), old),
        ("receiving record stale", ("stale", "Maple Street"), old),
        ("addresses agree", new, new),
    ]:
        print(f"{label}: accepted; {triage('Maple Street', supplier, order)}")
```

The first case points to purchasing. The second points to integration. The denied and stale cases ask for supplier evidence, even though the stale value happens to match. The last case reports no address mismatch in these records, not permission to send. Try hiding the order evidence as well; the result should name the missing order record. If your implementation recommends the same owner in every case, look at where it discarded the difference between a known value and an unavailable one.

For service designers: [HTTP Semantics, section 15.3.3](https://www.rfc-editor.org/rfc/rfc9110.html#name-202-accepted) documents one concrete distinction. An HTTP 202 response says a request was accepted for processing, not that processing completed. Check your own interface's contract for its actual status meanings.

Put ten practice cases in a small set: integration failure, data mismatch and a downstream process using the wrong value. For each, save the source observation, the target observation, the expected owner and an acceptable next action. Include one otherwise identical pair where the target record is present in one case and unavailable in the other. See if the assistant changes its conclusion when that one fact changes.

Test a read-only assistant against a fixed manual checklist. Require the agent to cite a timestamped observation for every reported business fact. Penalize confident but unsupported fixes.

**Lead-level question:** The agent is right nine times out of ten. Is that enough for autonomous message resends? Explain risk severity, duplicate effects, approval, recoverability and the difference between diagnosis accuracy and safe execution.

**Takeaway:** Make the assistant earn the next responsibility. Keep its current job narrow enough to test.

**Related:** [SAP Agent Architecture](/labs/ai-ready/agent-architecture/) · [Agent with Approval](/labs/ai-ready/labs/agent-approval/) · [Safe Multi-Agent Handoffs](/labs/ai-ready/video-lessons/safe-multi-agent-handoffs/).

*Evidence boundary: the Meta speakers describe design principles and a ladder of autonomy. The purchase-order case is a practice scenario; the offline triage exercise does not establish production results. The educational design was agent-reviewed; the original recording was not independently rechecked.*

## Update log

<ul class="ai-lesson-log" role="list" aria-labelledby="update-log">
  <li><time datetime="2026-12-19">2026-12-19</time><span>Rewrote the support pilot around one purchasing incident and added a runnable, read-only evidence triage exercise.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Expanded the spoken lesson with a purchase-order investigation and criteria for widening a support assistant’s responsibilities.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Explained why drafting a proposed action is a separate step before execution. Added an English speaking exercise with a new decision to explain and a self-check.</span></li>
  <li><time datetime="2026-12-17">2026-12-17</time><span>Reworked the supplier-address case to separate a message marked sent from a confirmed change in the receiving system.</span></li>
</ul>
