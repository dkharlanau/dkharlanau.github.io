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
review_method: "Agent page-level editorial review: Review deterministic routing, calibrated classifiers, abstention and authorization separation; RDM remains speaker research. Original recordings were not independently rechecked; no live SAP or vendor experiment claimed. Added spoken-flow review, a primary Azure Architecture Center source check, and offline fallback route assertions. Rebuilt the spoken explanation around decision mechanisms; checked probability calibration and a prepared group comparison, 30 December 2026."
search_intent: "when to use rules classifiers or LLMs in enterprise agents"
last_modified_at: 2026-12-30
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

**Principle: choose the decision mechanism according to the uncertainty in the task, not according to the size of the available model.** When the facts are known and the rule is clear, let software apply the rule. When the facts are expressed in ambiguous language, a model may help interpret them. When the next fact is not yet known, we may need an investigation. These are three different jobs, and they deserve different designs.

This distinction matters because the same assistant can receive a question, read a record, select a route, request approval and explain the outcome. From the user's point of view, there is one conversation. Inside the application, each of those operations has a different responsibility. If we send every one of them to a language model, we make it harder to explain which part went wrong and how to correct it.

Take a moment to separate the mechanisms before we build a system. A deterministic rule is a condition and a defined result. It could say that if a particular field is required by the current business policy and has no value, we must stop and show the relevant instructions. A function in Python, a decision table or an existing business application can evaluate that rule. Given the same valid inputs and rule version, we expect the same result. There is no prediction involved.

Notice the word valid. A rule still needs dependable inputs. The function will not discover that the order identifier belongs to another system unless we give it a way to check that fact. The rule should also have an answer for a missing observation. That might be to stop and ask for the record, not to choose the opposite outcome.

A classifier solves a different problem. It receives something whose category is not stated directly, such as a short support message, and predicts a label from a defined set. We can build a simple one from reviewed examples using a library such as scikit-learn. For a text classifier, we might first convert the words into numerical features. A trained model then learns which features are associated with each category. A prediction might be the label shipping, with a score that suggests how strongly the model favors it. We still need to find out whether that score is meaningful for our task.

A large language model, or LLM, is useful when the output is more open than a fixed category. It can interpret an unusual question, construct an explanation or propose which evidence to read next. If all we need is a label, an LLM can also act as a classifier, but that does not mean we need an agent. An agent adds a process around the model in which the next action may depend on an earlier result. The application managing that process is the harness. It exposes permitted tools, validates their inputs, records their outcomes and enforces the limits of the investigation. It should not give the model permission to change a business record simply because the model believes it has found the cause.

There is a fourth mechanism that connects the others: the decision policy. It says which kind of result the application can use, which evidence is required and what to do when the answer is uncertain. In a small service, this could be a few lines of ordinary code. In a larger one, we might use decision tables that business owners can review. The policy belongs to the application. It is not the same as asking the model to be careful.

## What is missing from this shipment?

Let's put those responsibilities into a warehouse support service. An operator reports that order four eighteen is at the packing desk, but dispatch cannot be completed. The support application confirms the order and reads an integration rejection for that particular dispatch update. The receiving service rejected the update because the shipment reference was missing. A current and relevant record confirms that the required value is empty.

We already have an answer to one question: which instructions should the operator see? The process owner has a checklist for a missing shipment reference. The application can select it with a deterministic rule. We do not need an LLM to make the same decision from the same facts each time.

The support service has to obtain the evidence first. An API adapter can read the order and another adapter can read the processing result from the integration service. The decision function receives those observations only after their identity, time and meaning have been checked. If the lookup fails, the adapter returns a failure outcome, not an empty shipment reference. The difference is important. One would justify a checklist and the other tells us that we don't yet know whether the checklist applies.

In an event-driven landscape, the same idea applies when a business change is announced by an event and a separate service saves the new state. We may have a message identifier, an order identifier and a business event status. Each tells us something specific. We should not assume that the first successful technical event proves the last business outcome.

