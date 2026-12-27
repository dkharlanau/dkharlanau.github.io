---
layout: default
title: "A Citation Is Not the Whole Answer"
description: "Test an AI answer that cites the right policy and still promises a free repair. Check each claim, the applicable exception and the missing cost."
permalink: /labs/ai-ready/engineering/a-citation-is-not-the-whole-answer/
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_reviewed: 2026-12-17
last_modified_at: 2026-12-27
review_method: "Editorial read-aloud, primary ALCE reference and seven executed checks with hand-labelled evidence. No model ran."
evidence_review_mode: selective_or_heuristic
primary_topic: ai-architecture
search_intent: "test whether an AI citation supports each claim and exception"
career_impact: mapped
career_skills: [ai-evaluation, ai-retrieval]
hide_global_cta: true
tags: [ai, engineering, evaluation, retrieval]
# ai-discovery-managed:start
structured_data:
  type: TechArticle
primary_topic: "ai-architecture"
ai_sidecar: "/ai/pages/labs--ai-ready--engineering--a-citation-is-not-the-whole-answer.json"
semantic_links:
  - type: "same_domain"
    title: "A Human Edit Is Not Always a Correction"
    url: "/labs/ai-ready/engineering/a-human-edit-is-not-always-a-correction/"
  - type: "same_domain"
    title: "AI Engineering Terms: A Field Guide"
    url: "/labs/ai-ready/engineering/field-guide/"
  - type: "same_domain"
    title: "Split by Case, Not by Row"
    url: "/labs/ai-ready/engineering/split-by-case-not-by-row/"
  - type: "same_domain"
    title: "When a Better Score Hides a Worse Decision"
    url: "/labs/ai-ready/engineering/when-a-better-score-hides-a-worse-decision/"
  - type: "parent_context"
    title: "AI engineering and architecture"
    url: "/labs/ai-ready/"
  - type: "same_domain"
    title: "AI Engineering for Consultants and Systems Analysts"
    url: "/labs/ai-ready/engineering-course/"
# ai-discovery-managed:end
---
# A Citation Is Not the Whole Answer

**Check that the evidence supports every part of an answer that could change someone's decision.** A correctly cited source can still lead to a wrong recommendation. The difficult part of building an AI assistant is knowing which link in the argument needs to be verified before a person can act on it.

A customer asks a furniture shop whether they can return a shelf they bought eighteen days ago. An AI assistant tells the adviser that the shop's standard returns window is thirty calendar days, but made-to-order items are excluded. It supplies a link to the returns policy. This example is about the shop's own voluntary returns procedure, not the customer's statutory rights or a final decision to refuse a return.

Open the passage that the assistant actually used. It confirms the thirty-day window and then explains how refunds are paid. It says nothing about made-to-order items. The citation is genuine, and the first part of the answer is supported. The most important part, the exception that could change the advice, is not established by the retrieved evidence.

The adviser may be tempted to trust the answer because it arrived with a source. An engineer needs a different test. Keep that same source and swap only the passage containing the exception. If the evaluation still passes, we may be measuring whether the system can attach a link, rather than whether it can support a decision.

## The difference between finding a document and proving a claim

Let's put the example into an architecture. The application receives the question. It establishes what the adviser is allowed to see and asks a search component to retrieve relevant parts of the approved policy. The component may look for matching words or search for passages with related meaning. It returns a small set of excerpts, and the application sends those excerpts to a large language model. The model, or LLM, uses the context to write the reply. This approach is called retrieval-augmented generation, often shortened to RAG.

Why use retrieval in the first place? The model may have general knowledge about returns policies, but the shop has its own rules and those rules change. Retrieving documents gives the model a way to use the actual information maintained by the organisation. It does not force the model to rely exclusively on that information. A model can reproduce a link correctly and add a sentence from somewhere else. That extra sentence might be true in another company, or under another version of the policy, but wrong here.

We have three different questions to answer. The first is whether the search system found the right document. The second is whether it supplied the specific evidence the question required. The third is whether the answer followed from that evidence. We might improve ranking so that the returns policy is always at the top of the search results. That would not help if we still feed the model only the section about refunds.

There is also a difference between missing support and a direct contradiction. If the policy excerpt says nothing about special orders, the exclusion is unsupported by that excerpt. If it explicitly says those orders are included, the answer contradicts the evidence. With missing information, we can retrieve the relevant section or tell the adviser what still needs confirmation. With a direct contradiction, we need to check which interpretation or revision is correct. It makes little sense to solve both cases with the same message that simply says the AI failed.

