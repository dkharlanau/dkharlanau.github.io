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
last_reviewed: 2026-12-30
evidence_review_mode: selective_or_heuristic
review_method: "2026-12-30 manuscript and local conditional-update exercise reviewed against SQLite and Python documentation. Agent page-level editorial review: Review decision provenance, rejected alternatives and ownership; product workflow remains speaker-attributed. Original recordings were not independently rechecked; no live SAP or vendor experiment claimed."
search_intent: "preserve product intent and architecture decision history in AI coding"
last_modified_at: 2026-12-30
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

**Principle: change the requested behavior, but preserve every business rule that the owner has not agreed to change.** That is the difference between delivering a feature and changing the policy of an organization. A coding agent can be very good at the first task while accidentally doing the second.

Product intent is the reason behind a change. It describes who needs it, what they should be able to do afterwards, and what must still be protected. Think about a door at the entrance to a warehouse. If employees ask for a door that opens faster, we can improve the mechanism. We have not been asked to remove the lock or to let anyone enter.

There are several parts to an AI-assisted software development system that matter here. The large language model, or LLM, interprets instructions and proposes code. The coding agent combines that model with tools for searching a repository, editing files and running commands. The harness is the surrounding software that provides those tools, limits their permissions and collects results. None of these components automatically knows which business decisions are still valid.

A requirement describes the outcome that the team wants. An invariant is a rule that must remain true across allowed changes. For example, a payment must not be released without the required approval. An architecture decision record, often called an ADR, explains a significant choice, the alternatives and the reasons. A business policy may instead live in a process specification or another approved record. The important question is where the team can find the current rule and its responsible owner.

Acceptance criteria describe observable behavior that must be true before a change is accepted. An acceptance test turns a particular criterion into an executable example. It can run with predefined inputs and check the actual result. These tests complement unit tests, which often examine the behavior of individual functions. A unit test can demonstrate that a function does what the developer intended. It cannot establish that the developer interpreted the business requirement correctly.

Git preserves changes to a repository, and a pull request presents a proposed change for review. An automated test runner can execute the acceptance tests during continuous integration. The agent may produce new tests of its own, but it should not quietly replace the evidence that determines whether its work is acceptable. I prefer to give the agent the agreed example before it writes the implementation. The result then has a meaning outside the model's own interpretation.

These parts work together. The owner decides the business policy, the specification records the permitted change, the agent proposes an implementation, the service enforces the rule, and the tests provide evidence for review. Let's see what happens when a small convenience feature crosses those boundaries.

## Forty orders and one tempting button

A team of order reviewers has a problem. They need to open forty orders one by one and press the same confirmation button. Somebody proposes a new feature: Confirm all.

A coding assistant implements the operation. It adds a button, connects it to the service, and provides a test which shows that all forty orders change status.

Then a reviewer finds an old issue in the project. A similar batch operation was removed because orders with delivery exceptions were being confirmed without a necessary review.

The new implementation did precisely what the feature title asked for. But did we want to remove forty clicks or forty reviews? Those two things are very different from a business point of view.

This is what I mean by product intent. It's the purpose of the requested change, together with the protections and limitations that remain important. When a coding agent is given a task, it needs that context as much as it needs to find the right source file.

Let's investigate what the reviewers actually need. They may have already completed their reviews and want to avoid repetitive confirmation actions. For that case, we could introduce a batch operation which applies confirmation to eligible orders. We wouldn't have to remove the requirement for a review of each order.

Now imagine the selection contains ten reviewed orders and one order with a delivery exception that nobody has reviewed yet. What would the users expect?

Some might prefer to confirm the ten and leave the eleventh open. Others might expect the entire batch to be held until all selected orders are eligible.

This is a genuine product decision. For the example, the owner chooses per-order eligibility, with a clear result for every selected row. The reviewed orders can advance, and the unreviewed one remains open. We save unnecessary actions without weakening the business rule.

If the owner later wishes to exempt certain kinds of order from the review process, that is a separate policy. We need a clear definition of the exempt cases and the authority to decide it. A convenience improvement shouldn't quietly introduce that exemption.

## Give the agent the decision and its limits

There is a useful distinction between looking at what the software does and understanding why it does it.

In the old issue, somebody recorded that the batch operation was removed because of unreviewed exceptions. A coding assistant might discover this note while reading the project history. If we only search for functions related to order confirmation, we may never see the reason behind the old decision.

That does not mean every historical issue describes current policy. The project may have changed since it was closed, and the existing process documentation may say something else. If there is a conflict, I would bring the two sources to the process owner and resolve the relevant question before implementation.

A practical way to handle this is to distinguish a decision from a piece of evidence about a decision. A closed issue may be evidence that a rule existed. A current, approved specification tells us which rule to apply now. A newer discussion is not necessarily a replacement for an approved record. It may simply describe an idea that the team has not accepted.

For a coding agent, put the decision reference and revision in the work item. Include its scope, for example online sales order confirmation, and the owner responsible for changes to that scope. If the current decision conflicts with a historical note, ask for clarification rather than telling the model to combine the two. Do not ask the model to infer an approval from the date of a comment.

