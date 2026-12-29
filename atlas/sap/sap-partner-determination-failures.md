---
title: SAP Partner Determination in Sales
layout: default
description: How SAP Sales partner determination connects partner functions, customer master data, document procedures, and header or item partners.
permalink: /atlas/sap/sap-partner-determination-failures/
atlas_section: sap
domain: SAP operations
subdomain: Sales master data
concept_type: SAP concept
sap_area: SD partner determination
business_process: Order to cash
status: reviewed
verified: true
review_method: agent_source_review
level: 2
last_reviewed: 2026-12-12
last_modified_at: 2026-12-29
tags:
  - order-to-cash
  - sap-sd
  - master-data
  - diagnostics
related:
  - "/atlas/concepts/order-to-cash/"
  - "/atlas/diagnostics/sap-sales-order-block-diagnosis/"
  - "/atlas/diagnostics/sap-bp-relationship-diagnostics/"
  - "/atlas/diagnostics/sap-customer-master-replication-diagnostics/"
robots: index,follow
short_title: Partner Determination in Sales
h1: SAP partner determination in Sales
subtitle: Sold-to, ship-to, bill-to, and payer are document roles. Partner determination decides which roles are required and where their partners come from.
sitemap: true
author: Dzmitryi Kharlanau
study_example:
  comparison: true
  anchor: ship-to-origin
  name: Why does this sales order item have ship-to S2 instead of S1?
  description: In this example the customer requested ship-to S1 but item 20 shows S2. Compare the original ship-to proposal
    with the saved sales order header and the effective partner for item 20. The first appearance of S2 tells you which
    record to investigate. It cannot tell you who changed it.
  citation: https://learning.sap.com/courses/fundamental-customizing-in-sap-s-4hana-sales/configuring-partner-functions-and-a-partner-determination-procedure_b9d77500-5034-440e-86bb-883b1961fc51
  reference: SAP Learning on partner functions and determination in S/4HANA Sales
  prompt: Where does S2 first appear?
  mode: trace
  stages: Proposal|Header|Item
  cases:
  - label: Proposal
    at: 0
    finding: Sales already proposed S2 when the order was created.
    summary: Which source supplied the proposal?
    detail: Check the partner procedure and its source in the original sales area. Compare the relationship valid then
      with the reference document, if one was used.
  - label: Header
    at: 1
    finding: The proposal was S1. The saved header contains S2.
    summary: Did a user override the partner?
    detail: Compare the inbound order, any reference values and the change history. The difference alone cannot distinguish
      an integration input from a permitted manual edit.
  - label: Item 20
    at: 2
    finding: The header still shows S1. Only the item under review differs.
    summary: Which item value should I trust?
    detail: Check whether the service returns effective partners or only item-specific entries. Verify the item assignment
      in the document before changing a relationship that other orders use.
  related_example: /atlas/sap/development-patterns/delta-aware-merge/#omitted-property
  related_label: Find where a partial update first acquired a blank value
---
<nav class="breadcrumbs" aria-label="Breadcrumb"><ol><li><a href="/">Home</a></li><li><a href="/atlas/">Knowledge Atlas</a></li><li><a href="/atlas/sap/">SAP</a></li><li aria-current="page">Partner Determination in Sales</li></ol></nav>

<article class="section note-detail atlas-page">
<header class="note-header">
<p class="eyebrow">Knowledge Atlas</p>
<h1>SAP partner determination in Sales</h1>
<p class="note-subtitle">Sold-to, ship-to, bill-to, and payer are document roles. Partner determination decides which roles are required and where their partners come from.</p>
<div class="atlas-pill-row">{% include atlas/status-badge.html %}</div>
</header>

<div class="note-body">
    <p>Worked example · <a href="#ship-to-origin">Find the first appearance of ship-to S2</a></p>
<p>This guide concerns partner determination in SAP Sales. Procedure assignment, available apps and redetermination behavior depend on the document, deployment, release and configuration. A partner role or BP record existing alone is not proof of the value used on a specific order.</p>

