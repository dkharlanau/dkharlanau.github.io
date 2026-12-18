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
last_modified_at: 2026-12-17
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

**Make every proposed data change small enough to defend.** A difference tells you where to look. It doesn't tell you which value is right, who may change it, or whether the target still looks the way it did when somebody reviewed it.

## One customer, two different places to sell

Imagine a data steward named Alex preparing customer records for a new system. The review sheet shows a blank delivery rule on one row and a value of A in the old export. A suggested fix appears: copy A. It looks tidy, and both rows have the same customer number. But the source export gives A for one sales area, while the empty cell belongs to another. The customer is the same; the rule may not be.

Start by deciding what makes this row the same business record in both systems. For this lesson, the customer and the sales area both matter. If the identifiers changed during the migration, keep the approved mapping that tells you which old reference corresponds to which new one. If the mapping is missing or two source rows fit, keep the item open for review. Choosing whichever row comes first would give you a value. It wouldn't tell you that the value belongs there.

I'd check separately whether blank is even wrong. Sometimes a field is optional for this part of the business. Sometimes a blank means another setting supplies the default. Before preparing a change, ask for the rule that says what should happen in this sales area. A trustworthy source row plus a clear rule can support a recommendation. Neither can replace the other.

## Build a review sheet someone can disagree with

I'd use a read-only comparison first. For each difference, show the business record, the field, the old and current values, the proposed value and a reference to the rule. Keep the two export references so Alex can find the relevant evidence. Add a reason short enough to read in a review: “The target is blank. The approved source and target rows refer to the same sales area. Rule seven requires A under this condition.” For another row, the useful reason might be “No matching sales-area record. Do not include this row in the upload.”

That second row should not vanish when we create the approved file. Put it in the review ledger with an owner and an open question. Otherwise you can report that all rows in the upload passed while quietly losing a large part of the work. I would keep approved rows, rows that need more evidence and rows that should stay unchanged easy to count separately.

A language model can help explain a complicated difference or point a reviewer to a policy passage. I would leave exact matching, equality and the shape of the upload to code. A model describing why A looks plausible is not enough to turn the recommendation into a write. The person who owns the decision has to be able to find the same evidence without trusting the explanation.

## The blank you approved is no longer blank

Suppose Alex approves A at noon. Three minutes later another colleague enters B in the target. When the loader handles the file, it sees a valid approval. It can still do the wrong thing if it treats approval as an instruction to write regardless of what happened since.

I would make the expected old value part of the update. If the target interface supports a version check, keep that version with the approved row. If it supports a conditional write, make the target system check the approved version or expected value as part of the update. Where a version is available, use it to spot changes that a value comparison alone would miss. A read followed by a separate unconditional write still leaves time for another change in between. If we can't enforce the condition through the interface, don't pretend the review sheet solved the race. Agree a controlled change window or leave the item for manual review.

Test three rows before testing a large file. Let one match and have a clear rule. Give one the wrong sales area. For the third, change the target after approval and check that B survives. I would ask the reviewer to explain what happened to all three, not only to the row that made it into the upload.

The line I'd keep is **match the record, prove the rule, protect the current value.** If you can't show those three things for a change, make it visible for review instead of making the spreadsheet look complete.

---

**After listening**

<h2 id="speak-it-through">Speak it through</h2>

Close the article and take about a minute to answer aloud in English. A reviewer approves replacing a blank delivery rule with A. Before the upload, someone enters B. Explain what to show before approval and what the loader should do now.

<details>
<summary>What to listen for in your answer</summary>
<p>Match the customer and sales area, show source, expected current value, proposed value and the governing rule. Just before applying the change, compare the target to what was approved. Keep B and report a conflict instead of overwriting newer work.</p>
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

### The value changed while the spreadsheet was open

Suppose the steward approves A for row 14 at noon. At 12:03 another team enters B in the target. At 12:05 the loader reaches row 14. The recommendation still has every required signature.

I would make the expected old value part of the write condition. The target must still be blank at the moment of the update. If the target supports conditional writes, test that B survives and that the reviewer gets a conflict with a fresh reference. A read followed by an unconditional write leaves another interval in which B can be lost. Without a conditional operation I would agree a controlled update window with the owner.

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

Before increasing volume, check your three cases against both exports. The unsupported row must remain visible in the review ledger and absent from the upload. Then rerun after changing the target value between approval and apply: the validated upload must preserve the new value rather than silently overriding it.

**Architect question:** Can the AI recommend changing 15,000 cells if only 500 have source-backed evidence? How would you make the remaining 14,500 visible and safe?

Related: [Data Quality Atlas](/atlas/data-quality/) · [Reusable Data Procedures](/reusable-data-procedures/) · [Talk transcript](https://ainotes.us/summary/how-agents-cut-hour-long-data-checks-to-5-minutes-amol-kapoor-clifford-ressel).

**Remember:** A difference opens a case. Evidence makes a proposal. Approval lets it move.

**Source boundary:** Nori Agentic's production description and time savings are speaker-reported. The SAP workbook is a practice design.

*Agent-reviewed educational interpretation; SAP cases are for practice. Speaker reports are not independent findings.*

## Update log

<ul class="ai-lesson-log" role="list" aria-labelledby="update-log">
  <li><time datetime="2026-12-18">2026-12-18</time><span>Expanded the spoken lesson with a mismatched sales area, a reviewer’s evidence ledger and a target value changed after approval.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Added an English speaking exercise with a new decision to explain and a self-check.</span></li>
  <li><time datetime="2026-12-17">2026-12-17</time> <span>Added a sales-area mismatch to show when a proposed data change belongs in review rather than an upload.</span></li>
</ul>
