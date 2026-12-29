---

layout: default
title: "SAP Order-to-Cash Process"
description: "A source-backed explanation of the SAP order-to-cash process from sales order and ATP through delivery, billing, accounting, and clearing."
permalink: /atlas/concepts/order-to-cash/
last_modified_at: 2026-12-29
schema_updated_at: 2026-12-04
atlas_section: concepts
primary_entity: sap-sales
domain: Business operations
subdomain: Sales fulfillment
concept_type: business process
sap_area: "SD / FI integration"
business_process: Order to cash
status: reviewed
verified: true
level: 2
last_reviewed: 2026-05-06
author: Dzmitryi Kharlanau

tags:
  - order-to-cash
  - sap-sd
related:
  - /atlas/concepts/sap-atp-is-not-inventory/
  - /atlas/diagnostics/sap-sales-order-block-diagnosis/
  - /services/sap-o2c-process-audit/
  - /atlas/concepts/sap-stock-exists-not-promisable/
  - /atlas/diagnostics/sap-idoc-status-diagnostics/
  - /atlas/diagnostics/sap-business-partner-replication-diagnostics/
robots: index,follow
sitemap: true
study_example:
  comparison: true
  anchor: payment-application
  name: Why can a €600 invoice still be open after a €600 payment?
  description: In this order-to-cash example the bank received €600. Subtract only the payment amount matched to the
    €600 invoice, with no discounts or other adjustments. A €500 match leaves €100 to resolve. Check for a linked residual
    item even if the original invoice shows as cleared.
  citation: https://help.sap.com/docs/SAP_S4HANA_CLOUD/918bca53037f408f91a2295d04ac16bc/279bad94d6414e05aab0cacf42eb3803.html?locale=en-US
  reference: SAP S/4HANA Cloud guidance on partial payments and residual items
  prompt: How much did finance match to this invoice?
  mode: measure
  maximum: 600
  unit: EUR matched
  remainder: EUR left
  cases:
  - label: €0
    value: 0
    finding: The bank entry alone leaves the whole invoice to reconcile.
    summary: Should we ask the customer to pay again?
    detail: First trace the payment reference to the customer account. The cash could be on account or assigned to a
      different invoice.
  - label: €500
    value: 500
    finding: The net amount left to resolve is €100.
    summary: How can a cleared invoice leave a balance?
    detail: With residual item processing, the difference becomes a new open item. With a partial payment, both the invoice
      and the payment can remain open. Also trace where the other €100 of cash went.
  - label: €600
    value: 600
    finding: The payment covers the full amount.
    summary: What proves settlement?
    detail: Follow the clearing reference in both directions. Confirm the payment belongs to this invoice and check that
      no reversal or linked obligation remains open.
  related_example: /atlas/concepts/data-mesh-for-sap-landscapes/#missing-order-item
  related_label: Trace an order item missing from a finance report
---
<nav class="breadcrumbs" aria-label="Breadcrumb">
  <ol>
    <li><a href="/">Home</a></li>
    <li><a href="/atlas/">Knowledge Atlas</a></li>
    <li><a href="/atlas/concepts/">Concepts</a></li>
    <li aria-current="page">SAP Order-to-Cash Process</li>
  </ol>
</nav>

