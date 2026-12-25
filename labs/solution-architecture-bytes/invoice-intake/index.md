---
layout: solution-study
breadcrumb_label: Supplier invoice intake
study_sections:
  - id: what-problem-is-hidden-in-the-inbox
    label: Invoice triage
  - id: architecture
    label: Systems and ownership
  - id: one-delivery-and-two-files
    label: Matching flow
    exercise: true
  - id: would-i-pay-for-extraction
    label: AI evaluation
  - id: study-title
    label: Practice questions
title: Supplier invoice intake and matching in SAP S/4HANA
description: Plan an accounts payable intake pilot for PDFs and structured invoices. Compare extraction with manual
  entry and test duplicate and receipt exceptions.
permalink: /labs/solution-architecture-bytes/invoice-intake/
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
search_intent: Supplier invoice intake and matching in SAP S/4HANA architecture, pilot size and delivery risks
career_impact: mapped
career_skills:
  - logistics-p2p
  - ai-evaluation
  - integration-ownership
tags:
  - enterprise-architecture
  - sap-s4hana
  - solution-design
hide_global_cta: true
structured_data:
  type: TechArticle
source_links:
  - title: Blocking Invoices
    url: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/af9ef57f504840d2b81be8667206d485/7870b6531de6b64ce10000000a174cb4.html
  - title: What Is SAP Document AI?
    url: https://help.sap.com/docs/document-information-extraction/document-information-extraction/using-key-features-of-sap-document-ai-workspace
related:
  - /labs/solution-architecture-bytes/electronic-invoicing/
  - /labs/solution-architecture-bytes/offline-goods-receipt/
# ai-discovery-managed:start
primary_topic: "sap-architecture-decisions"
ai_sidecar: "/ai/pages/labs--solution-architecture-bytes--invoice-intake.json"
entity_mentions:
  - "sap-s4hana"
semantic_links:
  - type: "parent_context"
    title: "Solution Architecture Bytes — enterprise solution studies"
    url: "/labs/solution-architecture-bytes/"
  - type: "related_topic"
    title: "Electronic invoicing from SAP S/4HANA through Peppol"
    url: "/labs/solution-architecture-bytes/electronic-invoicing/"
  - type: "related_topic"
    title: "Offline warehouse goods receipt with SAP S/4HANA: MDK, CAP or RAP?"
    url: "/labs/solution-architecture-bytes/offline-goods-receipt/"
# ai-discovery-managed:end
---
# Supplier invoice intake and matching in SAP S/4HANA

{% include labs/solution-byline.html %}

An invoice is a claim that money is owed. It is not proof that the claim is correct, and a machine that reads the invoice accurately does not acquire the authority to pay it. My design principle is to separate reading the document, identifying the obligation and deciding how that obligation should be handled. Each responsibility needs its own evidence.
{: .journal-lead}

Imagine an accounts payable team receiving two copies of invoice fifty-two. A supplier emails a PDF in the morning and sends a structured invoice through an electronic exchange a few minutes later. Both say fifty cases at twenty euros each. The purchase order is for fifty cases, but the warehouse has recorded forty-five. We have two messages, one possible obligation and a difference worth investigating. What should an automated system do first?

The temptation is to start with document extraction. It is easy to demonstrate a model that recognises the supplier name and the amount. However, the purchasing department may be waiting for a delivery, while an accountant may be deciding whether two documents represent the same obligation. Better extraction cannot answer those questions on its own. If we design the entire process around extraction, the system may make the easy part faster and leave the difficult part untouched.

