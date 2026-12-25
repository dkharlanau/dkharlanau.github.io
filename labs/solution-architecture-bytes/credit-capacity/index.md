---
layout: default
title: "SAP credit management: who owns the available credit?"
description: "Design credit control across SAP and sales channels, trace FSCM settings and exposure, and test why two valid checks can exceed one limit."
permalink: /labs/solution-architecture-bytes/credit-capacity/
author: "Dzmitryi Kharlanau"
content_model: architecture
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_modified_at: 2026-12-25
last_reviewed: 2026-12-12
review_method: "Agent review of SAP Help excerpts, four public KBA previews and ten local model tests. No SAP tenant test."
search_intent: "SAP S/4HANA credit management design and concurrent sales order credit exposure"
career_impact: mapped
career_skills: [lead-decision, integration-patterns, integration-recovery]
tags: [sap-s4hana, credit-management, sales, fi-ar, solution-architecture]
hide_global_cta: true
structured_data:
  type: TechArticle
teaches: "Separate a displayed balance, a binding credit decision and a deliberate reassessment."
related:
  - /labs/solution-architecture-bytes/
  - /labs/enterprise-context/credit/
  - /labs/solution-architecture-bytes/offline-goods-receipt/
source_links:
  - title: "SAP KBA 3484173 — main segment limit"
    url: https://userapps.support.sap.com/sap/support/knowledge/en/3484173
  - title: "SAP KBA 3743394 — existing documented credit decision"
    url: https://userapps.support.sap.com/sap/support/knowledge/en/3743394
  - title: "SAP KBA 3042870 — assignment and exposure after payment"
    url: https://userapps.support.sap.com/sap/support/knowledge/en/3042870
  - title: "SAP KBA 3617102 — automatic credit check"
    url: https://userapps.support.sap.com/sap/support/knowledge/en/3617102
  - title: "Synthetic credit ledger and tests"
    url: https://github.com/dkharlanau/dkharlanau.github.io/blob/main/labs/solution-architecture-bytes/experiments/credit_capacity.py
# ai-discovery-managed:start
primary_topic: "sap-credit-management"
ai_sidecar: "/ai/pages/labs--solution-architecture-bytes--credit-capacity.json"
entity_mentions:
  - "sap-s4hana"
  - "sap-sales"
semantic_links:
  - type: "related_topic"
    title: "Solution Architecture Bytes — enterprise solution studies"
    url: "/labs/solution-architecture-bytes/"
  - type: "related_topic"
    title: "Set up credit checks in SAP S/4HANA"
    url: "/labs/enterprise-context/credit/"
  - type: "related_topic"
    title: "Offline warehouse goods receipt with SAP S/4HANA: MDK, CAP or RAP?"
    url: "/labs/solution-architecture-bytes/offline-goods-receipt/"