Then write down a short intent statement for the new work. In our case, it could explain that reviewers need to confirm a selection of already reviewed orders without opening each one again. The existing requirement for valid review of each order remains unchanged. For a mixed selection, confirm eligible rows and report why any other rows were held.

This gives the developer and the agent more than a title. It describes the goal, the constraints and a decision about an important edge case. Include a reference to the earlier rule and who owns it, so that someone returning to the project can understand the reasoning. A giant transcript of every discussion isn't a substitute for a short, current decision that the team can verify.

Consider how this helps six months later, when a different team replaces the screen with a mobile interface. They no longer need to know exactly how the original button was drawn, but they still need to know why confirmation requires a version-bound review. We can attach the decision record to the service contract and its acceptance tests. That gives a future coding agent a route to the relevant context without depending on the memory of the person who attended the original meeting.

Before asking a coding agent to edit the application, I would ask it to describe the intended behavior in plain language. If the plan says allow the user to confirm every selected order regardless of review status, we can correct the interpretation before the code is written.

Next, let's consider the service that actually changes order status. It could receive a list of selected order references. For each order it checks the current eligibility, including whether its review is valid for that order's version. It either confirms the order or reports why this particular order did not advance.

Why the version? Suppose a reviewer checks the delivery address and accepts the order. A colleague changes the address afterwards. The previous review was based on the earlier version, so it doesn't necessarily establish that the new details were reviewed. We need to know what state the decision referred to.

This is where the technical design becomes important. An agent might build the right check in the wrong place. It might read the order, decide it is eligible, and send a separate command to confirm it. Between the check and the command, the state may change. The model does not have to be involved for this failure to occur; it is a familiar problem in ordinary concurrent software.

If the same database row holds the order version and the reviewed version, we can make coverage of the current version a condition of the write. The update asks the database to set the status only if the order is open, the version observed for the operation still matches, and the review belongs to that version. A database update with a condition can affect zero rows without being an error. That result must not be reported to the reviewer as a successful confirmation.

There is a useful distinction between two versions here. The document version identifies the state that was selected and reviewed. The decision record revision identifies the policy the team agreed to implement. One protects a runtime operation. The other helps the development team understand the specification. Updating a design note does not automatically reapprove a changed sales order, and a correct order version does not establish that a new policy has been authorized.

The response should describe the mixed outcome. If the system returns a single success message for an entire selection, the user may assume that every selected order was confirmed. Instead, the response can distinguish items confirmed, already processed, missing a valid review, or changed since review. The exact states belong to the agreed service contract.

I would put the actual eligibility check in the service that changes the order status. The screen can present the rule through disabled controls or helpful explanations, but a caller through another interface must not be able to bypass it.

The coding agent can help build the button, backend operation and tests. The important part is the relationship between what was requested, what was decided and what the service enforces. A model is not the owner of those business rules.

## Check the decision as well as the diff

Let's design a small test case. Select three orders: one with a current valid review, one with no review, and one which was reviewed but changed afterwards.

Under the policy we agreed, only the first is eligible. The other two must remain open, and the user needs to be able to understand the different reasons.

The successful example is important. An implementation that refuses the entire selection would not confirm an unreviewed order, but it would also make the reviewer carry on with the repetitive work that the feature was meant to remove. Testing only the forbidden behavior might allow such an implementation to appear successful.

For the order that changed after review, simply reading the current version before attempting the status update is not necessarily enough. Another user could modify it in between. A real service should enforce the required version condition during the update itself, or use a transaction or other guarantee which prevents a conflicting change. If the condition fails, the order needs another review.

Also test the response to the user. A correctly refused operation with a confusing message could cause the reviewer to retry the whole group or try to find another route around the rule. The application should make it clear which work is still outstanding. The local practice accompanying this episode models the eligibility decision. It doesn't prove a production database's concurrency behavior or fully validate recovery from interrupted batch execution.

When reviewing the resulting pull request, I would want to see evidence for both the new convenience and the unchanged protection. Confirming one eligible row in the mixed case is evidence that useful work can proceed. Holding the two ineligible ones is evidence of the safety condition. A green result showing that forty statuses have changed doesn't tell us whether any of those changes was justified.

Later, when the business deliberately changes the review requirement, preserve the reason for the original decision and record the new one with its owner. That is valuable history for the next person or agent that works on the application.

There is another test worth making, and it is easy to miss. Read an order that is eligible. Before the confirmation command runs, make a committed change to the order. Now send the original command. If the command changes the status anyway, the version check is only a suggestion. If it affects no rows and the order stays open, the version condition has protected the operation in this particular example.

The accompanying SQLite example gives us a small way to observe that difference without an ERP system. One connection reads the order and another commits a change. We then attempt the first operation with its original version. No model is required, and we can inspect the database after the command. This is not a full design for order locking. If approval records live in another database or an external service, a condition on one order row alone may not protect the complete rule. We have to decide how the review state is represented and kept consistent with the order.

