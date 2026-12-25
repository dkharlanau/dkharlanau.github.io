---
layout: default
title: "A Human Edit Is Not Always a Correction"
description: "Tell model mistakes apart from later policy changes and order-specific exceptions before using reviewer edits as evaluation examples."
permalink: /labs/ai-ready/engineering/a-human-edit-is-not-always-a-correction/
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_reviewed: 2026-12-25
last_modified_at: 2026-12-25
review_method: "Editorial read-aloud, NIST and Google ML references, original six offline cases and 29 evidence-routing checks with eleven negative controls. No model ran."
evidence_review_mode: selective_or_heuristic
primary_topic: ai-architecture
search_intent: "classify reviewer edits before adding examples to an AI evaluation"
career_impact: mapped
career_skills: [ai-evaluation, ai-agents-mcp]
hide_global_cta: true
tags: [ai, engineering, evaluation, human-review]
# ai-discovery-managed:start
structured_data:
  type: TechArticle
primary_topic: "ai-architecture"
ai_sidecar: "/ai/pages/labs--ai-ready--engineering--a-human-edit-is-not-always-a-correction.json"
semantic_links:
  - type: "same_domain"
    title: "A Citation Is Not the Whole Answer"
    url: "/labs/ai-ready/engineering/a-citation-is-not-the-whole-answer/"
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
  - type: "same_domain"
    title: "AI Engineering 04–06 · Does the receiving desk need an agent?"
    url: "/labs/ai-ready/engineering-course/connected-systems/"
# ai-discovery-managed:end
---
# A Human Edit Is Not Always a Correction

**Before you use a reviewer's edit to improve an AI system, find out what the edit actually corrected.** That is a principle of evaluation design. It matters because the decisions we make about feedback become the decisions our next system is tested against. An AI assistant can get better at passing a test and worse at serving a customer if we give it the wrong examples of success.

Imagine that you manage the service desk for a chain of shops. Customers often ask how long they have to collect an order. Some questions arrive by email; others come through the shop's website. The company introduces an assistant to prepare a reply. A member of the service team reads the answer, makes any necessary changes and sends it to the customer. This is a reasonable place to introduce AI: there are many similar questions, but a person remains responsible for the message.

The engineering team now has two versions of an answer. The assistant wrote that the shop will hold an order for three days. The reviewer changed it to five days. We could store the two versions and use the second one as the expected answer in a test. It sounds like a natural improvement process. We would have learned from a real user instead of inventing a question in a meeting. But before we do that, I want to know why the reviewer wrote five.

## The same edit can have different meanings

Suppose the shop already had a five-day policy when the request arrived. The assistant received that policy with the customer's question, but still said three days. The reviewer looked at the same document and corrected the answer. This is a useful example of a failure in the assistant: the evidence was available, the rule applied to this customer, and the result did not follow the rule. We can keep the original question and the relevant policy together, then test whether a later version follows the same evidence.

Now change one detail. At nine in the morning the policy said three days. The assistant drafted its answer at that time. At ten, the business introduced a five-day policy that took effect immediately. The reviewer saw this new rule at eleven and changed the draft. The final answer may be appropriate to send, but the earlier answer was correct when it was produced. Calling it a model failure would be misleading. What we should investigate instead is whether a draft stays valid long enough to be sent. Perhaps the application needs to check the policy again when the reviewer presses the send button.

There is another possibility. The normal rule is still three days, but a supervisor has approved two extra days for this particular order. Five days is now correct for this person. If we convert that final answer into a general example about the shop's policy, the next assistant may promise everyone five days. The review was good; the use of that review as a general rule was bad. An exception needs to remain tied to the order and to the authority that approved it.

These are three different engineering problems, although the edit log looks identical in all three. In the first case we may need to improve the way the model uses evidence. In the second we may need better control over the lifetime of a draft. In the third we need to make sure that exceptions do not become general business rules. Before choosing a solution, we have to identify which of these problems actually occurred.

## What did the assistant know?

Let's go back to the first example and look at the architecture. A large language model, or LLM, generates the words of the reply. It does not necessarily know the current collection rules of our company. The application retrieves the applicable policy and sends it to the model along with the question. This collection of instructions, customer facts and supporting documents is the model's context. If we want to understand an incorrect answer, we need to know which context was actually sent.

Imagine that the official policy said five days at the time, but our retrieval service returned an older version saying three. The model followed that older document accurately. From a customer's point of view, the answer is wrong. From the perspective of a model test, however, this is different from ignoring a correct document. If we only change the model or add more instructions, we may not fix the retrieval service. In this situation I would record a system failure and investigate why the wrong version entered the context.