<article class="section note-detail atlas-page">
  <header class="note-header">
    <p class="eyebrow">Atlas Concept</p>
    <h1>SAP order-to-cash process</h1>
    <p class="note-subtitle">The document and control chain that turns customer demand into a fulfilment promise, delivery, billing, accounting, and settlement.</p>
    <div class="atlas-pill-row">{% include atlas/status-badge.html %}</div>
  </header>

  <div class="note-body">
    <p>Worked example · <a href="#payment-application">Reconcile a €600 payment</a></p>
    <h2>Core idea</h2>
    <p>Order to cash is the end-to-end operating chain from customer demand to financial settlement. In a standard sell-from-stock path, the evidence normally progresses through a sales order, availability confirmation, outbound delivery, goods issue, billing document, accounting entry, receivable, and clearing result.</p>
    <p>Start with the order item and keep its identity through every split. Six units issued on one delivery and four on another can account for ten ordered units. If only the first delivery has an invoice, the same item still has four units to investigate. Check the billing basis before assuming both deliveries should already have been invoiced.</p>

    <h2>Process and evidence map</h2>
    <figure class="atlas-process-map atlas-process-map--table" aria-labelledby="o2c-flow-caption">
      <figcaption id="o2c-flow-caption">Standard order-to-cash checkpoints. Read each row as a gate: the process moves forward only when the expected evidence exists.</figcaption>
      <div class="table-scroll" role="region" aria-labelledby="o2c-flow-caption" tabindex="0">
        <table>
          <thead>
            <tr><th>Stage</th><th>Expected evidence</th><th>Ready when</th></tr>
          </thead>
          <tbody>
            <tr><th scope="row">Demand</th><td>Sales order</td><td>Customer, product, quantity, requested date, partners, and commercial terms are valid.</td></tr>
            <tr><th scope="row">Commit</th><td>Confirmed schedule</td><td>Availability, credit, pricing, incompleteness, and delivery controls permit execution.</td></tr>
            <tr><th scope="row">Fulfil</th><td>Delivery and goods issue</td><td>Picking and shipping evidence exists, and goods issue records the inventory event.</td></tr>
            <tr><th scope="row">Bill</th><td>Billing and accounting</td><td>The billable reference produces the intended invoice and financial posting.</td></tr>
            <tr><th scope="row">Settle</th><td>Receivable and clearing</td><td>Payment, deduction, dispute, or clearing evidence resolves the open customer item.</td></tr>
          </tbody>
        </table>
      </div>
    </figure>

    <h2>Why it matters</h2>
    <p>O2C is where customer promise, inventory reality, logistics execution, pricing, tax, credit, accounting, and receivables meet. A failure in one control often appears in another team's queue: an availability problem looks like an order issue, a warehouse status looks like a billing delay, or a payment reference problem looks like an open-credit problem.</p>

    <h2>Operating decisions and evidence</h2>
    <table>
      <thead><tr><th>Stage</th><th>Decision</th><th>Evidence</th><th>Frequent blind spot</th></tr></thead>
      <tbody>
        <tr><td>Demand</td><td>Is the requested transaction commercially and operationally complete?</td><td>Sales order header/item data, partners, material, quantity, dates, price, tax, and incompletion status.</td><td>The order exists, but an item-level control prevents the next document.</td></tr>
        <tr><td>Commitment</td><td>What quantity and date can be promised under the applicable rules?</td><td>Confirmed schedule lines, availability result, credit/risk status, and active blocks.</td><td>Visible stock is treated as automatically promisable.</td></tr>
        <tr><td>Execution</td><td>Can the confirmed demand be physically fulfilled?</td><td>Delivery, picking/packing or warehouse status, goods issue, and logistics handoff.</td><td>A delivery exists, but its status does not permit goods issue or billing.</td></tr>
        <tr><td>Billing</td><td>Which reference is billable, and can it post correctly?</td><td>Billing due status, invoice, split analysis, tax/account determination, and accounting transfer.</td><td>Invoice creation is checked without confirming the billable reference and its status.</td></tr>
        <tr><td>Settlement</td><td>Has the receivable been resolved according to the business outcome?</td><td>Customer open item, payment, clearing, deduction, dispute, or dunning status.</td><td>Technical payment receipt is confused with correct allocation and clearing.</td></tr>
      </tbody>
    </table>

    <h2>How to diagnose across teams</h2>
    <ol>
      <li>Start with the customer's expected outcome and the exact sales-document item.</li>
      <li>Use document flow and item statuses to find the last correct evidence and the first missing or blocked transition. A missing document is different from an existing document in error.</li>
      <li>Name the failed transition: order-to-delivery, delivery-to-goods-issue, reference-to-billing, billing-to-accounting, or receivable-to-clearing.</li>
      <li>Separate the cause into master data, configuration, application status, integration, timing, or approval ownership.</li>
      <li>Route the incident with the evidence needed by the owning team, not only the symptom reported by the user.</li>
      <li>Close the incident only after the expected downstream document or settlement evidence exists.</li>
    </ol>

    <h3>When a handoff crosses systems</h3>
    <p>If the missing transition uses an IDoc, start with the message direction and status history, then check the expected document in the receiving system. The <a href="/atlas/diagnostics/sap-idoc-status-diagnostics/">IDoc status diagnostic</a> helps separate transport and application processing from the business outcome. If the issue involves a Business Partner that should have been replicated to the receiving system, follow the <a href="/atlas/diagnostics/sap-business-partner-replication-diagnostics/">Business Partner replication diagnostic</a> from selection through delivery and target-object evidence. These paths depend on the landscape; a blocked order or delivery does not by itself establish an integration failure.</p>

    <h3>Evidence to capture before routing</h3>
    <ul>
      <li>Sales document and item, document type, customer, product, plant, requested date, and confirmed date.</li>
      <li>Current header and item statuses, active block or incompleteness reason, and the relevant document flow.</li>
      <li>Last successful document, missing next document, exact error text, and time of the last processing attempt.</li>
      <li>Expected business outcome and the control or team that owns the failed transition.</li>
    </ul>

