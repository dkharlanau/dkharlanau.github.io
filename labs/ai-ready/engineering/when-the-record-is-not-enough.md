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
last_modified_at: 2026-12-25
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

**Before an assistant uses a record to make a recommendation, decide what that record is allowed to prove.** This is the starting point for an evidence contract. It connects a business question to the data needed to answer it, and it gives the application a clear rule for moments when the right information is unavailable.

Imagine a warehouse that prepares replacement filters for service engineers. A customer is waiting for a repair, and an engineer asks an assistant whether order P42 is ready for packing. The order needs ten filters. The assistant looks at a stock report and sees that twelve filters are in the warehouse. It answers yes. At first sight, there seems to be no problem. Twelve is greater than ten. But there is another order for those same filters, and the warehouse has already assigned most of them to that order.

What went wrong? The model may have read the report accurately. The search function may have found the right product. The arithmetic may have been correct. But the data described a different fact from the fact necessary to make the decision. A stock count gives us information about the quantity of a product in a location. It does not necessarily tell us which customer order can use that quantity.

This is a problem I would try to solve before experimenting with a new model. We need to define the business meaning of each piece of evidence and decide which combination of evidence can establish the result.

## Start with what we are allowed to conclude

The phrase “ready for packing” sounds simple, but it can hide several different decisions. Do we mean that enough material is available? Do we mean a warehouse employee has been given permission to start work? Or has the parcel already been physically prepared and labelled?

For our exercise, let's make the meaning deliberately narrow. We want a recommendation that the material allocation for one order line is sufficient for the requested quantity. We are not checking all possible warehouse blocks, authorizing a movement or promising a collection time. A real packing process can involve additional requirements, including quality checks, picking tasks and physical confirmation. We should not suggest that a single inventory check covers all of them.

Imagine we look at the order service. It tells us that order P42, line seven, requires ten pieces of filter F14 at plant A. The allocation service tells us how many pieces are assigned to the same order line at the same plant. These services have different business responsibilities. One establishes the requirement and the other reports the relevant allocation. In this particular design, the recommendation needs both.

In SAP, these distinctions matter as well. A material reservation is not automatically proof that the physical quantity needed for packing is available. SAP describes availability checks for reservations, and the configuration can affect the result and the response when there is insufficient material. I would find out what the actual system provides, rather than assume that a field called reserved quantity means our requirement has been satisfied. The allocation service in our example is assumed to return a verified, effective allocation for the specific requirement. That assumption must be checked before connecting the exercise to a real ERP system.

Now suppose someone sends us a document from the supplier. It says twelve filters were shipped. That is useful information, but it establishes what the supplier reports shipping. It does not establish what the warehouse received, and even proof of receipt would not establish that all twelve filters have been allocated to P42. A single number can describe several stages of a business process. We cannot move it from one stage to another just because the value seems plausible.

## What belongs in the evidence contract?

A normal interface contract defines what a service expects and returns. It can say that a quantity must be a number and that an order reference must be present. An evidence contract asks a more specific question: what does this information allow us to conclude, under what conditions?

I would specify the authority, the business scope, the meaning of the quantity and the time at which it was valid. For our example, that means an approved allocation record for one order, line, product and plant, referring to the relevant revision of the requirement. It must describe an effective allocation, in a known unit of measure, rather than expected stock or a request to reserve material. The application also needs to know when the allocation was observed.

Why include the line number? Perhaps the order contains two lines for the same filter. The first line has ten pieces and the second line has two. If we find an allocation for the second line and combine it with information about the first one, our conclusion could be wrong even though the order number and product are correct. The same problem occurs when one record describes plant A and another describes plant B. Data can pass every format check and still refer to a different business object.

Units of measure deserve similar attention. Ten boxes and ten pieces are not equal quantities. If the material master provides an approved conversion for this product and packaging arrangement, we can normalize the number before comparing it. If we don't have a conversion that we trust, we should not let a model assume that one box means ten pieces because it remembers that relationship from a different product. In the simple practice case, we require both values to be in pieces. The more general implementation could add controlled conversions.

Another useful field is the version of the requirement. Suppose the order initially needed ten filters and was later changed to fourteen. A current-looking screen showing ten allocated units may relate to the old version. The recommendation cannot silently carry over. We need evidence that the current allocation is relevant to the current requirement. In a real system, that relationship might be established by a consistent read, a matching business version or another supported mechanism. It is not necessary to invent a version field in every system, but it is necessary to prove that the records fit together.

## A current date does not always mean current evidence

