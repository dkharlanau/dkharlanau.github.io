---
layout: default
title: "A Citation Is Not the Whole Answer"
description: "Keep the source link, remove the exception, and test whether an AI evaluator notices that part of an answer lost its support."
permalink: /labs/ai-ready/engineering/a-citation-is-not-the-whole-answer/
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_reviewed: 2026-12-17
last_modified_at: 2026-12-25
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

**Check that the evidence supports every part of an answer that could change someone's decision.** Finding a relevant document is a useful step, but it does not tell us whether the actual recommendation follows from that document.

Imagine a customer calling a furniture shop. They bought a shelf eighteen days ago and want to return it. An adviser types the question into an AI assistant. The answer comes back almost immediately: standard orders can be returned within thirty calendar days, but made-to-order items are excluded. There is a link to the company's returns policy. If the adviser knows this shelf was made to order, the answer appears to give them a good reason to refuse the return.

Now imagine that we are reviewing the assistant before it goes live. We open the saved passage from the policy that was sent to the language model. It really does mention thirty calendar days. The next sentence says that refunds go back to the original payment method. There is nothing about made-to-order items. Would you approve the answer? The document name is correct. The first part of the answer is correct against the passage. The second part may even agree with the full policy. But the part that changes the customer's outcome is exactly the part that we cannot verify.

## The difference between finding a document and proving a claim

Let's consider what happens inside the assistant. The application receives the question and asks a search service to find relevant sections. It may use an ordinary text search, a vector search, or a combination of the two. The result is a small set of passages, which the application sends to a large language model, or LLM. The model uses the question and those passages to produce an answer. This is the basic idea behind retrieval-augmented generation, often called RAG. It gives the model access to information without requiring that information to be stored in the model itself.

A search result and the model's answer have different jobs. Search tries to find useful material. Generation tries to explain something in a way that a person can use. Neither step, on its own, establishes that the answer is supported by the material. A search engine can return a highly relevant passage about refunds without the exclusion that matters. A model can supply an exclusion from a previous example or from general knowledge. A link may be copied correctly even when the explanation adds information that was never retrieved.

This is why I separate three questions. Did we find the right source? Did we find the right evidence? Did the answer stay within the evidence? If we measure only the first question, the team can improve its search score while leaving the adviser in exactly the same difficult position. We need the other two checks as well.

There is a useful distinction between a claim that is unsupported and one that is contradicted. Suppose the passage says nothing about special orders. The model's statement about special orders is unsupported by that passage. We do not know whether the wider policy agrees with it. Now suppose the passage explicitly says that made-to-order shelves can be returned. In that case, the statement is contradicted. The difference affects the next step. With missing evidence, I might retrieve another approved section. With a contradiction, I need to investigate why the answer and the source disagree. Perhaps the model misread a sentence, or perhaps the two passages use different versions of the policy.

## Learn to review the answer in small decisions

I would start with the business decision, rather than asking somebody to score the whole answer from one to five. We want to know whether an adviser has enough evidence to decide if this customer can use the standard returns procedure. To do that, we need the time limit, the rule for the order category, and the order information that makes the rule relevant. The first two come from the policy. The third should come from the customer's actual order, not from a guess about the appearance or price of the shelf.

Think of the answer as a small argument. One statement gives a deadline. Another describes an exception. A third might say that the exception applies to this order. We can check each statement separately, and then check whether they fit together. Even if both policy statements are supported, the assistant must not conclude that this shelf is made to order without evidence about the order itself. The customer's wording could simply mean they selected a colour from the standard range.

I would also pay attention to small words that change the meaning of a business rule. Thirty calendar days and thirty business days are not the same limit. The words “may” and “must” describe different obligations. An exclusion for one product category does not automatically apply to a neighbouring category. These details are easy to overlook in an answer that sounds confident, especially when it is delivered in a chat window and the source is hidden behind a link.

Suppose we have a second passage from the same authorised policy revision. That passage describes the exception, while the first describes the deadline. It is perfectly reasonable for an answer to use both passages. We should not demand that every fact appear in one paragraph. We should demand that the combined evidence actually establishes each needed fact, and that the passages belong to rules that may be used together. Combining a deadline from the latest policy with an exclusion from an older policy simply because both sentences are accessible would not solve the problem.

## Design a check that can change the system's behaviour

The simplest implementation is possible when the business has a policy service or a maintained decision table. An application can request the return window and the rule for the order category as structured fields. The response might contain a policy revision, the number of days, the unit of time and the list of categories governed by that rule. A conventional function can check these values before the language model is asked to explain the result. There is no need to ask another LLM whether thirty business days equals thirty calendar days.

If the policy exists only in documents, the implementation is different. Preserve section identifiers during indexing so the search service can return a particular paragraph, not merely the address of a long PDF. The application should retain the revision, exact excerpt and its source location for the answer under review, with access and retention controls appropriate to the document. The model can be asked to return claims together with the passages it used. That output makes review easier, but the fact that a model lists a passage does not prove that the passage supports what it says.