{% include study-comparison.html %}

    <h2>Useful measures</h2>
    <p>Process health is clearer when teams measure transitions rather than raw ticket counts. Useful signals include order-to-confirmation time, order-to-delivery time, goods-issue-to-billing time, billing-to-accounting failures, aged open deliveries, billing blocks, disputed receivables, and cash-application delay. SAP's order-to-cash performance guidance similarly treats blocks and lead times between process events as operational evidence.</p>

    <h2>Support takeaway</h2>
    <p>Follow the document flow and business-event sequence. Ask which document exists, which result should follow, which control owns that transition, and what proof will show recovery. This prevents “SAP issue” from becoming a vague label for a cross-functional operating problem.</p>

    <h2>Boundaries and process variants</h2>
    <p>Third-party, intercompany, make-to-order, returns, services, billing plans, subscriptions, external commerce, EWM, and transportation scenarios add or replace documents. Do not force them into a sell-from-stock sequence. Keep the tracing method—last correct evidence, missing transition, owning control—but adapt the checkpoints to the approved process design.</p>

    <h2 id="listen-item-flow-and-settlement">Listen: follow the item to settlement</h2>
    <p><strong>Follow the business outcome through the document chain, not the status of a single SAP document.</strong> In order to cash, each step establishes a different fact. A sales order describes what the customer wants; a delivery describes fulfilment; billing and accounting establish the amount charged and the receivable; clearing records how the financial obligation was resolved. Understanding what each document is allowed to tell us is one of the most useful skills for working across enterprise systems.</p>
    <p>Imagine a company that sells replacement pumps for industrial equipment. A customer orders ten pumps at a net price of one hundred euros each. The customer wants them at the beginning of the next week, because a maintenance team needs the equipment. For our discussion, assume a simple sale from stock, one company code, euros, a fixed unit price, no tax or discounts, and no planned returns. In this case the commercial value of the order is one thousand euros.</p>
    <p>The order appears in SAP, and from the perspective of the sales team it looks fine. A colleague in finance later says the customer has only been invoiced for six hundred euros. Somebody else says the warehouse has sent all ten pumps. Another colleague sees a payment for five hundred euros and wants to know why the order is still open. Who owns the problem?</p>
    <p>We cannot answer that from the headline amounts alone. We need to understand where the process could have stopped, and which of those statements describes an observed business event rather than an expectation.</p>
    <h3>The sales order is not the shipment</h3>
    <p>Let&#x27;s begin with the order. In SAP Sales and Distribution, commonly called SD, the sales document contains information such as the customer, product, quantity, sales organization, pricing and requested dates. There are different business partner roles. The sold-to party places the order, the ship-to party receives the goods, and the payer is responsible for payment. These roles may belong to the same company, but the distinction matters when we diagnose the next steps.</p>
    <p>An item can contain schedule lines that describe quantities and dates. A relevant availability check may establish a confirmation of six pumps for Monday and four for Thursday. The customer ordered ten; our planning result tells us how the demand can be fulfilled. None of those ten pumps has necessarily left the warehouse.</p>
    <p>There may be other business controls. For example, a customer might exceed an approved credit limit, or information required for delivery may be missing. We need to know whether a control actually blocks the next activity rather than assume that every message or warning has the same effect. A confirmed quantity is not automatically permission to ship. A sales order can be commercially valid while its execution remains constrained.</p>
    <p>This is why I would begin our investigation with the exact order item, its schedule lines and the current relevant statuses. The order number alone may not tell us which of its items or quantities is affected. A header status can summarize many different item situations. If one item is complete and another is blocked, an overall description such as “processing” is too broad for a useful technical diagnosis.</p>
    <h3>From an outbound delivery to actual goods issue</h3>
    <p>Now suppose six pumps are assigned to a Monday delivery. The outbound delivery is a logistics document that supports the execution of shipping. Depending on the process, the warehouse may pick products, pack them and prepare a shipment. The delivery provides relevant information about the material, quantity, destination and logistical responsibilities.</p>
    <p>Then the company posts goods issue. This records the inventory movement and, where applicable, its financial effect. That is different from simply creating a delivery. If a delivery was created for six pumps but the warehouse has not posted goods issue, I cannot conclude that the goods were issued merely from the presence of the delivery document. I would check the actual movement and status in the appropriate owning system, which may include an integrated warehouse management system.</p>
    <p>Furthermore, a goods issue posting is business-system evidence of the goods movement; it is not in every scenario independent proof that the customer physically received the package. If the next process depends on proof of delivery, the necessary evidence might come from a transport service or a separate confirmation.</p>
    <p>In our example the first six pumps are issued on Monday and the remaining four on Thursday. There are two deliveries for one order item. This is a perfectly normal possibility in a partial fulfilment scenario. The document relationship is therefore not simply a straight line with one document at each stage. It can branch into multiple records and later some of those records may be combined again.</p>
    <p>Why is this important? Suppose we create a monitoring report that takes the first delivery found for an order and labels it as shipped. We may fail to notice that four of the ten pumps are still waiting. Alternatively, we might sum two copies of the same delivery event and conclude that twelve pumps were issued when only six actually were. To understand the result, we need the quantities and identities of the relevant business records, their relationship to the order item, and the way cancellations or reversals are represented.</p>
    <h3>Billing and accounting answer different questions</h3>
    <p>For this simple sell-from-stock process, assume the agreed billing design is delivery-related. The previously billed reference is relevant when deciding what quantity is still billable. The company&#x27;s billing due list can identify documents that are eligible to be billed according to the configured process.</p>
    <p>The first six pumps are invoiced for six hundred euros. The second delivery for four pumps should lead to another four hundred euros of billing. Depending on the business rules, the deliveries could be handled in different invoices or grouped where the relevant criteria permit. We should not assume that each delivery always produces exactly one invoice.</p>
    <p>Imagine the second invoice exists, but its transfer to financial accounting failed. A sales user may show us an invoice number and say that billing has finished. A finance user may show us that there is no corresponding journal entry. Both can be describing what they see correctly. The first statement is about a billing document; the second is about its accounting effect.</p>
    <p>SAP documents that billing documents may be posted to financial accounting and that the posting can be prevented or fail. The cause may involve an account determination issue, a posting block or another configuration or application condition. Account determination means the rules used to identify which financial accounts are affected by a specific business transaction. The resolution depends on the actual error and configuration. I would inspect the billing document&#x27;s posting status and the corresponding financial evidence, rather than rerun invoice creation because the receivable is missing.</p>
    <p>That distinction helps prevent duplicate invoices. If the system already created the intended billing document, the missing step may be its posting to accounting. If an external system timed out while requesting billing, the result may already exist in SAP. The safer recovery is to reconcile the original operation with the actual business documents and then process only the unresolved transition. Deleting a status, resending a message or starting a whole process again may hide the original issue and introduce a second one.</p>
    <p>Cancellations require particular care. A billing cancellation can offset an invoice already posted to accounting and can reopen the preceding reference for billing. The exact handling depends on the document category, status and process. If we simply sum all invoice documents, including a canceled invoice and its replacement, our report can overstate the amount charged. We need a defined treatment of effective documents and their reversals, along with evidence that any required financial offset has also been recorded.</p>
    <h3>A payment received does not mean the invoice is cleared</h3>
    <p>Suppose the first invoice for six hundred euros was posted correctly. A customer sends five hundred euros, and the bank statement or payment interface reports that amount. It still matters which customer account and open item the payment belongs to.</p>
    <p>An open item is an accounting item that has not yet been resolved through the relevant clearing process. Clearing links or offsets the applicable financial items according to accounting rules and records the result. An incoming payment may be received and posted but not yet assigned to the correct invoice. It could be assigned to an entirely different invoice, or held on account until the finance team identifies the relevant obligation.</p>
    <p>There is another useful distinction in SAP financial accounting. If a partial payment is recorded against an invoice, the invoice and the partial payment can both remain open. If the difference is processed as a residual item, the original invoice and payment are cleared, and a new open item for the remaining amount is created with a reference to the original invoice. In our simple example both approaches may leave a net amount of one hundred euros to be resolved, but the documents and their statuses are not the same.</p>
    <p>Why does this matter to an architect? If we build a report that says an order is settled whenever the original invoice is cleared, the residual item case creates a problem. The original invoice is indeed cleared, but the customer still owes one hundred euros under the assumed conditions. Our report has to follow that residual item and understand what remains outstanding.</p>
    <p>Similarly, one thousand euros received somewhere in the bank account does not establish that this particular order has been settled. It is the matching and clearing result for the intended obligation that matters. Real payment processing also has tolerances, credits, disputes, discounts, currency differences and other scenarios that can change the expected outcome. We should agree with finance on what the business considers resolved and how that outcome is represented. Our simple example assumes none of those additional adjustments.</p>
    <h3>The first missing transition is the beginning of the investigation</h3>
    <p>Let&#x27;s put the case together. The order contains ten pumps. Goods issue has been posted for six and four. The first delivery has a billing document for six hundred euros and a corresponding accounting item. The second delivery has a billing document for four hundred euros but no verified accounting posting. A payment of five hundred euros is associated with the first invoice, leaving one hundred euros outstanding.</p>
    <p>If a business user asks whether the order is fully resolved, the answer is no. But telling every team to investigate would waste time. We can explain that both deliveries have been issued, both have billing references, and one invoice lacks its intended financial posting. There is also an unresolved balance on the other invoice. Those are separate responsibilities and can be investigated separately. Closing the posting incident requires evidence that the correct journal entry exists, not simply a message that billing was rerun. Closing the payment problem requires the agreed clearing outcome.</p>
    <p>We can use the same technique when the symptom is a missing delivery. Start with the exact item and expected quantity or date. Check the relevant confirmation and status. Identify whether the delivery is absent, created but blocked in execution, or already completed. If an integration was involved, inspect the message or service response and compare it with the actual receiving-side object. A message accepted by middleware is not proof that the delivery or accounting document was created. Equally, an application error in a real document is not necessarily a network error. Diagnose the state before choosing which technical mechanism to investigate.</p>
    <p>For a modern SAP landscape I would use the available process-flow and document views in the system, supported read interfaces where cross-system data is necessary, and correlation records in the integration platform. The exact applications and APIs depend on the release, the business scenario and authorized access. I would not assume that a single table or transaction tells the whole story, especially when advanced warehouse management, an external commerce platform or another finance system owns part of the sequence.</p>
    <h3>What would I automate?</h3>
    <p>A useful monitoring solution could read the relevant order items, the effective delivery and goods issue quantities, the current billing references, and the corresponding finance outcomes. It could show the transition that needs attention, the time it first became unresolved and where the evidence was obtained. The ownership rules can then direct the issue to the right team.</p>
    <p>Before adding an AI assistant, I would make those relationships and rules explicit. A language model could help a consultant interpret a user&#x27;s description or produce an understandable explanation of a blocked transition. It might help collect evidence through permitted read services. But a deterministic check should still ensure that an invoice is related to the intended billing reference and that the finance result is linked to the correct obligation. A model should not fill in missing quantities or claim that an accounting entry exists because that is what normally happens.</p>
    <p>In an implementation test I would start with a complete reference chain, then introduce a partial delivery, a missing billing document, an existing invoice awaiting finance, a payment linked to the wrong invoice and a residual item after the original invoice is cleared. Keep the initial demand and the expected business effect separate. Try a duplicate document and a reversal, too. The useful question is whether the diagnosis explains the first unresolved transition without losing track of the other outstanding work.</p>
    <p>For an interview, I would explain the process with a concrete order rather than just list application names. Follow what was requested, committed, issued, billed, posted and resolved. Explain that each step has its own evidence and that document flow can branch. Then show how you would diagnose a partial result or an uncertain handoff. That demonstrates a more transferable skill than remembering one sequence of transaction codes.</p>
    <p>My memory cue is demand, promise, movement, charge, settlement. Five words describe different business decisions. For each one ask what actually happened, how much it affected, and what record proves it. An order-to-cash process is complete when the intended fulfilment and financial results are established under the agreed rules, not simply when the first document in the chain looks green.</p>

    <h2 id="after-listening-o2c">After listening: diagnose a split item</h2>
    <p>Use Python 3.10 or newer with no packages. Save the code as <code>order_chain.py</code> and run <code>python3 order_chain.py</code>. Model one fixed-price order line (no tax, discounts, returns or foreign exchange), two expected deliveries, delivery-related billing and the related financial obligations. Inputs represent a complete, coherent, authorized snapshot of effective delivery and goods-issue quantities, verified active or canceled billing references, posting and payment-allocation outcomes. A cancellation is marked verified only once the required business and financial reversal evidence is established; canceled financial records are not included in the current obligation list. Applied amounts are verified amounts resolving the individual receivable, not bank receipts; open amounts include any linked residual items. This is a deliberately limited diagnostic model, not a posting or clearing algorithm.</p>
    <pre><code class="language-python">from dataclasses import dataclass, replace

