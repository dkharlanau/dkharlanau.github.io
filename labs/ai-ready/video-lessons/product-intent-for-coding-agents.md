---
layout: course-lesson
title: "The Code Is Correct. Is It the Right Change?"
description: "Practical AI Engineer lesson on product intent, code agents, design history, review. Source-based insights, SAP decisions and an exercise."
permalink: /labs/ai-ready/video-lessons/product-intent-for-coding-agents/
study_course: videos
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_reviewed: 2026-12-12
evidence_review_mode: selective_or_heuristic
review_method: "Agent page-level editorial review: Review decision provenance, rejected alternatives and ownership; product workflow remains speaker-attributed. Original recordings were not independently rechecked; no live SAP or vendor experiment claimed."
search_intent: "preserve product intent and architecture decision history in AI coding"
last_modified_at: 2026-12-21
hide_global_cta: true
tags: [ai, video-learning, architecture, sap, evaluation]
career_impact: mapped
career_skills: [lead-decision, delivery-cicd, delivery-memory]
# ai-discovery-managed:start
structured_data:
  type: TechArticle
primary_topic: "ai-architecture"
ai_sidecar: "/ai/pages/labs--ai-ready--video-lessons--product-intent-for-coding-agents.json"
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
    title: "How Do You Evaluate an AI Answer with No Single Right Answer?"
    url: "/labs/ai-ready/video-lessons/evaluating-answers-with-no-ground-truth/"
  - type: "same_domain"
    title: "One Changed Cell, One Defensible Decision"
    url: "/labs/ai-ready/video-lessons/evidence-for-every-data-cell/"
# ai-discovery-managed:end
---
# The Code Is Correct. Is It the Right Change?

**Before you ask an agent to change a rule, tell it what the rule protects.** An agent can implement the request exactly as you wrote it and still undo a decision the business needs. A test proves the behaviour you specified. It cannot tell you whether you specified the right thing.

## Forty orders and one tempting button

Imagine a team with forty orders waiting for confirmation. Opening each row and pressing the same button is slow. The team asks for “Confirm all.” A coding agent adds it and writes a test that checks all forty orders change status. The test passes. During review, someone finds the issue that removed the old button. Reviewers had used it to confirm orders they had not checked, including orders with a delivery exception. The agent solved the request as stated. It had no reason to know the original decision.

The important question is whether we are removing forty clicks or removing forty checks. Those are not the same change. I would take the request and the old decision to whoever owns the order process. If the goal is to save clicks, allow batch confirmation for orders already reviewed. If the business wants certain orders to skip review, that is a policy change. Someone needs to name the eligible orders and decide what happens when an exception appears.

I would also ask what “reviewed” means. Opening a row is not necessarily a review. Use the approved record of a completed check, and attach it to the version of the order that was checked if later edits can change the result. Otherwise an order can be marked ready using a review of an address that no longer exists. That is easy to miss in a demo because the test orders never change between review and confirmation.

There is a second side to this. Suppose the agent takes the safest route it can think of and disables the button whenever a selection includes an unchecked order. Nobody gets confirmed by mistake. But a reviewer now has to find the unchecked row and build the selection again. That is not the workflow we meant to improve. A good example must show what the system allows as well as what it blocks. Here, the checked order moves forward and the unchecked one stays put. Neither “confirm everything” nor “confirm nothing” meets that promise.

## Give the agent the decision and its limits

I would put four things in the work item: the user need, the existing rule, the approved scope of the change, and a case that must not pass. A short decision record with its owner and a link to the older issue is enough. Do not hand over a folder of old conversations and ask the agent to decide which decision still applies. If two records conflict, resolve the conflict with the current owner or keep it out of the change.

For the first version, I'd use a mixed selection: one checked order, one unchecked order, and one that changed after it was checked. Under a policy that ties the check to an order version, only the first should be eligible. Tell the operator what was skipped and why. Put that eligibility check in the service that changes the status, not only in the screen that shows the selection. Two reviewers can change the same order between the moment the screen loads and the moment somebody presses the button.