Consider two times. At ten in the morning, the allocation service confirms that ten filters are assigned to P42. At ten past ten, the assistant reads a reporting cache that contains that observation. If the reply is generated at ten fifteen, how old is the evidence? It is fifteen minutes old, not zero minutes old. The time the assistant received the result and the time the underlying data was observed are different.

For this workshop we agree on a maximum age of fifteen minutes. The choice is illustrative; it is not an industry standard. In a real warehouse I would ask how frequently allocations can change, what the consequence of acting on stale information is, and whether the authoritative service can provide an up-to-date result at a reasonable cost. Some observations may remain useful for a day. Others may lose their value in seconds. The limit should reflect the specific decision, not the desire to make a dashboard look green.

A dashboard may update every minute without receiving a new business observation. If the allocation service stopped responding an hour ago, the dashboard could still show the old quantity with a new display time. We want to preserve the original observation time through the data pipeline. If the time cannot be established, the application cannot check freshness. It should request a new read or say that it cannot establish the current allocation.

There is a second problem. Even if an allocation was valid when read, it may change before a warehouse employee acts. A recommendation establishes what we know at a particular time. It does not create a lock on the inventory. If the application later sends a command to start work, it needs the appropriate authorization and the current checks required by that action. If the underlying system supports reservation or transactional enforcement, use the relevant mechanism rather than relying on a previous chat response.

## A shortage is not the same as an unanswered question

Now compare two outcomes. The allocation service gives us an authoritative, current value of zero pieces for line seven. The order requires ten. We can explain that the line has an allocation shortfall. Perhaps the planner must allocate material or arrange a different supply source.

In another case, the service does not return a record because the current user is not allowed to read it. Or the request times out. We cannot conclude that no filters have been allocated. We cannot conclude that the quantity is sufficient either. One case describes a known shortage; the other describes an unanswered question. The warehouse action is different, so the distinction belongs in the actual application response, not only in a developer's log.

The empty result needs a precise interpretation. If the service contract says an empty result is a complete, authorized observation that no allocation exists, we can use that meaning. If it might also mean the source was unavailable or the page of results was incomplete, an empty list is not enough. In this example we use an explicitly reported zero as proof of a shortfall, and treat other missing information as unresolved.

What if two current records claim different quantities for the same line? The application should follow the agreed authority and reconciliation rules. It should not take whichever record arrived most recently or whichever has the larger number without establishing what those records mean. Perhaps one record replaces the other, or perhaps the two values are truly inconsistent. In our simplified contract, where the service is supposed to provide a single effective observation, two different current values are a conflict requiring review. We don't add them together.

## Build the smallest useful system

Let's look at how this might be implemented. A dispatcher asks a question in natural language. A large language model, or LLM, can identify that they want to know whether an order line has sufficient allocation. It can help the dispatcher clarify the order reference. The application uses controlled read tools to retrieve the relevant order and allocation records. The tool connector identifies the real source and whether the read succeeded. The application then validates business scope, units, time, revision and authority through ordinary code.

This is a useful separation of responsibilities. The model deals with language and helps navigate a workflow. The tool retrieves information through the user's permitted access. The validator applies the business contract. The result includes not only the recommendation but also the reason, the source reference and the time of the observation. The model can use the validated result to explain the situation. It should not be able to turn a missing allocation into a positive recommendation by choosing more persuasive wording.

If all the interactions are already structured and the business question is fixed, a conventional application may be enough. An agent is more useful when a person's question can refer to several possible records or when the application has to clarify what the person means. Adding an LLM to compare two known quantities is not where I would expect the biggest benefit. The engineering challenge is to supply the right observations and preserve their meaning.

We can also make a conscious choice about extra information. Suppose the order has an explicit stop condition that already prevents work. Reading another nonmandatory report about the number of filters may not change the recommendation. But if the only unresolved part is the allocation, a targeted read can answer that question. The idea is to understand which additional fact could change the decision. Do not use this as a reason to skip mandatory checks. A cheaper answer that omits an essential control is simply a weaker answer.

For more complicated evidence flows, we can use a database to retain specific record identities and their relationships. Provenance means information about where a record came from and how it was produced or derived. W3C PROV gives us a common way to describe such relationships. A copied record can be linked to its original observation. We should not treat two copies as independent confirmation. A straightforward collection of identifiers may be sufficient for this use case; a graph becomes useful when we regularly need to trace more complicated chains of derivation.

## What would convince me that it works?

