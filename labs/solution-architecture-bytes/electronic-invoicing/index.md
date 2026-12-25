---
layout: solution-study
breadcrumb_label: Electronic invoicing
study_sections:
  - id: what-evidence-does-finance-need
    label: Local requirements
  - id: architecture
    label: Systems and ownership
  - id: trace-a-rejected-invoice
    label: Delivery flow
    exercise: true
  - id: would-i-roll-this-out-to-a-second-country
    label: Country expansion
  - id: study-title
    label: Practice questions
title: Electronic invoicing from SAP S/4HANA through Peppol
description: Design a one-country pilot for SAP Document and Reporting Compliance and Peppol. Trace rejected invoices,
  correction responsibilities and transport evidence.
permalink: /labs/solution-architecture-bytes/electronic-invoicing/
author: Dzmitryi Kharlanau
content_model: architecture
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_modified_at: '2026-12-25'
last_reviewed: '2026-12-16'
review_method: Agent editorial review of linked product scope and illustrative decisions. No customer deployment,
  delivery metrics or tenant tests are claimed.
search_intent: Electronic invoicing from SAP S/4HANA through Peppol architecture, pilot size and delivery risks
career_impact: mapped
career_skills:
  - sales-billing
  - integration-observability
  - lead-evidence
tags:
  - enterprise-architecture
  - sap-s4hana
  - solution-design
hide_global_cta: true
structured_data:
  type: TechArticle
source_links:
  - title: Submitting Electronic Customer Invoices Using SAP Document and Reporting Compliance, Cloud Edition
    url: https://help.sap.com/docs/SAP_S4HANA_CLOUD/b8c08e0197454541a11f8d46ef1ab96e/c2d4698378514b6b88d8b17c8c17b178.html?locale=en-US
  - title: Peppol BIS Billing
    url: https://docs.peppol.eu/poacc/billing/3.0/2026-Q4/bis/
related:
  - /labs/solution-architecture-bytes/invoice-intake/
  - /labs/solution-architecture-bytes/enterprise-document-management/
# ai-discovery-managed:start
primary_topic: "sap-architecture-decisions"
ai_sidecar: "/ai/pages/labs--solution-architecture-bytes--electronic-invoicing.json"
entity_mentions:
  - "sap-s4hana"
semantic_links:
  - type: "parent_context"
    title: "Solution Architecture Bytes — enterprise solution studies"
    url: "/labs/solution-architecture-bytes/"
  - type: "related_topic"
    title: "Supplier invoice intake and matching in SAP S/4HANA"
    url: "/labs/solution-architecture-bytes/invoice-intake/"
  - type: "related_topic"
    title: "Document management for 65,000 users: architecture and sizing"
    url: "/labs/solution-architecture-bytes/enterprise-document-management/"
# ai-discovery-managed:end
---
# Electronic invoicing from SAP S/4HANA through Peppol

{% include labs/solution-byline.html %}

An electronic invoice has to remain traceable from the financial document that created it to the evidence of its delivery and processing. That is the principle I would take into an e-invoicing design, because the word sent can describe several very different stages of a financial process.
{: .journal-lead}

Imagine that a buyer calls about invoice one hundred and eighty-four. The billing clerk can open the invoice in SAP. The integration provider can produce a technical receipt. The buyer's payables team cannot find the invoice. On our side everything looks green, and the customer says that nothing has arrived. Which of these people has the wrong information?

Perhaps all of them are describing their own part of the process correctly. The billing clerk knows the source document exists. The provider may know that a message was delivered to an access point. The buyer's accountant needs to know whether that invoice has entered the process that checks and pays it. We need an architecture capable of explaining the difference.