<h2 id="listen-role-context-source-record">Listen: role, context, source and record</h2>
<p>Determine a business role in its transaction context, not just a customer by its number. That is the principle behind understanding partner determination in SAP Sales. A business partner can exist, be correctly replicated and even have all the necessary addresses, while a particular sales order still contains the wrong party. Before changing master data, we need to know which role is wrong and how the document obtained its value.</p>
<p>Imagine a company that sells spare parts to a chain of shops. The central purchasing office orders the parts. One regional warehouse receives them. A shared accounting office receives the invoice. Another legal entity in the group pays it. If our integration sends a single customer number, it has not necessarily described all those responsibilities.</p>
<p>SAP gives these responsibilities names. The sold-to party is the customer responsible for placing the order. The ship-to party is the recipient of the goods. The bill-to party receives the invoice, and the payer is responsible for payment. Sometimes the same company or customer record fills several of those roles. Sometimes the records are different. The important thing is to preserve the meaning of each role, even if several of them happen to contain the same number.</p>
<p>Think of a theatre production. One person may write the play and direct it, while another actor plays several characters. The name of the person alone does not tell you what responsibility they have in a particular scene. In a sales document, the partner function is the role and the customer reference identifies the party that plays it. This is different from the business partner&#x27;s classification in master data.</p>
<h3>Why an existing customer may still be missing from an order</h3>
<p>Suppose the purchasing office is customer C one hundred. In our western sales organisation, its normal recipient is warehouse W one. In an eastern sales organisation, the same buying customer uses warehouse E one. The commercial relationship is different, although the buying customer is the same.</p>
<p>In SAP Sales, a sales area combines a sales organisation, distribution channel and division. Relevant customer sales data and partner assignments depend on that context. If an order enters the wrong sales area, the partner relationships available to the order can be different. Looking up the customer in a business partner app and seeing the two warehouse records cannot tell you which warehouse is the appropriate ship-to for this order.</p>
<p>There are actually several kinds of records involved. The Business Partner object describes the identity and related master data of a party. The customer data needed for Sales describes how that customer participates in the sales process. An SD partner relationship links a customer in the applicable context to a party that performs a specific sales responsibility. A generic BP relationship may be valuable for other processes, but it does not automatically establish an SD partner assignment in a sales document. That is why a migration can successfully create business partners while leaving important sales-area relationships incomplete.</p>
<p>The account group and the partner function are also different concepts. An account group controls aspects of the customer master record, such as field rules and number ranges. It can be used to assign a customer-master partner procedure. A partner function instead specifies the party&#x27;s responsibility in a business object. Do not assume that an account group name alone proves how a customer will appear in every order. Check the relevant master data and the configured determination procedures.</p>
<h3>The determination procedure</h3>
<p>Now consider how SAP decides which roles appear in a document. A partner determination procedure describes the partner functions required or permitted for the relevant object, including how they are determined and whether changes are allowed. Different objects may have different assigned procedures. In SAP&#x27;s documented Sales configuration, the sales document header can receive its procedure from the sales document type and its item can receive a procedure from the item category. Customer master procedure assignment uses the account group. Delivery and billing have their own relevant assignments.</p>
<p>The procedure is important because the absence of a role can mean two completely different things. Perhaps a partner role is required, but the system has no appropriate record to fill it. Or perhaps the role is not required or not configured for that object. The first situation might call for correcting master data or resolving a selection question; the second requires examination of the business process and configuration. Creating another customer cannot solve both problems.</p>
<p>There is also a question about the source of each role. In a common order creation pattern, the sold-to party provides other partner relationships. But SAP can use configured sources other than the sold-to master record. SAP Learning illustrates an indirect determination pattern where the ship-to partner is determined first and then its master record is used to determine a forwarding agent. The important engineering idea here is dependency order. If a later role depends on the result of an earlier role, you cannot resolve the later role correctly until the earlier one is known.</p>
<p>Imagine that warehouse W one has a different forwarding agent from warehouse W two. If we incorrectly determine the ship-to, the forwarding agent may also appear incorrect. Changing the forwarding agent manually could hide the original warehouse problem. Instead, trace the role backwards from its actual source. Ask whether the determination was based on the intended party, sales context, procedure and sequence.</p>
<p>A choice about source sequence can also reduce complexity. When the sold-to master provides a correct and unambiguous relationship, a direct lookup is easy to explain and test. An indirect lookup is useful when another determined role genuinely owns the relationship, such as a region-specific logistics provider. The cost is that the determination now has an additional dependency. I would only add that dependency when it expresses a real business rule rather than trying to solve a data-maintenance problem through extra logic.</p>
<h3>The order itself is a record</h3>
<p>Let us make the example more concrete. On Friday, a sales order is created for the western customer. Its header records W one as the ship-to. There are two order items. One item is to go to that warehouse, while the second item is to go to W two under an approved item-level arrangement. The exact partner options depend on the document and configuration; for this case, we assume item-specific ship-to determination is supported.</p>
<p>On Monday, master data changes so that W three is the usual recipient for new western orders. Someone opens Friday&#x27;s order and notices that W one is still there. They conclude that replication failed.</p>
<p>That conclusion is premature. The stored document may legitimately reflect the determination at creation, an approved manual change or a reference document with its own partner data. Current master data tells us what is available now. It does not tell us what values were used on Friday. To explain Friday&#x27;s order, establish its actual partner state, the business requirement, the relevant creation or change history and the applicable determination rules. Then determine whether the existing document should change under a controlled process. Do not assume that customer master updates automatically rewrite all existing orders.</p>
<p>The distinction between a header and an item also matters. Header partners usually represent roles for the document as a whole. An item can have a specific partner where the document and its configuration support it. When investigating line twenty, we need to see which partner applies to that line. A screenshot of the header alone is insufficient.</p>
<p>There is an additional integration detail that is easy to miss. A documented SAP sales-order item partner API operation may expose item-specific partners only, without returning partners inherited from the header. Another documented item-partner representation includes inherited partners and indicates whether each is specific to the item. Do not assume that an empty item-specific response means the item has no ship-to. Read the exact service&#x27;s metadata and documentation, understand the representation, and resolve inheritance only when that is how the interface contract works. If the response is a complete representation, reconcile its values rather than invent a fallback for missing records.</p>
<p>Addresses are a separate piece of evidence. Where multi-address handling is configured, a document partner can have a selected address among available valid addresses. Finding the correct customer identifier is therefore not always enough to prove that the address used for delivery is correct. A role, a party and its selected address need to be distinguished.</p>
<h3>How I would investigate the reported problem</h3>
<p>My first step would be to identify the business object and scope before searching for a technical error. Ask which order and item belong to the complaint, which partner function is relevant, what the observed party is, which value was expected, and why that value is expected. A request that says the wrong ship-to was determined is useful only when the caller can identify the intended recipient.</p>
<p>Next, open the relevant document in a supported display app or interface and inspect the roles at the applicable level. Record the sales area, document type and item category. Check whether the role is present at the header, whether the item differs, and whether the evidence is complete. Examine the partner determination analysis where available. Historical evidence may include change records or a reference document, depending on the system and configuration. If we cannot establish the relevant determination history, make that limitation explicit.</p>
<p>Now inspect the assigned procedure and the sales-area master relationships in an authorised display context. Look for the exact role and source rather than simply searching on the expected customer&#x27;s name. The expected party may exist under another sales area, the order may have an item-specific partner, or the procedure may use a different source. If a role has multiple valid candidates, understand the configured selection mechanism and the intended business policy. Do not select the first database row merely because it appears first.</p>
<p>In an integration project, the source message deserves the same attention. Does the incoming request explicitly supply a ship-to, or ask SAP to determine it? Are customer identifiers mapped into the correct target context? Does the selected create operation interpret an omitted field and an explicitly empty value differently? The answer depends on the specific API and its version. Keep the mapping contract explicit and test both the presence and absence of partner data, including incorrect sales area and missing required relationships.</p>
<p>Imagine the diagnosis now shows that Friday&#x27;s line twenty has a legitimate item-specific partner W two, but the downstream application used the header W one when building its shipping instruction. Here the SAP document may already be correct. The correction belongs in the downstream application&#x27;s interpretation of the document, not in customer master data. If we change the SAP partner instead, we might introduce a new error while leaving the original integration defect unresolved.</p>
<p>Before making any business change, involve the owner of the corresponding layer. The master-data team owns an incorrect relationship. The Sales functional owner owns a procedure that implements the wrong policy. The integration team owns a mapping or reading error. The document owner decides whether an existing business transaction may be corrected and how its affected follow-on documents are handled. The specific support procedure should distinguish read-only evidence collection from authorised changes. A green integration status or an attractive explanation is not approval to change a payer or delivery destination.</p>
<h3>Turning the explanation into a useful test</h3>
<p>For a small training exercise, define a simplified ruleset explicitly. Our western customer has one normal ship-to and our eastern customer has another. The sales area always includes all three dimensions. A missing sales-area relationship is not supplied from another territory. If multiple candidates are returned, we ask for resolution. When examining an existing order, we preserve the stored header state and prefer an explicitly recorded item override where the example&#x27;s interface contract supports it. Missing or conflicting evidence must remain unknown.</p>
<p>This local model is not SAP&#x27;s partner-determination engine. Its job is to show what information a support analyst or integration designer needs before making a decision. It lets us test whether our own reading logic confuses a customer&#x27;s existence with the appropriate role, or silently replaces a stored document value with today&#x27;s master data. After that, in an approved test landscape, we can exercise the configured procedures, real customer assignments, source sequence, document creation and allowed changes, then inspect the resulting document at both levels.</p>
<p>If AI is involved, I would use it to help explain an already collected evidence packet. A language model could explain that the current west relationship is W three, the stored header is W one, and the item-specific record is W two. It should not choose the partner itself without the authorised business and configuration context. The application should perform the exact scope and role checks and preserve references to the observations. The model can turn those facts into a clear diagnostic narrative, but it must not present a guess as a verified cause.</p>
<p>The memory cue is role, context, source and record. Which responsibility are we talking about? In which sales area and document context? From which source did the determination come? What does the actual order and item contain? Those four questions turn a vague customer master issue into a specific engineering problem that has an accountable owner and a testable next step.</p>
<h2 id="after-listening-partner-context">After listening: test the context and document-level interpretation</h2>
<p>The fixture uses one customer with multiple sales areas and partner functions. The direct-source rule deliberately requires an exact context and one unambiguous candidate; it is not an account-group or SAP configuration engine. The document reader distinguishes a specific-only item response from a complete item representation. Supply the verified completeness and representation of the chosen read operation. Save as <code>partners.py</code> and run <code>python3 partners.py</code> with Python 3.10 or newer.</p>
<pre><code class="language-python">from dataclasses import dataclass, replace

