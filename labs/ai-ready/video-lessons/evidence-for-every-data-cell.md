---
layout: course-lesson
title: "One Changed Cell, One Defensible Decision"
description: "Practical AI Engineer lesson on data quality, evidence per change, audit, human approval. Source-based insights, SAP decisions and an exercise."
permalink: /labs/ai-ready/video-lessons/evidence-for-every-data-cell/
study_course: videos
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_reviewed: 2026-12-12
evidence_review_mode: selective_or_heuristic
review_method: "Agent page-level editorial review: Review distinction between detection, recommendation and execution and synthetic review ledger; reported productivity is not a general result. Original recordings were not independently rechecked; no live SAP or vendor experiment claimed."
search_intent: "audit evidence for individual SAP master data changes"
last_modified_at: 2026-12-30
hide_global_cta: true
tags: [ai, video-learning, architecture, sap, evaluation]
career_impact: mapped
career_skills: [ai-data-governance, ai-business-value, integration-ownership]
# ai-discovery-managed:start
structured_data:
  type: TechArticle
primary_topic: "ai-architecture"
ai_sidecar: "/ai/pages/labs--ai-ready--video-lessons--evidence-for-every-data-cell.json"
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
    title: "Three Graphs Behind a Dependable Agent"
    url: "/labs/ai-ready/video-lessons/graph-engineering-execution-context/"
# ai-discovery-managed:end
---
# One Changed Cell, One Defensible Decision

A data correction should have three independent pieces of evidence: the reason for the change, the exact decision someone approved, and the result recorded by the system that performed it. Let's look at a spreadsheet containing ten thousand proposed corrections. Before approving the file, I'd like to take one cell and ask the person who prepared it to explain why it should change.

If the only explanation is that the old system contains a value and the new one is blank, we probably have more work to do.

A difference is a fact we can observe. A correction is a decision with a reason. That distinction is especially important when we use AI to help reconcile and prepare mass updates.

The pieces of an AI-assisted reconciliation system follow from that principle. A comparison program identifies differences using complete record keys. An LLM may help interpret the procedure that explains a difference, and the application preserves the quoted evidence and structures a proposed correction. A reviewer decides whether to approve that exact proposal. A loader applies the approved change only under the conditions the target system enforces, and a reconciliation process compares the execution result with the current state. Each component answers a question the others cannot settle on its behalf.

## One customer, two different places to sell

Consider a data steward working on a customer migration, comparing the delivery settings in an old system with the ones in a new system. The old export says Scheduled in one row. The new export contains an empty value for the same customer.

We could simply fill the blank cell. But first I would look at the complete key of the record.

The old row comes from a sales area we'll call North. The new row belongs to South. The same customer may buy from both parts of the business, but each sales area can have different business rules. Let's say that North requires scheduled delivery slots and South uses a default delivery method.

Copying North's value into South could introduce a new requirement instead of restoring the old behavior. Although the customer number matches, we are comparing different records.

This is what we mean when we talk about the grain of a dataset: what exactly does one row represent? In this case, a row represents a customer in a particular sales area. Depending on the real system, that sales area may itself include several organizational identifiers.

That is a question to answer before comparing any values. A simple join on customer number may return a result for every row and still be incorrect.

Suppose the migration also changed the organization codes. The old system uses N01 for North and the new one uses a different code. A mapping tells us which target identifier represents the same business area. But if the available mapping connects N01 to two possible targets, we don't have enough evidence to choose one of them. The program should flag that ambiguity instead of selecting the first result.

And after we've matched the right row, we still need to establish the meaning of the field. An empty value might be an error or might deliberately indicate that the system should use a default. We need the applicable rule, not just the difference.

## Build a review sheet someone can disagree with

Let's work on a useful way to represent the proposed correction.

First, the steward has the new North record, which contains a blank field, alongside the matching old North record with the value Scheduled. We have a rule confirmed by the business owner that North requires an explicit delivery setting.

