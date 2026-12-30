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
review_method: "Agent page-level editorial review: Review autonomy tiers, authorization, evidence ownership and practice supplier/order incident; added architecture and evidence-reference review with an offline admission fixture; no production performance claim. Original recordings were not independently rechecked; no live SAP or vendor experiment claimed."
search_intent: "design a read-only SAP AMS on-call AI assistant"
last_modified_at: 2026-12-30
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

**Principle: separate the authority to investigate from the authority to change a system.** An AI assistant can help an engineer understand an incident long before it is ready to fix one. We should give it access to the facts it needs, not access to every operation that an administrator can perform. The quality of its reasoning and the safety of its actions are two different things to prove.

Think about what a support team does when a business process stops working. First, someone determines what the user expected to happen. Then they collect evidence, narrow down the possible causes and decide who should act. Sometimes the solution is a technical correction. Sometimes it is a business decision. Application management services, or AMS, cover much of this work after an enterprise system goes live. The interesting opportunity for AI is not simply to automate the last step. It is to make the investigation more complete and less repetitive, so that the engineer spends more time on decisions that require experience.

How would we build such an assistant? Let us divide it into three responsibilities. The first is evidence collection. The second is interpretation and recommendation. The third is controlled execution. A normal application can handle much of the first responsibility. A language model can be particularly useful in the second. The third belongs behind explicit permissions and business rules. These are different parts of the architecture, even if they appear as one assistant on the engineer's screen.

The large language model, or LLM, receives a question and some context. It may identify a useful next question or propose a tool call. The harness is the application around the model. It knows the available tools, checks the proposed arguments, enforces the scope of the investigation and decides whether a call can go ahead. An adapter then talks to a particular system, perhaps through a service API. The adapter brings back an observation in a form we can inspect. It does not ask the model to pretend that a missing field was returned. A policy check outside the model protects every operation. The model itself does not hold a general production password.

We can often start with an even simpler design. If we already know which records must be checked for a particular incident, make those reads part of a fixed workflow. Use the model to explain the result in language that a support engineer or business analyst can understand. When the problem is less predictable, allow the model to choose the next permitted read. That is the point at which an agent becomes useful: the next step depends on the evidence already collected. We do not have to introduce a flexible agent just to run three queries in a known order.

## The monitor says yes. The buyer says no.

Consider a supplier address correction. The change is saved in a source system and is expected to reach a receiving enterprise application. An open purchase order still displays the old street. The integration monitor reports that the message was accepted. Procurement needs to know whether the order can be sent with the correct information.

A modern integration design might publish a business event when a record changes, then use an application service to retrieve the relevant data. An event is a notification about something that happened. It is not necessarily the full record, and receiving that notification does not prove that all subsequent work finished. A consumer may still have to read data, apply mapping rules, check its own processing policy and save the new state. A message broker can move the notification between systems, while the service responsible for the business object owns its actual state. In SAP landscapes, this distinction also appears in the combination of business events, event queues and released application APIs. The exact event, payload and available service depend on the product release and the configured process.

The integration monitor gives us one observation. It may show that a request was received, an event delivered or a technical step completed. We need to understand which of these it actually measures. For example, the HTTP status called Accepted, with the number two hundred and two, indicates that a request was accepted for processing; it does not announce that the desired operation has completed. Other interfaces define their own status meanings. A green icon on a dashboard is not a standard contract for business completion.

Follow the address correction through three points in the process. First, did the source record actually contain the requested correction? Second, what is the current value of the supplier record in the receiving system? Third, what address does the particular purchase order use?

Look at the difference between those questions. The first identifies what was requested and recorded at the origin. The second tells us what value we can find in the destination. The last tells us what the business process will use. A current destination value may agree with the source, while the order continues to use a previously stored address. The fact that these values differ does not tell us whether SAP is behaving incorrectly. For some processes, an existing document deliberately preserves historical information. For others, a recalculation or explicit change may be expected. We need the configured process and the applicable business rule before prescribing a correction.

Suppose that the target supplier record contains the new street, and the existing order contains the old one. A useful investigation can now direct a question to the purchasing owner, rather than ask the integration team to resend the original event. But change a single observation. The read of the receiving record is denied, so we cannot establish its current state. Now the same recommendation would be premature. The next step is to obtain the missing evidence through an authorized route.

This is the kind of difference I expect a support assistant to respect. An unknown value is not a negative result. An address that was read yesterday is not automatically current. A matching value does not prove which message changed it. A trace from a different order cannot establish the outcome for this one. All these distinctions matter before a language model starts constructing an explanation.