That distinction also affects how we prepare an evaluation. We can test the model with the correct document and ask whether it respects the five-day rule. In a separate end-to-end test, we can start with the customer's request and see whether the application retrieves the correct policy in the first place. Both tests matter, but they answer different questions. The first is about using evidence; the second is about providing it. Replacing a model can help with the first problem and leave the second completely untouched.

How can we determine which problem we have? I would save the time of the request, a reference to the policy that was applicable at that time, and a separate reference to the policy that was actually provided to the model. Those references need to identify particular versions, not simply link to a document that is updated in place. If the policy changes tomorrow, we must still be able to understand what happened yesterday. For an order-specific exception, we also need the order number and the record of the approval. We do not need to copy all the customer's personal details into an evaluation dataset.

There is a subtle point here about time. A policy can be published on Monday and take effect on Friday. The date we find a document is not automatically the date it becomes valid. In a business system, it is the effective date, the scope of the rule and the decision being made that determine which version is relevant. We need those facts before we can say whether an answer was right or wrong. A timestamp alone will not solve the problem.

## How to collect feedback without teaching the wrong lesson

I would begin with a small review form. When a service employee changes a draft, the application keeps the previous and final versions and offers a short list of reasons. The employee can indicate that the answer contradicted the evidence, that the policy changed, that an exception was approved, or that only the wording was changed. There should also be an option for an unclear reason. If the person cannot determine why the difference exists, that is a useful result in itself.

A sentence such as “You have until Friday to collect your parcel” might be easier to understand than “The standard collection period is three days.” But even a change in wording deserves care. If Friday is a public holiday and the shop is closed, those two sentences may not mean the same thing. We should not automatically decide that a small edit is only a matter of style. Where the business result matters, the reviewer needs to establish that the meaning is unchanged.

The reason selected by a reviewer is a claim that we can investigate, rather than a guarantee that the claim is true. People are often working under time pressure. Some may choose the first option in a form because it is convenient. Some may know the customer very well and use information that is not yet recorded in the system. A second person can occasionally disagree with the first even when both are trying to help. So I would sample the review records and ask another person to compare the draft, the applicable evidence and the proposed label. When the two people disagree, we should resolve the reason or leave it unresolved.

This can be done without introducing an additional AI agent. A normal form in the business application, a versioned document store and a relational database can be enough. A background job can group the records by reason and place them in separate work queues. The team responsible for retrieval can examine the stale-policy cases. The process owner can look at exceptions and policy changes. The evaluation engineer can take verified cases where the original answer contradicted the source it received. An LLM might help highlight a changed phrase or suggest a reason for the reviewer to consider, but I would not let it approve its own evaluation label. That would make the evidence for its performance less independent.

We also need to think about the cases that do not appear in an edit log. If a reviewer accepts an answer unchanged, that does not necessarily mean it was correct. They may have missed a problem. If a customer gets a poor answer and never replies, the problem may be completely invisible to the feedback system. Collecting only edited answers creates a biased view of performance. I would take a small sample of unchanged replies as well, including examples from different shops and common request types. The goal is to understand the actual service, not just the behaviour of people using the edit button.

## From review to a better system

Suppose a team receives a hundred reviewed drafts during a pilot and finds twenty edits. Those numbers are easy to put on a dashboard. But a twenty percent edit rate is a measure of how often people changed drafts; it is not a twenty percent error rate. Some edits improve the tone, others introduce new information, and some correct important mistakes. A useful report would keep those groups separate. It would also show how many cases could not be classified and how many replies had actually been checked against the appropriate evidence.

There is a similar issue when someone proposes a new prompt. They might collect all the corrected replies from the pilot, add a few similar examples to the prompt and then evaluate it on those same cases. A better score tells us that the new prompt handles those examples, but it does not demonstrate how well it handles a new question. Some examples are useful for developing the solution; different, carefully labelled cases are needed to judge the result before release. Even if the cases are stored in separate files, we should avoid putting versions of the same order or conversation in both sets. The important separation is between independent business cases, not merely between rows in a dataset.

Consider one more example in an enterprise setting. An assistant prepares a recommendation about a payment term for a new business partner. A reviewer changes thirty days to sixty. If the assistant selected the wrong payment term from a valid contract, we have a case to test. If the business negotiated a new contract after the recommendation, we have a change in commercial facts. And if the finance team approved special terms for one partner, we have an exception that other partners should not automatically receive. In an SAP-connected process I would keep such approval within the appropriate business workflow; a change to an assistant's text is not a change to approved master data.