@dataclass(frozen=True)
class Context:
    sold_to: str
    area: tuple[str, str, str]
    role: str

@dataclass(frozen=True)
class Relationship:
    context: Context
    party: str

def propose(context, rows, complete):
    # A deliberately simple direct-source rule, not the SAP engine.
    if not complete:
        return &quot;source unknown&quot;, None
    matches = [r.party for r in rows if r.context == context]
    if not matches:
        return &quot;relationship missing&quot;, None
    if len(matches) != 1 or not matches[0]:
        return &quot;resolve candidates&quot;, None
    return &quot;proposed&quot;, matches[0]

@dataclass(frozen=True)
class Partner:
    doc: str
    item: int | None
    role: str
    party: str
    specific: bool

def effective(doc, item, role, header, items, representation, complete):
    # Evidence is filtered to this document; complete is verified by caller.
    if not complete or representation not in (&quot;specific-only&quot;, &quot;complete&quot;):
        return &quot;record unknown&quot;, None
    h = [p for p in header if
         (p.doc, p.item, p.role) == (doc, None, role)]
    i = [p for p in items if
         (p.doc, p.item, p.role) == (doc, item, role)]
    if len(h) &gt; 1 or len(i) &gt; 1:
        return &quot;record conflict&quot;, None
    if i:
        entry = i[0]
        if not entry.party:
            return &quot;record unknown&quot;, None
        if entry.specific:
            return &quot;stored item partner&quot;, entry.party
        if representation != &quot;complete&quot; or not h or h[0].party != entry.party:
            return &quot;record conflict&quot;, None
        return &quot;inherited header partner&quot;, entry.party
    if representation == &quot;complete&quot;:
        return &quot;record unknown&quot;, None
    if not h or not h[0].party:
        return &quot;record unknown&quot;, None
    return &quot;stored header fallback&quot;, h[0].party