@dataclass(frozen=True)
class OrderLine:
    order: str
    item: int
    quantity: int
    price_cents: int
    company: str
    payer: str
    currency: str

@dataclass(frozen=True)
class Delivery:
    key: str
    order: str
    item: int
    quantity: int
    issued: int  # net effective goods issue, prepared observation

@dataclass(frozen=True)
class Invoice:
    key: str
    delivery: str
    quantity: int
    cents: int
    state: str = "active"  # or verified cancellation / offset

@dataclass(frozen=True)
class Finance:
    invoice: str
    company: str
    payer: str
    currency: str
    posted_cents: int
    applied_cents: int  # verified amount resolving this obligation
    open_cents: int  # includes linked residual obligations
    original_cleared: bool

def inspect(order, deliveries, invoices, finance, complete=True):
    """One complete, authorized snapshot of this line, not a universal SAP rule."""
    if not complete:
        return ("snapshot unresolved",)
    if (len({d.key for d in deliveries}) != len(deliveries)
            or len({i.key for i in invoices}) != len(invoices)
            or len({f.invoice for f in finance}) != len(finance)):
        return ("duplicate identity",)
    dmap={d.key:d for d in deliveries}
    imap={i.key:i for i in invoices}
    fmap={f.invoice:f for f in finance}
    if any((d.order,d.item)!=(order.order,order.item) or not 0&lt;=d.issued&lt;=d.quantity
           or d.quantity&lt;=0 for d in deliveries):
        return ("delivery evidence invalid",)
    if sum(d.quantity for d in deliveries)&gt;order.quantity:
        return ("delivery quantity conflict",)
    if any(i.delivery not in dmap or i.quantity&lt;=0 or i.cents!=i.quantity*order.price_cents
           for i in invoices):
        return ("billing evidence invalid",)
    if any(i.state not in ("active","verified cancellation") for i in invoices):
        return ("cancellation unresolved",)
    if any(f.invoice not in imap or imap[f.invoice].state!="active" for f in finance):
        return ("finance scope unresolved",)
    active=[i for i in invoices if i.state=="active"]
    if any(sum(i.quantity for i in active if i.delivery==d.key)&gt;d.issued for d in deliveries):
        return ("billing quantity conflict",)
    issues=[]
    if sum(d.issued for d in deliveries)&lt;order.quantity:
        issues.append("goods issue incomplete")
    for d in deliveries:
        if sum(i.quantity for i in active if i.delivery==d.key)&lt;d.issued:
            issues.append("billing missing:"+d.key)
    for i in active:
        f=fmap.get(i.key)
        if f is None:
            issues.append("accounting missing:"+i.key)
            continue
        if ((f.company,f.payer,f.currency)!=(order.company,order.payer,order.currency)
                or f.posted_cents!=i.cents
                or f.applied_cents&lt;0 or f.open_cents&lt;0
                or f.applied_cents+f.open_cents!=f.posted_cents):
            issues.append("finance evidence invalid:"+i.key)
        elif f.open_cents:
            issues.append("balance outstanding:"+i.key)
        elif not f.original_cleared:
            issues.append("clearing evidence missing:"+i.key)
    return tuple(issues) if issues else ("resolved",)