Now we have the foundation for a proposal. We can say: for customer C two oh four in North, change this particular delivery field from blank to Scheduled, because the matching source record and the applicable rule support that value.

I would prepare a review sheet that shows the source observation, the target observation, the full matched identifiers and the relevant rule. Include a reference to the old and new extracts, plus the version of the mapping that connects them.

The purpose is to help the next reviewer disagree if necessary. Maybe the person responsible for North points out that this customer has a special exception. Or somebody notices the wrong mapping version. They should be able to identify exactly which assumption they disagree with instead of reviewing a thousand cells that have been colored green.

For South, the result should remain unchanged if we know the blank means use the approved default. If we don't know the rule, the result should ask for clarification rather than make a proposal. A good mass comparison preserves the rows which are not changed as well as the ones we intend to correct.

There is a place for artificial intelligence here, particularly when the rules are written in large procedure documents and somebody needs help finding or explaining the relevant passage. A language model can assist with that part. But I wouldn't use a language model to decide whether two exact customer and sales-area keys are equal. An ordinary query and deterministic comparison code are simpler and easier to test.

Once the review is ready, there should be a clear separation between what a person sees and what a loader receives. The spreadsheet is a useful review interface. The loader needs explicit structured fields: the record key, field, proposed value, expected target version and the approval reference. Don't rely on color or free-form notes to determine what to write.

I would also keep the exact approved proposal. If the steward changes Scheduled to some other value after review, that is no longer the same proposal. The fact that an approval exists for this row doesn't prove that the new value was approved.

## The blank you approved is no longer blank

Here's the situation I worry about when we start loading the file.

The reviewer approves the North correction at noon. The record is at version four. A few minutes later another data steward enters Pickup in the same field. The loader starts after that.

Should the new program overwrite Pickup because the review file says to write Scheduled?

If it does, it erases a later change that the reviewer never considered. We need a way to connect the approved change to the state of the record at the moment of approval.

Checking only the old value may not be sufficient. Suppose the data steward enters Pickup and then clears it again while looking into an exception. When the loader runs, the field looks exactly as it did at noon, but the record is now at version six. The intervening edits are real even though the visible value has returned to blank.

The version mismatch doesn't tell us which value the field ought to contain. It tells us that the conditions under which we made our previous decision have changed.

One possible implementation is a conditional update. If the target interface supports an expected version, the loader submits the requested field change together with version four. The receiving system compares the expected version with the actual version as part of applying the update. If they don't match, it refuses the request and we can keep the item for review.

A preflight check is useful, but it is not the same guarantee. Imagine that the loader reads the record, confirms that it is still at version four, and prepares its request. A second application changes the record one second later. Without an enforced condition at the point of the write, our loader can still overwrite that update.

The main constraint is whether the receiving system can enforce the condition at the point of change. If it cannot, I would discuss with the system owner what mechanism can actually prevent conflicts. A controlled change window might be appropriate if it can be enforced. An email asking everybody not to edit the data doesn't provide the same protection.

There is also a trade-off when checking versions. An edit to an unrelated field might change the version of the whole record, resulting in a conflict even though the delivery field itself is unchanged. I'd start with the safer rule for data that has significant business consequences and measure how many conflicts require unnecessary review. If the system can reliably protect a smaller business scope, that may be worth considering.

In the practice accompanying this lesson, we can make a small set of cases before we use a large file. North has a supported missing value. South uses a default and doesn't need a change. An ambiguous mapping shouldn't produce an automatic proposal. And a reviewed North record that changed while waiting should be held instead of overwritten.

After the loader finishes, compare accepted changes and conflicts with what we can observe in the target system. Here we face a different question from the one we asked during approval.

The loader sends the approved change, but the connection breaks before it receives a response. When the steward opens the customer record, the value is Scheduled. Has the correction succeeded? Maybe. Another data steward could have independently entered the same value. A matching value is evidence about the current state, not about who changed it.