## Learn to review the answer in small decisions

Begin with what the adviser must decide. The return window is one piece of evidence. The category rule is another. The category of the customer's actual order is a third, and that third fact does not come from the policy document.

Suppose we retrieve both paragraphs of the correct policy. We can now support the claim that the voluntary returns window is thirty calendar days and that made-to-order items are excluded. But the customer only says they selected a particular colour. Was the item actually manufactured to order, or was it a standard item sold in several colours? Those are two different situations. We need the authoritative order line, not an assumption made from the customer's wording.

Picture two order records on the screen. The first refers to a made-to-order shelf purchased eighteen days ago. The second refers to a standard shelf purchased on the same day. Both customers ask the same question, and both answers cite exactly the same policy. The distinction comes from the context of each order. If a search tool returns the first record while the adviser is working on the second order, the assistant might create an entirely convincing explanation for the wrong customer.

This is the problem of applicability. Citation support is about whether a passage establishes a statement. Applicability is about whether that statement belongs to this particular decision. For our example, verify the exact order line and the record version authorised for this check. Then verify that the policy owner selected the revision that applies to this transaction. The most recent document is not necessarily the applicable one. An organisation may have changed its policy after the purchase. The choice must follow the business rule about effective dates, not an assumption made by the model.

Units and qualifications deserve similar care. Thirty business days and thirty calendar days are different conditions. A rule that excludes made-to-order items from the standard procedure does not establish that every other form of return is unavailable. Two individually true claims can lead to an unsupported conclusion if we omit the condition that connects them. That is why the test must cover the argument as well as individual sentences.

Sometimes the required evidence is in more than one passage. A document may put the window in the general section and the exception in a section for special orders. An answer can use both. We should not force the entire explanation to come from a single paragraph. Instead, check that both sections are authorised, refer to the applicable revision and support the facts required by that specific recommendation. If two approved passages disagree, preserve the disagreement rather than selecting whichever one produces a more convenient answer.

## Design a check that can change the system's behaviour

There are two possible starting points for implementation. If the business maintains structured policy rules, do not spend time teaching a language model to reconstruct those rules from the documents. Retrieve the relevant policy record and order record. A regular program can compare dates and categories, enforce the known conditions and produce a result that the model can explain. There is no need for an LLM to calculate whether eighteen days falls within a thirty-day period.

The situation is different when the policy exists only in documents. The search index needs to keep the document identifier, a revision and the section identity alongside the text. OpenSearch, for example, lets a team use exact-match keyword fields for those identifiers and separate text fields for content search. Filtering by an approved revision may narrow the candidates, but it is not the same as enforcing the user's access rights. The application must perform the appropriate access check before exposing a passage.

When the search component returns an excerpt, the application can preserve a reference to the particular revision and section provided to the model. Ask the model to identify the important claims in its draft and the evidence it used for each claim. This representation helps a reviewer open the right passages without searching a long document again. The claim list itself is still model output. It may be incomplete or attach the wrong reference. A separate check must decide which material claims are required, including ones the model omitted.

Start with human-labelled cases. A person who knows the policy describes whether each material claim is supported, missing or contradicted by a specific passage. For conflicting passages, keep the conflicting support rather than assigning a confident pass. A labelled example should include the intended subject and applicable revision, because a true sentence about a different order is not evidence for this one.

With free text, a natural language inference model or an LLM judge can assist that review. Natural language inference asks whether a statement follows from a given premise, contradicts it or cannot be established from it. A judge can help with language variation, but I would not rely on it to discover which record belongs to the question. An independent application check of identity, authority and version is simpler and more reliable for those known fields. The judge itself needs tests against independently reviewed examples before it becomes a release gate. Asking the same model to mark its own answer without independent expectations risks repeating its own errors.

For one team, a simple spreadsheet of reviewed claims and a small Python test may be enough to discover the main failure. Once the retrieval application is larger, retain the claim references and the review state with the run's trace identifier. Avoid turning the telemetry pipeline into an archive of customer records. Approved document references and controlled evidence storage let an authorised reviewer reopen the disputed passage without broadening access to it.

## Test a pair, not just a collection of good answers

Take the original answer and the two pieces of policy that support it. In the next test, remove the exception, replace it with the sentence about refund method and leave the source identifier unchanged. The answer should lose support at exactly the exception. If the checker gives both versions a passing result, it has failed a very specific test.