What happens when the process changes? Perhaps the shipment reference is optional for certain delivery types. The process owner can define the condition and the relevant effective version. The developer or configurator updates the decision and compares old and new results on prepared orders. The model does not need to learn that new rule from recent conversations. We have a specific place to maintain it.

Now remove the rejection record from our case. The operator's wording is still useful, but we cannot establish the cause. We have another, narrower question: who would be a good first owner for the support request? Here I would consider a classifier. Its task is to suggest shipping, order entry or integration. It needs reviewed examples of first-owner decisions, not a collection of arbitrary predictions from another model.

Remember that we changed the question, not just the technique. A classifier's proposed team is a routing suggestion. It is not a diagnosis. A report of a missing shipment reference made by an operator is also not equivalent to an authoritative observation that the field is empty.

Suppose the classifier reports a score of eighty percent for integration. How should we use that number? Some classifiers produce scores that are useful for ranking possible labels but cannot be read directly as probabilities. Even when an output is intended as a probability, we must compare it with outcomes from independently reviewed cases. Calibration is the relationship between the predicted probabilities and the actual frequency of the outcomes they predict.

Here is a small comparison that makes the problem visible. Take one hundred prepared examples in which the classifier predicts the integration team and assigns the same probability of eighty percent. Reviewers later verify whether integration really was the appropriate first owner. Across the hundred examples, there are eighty correct suggestions. At that particular score, the overall frequency matches the predicted value.

But half the examples come from familiar warehouse screens and the other half from a newly introduced self-service portal. In the first group, forty-five out of fifty suggestions are correct. In the second group, only thirty-five are correct. The pooled result still looks like eighty percent. It has concealed a difference between two types of input.

There are two important lessons. Calibration on one group of inputs does not establish calibration on every other group. And this small sample, even with an exact overall match, does not prove that the classifier is generally well calibrated. We have checked one score, one predicted category and one prepared set of observations. In a real project, I would examine ranges of scores and categories, count the observations in each relevant group and keep a separate test set. The scikit-learn calibration tools help organize that kind of investigation. They don't remove the need for appropriate data.

The decision to use a probability for automatic routing is also separate from the calibration check. A wrong route for a routine request may cost a few minutes. A wrong route near a dispatch deadline may cause a costly delay. The process owner has to decide what error is tolerable. The engineer has to measure where it occurs. And the support application must provide somewhere for uncertain requests to go. Abstention means deliberately not making a prediction available as an automatic decision when the evidence or policy does not support it.

We might allow the classifier to suggest a team in both groups while a person confirms the choice, and collect more evidence before automating the new portal. We can keep the same interface even when the model is unavailable: route the affected requests to triage rather than hiding them. The number of reviewed requests and their outcomes should remain visible in the evaluation. Otherwise, a report that contains only successfully automated tickets may make the design look better than it is.

## When a model starts to earn its place

Now take the same shipment and change the observations again. The dispatch screen shows an older state, while an integration monitor says that an update was delivered. Our decision function can detect a disagreement between current observations, but it doesn't explain why those observations disagree.

There are several plausible next reads. The destination may have accepted the event but not saved the business change. The screen may be reading a different version of the object. Perhaps a record has changed since the event was emitted. Which possibility is worth investigating first depends on what we already know about the system.

This is where a language model with tools can be valuable. The harness provides a summary of the confirmed order, observations, source timestamps and the limited list of available reads. The model proposes checking the processing result for the exact update. Before the adapter contacts the service, the harness checks the scope and arguments. The returned observation includes its reference, read outcome and the time it was obtained. The agent may then propose another read or explain why the evidence is still insufficient.

This progression is what makes the mechanism an agent rather than a single question to a model. The next step depends on the result of a previous step. The model doesn't need an unrestricted database login or a general tool that can execute any code. A read-only service with a narrow input contract may be all the investigation needs.

Suppose the classifier favored integration support, but the authorized source read shows that the update was never created for this order. A high score is not a reason to ignore that fact. We now have an observation about the creation of the event, not merely an interpretation of the original ticket. The investigation should follow that evidence. If the source is unavailable or the identity of a record is uncertain, the agent should make the limitation clear instead of filling the gap with a confident narrative.