o=OrderLine("O42",10,10,10000,"C1","P7","EUR")
d1=Delivery("D1","O42",10,6,6)
d2=Delivery("D2","O42",10,4,4)
i1=Invoice("I1","D1",6,60000)
i2=Invoice("I2","D2",4,40000)
f1=Finance("I1","C1","P7","EUR",60000,60000,0,True)
f2=Finance("I2","C1","P7","EUR",40000,40000,0,True)
base=dict(order=o,deliveries=(d1,d2),invoices=(i1,i2),finance=(f1,f2))
cases=[]
def case(expected,**changes): cases.append((dict(base,**changes),expected))
case(("resolved",))
case(("snapshot unresolved",),complete=False)
case(("goods issue incomplete","billing missing:D1"),deliveries=(d1,),invoices=(),finance=())
case(("goods issue incomplete",),deliveries=(d1,replace(d2,issued=0)),invoices=(i1,),finance=(f1,))
case(("billing missing:D2",),invoices=(i1,),finance=(f1,))
case(("accounting missing:I2",),finance=(f1,))
case(("balance outstanding:I1","accounting missing:I2"),finance=(replace(f1,applied_cents=50000,open_cents=10000),))
case(("balance outstanding:I1",),finance=(replace(f1,applied_cents=50000,open_cents=10000,original_cleared=False),f2))
case(("balance outstanding:I1",),finance=(replace(f1,applied_cents=50000,open_cents=10000,original_cleared=True),f2))
case(("clearing evidence missing:I1",),finance=(replace(f1,original_cleared=False),f2))
case(("duplicate identity",),deliveries=(d1,d2,d2))
case(("duplicate identity",),invoices=(i1,i2,i2))
case(("duplicate identity",),finance=(f1,f2,f2))
case(("delivery evidence invalid",),deliveries=(d1,replace(d2,item=20)))
case(("delivery evidence invalid",),deliveries=(d1,replace(d2,order="O43")))
case(("delivery evidence invalid",),deliveries=(d1,replace(d2,issued=5)))
case(("delivery quantity conflict",),deliveries=(d1,replace(d2,quantity=5)))
case(("billing evidence invalid",),invoices=(i1,replace(i2,delivery="D3")))
case(("billing evidence invalid",),invoices=(i1,replace(i2,cents=50000)))
case(("billing quantity conflict",),invoices=(i1,replace(i2,quantity=5,cents=50000)))
case(("billing quantity conflict",),invoices=(i1,i2,replace(i2,key="EXTRA")))
case(("cancellation unresolved",),invoices=(i1,replace(i2,state="cancellation pending")))
case(("finance scope unresolved",),invoices=(i1,replace(i2,state="verified cancellation")))
case(("billing missing:D2",),invoices=(i1,replace(i2,state="verified cancellation")),finance=(f1,))
case(("resolved",),invoices=(i1,i2,replace(i2,key="OLD",state="verified cancellation")))
case(("finance scope unresolved",),finance=(f1,f2,replace(f2,invoice="OTHER")))
for field,value in (("company","C2"),("payer","P8"),("currency","USD"),
                    ("posted_cents",39999),("applied_cents",39999),("open_cents",-1)):
    case(("finance evidence invalid:I2",),finance=(f1,replace(f2,**{field:value})))