west = Context(&quot;C100&quot;, (&quot;West&quot;, &quot;Retail&quot;, &quot;Parts&quot;), &quot;ship-to&quot;)
east = replace(west, area=(&quot;East&quot;, &quot;Retail&quot;, &quot;Parts&quot;))
online = replace(west, area=(&quot;West&quot;, &quot;Online&quot;, &quot;Parts&quot;))
other_division = replace(west, area=(&quot;West&quot;, &quot;Retail&quot;, &quot;Service&quot;))
payer = replace(west, role=&quot;payer&quot;)
other_customer = replace(west, sold_to=&quot;C200&quot;)
current = [Relationship(west, &quot;W3&quot;), Relationship(east, &quot;E1&quot;),
           Relationship(online, &quot;W4&quot;), Relationship(payer, &quot;P1&quot;),
           Relationship(other_division, &quot;W5&quot;), Relationship(other_customer, &quot;W6&quot;)]
h = [Partner(&quot;O810&quot;, None, &quot;ship-to&quot;, &quot;W1&quot;, False)]
item20 = Partner(&quot;O810&quot;, 20, &quot;ship-to&quot;, &quot;W2&quot;, True)
inherited10 = Partner(&quot;O810&quot;, 10, &quot;ship-to&quot;, &quot;W1&quot;, False)
n = 0
def expect(actual, expected):
    global n
    assert actual == expected, (actual, expected)
    n += 1