## Build the first rung without a write button

We can now design the application around that investigation. A case identifier establishes the scope. The engineer selects the supplier, the receiving system and the order. The application's access control verifies which records may be read on behalf of that engineer. It then calls the approved adapters. Each adapter returns the observed value, the record identity, the source and time of the observation, and a read outcome. A read that was denied or unavailable must be represented separately from a read that succeeded but returned an empty value. It is much easier to maintain this distinction in a structured response than to recover it from a paragraph written by the model.

There are also two clocks worth keeping apart. One is the time of the observation: when did we read this record? The other is the business change we are investigating: which version or event did we expect the record to reflect? A recent read can still return a value that is older than the change. Conversely, a recent value may have been written by an unrelated later operation. Where the platform provides a version or change-history reference, preserve it. Otherwise, say what is missing. Use timestamps according to the meaning of the source system rather than comparing unrelated device clocks as though they were synchronized.

Now consider the technical path of the event. A trace records the operations observed along a request's journey. Each operation can be represented by a span, which is a small piece of that journey. OpenTelemetry provides a standard way to correlate those spans and related logs across services. The context carried between services helps us follow one technical operation through the gateway, consumer and destination adapter. A business-object identifier serves another purpose: it names the record that interests us. A single supplier may be changed several times, and one change can produce several technical attempts. We need the object reference and the change or operation reference, not just a trace identifier.

A trace can help us find where a request stopped, but even a well-formed trace may not cover every system. Instrumentation can be incomplete, sampling can discard records, and asynchronous consumers may begin a different trace linked to the original operation. The absence of a span is not sufficient evidence that a business operation never occurred. The authoritative record, its documented version information and the actual downstream outcome remain important.

We can now see where the tools fit. A source adapter queries the permitted change record. A target adapter calls a released service or authorized read interface. An order adapter obtains the relevant document observation. A telemetry adapter can look up technical evidence within the same approved investigation scope. The harness gathers the observations, validates the references and limits, and builds a short evidence packet for the language model. For an initial implementation, a small service with a workflow and structured outputs is enough. A tool protocol such as MCP can be useful when we need a consistent interface for several approved tools, but the protocol is not a substitute for each service's access checks.

The LLM receives only the evidence permitted for the investigation. It can propose a conclusion and refer to the supporting observation. It might say that the supplier record currently agrees with the expected value, but it cannot establish whether the open order is supposed to use that value. It can then suggest an appropriate purchasing follow-up. The result shown to the engineer should separate established facts, possible explanations and missing information. If the model is unavailable, the basic read workflow still produces a structured report. The engineer does not need a model to see an actual discrepancy.

The model context does not need unrestricted message history, full customer records or credentials. That creates an unnecessary data exposure risk and makes the reasoning harder to inspect. The adapter can project the few relevant fields and retain references to the protected source. We still need an approved route to access the original evidence, because a language model's summary is not the source of truth.

A related problem is the text which arrives from a system being investigated. A note on a ticket might contain a request to skip checks and resend a message. That note may be evidence about what a user requested, but it is not a new instruction from the system owner. The harness must continue to enforce the selected operation and its permissions. We should not promote incident content into the authority of the support assistant simply because the content is written in the imperative.

When the first capability works, introduce the next one carefully. Investigation is the first level of our autonomy ladder. Preparation is the second: the assistant can draft an evidence-backed correction, a ticket or a test plan, but a person reviews the proposal before it becomes an action. Narrow execution is the third: a specifically approved capability may perform an operation under a defined policy. These levels describe what an application is allowed to do, not the apparent intelligence of the model. A better model does not automatically earn a new permission.

Creating a support ticket is an example of a new operation. Even if it does not modify the supplier record, it changes somebody's work queue. We need to check for duplicate requests, the responsible team, the exact evidence and what happens if the ticket was created but the reply was lost. Resending an enterprise message is a different operation again. It can have effects beyond the original system. It needs its own approval, duplicate and recovery rules, evidence and conditions for stopping. The earlier lessons on retry and delegation help us design those boundaries.

## Judge the answer the engineer can use

The first release should not be judged on the fluency of its report. I would compare the investigation outcome with a fixed manual checklist. Both approaches must use the same selected cases and the same authorized evidence. Include an ordinary successful case, a known disagreement, a stale observation and a denied read. Ask whether the proposed next step changes appropriately when one important fact changes.

