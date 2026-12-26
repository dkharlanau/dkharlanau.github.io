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
last_modified_at: 2026-12-24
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

If you ask me to design an AI assistant for a support team, I don't usually want to begin with the choice of model. I'd rather look at a few examples of the work. Some decisions will need interpretation. Others are straightforward enough that a small program can make them reliably.

Today I'd like to discuss three choices: a deterministic rule, a classifier and a language model. They can all be useful in the same system, but they solve different kinds of problems. By the end of the episode, you should be able to recognize when one of those choices is enough, and when we should move to a different one.

## What is missing from this shipment?

Let's take one request from a warehouse. An operator writes that order four eighteen is at the packing desk, but the dispatch screen won't let him complete the operation.

The support application receives that message and obtains the current data for the confirmed order. It finds that an integration service rejected a dispatch update because the shipment reference was missing. The rejection is current, it refers to the right order, and the reference field really is empty.

The team already has a checklist for handling that situation. What we need is a reliable way to present the checklist to the person who needs it.

I would implement this as a small decision function. Give the function the confirmed order, the observed rejection and the field value. If the required conditions are met, the result points to the relevant instructions. If the current record can't be read, return an unknown state. A failed lookup is not evidence of an empty field. If the rejection refers to another order, refuse to use it.

This choice is deterministic: given the same relevant inputs and rule, the function makes the same decision. We don't ask a language model to interpret the result every time somebody needs the checklist.

One reason I like this approach is that it makes changes to the business process easier to inspect. Suppose the warehouse no longer needs that reference under certain conditions. The process owner can explain the new rule, and the developer can change the function and its tests. We can compare the old and new results on a set of example orders. There is a clear place in the application to make this change.

Now let's start again with the same operator's note but remove the rejection record. We know which order he means, but we don't know why he cannot complete the dispatch. In that situation there is a different task we could help with. Which support team should look at the incident first?

This is where a classifier can be useful. A classifier is a model that predicts a category from a defined set. In our support system, the categories might correspond to teams: shipping, order entry and integration. It can learn, or be configured, to recognize wording associated with each of those categories.

The output is a proposed destination for the ticket. It isn't a diagnosis of which component caused the incident. Remember that distinction, because a classifier can produce a very confident label based on text even when that label tells us nothing about what actually happened in the system.

A useful design can provide a person with a suggestion rather than immediately routing the ticket. Or, if there is sufficient evidence from reviewed cases, it may route the clearer examples automatically and leave the difficult ones for human triage.

How would I choose when to trust its suggestion? Some classifiers provide a score. We can evaluate the score against a collection of notes that have been reviewed by people who understand the support process. A score of ninety percent does not automatically mean that nine out of ten such suggestions are correct. We need to check how well the scores match observed outcomes if we intend to interpret them as probabilities.

If we set a high threshold, we might leave too many tickets for the human team. Set it too low and we risk sending more tickets to the wrong owners. The acceptable balance depends on the cost of a wrong route and the work the reviewers can manage.

And sometimes the note itself is so vague that it doesn't support routing at all. If it simply says, "It's broken again," the first useful action might be to ask which order or screen the operator means. A classifier can abstain, which means declining to choose a label when there isn't enough evidence. The rest of the application must know how to handle that outcome.

## When a model starts to earn its place

Let's change the original support case a third time. This time, the operator has found an integration monitor that says the dispatch update was delivered, while the current warehouse screen shows an older state.

A rule can detect the disagreement. What should we check next?

One possibility is that the receiving service accepted the message but hasn't applied the update. Another is that the warehouse screen hasn't refreshed since the change was applied. There could be other explanations, depending on how the system is built.

At this point, the investigation may need to interpret a question and decide which additional evidence would make a difference. A large language model can help with that kind of work.

The agent application provides the confirmed order, the available observations and a description of the approved read tools. The model might propose looking up the receiving service's processing result for this specific update. The application checks whether that operation is allowed and invokes the tool.

If the service returns a result, the agent can use it to explain what that evidence supports. If the lookup times out, we tell the engineer which observation is missing. If the service finds no matching record, we report that finding, taking the lookup's scope and meaning into account. Neither outcome authorizes the model to make a repair.

Consider a different result. The classifier suggested integration support with high confidence, but a fresh source record shows that the dispatch update was never created in the first place. Which information should guide our investigation?

I'd give priority to the relevant, verified observation. The score describes the classifier's interpretation of a note. The source record describes what the application actually observed. We should be investigating the creation of the event at the source instead of asking the receiver to look for a message that didn't exist. If there is conflicting evidence, we need to understand the disagreement rather than choose the most convincing explanation.

There is a useful development pattern here. During the early versions of an agent, we may give the model room to explore a few appropriate ways of investigating a problem. Later, once we understand the recurring cases, we may find that the same next lookup is needed every time. At that point I would turn it into a workflow. We can learn from agent-assisted investigation and reduce unnecessary model decisions over time.

## Build a baseline, not a showcase

How would you compare the three approaches fairly? I would collect a small set of support cases that includes clear, ambiguous and genuinely incomplete requests. Use the same cases whenever possible, but measure each system against the task it is actually meant to perform.

For the decision function, check whether it provides the correct checklist when the authoritative facts support it and whether it stops when those facts are missing.

For the classifier, look at whether the right team receives the ticket and how often it must be moved again. Check that uncertain cases have an appropriate route.

For the agent investigation, ask whether the proposed lookup was relevant to the question and whether the result helped the engineer make the next decision. Inspect the actual tool calls and evidence, rather than trusting the explanation alone.

We have to keep those measures separate. A well-routed incident is not a completed investigation. A well-supported diagnosis is not a completed repair. If the business wants to add an automated repair later, that is another capability to evaluate and authorize.

The exercise on my website lets you examine these design choices with small support cases. It doesn't establish the quality of a real classifier or model for your own tickets. That's something you would test using representative evidence from the intended environment, with appropriate privacy and access controls.

Here's a short way to remember the choices when you are designing your next assistant. If you have the fact and know the rule, calculate the answer. If you need a likely category, classify. If you need to understand the question and investigate what matters next, consider a language model with bounded tools. In every case, distinguish the model's suggestion from the evidence.

Next time we'll look at a related source of evidence that receives less attention than models themselves: the documentation we give the people and agents doing this work.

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
  <li><time datetime="2026-12-24">2026-12-24</time><span>Reworked the read-aloud narrative for the solo episode; retained the practical lesson and stable URL. <a href="https://github.com/dkharlanau/dkharlanau.github.io/pull/740">Publication record</a>.</span></li>
  <li><time datetime="2026-12-22">2026-12-22</time><span>Added a photo-reader fallback exercise that keeps verified facts separate from decisions that need an image.</span></li>
  <li><time datetime="2026-12-19">2026-12-19</time><span>Rebuilt the spoken lesson around one dispatch ticket, with an offline routing replay and separate checks for routing and investigation.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Expanded the spoken lesson with three support messages and a comparison that looks at accepted routes, handoffs and rare urgent cases.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Added an English speaking exercise with a new decision to explain and a self-check.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Added six incidents and an answer key. Practise choosing a rule, a classifier, a language model, or a handoff without running a model.</span></li>
</ul>