# ai-discovery-managed:end
---
# SAP credit management: who owns the available credit?
{: #two-valid-credit-checks-one-broken-credit-limit}

A credit check tells you whether a new commitment fits the available credit at a particular moment. It does not, by itself, protect that credit from the next request. The engineering principle for this lesson is to put the binding decision and the resulting commitment under one authority. We can use that principle whenever several channels compete for a shared business limit. Credit management is a particularly useful example because a small technical misunderstanding can create a real financial exposure.

Imagine a distributor selling products through an internal sales organization and a customer portal. The customer has an agreed credit limit of one hundred thousand euros. Seventy thousand euros are already committed. The customer has thirty thousand left under this particular limit rule. A salesperson is preparing an order worth twenty thousand euros. Almost at the same time, the customer submits another twenty-thousand-euro order through the portal.

Before we talk about SAP or integration, pause at this point. Each new order is smaller than the available thirty thousand. Both channels can be correct when they display that number. But if both turn the number into a promise, the commitments add up to one hundred and ten thousand euros. The design has broken its own rule, even though neither calculation was wrong. We have confused an observation with an action.

In a credit process, the business may deliberately allow an order to exceed the nominal limit if an authorized analyst accepts the risk. That is a separate policy, not a technical failure. For this case, assume Finance has defined a hard limit without such exceptions. Our responsibility is to implement that policy and make deviations visible rather than decide what credit a real customer should receive.

## A balance is not a booking

Think of a small meeting room that is free between ten and eleven. Two people look at the calendar and both see an empty hour. The calendar has given them accurate information. If each person can promise the room without creating a booking, the two promises conflict. We can refresh the calendar more often, but there will always be an interval between reading it and acting on it.

A credit balance has the same limitation. A cache, a synchronous API call and even a live database read can all provide a useful display. None of them automatically makes the next business action safe. We must identify the moment when the organization says that the order can proceed and make sure the amount can no longer be promised independently to another request.

That does not mean an order must disappear when credit is insufficient. A system can retain the order in a state that requires a credit decision. It may acknowledge that the request has been received while withholding release for fulfillment. This distinction is also important for the customer's experience. A receipt should not look like a guarantee that goods will be delivered. A message saying that an order is under review may be more honest than a green success icon.

My first question in a design workshop would therefore be about the meaning of acceptance. Does the portal take an order request, create a sales document, confirm credit approval, or promise delivery? Those are different events. Credit approval is also distinct from available-to-promise, which concerns the ability to provide goods on an agreed date. Two controls can succeed independently or one can prevent the order from progressing. I would not use one result as evidence of the other.

## Understand what SAP is checking

In SAP S/4HANA, Credit Management is part of Financial Supply Chain Management, often called FSCM. Sales and Distribution, or SD, calls the applicable check during configured business steps. Financial Accounting contributes relevant credit exposure, such as outstanding customer receivables. The exact checks depend on the rules configured for the credit account and the business process.

Exposure means the amount that is already at risk under the credit policy. It is not simply the outstanding invoice balance. Depending on the configuration, open orders, delivery commitments, billing documents and open receivables can contribute at different stages. The purpose of the credit check is to examine the current business commitment in the context of those rules.

We need to determine whose credit is being used. The person buying the goods may not be the party responsible for payment. A large customer might have its own sales offices but one central organization paying the invoices. In the documented SD design, the payer is a starting point for credit-account determination. The credit account and its segment must be resolved through the actual configured organizational and account relationships. This is not something the portal should guess from a displayed customer number.

A credit segment lets the business manage limits within a defined organizational scope. A group may have a shared main-segment limit, local subsegments, or account relationships that reflect shared liability. These are business choices. Suppose the German sales organization has eighty thousand euros left under its local limit, but the whole group has only fifteen thousand left under a shared limit. A twenty-thousand-euro commitment can satisfy the local rule and still fail the group rule. If it is configured to check both, both constraints need to be met.

There are also rules beyond the arithmetic. An account may have overdue debt, an expired limit, or a condition that requires manual attention. SAP allows credit check steps to be configured and applied to a document. I would start with the credit profile, the risk class, the checking rule, the account and segment determination, and the configured trigger in SD. Then I would follow the values shown in the credit-check log. A working API and a correct limit field do not establish that the correct policy was actually applied to an order.

The detailed configuration in the second part of this article is deliberately written for reference, rather than as something we have to read aloud. The transaction names relate to particular SAP editions. Before implementing the same idea in another release, check the available business configuration, apps and integration interfaces. Do not assume that an on-premise extension point exists in Public Edition.

## Choose where the decision happens

The simplest architecture I would investigate is one where every channel submits its binding order through the supported SAP business process. The salesperson and the portal may have different interfaces, but they do not have competing rights to promise the same capacity. SAP decides according to the configured policy, and the channels communicate the resulting status. We still need to test what happens under actual parallel submission. Sharing an ERP system is not evidence that two operations are safely coordinated across every relevant account and integration route.

If the portal sends a request asynchronously, we have another reasonable option. It can acknowledge submission immediately, retain a stable request identifier, and show a pending credit decision until the authoritative result arrives. The advantages are a simpler authority boundary and less pressure to implement a distributed decision. The disadvantage is that the customer may have to wait. In a business that needs immediate confirmation, this delay needs to be part of the design discussion.

A third option is to create a shared reservation service. This is much harder to justify than it first appears. Every channel that can make a binding promise must participate. The service might serialize decisions for the same credit account using a transaction or another demonstrated concurrency control. It must know the applicable limit, the effective exposure, and which reservations have already been transferred into ERP. If one channel bypasses it, a perfectly implemented service cannot enforce a shared limit.

For example, consider a proposed transaction that reads the current account state, applies the limit rule and records the accepted reservation. If all affected constraints are evaluated and updated in the same transaction, the second request observes the effect of the first. If the rules apply to a local and a main segment, the protection must cover both. A lock on a local segment alone cannot protect a shared parent. Database isolation, lock scope, retry behavior and transaction failure need to be checked together. I would build a small implementation of that control and test competing requests before choosing a framework or database.

There is no reason to introduce this extra service if SAP already provides the required business behavior in the selected landscape. Nor should an integration team assume that SAP offers a supported remote operation to reserve credit just because a service can display it. The interface contract and the actual process must support the intended commitment.

## Follow the commitment through the business process

Suppose the first order has been accepted under our example policy. The exposure is now ninety thousand euros. Part of that order is delivered, then invoiced. What happens to the original commitment?

In a conceptual ledger, it moves from one type of business commitment to another. If twelve thousand of a twenty-thousand-euro order has become a receivable, there may be eight thousand still open against the order and twelve thousand represented at a later stage. The important point is that we have not created an additional twenty thousand simply by creating a second document. In SAP the actual category values, timing and adjustments depend on document flow, pricing, billing relevance and the exposure settings. Reconcile the contributing documents; do not invent a correction by subtracting two aggregate balances.

A similar problem appears when a custom reservation service creates an ERP order. Imagine that the external service reserved twenty thousand, and the ERP exposure report now includes the resulting twenty-thousand-euro commitment. If we add the external reservation to the reported ERP total without matching the business identity, we count the same obligation twice. If we remove the reservation as soon as the request is sent, before we can prove that ERP took responsibility, we may count neither.

Here is the handover pattern I prefer to discuss with both teams. While the reservation is pending, it contributes to the available-capacity calculation. When an authoritative ERP observation proves the matching order and amount are included in the relevant exposure state, the local reservation can be replaced by that commitment. The read boundary and the replacement have to be coordinated. Do not transfer responsibility just because a response was successful or a document number exists. A successful response may describe a document that is still blocked, or an ERP report may not yet include the order.

The example after listening uses a small ledger to demonstrate this accounting distinction. It represents complete exposure snapshots with a version, account and currency. It checks commitment identity and amount before replacing a local reservation. It is not the SAP algorithm and it does not simulate a real distributed transaction. Think of this as a way to specify the required behavior before deciding whether the systems can provide the necessary evidence.

## A timeout is not a credit decision

We also need to think about the moment when a remote request fails to return. Imagine the order was saved in SAP but the network connection broke before the portal received a response. If we immediately submit a new order with a new identity, we may create another commitment. If we release the reservation on timeout, another customer action may consume that amount while the first order still exists.

A stable business request identity is useful here. It should identify the intended operation, with a defined organization, account, currency and amount, rather than identify only the network delivery attempt. A retry of the same operation should recover its result, not silently create another order. If the payload changes under the same identity, the system should detect a conflict and require a defined amendment. The receiving system must actually enforce the identity contract. Placing a UUID in an HTTP header is not sufficient.

We can now distinguish recovery from reassessment. A held order might have been submitted when the available amount was too low. Ten thousand euros are later paid and the relevant exposure is reduced. We may now have capacity for it. Should a retry job automatically release the order? Not merely because the network request was repeated. Under the simple rule in this case, repeating a request retrieves the hold; a new authorized decision checks the current state. If the business wants automated reassessment after payment, specify the event and permitted rule, ensure the exposure change is effective and make the reassessment auditable. SAP's documented credit decision process supports checking and controlled release or rejection of a blocked document. Confirm the actual applicable workflow, not just the availability of a status field.

## What I would want to see before release

I would use a test account with known exposure and a clearly stated policy. Submit two different orders against it from the two channels with a synchronized start. Check the persisted business responses, the document status, the identified credit account and the resulting exposure independently of the user interface. Repeat with a shared main segment and different local channels. Also test where the payer is not the sold-to party.

Then deliberately lose the reply after a save, compare the outcome of resubmission, change the limit between a provisional request and its decision, and simulate the effect of a payment reversal. For the handover, check whether the same commitment is counted twice or disappears when an ERP observation is delayed. A rejection test is equally important: try an unauthorized release and confirm that the actor cannot turn a hold into approval. These are concrete business acceptance tests, not just load-test numbers.

I would trace the transaction from the portal request through the integration correlation identifier to the business document and credit check. Record the rule version and outcome where the supported interfaces permit it. Restrict sensitive credit details to authorized people; operational logs usually need identifiers and outcomes rather than payment histories or credit reports. An alert on unresolved outcomes is more useful here than a simple counter of HTTP failures.

The idea I want to carry into other projects is to name three distinct things: the view, the decision and the commitment. A read tells us what the system knew. A decision applies the business rule to an action. A commitment is the durable effect that the next decision must take into account. If a portal can move from one to the next without knowing who owns the shared limit, I would change the architecture before improving its user interface.

## After listening: SAP configuration and architecture reference

For a shared hard limit, I would give the binding decision to the system that can account for every competing commitment. A portal can display an indicative balance. It can promise credit only if the decision also protects the amount against the next order.

A customer has a credit limit of EUR 100,000. The current exposure is EUR 70,000. A salesperson enters a EUR 20,000 order while the customer places another EUR 20,000 order through a portal. Each channel sees sufficient credit. Together, the orders exceed the limit.

The numbers are synthetic. They illustrate a requirement to test in the target system. They establish no defect in SAP.

## Find the point where a promise becomes binding

I would ask whether the customer can submit an order for later credit review or expects an immediate, binding confirmation. If the portal only accepts a request, ERP can decide later. If the response promises fulfillment, a display of the credit limit is not enough: the decision and its effect on available capacity must be coordinated across all channels.

<div class="table-scroll study-table" tabindex="0" role="region" aria-label="Two orders against the same credit limit">
<table class="study-table__table">
<thead><tr><th scope="col">Step</th><th scope="col">Independent reads</th><th scope="col">One coordinated decision</th></tr></thead>
<tbody>
<tr><th scope="row">Starting exposure</th><td>EUR 70,000</td><td>EUR 70,000</td></tr>
<tr><th scope="row">Order A: EUR 20,000</th><td>Reads 70,000; passes</td><td>Accepts; exposure becomes 90,000</td></tr>
<tr><th scope="row">Order B: EUR 20,000</th><td>Also reads 70,000; passes</td><td>Reads 90,000; holds the request</td></tr>
<tr><th scope="row">Final exposure</th><td>EUR 110,000</td><td>EUR 90,000</td></tr>
</tbody></table>
</div>

The important distinction is not real-time versus batch. A real-time read can still be stale by the time the caller acts. This is the same problem as two customers buying the last available unit of stock.

## Trace the SAP controls before proposing an extension

In S/4HANA, SAP Credit Management (FIN-FSCM-CR) evaluates credit risk. SD invokes the check at configured process points, while SD and FI-AR contribute credit-relevant commitments. A Business Partner role is a master-data capability, not permission for an employee to release an order.

The following configuration sequence is based on SAP's on-premise / Private Edition 2025 documentation. For Public Edition, investigate the equivalent configuration activities and available scope rather than transferring GUI transactions or exits directly.

{% capture credit_chain %}
| Layer | What I would inspect | Why it matters |
|---|---|---|
| Organizational mapping | Credit control area, credit segment and their assignment; determine the actual credit account from the payer. [S1](#s1) | A valid limit on the wrong account or segment does not protect the transaction. |
| BP credit master | UKM000; credit profile (risk class, check rule); segment data (credit limit and validity). UKM_BP or supported app. [S2](#s2) | A role alone does not establish the intended policy. Defaults may populate data in configured environments. |
| SD trigger | OVAK/OVAD document settings and credit group; OVA8 combination of credit control area, risk category mapped from the BP risk class, and credit group. [S3](#s3) | Decide when checking occurs: order, delivery or goods issue. Error and warning/status behavior must fit the business control. |
| Exposure calculation | Billing relevance (VOV7), credit-active item category (OVA7), pricing subtotal A (V/08), credit update group (OB45). [S4](#s4) | The checked value and committed exposure can be wrong even when the credit check runs. |
| Check policy | Define Checking Rules in FSCM; select relevant check steps, parameters, horizon and permitted exceptions. [S3](#s3) | Creditworthiness may depend on overdue items, document value or payment history, not only the limit. |
| Manual decision | Configure documented credit decisions and authorization by segment; assign analysts and approval responsibility. [S5](#s5) [S6](#s6) | A credit block is a controlled business state, not an error to bypass. |
{% endcapture %}
<div class="table-scroll study-table" tabindex="0" role="region" aria-label="SAP credit control configuration dependencies">
{{ credit_chain | markdownify | replace: '<table>', '<table class="study-table__table">' }}
</div>

A useful distinction: **risk class** and **check rule** are maintained on the BP credit profile, while credit limits can differ by segment. Some check-step parameters can be segment-specific. A request for a different risk policy in each country therefore needs a closer fit analysis; creating more segments alone does not change the profile-level assignment.

In SD, configure a risk category with the same ID as the BP risk class and assign it to the relevant credit control area. OVA8 uses that category together with the credit control area and credit group [S3](#s3).

The credit account is not automatically the sold-to party. In the documented SD design, the payer is the starting point for credit-account determination. Test alternative payers and any higher-level credit account relationships before approving the model.

## Where does exposure move after delivery?

Consider a simple EUR 20,000 order with a static limit and full delivery, billing and payment. The conceptual exposure moves through these stages:

<div class="table-scroll study-table" tabindex="0" role="region" aria-label="Illustrative credit exposure lifecycle">
<table class="study-table__table">
<thead><tr><th scope="col">Business stage</th><th scope="col">Relevant standard exposure category</th><th scope="col">Control question</th></tr></thead>
<tbody>
<tr><th scope="row">Open order</th><td>100 — open orders</td><td>Is the item credit-relevant and valued correctly?</td></tr>
<tr><th scope="row">Delivery</th><td>400 — delivery value</td><td>Has the corresponding order commitment been adjusted?</td></tr>
<tr><th scope="row">Billing</th><td>500 — billing document value</td><td>Is the SD commitment transferred appropriately?</td></tr>
<tr><th scope="row">Receivable</th><td>200 — open invoices</td><td>Has FI-AR reported the receivable without a missing or duplicated commitment?</td></tr>
<tr><th scope="row">Payment and clearing</th><td>Relevant open exposure reduces</td><td>When is the reduction visible to the next credit decision?</td></tr>
</tbody></table>
</div>

This is a conceptual lifecycle, not a guarantee of timing or category amounts in every configuration. Partial deliveries, cancellation, credit memos, special exposure, currencies, update settings and financial clearing change the result. SAP documents these categories and their contributing applications [S7](#s7). Billing is not itself an SD credit-check point in the cited on-premise guidance, even though billing contributes to exposure.

A high exposure is not necessarily a defect. First reconcile the contributing items, then investigate whether a credit-relevant item was omitted, counted twice, not reduced after a reversal, or assigned to the wrong credit account. If dunning is also involved, keep the responsibilities separate: dunning manages overdue debt; credit checking controls further risk. A credit rule can use overdue information without making the two processes identical.

## One limit or several?

Suppose Germany and France sell to the same customer group. A limit of EUR 100,000 in each country is not equivalent to a shared group limit of EUR 100,000. Two local accounts can each pass while group exposure exceeds policy.

SAP documents a main credit segment and subordinate segment contributions, with configurable main/subsegment checking. It also supports higher-level credit account relationships [S8](#s8). These are two different design dimensions: organizational segmentation and relationships between BPs. I would assess standard aggregation before building an external limit engine. Finance must decide who bears the credit risk, whether liabilities aggregate, which currencies apply and how exceptions are approved.

Try a controlled swap. Keep the payer, currency and order value fixed. Add a commitment in a second country that should exhaust the group limit. Repeat the first order and compare the determined account, segment contributions and check log. Then repeat with an unrelated account as a control. If both orders change result, I would investigate what else the setup shares. Changing the payer to force a particular credit result can also change who owes the money.

## The limit looks right, but the order is still blocked

Several published Public Edition KBAs describe different reasons for similar symptoms. They are useful diagnostic hypotheses, not universal instructions to change configuration.

{% capture credit_diagnostics %}
| Symptom | First distinction to investigate |
|---|---|
| A sales order is not blocked | Was the check triggered, and is its check rule and item category relevant? [KBA 3617102](https://userapps.support.sap.com/sap/support/knowledge/en/3617102) |
| Local segment limit is sufficient, but the order is blocked | Does the policy also check the main segment, whose limit might be missing? [KBA 3484173](https://userapps.support.sap.com/sap/support/knowledge/en/3484173) |
| A payment does not reduce exposure | Was the FI company code assigned to the expected segment? [KBA 3042870](https://userapps.support.sap.com/sap/support/knowledge/en/3042870) |
| Credit master was corrected, but the order remains blocked | Is an existing DCD still controlling the decision under the new framework? [KBA 3743394](https://userapps.support.sap.com/sap/support/knowledge/en/3743394) |
{% endcapture %}
<div class="table-scroll study-table" tabindex="0" role="region" aria-label="Credit control diagnostic hypotheses">
{{ credit_diagnostics | markdownify | replace: '<table>', '<table class="study-table__table">' }}
</div>

Changing the credit segment to remove a block can weaken the very risk policy Finance asked us to enforce. Correct the identified cause and retest the original control, including a case that must remain blocked.

## Which option would I recommend?

{% capture credit_options %}
| Design | Suitable when | Main trade-off |
|---|---|---|
| SAP remains the final credit authority | All binding orders pass through the same supported ERP process | Verify actual concurrent behavior and timeout recovery; a remote success may still be a blocked order. |
| Portal accepts a provisional request | Immediate credit confirmation is not required | Good resilience, but the customer must understand that receipt of the request is not credit approval. |
| Coordinated capacity reservation across channels | Multiple systems can make binding commitments and no shared standard control satisfies the requirement | Requires a single authority, safe reservation/commit/release, expiry policy, reconciliation and a proven contract with ERP. |
{% endcapture %}
<div class="table-scroll study-table" tabindex="0" role="region" aria-label="Credit architecture alternatives">
{{ credit_options | markdownify | replace: '<table>', '<table class="study-table__table">' }}
</div>

My starting recommendation is the first or second route. A credit-read API can support an indicative display, not authorize a binding order by itself. A custom reservation layer is a serious responsibility: every committing channel must participate, and it must not count the same order both as a reservation and as an ERP commitment. Do not assume a released SAP write or reservation API exists just because a read service is documented.

If Finance explicitly permits overruns with authorized exceptions, encode that policy as a documented decision. Do not turn a hard limit into a soft limit accidentally through retries, stale data or an emergency fallback.

## Try to break it

The local experiment [credit_capacity.py](https://github.com/dkharlanau/dkharlanau.github.io/blob/main/labs/solution-architecture-bytes/experiments/credit_capacity.py) uses Python's standard library. Run it from the repository root:

`python3 labs/solution-architecture-bytes/experiments/credit_capacity.py`

The ten local tests include a lost reply, a changed amount under an existing identity, the exact limit and a payment reversal. Independent reads produce EUR 110,000. A coordinated decision accepts A and holds B at EUR 90,000.

### Can a retry release a held order after payment?

Assume Finance confirms a EUR 10,000 reduction in exposure. There is now exactly enough room for B. A network recovery job resends B with its original key. Would you promise delivery?

<details>
<summary>Compare a retry, a new decision and a reversal</summary>
<p>My recovery job has no authority to release an order. Under this policy, <code>submit("B", 20000)</code> returns the current hold. Exposure stays at EUR 80,000. A separate <code>reassess("B")</code> checks the original amount against current capacity and reserves it. Exposure reaches EUR 100,000. A further replay consumes nothing.</p>
<p>Reverse the payment before reassessment. Exposure is back at EUR 90,000. B stays on hold. Changing B to EUR 10,000 under its original key must also fail. An amended order needs an explicit revision rule.</p>
</details>

A business can choose automatic reassessment on payment. In that design I want a confirmed exposure change as the trigger, an authorized rule and an audit record. I would be uncomfortable with a process where only customers with unreliable connections get a second credit decision.

The code deliberately represents a decision as one indivisible step; it does not implement distributed locking, a persistent ledger, currency conversion, reservation expiry, financial postings or the actual SAP credit algorithm. Its purpose is to expose the invariant. A production design must prove that the chosen system really enforces it.

I would run the following additional tests in a permitted SAP sandbox before signing off:

{% capture credit_tests %}
| Scenario | Required evidence |
|---|---|
| Two parallel orders through different channels | Both responses, persisted credit decisions and final exposure; check the agreed hard or soft limit policy. |
| Lost response after the ERP order was saved | A recoverable business reference; replay must not create another commitment. |
| One order delivered in parts, invoiced, reversed and paid | Document flow and exposure before/after each step, with FI reconciliation. |
| Payer differs from sold-to; two segments share a main limit | The actual credit account, organizational mapping and expected aggregation. |
| Missing or expired limit; overdue receivable | The configured check-step result and business status, not just an HTTP response. |
| Unauthorized release through UI or interface | The forbidden action fails; an approved exception records decision-maker, reason and scope. |
| Credit service unavailable | Provisional or blocked behavior follows an agreed policy; no silent approval. |
{% endcapture %}
<div class="table-scroll study-table" tabindex="0" role="region" aria-label="Credit management acceptance tests">
{{ credit_tests | markdownify | replace: '<table>', '<table class="study-table__table">' }}
</div>

Start diagnostics with the document's credit status and the credit-check log. Inspect credit master and exposure with Manage Credit Accounts (F4596 in the cited on-premise edition), Display Credit Exposure, or the relevant GUI tooling. The Public Edition documentation describes Manage Documented Credit Decisions (F5587A), credit-check logs and segment-dependent approval hierarchies [S5](#s5) [S9](#s9). Access must match the user's job: sales may submit and view permitted status, Finance owns credit policy, analysts investigate, authorized approvers release, and integration operators recover technical failures without approving credit. On-premise SAP documents authorization object F_UKM_SGMT with segment/activity restrictions [S6](#s6). Confirm equivalent Public Edition roles and catalogs for the deployed release.

## A question to take into a workshop

What should happen if the portal accepts a EUR 20,000 request while Finance reduces the customer's limit? Explain which action is provisional, who can make an exception and when credit must be reassessed. If the answer depends on a cache refresh, the design still has an unresolved authority boundary.

<details>
<summary>Compare with a possible recommendation</summary>
<p>I would keep SAP as the authority for the final credit decision and expose only indicative credit information to the portal. The portal can acknowledge a request without promising fulfillment. If the customer needs immediate binding confirmation across channels, we must prove that all commitments use one coordinated decision. I would test concurrent orders, a changed limit, a lost response and unauthorized release before choosing an extension.</p>
</details>

The transferable idea is simple: a check is not a reservation, and a reservation is not a completed business transaction. Apply that distinction to [offline goods receipt](/labs/solution-architecture-bytes/offline-goods-receipt/), [approval and identity](/labs/solution-architecture-bytes/approval-routing-and-identity/) and [reconciliation](/labs/solution-architecture-bytes/migration-reconciliation/).

## Source register

The product references below draw on SAP Help excerpts reviewed on 11 December 2026. The 12 December review checked the four public KBA previews above and reran the synthetic ledger. Full KBA details may require SAP access. No tenant was inspected. Verify edition, configuration, authorizations and concurrency behavior in your landscape.

- <span id="s1">S1</span> — [Credit Control Area and Credit Segment (Private Edition 2025 FPS02)](https://help.sap.com/docs/SAP_S4HANA_CLOUD_PE/7b24a64d9d0941bda1afa753263d9e39/f90419f1b5f449c2b6707242bb0afe22.html).
- <span id="s2">S2</span> — [Credit Master Data of Business Partner](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/7b24a64d9d0941bda1afa753263d9e39/faa59d153bf84212a5f0bbc829f9d364.html).
- <span id="s3">S3</span> — [Settings for Credit Check](https://help.sap.com/docs/sap_s4hana_on-premise/7b24a64d9d0941bda1afa753263d9e39/7178d086ef4c40a6937126d05c83aec4.html), [Check Rule and Risk Class Assignment](https://help.sap.com/docs/SAP_S4HANA_CLOUD_PE/7b24a64d9d0941bda1afa753263d9e39/567d0684f1dc4b64ba4f658699eb9f67.html).
- <span id="s4">S4</span> — [Settings for Credit Exposure](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/7b24a64d9d0941bda1afa753263d9e39/0545365ca3aa4a5bb9c02f33cb42c5a8.html).
- <span id="s5">S5</span> — [Settings for Documented Credit Decisions](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/0bfd0ef8ac604566b03299809b86b10e/5729725676dc225ae10000000a4450e5.html), [Public Edition approval processes](https://help.sap.com/docs/SAP_S4HANA_CLOUD/918bca53037f408f91a2295d04ac16bc/2381c6da97e54310b28810da8afe9b7f.html).
- <span id="s6">S6</span> — [Authorization objects](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/0bfd0ef8ac604566b03299809b86b10e/4d891f88dcee0944e10000000a15822b.html).
- <span id="s7">S7</span> — [Credit Exposure Category](https://help.sap.com/docs/SAP_S4HANA_CLOUD/918bca53037f408f91a2295d04ac16bc/4afbe04131d54863868d5afd7c6d6ba3.html).
- <span id="s8">S8</span> — [Credit Limit and account hierarchies](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/7b24a64d9d0941bda1afa753263d9e39/a3237928c70b49b9ac35e41a3a4743b2.html).
- <span id="s9">S9</span> — [Manage Credit Accounts](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/3cb1182b4a184bdd93f8d62e3f1f0741/be5747120f22446dbaeabc02044722d3.html), [Public Edition DCD configuration](https://help.sap.com/docs/SAP_S4HANA_CLOUD/918bca53037f408f91a2295d04ac16bc/b899816c012c40c3ba6d510c02412e02.html), [Credit Check](https://help.sap.com/docs/SAP_S4HANA_CLOUD/918bca53037f408f91a2295d04ac16bc/811174d486d74c709469ef3d36f9b7bb.html).

[Return to Solution Architecture Bytes](/labs/solution-architecture-bytes/) · [Prepare a decision brief](/labs/solution-architecture-bytes/solution-navigator/).

## Exercise: transfer a reservation without counting it twice

In this deliberately small local model, a complete account snapshot identifies the ERP commitments separately from its other exposure. Reservations remain in the comparison set while the matching ERP observation is being established. The model does not implement releases, amendments, real SAP exposure logic, currency conversion, authentication, persistence or concurrency. The snapshot completeness and authority flags are assumptions to establish outside this function, not a security mechanism. No data is sent to SAP.

Save the following as `handover.py` and run `python3 handover.py`.

~~~python
"""Illustrative fixed-limit ledger; no ERP calls or actual locking."""
from dataclasses import dataclass, replace

@dataclass(frozen=True)
class Commitment:
    key: str
    amount: int

@dataclass(frozen=True)
class Exposure:
    account: str
    currency: str
    revision: int
    complete: bool
    authoritative: bool
    other: int
    matched: tuple[Commitment, ...] = ()

def index(items):
    result = {}
    for item in items:
        if (not item.key or type(item.amount) is not int
                or item.amount <= 0 or item.key in result):
            raise ValueError("invalid commitment")
        result[item.key] = item.amount
    return result

def exposure_for_decision(previous, current, reservations):
    """One account/currency, complete comparable snapshots; no releases."""
    if (not previous.complete or not previous.authoritative
            or not current.complete or not current.authoritative
            or not previous.account or not previous.currency
            or (current.account, current.currency) !=
               (previous.account, previous.currency)
            or type(previous.revision) is not int
            or type(current.revision) is not int
            or previous.revision < 0
            or current.revision < previous.revision
            or (previous.revision == current.revision and current != previous)):
        return None
    try:
        old = index(previous.matched)
        new = index(current.matched)
        pending = index(reservations)
        if (type(previous.other) is not int or previous.other < 0
                or type(current.other) is not int or current.other < 0
                or any(new.get(k) != v for k, v in old.items())
                or any(pending.get(k) != v for k, v in new.items())):
            return None
        # "other" excludes the explicit matched commitments.
        # Reservations not yet visible in ERP remain counted.
        return current.other + sum(new.values()) + sum(
            v for k, v in pending.items() if k not in new
        )
    except ValueError:
        return None

def decision(exposure, requested, limit=100_000):
    if (exposure is None or type(requested) is not int or requested <= 0
            or type(limit) is not int or limit <= 0):
        return "review"
    return "fits" if exposure + requested <= limit else "hold"

def checks():
    p = Exposure("group-01", "EUR", 1, True, True, 70_000)
    a = Commitment("A", 20_000)
    s = replace(p, revision=2, matched=(a,))
    count = 0
    def check(actual, expected):
        nonlocal count
        assert actual == expected, (actual, expected)
        count += 1
    def total(current=s, previous=p, reservations=(a,)):
        return exposure_for_decision(previous, current, reservations)
    check(total(p), 90_000)  # still reserved, not observed in ERP
    check(total(), 90_000)  # handover, counted once
    check(total(previous=s), 90_000)  # repeated observation
    check(total(replace(s, revision=3), previous=s), 90_000)
    check(decision(total(), 20_000), "hold")
    check(decision(total(), 10_000), "fits")
    check(decision(total(), 10_001), "hold")
    check(decision(total(), 0), "review")
    check(decision(total(), 10_000, 89_000), "hold")
    check(total(replace(s, revision=3, other=60_000), previous=s), 80_000)
    check(decision(total(replace(s, revision=3, other=60_000)),20_000),"fits")
    check(total(p, previous=s), None)  # stale
    check(total(s, previous=replace(s, revision=3)), None)
    check(total(replace(s, revision=1)), None)  # conflicting revision
    check(total(replace(s, complete=False)), None)
    check(total(replace(s, authoritative=False)), None)
    check(total(replace(s, account="other")), None)
    check(total(replace(s, currency="USD")), None)
    check(total(replace(s, matched=(Commitment("A", 19_000),))), None)
    check(total(replace(s, matched=(Commitment("B", 20_000),))), None)
    check(total(replace(s, matched=(a,a))), None)
    check(total(reservations=(a,a)), None)
    check(total(reservations=()), None)
    check(total(replace(s, revision=3, matched=()), previous=s), None)
    check(total(replace(s, other=-1)), None)
    check(total(reservations=(Commitment("",20_000),)), None)
    check(total(reservations=(Commitment("A",-20_000),)), None)
    check(total(reservations=(a,Commitment("B",5_000))),95_000)
    check(decision(None, 1), "review")
    print(f"{count} checks passed")

if __name__ == "__main__":
    checks()
~~~

Expected result: `29 checks passed`. With 70,000 of unrelated exposure and reservation A for 20,000, the effective exposure remains 90,000 both before and after the matching ERP commitment becomes visible. A second request for 20,000 does not fit; a request for exactly 10,000 does under the example's hard-limit rule. The check rejects stale or conflicting snapshots, missing evidence, duplicate identities and different amounts. A missing previously observed commitment requires separate resolution, not an automatic credit release. Twelve intentionally faulty versions of this function failed the local checks. The existing ten-test ledger was also rerun. Neither experiment establishes actual ERP behavior.

**Additional reading.** SAP's [Credit Exposure of Sales and Distribution Documents](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/7b24a64d9d0941bda1afa753263d9e39/655cc418447e49218afbca8700a442e5.html), [Credit Check Process](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/7b24a64d9d0941bda1afa753263d9e39/4e63bf186cc943be821bc0b8be3557a6.html) and [Check, Release, or Reject Sales Document](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/3cb1182b4a184bdd93f8d62e3f1f0741/9522fb56efff4910a083706afe62c5e1.html) describe product concepts and configured decision processes. They do not establish the concurrency or reservation guarantees of a particular integration.

## Update log

- 25 December 2026: expanded the spoken explanation of credit authority, account and segment scope, provisional submission, shared limits, reservation handover and uncertain remote outcomes. Re-executed the existing ten local ledger tests and added a separate 29-check handover fixture with twelve rejected faulty variants. Retained the original technical practice, source register and review date.