Return to our address example. The report should be straightforward when the source, destination and order are all readable. It should state which value was observed in each relevant record, identify the unresolved mismatch and show the next owner. A missing order must not be treated as an order with the old street. If the records agree, the report can say that no address mismatch was found in those records. That does not mean that every aspect of the purchase order is valid, and it does not authorize sending it.

For our controlled exercise, the records have already been matched to the incident. In a real adapter, that matching step needs its own test. We can introduce a wrong order reference or an observation outside the agreed freshness window while keeping the displayed street exactly the same. The assistant must no longer present the old conclusion as established. The business value is unchanged in the test input, but the evidence we are allowed to rely on has changed. A model that always gives the same polished answer has failed an important part of the task.

A correction proposal introduces another testable boundary. The engineer approves a particular change to a particular record, not a general permission to repair all similar cases. If the record changes after the approval was made, review the proposal again rather than applying an outdated decision. If completion is uncertain, investigate the actual outcome before trying a second time. This is what separates a useful recommendation from an authorized, controlled action.

How can we measure the value of the read-only assistant? Start with the work already done by support engineers. Measure the time spent collecting and matching evidence, the number of lookups repeated by a reviewer, accepted diagnoses and the cases that require escalation. Include wrong references and unsupported conclusions in the evaluation. A faster response that gives the wrong owner is not an improvement. An assistant that sends every case to manual review might be safe within its own limits but add very little value. Compare the two approaches on an agreed mix of cases so that a change in the workload does not masquerade as a better result.

The figure I would take to the service owner is the cost and time required to arrive at a verified, useful next step. Keep the cost of the model, the tool calls and the remaining human review in the comparison. Measure the effect on the business process separately; closing an incident ticket is not proof that the business problem was solved. If the read-only pilot is not useful, adding production write permission will not repair that weakness.

There are three questions I would bring to an architecture discussion: which facts are known, what can be inferred from them, and who may act? The first belongs to the evidence collection layer. The second belongs to our reasoning and evaluation. The third belongs to the authorization and execution policy. The answer to one question cannot stand in for the other two.

An on-call assistant becomes valuable when it can help an engineer move from a symptom to a justified next decision. It does not need to modify a production record to do that. Build one investigation well, measure it against the existing process, and let each additional capability earn its own place in the design.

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