Create a third case that reverses the exclusion. That should produce a contradiction, not just a missing claim. In a fourth case, keep the complete policy and add the refund detail. The additional detail should not invalidate the earlier support. These paired changes help us discover whether the checker responds to meaningful differences rather than merely different text.

There is one more important pair. Keep both approved policy passages and the proposed recommendation identical. Replace only the order evidence with a record that has a different order line identifier. The policy still supports the category rule. The claimed conclusion about this shelf cannot be accepted. Repeat the comparison with a stale order version, or with the category missing. A checker that trusts the link and the category value while ignoring the subject of that value will be unable to distinguish these cases.

These tests apply when we change the chunk size, the retrieval strategy, the prompt or the language model. Consider a new version that improves the average answer score but begins to omit the exception when the evidence is split across two passages. That is not a safe improvement for a decision with an exception. Keep the exact failure examples, describe which ones block a release and measure whether the system still answers straightforward questions correctly. Refusing all the questions may reduce unsupported claims, but it is not a useful assistant.

The ALCE study by Tianyu Gao and colleagues, published in 2023, makes a related distinction. It evaluates the language quality of cited answers, their correctness and the quality of their citations. Those measures are separate for a reason. They help identify different failures in a retrieval and generation system. They do not establish an accuracy rate for our shop, our order data or the current language models. That is something the intended application must evaluate on its own representative cases.

## Let the user notice the difference

What answer should the adviser receive if only the return window has been verified? Start by stating what the evidence supports. The standard window is thirty calendar days. The rule for this order category still needs confirmation. We can try to retrieve another approved section within the time allowed, and if we cannot confirm it, route the question to the responsible person. A fluent sentence should not silently turn the absence of an exception into permission.

Even when the policy evidence is complete, an unknown order category needs a different next step. We have no reason to ask the model to reinterpret the policy. The missing evidence belongs to the particular order. Check the authorised order record instead. If the record is unavailable or inconsistent, explain that limitation. The assistant's job in this design is to help the adviser understand the standard procedure; it cannot make the final return decision or settle a legal entitlement.

The same distinction is useful in enterprise systems. An assistant explaining why a sales order is blocked might retrieve a guide to credit checks. The guide can support an explanation of how a credit check works. It cannot prove the current order failed its check. The order's own authorised status evidence is required for that claim. Knowing which piece is missing is much more useful to a consultant than being given a collection of relevant documents.

Checking each statement takes work. A low-risk explanation may require a lighter review, while statements that can trigger a change or cause someone to deny a service deserve independent checks. Where a maintained rule and structured data can determine the result, let those components do their jobs. Use the model to explain the result, not to create unsupported authority.

For your next architecture review, take one sentence of the answer and ask what evidence would have to change for that sentence to change. Then ask whether that evidence is actually about the user's question. A citation helps the reader locate a source. A verified claim tells them what the source establishes. An applicable decision tells them what those facts mean for this case. We need all three before the assistant can justify its advice.

## After listening: change one fact, not the citation