Before the first edit, I'd ask the coding agent to repeat the change back in its own words. “I'll add one batch action. The service will still check every selected order. I won't change who can approve an order or what counts as a review.” That is a useful reply because a reviewer can correct it in thirty seconds. A promise to “respect existing behaviour” is harder to check. The model helps read the issue, find the relevant code and propose a patch. It is the process owner who settles the rule and the service code that enforces it.

Start with the work tracker, a decision note in the repo, and ordinary tests. Check the rule close to the status change with a service test. Use a screen test to check whether the operator can see what happened to each row. Nothing in this requires a particular agent or a large context store. What matters is that the team can find the same decision next time and that a failing test points to a rule someone understands.

## Check the decision as well as the diff

I would review the change against two questions. Did it save repetitive work for the reviewer? Did it preserve the review the business still requires? The test that changes forty statuses cannot answer the second question. The mixed selection can. If the team later decides to exempt some orders, keep the old record as history and link the new decision to it. Update the tests so a later reviewer can see exactly what was relaxed and what remains protected.

One last detail: if you check the order and write the new status in separate steps, the order can change in between. In the real service, make the update conditional on the version you checked, or do the read and write within a transaction that prevents a conflicting edit. Treat a failed conditional update as a reason to check the order again, not a reason to confirm it anyway. The practice below models the business rule at a single point in time. It does not prove that a database handles concurrent updates correctly.

The short version is **read the rule, find its reason, test the boundary**. It is worth giving that to the agent before the first patch. It is even more useful when someone asks you to approve the last one.

---

**After listening**

<h2 id="speak-it-through">Speak it through</h2>

Close the article and take about a minute to answer aloud in English. A team wants a Confirm all button back. A previous decision removed it because people confirmed orders they hadn't reviewed. Explain a narrower design and the two cases you'd test.

<details>
<summary>What to listen for in your answer</summary>
<p>Verify with the process owner that the goal is to confirm already checked orders faster. A checked order can be included; an unchecked order must stay in the queue. If the business wants to allow skipped checks, that is a new policy decision.</p>
</details>

