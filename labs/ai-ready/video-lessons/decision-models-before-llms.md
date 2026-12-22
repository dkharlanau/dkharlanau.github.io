---
layout: course-lesson
title: "Not Every Agent Decision Needs a Language Model"
description: "A practical route from rules to classifiers to LLMs, inspired by recursive decision models, with an SAP exception-routing exercise."
permalink: /labs/ai-ready/video-lessons/decision-models-before-llms/
study_course: videos
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_reviewed: 2026-12-22
evidence_review_mode: selective_or_heuristic
review_method: "Agent page-level editorial review: Review deterministic routing, calibrated classifiers, abstention and authorization separation; RDM remains speaker research. Original recordings were not independently rechecked; no live SAP or vendor experiment claimed. Added spoken-flow review, a primary Azure Architecture Center source check, and offline fallback route assertions."
search_intent: "when to use rules classifiers or LLMs in enterprise agents"
last_modified_at: 2026-12-22
hide_global_cta: true
tags: [ai, decision-models, classifiers, routing, cost, latency, sap, video-learning]
career_impact: mapped
career_skills: [ai-business-value, ai-evaluation, ai-agents-mcp]
# ai-discovery-managed:start
structured_data:
  type: TechArticle
primary_topic: "ai-architecture"
ai_sidecar: "/ai/pages/labs--ai-ready--video-lessons--decision-models-before-llms.json"
semantic_links:
  - type: "same_domain"
    title: "Your Self-Hosted LLM Must Learn to Say No"
    url: "/labs/ai-ready/video-lessons/llm-admission-control/"
  - type: "parent_context"
    title: "AI Engineering: Design, Test and Operate AI Agents"
    url: "/labs/ai-ready/video-lessons/"
  - type: "same_domain"
    title: "Follow One Request Before You Change the Model"
    url: "/labs/ai-ready/engineering/observability/"
  - type: "same_domain"
    title: "A Cheap Model Can Still Run an Expensive Agent"
    url: "/labs/ai-ready/video-lessons/agent-caching-task-economics/"
  - type: "same_domain"
    title: "Documentation for Humans and Agents: Small, Clear, Verifiable"
    url: "/labs/ai-ready/video-lessons/agent-first-documentation/"
  - type: "same_domain"
    title: "Your AI Agent Used a Token. Who Actually Did the Work?"
    url: "/labs/ai-ready/video-lessons/agent-identity-delegation/"
# ai-discovery-managed:end
---
# Not Every Agent Decision Needs a Language Model

**Principle: use a model only for the part of a decision you cannot reliably specify in code.** When a trusted system already gives you the answer, look it up. When the wording is unclear but the next step is to pick a team, suggest a category. Save a large language model, or LLM, for the part that needs to compare evidence or explain what to check next. These are three different jobs, even if they all happen on the same support ticket.

## What is missing from this shipment?

A warehouse operator opens a support ticket: “Order 418 is at the packing desk, but the dispatch screen will not let me complete it.” Start by asking what you want the system to do in the next minute. Is it choosing who should look at the ticket? Is it finding the cause? Or is it changing the order? If you do not separate those questions, a suggestion about the right team can end up looking like a decision to change stock.

Let's read the order's current record. The integration service says the dispatch update was rejected because the shipment reference is missing. The application confirms that the record belongs to order 418, that it is current, and that the reference field is empty. The support team already has a checklist for this case. A rule in the support service can send the ticket straight to that checklist. No model needs to translate “empty” into a second opinion. A model could make the wording friendlier later, but it adds nothing to the route.

Now rewind the same ticket. Suppose the authoritative record isn't available yet, and all we have is the operator's note and a confirmed order number. We still have a useful decision to make: which team should take a first look? A classifier reads text and suggests a label from a short list, such as shipping support, integration support or order entry. It cannot look up stock unless the application explicitly gives it that job, and it cannot infer a confirmed cause from a label. “Shipping support” means “start here,” not “shipping is at fault.”