expect(propose(west,current,True),(&quot;proposed&quot;,&quot;W3&quot;))
expect(propose(east,current,True),(&quot;proposed&quot;,&quot;E1&quot;))
expect(propose(online,current,True),(&quot;proposed&quot;,&quot;W4&quot;))
expect(propose(payer,current,True),(&quot;proposed&quot;,&quot;P1&quot;))
expect(propose(other_division,current,True),(&quot;proposed&quot;,&quot;W5&quot;))
expect(propose(other_customer,current,True),(&quot;proposed&quot;,&quot;W6&quot;))
expect(propose(west,current[1:],True),(&quot;relationship missing&quot;,None))
expect(propose(west,current,False),(&quot;source unknown&quot;,None))
expect(propose(west,current+[Relationship(west,&quot;W7&quot;)],True),(&quot;resolve candidates&quot;,None))
expect(propose(west,[Relationship(west,&quot;&quot;)],True),(&quot;resolve candidates&quot;,None))
expect(propose(replace(west,sold_to=&quot;C999&quot;),current,True),(&quot;relationship missing&quot;,None))

def read(item=20, header=h, items=[item20], mode=&quot;specific-only&quot;,
         known=True, doc=&quot;O810&quot;, role=&quot;ship-to&quot;):
    return effective(doc,item,role,header,items,mode,known)

