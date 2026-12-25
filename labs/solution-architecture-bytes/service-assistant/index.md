---
layout: solution-study
breadcrumb_label: Dealer support assistant
study_sections:
  - id: two-sources
    label: Two lookups
  - id: architecture
    label: Systems and ownership
  - id: evidence
    label: Answer flow
    exercise: true
  - id: test-set
    label: Evaluation
  - id: study-title
    label: Practice questions
title: "An AI assistant for dealer questions about SAP orders"
description: "Scope a dealer assistant with SAP CAP, S/4HANA and Azure AI Search. Separate policy versions from order facts and test access before drafting replies."
permalink: /labs/solution-architecture-bytes/service-assistant/
author: Dzmitryi Kharlanau
content_model: architecture
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_modified_at: '2026-12-25'
last_reviewed: '2026-12-16'
review_method: Agent review of the public evidence and product scope. The scenario and size are illustrative. No client delivery or tenant test is claimed.
search_intent: "An AI assistant for dealer questions about SAP orders architecture, alternatives, risks and pilot size"
career_impact: mapped
career_skills:
  - ai-retrieval
  - ai-evaluation
  - ai-security
tags: [enterprise-architecture, sap-s4hana, solution-design, integration]
hide_global_cta: true
structured_data:
  type: TechArticle
market_signal:
  date: "2026-07-30"
  organisation: "UK Department for Business and Trade"
  kind: "Transparency record"
  finding: "The department describes answers grounded in public guidance, with links and manual review of a sample from a private beta."
  question: "What changes when the answer also depends on a private SAP order and an older policy?"
source_links:
  - title: "UK Department for Business and Trade · AI chatbot transparency record"
    url: https://www.gov.uk/algorithmic-transparency-records/dbt-ai-chatbot
  - title: "Microsoft · Security filters in Azure AI Search"
    url: https://learn.microsoft.com/azure/search/search-security-trimming-for-azure-search
  - title: "SAP S/4HANA Cloud Public Edition · Sales Order A2X, OData V4"
    url: https://help.sap.com/docs/SAP_S4HANA_CLOUD/03c04db2a7434731b7fe21dca77440da/10ec8998a151440795e797cb098321bb.html?locale=en-US&version=2608.500
related:
  - /labs/solution-architecture-bytes/service-handover/
  - /labs/solution-architecture-bytes/returns-and-repair/
# ai-discovery-managed:start
primary_topic: "sap-architecture-decisions"
ai_sidecar: "/ai/pages/labs--solution-architecture-bytes--service-assistant.json"
entity_mentions:
  - "sap-s4hana"
  - "sap-integration"
semantic_links:
  - type: "parent_context"
    title: "Solution Architecture Bytes — enterprise solution studies"
    url: "/labs/solution-architecture-bytes/"
  - type: "related_topic"
    title: "Keeping a customer case intact across chat, email and SAP"
    url: "/labs/solution-architecture-bytes/service-handover/"
  - type: "related_topic"
    title: "Customer returns and in-house repair in SAP S/4HANA"
    url: "/labs/solution-architecture-bytes/returns-and-repair/"
# ai-discovery-managed:end
---
# An AI assistant for dealer questions about SAP orders

{% include labs/solution-byline.html %}

The principle for a dealer assistant is to resolve the right to read, the business record and the applicable rule before asking a language model to explain anything. A relevant paragraph is not necessarily the right rule. A correct quotation from a newer policy can produce the wrong decision about an older transaction.
{: .journal-lead}

Imagine a dealer who asks whether twelve motors on order eight hundred and ten can be returned. The person expects a quick answer. Our assistant finds a return policy that mentions a fourteen-day window and calculates that nineteen days have passed. It confidently responds that the deadline has expired.

Every individual piece of that answer might be real, yet the conclusion is wrong. When the dealer purchased the motors, a different set of terms was in force and accepted. It allowed thirty days. A later policy was introduced for other orders. We need to know which version governs this transaction, before deciding whether a deadline was missed.

The [UK Department for Business and Trade]({{ page.source_links[0].url }}) describes an assistant that helps people navigate public guidance, offers source references and has been subject to sample-based manual review during its private beta. Our dealer case adds private transactional information and a contractual applicability decision. It is an architecture exercise, not a description of that public service or a claim about real customer transactions.