I would start without a real model. Prepare a current allocation that is sufficient, a current shortfall, an old observation, an allocation for another line, an unknown unit, a changed requirement and a denied read. Ask a colleague to predict the result of each case before running the program. Then change the system so it ignores one of the required fields. The corresponding case should fail.

The next step is to connect to a permitted test system and verify the actual source semantics, including what an empty response means and which timestamp represents the business observation. Check whether the read can be tied to the correct requirement revision, and test both permitted and denied access. For the user interface, test what happens when an answer sits on the screen for longer than its freshness limit. We should be able to tell that a previous observation has expired, rather than continue showing it as a current recommendation.

If we later introduce a model, evaluate separately whether it understands the dispatcher's question and accurately explains the result without expanding the scope of the decision. The code checks do not tell us how well a model understands language, just as a language evaluation does not prove that an allocation was current.

The memory cue I would keep is source, scope and time. Who established the observation? What business object and fact does it describe? When was it valid? Then ask the final question: does that evidence allow this particular decision? If it doesn't, we should leave the conclusion open and explain what would resolve it.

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


## Practice: test the scope and lifetime of a recommendation

Use Python 3.10 or newer. Save the code as `allocation_contract.py` and run `python3 allocation_contract.py`. The example receives a trusted, current requirement and a response from a read adapter. The adapter is responsible for identifying the source, validating access, response completeness and the observation time. A success response is not grounds to relax the remaining business checks. The values below are prepared records, not results read from a live warehouse.

```text
Order service: requirement  -->  Read adapter
Allocation service: effective observation -->  Read adapter
                                                |
                     Match scope, type, unit, revision and time
                                                |
                        Sufficient / Shortfall / Unknown / Conflict
                                                |
                     Display with reason, observation time and expiry
```

~~~python
from dataclasses import dataclass, replace

@dataclass(frozen=True)
class Scope:
    order: str
    line: int
    material: str
    plant: str
    revision: int

@dataclass(frozen=True)
class Requirement:
    scope: Scope
    quantity: int
    unit: str

@dataclass(frozen=True)
class Observation:
    scope: Scope
    kind: str
    origin: str
    observed_at: int | None
    quantity: int
    unit: str
    complete: bool = True

@dataclass(frozen=True)
class Result:
    status: str
    reason: str
    requirement: Requirement
    observed_at: int | None = None
    expires_at: int | None = None

# Prepared input: requirement and allocation response come from trusted adapters.
# "allocation" means an effective assignment, not merely a reservation request.
def assess(req, read_state, rows, now, max_age=15):
    def result(status, reason, observed=None):
        return Result(status, reason, req, observed,
                      None if observed is None else observed + max_age)
    if type(req.quantity) is not int or req.quantity <= 0 or req.unit != "pieces":
        return result("unknown", "requirement unresolved")
    if read_state != "ok":
        return result("unknown", "read " + read_state)
    # This contract expects one authoritative scoped allocation observation.
    matches = [x for x in rows if x.scope == req.scope and
               x.kind == "effective allocation" and x.origin == "allocation-service"]
    if not matches:
        return result("unknown", "matching allocation missing")
    if any(not x.complete or type(x.quantity) is not int or x.quantity < 0 or x.unit != req.unit
           for x in matches):
        return result("unknown", "allocation incomplete or invalid")
    if any(x.observed_at is None or not 0 <= now-x.observed_at <= max_age for x in matches):
        return result("unknown", "observation age unverified")
    if len({x.quantity for x in matches}) != 1:
        return result("conflict", "inconsistent current quantities")
    age_basis = min(x.observed_at for x in matches)
    q = matches[0].quantity
    return result("sufficient" if q >= req.quantity else "shortfall",
                  "allocation compared at observation time", age_basis)

def show(result, current_requirement, now):
    # No attempt to renew the evidence by rendering it again.
    if current_requirement != result.requirement:
        return "unknown", "requirement changed"
    if result.expires_at is not None and not result.observed_at <= now <= result.expires_at:
        return "unknown", "observation expired or clock invalid"
    return result.status, result.reason

scope=Scope("P42",7,"F14","A",2)
req=Requirement(scope,10,"pieces")
row=Observation(scope,"effective allocation","allocation-service",10,10,"pieces")
cases=[]
def case(expected, r=req, state="ok", rows=(row,), now=25):
    cases.append(((r,state,rows,now),expected))