When you are building this kind of feedback system, you do not need to start with fine-tuning a model. Fine-tuning means changing the model's parameters using examples. It is an option when we have a well-understood, repeated behaviour that simpler changes cannot address. Updating the business rule, retrieving the right version or adding a deterministic validation before sending a reply may solve the real problem more directly. First isolate the reason for the failure, then choose the smallest change that addresses it. Keep an independent evaluation set to check that the change has not broken something else.

Here is the memory cue I would use: before, after and because. The two answers show before and after; the evidence and the reason tell us because. Add one more question when business facts or permissions might have changed: was the answer wrong then, or did something change afterward? If we cannot answer that from the records, we have more investigation to do before using the edit as a lesson for the next model.

## After listening: route the edit before you score it

**Problem.** The edit log shows what changed, but it does not say whether the original draft was wrong. Your goal is to decide what should go into the evaluation set, not to count every change as a failure.

Download [the Python exercise](/assets/examples/ai-review-edits/review_edits.py). Use Python 3.10 or newer with no extra packages and run `python3 review_edits.py`. The records carry a review reason and whether a reviewer checked the supporting evidence. For the same three-to-five-day edit, predict the next action for each of the three cases above. Also check what happens when the supporting record is missing. The expected outcome is a request for review, not an automatic pass or fail.

Then replace the routing function with a rule that sends every changed answer to the evaluation set. Run the checks again. The policy update will now be counted as a model error even though the earlier answer was correct at the time.