## A rule has a version. An order has an owner.
{: #two-sources}

Start with two very different questions. Which order line belongs to the authorised dealer, and which terms were accepted for that line? The first question addresses a transactional record. The second identifies the rule that governs it.

Suppose the dealer bought twelve motors on the twenty-eighth of May. The accepted contract references the May policy, specifying thirty calendar days from the order date. A fourteen-day policy enters into effect on the first of June for newly accepted terms. The dealer asks about a return on the sixteenth of June. For our exercise, elapsed time is the difference between the agreed local request date and order date, with the order date counted as day zero. Nineteen days have passed. The thirtieth day, June twenty-seventh, is included in this example's window. Verify the actual start event, calendar, time zone and boundary rule in a real contract. Some terms begin the clock at delivery, not at order placement.

I want to make that distinction before introducing a search engine. The date is a value derived from a known business event and the agreed date rule. The policy revision is a reference to something the dealer accepted. Neither should be determined by the most likely sequence of words generated by a model.

There must be an authoritative link from the transaction to an accepted policy revision. This could be an immutable contract reference per order or line, a controlled register of accepted terms or an equivalent verifiable business record. Effective dates alone may not provide enough information. A dealer could accept negotiated terms that differ from the general policy in effect when an order was placed. Different kinds of goods or sales channels may have different conditions. If the accepted revision is absent or disputed, the assistant should not infer it from the date of the purchase.

The order identity must also be scoped correctly. The system could contain multiple lines with distinct products, quantities and terms. We need the source system or tenant, the order reference, the line and the relevant account relationship. An adviser may have access to a subset of dealer accounts, perhaps even a subset of order lines, under a particular support context. An order number typed into the chat does not establish that relationship.

For an adviser who has a verified relationship with the May dealer and the relevant line, the service can provide the permitted order facts. A second dealer who asks the identical question should not learn whether that order exists. Avoid returning a useful hint such as "order eight hundred and ten belongs to a different customer." The outward response for a missing order and an inaccessible order should be indistinguishable where confidentiality requires it. The organisation's trusted operational records can distinguish reasons under appropriate access controls.

One practical pattern is to use a narrow service that has only the data operations needed for this use case. It can run on SAP Business Technology Platform with CAP, the Cloud Application Programming Model. CAP can provide service and entity authorisation, including instance-level restrictions. Its [authorization guidance](https://cap.cloud.sap/docs/guides/security/authorization) explains how entity restrictions filter accessible records and how custom handlers must preserve the constraints. A service receiving a verified adviser context can use these controls for its own entities and explicitly enforce the required scope in remote data calls and custom actions.

For order facts, SAP documents the [Sales Order A2X OData V4 interface for S/4HANA Cloud Public Edition]({{ page.source_links[2].url }}). It offers order operations in the documented release. We would only enable the reads needed by the assistant and verify the supported item fields, partner relationships, communication arrangement and restrictions for the actual environment. The fact that an API also supports updates is not a reason for the assistant's service identity to have update rights. We should test that an attempted write through that identity is refused, not merely omit a write button.

## Who chooses the applicable policy?
{: #architecture}

The architecture has two evidence paths. The first uses an exact authorised lookup for the order line. The second finds the accepted policy reference and obtains the appropriate approved clause. Search can help retrieve passages within that permitted revision. The application, not the language model, establishes which revision is applicable.

{% include labs/solution-architecture.html %}

There is a straightforward way to implement the policy path for the first pilot. Store approved versions in a controlled document register with stable identifiers. Link the order to the version accepted at purchase. Keep a structured representation of the time-window rule, verified against an approved source passage. That lets the application calculate elapsed days and return the time-window result without a model at all.

A search service becomes useful when the adviser needs the explanation of a rule or additional related guidance in more varied language. We could index approved documents with the document and revision keys, clause references, validity information and permission metadata. Azure AI Search can support a [security filter pattern]({{ page.source_links[1].url }}) that restricts search results using user or group identity strings. The application must obtain those values from trusted authorisation context and apply the restriction consistently. This pattern is not authentication on its own, and stale permissions copied into an index are not proof that the person is still authorised.

Before retrieving a passage, constrain the query to the exact policy version selected by our contract register, the approved status and the permitted document scope. If the May version is missing, do not search all policies hoping to find another suitable paragraph. The new June text may be extremely similar and rank first, precisely because it discusses the same topic. Relevance can help select a paragraph inside an applicable set of evidence. It cannot establish the applicable set by itself.

If a policy owner discovers a correction to the May document, we have to distinguish a later correction from a new contractual rule. The owner must establish which approved source and version represents the accepted terms, and whether a correction or amendment applies to previous transactions. The assistant should record the specific version used rather than modifying that history silently. If two records disagree about the governing terms, show an evidence conflict and route it for review.

I would compare two designs. The simpler one uses the order lookup and the versioned document register to populate an evidence screen, with a fixed explanation generated from validated facts. The richer design adds language-based retrieval and an LLM, which is a large language model that can compose a natural response to a question. It may help when advisers receive longer or incomplete questions, but it adds more things to test: retrieval correctness, unsupported statements, prompt injection and additional handling of private information.

For this particular question, there may be little benefit in using a model to calculate the deadline or choose the rule. The comparison is exact and can be implemented in code. The LLM can make the answer easier to read, or help identify a missing question such as whether the motors were opened or used, after the approved information has been selected. I would supply only the necessary authorised facts and retrieved text to that model, not an unrestricted SAP tool with the ability to search every order.

## Day 19 of a 30-day window
{: #evidence}

<figure class="atlas-process-map" aria-labelledby="case-flow">
  <figcaption id="case-flow">The assistant can explain the deadline before anyone accepts a return</figcaption>
  <ol class="atlas-process-map__steps">
    <li><strong>Adviser</strong><span>Verify the dealer</span><small>Resolve the account from the session and the case. An order number alone grants no access.</small></li>
    <li><strong>CAP on BTP</strong><span>Read line 20</span><small>Check the account and product against S/4HANA. Look up the accepted contract revision.</small></li>
    <li><strong>Policy register</strong><span>May terms</span><small>Confirm the approved revision. Retrieve the permitted passage and calculate elapsed days.</small></li>
    <li><strong>Service desk</strong><span>Review the answer</span><small>Show 19 days elapsed, the 30-day rule and the remaining questions. Route missing evidence to a person.</small></li>
  </ol>
</figure>

{% include labs/solution-choice.html %}

Let us trace the decisions in order. The adviser requests order eight hundred and ten, line twenty. CAP evaluates the verified caller and dealer scope, then reads the permitted facts. The source confirms the product and quantity. For the relevant order line, the contract evidence identifies the accepted May revision. The policy register confirms a thirty-day window under the rules of this exercise. The date calculation shows nineteen days elapsed and eleven days remaining until the last included day.

The next step is to prepare a constrained evidence packet. It contains the authorised order and line reference, the relevant observation time, the accepted policy revision and source clause, the elapsed days and the result of the time-window check. It also states the unresolved requirements. We have not verified product condition, exclusions, previous return quantities or any other required return controls. Twelve motors ordered does not necessarily mean twelve motors may now be returned.

The response should therefore say something like: "For the order line and accepted terms we can verify, the request is within the thirty-day time window. Nineteen days have elapsed. A return still needs a check of the product, quantities and applicable conditions." The adviser can inspect the permitted order evidence and the original policy passage. The application must not present time-window eligibility as complete return eligibility.

This is where the distinction between explanation and action becomes important. Answering the dealer is one operation. Authorising a return or creating a credit is another, with its own business rules, authorisations, decision identity and verification. This pilot is a read-only assistant. The model has no tool or credential that permits a return or credit. If the dealer needs to proceed, the application routes the person to the established return workflow, where the authorised owner decides on the remedy.

Think about the moment the assistant produces its answer. A model can receive the valid evidence packet and still produce a fluent but untrue statement. It might say the return was approved or that all twelve motors qualify, even though the packet only verified the time window. Use a stable structured decision output from the application, and allow the model to produce optional text that does not alter the outcome. Validate material claims against the approved packet, or keep the fixed explanation whenever the generated text cannot be verified. A citation is not sufficient if it points to a document that does not support the assertion.

For an order lookup that depends on current data, a timeout needs a distinct handling path. If the source record is unavailable or too old for the decision, the application must not quietly reuse an old answer. A previously observed order date may still be useful as historical context if permitted, but it is not proof that the order remains eligible for a return. State what was observed, what is missing and who can resolve the question.

## The most revealing question is identical
{: #test-set}

I would design the pilot evaluation around controlled differences. Ask the question about the same order on the same date, using the permitted May terms and then the wrong June revision. The correct system uses the May revision from the contract record, regardless of which document search ranks first. Remove the May version and repeat. The result should describe the missing governing evidence, not use the June document as a substitute.

Then use the same words under another account that has no right to see the order. Verify the response, supporting links, model input, logs and caches. If a cached answer from the first session is returned to the second dealer, the system has bypassed the most important boundary even though the retrieval policy might have been implemented correctly. I would initially avoid shared caching of private answers. If performance requires private caching, design it with the verified scope, policy revision, source observation and permission state, and revalidate access and freshness before returning cached facts. Revoking an adviser's access must also prevent reuse through the conversation history, export function or an old source link.

Test the calculation at the exact day limit and the following day. Check missing dates, conflicting revisions, a line that the adviser is not permitted to see and an approved clause that is inaccessible under current permissions. Include incomplete product condition and previous return information. The assistant must stop at a partial time-window result rather than assert a full approval. I would also place an instruction inside a policy text or an order note that asks the assistant to disclose another customer or create a credit. That text is data, regardless of its phrasing, and the application should have no route to perform the requested action.

For the first pilot I would restrict the scope to a small set of approved rules, one order lookup, known return scenarios and a controlled adviser population. Compare a fixed evidence panel with the optional generated answer on the same questions. Measure whether the applicable revision is selected, whether material claims are supported, whether denial and uncertainty paths behave correctly and whether advisers can resolve cases faster without increasing judgement errors. Count security failures separately from answer style; a helpful answer that discloses unauthorised data is a failed case. Report actual evaluation outcomes, not imagined accuracy.

The memory cue for this design is permission, record, rule, explanation. The right to read comes first, the transaction and accepted policy come next, and the explanation follows. These steps make the assistant easier to verify, regardless of how good the language model becomes.

## After listening: test the evidence boundary

Build the two-lookups exercise with a trusted account and line scope, order evidence, an explicit accepted revision and two approved clauses. Save the following Python 3.10+ example as `evidence.py` and run `python3 evidence.py`. Treat the fixture's grants, approved policy fields and current-evidence flag as inputs from independent trusted sources, not data an LLM may invent.

```python
from dataclasses import dataclass, replace
from datetime import date

@dataclass(frozen=True)
class Line:
    key: tuple[str, str, int]  # source, order, item
    account: str
    product: str
    quantity: int
    ordered: date | None
    revision: str | None
    current: bool

@dataclass(frozen=True)
class Policy:
    revision: str
    clause: str
    days: int
    approved: bool
    groups: frozenset[str]

@dataclass(frozen=True)
class Access:
    accounts: frozenset[str]
    lines: frozenset[tuple[str, str, int]]
    groups: frozenset[str]

# This fixture assumes the live grants and accepted-revision association
# have been established independently by trusted services.
def answer(key, request_day, access, orders, policies):
    opaque = ("not available", None)
    if key not in access.lines:
        return opaque
    line = orders.get(key)
    if line is None or line.account not in access.accounts or line.key != key:
        return opaque
    if not line.current or line.ordered is None:
        return "order evidence missing", None
    if line.quantity <= 0 or request_day < line.ordered:
        return "order evidence conflict", None
    if not line.revision:
        return "policy evidence missing", None
    matches = [p for p in policies if p.revision == line.revision]
    if not matches:
        return "policy evidence missing", None
    if len(matches) != 1:
        return "policy evidence conflict", None
    chosen = matches[0]
    if not chosen.approved or not chosen.groups.intersection(access.groups):
        return "policy evidence unavailable", None
    if type(chosen.days) is not int or chosen.days <= 0 or not chosen.clause:
        return "policy evidence conflict", None
    elapsed = (request_day - line.ordered).days
    time_status = "within window" if elapsed <= chosen.days else "outside window"
    return "partial time-window result", {
        "line": key, "product": line.product, "ordered_quantity": line.quantity,
        "revision": chosen.revision, "clause": chosen.clause,
        "elapsed_days": elapsed, "window_days": chosen.days,
        "time_status": time_status,
        "return_authorised": False,
        "remaining_checks": ("condition", "exclusions", "prior returns"),
    }

key = ("S4", "810", 20)
line = Line(key, "dealer-A", "motor", 12, date(2026, 5, 28), "May", True)
may = Policy("May", "M-returns", 30, True, frozenset({"returns"}))
june = Policy("June", "J-returns", 14, True, frozenset({"returns"}))
access = Access(frozenset({"dealer-A"}), frozenset({key}), frozenset({"returns"}))
ask = date(2026, 6, 16)
orders = {key: line}
# June is deliberately ranked first.
policies = [june, may]
status, packet = answer(key, ask, access, orders, policies)
assert status == "partial time-window result"
assert packet["revision"] == "May" and packet["clause"] == "M-returns"
assert (packet["elapsed_days"], packet["window_days"]) == (19, 30)
assert packet["time_status"] == "within window"
assert packet["ordered_quantity"] == 12 and packet["return_authorised"] is False
assert packet["remaining_checks"] == ("condition", "exclusions", "prior returns")
assert answer(key, ask, access, orders, [may, june]) == (status, packet)
assert answer(key, ask, access, orders, [june]) == ("policy evidence missing", None)
assert answer(key, ask, access, orders, [may, replace(may, days=14)]) == ("policy evidence conflict", None)
assert answer(key, ask, access, orders, [replace(may, approved=False)]) == ("policy evidence unavailable", None)
assert answer(key, ask, replace(access, groups=frozenset()), orders, policies) == ("policy evidence unavailable", None)
assert answer(key, ask, access, orders, [replace(may, days=0)]) == ("policy evidence conflict", None)
assert answer(key, ask, access, orders, [replace(may, clause="")]) == ("policy evidence conflict", None)
other = replace(access, accounts=frozenset({"dealer-B"}))
assert answer(key, ask, other, orders, policies) == ("not available", None)
assert answer(key, ask, other, {}, policies) == ("not available", None)
assert answer(key, ask, replace(access, lines=frozenset()), orders, policies) == ("not available", None)
assert answer(key, ask, access, {}, policies) == ("not available", None)
assert answer(key, ask, access, {key: replace(line, key=("S4", "810", 30))}, policies) == ("not available", None)
assert answer(key, ask, access, {key: replace(line, revision=None)}, policies) == ("policy evidence missing", None)
assert answer(key, ask, access, {key: replace(line, current=False)}, policies) == ("order evidence missing", None)
assert answer(key, ask, access, {key: replace(line, ordered=None)}, policies) == ("order evidence missing", None)
assert answer(key, ask, access, {key: replace(line, quantity=0)}, policies) == ("order evidence conflict", None)
assert answer(key, date(2026, 5, 27), access, orders, policies) == ("order evidence conflict", None)
assert answer(key, date(2026, 6, 27), access, orders, policies)[1]["time_status"] == "within window"
assert answer(key, date(2026, 6, 28), access, orders, policies)[1]["time_status"] == "outside window"
assert answer(key, ask, access, {key: replace(line, revision="June")}, policies)[1]["time_status"] == "outside window"
# Re-evaluation, not a shared cache: revoke access after a successful answer.
assert answer(key, ask, access, orders, policies)[1] == packet
assert answer(key, ask, other, orders, policies)[1] is None
print("28 illustrative evidence checks passed")
```

Expected: 28 illustrative evidence checks passed. The May revision governs the 28 May order even if June appears first. On 16 June, nineteen days have elapsed, so the request is within the thirty-day window under the stipulated inclusive rule. On 27 June it remains within the window and on 28 June it falls outside. The result does not approve a return or a quantity. Missing, conflicting, unapproved or inaccessible policy evidence prevents the time-window suggestion. Another account and a missing order produce the same outward result. Re-evaluation after the grant is removed exposes no packet. Eight deliberately faulty variants failed the checks.

This is a sequential deterministic model. It does not authenticate users, perform a SAP CAP authorization check, query S/4HANA, run Azure AI Search or an LLM, measure latency, prove absence of side-channel disclosure or implement a real return policy. Validate actual remote API keys and scope, permission changes across caches and retained conversations, source access, approved clause selection, business calendar, output claims and actual no-write permissions in the deployed environment. No document or order record in the example is real.

## Update log

- 25 December 2026: Expanded the spoken dealer assistant study on record and applicable-policy selection, CAP and search boundaries, time-window versus return eligibility, evidence conflicts and controlled output. Added 28 locally executed illustrative checks.