expect(read(),(&quot;stored item partner&quot;,&quot;W2&quot;))
expect(read(item=10),(&quot;stored header fallback&quot;,&quot;W1&quot;))
expect(read(item=10,mode=&quot;complete&quot;,items=[item20,inherited10]),(&quot;inherited header partner&quot;,&quot;W1&quot;))
expect(read(item=10,mode=&quot;complete&quot;),(&quot;record unknown&quot;,None))
expect(read(known=False),(&quot;record unknown&quot;,None))
expect(read(mode=&quot;unknown&quot;),(&quot;record unknown&quot;,None))
expect(read(doc=&quot;O999&quot;),(&quot;record unknown&quot;,None))
expect(read(role=&quot;payer&quot;),(&quot;record unknown&quot;,None))
expect(read(items=[replace(item20,party=&quot;&quot;)]),(&quot;record unknown&quot;,None))
expect(read(items=[item20,replace(item20,party=&quot;W7&quot;)]),(&quot;record conflict&quot;,None))
expect(read(header=h+[replace(h[0],party=&quot;W7&quot;)]),(&quot;record conflict&quot;,None))
expect(read(item=10,items=[replace(inherited10,party=&quot;W9&quot;)],mode=&quot;complete&quot;),(&quot;record conflict&quot;,None))
expect(read(item=10,items=[inherited10]),(&quot;record conflict&quot;,None))
expect(read(item=10,header=[]),(&quot;record unknown&quot;,None))
expect(read(item=10,items=[replace(item20,doc=&quot;O999&quot;)]),(&quot;stored header fallback&quot;,&quot;W1&quot;))
expect(read(item=10,items=[replace(item20,role=&quot;payer&quot;)]),(&quot;stored header fallback&quot;,&quot;W1&quot;))
expect(read(item=10,header=h+[replace(h[0],doc=&quot;O999&quot;)]),(&quot;stored header fallback&quot;,&quot;W1&quot;))
# Current master data is not the stored document partner.
expect((propose(west,current,True)[1],read(item=10)[1],read()[1]),(&quot;W3&quot;,&quot;W1&quot;,&quot;W2&quot;))
print(f&quot;{n} illustrative partner-context checks passed&quot;)
</code></pre>
<p>Expected: 29 illustrative partner-context checks passed. The current western relationship proposes W3; Friday's stored header remains W1 and the recorded item-specific value is W2. A complete item representation missing the expected role is unknown rather than a header fallback. An item-specific-only response lacking a deviation can use the documented header fallback under the exercise contract. Missing, ambiguous, wrong-context or incomplete evidence must not be silently resolved. Nine deliberately faulty reader and lookup variants were rejected.</p>
<p>This local exercise assumes trusted, complete authorised inputs and simplified one-candidate rules. It does not execute SAP, authenticate requests, evaluate SAP partner procedures or source hierarchies, establish actual metadata or permission coverage, handle multiple legitimate partners, select addresses or establish document history. In an approved test system, exercise actual sales document and item configuration, supported partner read interfaces, source determination, multiple candidate selection, copied or manually changed values, addresses, and permitted document changes. No operational changes are performed here.</p>
<p>Technical evidence for the two different API response contracts is available in the <a href="https://help.sap.com/docs/SAP_S4HANA_CLOUD/03c04db2a7434731b7fe21dca77440da/6add44581efca007e10000000a441470.html">SAP Help item-specific partner documentation</a> and the <a href="https://help.sap.com/docs/SAP_S4HANA_CLOUD/03c04db2a7434731b7fe21dca77440da/792ac9e2ce884f1bbed26be36097c8eb.html">item partner representation with inherited partners</a>. Confirm the exact service, deployment, release and operation rather than substituting one API's semantics for another.</p>
<h2>Reference: partner determination concepts and checks</h2>
<h3>A partner function is a role in the transaction</h3>
<p>One customer can play several roles in a sales process, or several business partners can divide those roles between them. The party that orders the goods can be different from the party that receives them, receives the invoice, or pays it. SAP represents those responsibilities through <strong>partner functions</strong> such as sold-to, ship-to, bill-to, and payer.</p>

<p>This distinction is more than naming. The ship-to partner can influence delivery address and logistics data; the payer matters for payment-related processing; the bill-to party is relevant to invoicing. A missing or unexpected partner can therefore surface later as a delivery, billing, output, pricing, or credit-processing problem even though the original cause is partner data.</p>

<h3>The procedure defines which roles belong in the document</h3>
<p>A <strong>partner determination procedure</strong> groups the partner functions that are relevant for a business object. In Sales, procedures can be assigned to contexts such as customer master records, sales document types, billing documents, or item categories. The procedure can define whether a partner function is mandatory and whether users are allowed to change it in the document.</p>

<p>Start by checking which partner functions the procedure requires for this document or item. Then check the source assigned to the unexpected role. For example, an order that requires a payer can still propose the wrong payer from an otherwise valid customer relationship.</p>

<h3>Customer master data supplies the normal relationship</h3>
<p>SAP documentation describes partner relationships as being maintained in customer master data and then proposed into sales documents. In the common case, the sold-to party has the related ship-to, bill-to, and payer partners maintained for the relevant sales context. In the documented common pattern, those relationships can be proposed into the document according to partner determination. Other configured sources can also be used, so trace the actual determination sequence.</p>

<p>The document can then have its own partner state. Depending on configuration, a user may change a proposed partner, and partners can also exist at item level. This is why checking only today's master data does not always explain an old sales order: the document contains the partner data that was determined or changed in its own processing history.</p>

<h3>Do not confuse SD partner functions with every BP relationship</h3>
<p>In S/4HANA, Business Partner is the central master-data object, but a generic BP relationship is not automatically the same thing as an SD partner function in a sales document. The Sales process still needs the relevant customer/sales-area data and partner-determination setup. A BP can exist and still fail to appear as the expected ship-to or payer if the Sales-specific partner data does not support that role.</p>

<p>This distinction is especially useful in replication and migration issues. “The BP exists” proves identity, not that the full Sales relationship needed by the document was maintained correctly.</p>

