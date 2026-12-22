---
layout: default
title: "When the Record Is Not Enough"
description: "Write an evidence contract for an AI-assisted packing decision. Test what happens when a record is current, stale, missing or attached to the wrong order."
permalink: /labs/ai-ready/engineering/when-the-record-is-not-enough/
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_reviewed: 2026-12-22
review_method: "Editorial review and local replay of published practice fixtures; Checked W3C PROV-O and USGS decision analysis; locally replayed observation origins and optional capacity lookups. No production results or external validation."
evidence_review_mode: selective_or_heuristic
primary_topic: ai-architecture
search_intent: "AI engineering evidence contract data freshness and business decisions"
last_modified_at: 2026-12-22
hide_global_cta: true
career_impact: mapped
career_skills: [ai-data-governance, ai-retrieval, ai-evaluation]
tags: [engineering, data-quality, ai-evaluation, architecture]
# ai-discovery-managed:start
structured_data:
  type: TechArticle
primary_topic: "ai-architecture"
ai_sidecar: "/ai/pages/labs--ai-ready--engineering--when-the-record-is-not-enough.json"
semantic_links:
  - type: "same_domain"
    title: "Give the Pilot a Stop Rule"
    url: "/labs/ai-ready/engineering/give-the-pilot-a-stop-rule/"
  - type: "same_domain"
    title: "What Does the System Mean by Ready?"
    url: "/labs/ai-ready/engineering/what-does-the-system-mean-by-ready/"
  - type: "same_domain"
    title: "What Should Drive the Next Change?"
    url: "/labs/ai-ready/engineering/what-should-drive-the-next-change/"
  - type: "parent_context"
    title: "AI engineering and architecture"
    url: "/labs/ai-ready/"
  - type: "same_domain"
    title: "AI Engineering for Consultants and Systems Analysts"
    url: "/labs/ai-ready/engineering-course/"
  - type: "same_domain"
    title: "AI Engineering 04–06 · Does the receiving desk need an agent?"
    url: "/labs/ai-ready/engineering-course/connected-systems/"
# ai-discovery-managed:end
---
<nav class="breadcrumbs" aria-label="Breadcrumb"><ol><li><a href="/learn/">Learn</a></li><li><a href="/labs/ai-ready/video-lessons/">AI Engineering</a></li><li aria-current="page">Module 2 workshop</li></ol></nav>

# When the Record Is Not Enough

**Before an assistant uses a record to make a recommendation, decide what that record is allowed to prove.** Finding the right number is not enough. You need to know what it counts, which order it belongs to, and whether it is still current.

Picture two boxes on a table at a parcel shop. One has your name on it. The other is going across town. If you ask whether your parcel is ready, “there are two boxes on the table” is a true answer to a different question. The same mistake is easy to make in a warehouse system. Ten filters on the shelf are not ten filters reserved for your order.

Now suppose the assistant finds a reservation for your order. It says ten, and you need ten. The last check was sixteen minutes ago. In this exercise the workshop team has agreed to use a reservation no more than fifteen minutes old. The assistant can tell you what it found, but it cannot say the order is ready under that rule. That limit is a choice for the exercise. In a real workflow I'd ask how quickly stock can be reassigned, who owns the reservation data, and whether a printed label might lead someone to act on an old result.

There's another difference worth making. If a fresh reservation shows zero, we know why the order has to wait. If the lookup times out, we do not know how many filters are reserved. Both cases stop a ready answer, but one calls for more stock and the other calls for a reliable read.

The three words I'd keep are **source, scope, time**. Who owns the record? What exact order and quantity does it cover? When was it current? A model can help turn a messy request into a clear question. This check should still run in ordinary code. To see why, try giving the code the right quantity from the wrong order.

---

## After listening: write the evidence contract

**Problem.** A valid quantity can be attached to the wrong order. A system that checks only the quantity can recommend starting work on an order that has no confirmed reservation.

**Scope and constraints.** The system reads saved records only. The order supplies the requested quantity; the reservation must cover the same order and satisfy the freshness rule. A shelf count cannot take either record's place. Even a passing result does not post stock, send a warehouse command or approve release.