## What evidence does Finance need?
{: #what-evidence-does-finance-need}

I would start by agreeing the scope with the local finance and tax owners. Which legal entity creates the invoice, which kind of transaction is it, which document profile is applicable, where must it be submitted, and what evidence must be retained? How should an incorrect invoice be corrected? Those are not decisions that an integration consultant should make by selecting a convenient message format.

For this study, assume that those owners have approved one electronic invoicing route using Peppol for two recipients. We are looking at the engineering of that route, not determining the obligations of any particular country. A different jurisdiction or transaction type may require tax reporting, clearance before exchange, a different document format or a different correction process. The legal and tax decision belongs to the competent owners, supported by the current authoritative requirements.

What is an electronic invoice in this context? It is not just a PDF attachment sent by email. A structured business document represents the seller, buyer, invoice identifier, dates, amounts, currency, tax information and lines in a format that another system can process. In a Peppol Billing scenario the relevant business interoperability specification, often called BIS, defines how those elements and their relationships are to be represented. The agreed profile and its rules matter as much as the file format.

An XML document can be well formed and still be unsuitable for the buyer. The recipient identifier might use a scheme that does not identify the intended endpoint. The amounts might not satisfy the required arithmetic or rounding rule. A field may exist but be unsuitable for the intended transaction. I would separate structural validation, business rule validation and the check that we have the correct business recipient.

In [Peppol BIS Billing]({{ page.source_links[1].url }}) we can find the versioned rules, code lists and document requirements. I would pin the profile and rule release actually agreed for the pilot, and make a small reference set of invoices and credit notes with independently specified expected validation results. Include an invalid example for every important rule. A validation result under a newer profile should not silently replace the historical result obtained under the profile actually used.

SAP describes [electronic customer invoice submission using the Peppol Exchange process]({{ page.source_links[0].url }}) in SAP Document and Reporting Compliance, cloud edition. In a supported SAP scenario, a source document can be represented as an electronic document, mapped to the required format, and submitted through the configured service. We would verify which SAP edition and country process are supported and which configuration, authorisations and onboarding activities are required. A product description is a starting point for design, not a demonstration that a particular tenant is ready.

## What did the recipient actually receive?
{: #architecture}

I would split the architecture into the financial source, the electronic document process, the exchange service and the receiving organisation. In our case S/4HANA Billing owns the original invoice. The electronic document process is responsible for creating and validating the exchange representation and maintaining processing status. The exchange service handles the route into the network. The receiving organisation owns its own intake, invoice matching and approval process.

{% include labs/solution-architecture.html %}

A typical Peppol exchange uses a four-corner structure. The seller submits the document through its access point, which communicates with the buyer's access point. That access point makes the document available to the receiving organisation using its agreed connection. The recipient's participant identifier and supported document process are important to choosing the correct route. An email address or a customer number in our ERP is not automatically an authorised network endpoint.

The four-corner picture helps me explain what a receipt means. The service sending the message might know that it has handed the message to another access point. That does not necessarily establish that the buyer has imported the invoice into Accounts Payable. A [Peppol message-level status](https://docs.peppol.eu/edelivery/specs/mls/v1.1.0/mls/spec/) concerns message handling and can provide more specific delivery evidence where the applicable profile supports it. A [Peppol invoice response](https://docs.peppol.eu/poacc/upgrade-3/2026-Q4/profiles/63-invoiceresponse/) concerns the recipient's business processing. Whether such a response is required or available depends on the agreed process. Never assume it will arrive for every invoice.

The easiest mistake here is to take whatever status the last component reports and make it the status of the invoice. I would instead record what is known at each layer. The original financial document has an identity. The generated electronic payload has its own version and reference to that document. Each transmission attempt has a separate identity. Each response identifies the attempt or document to which it relates. The three histories need to be related, but they must not be merged into one mutable value.

The mapping should preserve the financial meaning of the source. If the billing document was issued in euros for a certain quantity, tax amount and total, an integration retry should not introduce a new calculation or silently fix the commercial terms. If a routing-only correction is allowed, it may be possible to prepare another version of the exchange representation. A change to the actual invoice may require a controlled financial correction instead. That distinction must be defined by Finance for the particular transaction. An integration operator should not be able to decide it by editing XML.

## Trace a rejected invoice
{: #trace-a-rejected-invoice}

<figure class="atlas-process-map" aria-labelledby="case-flow">
  <figcaption id="case-flow">Where invoice 184 can get stuck</figcaption>
  <ol class="atlas-process-map__steps">
    <li><strong>S/4HANA Billing</strong><span>Invoice 184</span><small>Retain the billing identity, amount and customer. Restrict correction rights to authorised staff.</small></li>
    <li><strong>Electronic document</strong><span>Validation</span><small>Check the intended participant and profile. Save the rejected field and the applicable rule.</small></li>
    <li><strong>Access point</strong><span>Attempt A1</span><small>Link provider evidence to this attempt. After investigation, send a permitted correction as A2.</small></li>
    <li><strong>Receivables</strong><span>Buyer response</span><small>Record the recipient’s outcome if available. Keep missing business responses visible for follow-up.</small></li>
  </ol>
</figure>

{% include labs/solution-choice.html %}

Here is a useful recovery rehearsal. The electronic representation of invoice one hundred and eighty-four contains a participant identifier with a wrong scheme. Its first submission attempt is A1. Suppose the applicable validation service rejects the payload and can establish that it did not send the document on to the recipient. An analyst should preserve that rejection, identify the rule that failed and determine which owner can correct the problem. If it is a permitted routing-only correction, an authorised operator can regenerate the representation and submit an approved attempt A2. Finance should still see both attempts, not a new financial invoice for the same amount.

Now change only one detail in the story. The sender waited for a receipt from the provider, but the response never arrived. The document may have been delivered before the connection failed. Our application does not know. Automatically sending another invoice as a completely new operation could create a duplicate in the recipient's workflow.

This is why I would separate a known rejection before delivery from an unknown outcome. In the unknown case, check the provider's durable status using the original operation or message reference. If the exchange contract supports safe replay with the same operation identity and immutable payload, test that behaviour. If we cannot establish the result or rely on a documented duplicate-prevention mechanism, we need an exception workflow, not another independent submission. Never rely on our own assumption that a remote system will discard a duplicate.

For observability, I would record the document reference, the attempt ID, the profile and payload version, the destination, a digest of the payload, and the observed response classifications. Keep the actual documents and the authority to view them under the approved retention and access policy. An ordinary integration log need not contain a complete invoice with bank details or tax identifiers. A separate authorised evidence store may be required for audit and legal purposes.

A later response must also be matched carefully. If A1 failed and A2 has since been accepted for transport, an old A1 message must not downgrade A2's status or change the invoice's financial meaning. Conversely, a correct A2 transport receipt cannot turn A1 into a successful submission in the history. An operator should be able to reconstruct both attempts without asking a developer to retrieve an overwritten log.

One practical approach is to keep append-only attempt evidence and obtain current views from those records with explicit state transitions. Use a durable key for each authoritatively created submission and prevent two workers from independently creating conflicting attempts. An outbox can help record the intention to publish in the same local transaction as the relevant application state, where that pattern fits. It cannot determine whether an invoice was processed by the recipient. The provider and business responses are still required for that question.

When the recipient reports a business rejection, do not treat it as an ordinary network retry. A document might have passed structural validation and reached the buyer, yet be disputed because it does not match the purchase order. That is a business exception with an owner in Finance or Sales, not a reason for middleware to resend the same content every few minutes.

## Would I roll this out to a second country?
{: #would-i-roll-this-out-to-a-second-country}

I would keep the first pilot deliberately small: one approved entity, two recipients, a few meaningful document types and an agreed response policy. Start by verifying the mapping and validation under the pinned profile, then test a valid invoice, a permitted correction, a credit note, a known rejection before delivery, an uncertain transmission and a late response. Have the receiving side confirm what appears in its own process. The exercise is incomplete if the sender simply observes green transmission statuses.

Measure the number of invoices with unresolved delivery evidence, the time to resolve exceptions, and the kinds of issues that require changes to financial data. If the recipient's business response is not expected under the selected process, do not make a missing response count as a business rejection. Instead, define the additional checks that the finance team will perform when a customer says it did not receive the invoice.

For a second country, some architecture elements are reusable: document identities, access boundaries, attempt histories, support workflows and evidence reconciliation. The country-specific process is not a configuration detail I would copy blindly. Reopen the tax owner's decision on scope, the exchange or clearance route, validation profile, correction procedure, evidence requirements and applicable rules. The [country rollout example in the research register](/labs/solution-architecture-bytes/market-demand/#md-007) is useful for framing that review, not for declaring legal readiness.

There is a design choice about where to keep the detailed exchange state. In a supported SAP Document and Reporting Compliance scenario, prefer the standard electronic document lifecycle and document flow rather than building a duplicate invoice application. If an external exchange provider needs to own additional routing and response detail, keep its durable references and make the reconciliation view accessible to Finance. The external option may accommodate another agreed route, but the downside is another operational boundary: someone must reconcile source and provider state, manage changes to message profiles, and recover after a missing receipt. For either option, confirm who can recover an unknown attempt and what references the operator can search. Do not select a provider simply because its dashboard has more statuses.

Before selecting an additional provider, give each candidate the same prepared attempt history and ask it to reconstruct the exchange. Can it show when the invoice was submitted, which destination and version it used, why A1 failed, and what evidence exists for A2? Can the business export the relevant evidence without an expensive manual support case? Compare the engineering effort and operational workload, not simply the number of supported countries.

The memory cue is source, representation, transmission, response. The source tells us what Finance issued. The representation tells us what we prepared. The transmission tells us where it reached. The response tells us what the recipient reported, if one is available. If we keep those answers distinct, an accountant and an integration engineer can discuss the same invoice without mistaking a transport receipt for financial acceptance.

## After listening: distinguish transport and business evidence

This sequential Python exercise models a narrow example, not actual provider response codes or a legal correction procedure. Assume that the evidence was independently authenticated and interpreted under the agreed route, and that Finance has defined which correction is allowed. A message identified as not forwarded must actually establish that result, not merely report an unclassified transport error. A provider receipt followed by a definitive not-forwarded result is consistent; a verified delivery indication together with a definitive not-forwarded result requires investigation. The exercise deliberately does not model safe replay, transmission, concurrent writes, a real payload, business corrections or payment.

Save this as `attempt_evidence.py` and run `python3 attempt_evidence.py`. Predict the outcomes for a lost response, a provider receipt without business acceptance and a late response to another attempt.

```python
"""Offline classification of scoped exchange evidence, not a Peppol adapter."""
from dataclasses import dataclass, replace

@dataclass(frozen=True)
class Attempt:
    invoice: str
    attempt: str
    payload: str
    destination: str

@dataclass(frozen=True)
class Evidence:
    attempt: Attempt
    kind: str

TRANSPORT = {"not_forwarded", "provider_received", "recipient_delivered"}
BUSINESS = {"business_accepted", "business_disputed"}

def classify(a, evidence):
    matching = [e.kind for e in evidence if e.attempt == a]
    transport = set(matching) & TRANSPORT
    business = set(matching) & BUSINESS
    contradictory = (
        ("not_forwarded" in transport
         and ("recipient_delivered" in transport or business))
        or len(business) > 1
    )
    if contradictory:
        return "conflict", "review"
    if "not_forwarded" in transport:
        delivery = "known_not_forwarded"
    elif "recipient_delivered" in transport:
        delivery = "recipient_delivered"
    elif "provider_received" in transport:
        delivery = "provider_received"
    else:
        delivery = "unknown"
    # These labels represent separate observed evidence, not an inferred payment.
    result = next(iter(business)) if business else "unknown"
    return delivery, result

def may_create_correction(a, evidence, approved_routing_only):
    delivery, result = classify(a, evidence)
    return approved_routing_only and delivery == "known_not_forwarded" and result == "unknown"

if __name__ == "__main__":
    a1 = Attempt("184", "A1", "digest1", "buyer1")
    a2 = Attempt("184", "A2", "digest2", "buyer1")
    reject = Evidence(a1, "not_forwarded")
    received = Evidence(a1, "provider_received")
    delivered = Evidence(a1, "recipient_delivered")
    accepted = Evidence(a1, "business_accepted")
    disputed = Evidence(a1, "business_disputed")
    assert classify(a1, []) == ("unknown", "unknown")
    assert classify(a1, [reject]) == ("known_not_forwarded", "unknown")
    assert classify(a1, [received]) == ("provider_received", "unknown")
    assert classify(a1, [delivered]) == ("recipient_delivered", "unknown")
    assert classify(a1, [delivered, accepted]) == ("recipient_delivered", "business_accepted")
    assert classify(a1, [delivered, disputed]) == ("recipient_delivered", "business_disputed")
    assert classify(a1, [received, received]) == ("provider_received", "unknown")
    assert classify(a1, [received, reject]) == ("known_not_forwarded", "unknown")
    assert classify(a1, [reject, delivered]) == ("conflict", "review")
    assert classify(a1, [accepted, disputed]) == ("conflict", "review")
    assert classify(a1, [reject, accepted]) == ("conflict", "review")
    assert classify(a1, [Evidence(replace(a1, invoice="185"), "not_forwarded")]) == ("unknown", "unknown")
    assert classify(a1, [Evidence(replace(a1, payload="wrong"), "not_forwarded")]) == ("unknown", "unknown")
    assert classify(a1, [Evidence(replace(a1, destination="buyer2"), "not_forwarded")]) == ("unknown", "unknown")
    assert classify(a2, [reject]) == ("unknown", "unknown")
    assert may_create_correction(a1, [reject], True)
    assert not may_create_correction(a1, [reject], False)
    assert not may_create_correction(a1, [], True)
    assert not may_create_correction(a1, [received], True)
    assert not may_create_correction(a1, [disputed], True)
    assert not may_create_correction(a1, [reject, delivered], True)
    history = [Evidence(a2, "recipient_delivered"), reject]
    assert classify(a2, history) == ("recipient_delivered", "unknown")
    assert classify(a1, history) == ("known_not_forwarded", "unknown")
    print("23 illustrative evidence checks passed")
```

The script should print 23 checks passed. To challenge the design, match evidence only by invoice rather than exact attempt and its payload and destination; allow a new correction after an unknown result; or infer business acceptance from recipient delivery. Each of these faulty versions fails an assertion. This is only a local exercise in classifying evidence. Rehearse the real message formats, access controls, authoritative status lookups, supported retry behaviour and permitted correction procedure before production use.

## Update log

- 25 December 2026: Expanded the spoken architecture study on source and electronic document identity, Peppol exchange evidence, recovery and scoped rollout decisions. Added a local 23-assertion evidence classification example.