What if the agent keeps discovering the same useful sequence of reads? We can make those calls part of an ordinary workflow and retain the LLM for explaining unexpected results. This is one of the ways an initial flexible system can become simpler over time. The purpose of a decision model is to solve a problem, not to preserve a particular architecture forever.

Some research explores recursive decision models, in which a small model selects among actions, calls another bounded decision or hands a more open task to an LLM. It is an interesting approach to the cost of repeatedly asking a large model to choose the next step. But a small model makes mistakes too. When we connect several predictions, an early incorrect route can change every observation that follows. I would compare a fixed decision function first, then evaluate whether the extra flexibility pays for itself. A research demonstration of this design is not evidence that it will work for a configured enterprise process.

## Build a baseline, not a showcase

Before choosing a model, write down the operation you want to improve. In our warehouse example, selecting a known checklist, routing a request to the right team and finding an additional record are three different tasks. We shouldn't give all three the same evaluation score.

Start with deterministic decisions and explicit unknown outcomes. Build a list of cases with correct identities, missing records, contradictory observations and requests to write. Verify that each case reaches the intended route, even if a model supplies a plausible but incorrect category. That is a test of the application design, not of a model's intelligence.

For the next version, add a classifier to the text-only cases. One possible baseline is a text-feature pipeline and logistic regression. Evaluate its predicted categories and probabilities on examples that were not used for training or calibration. A reliability diagram compares groups of predictions with the frequency of the corresponding outcome. Inspect the count behind each group. A small collection of successful examples should not create the same confidence as a larger representative test.

If probabilities are poorly aligned, there are methods for fitting a separate calibration transformation. It must be fitted without seeing the final test data. After that, choose a routing policy on appropriate validation data and verify the complete system again. Changing the model, its input preparation, the supported languages or the way requests enter the system can change the result. Record those changes and reevaluate the affected cases.

For the agent, don't start by asking whether its final sentence sounds convincing. Inspect the actual tool calls. Did it request the right record? Did it stay inside the authorized scope? Did it correctly distinguish no matching result from a timed-out read? Did the next step help the engineer decide what to do? Test failure paths as well as successful ones. Measure time, review work and cost for the task as a whole.

A useful implementation record contains the chosen route, the decision rule or model version, the relevant evidence references, the reason it stopped and the next responsible owner. Keep confidential data out of exported logs. If the application cannot justify an automatic route, the record should show why a human was needed. That gives the team something to investigate if the system makes a bad decision.

The practical examples below use prepared inputs and ordinary Python. They check the behavior of a routing policy and show how a pooled evaluation can conceal a local problem. They do not measure a real model. To make a production choice, we would need appropriate data, independent review and a clear definition of what a successful route means.

The mental model I want to keep is simple. Rules apply known facts. Classifiers propose likely categories. Agents can help discover missing facts. The policy decides what we are allowed to do with each result. A useful architecture puts those responsibilities where they can be tested separately, then connects them only when their combination improves the work.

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

<h2 id="check-calibration-by-group">Check a probability against the outcomes it predicts</h2>

The narrated comparison uses prepared review outcomes, not predictions from a running model. In this exercise every record has the same proposed destination, integration, and the same stated probability of being correct. A Boolean review outcome records whether that destination was actually appropriate. We examine one probability value at a time, not the calibration of a complete classifier.

<figure>
  <img src="/assets/img/articles/decision-calibration-groups.svg" alt="At a stated probability of 80 percent, 45 of 50 warehouse cases and 35 of 50 portal cases are correct. The pooled 80 of 100 equals 80 percent, concealing group frequencies of 90 and 70 percent." width="400" height="405" loading="lazy">
  <figcaption>The pooled frequency matches the stated probability, although the two groups differ. The prepared counts illustrate one diagnostic, not a sufficient production calibration test.</figcaption>
</figure>