There is a useful way to separate these questions. Before sending the update, assign it a unique operation reference. The system that owns the update must keep a trustworthy result linked to that reference and the exact approved action. If the update commits, the owner should be able to identify the committed version. If it refuses because the record has changed, we need that result too. Where the architecture allows it, record the committed update and its execution receipt in the same transaction. That avoids a gap where the data changes but the evidence of the change is lost. A client log showing that a request was sent is not such a receipt.

Come back to North. The original approval was for version four. Our example system moves the record to version five when the update succeeds. The steward now has an operation receipt saying that Scheduled was written at version five. A new read shows Pickup at version six. That is not evidence that the original update failed. The receipt tells us the update succeeded; the later observation tells him the value is different now. It might be a legitimate subsequent business decision.

A reconciliation report needs room for both facts. I would not put this row back into the upload simply because it no longer matches the original spreadsheet. That could undo the later decision. Nor would I mark the row as currently matching the proposed value just because the original execution receipt says it succeeded. Keep the original execution result and the current observation separate.

If the receipt is missing, the operation remains unresolved. Ask the execution owner for its result, or use the documented recovery path where the same operation can safely be checked or retried. Don't generate a new operation identifier to make the uncertainty disappear. If the interface cannot provide trustworthy execution evidence, the report should say exactly that. No language model can infer the missing history from a green cell.

The principle works beyond a migration. Whenever an assistant proposes a business action, it is worth separating permission to perform that action, proof that it happened, and the facts that are true now. The system may have three different answers. An architect should be able to explain each one.

So when you look at the next large reconciliation spreadsheet, choose one change and follow its complete story. Which business record does it belong to? Why is the proposed value right? Which version did a reviewer approve, and can the receiving system enforce that condition? If you can explain those questions for one cell, you have a much better basis for designing a safe correction of ten thousand.

---

**After listening**

<h2 id="speak-it-through">Speak it through</h2>

Close the article and take about a minute to answer aloud in English. A reviewer approves a change to a blank North delivery rule at version four. Someone enters Pickup and then clears it. In about a minute, explain why the loader still refuses the old approval, and why the South row is a separate decision.

<details>
<summary>What to listen for in your answer</summary>
<p>Show the same customer and area, the active rule and the exact approved edit. Leave South alone if its default is valid. The target tests the version during the write. Blank at version six is not the same approval context as blank at version four, so the loader records a conflict and asks for review.</p>
</details>

**Problem and context.** A blank target cell can look like a request to copy the source value. First confirm the record and organizational context match. If you cannot prove the match, keep the item in review rather than proposing a correction.