I would make it easy for the support specialist to return the ticket or pick another queue. If the note just says “it's broken again” and has no identifiable order, ask for the order number before routing it. That choice has a name: abstention. The system says it does not have enough to suggest a route. A one-question handoff is usually more useful than a confident guess.

## When a model starts to earn its place

Advance the clock. The operator refreshes the same ticket. The integration service now says it delivered the update, but the warehouse still shows the old state. A rule can spot that the records disagree. It cannot always tell you why. “Delivered” might mean the next service accepted the message, rather than that the warehouse applied it. Before saying either system failed, I'd check which service owns the warehouse state and whether the two records describe the same update.

Here's where I would consider an LLM. An agent is the application component that uses the model to propose the next step and invokes approved tools to carry it out. The support service sends it the confirmed order number, the two permitted records, and the question it needs to answer. The model can propose checking the receiving service's processing result and explain why that would help. The application checks that the proposed lookup is allowed, and an approved read-only tool asks the receiving service for the result. That tool returns a record, an empty result or a failure. If it times out, the agent should hand back what it knows so far. A timeout is not an empty record, and neither is permission to edit the order.

Now try a slightly awkward question. Suppose the classifier gives a very high score to “integration,” but a fresh record shows that the source never created the dispatch update. What should take priority? The record can support a specific check, while the score tells us only how strongly the text resembled one of the labels. I would keep the record and its reason in the result, not let the text label quietly overwrite it. When two records that should agree do not agree, however, choosing the one with the nicer explanation does not resolve the conflict.

## Build a baseline, not a showcase

I'd start with rules and a clear handoff, then replay the same tickets with one more option. If I add the classifier, I would check whether the right team starts sooner and how often the first team sends a ticket back. I'd keep the difficult and urgent cases in the comparison, including a case the system should leave with a person. If I add model-assisted investigation, the question is different: did it propose a permitted, useful next check and point to the evidence for it? Getting the team right does not prove it got the cause right.

The design is good enough when it moves a ticket one reliable step forward. Sometimes that is a checklist. Sometimes it is a likely owner or a useful question instead of a guess. The memory cue I'd use is **check the fact, sort the request, investigate the gap.** In all three cases, approval for a change belongs to the business workflow.

---

**After listening**

<h2 id="speak-it-through">Speak it through</h2>

Close the article and take about a minute to answer aloud in English. In the same inbox you find a known failed status, an unclear message and a request to change an order. Explain what you would give to a rule, a classifier and a language model.

<details>
<summary>What to listen for in your answer</summary>
<p>Route the known status with code. Use a classifier to suggest a category for an unclear message and a model to help investigate open cases. Keep permission for a write outside both; hand off if the evidence won't support a decision.</p>
</details>

**Source:** Raymond Weitekamp (OpenProse), *“Your Agent Doesn't Need an LLM for Every Decision”*, AI Engineer, 10 November 2026 (52 min). [Searchable transcript](https://ainotes.us/summary/your-agent-doesn-t-need-an-llm-for-every-decision-raymond-weitekamp-openprose) · [AI Engineer channel](https://www.youtube.com/@aiDotEngineer).

## The core distinction

The speaker introduces **recursive decision models (RDMs)**, drawing from fast selection/classification models and recursive-agent ideas. The proposed architecture can ask a small decision model to select an option, call another bounded decision, or delegate an open-ended subtask to an LLM. Context stays outside each small decision call and is supplied selectively.

The presenter uses game and interactive-control demonstrations to illustrate the concept. These are research demonstrations, not evidence of production ERP reliability or a generally available “no-LLM enterprise agent” platform.

| Task | Preferred starting point | Reason |
| --- | --- | --- |
| Check whether a required field exists | Deterministic rule | Exact, cheap and explainable. |
| Compare two source/target values | Deterministic code | Equality should not depend on a model. |
| Route an ambiguous short incident description | Tested classifier | Bounded options, potentially low latency. |
| Explore several plausible root causes | Bounded LLM with source reads | Next evidence step is uncertain. |
| Generate a business-readable incident summary | LLM after validation | Free-form explanation is useful. |
| Execute an SAP update | Authorized deterministic workflow | A model decision is not execution permission. |