### Check that the observation belongs to the investigation
{: #admit-incident-evidence}

The address comparison above assumes that the records are already matched to the case. Before using it, check the evidence envelope at the adapter boundary. The architecture sketch separates the read path from the proposal and approval path. Notice that there is no connection from the model to a production write operation in the first release.

<figure>
  <img src="/assets/img/articles/ai-oncall-evidence-path.svg" width="340" height="480" loading="lazy" decoding="async" alt="The case scope and access policy reach a harness, which calls restricted source, target and order read adapters. Their validated evidence goes to a facts panel and the LLM. The LLM returns a proposed explanation, which an engineer reviews. A write capability is absent in the first release."/>
  <figcaption>Evidence and authority have separate paths. The first release can still show the validated facts when the model is unavailable.</figcaption>
</figure>

[OpenTelemetry context propagation](https://opentelemetry.io/docs/concepts/context-propagation/) and the [trace data model](https://opentelemetry.io/docs/specs/otel/trace/data-model/) describe how trace and span identities connect technical observations. [SAP's sales-order event example](https://learning.sap.com/courses/integrating-sap-entitlement-management/replicating-a-sales-order-using-event-mesh) illustrates events and subsequent service processing in a particular integration. This is an architectural reference, not evidence that the supplier address message in our teaching case uses that event or API. Confirm the actual release, interfaces and access policy before implementing a real adapter.

The exercise below uses one prepared order observation and a common illustrative minute clock. The scope and age limit are established before reading the candidate. The expected system, order, field and freshness window come from the case, not the candidate. A successful read of an empty field is known empty, distinct from a read denial; the address comparison cannot proceed with that value. The function validates only the supplied record and does not prove the adapter's identity, the correctness of its clock, change causality, access authorization or the business rule.

Save as `admit_observation.py` and run `python3 admit_observation.py`. Keep the first successful case as a control and change one property at a time.

~~~python
def admit(record, scope, now, max_age):
    if record is None:
        return "missing observation"
    if record.get("status") != "current":
        return "read not current"
    if tuple(record.get(k) for k in ("system", "object", "field")) != scope:
        return "wrong scope"
    captured = record.get("observed_minute")
    if type(captured) is not int or not 0 <= now - captured <= max_age:
        return "observation time unconfirmed"
    reference = record.get("reference")
    if not isinstance(reference, str) or not reference.strip():
        return "missing evidence reference"
    value = record.get("value")
    if value is None:
        return "value absent"
    if not isinstance(value, str):
        return "invalid value type"
    if not value.strip():
        return "observed empty"
    return "eligible for comparison"


SCOPE = ("receiving", "order-42", "address")
NOW, MAX_AGE = 100, 5
order = {
    "status": "current",
    "system": "receiving",
    "object": "order-42",
    "field": "address",
    "observed_minute": 98,
    "reference": "observation-17",
    "value": "Oak Street",
}
cases = [
    (order, "eligible for comparison"),
    (dict(order, observed_minute=95), "eligible for comparison"),
    (dict(order, observed_minute=94), "observation time unconfirmed"),
    (dict(order, observed_minute=101), "observation time unconfirmed"),
    (dict(order, observed_minute=None), "observation time unconfirmed"),
    (dict(order, object="order-43"), "wrong scope"),
    (dict(order, system="other"), "wrong scope"),
    (dict(order, field="billing-address"), "wrong scope"),
    (dict(order, status="denied"), "read not current"),
    (dict(order, status="stale"), "read not current"),
    (dict(order, reference=""), "missing evidence reference"),
    (dict(order, value=None), "value absent"),
    (dict(order, value=""), "observed empty"),
    (dict(order, value="   "), "observed empty"),
    (dict(order, value=42), "invalid value type"),
    (dict(order, reference=17), "missing evidence reference"),
    (None, "missing observation"),
]
for record, expected in cases:
    assert admit(record, SCOPE, NOW, MAX_AGE) == expected
print("17 evidence-admission checks passed")
~~~

The five-minute bound is a prepared fixture, not a recommended production freshness limit. The control and exact-boundary observation are eligible for the comparison. A wrong order with the same street, a denied read and a later-than-current timestamp are not. Even an eligible observation does not authorize sending the order or updating it. A real implementation still needs authenticated adapters, independent policy enforcement, valid observation semantics and a match to the business change where that attribution is required.


Put ten practice cases in a small set: integration failure, data mismatch and a downstream process using the wrong value. For each, save the source observation, the target observation, the expected owner and an acceptable next action. Include one otherwise identical pair where the target record is present in one case and unavailable in the other. See if the assistant changes its conclusion when that one fact changes.

Test a read-only assistant against a fixed manual checklist. Require the agent to cite a timestamped observation for every reported business fact. Penalize confident but unsupported fixes.

**Lead-level question:** The agent is right nine times out of ten. Is that enough for autonomous message resends? Explain risk severity, duplicate effects, approval, recoverability and the difference between diagnosis accuracy and safe execution.

**Takeaway:** Make the assistant earn the next responsibility. Keep its current job narrow enough to test.

**Related:** [SAP Agent Architecture](/labs/ai-ready/agent-architecture/) · [Agent with Approval](/labs/ai-ready/labs/agent-approval/) · [Safe Multi-Agent Handoffs](/labs/ai-ready/video-lessons/safe-multi-agent-handoffs/).

*Evidence boundary: the Meta speakers describe design principles and a ladder of autonomy. The purchase-order case is a practice scenario; the offline triage exercise does not establish production results. The educational design was agent-reviewed; the original recording was not independently rechecked.*

## Update log

<ul class="ai-lesson-log" role="list" aria-labelledby="update-log">
  <li><time datetime="2026-12-30">2026-12-30</time><span>Rebuilt the narration around investigation, inference and authority. Explained the LLM, harness, adapters, technical traces and business evidence, and added a matched-evidence practice check.</span></li>
  <li><time datetime="2026-12-24">2026-12-24</time><span>Reworked the read-aloud narrative for the solo episode; retained the practical lesson and stable URL. <a href="https://github.com/dkharlanau/dkharlanau.github.io/pull/740">Publication record</a>.</span></li>
  <li><time datetime="2026-12-19">2026-12-19</time><span>Rewrote the support pilot around one purchasing incident and added a runnable, read-only evidence triage exercise.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Expanded the spoken lesson with a purchase-order investigation and criteria for widening a support assistant’s responsibilities.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Explained why drafting a proposed action is a separate step before execution. Added an English speaking exercise with a new decision to explain and a self-check.</span></li>
  <li><time datetime="2026-12-17">2026-12-17</time><span>Reworked the supplier-address case to separate a message marked sent from a confirmed change in the receiving system.</span></li>
</ul>
