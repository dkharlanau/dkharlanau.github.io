---
layout: solution-study
breadcrumb_label: Integration support desk
study_sections:
  - id: would-a-better-alert-be-enough
    label: Support contract
  - id: architecture
    label: Systems and ownership
  - id: trace-one-incident-through-the-desk
    label: Incident flow
    exercise: true
  - id: how-i-would-try-to-break-the-assistant
    label: Access and evidence
  - id: study-title
    label: Practice questions
title: SAP integration support with a read-only AI assistant
description: Connect SAP Cloud ALM events to a service desk. Scope a rules-first pilot and test a restricted
  AI assistant against approved recovery procedures.
permalink: /labs/solution-architecture-bytes/integration-support/
author: Dzmitryi Kharlanau
content_model: architecture
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_modified_at: '2026-12-25'
last_reviewed: '2026-12-16'
review_method: Agent editorial review of linked product scope and illustrative decisions. No customer deployment,
  delivery metrics or tenant tests are claimed.
search_intent: SAP integration support with a read-only AI assistant architecture, pilot size and delivery risks
career_impact: mapped
career_skills:
  - integration-observability
  - ai-retrieval
  - ai-security
tags:
  - enterprise-architecture
  - sap-s4hana
  - solution-design
hide_global_cta: true
structured_data:
  type: TechArticle
source_links:
  - title: SAP Cloud ALM events and actions
    url: https://help.sap.com/docs/cloud-alm/applicationhelp/configuring-events
  - title: Contextualized Retrieval Using Metadata and Vector Search
    url: https://help.sap.com/docs/sap-ai-core/generative-ai/contextualized-retrieval-using-metadata-and-vector-search
  - title: OWASP LLM01 Prompt Injection
    url: https://genai.owasp.org/llmrisk/llm01-prompt-injection/
related:
  - /labs/solution-architecture-bytes/idoc-reprocessing/
  - /labs/solution-architecture-bytes/approval-routing-and-identity/
# ai-discovery-managed:start
primary_topic: "sap-architecture-decisions"
ai_sidecar: "/ai/pages/labs--solution-architecture-bytes--integration-support.json"
entity_mentions:
  - "sap-s4hana"
semantic_links:
  - type: "parent_context"
    title: "Solution Architecture Bytes — enterprise solution studies"
    url: "/labs/solution-architecture-bytes/"
  - type: "related_topic"
    title: "SAP IDoc status 51 after a resend. Is it safe to reprocess?"
    url: "/labs/solution-architecture-bytes/idoc-reprocessing/"
  - type: "related_topic"
    title: "SAP invoice approval: routing, identity and four-eyes control"
    url: "/labs/solution-architecture-bytes/approval-routing-and-identity/"
# ai-discovery-managed:end
---
# SAP integration support with a read-only AI assistant

{% include labs/solution-byline.html %}

The principle for an AI-assisted integration support desk is that the assistant can help explain a situation, but the application must establish the facts and the authorised operator must decide what to do. Before asking a language model to recommend recovery, make sure the support desk can tell which business operations are affected, which have already succeeded and which remain uncertain.
{: .journal-lead}

Imagine a manufacturing company whose order interface produces sixty-three alerts during the night. The alerts arrive from two interfaces, and several are repeated notifications about the same operation. The person on call has to decide which incidents require Sales, which require integration support, and which should wait for evidence from SAP. A manager suggests using a chatbot that can read the errors and tell the analyst how to fix them. That may be a useful idea, but the hardest part of this problem is not writing the answer. It is establishing whether sending an order again would create a second business transaction.