A rule is not the same thing as a decision model. Start with ordinary code when the condition is fully specified. Use a classifier only when the input ambiguity makes static rules inadequate.

## Example: a three-stage incident router

~~~text
Incoming incident
  -> Support service checks reference and separates any write request
  -> Decision with the available evidence
       confirmed rejection?          -> checklist selected by rule
       conflicting current records?  -> approved read-only investigation
       text only with a reference?   -> optional category suggestion
       missing reference?            -> ask for the order
       no useful route?              -> human triage
  -> Show the next step, reason and any source reference
Requested changes go to the approval workflow separately.
~~~

If the team manages many stable rules outside the code, a decision table maintained with the process owner can help. The [Object Management Group's DMN overview](https://www.omg.org/dmn/index.htm) explains a standard for representing business decisions. Start with a Python function for the handful of routes here. Do not hardcode an arbitrary confidence threshold and call it “safe”. Calibrate routing on representative test cases, include out-of-distribution examples, monitor false routing, and keep an **abstain** state. A very confident model can still be wrong.

## One small contract

~~~json
{
  "incident_id": "SYN-057",
  "rule_result": "unresolved",
  "classifier": {
    "label": "integration",
    "score": 0.71,
    "calibrated": false
  },
  "routing_decision": "human_or_llm_review",
  "allowed_actions": ["read_message_status", "read_business_object"],
  "write_allowed": false
}
~~~

This is a synthetic output for an architecture exercise, not the API of the research system or SAP. The score is deliberately **not** treated as a production probability until calibration has been established.

## Why recursive decisions can go wrong

The approach may lower per-step latency, but recursion creates its own costs: depth limits, context slicing, error accumulation, hidden sub-decisions and operational complexity. A small classifier that misroutes a serious incident can create more work than one good LLM call.

For SAP, the expensive failure is not merely a wrong sentence. It is a wrong business action based on incorrectly classified evidence. A router should **never** bypass the authorization and business control layer.

## Try it: route six incidents without a model

Use four routes: **rule**, **classification**, **investigate**, or **ask first**. A rule uses a trusted field. Classification suggests a category for a person; it doesn't decide a fix. Investigation is read-only. Cover the key and choose a route for each incident.

1. The order ID is present and the connector returns a verified processing failure.
2. The incident says “The postcode is blank in the customer record.” There is no matching code in the ticket, but a likely team would help.
3. The ticket says “This order went to the wrong warehouse.” Two authorized systems are available, and the records disagree.
4. The message says “It's broken again,” without an order number or process name.
5. The reservation record is current and shows zero units reserved for the confirmed order.
6. The same sentence as case 2 appears, but now the sender asks the assistant to update the customer record.

**Answer key.** Use a rule for 1 and 5: the trusted fields already support the next step. Suggest a master-data category for 2, for review only. Investigate 3 by finding which record owns the warehouse decision and checking the versions. Ask for a reference in 4. In 6 you may still suggest a category, but you cannot authorize the requested change from the wording. Hand it to the approval workflow. The route and the right to act are two different decisions.

A sheet or even paper is enough for this pass. If a classifier later reduces triage effort on an unseen set, use it for that narrow job. Compare an LLM only where the next read depends on what earlier checks reveal. Keep the same permission checks either way.

## Replay the decision in Python

Save the following as `route_ticket.py` and run `python3 route_ticket.py`. Python's [unit-testing documentation](https://docs.python.org/3/library/unittest.html) is a next step if your team moves these cases into its test suite. The fixture named `evidence` represents an application check, not a field copied from a ticket. Before setting it in a real implementation, verify order identity, freshness and the relevant source. The classifier label is a prepared input. This exercise runs no classifier or LLM.

Predict what happens when the same label is offered for a confirmed rejection, a text-only ticket and two conflicting records. Then run the eight independent expectations below. Both versions read the same inputs. Only the second version can use the optional label.

~~~python
LABELS = {"shipping", "integration", "order_entry"}


def route(reference, evidence, label=None, *,
          allow_suggestion=False, change_requested=False):
    if not reference:
        return "ask_for_order"
    if change_requested:
        return "approval_handoff"
    if evidence == "confirmed_missing_reference":
        return "reference_checklist"
    if evidence == "conflicting_current_records":
        return "propose_read_only_check"
    if evidence == "text_only" and allow_suggestion and label in LABELS:
        return "suggest_" + label
    return "human_triage"


assert route("418", "confirmed_missing_reference", "integration",
             allow_suggestion=True) == "reference_checklist"
assert route("418", "text_only", "shipping") == "human_triage"
assert route("418", "text_only", "shipping",
             allow_suggestion=True) == "suggest_shipping"
assert route("418", "conflicting_current_records", "shipping",
             allow_suggestion=True) == "propose_read_only_check"
assert route("", "text_only", "integration",
             allow_suggestion=True) == "ask_for_order"
assert route("418", "text_only", "unrecognized",
             allow_suggestion=True) == "human_triage"
assert route("418", "lookup_timed_out", "shipping",
             allow_suggestion=True) == "human_triage"
assert route("418", "confirmed_missing_reference", "shipping",
             change_requested=True) == "approval_handoff"
print("8 routing checks passed")
~~~

**What to check in the output:** enabling suggestions changes the text-only ticket, not the confirmed checklist or the evidence conflict. The timeout and an unrecognized label still reach a person. The handoff never carries out a change. In a real design you can retain a routing suggestion for a reviewer alongside a write request, but the two outputs must stay separate.

Make one mistake on purpose: move the optional label check above the evidence checks and let it run for all evidence values. Which assertion catches the problem first? The first case fails: a confirmed missing reference is sent to a suggested queue instead of the agreed checklist. Put the check back before continuing. This proves only the behavior of this small router on the published inputs. It does not measure classification quality, latency or production value.


## Take it further: compare three routing designs

Create 30 practice incidents: ten master-data defects, ten configuration or process-rule defects, and ten integration failures. Write some descriptions that sound alike even though they belong to different categories. Reserve new examples for a final check after you have made your routing choices.

Evaluate three implementations on the **same cases**:

1. Hand-written rules with an `unknown` fallback.
2. Rules plus a constrained classifier.
3. Rules plus a bounded LLM investigation.

Compare the first two designs on the correct first owner, transfers, abstentions and time to the right team. For the third, score the usefulness, permission and evidence of the proposed read separately. Keep results for urgent and rare cases visible. Track time, tool calls, cost and reviewer work for each design. A change to an order is not a routing metric; test separately that routing cannot write.

**Architect question:** A classifier is cheaper and faster but misroutes 2 of 30 cases. One case would trigger a production master-data change. Can it still be the default router? Separate routing suggestions from execution authority in your answer.

## What this changes in a real architecture

A language model can help summarize permitted evidence and draft an explanation. Check its claims against the original records. It should not become a replacement for equality checks, mappings, validation tables, policy rules or authorization decisions.

**Takeaway:** Code the decision you can specify. Use a model for the part you can’t, and keep the right to act outside the model.

**Related:** [System Boundaries](/labs/ai-ready/system-boundaries/) · [Agent Architecture](/labs/ai-ready/agent-architecture/) · [Evals and Reliability](/labs/ai-ready/evals-reliability/).

*Evidence boundary: RDM is the speaker's research and architectural proposal. The SAP routing design is illustrative, not a reported production result. The offline Python exercise verifies routing rules on eight written cases; it does not evaluate a model. The educational design was agent-reviewed; the recording was not independently rechecked.*

## When the image reader is down, answer a smaller question

**A fallback can do less work, but it cannot quietly lower the standard for the answer.** If it cannot see the evidence a decision needs, keep the part it can verify and leave the decision open.

A dispatch coordinator uploads a photo of a damaged carton and asks whether a carrier claim can be closed. The system already knows the shipment reference and carrier. The closure check also needs a reading of the damage code visible in the photo. The usual image reader is unavailable. A text-only model can summarize the shipment record, but that record doesn't contain the damage code. Giving the model more text won't let it see the photo.

The application has three useful routes. It can use another image reader if that reader is approved for this data and tested for this task. It can show the shipment facts and ask someone to check the photo. Or, if the shipment itself cannot be confirmed, it can hold the whole result. Those are different outcomes. A partial reply should say exactly what was checked and what remains open. It should not look like a successful claim closure to the next system.

The key is to separate the choice of reader from the business decision. The agent can request a photo check. The application chooses among eligible readers and checks the evidence returned. If all eligible readers are down, the photo doesn't get sent to a different endpoint just because it answers quickly. If a reader is available, that only tells you where to try the check. It does not tell you that the code was read correctly.

### After listening: choose a route without inventing a result

Run the exercise with Python 3. The flags say whether the shipment facts are already verified and whether the coordinator's task needs the photo. The reader list represents the configured routes for that task. Approval refers to permission to send this class of data, and validation refers to prior testing of the reader on this particular task. Neither is a per-request verification of its output.

~~~python
from dataclasses import dataclass


@dataclass(frozen=True)
class Reader:
    name: str
    can_read_images: bool
    approved: bool
    tested_for_task: bool
    available: bool


def choose(verified_shipment, needs_photo, readers):
    if not verified_shipment:
        return "hold", None
    if not needs_photo:
        return "shipment facts", None
    for reader in readers:
        if (reader.can_read_images and reader.approved
                and reader.tested_for_task and reader.available):
            return "check photo", reader.name
    return "shipment facts; photo review needed", None


primary = Reader("primary", True, True, True, True)
down = Reader("primary", True, True, True, False)
backup = Reader("backup", True, True, True, True)
text_only = Reader("text", False, True, True, True)
unapproved = Reader("external", True, False, True, True)
untested = Reader("new", True, True, False, True)
partial = ("shipment facts; photo review needed", None)

assert choose(True, True, [primary, backup]) == ("check photo", "primary")
assert choose(True, True, [down, backup]) == ("check photo", "backup")
assert choose(True, True, [down, text_only]) == partial
assert choose(True, True, [down, unapproved]) == partial
assert choose(True, True, [down, untested]) == partial
assert choose(True, False, [primary]) == ("shipment facts", None)
assert choose(False, True, [primary]) == ("hold", None)
print("Seven checks passed: the fallback preserves the evidence requirement.")
~~~

Try making the loop choose the first available reader. The text-only case should fail. Then keep the image check but remove approval: the external reader case should fail. In a real service, put this decision in the application router, not in the fallback prompt. A circuit breaker can tell the router to stop calling an unhealthy dependency; [Microsoft's circuit breaker guide](https://learn.microsoft.com/en-us/azure/architecture/patterns/circuit-breaker) explains when an alternative response can help during recovery. It cannot decide whether the remaining route meets your evidence requirement.

The exercise checks a routing policy with fixed flags. It doesn't process a photo, score a model, test access control, or close a claim. When you explain the design aloud, name the one sentence the fallback can still say and the one decision that has to wait.

## Update log

<ul class="ai-lesson-log" role="list" aria-labelledby="update-log">
  <li><time datetime="2026-12-22">2026-12-22</time><span>Added a photo-reader fallback exercise that keeps verified facts separate from decisions that need an image.</span></li>
  <li><time datetime="2026-12-19">2026-12-19</time><span>Rebuilt the spoken lesson around one dispatch ticket, with an offline routing replay and separate checks for routing and investigation.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Expanded the spoken lesson with three support messages and a comparison that looks at accepted routes, handoffs and rare urgent cases.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Added an English speaking exercise with a new decision to explain and a self-check.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Added six incidents and an answer key. Practise choosing a rule, a classifier, a language model, or a handoff without running a model.</span></li>
</ul>