[Can an adviser promise a free repair?](/decisions/#citation) Try reviewing this sentence from a fictional support assistant. “Send the pump for inspection and we will cover the repair.”

The cited clause says the owner may request an inspection. I would keep “You can request an inspection” and remove both the shipping instruction and the promise of payment. The customer still needs an approved shipping method and a coverage decision.

Now add a current clause covering parts for this serial number and date. Labour is still unresolved. An evaluator that accepts “free repair” has missed the difference between one covered cost and the entire bill. Write the remaining question in the review record so the next adviser knows what to check.

The return-policy example below repeats that test with a fixed source identifier. If the missing clause never reached the assistant, [inspect the passages it actually received](/lab/documentation-contracts/#missing-rule).

**Operating context.** The exercise uses one policy and one answer with two claims. Treat the fields as notes a reviewer made from the excerpt, not as text the program understands.

**Worked example.** In the full case, the excerpt supports both the window and the exclusion. In the paired case, the source and window stay the same, but the refund method replaces the exclusion. Checking only the source passes both. Checking the claims marks the second excerpt as incomplete. A third case keeps the exclusion field but reverses its value; it contradicts the answer.

Download [the Python exercise](/assets/examples/ai-citation-swap/citation_swap.py) and run `python3 citation_swap.py`. Predict the result for the swap and contradiction before looking at the output. Then compare the swap with the extra-detail case. Both mention the refund method, but only the latter still supports the exclusion. Adding an unrelated detail shouldn't make an otherwise supported answer fail.

**Constraints.** This does not read policy prose or score an AI model. In a real test, store the policy revision and exact passage as well as the document ID. Keep expected judgements separate from the system outputs you score. For a broader benchmark, see [Gao et al. on evaluating answers with citations](https://aclanthology.org/2023.emnlp-main.398/).

**Next:** [Return to Module 3](/labs/ai-ready/video-lessons/#3-measure-and-improve-the-whole-agent) or compare [When a Better Score Hides a Worse Decision](/labs/ai-ready/engineering/when-a-better-score-hides-a-worse-decision/).


## After listening: check coverage across approved passages

This independent Python 3.10+ fixture models two required policy claims using hand-labelled facts. The source policy, revision and section identities are supplied by the application; only the approved revision and explicitly visible passages enter the check. It distinguishes missing, contradicted and conflicting claims. The test does not infer facts from text, verify real user access, validate policy authenticity or establish that a particular order belongs to the excluded category. In production, those are separate requirements. It runs without an LLM, search engine, network, credentials or SAP.

The important test is the pair that holds the citation constant while removing an exception. The extended cases also check independent passages, obsolete revisions, wrong sources, access restrictions, repeated evidence and contradictory units. Save the following as `claim_coverage.py` and run `python3 claim_coverage.py`.

~~~python
from dataclasses import dataclass, replace

@dataclass(frozen=True)
class Passage:
    source: str
    revision: str
    section: str
    facts: dict[str, str]

REQUIRED = {"window": "30 calendar days", "made_to_order": "excluded"}
WINDOW = Passage("returns-policy", "r2", "window", {"window": REQUIRED["window"]})
EXCEPTION = Passage("returns-policy", "r2", "exceptions", {"made_to_order": "excluded"})
REFUND = Passage("returns-policy", "r2", "refund", {"refund": "original payment"})
CONFLICT = replace(EXCEPTION, section="alternate-exception", facts={"made_to_order": "included"})
APPROVED = {("returns-policy", "r2")}

def evaluate(passages, visible_sections, approved=APPROVED):
    # The caller supplies reviewer-labelled facts and authorised passage identities.
    eligible = [p for p in passages if (p.source, p.revision) in approved
                and (p.source, p.revision, p.section) in visible_sections]
    states = {}
    for claim, expected in REQUIRED.items():
        values = {p.facts[claim] for p in eligible if claim in p.facts}
        if values - {expected}:
            states[claim] = "conflicting evidence" if expected in values else "contradicted"
        elif expected in values:
            states[claim] = "supported"
        else:
            states[claim] = "missing"
    return states

def visible(*passages):
    return {(p.source, p.revision, p.section) for p in passages}

def disposition(states):
    if any(v in {"contradicted", "conflicting evidence"} for v in states.values()):
        return "review conflict"
    if any(v == "missing" for v in states.values()):
        return "retrieve or review"
    return "policy claims supported"

def check(passages, expected, allowed=None):
    allowed = visible(*passages) if allowed is None else allowed
    return disposition(evaluate(passages, allowed)) == expected

if __name__ == "__main__":
    obsolete = replace(EXCEPTION, revision="r1")
    other = replace(EXCEPTION, source="unverified-handbook")
    incorrect_unit = replace(WINDOW, facts={"window": "30 business days"})
    checks = [
        check([WINDOW, EXCEPTION], "policy claims supported"),
        check([WINDOW, EXCEPTION, REFUND], "policy claims supported"),
        check([WINDOW, REFUND], "retrieve or review"),
        check([WINDOW, obsolete], "retrieve or review"),
        check([WINDOW, other], "retrieve or review"),
        check([WINDOW, CONFLICT], "review conflict"),
        check([WINDOW, EXCEPTION, CONFLICT], "review conflict"),
        check([WINDOW, EXCEPTION], "retrieve or review", visible(WINDOW)),
        check([WINDOW, EXCEPTION, EXCEPTION], "policy claims supported"),
        check([incorrect_unit, EXCEPTION], "review conflict"),
        check([], "retrieve or review"),
        check([WINDOW, EXCEPTION, replace(CONFLICT, revision="r1")], "policy claims supported"),
        evaluate([WINDOW, REFUND], visible(WINDOW, REFUND)) ==
            {"window": "supported", "made_to_order": "missing"},
        evaluate([WINDOW, EXCEPTION, CONFLICT], visible(WINDOW, EXCEPTION, CONFLICT)) ==
            {"window": "supported", "made_to_order": "conflicting evidence"},
    ]
    assert all(checks), [i+1 for i, ok in enumerate(checks) if not ok]
    print(f"{len(checks)}/{len(checks)} claim coverage checks passed")
~~~

Expected result: 14 checks pass. In the paired missing-exception case, the deadline remains supported while the exception is missing. In the conflict case, adding another approved passage that reverses the exclusion must not turn the result into a pass. A supported result here means that the two labelled policy claims have evidence, not that the customer is ineligible for a return.

**Architecture sketch:**

~~~text
Question + order identity
         |
         v
Authorised policy search --> approved revision + exact passages
         |                               |
         v                               v
LLM draft + claim references ------> independent claim review
                                          |
                          supported / missing / conflicting
                                          |
                          explain / retrieve again / review
~~~

For a real implementation, use the search service's source and revision metadata, an application-enforced access check, and an independently reviewed set of material claims. Keep the order category and policy decision separate. The diagram shows an explanation workflow, not an automatic refusal or external action.

### After listening: apply supported claims to the right order

The coverage exercise above has one deliberately limited output: the policy claims are supported. This does not prove which order line they apply to. In the following fixture, the approved policy revision and expected order-line revision come from the responsible application. The policy coverage status stands for the output of the independent claim-review step. The example uses a voluntary shop rule, not statutory consumer rights.

<figure>
  <img src="/assets/img/ai-engineering/citation-case-applicability.svg" width="480" height="515" loading="lazy" decoding="async" alt="The same applicable policy and authorised request go through two order-record checks. The matching order 41 line 10 version 3 is a candidate for the standard procedure; a made-to-order record for order 42 must be held for review because it refers to a different order.">
  <figcaption>Keep the policy citation constant and change the order record. The evidence must match the exact request before the decision is explained.</figcaption>
</figure>

Save as `applicability.py` and run `python3 applicability.py` with Python 3.10 or later. Predict the result for a matching standard item, a matching made-to-order item and a different order with the same category and date. Then test a missing category, a stale version, and a policy that lacks supporting evidence. The model, policy service and order service are not running; these are prepared facts and expected decisions.

The application supplies the relevant policy version, verified access, and the expected order-line version. The simple fixture assumes that the data types and reviewed fields are valid; it does not implement authentication, determine real effective dates, retrieve current order data, calculate any legal right, infer facts from prose or make an external decision. Its date convention is explicitly zero through thirty calendar days after purchase, inclusive.

~~~python
"""Apply reviewed policy facts to one exact authorised order line."""
from dataclasses import dataclass, replace
from datetime import date, timedelta


@dataclass(frozen=True)
class Request:
    order: str
    line: str
    order_revision: str
    policy_revision: str
    checked_on: date


@dataclass(frozen=True)
class PolicyProof:
    source: str
    revision: str
    coverage: str
    window: int
    unit: str
    excluded: frozenset[str]


@dataclass(frozen=True)
class OrderLine:
    order: str
    line: str
    revision: str
    permitted: bool
    category: str | None
    purchased_on: date | None


def assess(request, policy, item):
    # The permitted version is chosen by the policy owner, not by an LLM.
    if policy is None or (policy.source, policy.revision) != (
            "returns-policy", request.policy_revision):
        return "REVIEW_POLICY_SCOPE"
    if policy.coverage != "policy claims supported":
        return "REVIEW_POLICY_EVIDENCE"
    if policy.unit != "calendar_days" or policy.window < 0:
        return "REVIEW_POLICY_RULE"
    if item is None or not item.permitted:
        return "REVIEW_ORDER_ACCESS"
    if (item.order, item.line, item.revision) != (
            request.order, request.line, request.order_revision):
        return "REVIEW_ORDER_SCOPE"
    if item.category not in {"standard", "made_to_order"}:
        return "REVIEW_ORDER_CATEGORY"
    if item.purchased_on is None:
        return "REVIEW_ORDER_DATE"
    age = (request.checked_on - item.purchased_on).days
    if age < 0:
        return "REVIEW_ORDER_DATE"
    if item.category in policy.excluded:
        return "OUTSIDE_CATEGORY_RULE"
    if age > policy.window:
        return "OUTSIDE_WINDOW"
    # A candidate explanation only: this function never refuses or refunds.
    return "STANDARD_PROCEDURE_CANDIDATE"


if __name__ == "__main__":
    now = date(2026, 12, 26)  # exercise date, not a live order
    q = Request("order-41", "10", "v3", "r2", now)
    p = PolicyProof("returns-policy", "r2", "policy claims supported",
                    30, "calendar_days", frozenset({"made_to_order"}))
    order = OrderLine("order-41", "10", "v3", True, "standard",
                      now - timedelta(days=18))
    custom = replace(order, category="made_to_order")
    scenarios = [
        (q, p, order, "STANDARD_PROCEDURE_CANDIDATE"),
        (q, p, custom, "OUTSIDE_CATEGORY_RULE"),
        # Same policy, wrong business object.
        (q, p, replace(custom, order="order-42"), "REVIEW_ORDER_SCOPE"),
        (q, p, replace(custom, line="20"), "REVIEW_ORDER_SCOPE"),
        (q, p, replace(custom, revision="v2"), "REVIEW_ORDER_SCOPE"),
        (q, p, replace(order, permitted=False), "REVIEW_ORDER_ACCESS"),
        (q, p, None, "REVIEW_ORDER_ACCESS"),
        (q, p, replace(order, category=None), "REVIEW_ORDER_CATEGORY"),
        (q, p, replace(order, category="unclassified"), "REVIEW_ORDER_CATEGORY"),
        (q, p, replace(order, purchased_on=None), "REVIEW_ORDER_DATE"),
        (q, p, replace(order, purchased_on=now + timedelta(days=1)),
         "REVIEW_ORDER_DATE"),
        (q, p, replace(order, purchased_on=now - timedelta(days=30)),
         "STANDARD_PROCEDURE_CANDIDATE"),
        (q, p, replace(order, purchased_on=now - timedelta(days=31)),
         "OUTSIDE_WINDOW"),
        (q, p, replace(order, purchased_on=now), "STANDARD_PROCEDURE_CANDIDATE"),
        (q, replace(p, revision="r3"), order, "REVIEW_POLICY_SCOPE"),
        (q, replace(p, source="other-handbook"), order, "REVIEW_POLICY_SCOPE"),
        (q, None, order, "REVIEW_POLICY_SCOPE"),
        (q, replace(p, coverage="retrieve or review"), order,
         "REVIEW_POLICY_EVIDENCE"),
        (q, replace(p, coverage="review conflict"), custom,
         "REVIEW_POLICY_EVIDENCE"),
        (q, replace(p, unit="business_days"), order, "REVIEW_POLICY_RULE"),
        (q, replace(p, window=-1), order, "REVIEW_POLICY_RULE"),
        # Newest is not automatically applicable; the policy owner selects it.
        (replace(q, policy_revision="r1"), replace(p, revision="r1"),
         order, "STANDARD_PROCEDURE_CANDIDATE"),
    ]
    for number, (request, proof, item, expected) in enumerate(scenarios, 1):
        actual = assess(request, proof, item)
        assert actual == expected, (number, expected, actual)
    print(f"{len(scenarios)} applicability checks passed.")
~~~

Expected result: 22 applicability checks pass. A matching standard order within the window becomes a candidate for the standard procedure. The same approved policy does not make an unrelated record applicable. A made-to-order classification for the wrong order goes to review, not to a decision about the requested one. The older revision case is intentional: the policy owner may select it for the transaction, so the checker must not blindly force the newest revision.

For a failure rehearsal, remove the order-line version comparison. The stale-version test should fail. Restore it, then change the date boundary from greater than thirty to greater than or equal to thirty. The exact-deadline assertion should fail. These tests verify the decision contract, not model accuracy or real policy semantics.

For implementation background, see [OpenSearch keyword fields for exact identifiers](https://docs.opensearch.org/latest/field-types/supported-field-types/keyword/) and [Gao et al., ALCE](https://aclanthology.org/2023.emnlp-main.398/). For a complementary research perspective on why inference can fail when its premise and claim refer to different contexts, see [On Reference (In-)Determinacy in Natural Language Inference](https://aclanthology.org/2025.findings-naacl.450/). Its results are about the authors' evaluation, not this fixture.

**Teach it back:** If the policy is supported but the order category is unknown, which component needs to supply evidence? Why is another model call not enough?

## Update log

- 2026-12-27 · Added a repair exercise that separates inspection, shipping, parts and labour.
- 2026-12-26: Revised the spoken explanation to distinguish claim support from case applicability, added an order-line evidence diagram and 22-check local decision fixture. Reran the existing seven and fourteen checks; all use labelled inputs, not a model, policy service or production system.
- 2026-12-25: Expanded the spoken explanation, added a claim-by-claim review pattern and a 14-check local fixture for multi-passage coverage, version and permission boundaries. The original seven-case exercise remains unchanged. No model, search service or production system ran.