1. Download the practice files from the [packing replay lab](/labs/ai-ready/video-lessons/#practical-lab-replay-a-packing-decision). Before opening the answer key, write a rule for a current shortage, a stale reservation, and a denied read.
2. Run the three cases below. Then run `--verify` to compare decisions, reasons and observed checks with the answer key. A ready answer is not justified by a reservation for a different order, even when the quantities match.
3. Copy the records file before you edit it. Change only the stale case's age to fifteen. Predict the decision, then run it. Now change that same reservation's order reference, not its quantity. Predict again. Explain which check changes the result each time.

~~~bash
python3 packing_replay.py --case shortage
python3 packing_replay.py --case stale
python3 packing_replay.py --case denied
python3 packing_replay.py --verify
~~~

**Check your reasoning.** A current shortfall is a known shortage. The stale or denied read cannot justify ready. Fifteen minutes is inside this exercise's limit; a mismatched order stays unverified. If the age cannot be established in a real system, ask for a fresh read rather than estimating it from when the reply appeared.

**Design notes.** Keep source references and the decision reason in the application output so a reviewer can check them against the original record. The [NIST Generative AI Profile](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf) provides broader guidance on measuring and managing generative AI risk. The example above is a local decision exercise, not evidence about SAP configuration or model accuracy.

## From PDF to evidence: keep the line with the number

**Keep the part of the document that proves what a value means.** An assistant can read every digit correctly and still give the wrong answer. The mistake might be which row the number came from, which unit it uses, or what the column actually describes.

A warehouse planner opens a packing slip for order P42. At the bottom it says the shipment contains one hundred and twenty units. On line seven, the quantity for filter F14 is twelve pieces. A colleague asks how many F14 filters the supplier says it shipped. If the assistant replies one hundred and twenty, telling it to read more carefully is not much help. Both numbers are printed clearly. We need the system to keep the row and the column attached to the value.

I would first find out how the supplier sends these documents. If there is a structured feed with a stable line reference, I would use that before reading the PDF. If there is only a PDF, I would check whether the text can be selected. A digital PDF often gives you text directly, although a plain text export may put columns in an awkward order. A scan needs optical character recognition, or OCR, to turn an image into letters and numbers. In both cases, use a layout tool if reading the words alone loses the table structure. A model that can inspect images can help interpret a less regular layout, but I would still ask it to point to the source.

Here is the record I want the application to produce. It should say which version of the document it read, which page contains the line, and where a reviewer can see the item, the number and its unit together. A page number is useful, but a page link alone won't distinguish the shipment total from the line quantity. If a tool can give us the area of the page for each part, we can show those parts next to the proposed result.

Change the example a little. The scan still shows twelve, but a fold hides the unit. The last shipment used pieces. This one may use boxes. I would not fill that blank from habit. If the process has an approved way to recover the unit from another record for the same line, use that and record where it came from. Otherwise, send the row for review. And keep the answer within its scope. A packing slip tells us what the supplier says it shipped, not what the warehouse received.

The check I keep in mind is simple: **point to the line, read the unit, name the claim.** If you can't do all three, the result isn't ready to use.

### After listening: test the proposed reading

Explain aloud why a tool that reads “120” correctly can still get the answer wrong. Then say what you would tell the planner if the quantity was visible but the unit was not.

<details>
<summary>Compare your explanation</summary>
<p>The total belongs to the whole shipment. To answer for line seven, keep the item, quantity heading, value and unit together. If the unit is hidden, report that it needs review. Even a clear line records what the supplier reports shipping, not what the warehouse received.</p>
</details>

**Choose a reader before you choose a model.** Use a structured supplier feed if it contains the same line and has an agreed meaning. For a text PDF, try [pypdf text extraction](https://pypdf.readthedocs.io/en/stable/user/extract-text.html) and check how it preserves columns. A selectable text layer can also come from earlier OCR, so don't treat it as proof of accuracy. For an image-only page, use [OCR with position information](https://tesseract-ocr.github.io/tessdoc/Command-Line-Usage.html). If the layout varies enough to justify a layout tool or vision model, use it to propose a reading, not to approve the result. Put the source page and marked region beside the proposal for review. A regex over flattened text may be enough for a fixed template, but not if the export has mixed two columns.

For order P42, the contract asks for the supplier-reported quantity and unit on line seven for F14. The page and region identify the part of this document revision that the proposal relies on. Use one-based page numbers so the person inspecting the original sees the same number. The region IDs below are shortcuts for labelled areas of the page, not coordinates computed by a tool.

Save this as `packing_slip.py` and run `python3 packing_slip.py`. The inputs are pre-labelled observations. We are testing the rule after extraction, not how well a PDF reader or model reads a scan.

~~~python
from dataclasses import dataclass, replace


@dataclass(frozen=True)
class Row:
    revision: str
    page: int
    region: str
    line: int | None
    item: str | None
    quantity: int
    unit: str | None


def check(rows, proposal, claim="supplier_reported_shipped"):
    if claim != "supplier_reported_shipped":
        return "outside scope"
    if proposal.revision != "P42-v2":
        return "reject proposal"

    # This request is for line 7, item F14, on revision P42-v2.
    matches = [
        row for row in rows
        if (row.revision, row.line, row.item) == ("P42-v2", 7, "F14")
    ]
    if len(matches) != 1 or matches[0].unit is None:
        return "needs review"

    row = matches[0]
    cited = (proposal.page, proposal.region) == (row.page, row.region)
    fields_match = (
        proposal.line, proposal.item, proposal.quantity, proposal.unit
    ) == (row.line, row.item, row.quantity, row.unit)
    return "supported" if cited and fields_match else "reject proposal"


line = Row("P42-v2", 1, "quantity-row-7", 7, "F14", 12, "pieces")
total = Row("P42-v2", 1, "shipment-summary", None, None, 120, "units")
other_page = replace(line, page=2, quantity=120)
faded = replace(line, unit=None)

assert check([line, total], line) == "supported"
assert check([line, total], total) == "reject proposal"
assert check([line, total], replace(line, region=total.region)) == "reject proposal"
assert check([line], replace(line, revision="P42-v1")) == "reject proposal"
assert check([faded, total], line) == "needs review"
assert check([line, other_page], line) == "needs review"
assert check([total], line) == "needs review"
assert check([line], line, "warehouse_received") == "outside scope"
print("8 checks passed. The line is supported; the total is not.")
~~~

The main contrast is between a bad proposal and a missing fact. The shipment total is visible but does not answer the question. The hidden unit leaves the answer open. Try bypassing the region check or changing the missing-unit branch to return `supported`; the relevant assertion should fail. The checker also refuses to turn an accurate supplier statement into proof of warehouse receipt.

In a real pilot, label a small set of pages by hand before trying an extractor. Include the same layout with a blurred unit, a repeated row, and a clear row that should pass. Review both types of error: numbers accepted for the wrong field and clear evidence sent for unnecessary review. Keep the document revision and the source region in the result. Avoid copying full documents into general application logs.

## Two screens can show the same observation

**Count where the evidence came from, not how many places display it.** A report, an email and a dashboard can repeat one count. They can help you find it, but they do not make it three observations.

Imagine a warehouse team reconciling a receipt of twelve cartons. The receiving system shows twelve, and a dashboard shows twelve. That looks like agreement until someone checks how the dashboard is built. It imports the receiving system's count. Now suppose a second person counts the same cartons at the same checkpoint without seeing the first count. That observation can tell us something the dashboard cannot. If it says eleven, adding a third copy of the first count won't resolve the difference.

Our practice rule calls for two separately collected counts before closing this disputed receipt. It is not a rule for every receipt. If the process already has one trusted, authoritative scan and there is no dispute, a second count may only add work. For the disputed case, ask which receipt and checkpoint each observation covers, where the count was first captured, and whether the second count was actually made separately. A dashboard name is not an answer to any of those questions.

An LLM can extract the reported quantity from a note or explain why the evidence is incomplete. It should not decide that two counts are independent because they appear in different documents. Keep the observation origin in the ingestion record, where you can verify it against the source or the process that produced it. If that origin is missing, show the record to the reviewer but do not count it as independent confirmation. The [W3C PROV Ontology](https://www.w3.org/TR/prov-o/#description-starting-point-terms) describes how to record that one entity was derived from another. That relationship can reveal copies; it cannot prove that two people counted separately.

### After listening: follow the number back to its origin

Read each row as: display location, receipt, checkpoint, verified observation origin, and carton count. Both counts use the same unit and count the same physical cartons. Treat the observation origins as facts supplied by the exercise, not names assigned by the model. Copy the example into `receipt_evidence.py` and run `python3 receipt_evidence.py`. No AI account, database or warehouse feed is needed.

~~~python
def assess(rows, receipt, checkpoint):
    by_origin = {}
    for _, record, stage, origin, count in rows:
        if (record, stage) != (receipt, checkpoint) or origin is None:
            continue
        by_origin.setdefault(origin, set()).add(count)

    counts = set().union(*by_origin.values())
    if len(counts) > 1:
        return "conflict"
    if len(by_origin) < 2:
        return "needs independent count"
    return "confirmed"


def check(*rows):
    return assess(rows, "R42", "dock-close")


original = ("receive screen", "R42", "dock-close", "count-A", 12)
copy = ("dashboard", "R42", "dock-close", "count-A", 12)
separate = ("manual check", "R42", "dock-close", "count-B", 12)
different = ("manual check", "R42", "dock-close", "count-B", 11)
untraced = ("email", "R42", "dock-close", None, 12)
other_stage = ("recount", "R42", "after-putaway", "count-C", 12)
mismatch = ("dashboard", "R42", "dock-close", "count-A", 11)

assert check(original, copy) == "needs independent count"
assert check(original, separate) == "confirmed"
assert check(original, copy, different) == "conflict"
assert check(original, untraced) == "needs independent count"
assert check(original, other_stage) == "needs independent count"
assert check(original, mismatch) == "conflict"
assert check() == "needs independent count"
print("Seven checks passed: copies do not become independent counts.")
~~~

Before running it, work out why the pair with eleven is a conflict and the pair with a missing origin only needs more evidence. Then try counting display names instead of observation origins. The first case should fail. In a real intake pipeline, follow one value through the receiving system, the reporting copy and the assistant. Check which reference survives each transfer. The code tests how verified origins are used. It does not discover hidden dependencies, check counting accuracy, or prove that a specific warehouse workflow is reliable.

## Look up what can change the decision

**Principle:** Before asking for more data, name the decision that the new evidence could change.

Imagine a dispatcher choosing between two trucks. Every parcel in this example can travel on the standard route. For an urgent order, the dispatcher may recommend the express truck, but only while its loading window is open and there is space on board. If the window has already closed, asking how much space is left will not change the route. The answer may be interesting, but it cannot help with this decision.

Now change the case. The window is open and no one knows whether the truck has space. That is a useful question. If there is room, the express route qualifies. If the truck is full, the standard route is the answer. If the capacity service times out, the assistant still has the standard route to offer. What it cannot say is that the express truck is full. We have a route we can recommend and a faster option we could not verify. Those are different facts.

I would give the assistant a narrow job here. The language model can turn a dispatcher's question into a request for a route recommendation, or explain the result in plain English. Application code checks whether the loading window is still open and whether capacity is worth reading. The transport service provides the current capacity; the model does not infer it from an old message. And an offer of space is not a reservation. If we add booking later, that is a separate step with its own confirmation and current capacity check.

This is a small version of [value of information in decision-making](https://www.usgs.gov/publications/introduction-prediction-and-value-information): better information helps a decision only if it can improve the choice. Start with checks already in hand. If both reads require a call and either result could change the choice, choose the order using the cost of the calls, how often each one rules out the option, and what it would cost to wait. Do not apply this shortcut to mandatory checks or collect less evidence than the policy requires. The question is not “Can we skip validation?” It is “Which question is still open?”

### After listening: decide whether to call the capacity service

Save the code as `choose_next_lookup.py` and run `python3 choose_next_lookup.py`. Before running it, explain why the closed-window case and the timeout both lead to standard delivery but should leave different notes. The call list is part of the test: a correct route is not enough if the application still makes a pointless request.

~~~python
def recommend(urgent, window_open, read_space):
    if not urgent:
        return "standard", "not urgent"
    if not window_open:
        return "standard", "express window closed"
    try:
        has_space = read_space()
    except TimeoutError:
        return "standard", "express capacity unverified"
    if has_space:
        return "express", "space reported, not booked"
    return "standard", "express full"


def replay(urgent, window_open, response):
    calls = []

    def capacity_lookup():
        calls.append("express capacity")
        if response is None:
            raise TimeoutError
        return response

    result = recommend(urgent, window_open, capacity_lookup)
    return result, calls


assert replay(False, True, True) == (("standard", "not urgent"), [])
assert replay(True, False, True) == (("standard", "express window closed"), [])
assert replay(True, True, True) == (
    ("express", "space reported, not booked"), ["express capacity"])
assert replay(True, True, False) == (
    ("standard", "express full"), ["express capacity"])
assert replay(True, True, None) == (
    ("standard", "express capacity unverified"), ["express capacity"])
print("Five checks passed: routes, reasons and call counts match.")
~~~

Try moving the lookup before the two early returns. The route may still look right, but the closed-window case should fail the call-count check. Then treat a timeout as “express full” and check the explanation. In the exercise, urgency and the window are already verified and the standard route is available. If neither route is verified, the fallback must be to check the standard route or ask for review, not to silently promise it. No model, booking or transport service is used.


## Update log

<ul class="ai-lesson-log" role="list" aria-labelledby="update-log">
  <li><time datetime="2026-12-22">2026-12-22</time><span>Added a dispatch exercise on choosing when another lookup could change the recommendation.</span></li>
  <li><time datetime="2026-12-22">2026-12-22</time><span>Added a receipt exercise on telling a copied count from an independent observation.</span></li>
  <li><time datetime="2026-12-19">2026-12-19</time><span>Added a packing-slip walkthrough and a local exercise that checks the exact line, unit, document revision and claim.</span></li>
</ul>

**Next:** [Return to Module 2](/labs/ai-ready/video-lessons/#2-knowledge-retrieval-graphs-and-business-data) or try [Give the Pilot a Stop Rule](/labs/ai-ready/engineering/give-the-pilot-a-stop-rule/).