In [How Agents Cut Hour-Long Data Checks to 5 Minutes](https://aietalks.com/talks/how-agents-cut-hour-long-data-checks-to-5-minutes), Amol Kapoor and Clifford Ressel (Nori Agentic) describe an AI-assisted review process for financial master data. Their reported time reduction is a case study, not a generic productivity forecast.

## Distinguish three data operations

**Detect:** find missing or conflicting values.

**Recommend:** use approved documents, mappings and business rules to explain a proposed correction.

**Apply:** execute a validated, authorized update only after the required approval and preflight controls.

Many migration utilities combine the first and third steps and skip the second. That creates fast bad updates.

## The evidence package for one cell

~~~json
{
  "record": "SYN-CUSTOMER-014",
  "field": "delivery_rule",
  "source_value": "A",
  "target_value": "",
  "proposed_value": "A",
  "change_type": "UPDATE",
  "rule_id": "SYN-RULE-07",
  "source_ref": "synthetic-extract-v2-row-14",
  "evidence_status": "review_required",
  "decision_owner": "master_data_owner",
  "write_performed": false
}
~~~

This is a **practice review contract**, not a SAP API. Preserve enough identity to find the field while minimizing private data in logs.

The key is an **explainable recommendation**: "Target is blank, source is A, rule v2 permits the value for this segment; source extraction was observed at time T." Avoid "AI says A is correct." If business exceptions exist, they should be represented as separate rules or review states.

<span id="the-value-changed-while-the-spreadsheet-was-open"></span>

### Try the write in a local database

Use Python 3.10 or later and its built-in [SQLite module](https://docs.python.org/3/library/sqlite3.html). No model, SAP instance, account or network connection is needed. Save the example as `cell_review.py` and run `python3 cell_review.py`.

Read the program as four parts: match the source, check the rule, compare the exact reviewed proposal against the approval, and let the database enforce the version at write time. The in-memory approval represents a trusted application record; the program does not implement authentication. North and South are assumed to be correctly mapped already. For a live interface, check that every writer updates the version, that the target enforces the condition, and that you can distinguish a conflict from an unknown result after a timeout. HTTP APIs may support an entity tag with [If-Match](https://www.rfc-editor.org/rfc/rfc9110.html#name-if-match); verify the contract for the exact endpoint. SQLite [UPDATE](https://sqlite.org/lang_update.html) is the stand-in here.

~~~python
from dataclasses import dataclass, replace
import sqlite3


@dataclass(frozen=True)
class Proposal:
    customer: str = "C-204"
    area: str = "North"
    field: str = "delivery_rule"
    old: str | None = None
    version: int = 4
    new: str = "Scheduled"
    rule: str = "delivery-v2"
    source_ref: str = "old-export:14"
    target_ref: str = "new-export:39"


def prepare(proposal, source_rows, rule):
    matches = [
        row for row in source_rows
        if row[:2] == (proposal.customer, proposal.area)
    ]
    if rule == (proposal.rule, proposal.area, "optional"):
        return "UNCHANGED"
    if len(matches) != 1:
        return "REVIEW_SOURCE"
    if (rule != (proposal.rule, proposal.area, "required")
            or matches[0][2:] != (proposal.new, proposal.source_ref)):
        return "REVIEW_RULE_OR_VALUE"
    if proposal.old == proposal.new:
        return "UNCHANGED"
    return "RECOMMEND"


def apply(db, proposal, approved, preparation):
    if preparation != "RECOMMEND":
        return preparation
    if proposal.field != "delivery_rule" or proposal != approved:
        return "REVIEW_APPROVAL"
    with db:
        result = db.execute(
            """UPDATE customers
               SET delivery_rule = ?, version = version + 1
               WHERE customer = ? AND area = ?
                 AND delivery_rule IS ? AND version = ?""",
            (proposal.new, proposal.customer, proposal.area,
             proposal.old, proposal.version),
        )
        if result.rowcount == 0:
            return "CONFLICT"
        assert result.rowcount == 1
    return "APPLIED"


def state(db, area):
    return db.execute(
        "SELECT delivery_rule, version FROM customers WHERE area = ?",
        (area,),
    ).fetchone()


def fixture():
    db = sqlite3.connect(":memory:")
    db.executescript("""
        CREATE TABLE customers (
            customer TEXT NOT NULL, area TEXT NOT NULL,
            delivery_rule TEXT, version INTEGER NOT NULL,
            PRIMARY KEY (customer, area)
        );
        INSERT INTO customers VALUES ('C-204', 'North', NULL, 4);
        INSERT INTO customers VALUES ('C-204', 'South', NULL, 4);
    """)
    return db


p = Proposal()
north = [("C-204", "North", "Scheduled", "old-export:14")]
required = ("delivery-v2", "North", "required")
ready = prepare(p, north, required)

assert prepare(replace(p, area="South"), north, required) == "REVIEW_SOURCE"
optional = ("delivery-v2", "South", "optional")
assert prepare(replace(p, area="South"), north, optional) == "UNCHANGED"
assert prepare(p, north, None) == "REVIEW_RULE_OR_VALUE"
assert prepare(p, north * 2, required) == "REVIEW_SOURCE"

db = fixture()
assert apply(db, p, None, ready) == "REVIEW_APPROVAL"
assert apply(db, replace(p, new="Pickup"), p, ready) == "REVIEW_APPROVAL"
assert apply(db, p, p, ready) == "APPLIED"
assert state(db, "North") == ("Scheduled", 5)
assert state(db, "South") == (None, 4)
assert apply(db, p, p, ready) == "CONFLICT"

db = fixture()
with db:
    db.execute("UPDATE customers SET delivery_rule = 'Pickup', version = 5 "
               "WHERE area = 'North'")
assert apply(db, p, p, ready) == "CONFLICT"
assert state(db, "North") == ("Pickup", 5)
with db:
    db.execute("UPDATE customers SET delivery_rule = NULL, version = 6 "
               "WHERE area = 'North'")
assert apply(db, p, p, ready) == "CONFLICT"
assert state(db, "North") == (None, 6)
print("14 checks passed.")
~~~

**Expected result:** only the unchanged, approved North snapshot accepts the edit. South remains blank; the second attempt does not change the record again. Even when North returns to blank, the earlier approval cannot be used at version six. To see what the version check adds, remove `AND version = ?` **and** its matching parameter in a spare copy. The earlier “Pickup” conflict still holds, but the returned-to-blank case must fail its assertion. In an application, save `APPLIED`, `CONFLICT` and pending review outcomes in a durable ledger. The local example checks behavior, not a production audit mechanism or a live integration.

### Reconcile the original decision and the latest observation

The previous exercise protects the write. This one starts after an uncertain response. Read trusted execution receipts separately from observed record values. An operation reference identifies one exact approved change, including record, field, previous version and value, new value, and approval. In this small read-only fixture, a successful update increments the version by exactly one. Real SAP interfaces may use opaque entity tags or different version rules; verify those contracts rather than assuming the arithmetic applies. A later record version can result from a different field change. A matching value at that version is not proof that no intervening edits occurred.

Save as `reconcile_cell.py` and run `python3 reconcile_cell.py`. The dataset is synthetic; it assumes trusted receipts delivered by the execution owner. It neither authenticates receipts nor creates them, sends updates, or implements recovery. For a local database that owns both kinds of records, see the [SQLite transaction guarantees](https://www.sqlite.org/transactional.html); for an external system, confirm that it actually exposes a suitable result and version contract.

~~~python
from dataclasses import dataclass, replace


@dataclass(frozen=True)
class Change:
    operation: str = "change-71"
    customer: str = "C-204"
    area: str = "North"
    field: str = "delivery_rule"
    old: str | None = None
    version: int = 4
    new: str = "Scheduled"
    approval: str = "approval-23"


@dataclass(frozen=True)
class Receipt:
    change: Change
    outcome: str = "APPLIED"
    committed_version: int | None = 5


@dataclass(frozen=True)
class Observation:
    customer: str = "C-204"
    area: str = "North"
    field: str = "delivery_rule"
    value: str | None = "Scheduled"
    version: int = 5


def reconcile(change, receipts, observed):
    # Input receipts come from the trusted execution owner,
    # not from the review workbook or an LLM.
    matching = [r for r in receipts
                if r.change.operation == change.operation]
    if not matching:
        return "UNKNOWN_EXECUTION"
    if len(matching) != 1 or matching[0].change != change:
        return "REVIEW_RECEIPT"
    receipt = matching[0]
    if receipt.outcome == "CONFLICT":
        return ("NOT_APPLIED_CONFLICT" if receipt.committed_version is None
                else "REVIEW_RECEIPT")
    # This practice schema increments the row version by exactly one.
    if (receipt.outcome != "APPLIED"
            or type(receipt.committed_version) is not int
            or receipt.committed_version != change.version + 1):
        return "REVIEW_RECEIPT"
    if observed is None:
        return "APPLIED_CURRENT_UNKNOWN"
    if ((observed.customer, observed.area, observed.field)
            != (change.customer, change.area, change.field)
            or type(observed.version) is not int
            or observed.version < receipt.committed_version):
        return "REVIEW_OBSERVATION"
    if observed.version == receipt.committed_version:
        if observed.value != change.new:
            return "REVIEW_OBSERVATION"
        return "APPLIED_CURRENT"
    return ("APPLIED_LATER_VERSION_SAME_VALUE"
            if observed.value == change.new
            else "APPLIED_LATER_VERSION_DIFFERENT_VALUE")


c = Change()
r = Receipt(c)
o = Observation()
other = Receipt(replace(c, operation="change-72"))
cases = [
    ("current", [r], o, "APPLIED_CURRENT"),
    ("no receipt, matching value", [], o, "UNKNOWN_EXECUTION"),
    ("no receipt, different value", [], replace(o, value="Pickup"), "UNKNOWN_EXECUTION"),
    ("wrong operation", [other], o, "UNKNOWN_EXECUTION"),
    ("correct plus unrelated", [other, r], o, "APPLIED_CURRENT"),
    ("duplicate", [r, r], o, "REVIEW_RECEIPT"),
    ("conflicting duplicate", [r, replace(r, outcome="CONFLICT",
      committed_version=None)], o, "REVIEW_RECEIPT"),
    ("wrong area", [Receipt(replace(c, area="South"))], o, "REVIEW_RECEIPT"),
    ("wrong customer", [Receipt(replace(c, customer="C-205"))], o, "REVIEW_RECEIPT"),
    ("wrong field", [Receipt(replace(c, field="note"))], o, "REVIEW_RECEIPT"),
    ("wrong approval", [Receipt(replace(c, approval="approval-99"))], o, "REVIEW_RECEIPT"),
    ("wrong old value", [Receipt(replace(c, old="Pickup"))], o, "REVIEW_RECEIPT"),
    ("wrong new value", [Receipt(replace(c, new="Pickup"))], o, "REVIEW_RECEIPT"),
    ("wrong expected version", [Receipt(replace(c, version=3))], o, "REVIEW_RECEIPT"),
    ("wrong commit version", [replace(r, committed_version=6)], o, "REVIEW_RECEIPT"),
    ("missing commit version", [replace(r, committed_version=None)], o, "REVIEW_RECEIPT"),
    ("bad commit type", [replace(r, committed_version=5.0)], o, "REVIEW_RECEIPT"),
    ("unrecognised result", [replace(r, outcome="QUEUED")], o, "REVIEW_RECEIPT"),
    ("conflict with misleading value", [replace(r, outcome="CONFLICT",
      committed_version=None)], o, "NOT_APPLIED_CONFLICT"),
    ("conflict with commit version", [replace(r, outcome="CONFLICT")], o, "REVIEW_RECEIPT"),
    ("missing read", [r], None, "APPLIED_CURRENT_UNKNOWN"),
    ("stale replica", [r], replace(o, version=4), "REVIEW_OBSERVATION"),
    ("wrong read customer", [r], replace(o, customer="C-205"), "REVIEW_OBSERVATION"),
    ("wrong read area", [r], replace(o, area="South"), "REVIEW_OBSERVATION"),
    ("wrong read field", [r], replace(o, field="note"), "REVIEW_OBSERVATION"),
    ("bad read version type", [r], replace(o, version=5.0), "REVIEW_OBSERVATION"),
    ("same version wrong value", [r], replace(o, value="Pickup"), "REVIEW_OBSERVATION"),
    ("later still Scheduled", [r], replace(o, version=6), "APPLIED_LATER_VERSION_SAME_VALUE"),
    ("later Pickup", [r], replace(o, version=6, value="Pickup"),
     "APPLIED_LATER_VERSION_DIFFERENT_VALUE"),
    ("later blank", [r], replace(o, version=7, value=None),
     "APPLIED_LATER_VERSION_DIFFERENT_VALUE"),
]
for name, receipts, current, expected in cases:
    actual = reconcile(c, receipts, current)
    assert actual == expected, (name, actual, expected)
print(f"{len(cases)} reconciliation cases passed.")
~~~

**Expected result:** 30 cases pass. With no matching receipt, both a matching and a different current value leave the original execution unknown. A verified version-five receipt and version-six Pickup show a completed operation followed by a different current value. Do not treat a version-six Scheduled as proof there were no intervening edits. Conflicting receipt evidence and inconsistent reads require investigation, not another write. No SAP or model request is made. For a real batch, preserve the independent roster of expected operations, give each one an outcome, and count unresolved items alongside completed changes.

## Which changes are safe to automate?

| Change | Reasonable default |
| --- | --- |
| Exact whitespace normalization with approved contract | Deterministic update after standard checks |
| Blank target and authoritative source, rule unambiguous | Controlled candidate; automate only if explicitly authorized |
| Conflicting source systems | Human review |
| Different meaning by sales area / customer category | Business rule and segment evaluation first |
| Deletion of a dependent object | Protected human decision with downstream dependency checks |
| Unknown source or outdated mapping | Stop; request evidence |

Do not use the LLM to decide exact equality, file format, mapping precedence or legal deletion. That belongs to deterministic logic and configured governance.

## Build a practical review workbook

Create a practice extract with 100 records, five fields, an authoritative source column and an exception rule table. Produce two outputs:

1. **Review ledger:** record, field, old, proposed, reason, evidence, risk, owner and decision.
2. **Upload template:** exact approved target format, built **only from approved updates**.

Highlight changed cells for the reviewer, but don't encode change meaning only with color. Use an explicit Insert/Update/Delete column. A separate rejected or unresolved list prevents ambiguous data from quietly disappearing.

Run three checks before calling the process complete: source/target identity matching, exact upload template structure and downstream verification after controlled execution.

Before increasing volume, check your three cases against both exports. The unsupported row must remain visible in the review ledger and absent from the upload. Then rerun after changing the target value between approval and apply: the conditional write must preserve the new value and report a conflict.

**Architect question:** Can the AI recommend changing 15,000 cells if only 500 have source-backed evidence? How would you make the remaining 14,500 visible and safe?

Related: [Data Quality Atlas](/atlas/data-quality/) · [Reusable Data Procedures](/reusable-data-procedures/) · [Talk transcript](https://ainotes.us/summary/how-agents-cut-hour-long-data-checks-to-5-minutes-amol-kapoor-clifford-ressel).

**Remember:** A difference opens a case. Evidence makes a proposal. Approval lets it move.

**Source boundary:** Nori Agentic's production description and time savings are speaker-reported. The SAP workbook is a practice design.

*Agent-reviewed educational interpretation; SAP cases are for practice. Speaker reports are not independent findings.*

## Update log

<ul class="ai-lesson-log" role="list" aria-labelledby="update-log">
  <li><time datetime="2026-12-30">2026-12-30</time><span>Clarified the comparison program, LLM, review application and loader responsibilities before the business case, and used professional roles throughout the narration.</span></li>
  <li><time datetime="2026-12-29">2026-12-29</time><span>Separated the original execution receipt from the current observed value; added a reproducible reconciliation exercise for unknown outcomes, conflicts and later record versions.</span></li>
  <li><time datetime="2026-12-24">2026-12-24</time><span>Reworked the read-aloud narrative for the solo episode; retained the practical lesson and stable URL. <a href="https://github.com/dkharlanau/dkharlanau.github.io/pull/740">Publication record</a>.</span></li>
  <li><time datetime="2026-12-19">2026-12-19</time><span>Rebuilt the spoken lesson around one approved field change and added a runnable SQLite exercise that rejects stale approval even when the old value returns.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Expanded the spoken lesson with a mismatched sales area, a reviewer’s evidence ledger and a target value changed after approval.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Added an English speaking exercise with a new decision to explain and a self-check.</span></li>
  <li><time datetime="2026-12-17">2026-12-17</time> <span>Added a sales-area mismatch to show when a proposed data change belongs in review rather than an upload.</span></li>
</ul>