Tom Moor (Linear) discusses missing product context in [What Your Coding Agent Can't See in the Code](https://aietalks.com/talks/what-your-coding-agent-cant-see-in-the-code). The same problem matters in long-lived ERP systems.

## Context is more than the repository

| Context source | What it tells the agent | Risk if missing |
| --- | --- | --- |
| Requirement or incident | Business pain and expected outcome | Solves the wrong problem |
| Architecture decision | Why one option was accepted | Reintroduces rejected design |
| Runbook / ownership map | Who operates and approves the behavior | No accountable owner |
| Past PR, revert or defect | Which approach failed before | Repeats a known mistake |
| Test and monitoring trace | Whether change works now | Concludes success from code alone |
| User research | What the UI must actually support | Adds confusing functionality |

The speaker describes a workflow: triage enriches a request, coding agents implement, reviewers inspect related history and team decisions, and selected lessons from comments/reverts are distilled back into instructions. Distillation is not the same as copying every old chat into a memory file.

## SAP example: a one-field change with hidden consequences

**Synthetic case:** A developer proposes automatically setting a shipping-related field whenever a customer is changed. The technical solution works in a unit test.

Before approval, the reviewer should ask:
- Was this field intentionally left under order-level control for some process variants?
- Does the change affect mass migration, UAT data or productive data?
- Are there previous defects or reversals showing why a global default was rejected?
- Who owns the rule: SD configuration, master data governance or an integration mapping?
- Is the new behavior standard, customization or landscape-specific?

For example, run the same change against one order that should inherit the value and one that must preserve an explicit override. If both get the default, don't merge just because the first test passed. A model can surface a past decision, but one PR comment does not establish a current business rule. Keep the source, version and owner with the decision.

## Compact decision record

~~~yaml
decision_id: SYN-DESIGN-042
problem: Missing shipping input on a subset of orders
options:
  - global_customer_default
  - order_level_control
recommended: order_level_control
why: Multiple process variants require different values
evidence:
  - synthetic-process-matrix-v2
risk_if_changed: Existing special processes may behave differently
owner: sales-solution-lead
review_when: New process variant or proven business gap
~~~

This record is synthetic. A useful decision history holds only **current** design choices and important rejected options, with links to proof. Old rules should have expiry or supersession metadata.

## A 40-minute practice loop

Start with ten minutes of Python. Compare two changes that look identical on an all-reviewed batch but act differently when the selected orders are mixed. The expected outcomes come from the business rule, not from either implementation.

**Work item:** Confirm the selected orders that have a review for their current version. Leave unchecked or changed orders in the queue and return a reason for each. An order already confirmed must not be counted as newly confirmed. Keep the existing rule on who may confirm; the exercise assumes the caller is already authorized and shows no database or real order writes.

Save this as `confirm_reviewed.py` and run `python3 confirm_reviewed.py`. Each returned value describes what would happen to that row.

~~~python
from dataclasses import dataclass


@dataclass(frozen=True)
class Order:
    version: int
    reviewed_version: int | None
    already_confirmed: bool = False


def decision(order):
    if order.already_confirmed:
        return "already confirmed"
    if order.reviewed_version is None:
        return "needs review"
    if order.reviewed_version != order.version:
        return "changed after review"
    return "confirm"


def confirm_reviewed(orders):
    return {ref: decision(order) for ref, order in orders.items()}


def confirm_all(orders):
    return {ref: "confirm" for ref in orders}


def require_every_order_to_be_ready(orders):
    outcomes = confirm_reviewed(orders)
    if any(value != "confirm" for value in outcomes.values()):
        return {
            ref: "blocked by another row" if value == "confirm" else value
            for ref, value in outcomes.items()
        }
    return outcomes


ready = Order(2, 2)
unchecked = Order(2, None)
edited = Order(3, 2)
finished = Order(2, 2, already_confirmed=True)

cases = [
    ({"A": ready, "B": ready}, {"A": "confirm", "B": "confirm"}),
    (
        {"A": ready, "B": unchecked, "C": edited, "D": finished},
        {"A": "confirm", "B": "needs review",
         "C": "changed after review", "D": "already confirmed"},
    ),
    ({"A": unchecked}, {"A": "needs review"}),
    ({"A": edited}, {"A": "changed after review"}),
    ({"A": finished}, {"A": "already confirmed"}),
    ({}, {}),
]

for selection, expected in cases:
    assert confirm_reviewed(selection) == expected

happy_path, expected = cases[0]
mixed, expected_mixed = cases[1]
assert confirm_all(happy_path) == expected
assert confirm_all(mixed) != expected_mixed
assert require_every_order_to_be_ready(happy_path) == expected
assert require_every_order_to_be_ready(mixed) != expected_mixed
print("6 acceptance examples passed; both wrong designs failed the mixed case.")
~~~

Both wrong designs pass the first example. In the mixed batch, one confirms orders it should leave alone. The other blocks an order it should confirm. Try replacing the version comparison with a check that any review exists. The mixed case should fail: the test will catch the attempt to confirm the order after its address changed.

For the remaining thirty minutes, choose a public pull request you own. Read the request and its linked decision before reading the implementation. Describe one action that must become easier and one action that must remain impossible. Turn those into two examples. You can write them in plain English first; [Cucumber's Gherkin reference](https://cucumber.io/docs/gherkin/reference/) shows how to express the starting state, action and visible outcome as Given, When and Then. Python assertions are enough to try this lesson. Use the format your team can review and maintain.

If you later compare agent runs with and without the decision record, keep the same starting code and the same acceptance examples for both. Inspect the actual diff and run the examples independently of the agent's own tests. Keep the rejected option and its reason in the decision record. The exercise here compares three functions, not three agent runs and not the time saved by a production workflow.

**Lead question:** When the best code implementation conflicts with a previously approved architecture decision, who can authorize the exception? What evidence would justify reopening that decision?

**Takeaway:** Before asking for a patch, give the agent the decision it must preserve and a case that would expose a violation.

### Leave it alone is not the same as clear it

**Principle:** Make the intended change explicit before you ask an agent to write the update.

A planner sends two requests on the same day. In the first, she asks to change a delivery date and says nothing about the delivery note. In the second, she explicitly asks to remove the note. An assistant could turn both requests into the same blank field. The problem is that the first request must preserve the note, while the second must remove it. A test that checks only the new date will not catch the difference.

Give the LLM three choices when it drafts an update: keep the field, set it, or clear it. Keep means the current value stays as it is. Set requires a new value. Clear means removal was explicitly requested. If someone says “the note is no longer useful,” the assistant can ask whether they want it removed. It should not make that choice by sending an empty string. Think of a note on a whiteboard: walking past it and rubbing it out are different actions.

This matters at the API boundary. With an object update using [JSON Merge Patch](https://www.rfc-editor.org/rfc/rfc7396.html#section-2), leaving a member out leaves it alone; setting it to JSON null removes it. That is a property of that patch format, not of every update API. If all callers already speak Merge Patch and there is no meaningful stored null, use that contract directly. If your interface needs to distinguish a stored null from removal, or the assistant must expose what it intends to do, use explicit operations and translate them in your application. Validate the draft there and require the normal authorization before sending a real update. The LLM drafts the change; it does not decide what it is allowed to remove.

For this practice, use Python as the application boundary and a local dictionary as the record. Run the examples with the same starting note each time. In a real integration, confirm the target API's semantics with a contract test against a test environment. Show reviewers both the requested action and the resulting field before they approve a destructive change.

Save the example as `update_note.py` and run `python3 update_note.py`. It prints `Five intent checks passed`. There is no network call or model.

~~~python
def draft_patch(operation, *values):
    if operation == "keep" and not values:
        return {}
    if operation == "clear" and not values:
        return {"delivery_note": None}
    if (operation == "set" and len(values) == 1
            and isinstance(values[0], str) and values[0].strip()):
        return {"delivery_note": values[0]}
    raise ValueError("Ask for an explicit, valid update")


def apply_note_patch(record, patch):
    # Only the note field, not a general JSON Merge Patch implementation.
    result = record.copy()
    if "delivery_note" in patch:
        if patch["delivery_note"] is None:
            result.pop("delivery_note", None)
        else:
            result["delivery_note"] = patch["delivery_note"]
    return result


original = {"delivery_note": "Ring the loading-bay bell", "order_id": "A14"}
assert apply_note_patch(original, draft_patch("keep")) == original
assert apply_note_patch(original, draft_patch("set", "Use gate 2")) == {
    "delivery_note": "Use gate 2", "order_id": "A14"
}
assert apply_note_patch(original, draft_patch("clear")) == {"order_id": "A14"}
for args in [("set", ""), ("unknown",)]:
    try:
        draft_patch(*args)
    except ValueError:
        continue
    raise AssertionError(f"Invalid intent accepted: {args}")
print("Five intent checks passed")
~~~

For a contrasting failure, change the keep branch to return a patch that sets the note to null. The first assertion fails even though the order ID still survives. Next, let the set branch accept an empty string. The invalid-intent check will fail. Neither variant implements a safe interpretation of what the planner asked for. This exercise checks the local mapping, not the ability of a model to identify intent correctly.

**Explain it aloud:** A planner asks to fix the delivery date, and a colleague asks to delete the note. Which one should include a removal operation? What do you do if the wording does not tell you which operation was meant?


Related: [Evidence-backed PRs](/labs/ai-ready/video-lessons/evidence-backed-ai-prs/) · [Decision Design](/ddd/) · [Source talk](https://aietalks.com/talks/what-your-coding-agent-cant-see-in-the-code).

**Source boundary:** Linear workflow details are drawn from the speaker's account. The SAP scenario and decision record are synthetic.

*Agent-reviewed educational interpretation; all SAP scenarios are synthetic. Speaker reports are not independent findings.*

## Update log

<ul class="ai-lesson-log" role="list" aria-labelledby="update-log">
  <li><time datetime="2026-12-21">2026-12-21</time><span>Added a local exercise that separates keeping, setting and clearing a field.</span></li>
  <li><time datetime="2026-12-19">2026-12-19</time><span>Compared two green but incorrect batch designs with the approved rule. Added a runnable mixed-order exercise and explained how the service checks order versions.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Expanded the spoken lesson with a bulk-confirmation decision and tests for unchecked or subsequently edited orders.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Connected the previous product decision to a regression test for the new change. Added an English speaking exercise with a new decision to explain and a self-check.</span></li>
</ul>