In a real implementation the caller's permission must also be checked. A valid review does not give every caller the right to confirm the order. Nor does a conditional update establish that stock allocation, credit checks or later delivery processing have finished. Those are different business outcomes with their own controls.

Bring this example back to your own repository. Look for a feature request that sounds like a simple interface change. Ask which business rule is being protected by the existing behavior and whether the requested improvement is intended to change that rule. If it isn't, make the invariant and its evidence part of the task.

Writing a clearer request is not bureaucracy. It helps the people and models doing the work understand what success means beyond a changed screen or a passing code test.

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

### Enforce current intent at the write boundary

The first exercise tests eligibility as a pure decision. This second, local SQLite example tests a write after the selected order has changed. It uses a temporary database, not an ERP system. It deliberately separates the read and the later update; it does not model simultaneous uncommitted writes, authorization, workflow recovery or SAP locking. The selected version and reviewed version must both match the order at the write boundary.

Save as `confirm_current_version.py` and run `python3 confirm_current_version.py`.

~~~python
import sqlite3
from contextlib import closing
from pathlib import Path
from tempfile import TemporaryDirectory


def confirm(db, ref, expected_version):
    cursor = db.execute(
        """UPDATE orders SET status = 'confirmed'
           WHERE ref = ? AND status = 'open'
             AND version = ? AND reviewed_version = version""",
        (ref, expected_version),
    )
    return cursor.rowcount


def state(db, ref):
    return db.execute(
        "SELECT version, reviewed_version, status FROM orders WHERE ref = ?",
        (ref,),
    ).fetchone()


with TemporaryDirectory() as folder:
    path = Path(folder) / "orders.sqlite3"
    with closing(sqlite3.connect(path)) as reviewer, closing(
        sqlite3.connect(path)
    ) as editor:
        reviewer.execute(
            """CREATE TABLE orders (
                ref TEXT PRIMARY KEY, version INTEGER NOT NULL,
                reviewed_version INTEGER, status TEXT NOT NULL
            )"""
        )
        reviewer.executemany(
            "INSERT INTO orders VALUES (?, ?, ?, ?)",
            [
                ("ready", 2, 2, "open"),
                ("edited", 2, 2, "open"),
                ("unchecked", 2, None, "open"),
                ("finished", 2, 2, "confirmed"),
                ("reviewed_again", 2, 2, "open"),
            ],
        )
        reviewer.commit()
        selected = state(reviewer, "edited")[0]
        selected_again = state(reviewer, "reviewed_again")[0]
        editor.execute("UPDATE orders SET version = 3 WHERE ref = 'edited'")
        editor.execute(
            """UPDATE orders SET version = 3, reviewed_version = 3
               WHERE ref = 'reviewed_again'"""
        )
        editor.commit()

        assert confirm(reviewer, "ready", 2) == 1
        assert confirm(reviewer, "edited", selected) == 0
        assert confirm(reviewer, "unchecked", 2) == 0
        assert confirm(reviewer, "finished", 2) == 0
        assert confirm(reviewer, "reviewed_again", selected_again) == 0
        reviewer.commit()
        assert state(editor, "ready") == (2, 2, "confirmed")
        assert state(editor, "edited") == (3, 2, "open")
        assert state(editor, "unchecked") == (2, None, "open")
        assert state(editor, "finished") == (2, 2, "confirmed")
        assert state(editor, "reviewed_again") == (3, 3, "open")
        assert confirm(reviewer, "ready", 2) == 0
        reviewer.commit()
print("Eleven conditional-update checks passed.")
~~~

The last open order has a valid new review, but the original selection still refers to version two. The earlier command must not silently act on version three. A new operation can explicitly select the current version. The zero-row result is deliberately not a detailed rejection reason: production code needs an appropriate consistent state read and error contract. For the SQL semantics, see [SQLite UPDATE](https://www.sqlite.org/lang_update.html), [transaction behavior](https://www.sqlite.org/lang_transaction.html) and [Python sqlite3 rowcount](https://docs.python.org/3/library/sqlite3.html#sqlite3.Cursor.rowcount).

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
  <li><time datetime="2026-12-30">2026-12-30</time><span>Explained product intent, invariants and coding-agent components before the order case; added an independently testable conditional write boundary.</span></li>
  <li><time datetime="2026-12-24">2026-12-24</time><span>Reworked the read-aloud narrative for the solo episode; retained the practical lesson and stable URL. <a href="https://github.com/dkharlanau/dkharlanau.github.io/pull/740">Publication record</a>.</span></li>
  <li><time datetime="2026-12-21">2026-12-21</time><span>Added a local exercise that separates keeping, setting and clearing a field.</span></li>
  <li><time datetime="2026-12-19">2026-12-19</time><span>Compared two green but incorrect batch designs with the approved rule. Added a runnable mixed-order exercise and explained how the service checks order versions.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Expanded the spoken lesson with a bulk-confirmation decision and tests for unchecked or subsequently edited orders.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Connected the previous product decision to a regression test for the new change. Added an English speaking exercise with a new decision to explain and a self-check.</span></li>
</ul>