The checker can start with a few examples labelled by a person who understands the policy. For each material claim, the reviewer records supported, missing, or contradicted, and points to the relevant passage when there is one. The application then has a clear reason to allow a draft, retrieve more evidence, or ask for review. With unstructured text, a separate natural language inference model or LLM judge can assist with that labelling. Natural language inference is a task that compares a statement with a premise and asks whether it follows, conflicts, or cannot be established. I would still evaluate that judge against independent human examples, including exceptions and contradictory passages. Asking the same model to grade its own answer without an independent reference can repeat the same mistake.

An ordinary database and a few Python tests are enough to begin. For a document retrieval system, a search engine such as OpenSearch can carry chunk identifiers and revision metadata. A tracing system can connect the retrieval results with the model call and the checker outcome, so that the team can reproduce a particular disputed answer. In a real service, do not put full customer records or confidential passages into traces by default. Use restricted evidence storage and references, and grant reviewers only the access they actually need.

## Test a pair, not just a collection of good answers

The review I would run first is small. Take the original returns question, the original answer and the two lines that support it. Then make a second test that changes just one of those lines. Replace the exclusion with the sentence about refunds. Keep the document identifier, deadline and answer identical. A checker that passes both has revealed a specific weakness. It may be checking source presence, or relevance, rather than support.

Create a third version that explicitly reverses the exclusion. A useful checker must distinguish that contradiction from the missing clause. And there is a fourth version worth keeping: add the refund sentence to the complete passage without removing anything. The extra detail should not turn an otherwise supported answer into a failure. We want a checker that responds to changes that matter, not one that treats any change to the passage as suspicious.

I would also rehearse the case where the evidence is split between two sections, and the case where one section belongs to a superseded revision. Both may give the model enough words to produce the same sentence. Only one is an approved combination for this test. Those cases help us separate evidence coverage from source eligibility. The local practice below makes that distinction with prepared reviewer labels; it does not pretend to read and interpret the actual legal text.

This way of testing matters when we change the model, the search index or the chunk size. If the new system gets more questions right overall but starts dropping the exception from important decisions, an average accuracy score can be misleading. I would keep a named set of decision-critical claims, review missing and conflicting support separately, and agree with the policy owner which failures should prevent a release. Measure honest requests for more evidence as well. A system that refuses every difficult request can avoid unsupported answers while becoming useless to the adviser.

Research also gives us a reason to measure these dimensions independently. In their 2023 ALCE study, Tianyu Gao and colleagues evaluated answers with citations by looking at readability, correctness and citation quality. Those are related but different properties. The findings concern their benchmark and models at the time, not an accuracy estimate for the furniture shop. The design lesson is that we should measure the part of the system that actually matters to our decision, rather than assume that fluent, cited prose is verified.

## Let the user notice the difference

What should happen at the service desk when we retrieve only the deadline? I would prefer an answer that says the standard window is thirty calendar days, and that the rule for this particular order category still needs confirmation. The adviser can see exactly what is known and what is missing. If the system is allowed to search the relevant policy section again, it can try that within its normal time and access limits. If it cannot obtain the evidence, it can route the question for human review. It should not quietly remove the exception and imply that the standard rule applies to everyone.

The same reasoning applies in an enterprise setting. Imagine an assistant explaining why a sales order is blocked. A link to a processing guide may support the general description of a credit check, but it cannot prove that this particular order failed that check. The current order and its authorised credit-status information are needed for the second claim. An architecture that keeps those two kinds of evidence separate gives the consultant a much clearer starting point for investigation.

There is a cost to this approach. Recording individual claims takes work, and checking every sentence with another model could add latency and expense. I would use the strongest checks for statements that can cause a financial loss, deny a service, change a business record or trigger another action. For a simple explanation of how the portal works, a lighter review may be sufficient. Where structured data can supply the decision, keep the decision in code and let the model explain it. Where interpretation genuinely requires text, invest in a representative set of review examples before leaving the decision to an automated judge.

The question I would take into an architecture review is this: if I remove one piece of evidence, which part of the recommendation must change? If the team cannot answer, it probably has a document search demonstration rather than a decision it can defend. A citation gives the reader a place to look. Evidence gives them a reason to accept a particular statement. Keep those roles separate when you build and test an assistant.

## After listening: change one fact, not the citation

**Problem.** An evaluator that checks only the source identifier passes both answers, even when the adviser has lost the reason to refuse the return.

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

## Update log

- 2026-12-25: Expanded the spoken explanation, added a claim-by-claim review pattern and a 14-check local fixture for multi-passage coverage, version and permission boundaries. The original seven-case exercise remains unchanged. No model, search service or production system ran.