## What problem is hidden in the inbox?
{: #what-problem-is-hidden-in-the-inbox}

Accounts payable is the business function that manages obligations to suppliers. In a traditional process, someone receives the document, checks who issued it, finds the relevant order and enters the invoice into an enterprise resource planning system. Depending on the purchase and company rules, the invoice can be checked against the purchase order and the recorded receipt. The actual posting, payment block and eventual payment have separate conditions. The person reading the invoice should not decide all these conditions merely by entering a number.

I would first observe the work at the inbox. Separate time spent entering data from time spent resolving conflicts and waiting for someone else. A clear, regular PDF may take very little time to extract, while the same document may wait two days because an item has not been received in the warehouse. If the largest problem is delayed or missing receipt records, investment in the [receipt process](/labs/solution-architecture-bytes/offline-goods-receipt/) may help more than a sophisticated extraction model.

Then I would classify the inputs. A structured invoice already carries fields with defined meaning under its agreed document format. We should parse and validate that structure directly. A PDF with a text layer can often be read without interpreting pixels. A scanned document first needs optical character recognition, usually known as OCR. OCR converts images of text into characters; extraction goes further and identifies the meaning of those characters, such as a date, an invoice reference or an amount. Modern document models may combine these tasks, but the application still needs to know which result it received and what can be trusted.

Imagine a document showing one thousand euros on the final line. The extraction service must distinguish that field from a subtotal, an amount before tax or a balance after a previous payment. The application can check an explicit arithmetic rule once it knows the currency, line values and tax treatment. If the document is ambiguous, that is a review case. I would not replace a missing field with a number that happens to make the arithmetic work.

The input contract should record the original document, its channel reference, the arrival time, the document type, the proposed fields and any fields that need review. Preserve raw values as well as their interpreted forms. For example, a decimal separator may be interpreted incorrectly when a template is applied to another supplier's layout. The reviewer needs access to the original value to understand the difference.

## Can two arrivals represent one liability?
{: #architecture}

I would treat the intake service as a record keeper and a coordinator, not a financial system. It records the original document and identifies repeated arrivals. When the document is structured, the parser provides the fields. When it is an image or a complex PDF, an extraction service provides proposed fields for review. The worklist then connects the evidence to a verified supplier and possible obligation. SAP owns the purchasing reference, the posted goods receipts, the invoice document and its payment status under the configured process.

{% include labs/solution-architecture.html %}

There are two different kinds of duplicate. If the same file arrives twice, an exact file fingerprint can show that the bytes are identical. A cryptographic hash such as SHA-256 is useful here. But the PDF and the structured message from our supplier will have different bytes. They can still refer to invoice fifty-two. We need a second level of comparison based on business identity.

A reasonable lookup key for this pilot is the receiving legal entity, verified supplier identifier, document kind and invoice reference within the agreed numbering scope. The actual duplicate policy belongs to Finance and must reflect supplier numbering conventions and the existing ERP checks. We may find that the same invoice number can legitimately appear in another company code, or that a credit note has a similar reference to an invoice. We therefore use the key to find possible obligations, not to conclude that every match is correct.

Now imagine that the two copies contain the same invoice reference but different quantities. One says fifty cases and the second says fifty individual items. The total amount is the same, but the units have a different meaning. Rather than discard one file, our worklist should show a conflict. To compare the values, we need an approved unit conversion and an understanding of which commercial document version is valid. The model cannot settle that decision by choosing the more official-looking document.

There is another important reason to keep an arrival record for each copy. A supplier may send a corrected invoice through a second channel after our clerk notices a mistake. Even if the reference looks the same, the application should not silently overwrite a document that has already been reviewed or posted. Keep previous evidence, record why the change is different, and let the responsible owner decide how the correction should proceed.

From a technical perspective, two integration workers may receive the same invoice within milliseconds. A search followed by a separate insert is vulnerable to a race: both workers may search before either creates a review item. In a pilot where the agreed key is well defined, the worklist can use a database uniqueness constraint and a transaction to create or retrieve one review candidate. This is not the same as guaranteeing one financial posting. All related arrivals must still be linked, conflicts must be visible, and ambiguous identities must be handled rather than hidden by the constraint.

To make this architecture useful for the support team, I would keep the review identifier separate from the identifier for each submission attempt to SAP. If the network times out after submission, first establish whether the invoice document already exists and how it is linked to that review. A new attempt must not create a fresh financial obligation merely because our application did not receive a response.

## One delivery and two files
{: #one-delivery-and-two-files}

Let us return to the fifty cases. We know both copies refer to the same possible liability. What should the reviewer compare with the purchase order?

The purchase order tells us what the company ordered from the supplier under agreed commercial conditions. The goods receipt tells us the quantity recorded as having been received. The invoice tells us what the supplier is charging. Comparing these three records is commonly called three-way matching. It is not a requirement for every invoice type, but it is a useful model for this purchase-order-based example.

At twenty euros per case, the invoice amount before tax is one thousand euros. The forty-five cases recorded as received represent nine hundred euros at the same price. The difference is one hundred euros, or five cases. These numbers give the team an investigation point, not a universal rule for auto-rejection. Some purchasing scenarios allow an invoice before the full delivery. Some require invoice verification against a particular goods receipt. Others have agreed tolerances and block reasons. The actual SAP settings and business process determine how the variance is handled.

<figure class="atlas-process-map" aria-labelledby="case-flow">
  <figcaption id="case-flow">What should happen to the two copies of invoice 52</figcaption>
  <ol class="atlas-process-map__steps">
    <li><strong>Intake</strong><span>PDF and structured file</span><small>Store each original with a separate arrival time and channel reference.</small></li>
    <li><strong>AP worklist</strong><span>One candidate</span><small>Link the likely duplicate to the same review. Show differing fields side by side.</small></li>
    <li><strong>SAP verification</strong><span>50 billed, 45 received</span><small>Compare the PO, receipt and invoice under the configured tolerance and verification rules.</small></li>
    <li><strong>Receiving</strong><span>Five cases open</span><small>Check the dock and the supplier’s delivery evidence. AP documents the agreed resolution before release.</small></li>
  </ol>
</figure>

{% include labs/solution-choice.html %}

What if the warehouse recorded a receipt of five more cases just after the reviewer opened the invoice? A cached screen still shows forty-five. We should keep a reference to the receipt evidence we used and check its freshness before asking SAP to perform an action. The quantities may match after the new receipt, but the reviewer might also have found a wrong price or another duplicate. Do not turn one resolved variance into approval of everything.

SAP documents [invoice blocking for variances]({{ page.source_links[0].url }}). In the relevant Logistics Invoice Verification scenario, an invoice can be posted with an associated payment block when a configured tolerance is exceeded. Posting and payment eligibility are not the same thing. The local MM and Finance owners should confirm which checks and release process apply to the deployed edition, company code and purchase type. An integration retry must not remove a block. I would require a fresh read of the authoritative SAP state before a proposed follow-up action, and keep block release outside this intake application's authority.

For the example, consider a price change from twenty to twenty-two euros per case. Even if the final five cases arrive, the price variance is still one hundred euros for fifty cases. The receipt alone cannot resolve it. The quantity and price checks need to be separate. If the purchase order itself was changed, use its effective commercial terms and the relevant invoicing rules. Avoid a comparison that uses only the invoice total or ignores which order lines were billed.

I would also include cases with receipt reversals and earlier invoices for the same order. A purchase order for fifty does not mean that all fifty may be invoiced again every time the supplier sends a document. The check depends on the invoicing reference and relevant receipt and invoice history. In a real pilot we need to test partial deliveries, multiple invoices, unit conversions, existing blocks and the effect of corrected documents. An accountant must be able to explain the result without consulting an AI model.

## Would I pay for extraction?
{: #would-i-pay-for-extraction}

[SAP Document AI]({{ page.source_links[1].url }}) offers extraction methods for business documents. An alternative is a deterministic parser or a template for stable documents, combined with human review for exceptions. A general document model may be useful for varied layouts, especially when a supplier changes the presentation frequently. I would compare these options using the same business output contract. The more complex model needs to earn its place.

Take a prepared set of one hundred historical documents with approved access. Separate electronically structured invoices from PDFs and scans, and keep supplier layouts together when reserving cases for evaluation. If a tuning example and its duplicate belong to opposite sides of a dataset split, the measured quality may be misleading. Include pages with multiple totals, different units, decimal separators and missing purchase order numbers. Preserve the initial extraction value and any reviewer correction so we can compare each candidate fairly.

An extraction confidence score is a signal about the proposed field, not an estimate that the supplier ought to be paid. In a [document review interface](https://help.sap.com/docs/SAP_DOCUMENT_AI/5fa7265b9ff64d73bac7cec61ee55ae6/view-and-edit-documents-needing-review), staff can inspect fields and their confidence. They can correct the extraction. We should still validate the commercial evidence independently. The permitted data scope, retention and feedback settings must be agreed before using any extraction service on actual supplier documents.

For cost, I would compare the end-to-end minutes and expense per invoice ready for the appropriate next review or posting decision. Suppose manual entry and review require six minutes per document. An extraction tool saves four minutes of entry but adds three minutes of correction and one minute of extra checking. There is no time saving. For a stable format where correction rarely takes place, the economics could be very different. These are example figures, not measurements. A decision requires actual observations, including error handling, service charges and the cost of retaining and protecting documents.

In the first pilot, I would keep payment release out of scope. Use read-only ERP evidence and a controlled review queue. Establish a stop condition: if two simultaneous arrivals create separate candidates for the same known obligation, if an ambiguous identity is automatically accepted, or if a retry can bypass a block, fix the control before expanding the pilot. A lower extraction error rate cannot compensate for those failures.

The mental model is read, identify, match, decide. Reading tells us what the document says. Identity tells us which obligation it may represent. Matching compares it with authoritative purchasing and receiving records. The authorised financial process decides what happens to the obligation. When we hear that invoice fifty-two has been processed, we should ask which of those four steps has actually been completed. Only then can we decide what the next useful action is.


## After listening: identify and match the invoice evidence

Run the following prepared example with Python 3. It creates a small in-memory SQLite worklist, using the pilot's agreed identity scope. For simplicity, the supplied fields are already normalised and verified; an absent identity goes to review. The unit and terms are compared, not converted. This is a test of candidate grouping and stale evidence, not a concurrency load test, a complete three-way match, a SAP interface or a payment rule.

```python
from dataclasses import dataclass, replace
from decimal import Decimal
import sqlite3

@dataclass(frozen=True)
class Arrival:
    ref: str
    scope: str
    supplier: str
    kind: str
    invoice: str
    unit: str
    quantity: int
    unit_price: str
    currency: str

    def key(self):
        return (self.scope, self.supplier, self.kind, self.invoice)

    def terms(self):
        return (self.unit, self.quantity, self.unit_price, self.currency)

db = sqlite3.connect(":memory:")
db.executescript("""
CREATE TABLE review (
  id INTEGER PRIMARY KEY, scope TEXT, supplier TEXT, kind TEXT, invoice TEXT,
  UNIQUE(scope,supplier,kind,invoice)
);
CREATE TABLE arrival (
  ref TEXT PRIMARY KEY, review_id INTEGER, unit TEXT, qty INTEGER,
  price TEXT, currency TEXT
);
""")

def intake(a):
    # Only verified, complete identities enter this pilot.
    if not all(a.key()):
        return None, "identity review"
    with db:
        db.execute("INSERT INTO review(scope,supplier,kind,invoice) VALUES(?,?,?,?) "
                   "ON CONFLICT DO NOTHING", a.key())
        rid = db.execute("SELECT id FROM review WHERE scope=? AND supplier=? "
                         "AND kind=? AND invoice=?", a.key()).fetchone()[0]
        existing = db.execute("SELECT review_id,unit,qty,price,currency "
                              "FROM arrival WHERE ref=?", (a.ref,)).fetchone()
        record = (rid, *a.terms())
        if existing is not None and existing != record:
            raise ValueError("arrival reference reused with different evidence")
        db.execute("INSERT INTO arrival VALUES(?,?,?,?,?,?) ON CONFLICT DO NOTHING",
                   (a.ref, *record))
        terms = db.execute("SELECT DISTINCT unit,qty,price,currency FROM arrival "
                           "WHERE review_id=?", (rid,)).fetchall()
        return rid, "conflict" if len(terms) > 1 else "candidate"

def compare(a, received, ordered_price, receipt_version, checked_version):
    if receipt_version != checked_version or received is None:
        return "refresh evidence", None, None
    qty_difference = a.quantity - received
    price_difference = (Decimal(a.unit_price) - Decimal(ordered_price)) * a.quantity
    return "review", qty_difference, price_difference

pdf = Arrival("mail-1", "entity-A", "supplier-A", "invoice", "52",
              "CASE", 50, "20.00", "EUR")
rid, status = intake(pdf)
assert status == "candidate"
assert intake(pdf) == (rid, "candidate")
assert intake(replace(pdf, ref="network-1")) == (rid, "candidate")
assert db.execute("SELECT COUNT(*) FROM arrival").fetchone()[0] == 2
assert intake(replace(pdf, ref="network-2", unit="EACH")) == (rid, "conflict")
assert intake(pdf) == (rid, "conflict")
assert intake(replace(pdf, ref="mail-2", scope="entity-B"))[0] != rid
assert intake(replace(pdf, ref="mail-3", kind="credit"))[0] != rid
assert intake(replace(pdf, ref="mail-4", supplier="supplier-B"))[0] != rid
assert intake(replace(pdf, ref="mail-5", supplier="")) == (None, "identity review")
try:
    intake(replace(pdf, unit="EACH"))
    raise AssertionError("reuse not detected")
except ValueError:
    pass
assert db.execute("SELECT COUNT(*) FROM review").fetchone()[0] == 4
assert db.execute("SELECT COUNT(*) FROM arrival").fetchone()[0] == 6
assert compare(pdf, 45, "20.00", 1, 1) == ("review", 5, Decimal("0.00"))
assert compare(pdf, 50, "20.00", 2, 1)[0] == "refresh evidence"
assert compare(pdf, 50, "20.00", 2, 2) == ("review", 0, Decimal("0.00"))
assert compare(replace(pdf, unit_price="22.00"), 50, "20.00", 2, 2) == (
    "review", 0, Decimal("100.00"))
assert compare(pdf, None, "20.00", 2, 2)[0] == "refresh evidence"
print("18 illustrative intake and matching checks passed")
```

Expect 18 illustrative checks to pass. The two arrivals retain separate references while sharing a candidate. A unit conflict remains visible; a different entity, supplier or document kind does not merge into that candidate. A changed receipt version needs a fresh read; matching the quantity does not resolve a price variance. Deliberately ignoring entity scope, conflicts or receipt freshness breaks the checks. No code releases an invoice or connects to SAP.

## Update log

- 25 December 2026: Expanded the spoken study on intake, obligation identity, document extraction, receipt and price variance, and the limits of payment authority. Added 18 locally executed classification and matching checks.