case("sufficient")
case("sufficient",rows=(replace(row,quantity=12),))
case("shortfall",rows=(replace(row,quantity=0),))
case("shortfall",rows=(replace(row,quantity=9),))
case("unknown",rows=())
case("unknown",state="denied")
case("unknown",state="timeout")
case("unknown",state="partial")
case("unknown",rows=(replace(row,kind="shelf count",quantity=120),))
case("unknown",rows=(replace(row,kind="supplier reported shipment"),))
case("unknown",rows=(replace(row,kind="reservation request"),))
case("unknown",rows=(replace(row,origin="dashboard"),))
for k,v in (("order","P43"),("line",8),("material","F15"),("plant","B"),("revision",1)):
    case("unknown", rows=(replace(row,scope=replace(scope,**{k:v})),))
case("unknown",rows=(replace(row,unit="boxes"),))
case("unknown",rows=(replace(row,complete=False),))
case("unknown",rows=(replace(row,quantity=-1),))
case("unknown",rows=(replace(row,quantity=True),))
case("unknown",rows=(replace(row,observed_at=None),))
case("unknown",rows=(replace(row,observed_at=9),))
case("unknown",rows=(replace(row,observed_at=26),))
case("unknown",r=replace(req,quantity=0))
case("unknown",r=replace(req,unit="boxes"))
case("conflict",rows=(row,replace(row,quantity=9)))
case("sufficient",rows=(row,row))
case("unknown",rows=(row,replace(row,observed_at=9)))
case("sufficient",rows=(row,replace(row,scope=replace(scope,line=8),quantity=0)))
for args,expected in cases:
    assert assess(*args).status == expected, (args,expected,assess(*args))

out=assess(req,"ok",(row,),25)
views=[
    (req,25,"sufficient"),
    (req,26,"unknown"),
    (req,9,"unknown"),
    (replace(req,quantity=14),25,"unknown"),
    (replace(req,scope=replace(scope,revision=3)),25,"unknown"),
    (replace(req,scope=replace(scope,plant="B")),25,"unknown"),
]
for current,now,expected in views:
    assert show(out,current,now)[0] == expected
assert assess(req,"ok",(replace(row,quantity=0),),25).reason != assess(req,"timeout",(),25).reason
print(f"{len(cases)+len(views)+1} checks passed")
~~~

**Expected:** 37 checks pass, including a current quantity of zero, a timeout, wrong order-line or plant, wrong source, unknown or future observation time, conflict, and expiry after display. Two identical observations do not become two allocations. Eleven deliberately incorrect shortcuts are rejected by the offline checks, including omission of a scope field, assuming zero, resetting the observation time, and keeping a result unchanged after the order changes. The local function treats the entire set of matching authoritative records conservatively; a real interface with explicit version replacement needs its own supported supersession rule.

The result `sufficient` is evidence of the narrow allocation comparison only. The function cannot acquire a material reservation, validate an actual SAP configuration, check a physical quantity, authorize work, or ensure inventory has not changed. A subsequent action needs an authoritative current check, authorization and the business system's relevant control mechanism. For actual SAP semantics consult [availability checks for reservations](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/91b21005dded4984bcccf4a69ae1300c/199d86d0f85e4ea982a529c6e0409660.html) and [product availability check](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/8308e6d301d54584a33cd04a9861bc52/86990a56d448792de10000000a44538d.html); confirm edition and configuration before relying on those features. The [W3C PROV model primer](https://www.w3.org/TR/prov-primer/) explains provenance relationships. The exercise does not authenticate evidence or measure model performance.

## Update log

<ul class="ai-lesson-log" role="list" aria-labelledby="update-log">
  <li><time datetime="2026-12-25">2026-12-25</time><span>Expanded the spoken explanation of evidence scope, effective allocation, freshness and display expiry; added 37 offline checks with 11 rejected faulty shortcuts. Replayed the original packing and document exercises; no live model, ERP or warehouse access.</span></li>
  <li><time datetime="2026-12-22">2026-12-22</time><span>Added a dispatch exercise on choosing when another lookup could change the recommendation.</span></li>
  <li><time datetime="2026-12-22">2026-12-22</time><span>Added a receipt exercise on telling a copied count from an independent observation.</span></li>
  <li><time datetime="2026-12-19">2026-12-19</time><span>Added a packing-slip walkthrough and a local exercise that checks the exact line, unit, document revision and claim.</span></li>
</ul>

**Next:** [Return to Module 2](/labs/ai-ready/video-lessons/#2-knowledge-retrieval-graphs-and-business-data) or try [Give the Pilot a Stop Rule](/labs/ai-ready/engineering/give-the-pilot-a-stop-rule/).