# A split bill of four into two + two, both posted and cleared.
j1=Invoice("J1","D2",2,20000)
j2=Invoice("J2","D2",2,20000)
g1=replace(f2,invoice="J1",posted_cents=20000,applied_cents=20000)
g2=replace(g1,invoice="J2")
case(("resolved",),invoices=(i1,j1,j2),finance=(f1,g1,g2))
case(("accounting missing:J2",),invoices=(i1,j1,j2),finance=(f1,g1))
for args,expected in cases:
    assert inspect(**args)==expected, (args,expected,inspect(**args))
print(f"{len(cases)} checks passed")
</code></pre>
    <p><strong>Expected:</strong> 34 checks pass. For six and four pumps issued, billed, posted and properly cleared, the modeled fulfillment and financial results are resolved. If the second invoice has no accounting record and the first has 100 euros outstanding, the result identifies both problems. Even a cleared original item is not sufficient if a linked residual remains. Duplicate identities, wrong item or payer, cancellations without sufficient confirmation, overbilling and incomplete evidence cannot produce a resolved result. Eleven incorrect shortcuts are detected by the separate offline check set.</p>
    <p>For a real implementation, obtain effective documents through supported read interfaces, validate document and item relationships, ensure complete data collection and reconcile accounting and clearing evidence in the authorized landscape. This practice does not run an ERP system, simulate posting, check credit or availability, determine tax, or address every order-to-cash process variant. See SAP's <a href="https://help.sap.com/docs/SAP_S4HANA_CLOUD/a376cd9ea00d476b96f18dea1247e6a5/7269b753128eb44ce10000000a174cb4.html">billing document guidance</a>, <a href="https://help.sap.com/docs/SAP_S4HANA_CLOUD/a376cd9ea00d476b96f18dea1247e6a5/117e8357cb015c08e10000000a441470.html">billing cancellation guidance</a>, and <a href="https://help.sap.com/docs/SAP_S4HANA_CLOUD/918bca53037f408f91a2295d04ac16bc/279bad94d6414e05aab0cacf42eb3803.html?locale=en-US">partial payments compared with residual items</a>.</p>
    <h2 id="o2c-update-log">Update log</h2>
    <ul><li><time datetime="2026-12-25">25 December 2026</time>: added spoken item-level diagnosis, partial fulfilment, billing versus accounting, and clearing versus residual obligation. Added 34 offline checks with 11 rejected shortcuts; checked related technical sources. No real posting or system execution; previous reference material and source review preserved.</li></ul>

    <h2>Official references</h2>
    <ul>
      <li><a href="https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/7b24a64d9d0941bda1afa753263d9e39/6aa7c6535e601e4be10000000a174cb4.html">SAP: displaying a sales document flow</a></li>
      <li><a href="https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/c7894a248ca14f74aca67f97528e5ad7/c81fbf53f106b44ce10000000a174cb4.html">SAP: outbound delivery creation</a></li>
      <li><a href="https://help.sap.com/docs/SAP_S4HANA_CLOUD/a376cd9ea00d476b96f18dea1247e6a5/4c74c957b7018809e10000000a4450e5.html">SAP: sales billing</a></li>
      <li><a href="https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/7b24a64d9d0941bda1afa753263d9e39/43e92f5581788a05e10000000a441470.html">SAP: order-to-cash performance</a></li>
    </ul>
  </div>

  <aside class="atlas-meta-panel atlas-record">
    <details class="atlas-record-info"><summary>Sources and article details</summary>
    <dl>
      <div><dt>Process</dt><dd>Order to cash</dd></div>
      <div><dt>SAP area</dt><dd>SD with finance and logistics touchpoints</dd></div>
      <div><dt>Reviewed</dt><dd>06 May 2026</dd></div>
    </dl>
    <p><strong>Sources.</strong> <a href="https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/7b24a64d9d0941bda1afa753263d9e39/6aa7c6535e601e4be10000000a174cb4.html">SAP sales document flow</a>, <a href="https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/c7894a248ca14f74aca67f97528e5ad7/c81fbf53f106b44ce10000000a174cb4.html">SAP outbound delivery creation</a>, and <a href="https://help.sap.com/docs/SAP_S4HANA_CLOUD/a376cd9ea00d476b96f18dea1247e6a5/4c74c957b7018809e10000000a4450e5.html">SAP sales billing</a>.</p>
    <p><strong>Date checked.</strong> 2026-08-11</p>
    <p><strong>Confidence.</strong> high for the standard document chain; medium for variations introduced by industry processes, extensions, and external systems.</p>
    <p><strong>Related reading.</strong> <a href="/atlas/diagnostics/sap-sd-order-to-cash-diagnostics-hub/">sap sd order to cash diagnostics hub</a></p>
    <p><strong>Practical implication.</strong> Diagnose an O2C delay as a failed transition between business documents and controls, not as a generic module or team problem.</p>
    </details>
  </aside>

  <section class="atlas-related">
    <h2>Related Atlas Pages</h2>
    <ul>
      <li><a href="/atlas/concepts/sap-atp-is-not-inventory/">SAP ATP Is Not Inventory</a></li>
      <li><a href="/atlas/diagnostics/sap-sd-order-to-cash-diagnostics-hub/">SAP SD Order-to-Cash Diagnostics Hub</a></li>
      <li><a href="/atlas/concepts/sap-stock-exists-not-promisable/">SAP Stock Exists but Is Not Promisable</a></li>
      <li><a href="/atlas/diagnostics/sap-sales-order-block-diagnosis/">SAP Sales Order Block Diagnosis</a></li>
      <li><a href="/atlas/diagnostics/sap-delivery-processing-diagnostics/">SAP Delivery Processing Diagnostics</a></li>
    </ul>
  </section>

  {% include atlas/author-block.html %}
  {% include atlas/disclaimer.html %}
</article>