The [scikit-learn probability calibration guide](https://scikit-learn.org/stable/modules/calibration.html) describes calibration curves, probability bins and the need for data separate from model training when fitting a calibration transformation. Its binary reliability diagrams compare a predicted probability for an event with the observed frequency of that event. Here the event is that the proposed integration label agrees with the reviewed first owner. This is a deliberately narrow diagnostic. For a complete multiclass model, define precisely whether you are evaluating each class probability or the correctness of the selected label. Calibration of one does not prove the other.

Save this as `one_score.py` and run `python3 one_score.py`. Keep all reviewed outcomes, including incorrect predictions. An unreviewed outcome is not a negative result; the exercise rejects it rather than treating it as false. No model, service or personal data is used.

~~~python
from collections import Counter, defaultdict
from fractions import Fraction


def one_score(rows, probability_percent):
    if type(probability_percent) is not int or not 0 <= probability_percent <= 100:
        raise ValueError("probability must be a whole percent")
    groups = defaultdict(Counter)
    for group, score, correct in rows:
        if (not isinstance(group, str) or not group.strip()
                or type(score) is not int or not 0 <= score <= 100
                or type(correct) is not bool):
            raise ValueError("a fully reviewed outcome is required")
        if score == probability_percent:
            groups[group]["total"] += 1
            groups[group]["correct"] += int(correct)
    total = sum(v["total"] for v in groups.values())
    successes = sum(v["correct"] for v in groups.values())
    by_group = {
        k: (v["correct"], v["total"],
            Fraction(v["correct"], v["total"]))
        for k, v in groups.items()
    }
    pooled = (successes, total, Fraction(successes, total)) if total else None
    return pooled, by_group


warehouse = [("warehouse", 80, i < 45) for i in range(50)]
portal = [("portal", 80, i < 35) for i in range(50)]
rows = warehouse + portal
pooled, groups = one_score(rows, 80)

assert pooled == (80, 100, Fraction(4, 5))
assert groups["warehouse"] == (45, 50, Fraction(9, 10))
assert groups["portal"] == (35, 50, Fraction(7, 10))
assert one_score(warehouse, 80)[0][2] == Fraction(9, 10)
assert one_score(portal, 80)[0][2] == Fraction(7, 10)
assert one_score(rows, 90) == (None, {})
assert one_score(rows + [("portal", 90, True)], 80) == (pooled, groups)
assert one_score(rows + [("portal", 90, True)], 90)[0] == (1, 1, Fraction(1))
assert one_score([("portal", 80, False)], 80)[0] == (0, 1, Fraction(0))
assert one_score([], 80) == (None, {})
print("10 calibration-group checks passed")
~~~

Try changing the mixture of warehouse and portal rows while preserving the within-group frequencies. The pooled result moves even when the two underlying frequencies remain the same. An empty score group is unknown, not zero percent correct. A single reviewed prediction also provides very weak evidence about future predictions. These counts are a starting point for inspecting an evaluation sample, not a statistical guarantee or a policy for automatically routing a request. Define a representative sampling and review process, assess uncertainty and test the resulting routing policy before using any score for automation.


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
  <li><time datetime="2026-12-30">2026-12-30</time><span>Rebuilt the spoken explanation from the decision principle through rules, classifiers, calibration, LLM tool use and application policy. Added a checked comparison of pooled and group-specific outcomes.</span></li>
  <li><time datetime="2026-12-24">2026-12-24</time><span>Reworked the read-aloud narrative for the solo episode; retained the practical lesson and stable URL. <a href="https://github.com/dkharlanau/dkharlanau.github.io/pull/740">Publication record</a>.</span></li>
  <li><time datetime="2026-12-22">2026-12-22</time><span>Added a photo-reader fallback exercise that keeps verified facts separate from decisions that need an image.</span></li>
  <li><time datetime="2026-12-19">2026-12-19</time><span>Rebuilt the spoken lesson around one dispatch ticket, with an offline routing replay and separate checks for routing and investigation.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Expanded the spoken lesson with three support messages and a comparison that looks at accepted routes, handoffs and rare urgent cases.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Added an English speaking exercise with a new decision to explain and a self-check.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Added six incidents and an answer key. Practise choosing a rule, a classifier, a language model, or a handoff without running a model.</span></li>
</ul>