**Constraints.** Only use an edit as an evaluation candidate when you can check the evidence available at draft time. If that evidence cannot be recovered, keep the case unresolved rather than making up a label. In a real system, store a restricted evidence reference instead of copying customer data into the evaluation log. The exercise routes already-reviewed cases; it does not infer reasons or verify sources. The [NIST AI Risk Management Framework Playbook](https://airc.nist.gov/airmf-resources/playbook/measure/) describes how to collect feedback in context and assess it alongside internal measures. The routing rules here are specific to this exercise.

### Separate model and system feedback

Use the following small Python 3.10+ example with a local interpreter. Save it as `review_gate.py` and run `python3 review_gate.py`. Each case represents already checked evidence: effective date of the policy implicated by the edit, collection days that applied when the draft was made, days in the actual context, draft and final days, and the later policy or approved exception duration where relevant. Day numbers are relative; the simplified case assumes a single applicable rule for the shop. An actual system needs versioned, access-controlled records and an independent review of scope, effective time and approval. The booleans and values below are input assertions for the exercise, not a mechanism for authenticating evidence.

```text
Draft + actual context    Review + final answer
              \             /
         Compare with rule at draft time
                |
         Independent evidence review
                |
  Route to model evaluation, system evaluation,
  freshness, order exception, style, or unresolved.
```


```python
from dataclasses import dataclass, replace

@dataclass(frozen=True)
class Evidence:
    draft_day: int
    effective_day: int
    applicable_days: int
    supplied_days: int | None
    original_days: int
    final_days: int
    reason: str
    reviewed: bool = True
    independent_agreement: bool = True
    source_versions_known: bool = True
    exception_order: str | None = None
    request_order: str = "A-17"
    exception_approved: bool = False
    approved_days: int | None = None
    later_policy_days: int | None = None

# These records represent facts already checked by reviewers.
# The function does not authenticate a reviewer or resolve live policy versions.
def classify(e):
    if not (e.reviewed and e.independent_agreement and e.source_versions_known):
        return "unresolved"
    if e.effective_day > e.draft_day:
        if e.reason == "later policy" and e.original_days == e.applicable_days and e.supplied_days == e.applicable_days and e.final_days == e.later_policy_days:
            return "check draft freshness"
        return "unresolved"
    if e.reason == "exception":
        if (e.exception_approved and e.exception_order == e.request_order
                and e.original_days == e.applicable_days and e.supplied_days == e.applicable_days
                and e.final_days == e.approved_days and e.final_days != e.original_days):
            return "order-specific only"
        return "unresolved"
    if e.reason == "wording":
        return "style only" if e.original_days == e.final_days == e.applicable_days else "unresolved"
    if e.final_days != e.applicable_days or e.supplied_days is None:
        return "unresolved"
    if e.original_days == e.applicable_days:
        return "sample accepted answer" if e.reason == "unchanged" else "unresolved"
    if e.reason == "wrong evidence" and e.supplied_days != e.applicable_days and e.original_days == e.supplied_days:
        return "system evaluation candidate"
    if e.reason == "ignored evidence" and e.supplied_days == e.applicable_days:
        return "model evaluation candidate"
    return "unresolved"

base = Evidence(1, 1, 5, 5, 3, 5, "ignored evidence")
later = replace(base, effective_day=2, applicable_days=3, supplied_days=3, reason="later policy", later_policy_days=5)
exception = replace(base, applicable_days=3, supplied_days=3, reason="exception",
                    exception_order="A-17", exception_approved=True, approved_days=5)
stale = replace(base, supplied_days=3, reason="wrong evidence")
style = replace(base, original_days=5, reason="wording")
cases = [
    (base, "model evaluation candidate"),
    (later, "check draft freshness"),
    (exception, "order-specific only"),
    (stale, "system evaluation candidate"),
    (style, "style only"),
    (replace(style, reason="unchanged"), "sample accepted answer"),
    (replace(base, reviewed=False), "unresolved"),
    (replace(base, independent_agreement=False), "unresolved"),
    (replace(base, source_versions_known=False), "unresolved"),
    (replace(base, supplied_days=None), "unresolved"),
    (replace(base, supplied_days=3), "unresolved"),
    (replace(stale, supplied_days=5), "unresolved"),
    (replace(stale, original_days=4), "unresolved"),
    (replace(base, final_days=4), "unresolved"),
    (replace(base, reason="not sure"), "unresolved"),
    (replace(base, reason="wording"), "unresolved"),
    (replace(exception, exception_order="B-18"), "unresolved"),
    (replace(exception, exception_approved=False), "unresolved"),
    (replace(exception, final_days=3), "unresolved"),
    (replace(exception, approved_days=7), "unresolved"),
    (replace(exception, approved_days=None), "unresolved"),
    (replace(exception, independent_agreement=False), "unresolved"),
    (replace(later, effective_day=1), "unresolved"),
    (replace(later, original_days=4), "unresolved"),
    (replace(later, supplied_days=5), "unresolved"),
    (replace(later, reason="ignored evidence"), "unresolved"),
    (replace(later, later_policy_days=None), "unresolved"),
    (replace(later, final_days=4), "unresolved"),
    (replace(style, final_days=3), "unresolved"),
]
for record, expected in cases:
    assert classify(record) == expected, (record, classify(record), expected)

# Negative controls: each shortcut must fail at least one named case.
shortcuts = [
    lambda e: "model evaluation candidate" if e.original_days != e.final_days else classify(e),
    lambda e: classify(replace(e, reviewed=True)),
    lambda e: classify(replace(e, independent_agreement=True)),
    lambda e: classify(replace(e, source_versions_known=True)),
    lambda e: classify(replace(e, supplied_days=e.applicable_days)) if e.reason == "ignored evidence" else classify(e),
    lambda e: classify(replace(e, exception_order=e.request_order)),
    lambda e: classify(replace(e, exception_approved=True)),
    lambda e: classify(replace(e, approved_days=e.final_days)) if e.reason == "exception" else classify(e),
    lambda e: "style only" if e.reason=="wording" else classify(e),
    lambda e: "model evaluation candidate" if e.reason=="wrong evidence" else classify(e),
    lambda e: "check draft freshness" if e.reason=="later policy" else classify(e),
]
for shortcut in shortcuts:
    assert any(shortcut(e) != expected for e, expected in cases)
print(f"{len(cases)}/{len(cases)} route checks; {len(shortcuts)}/{len(shortcuts)} shortcuts detected")
```

**Expected:** 29 of 29 route checks pass and all eleven deliberately incorrect shortcuts are detected. In particular, the stale retrieval case must never be classified as a model-only failure, and an exception for another order must remain unresolved. The script tests only the routing contract on supplied records. It does not run an LLM, access business systems, assess natural-language equivalence or make a real release decision.

For the exercise, explain how you would produce independently checked versions of these records in your application. Keep reviewer identity and evidence references restricted; do not transfer a customer-specific exception into general training data. Use a separately selected, independently labelled sample, including accepted answers, to evaluate a new version of the system. See [Google's discussion of label quality and human raters](https://developers.google.com/machine-learning/crash-course/categorical-data/issues) and the related [case-level split lesson](/labs/ai-ready/engineering/split-by-case-not-by-row/).

**Next:** [Return to Module 3](/labs/ai-ready/video-lessons/#3-measure-and-improve-the-whole-agent).

## Update log

- 2026-12-25: Expanded the spoken lesson; separated applicable policy, supplied context, later changes and scoped approval. Added local routing checks and negative controls while retaining the original exercise. No model or business system was exercised.
