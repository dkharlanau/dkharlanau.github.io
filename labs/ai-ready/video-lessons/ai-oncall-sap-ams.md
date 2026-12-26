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
last_modified_at: 2026-12-24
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

The integration monitor is green. The buyer says the purchase order is still wrong. Who do you believe?

In enterprise systems, both people may be telling you the truth. The technical interface may have processed a message successfully, while somebody waiting for a business result still has a real problem.

I want to use that situation today to explore one of the most promising roles for an AI agent in an enterprise: helping the people who support production systems. We'll design the first version in a way that lets us prove its value before giving it the ability to change anything.

## The monitor says yes. The buyer says no.

A buyer contacts the support team. A supplier's address was changed this morning, but her purchase order still has the old street. She needs to send that order, and she's not sure whether the address is correct.

A support engineer checks the integration monitor. It shows a successful message. Another colleague suggests resending the address update.

Before doing that, I'd like to follow the information through the business process. We can start with the system where the supplier was changed. Did that system record the correction? Next, we check the supplier record in the receiving system. Does that record contain the new address? Finally, we check the particular purchase order that the buyer is talking about.

Those are three separate observations. They answer different questions.

Suppose the receiving supplier record does contain the new street. We have evidence that the record currently contains the desired value. If we can also relate that observation to the actual change, we can investigate the next part of the process. Is an existing purchase order supposed to reflect a change to the supplier record, or is the address on that order meant to stay as it was? That is a business rule which purchasing needs to clarify.

Now suppose we cannot read the receiving supplier record. In this case, we cannot make the same diagnosis. We can see that the message was processed and that the order has the old address, but we haven't established what happened to the supplier record between those two points.

This is an important part of incident analysis: when we don't know a fact, we shouldn't invent the missing link in the story. And we shouldn't tell somebody to repeat an operation just because we're unsure of the result.

## Build the first rung without a write button

Let's design an assistant that helps the support engineer work through this problem. I'd begin with a very narrow assignment. Collect the available evidence for the selected supplier change and purchase order, then show what that evidence supports.

The engineer opens an incident and confirms the references. The application checks whether the engineer has access to those records. We give it three approved read operations: one for the source correction, one for the receiving supplier record, and one for the purchase order.

In many system landscapes, those records come from different services. The interfaces might have different formats and return different kinds of errors. An adapter is a small component that knows how to call one particular source and turn the response into a format that the rest of our application can use.

For example, the order adapter can read the address from the purchase order and return the order reference, the observed value, when the observation was made and the result of the read. It shouldn't silently fill in a missing value from another system.

I would ask the developer to preserve those details for each observation. An address that was checked just now is different from an address we saw yesterday. A valid record is different from a request that was denied. If there's a mismatch of order references, we may be looking at the wrong business object altogether.

Once the three reads are available, we have a choice. If every support incident of this type requires the same three observations, a fixed workflow can run them and compare the evidence. The language model can then help the engineer understand the result. It can summarize the discrepancies and propose a useful follow-up question.

Where the next lookup really depends on what we've found, we can make the application more flexible. The model could propose another approved read tool, and the application could execute it after checking the scope and parameters. The important part is that the model has a limited set of responsibilities. It is helping investigate the incident, not acting as the owner of purchasing or the integration process.

Consider where this design differs from giving an agent a production account with every available support function. The first release doesn't need a resend tool. It doesn't need to change a supplier or release the order. We don't even need the model to be available to collect the basic evidence. If the model service is down, the application can still show the three structured observations to the engineer.

I find that last point particularly valuable. It's easier to evaluate a new component when the existing process remains useful without it.

## Judge the answer the engineer can use

What would a good investigation result sound like? Let's say we found the new address in the receiving supplier record and the old address in the purchase order. The assistant could report that difference, show the record references, and ask purchasing to establish whether the existing order is expected to change.

That is a specific next step. It does not promise that the entire purchase order is valid, or that the interface caused the change. If the receiving supplier record was unavailable, the report should instead say that we could not establish its current state.

How would I measure whether this assistant helps? I wouldn't begin with how quickly it writes a response. I'd watch what happens after the engineer receives it.

Does the support engineer accept the evidence and take the next step, or do they need to repeat the investigation from the beginning? Do the references lead to the right order and supplier? Does the report make unknown observations visible? When no meaningful mismatch exists, does the tool avoid creating unnecessary work?

Use the same kinds of cases for the existing support checklist and the new assistant. Include at least one where the records agree, one where they differ and one where a read is refused or stale. The short exercise with this lesson is designed to help reason about those cases. It uses practice records and demonstrates the diagnosis and handoff. It is not evidence about a live SAP installation.

Let's imagine we do have a useful read-only assistant. The support team now wants the assistant to open tickets automatically.

I would treat that as a separate design decision. A suggested ticket can be reviewed before it is submitted. An automatically created ticket enters somebody else's queue. We need to think about duplicate protection, which team should receive the case, whether the evidence is sufficient and what happens when the service creates a ticket but the reply is missing. We didn't test any of that while the assistant was only reading data.

There is a further difference between creating a narrowly scoped ticket and resending a production message. Those operations have different consequences. Each one needs its own policy, test cases, owner and way to stop it.

This gives us a useful model for introducing autonomy. Instead of starting with a powerful assistant and promising to supervise it, we can begin with evidence collection, then reviewed proposals, and eventually limited actions if the results justify them. Each new capability has a particular decision and a particular set of things that can go wrong.

If the assistant begins presenting stale observations as current or recommending writes without the evidence they need, I'd suspend the affected capability and investigate. We want to learn from the failure before expanding the scope.

Let me return to the buyer who needs to send her purchase order. A support assistant doesn't have to change any production records to help her. Giving the right people an accurate, useful explanation of the discrepancy may already be a valuable outcome.

If you're planning your own pilot, take one support question and identify the minimum set of observations that would allow an engineer to answer it. Build and test those reads before deciding what you want the language model to do.

If you can answer that support question without any write capabilities, you have a useful, concrete starting point for an enterprise pilot.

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
  <li><time datetime="2026-12-24">2026-12-24</time><span>Reworked the read-aloud narrative for the solo episode; retained the practical lesson and stable URL. <a href="https://github.com/dkharlanau/dkharlanau.github.io/pull/740">Publication record</a>.</span></li>
  <li><time datetime="2026-12-19">2026-12-19</time><span>Rewrote the support pilot around one purchasing incident and added a runnable, read-only evidence triage exercise.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Expanded the spoken lesson with a purchase-order investigation and criteria for widening a support assistant’s responsibilities.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Explained why drafting a proposed action is a separate step before execution. Added an English speaking exercise with a new decision to explain and a self-check.</span></li>
  <li><time datetime="2026-12-17">2026-12-17</time><span>Reworked the supplier-address case to separate a message marked sent from a confirmed change in the receiving system.</span></li>
</ul>