<p>For a migrated contact that exists as a BP but is missing from a Sales document, follow the <a href="/atlas/diagnostics/sap-bp-relationship-diagnostics/">contact relationship diagnostic</a> from identity mapping through sales-area assignment and partner determination.</p>

<h3>Read a failure from the role backwards</h3>
<p>When a sales document contains the wrong partner, we begin with the affected function: ship-to, payer, bill-to, or another role. Then we check whether that function is expected in the document procedure, whether the intended partner is valid for that role and sales context, and whether the document inherited, copied, or manually changed the value.</p>

<p>A good explanation sounds like this: “The order requires a ship-to partner, but the sold-to customer did not provide the expected ship-to relationship for this sales area,” or “The correct payer exists in master data, but the document already contains a manually changed payer.” That tells us which layer owns the correction.</p>

<h3>Illustrative trace: unexpected ship-to</h3>
<p>A requester expected ship-to S1 in sales area A. The delivery team sees S2. Before anyone updates the customer master, identify the sales order item behind the delivery and retrieve the partner records as they stood at creation. A current master record cannot reconstruct the original proposal.</p>
<p>If the original proposal was never recorded, mark that step unknown. A test order under today’s settings establishes current behavior. It cannot prove what a user saw on the original order.</p>

{% include study-comparison.html %}

<h2>Sources</h2>
<ul>
  <li><a href="https://learning.sap.com/courses/fundamental-customizing-in-sap-s-4hana-sales/configuring-partner-functions-and-a-partner-determination-procedure_b9d77500-5034-440e-86bb-883b1961fc51">SAP Learning: partner functions and determination</a> — example sources and determination sequence in S/4HANA Sales.</li>
  <li><a href="https://help.sap.com/docs/SAP_S4HANA_CLOUD/a376cd9ea00d476b96f18dea1247e6a5/0b71bd534f22b44ce10000000a174cb4.html">SAP Help: partner control in master records and documents</a> — Public Edition procedure assignment and partner source.</li>
  <li><a href="https://help.sap.com/docs/SAP_ERP/248c3cdd7e6548999a7f5b95118f4522/0271bd534f22b44ce10000000a174cb4.html">SAP Help: Partner Determination in Sales and Distribution</a></li>
  <li><a href="https://help.sap.com/docs/SAP_ERP_SPV/a428aae377ba4a1199c3ecc8b7f5f33d/0e71bd534f22b44ce10000000a174cb4.html">SAP Help: Partner Determination Procedure</a></li>
  <li><a href="https://help.sap.com/docs/SAP_ERP/248c3cdd7e6548999a7f5b95118f4522/806fbd534f22b44ce10000000a174cb4.html">SAP Help: Partner Functions</a></li>
  <li><a href="https://help.sap.com/docs/SAP_S4HANA_CLOUD/a376cd9ea00d476b96f18dea1247e6a5/e7f14402cf5846b4b3d0d677c15414b1.html?locale=en-US">SAP Help: Manage Sales Orders, Version 2</a> — document partners and configured multiple-address handling.</li>
</ul>
<h2>Update log</h2>
<ul><li><time datetime="2026-12-25">25 December 2026</time>: added the spoken explanation of sales context, determination dependencies, document state and API representation; included 29 illustrative local checks and nine rejected faulty variants. No SAP system tested.</li></ul>
</div>

  <aside class="atlas-meta-panel atlas-record">
    <details class="atlas-record-info"><summary>Article details</summary>
    <dl><div><dt>Domain</dt><dd>SAP operations</dd></div><div><dt>Type</dt><dd>SAP concept</dd></div><div><dt>Reviewed</dt><dd>2026-12-12</dd></div></dl>
    </details>
  </aside>

<section class="atlas-related"><h2>Related pages</h2><ul>
<li><a href="/atlas/concepts/order-to-cash/">Order to Cash</a></li>
<li><a href="/atlas/diagnostics/sap-sales-order-block-diagnosis/">Sales Order Block Diagnosis</a></li>
<li><a href="/atlas/diagnostics/sap-bp-relationship-diagnostics/">SAP BP Relationship Diagnostics</a></li>
<li><a href="/atlas/diagnostics/sap-customer-master-replication-diagnostics/">SAP Customer Master Replication Diagnostics</a></li>
</ul></section>

{% include atlas/author-block.html %}
{% include atlas/disclaimer.html %}
</article>