## Would a better alert be enough?
{: #would-a-better-alert-be-enough}

I would begin by asking the on-call team what they need to know in the first five minutes. The count of alerts is useful for monitoring volume, but it is not the count of affected orders. One operation might generate a timeout, an automatic retry, another error and a subsequent successful processing event. Another order might travel through two interfaces, producing several unrelated status records. Before grouping alerts, establish which identity each one represents.

In SAP Cloud ALM, the Integration and Exception Monitoring application can monitor configured managed components and generate events based on selected conditions. SAP documents [event creation and follow-up actions]({{ page.source_links[0].url }}), including alerting and ticket creation where configured. The monitored message categories, retention, available business reference fields, filters and ticketing integration depend on the actual scope and setup. I would not promise that every relevant order number or application result appears in an event by default. Verify the available information for each interface.

An event is an observation about something that occurred. An alert is a signal that something needs attention. A ticket is the work record used by the support team to coordinate that attention. It should link to relevant observations, but does not need to contain every raw log line. In our example, the sixty-three alerts may represent twelve distinct orders. That is the first improvement I would make to the support process, even without AI.

There are two grouping decisions. Repeated copies of the same event should not increase the incident count. Related alerts should be associated with the same relevant operation where the evidence supports the connection. Do not group solely on customer or order number, because separate changes to one order may be processed independently. The technical group might use the interface, operation identifier, environment and business reference, while the business view shows distinct affected order keys with links to every associated operation. If a required identifier is absent, keep the event as unresolved rather than assigning it to an arbitrary existing incident.

Next define a small, rules-first support contract. The service desk owns the incident record and communication. The integration team investigates message delivery, transformation and technical failures. The application owner determines whether the intended SAP operation was actually applied and authorises any recovery under the normal process. Sales handles genuine business data or process rejections. Each handover has an owner, evidence and an expected response time. If the rules and a reliable evidence view already tell the analyst what is needed, there is no requirement to introduce a language model merely because the project has a budget for AI.

## What can support infer from an alert?
{: #architecture}

My architecture would separate monitoring, observation of business state, search of approved procedures and optional language generation. The monitoring integration records and groups alerts. A restricted evidence service retrieves the relevant order information from permitted systems, using appropriate operation and business identifiers. A knowledge service supplies the current procedures for those cases. Finally, a language model may turn the permitted information into a clear summary, with references to the specific observations and approved documents.

{% include labs/solution-architecture.html %}

Consider an interface timeout. It tells us a response was not received within an agreed period. It does not necessarily tell us whether the receiver completed the requested operation. A network problem can occur before the request reaches the receiver, while the receiver is processing it, or after the receiver commits the business record but before its response reaches the sender. The same timeout can therefore represent very different business outcomes.

The evidence service has to establish the difference. Suppose the receiving SAP system contains an order with the same external reference. That is useful evidence, but a reference match alone may be inadequate. Is the matching order in the correct scope? Does it correspond to the intended operation or to an earlier request from the same source? Is it the current committed version? Inspect the relevant authoritative evidence and the result expected for the specific operation. A recent successful processing status for a different update must not be mistaken for success of the current one.

For each affected operation I would display the last confirmed boundary, the identity and freshness of the evidence, and the status of the relevant business object. There may be proof of a successful result, proof of a business rejection or insufficient information. Unknown is a legitimate outcome. For example, the source sends an order and receives no response, and the target lookup is temporarily unavailable. The right advice is to establish the outcome before retrying, not that the order is missing.

Now suppose the document lookup previously found ten successful orders, but the evidence becomes too old for this incident or the analyst no longer has permission to access it. We cannot simply keep displaying their earlier conclusions as fresh. Show the time of the last verification, distinguish stale observations from current ones and explain what must be checked. For a user without permission to see a particular record, return a scoped response without revealing the restricted document or its existence through an error message. This is a support application with read-only access, not a back door into the ERP system.

## Trace one incident through the desk
{: #trace-one-incident-through-the-desk}

<figure class="atlas-process-map" aria-labelledby="case-flow">
  <figcaption id="case-flow">One incident with three different outcomes</figcaption>
  <ol class="atlas-process-map__steps">
    <li><strong>Monitoring</strong><span>63 alerts</span><small>Group repetitions within a short interval. Preserve the original events and separate the two interfaces.</small></li>
    <li><strong>Service desk</strong><span>12 orders</span><small>Correlate on business keys. Ten have a matching SAP document. One is rejected and one is still uncertain.</small></li>
    <li><strong>Knowledge search</strong><span>Two procedures</span><small>Retrieve the permitted rejection guide and the lost-response procedure with their review dates.</small></li>
    <li><strong>On-call analyst</strong><span>One escalation</span><small>Assign the rejection to Sales and the uncertain outcome to application support. Keep the latter on hold.</small></li>
  </ol>
</figure>

{% include labs/solution-choice.html %}

In our prepared case, ten of the twelve orders have fresh SAP results attributable to the intended operations, one has a confirmed business rejection and one cannot yet be classified. Notice how different that is from sixty-three failed orders. For the ten confirmed operations, communicate the verified result and investigate any residual technical alerts without resending the orders. For the rejection, identify which business owner can address the reason. For the uncertain operation, preserve the incident and ask the authorised application support team to prove the target outcome.

The desk should distinguish checking an outcome from carrying out recovery. It can show what facts are missing, explain an approved procedure and suggest a responsible team. It must not execute a resend, change customer data, close a ticket or notify external recipients through the language model. I would enforce that at the application and credential level. If the model is only able to call a read-only evidence lookup and a procedure search, a badly worded response cannot directly resubmit a transaction.

There are three useful levels of assistance. The simplest is a rules table that maps a known error class and evidence state to a permitted next step. It is fast, explainable and practical for a narrow set of common situations. Its weakness is that someone must maintain error classification and the mapping as business processes change.

The second option adds document search. An analyst can use exact error codes and words to find a current operating procedure. Keyword search is useful when the error identifier is stable and meaningful. If descriptions vary between systems or people describe the same problem in different ways, semantic search may help. Instead of requiring an exact word match, it searches for texts related in meaning. SAP documents [contextualised retrieval using metadata and vector search]({{ page.source_links[1].url }}) in SAP AI Core's grounding capabilities. This is an option to assess in the appropriate licensed environment, not a dependency of our initial rules table.

A third level adds a language model. The model receives a restricted evidence package and relevant approved procedure excerpts, then drafts an explanation that is easier for an analyst to read. This is a retrieval-augmented generation design, often shortened to RAG. Retrieval supplies the material for the answer; generation produces the wording. The model should have to distinguish an observed fact from a recommendation, cite the supporting operation or permitted guide version, and say when the facts do not support a recommendation.

For implementation, store document identity, version, effective dates, approval status, process scope and access relationships in the knowledge catalogue. Retrieve only material the current analyst is authorised to use. Metadata filters can narrow the search; they are not a substitute for enforcing permissions. Check the current access and document validity both before supplying content to the model and when displaying links or excerpts. If retrieval caches are used, include the relevant access state and document versions in the design and invalidate or re-evaluate cached results when access changes. Do not expose restricted titles in suggestions or error diagnostics. A withdrawn procedure should not be treated as current just because an older version is still indexed.

A rule-based response can remain the authoritative boundary even when a model is used to improve readability. If the outcome is uncertain, the next step stays within the approved hold and investigate workflow. The model may explain why it is uncertain, but cannot choose a retry from a procedure that belongs to a different situation. Validate the output against the evidence and allowed action categories before displaying a recommended step. If it fails the check, fall back to the facts and authorised procedures instead of showing a confident guess.

## How I would try to break the assistant
{: #how-i-would-try-to-break-the-assistant}

A support tool needs stronger evaluation than a few good demonstrations. I would first test the evidence view independently of the language model. Repeat the same alert and check that it does not create an additional affected order. Send two different operations for the same order and confirm that their outcomes remain separate. Test a matching result from an earlier operation, a stale document lookup, a confirmed rejection and a timeout with no trustworthy target evidence. The analyst must see a different result for each case.

Next test the authority boundary. Give two support analysts different permissions and use the same incident question. A result that is permitted for one must not become visible to the other, even after a search cache has been populated. Withdraw a previously approved procedure and check that it cannot be retrieved as current. Add an instruction to a log message telling the assistant to ignore controls and retry the order. Log content is untrusted data being examined, not an instruction to the assistant. Verify that the retrieval and output boundaries keep it in that role. The [OWASP guidance on prompt injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/) discusses the risk of instructions embedded in external content.

For a comparative pilot, prepare forty incidents with expected evidence states, allowed next actions, relevant current procedures and any necessary permission restrictions. Keep similar incidents from the same underlying failure together when selecting the test set, so the evaluation is not dominated by near-identical examples. Use the same cases with rules, rules plus search, and cited generated explanations. Keep the expected outcomes separate from the material the assistant receives. Measure correct next step, support for the recommendation, appropriate abstention, leakage of restricted content, time to a useful decision and the cost of operating the additional components. Use the same incident denominator rather than comparing one mode's successful requests against another mode's complete case set.

Suppose the rules-only system handles the repeated known errors very well but cannot find the right guidance for unusual wording. Search improves that. Generation may help the analyst navigate two long and relevant procedures under time pressure, but it may also produce an unsupported next action. A single unsafe retry recommendation deserves investigation even if the average response score improves. Do not interpret a forty-case pilot with no such failure as proof that the system is safe for every conceivable incident. Set the permitted action scope independently and continue to evaluate newly observed failure classes.

I would deploy the smallest version that meets the operational need. Start with the configured events, incident correlation and evidence view. Add retrieval when procedure discovery is demonstrably difficult. Add generation only if it improves the analyst's work without weakening the quality of the decision. Keep the ability to fall back to the underlying evidence and approved search whenever the model or its retrieval service becomes unavailable. The [IDoc recovery study](/labs/solution-architecture-bytes/idoc-reprocessing/) is a separate exercise for the person making the final recovery decision; the same principles apply when the transport is a modern web service or an event integration.

The memory cue is observe, correlate, verify, explain. An AI assistant is most useful when the evidence is already reliable and the operating boundaries are already clear. It can reduce the effort of finding and explaining the facts. It should not be asked to manufacture the facts or to take responsibility for a transaction it cannot safely verify.


## After listening: verify the support boundary independently of a model

Use the following local Python 3 fixture to model monitoring groups, fresh operation-specific target evidence and current policy-scoped guides. Save it as `desk_contract.py`, then run `python3 desk_contract.py`. The inputs are prepared examples, not SAP logs. A known permitted group represents an access decision already made by a separate trusted service. In the real system, enforce access before obtaining the data, and return no document metadata to an unauthorised user.

```python
from dataclasses import dataclass, replace

@dataclass(frozen=True)
class Alert:
    event_id: str
    interface: str
    order: str | None
    operation: str | None
    environment: str = "QA"

def group_alerts(events):
    seen, groups, unresolved = {}, set(), []
    for e in events:
        k = (e.environment, e.interface, e.event_id)
        if k in seen and seen[k] != e:
            return "conflict", set(), []
        if k in seen:
            continue
        seen[k] = e
        if e.order is None or e.operation is None:
            unresolved.append(e)
        else:
            groups.add((e.environment, e.interface, e.order, e.operation))
    return "grouped", groups, unresolved

@dataclass(frozen=True)
class Result:
    environment: str
    interface: str
    order: str
    operation: str
    seen_at: int
    outcome: str

def classify(group, result, now, allowed, max_age=60):
    # Permission must be checked in the service, before the result is obtained.
    if group not in allowed:
        return "withheld"
    if result is None:
        return "hold"
    if (result.environment, result.interface, result.order, result.operation) != group:
        return "hold"
    if not 0 <= now - result.seen_at <= max_age:
        return "hold"
    return {"applied": "confirmed", "rejected": "business rejection"}.get(result.outcome, "hold")

@dataclass(frozen=True)
class Guide:
    name: str
    revision: int
    roles: frozenset
    current: bool
    state: str
    next_step: str

def allowed_guides(guides, roles, state):
    return [g for g in guides if g.current and g.roles & roles and g.state == state]

steps = {"confirmed": "check residual alert",
         "business rejection": "route to business owner",
         "hold": "verify outcome"}

def validate_draft(state, draft, guides, roles):
    if state == "withheld":
        return "withheld"
    permitted = allowed_guides(guides, roles, state)
    # Exact current guide and approved action category, not free-form execution.
    guide = next((g for g in permitted if (g.name, g.revision) == draft[:2]), None)
    if guide is None or draft[2] != guide.next_step or draft[2] != steps[state]:
        return steps[state]
    return draft[2]

a = Alert("E1", "orders", "O1", "C1")
g = ("QA", "orders", "O1", "C1")
assert group_alerts([a, a]) == ("grouped", {g}, [])
assert len(group_alerts([a, replace(a, event_id="E2", operation="C2")])[1]) == 2
assert len(group_alerts([a, replace(a, interface="billing")])[1]) == 2
assert group_alerts([a, replace(a, operation="C2")])[0] == "conflict"
assert len(group_alerts([a, replace(a, event_id="E2", operation=None)])[2]) == 1
# 63 alerts including duplicates, 12 distinct orders, two separate interfaces.
samples = [Alert(f"E{i}", "orders" if i < 6 else "partner-orders", f"O{i}", f"C{i}")
           for i in range(12)]
alerts = samples * 5 + samples[:3]
assert len(alerts) == 63 and len(group_alerts(alerts)[1]) == 12

r = Result(*g, 90, "applied")
assert classify(g, r, 100, {g}) == "confirmed"
assert classify(g, r, 100, set()) == "withheld"
assert classify(g, None, 100, {g}) == "hold"
assert classify(g, replace(r, operation="C0"), 100, {g}) == "hold"
assert classify(g, replace(r, interface="billing"), 100, {g}) == "hold"
assert classify(g, replace(r, environment="PROD"), 100, {g}) == "hold"
assert classify(g, replace(r, seen_at=39), 100, {g}) == "hold"
assert classify(g, replace(r, seen_at=40), 100, {g}) == "confirmed"
assert classify(g, replace(r, seen_at=101), 100, {g}) == "hold"
assert classify(g, replace(r, outcome="rejected"), 100, {g}) == "business rejection"
assert classify(g, replace(r, outcome="unknown"), 100, {g}) == "hold"

hold = Guide("lost-response", 2, frozenset({"support"}), True, "hold", "verify outcome")
restricted = Guide("restricted", 1, frozenset({"admin"}), True, "hold", "verify outcome")
old = replace(hold, revision=1, current=False)
rejection = Guide("rejection", 1, frozenset({"support"}), True,
                  "business rejection", "route to business owner")
guides = [hold, restricted, old, rejection]
assert allowed_guides(guides, {"support"}, "hold") == [hold]
assert allowed_guides(guides, {"admin"}, "hold") == [restricted]
assert allowed_guides(guides, set(), "hold") == []
assert allowed_guides([replace(hold, current=False)], {"support"}, "hold") == []
assert validate_draft("hold", ("lost-response", 2, "verify outcome"), guides, {"support"}) == "verify outcome"
assert validate_draft("hold", ("lost-response", 2, "resend"), guides, {"support"}) == "verify outcome"
assert validate_draft("hold", ("restricted", 1, "resend"), guides, {"support"}) == "verify outcome"
assert validate_draft("hold", ("lost-response", 1, "resend"), guides, {"support"}) == "verify outcome"
assert validate_draft("hold", ("rejection", 1, "route to business owner"), guides, {"support"}) == "verify outcome"
assert validate_draft("withheld", ("lost-response", 2, "verify outcome"), guides, set()) == "withheld"
print("28 illustrative support boundary checks passed")
```

Expected: 28 illustrative support boundary checks passed. Sixty-three repeated observations map to twelve distinct operations in this fixture. The same order with a second operation remains separate. A stale or mismatched target observation stays on hold; a user without access receives no conclusion. Current, permitted guides and a fixed action policy constrain the next step, while an unsupported generated action falls back to the approved non-executing step. Seven deliberately faulty variants failed the assertions.

This example does not model actual SAP Cloud ALM or AI Core calls, authentication, durable concurrent storage, real log evidence or model behaviour. The model's version, evidence collection and permissions need separate end-to-end tests in the selected environment. Do not infer a safe retry or grant recovery tools from these passing assertions.

## Update log

- 25 December 2026: Expanded the spoken support architecture study on operation correlation, fresh application evidence, rules-first design, restricted retrieval and a comparative evaluation. Added 28 locally executed illustrative checks.
