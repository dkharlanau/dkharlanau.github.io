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
last_modified_at: 2026-12-19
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

**Principle: Approve a specific change, then let the system check that the approval still applies.** A comparison can show you a difference. It cannot tell you, on its own, what the value should be or whether it is still safe to write it.

## One customer, two different places to sell

Picture a wholesaler moving customer data into a new order system. Alex, the data steward, opens a review sheet. One cell is blank. The old export shows “Scheduled” for the same customer. A note suggests filling the blank. It is an easy change to agree with until you look at one more column.

The old row is for North. The new row is for South. In this example, North and South are sales areas: parts of the business that can serve the same customer under different rules. North books delivery slots ahead of time; South can use its local default. If Alex copies the North value to South, the new system may start asking for a delivery slot where none was needed. Both rows have the right customer number. The proposed change still targets the wrong business record.

That is the first question I would ask: what makes these two rows the same record? Here, the answer is the customer together with the sales area. If either identifier was renamed during migration, use the approved mapping between the old and new identifiers. If two source rows fit, record the ambiguity instead of picking the first. And even if the row matches, ask a different question: does the rule apply? A blank can mean “use the default.” It is not automatically an error.

## Build a review sheet someone can disagree with

Now follow one change that does belong in the review. The new North row is blank. The old North row says “Scheduled,” and the active rule says this setting must be explicit for North. The comparison program can check the two record keys, flag the difference and attach references to both extracts. The proposed change can then say: “For customer C-204 in North, set the delivery rule from blank to Scheduled. Here is the two-row match, and here is the rule that applies.” The South item stays in the ledger as “leave unchanged.” If its rule cannot be verified, it stays open with a question instead. Neither item disappears just because it does not belong in an upload.

Where does the AI fit? A large language model, or LLM, can turn those references into a readable explanation or point Alex to a passage in a long policy. I would start without one if the rules are already in a small table. A database join does not need help deciding whether North equals South. If a workflow does call a model, the application gives it only the permitted material it needs to explain the proposal. The model returns text and source references, not permission to edit the master record. The reviewer can open those references without asking the model to explain itself again.

The review step records exactly what Alex approves: the customer and area, the field, the proposed value and the version the target had when Alex looked at it. A version is a marker for a particular state of the record. In the practice exercise, it is a number that increases with each edit. I would also keep the rule version and evidence references with the proposal. Otherwise, someone opening the ledger next month might find a revised rule and assume it was the one used for this decision.

## The blank you approved is no longer blank

Take a moment to predict what the loader should do next. Alex approves the North change at noon, when the row is at version four. At three past noon, another steward enters “Pickup.” At five past noon, the loader runs. The approval is real. Is the write still appropriate?

No. Writing “Scheduled” now would erase someone else's later decision. But there is a more revealing case. Suppose the steward enters “Pickup,” then clears it again while checking an exception. The field looks blank again, but the row is now at version six. A check that compares only the old value would let the write through. A version check tells us that the record Alex reviewed is no longer the one we have. It does not tell us which value is correct. It tells us to stop and ask.

The key detail is where that check runs. The loader is the service that receives approved proposals and asks the target to apply them. It cannot protect the target by reading a version, checking it locally, and then issuing an unconditional write. A second edit could arrive after its read. The target needs to check the expected version as part of the write itself. If the condition does not match, nothing changes and the loader records a conflict. If the interface offers no reliable way to make that check, I would keep the item in review or agree on a change window that actually prevents conflicting writes.

There is a trade-off here. With a version for the entire row, even an unrelated edit can send the proposal back for review. That is reasonable for an important field if you cannot tell which changes matter. It can be too expensive for trivial cleanups. Start with strict checks for changes with real business consequences. Measure how often they lead to unnecessary review before trying a narrower check.

The question I would keep next to the upload button is: **Right row? Right rule? Still the same state?** A difference starts the review. Evidence and approval explain the decision. The target makes sure the record is still in the state we reviewed.

---

**After listening**

<h2 id="speak-it-through">Speak it through</h2>

Close the article and take about a minute to answer aloud in English. Alex approves a change to a blank North delivery rule at version four. Someone enters Pickup and then clears it. In about a minute, explain why the loader still refuses the old approval, and why the South row is a separate decision.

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
  <li><time datetime="2026-12-19">2026-12-19</time><span>Rebuilt the spoken lesson around one approved field change and added a runnable SQLite exercise that rejects stale approval even when the old value returns.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Expanded the spoken lesson with a mismatched sales area, a reviewer’s evidence ledger and a target value changed after approval.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Added an English speaking exercise with a new decision to explain and a self-check.</span></li>
  <li><time datetime="2026-12-17">2026-12-17</time> <span>Added a sales-area mismatch to show when a proposed data change belongs in review rather than an upload.</span></li>
</ul>
