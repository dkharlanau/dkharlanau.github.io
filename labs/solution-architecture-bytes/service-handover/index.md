---
layout: solution-study
breadcrumb_label: Contact centre handover
study_sections:
  - id: what-travels
    label: Handover contract
  - id: architecture
    label: Systems and ownership
  - id: one-request
    label: Conversation flow
    exercise: true
  - id: two-claims
    label: Separate claims
  - id: study-title
    label: Practice questions
title: "Keeping a customer case intact across chat, email and SAP"
description: "Design a contact centre around SAP Service Cloud Version 2 and S/4HANA. Test chat handover, repeated emails, case ownership and order changes."
permalink: /labs/solution-architecture-bytes/service-handover/
author: Dzmitryi Kharlanau
content_model: architecture
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_modified_at: '2026-12-25'
last_reviewed: '2026-12-16'
review_method: Agent review of the public evidence and product scope. The scenario and size are illustrative. No client delivery or tenant test is claimed.
search_intent: "Keeping a customer case intact across chat, email and SAP architecture, alternatives, risks and pilot size"
career_impact: mapped
career_skills:
  - integration-patterns
  - integration-ownership
  - sales-o2c
tags: [enterprise-architecture, sap-s4hana, solution-design, integration]
hide_global_cta: true
structured_data:
  type: TechArticle
market_signal:
  date: "2026-11-06"
  organisation: "Link Group"
  kind: "Contract notice"
  finding: "The buyer wants customers to reach a human adviser with their conversation history intact across channels."
  question: "If the caller also sent an email, how many cases and replacement orders should exist?"
source_links:
  - title: "Link Group · Replacement of Corporate Telephony and Contact Centre Environment"
    url: https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=NOV568226
  - title: "SAP Service Cloud Version 2 · First channel in inbound emails"
    url: https://help.sap.com/docs/CX_NG_SVC/56436b4e8fa84dc8b4408c7795a012c4/79e7a6edb78b41bcb3da69269da6b0a0.html
  - title: "SAP Service Cloud Version 2 · Sales order replication configuration"
    url: https://help.sap.com/docs/CX_NG_SALES_SVC/8bd4421e7f9542208c9918dbe8046714/9d08aa9983324d43adaa82a0bd389734.html
related:
  - /labs/solution-architecture-bytes/service-assistant/
  - /labs/solution-architecture-bytes/b2b-order-portal/
# ai-discovery-managed:start
primary_topic: "sap-architecture-decisions"
ai_sidecar: "/ai/pages/labs--solution-architecture-bytes--service-handover.json"
entity_mentions:
  - "sap-s4hana"
  - "sap-integration"
semantic_links:
  - type: "parent_context"
    title: "Solution Architecture Bytes — enterprise solution studies"
    url: "/labs/solution-architecture-bytes/"
  - type: "related_topic"
    title: "An AI assistant for dealer questions about SAP orders"
    url: "/labs/solution-architecture-bytes/service-assistant/"
  - type: "related_topic"
    title: "B2B order portal connected to SAP S/4HANA"
    url: "/labs/solution-architecture-bytes/b2b-order-portal/"
# ai-discovery-managed:end
---
# Keeping a customer case intact across chat, email and SAP

{% include labs/solution-byline.html %}

The principle for designing a contact centre is to preserve the customer's claim when the conversation moves, without granting the conversation the authority to change a business record. A chat can end, a phone call can fail, and an email can arrive hours later. The conversation changes, but the customer still needs the same problem to be resolved.
{: .journal-lead}

Imagine a buyer at a distributor who ordered ten boxes of a product. The delivery arrives with seven. The buyer opens a chat on the distributor's portal and reports three missing boxes. The chat leads to a case, but the call transfer to a specialist fails. The buyer sends an email and later phones the contact centre. A good service desk should recognise the existing problem, continue the investigation and arrange the right response. It should not create three replacement orders because it received three requests for help.

This is a useful architecture exercise because the problem sits between customer service and fulfilment. A [public contact centre procurement notice from Link Group]({{ page.source_links[0].url }}) includes requirements for connected contact channels and integration with business systems. Our distributor, order and quantities are an illustrative design case, not a description of that organisation or its implementation.

## What would I put on the adviser’s screen?
{: #what-travels}

Before choosing a contact centre platform, decide what we want to preserve. In our case, the buyer reported a shortage on order eight hundred and ten, line twenty, delivery D eight. We need to keep the identity of the buyer, what they said, the object they are talking about, and the current investigation. These are related things, but they are not interchangeable.

Start with the identity of an interaction. Every portal chat, incoming email and phone call has its own reference in the system that records it. An interaction record can hold the channel, the source's identifier, the time, and a reference to the permitted content. If the same incoming event is delivered twice, the second delivery of that event should not create a second interaction. That is a technical retry problem. When the customer starts a new phone call, however, it is a new interaction, even if the subject is identical.

A case represents a business investigation. Call the shortage case C forty-one. The case can contain multiple interactions, evidence of the relevant delivery and a person or queue responsible for the next action. The case has its own life. Closing the chat should not close the case, and ending the phone call should not erase the agreement to investigate.

Now consider a third identity: the remedy. If the investigation confirms a shortage, somebody may approve a replacement, a credit or another action under company policy. The remedy decision needs a reference that is separate from the case and from the incoming conversation. A single case may require more than one legitimate action, so I would not use the case number alone to prevent duplicate fulfilment. I would identify the particular approved action and ensure that repeated delivery of that action does not repeat its effect.

These distinctions should be visible on the adviser's screen. I want to see the verified customer account, order and delivery line, the reported quantity, the latest case state and who is handling it. I also want the original wording where access permits. If a summary says that three boxes must be sent, the adviser should be able to see whether the buyer really requested a shipment or simply reported that three boxes had not arrived.

A large language model, or LLM, can help prepare a readable summary or retrieve a likely related case. It can shorten a long conversation before a specialist joins. But it does not establish who the caller is, whether the shortage occurred or whether a replacement has already been issued. The application must enforce those boundaries independently. If an AI assistant is used, its suggested facts should have a source, uncertain claims should remain uncertain and no instruction hidden in an email or conversation should acquire authority to change an order.

Identity also has to be verified across channels. A person can quote an order number from a forwarded email or from a label on a parcel. That alone should not reveal the buyer's delivery information or transcript. A signed-in portal session may already supply an account relationship, while a telephone conversation may require an approved verification process. A matching caller number or email address can be a useful clue, but the organisation needs to establish which channels, identities and business scopes it trusts.

## What should survive a dropped call?
{: #architecture}

I would use a contact centre service for channel interactions, routing and transfer, SAP Service Cloud Version 2 as the owner of the service case and its investigation, and SAP S/4HANA for the relevant order, delivery and fulfilment transactions. These are proposed responsibilities for this design, not a claim that every contact centre integration supports the precise workflow automatically.

{% include labs/solution-architecture.html %}

SAP documents [sales order replication configuration]({{ page.source_links[2].url }}) from S/4HANA into Sales and Service Cloud Version 2. The replication can give an adviser useful order references and selected statuses. Verify the exact integration package, landscape version, communication setup, permissions and fields needed by the service desk. An order copy may have been replicated earlier in the day. A final remedy must depend on the appropriate current fulfilment evidence and the accountable owner, rather than assuming the copy represents the business state now.

Between the contact centre and the case system, use a supported API or a durable message delivery mechanism. I would start with the smallest contract that can preserve continuity. The handover contains the interaction reference, the case reference if one is known, the verified account and its scope, the intended queue, the reason for transfer and a reference to authorised context. It also has an identity of its own and an appropriate version. The receiving service should return a durable confirmation when the work has actually been accepted, with the resulting case and responsibility.

There is an important difference between sending a request to transfer a call and knowing that somebody has accepted the investigation. A telephony service might report that the voice connection failed before the specialist answered. The case work might already have been handed over successfully. Or the opposite could happen: a specialist hears the caller but the case update fails. A status saying "transfer sent" cannot tell us which of these outcomes occurred.

My design would keep the originating queue responsible until it receives a valid acceptance of the case handover. Once the specialist queue has accepted the relevant version, the original queue can release its responsibility under the agreed workflow. If the connection drops after acceptance, the case already has a responsible destination and a follow-up action. If acceptance is missing, the originating queue retains the callback obligation. A callback task and its owner should not depend on whether the original browser tab is still open.

A simple direct integration is reasonable when a supported API can return the case reference reliably, and the team has a practical recovery method for uncertain responses. If the channel systems and case system have independent availability, durable delivery and a reconciliation screen may be worthwhile. Persist the handover ID and its state before treating the work as transferred. On timeout, read the state or retry the same request identity, not a newly generated handover. This makes an interruption recoverable without rewarding a successful retry with duplicated work.

An important implementation detail is the access boundary. Passing a conversation reference is usually preferable to copying the complete transcript into every downstream system. The receiving adviser requests the relevant content through an authorised service. A queue may be allowed to see the order line and the reported shortage without being allowed to read unrelated recording content, payment information or earlier private notes. If we prepare a summary, it must not contain facts the recipient was not entitled to see in the first place. Define retention and access policies for the original recording, summary and audit record; test them when a person's role changes.

## One missing delivery, three conversations
{: #one-request}

<figure class="atlas-process-map" aria-labelledby="case-flow">
  <figcaption id="case-flow">Recover case C41 even if the voice transfer fails</figcaption>
  <ol class="atlas-process-map__steps">
    <li><strong>Portal chat</strong><span>Order 810 · line 20</span><small>The signed-in buyer reports three missing boxes. Record the interaction and its verified account.</small></li>
    <li><strong>Case desk</strong><span>C41 assigned</span><small>Store the customer’s words and the reference to the original transcript. Name a queue owner.</small></li>
    <li><strong>Email and phone</strong><span>Two more contacts</span><small>Check the caller’s account and delivery. Let the adviser attach matching evidence to C41.</small></li>
    <li><strong>Fulfilment</strong><span>One decision</span><small>Check the live delivery and any earlier remedy. Record the decision and its SAP reference before closing.</small></li>
  </ol>
</figure>

{% include labs/solution-choice.html %}

Let us follow the case from the moment the first chat starts. The portal establishes that the buyer may act for the account and references the order and delivery. The case desk creates C forty-one and stores the report that three boxes are missing. The interaction identity is now associated with that case. If the same chat event arrives again, we return the existing association. If the event arrives with the same source identity but different material facts, we treat it as inconsistent input and investigate.

The contact centre sends a handover to the specialist. The phone transfer fails before a valid acceptance has been recorded. The original queue retains the task, which includes a retry or callback. The next adviser can retrieve the case by its durable reference, verify the caller and find the existing context.

The customer then sends an email from another channel. Its reference is different from the chat. The order and delivery line match our case, and the buyer appears to be reporting the same shortage. This is a candidate match, not proof. Perhaps it is a separate shortage on the same delivery reported by another department, or an additional missing package discovered later. The adviser should see the proposed match and establish whether the two reports describe the same incident. If they confirm this is the same incident, link the email to the existing case. Do not create a duplicate investigation merely because a new channel was used.

SAP documents [the use of the first inbound email channel for case creation]({{ page.source_links[1].url }}) when a message addresses several configured channels. The documented feature selects the case type associated with the first applicable channel in the recipient order; access to that feature may need to be requested. Test the actual tenant configuration, mail routing and forwarding behaviour in both recipient orders. This rule helps determine how one email is routed. It is not a cross-channel business-claim deduplication mechanism.

At this point, a specialist can inspect the delivery evidence. Suppose the confirmed shortage is three boxes. The fulfilment owner authorises a replacement for three. Record the decision, approved quantity, delivery scope and reference to the changed business state. The service responsible for the SAP operation should persist a command identity, check its authority and scope, and return the business result with the replacement document reference.

Consider a failure just after the replacement is created. The response to the case desk disappears. The case desk still sees no confirmation. Creating a second command with a fresh identity would be dangerous because S/4HANA might already have processed the first one. I would arrange a way to reconcile the uncertain command with the target business record, using an appropriate target-supported identity or a verified external-reference mapping. If the selected interface cannot provide a reliable lookup or an atomic idempotency boundary, keep the command in an uncertain state and involve the responsible fulfilment team before another write. A local record saying "sent" does not prove that the SAP record was or was not created.

The choice between a central case desk and independent channel queues changes where responsibility sits. Independent queues may be easier to introduce when each channel already has its own product, but they need a durable shared case reference and agreement on who owns the next action. A central case desk makes responsibility and claim status easier to inspect, at the cost of a dependency on that system. I would use the central case record for this pilot and keep the original interaction media in the channel systems; if the case service is unavailable, capture the incoming interaction safely for reconciliation without issuing a remedy.

Finally, when the fulfilment result is verified and the customer has received the agreed response, the case desk can complete the shortage investigation according to its policy. The customer can ask for a progress update while the command is uncertain; the right answer is to explain that it is being checked, not to promise a second shipment.

## The second email may be the important one
{: #two-claims}

Now a different email arrives. It refers to the same order line and delivery, but it reports that one of the seven boxes received is crushed. Is this a duplicate? No. The shortage describes goods that did not arrive, while damage describes goods that arrived in an unacceptable condition. The records may belong to the same delivery but represent different claims, each with its own evidence, investigation and possible resolution.

I would keep a linked damage case, with a separate decision. Linking allows an adviser to see both investigations when appropriate. It does not make their state identical. If the missing boxes are replaced, the damage case remains open until its own investigation and remedy are complete. If a buyer reports a second shortage on another shipment of the same order line, use the delivery scope and incident evidence to distinguish it. Neither the order number nor the combination of order line and category is a sufficient universal case key.

The architecture should also handle cases that cannot be confidently matched. Present a candidate list to an authorised adviser, or create work for review, rather than linking private context to the wrong account. A useful test is to send an incoming message that quotes the right order number but belongs to a different account. It should not retrieve the existing conversation or accept the relationship. The test is more significant than a perfectly generated summary.

For a first pilot, I would limit the scope to a portal, one phone queue and one controlled email channel with a small group of trained advisers. Establish concrete requirements: the exact interaction retry must keep one association; an ambiguous match must not be silently linked; a dropped transfer must leave one accountable callback owner; a verified second claim must remain separate; a retried approved remedy must not create another business effect. Test the case system with its actual integration permissions and the fulfilment system with controlled transactions in a suitable environment. Test simultaneous requests as well as sequential examples, because two advisers might accept or modify the same case at the same time.

Measure how often a customer must repeat information, how long it takes to recover a dropped transfer, how many duplicate cases require manual cleanup and whether the business response was correct. A shorter average call is a useful metric only if customers also receive the right outcome. Before expanding, reconcile actual case associations and SAP document references and inspect unresolved actions, not just successful transfers.

The useful memory cue is interaction, claim, remedy. Give each its own identity and lifecycle. Transfer the claim and its permitted context, wait for accountable ownership, and verify the effect of the authorised remedy. That is what allows a customer to change channels without changing the business problem.

## After listening: preserve the case and verify the remedy

Use a small sequential exercise with three contacts, two claims and one fulfilment decision. Save the code below as `handover.py` and run `python3 handover.py`. The incident references, account access, confirmed match, transfer acceptance and approved decision are explicit fixtures representing independently established facts, not information inferred by a model.

```python
from dataclasses import dataclass, replace

@dataclass(frozen=True)
class Claim:
    account: str
    order: str
    line: int
    delivery: str
    category: str
    incident: str  # established through separate evidence/review

@dataclass(frozen=True)
class Interaction:
    channel: str
    event_id: str
    claim: Claim
    quantity: int

@dataclass(frozen=True)
class Case:
    case_id: str
    claim: Claim
    queue: str
    version: int
    open: bool = True


def attach(interaction, case, permitted_accounts, confirmed, associations):
    if interaction.claim.account not in permitted_accounts:
        return "denied"
    key = (interaction.channel, interaction.event_id)
    previous = associations.get(key)
    if previous is not None:
        return "existing" if previous == (interaction, case.case_id) else "conflict"
    if case.claim != interaction.claim:
        return "separate"
    if not confirmed:
        return "review"
    if not case.open:
        return "review"
    associations[key] = (interaction, case.case_id)
    return "linked"


@dataclass(frozen=True)
class Transfer:
    transfer_id: str
    case_id: str
    case_version: int
    destination: str


def accept(case, transfer, acknowledged, accepted):
    if (transfer.case_id, transfer.case_version) != (case.case_id, case.version):
        return case
    if not acknowledged:
        return case
    if transfer.transfer_id in accepted:
        return case
    accepted.add(transfer.transfer_id)
    return replace(case, queue=transfer.destination, version=case.version + 1)


@dataclass(frozen=True)
class Remedy:
    action_id: str
    case_id: str
    claim: Claim
    approved_quantity: int
    approved: bool


# An in-memory target fixture with a unique action identity. Not a SAP API.
def target_write(action, case, verified_shortage, target):
    if not action.approved or action.case_id != case.case_id or action.claim != case.claim:
        return "denied", None
    if action.action_id in target:
        old, ref = target[action.action_id]
        return ("existing", ref) if old == action else ("conflict", None)
    if not case.open:
        return "denied", None
    if not 0 < action.approved_quantity <= verified_shortage:
        return "invalid quantity", None
    # The policy allows multiple approved actions only up to the verified shortage.
    used = sum(a.approved_quantity for a, _ in target.values() if a.case_id == case.case_id)
    if used + action.approved_quantity > verified_shortage:
        return "invalid quantity", None
    ref = f"R{len(target) + 1}"
    target[action.action_id] = (action, ref)
    return "created", ref


def reconcile(action, target, lookup_confirmed):
    if not lookup_confirmed:
        return "uncertain", None
    found = target.get(action.action_id)
    if found is None:
        return "not found; review", None
    old, ref = found
    return ("verified", ref) if old == action else ("conflict", None)


shortage = Claim("A", "810", 20, "D8", "shortage", "S1")
damage = replace(shortage, category="damage", incident="D1")
case = Case("C41", shortage, "original", 1)
damage_case = Case("C42", damage, "damage", 1)
chat = Interaction("chat", "I1", shortage, 3)
email = Interaction("email", "I1", shortage, 3)
call = Interaction("phone", "I2", shortage, 3)
assoc = {}
assert attach(chat, case, {"B"}, True, assoc) == "denied"
assert not assoc
assert attach(chat, case, {"A"}, True, assoc) == "linked"
assert attach(chat, case, {"A"}, True, assoc) == "existing"
assert attach(replace(chat, quantity=2), case, {"A"}, True, assoc) == "conflict"
assert attach(chat, case, {"B"}, True, assoc) == "denied"
assert attach(email, case, {"A"}, False, assoc) == "review"
assert len(assoc) == 1
assert attach(email, case, {"A"}, True, assoc) == "linked"
assert attach(call, case, {"A"}, True, assoc) == "linked"
assert len(assoc) == 3
assert attach(replace(email, event_id="I3", claim=damage), case, {"A"}, True, assoc) == "separate"
assert attach(replace(email, event_id="I3", claim=damage), damage_case, {"A"}, True, assoc) == "linked"
assert attach(replace(email, event_id="I4", claim=replace(shortage, incident="S2")), case, {"A"}, True, assoc) == "separate"
assert attach(replace(email, event_id="I5", claim=replace(shortage, delivery="D9")), case, {"A"}, True, assoc) == "separate"
assert attach(replace(email, event_id="I6"), replace(case, open=False), {"A"}, True, assoc) == "review"
transfer = Transfer("H1", "C41", 1, "specialist")
accepted = set()
assert accept(case, transfer, False, accepted) == case
assert accept(case, replace(transfer, case_version=0), True, accepted) == case
assert accept(case, replace(transfer, case_id="C42"), True, accepted) == case
updated = accept(case, transfer, True, accepted)
assert (updated.queue, updated.version) == ("specialist", 2)
assert accept(updated, transfer, True, accepted) == updated
assert damage_case.open and damage_case.queue == "damage"
action = Remedy("A1", "C41", shortage, 3, True)
target = {}
assert target_write(replace(action, approved=False), updated, 3, target) == ("denied", None)
assert target_write(replace(action, claim=damage), updated, 3, target) == ("denied", None)
assert target_write(replace(action, approved_quantity=4), updated, 3, target) == ("invalid quantity", None)
assert target_write(action, updated, 3, target) == ("created", "R1")
assert reconcile(action, target, False) == ("uncertain", None)
assert reconcile(action, target, True) == ("verified", "R1")
assert target_write(action, updated, 3, target) == ("existing", "R1")
assert target_write(replace(action, approved_quantity=2), updated, 3, target) == ("conflict", None)
assert target_write(replace(action, action_id="A2"), updated, 3, target) == ("invalid quantity", None)
assert len(target) == 1
assert reconcile(replace(action, action_id="A2"), target, True) == ("not found; review", None)
assert reconcile(replace(action, approved_quantity=2), target, True) == ("conflict", None)
assert damage_case.open
print("35 illustrative handover checks passed")
```

Expected: 35 illustrative handover checks passed. Three different interactions may link to one shortage case C41 after review. A different incident, delivery or damage claim does not silently join that case; a sender without permitted account access is denied even on a repeated event. A failed or stale transfer retains the original queue, while accepted handover moves responsibility to the specialist. A lost response after the approved replacement requires target reconciliation; repeating the same action returns R1 without creating another document. Reuse of the action ID with different facts, excess cumulative quantity and invalid approval are rejected. A new damage case remains open. Nine deliberately faulty variants failed the checks.

This is a sequential, in-memory demonstration, not an implementation of SAP, contact centre routing, identity verification, actual customer data protection, durable storage or distributed exactly-once effects. In a real system bind actor, case and action to authenticated permissions and independently approved claims; enforce unique action identity and scope in persistent storage; design and test concurrent case updates, ownership acknowledgements, uncertain write outcomes, access revocation, evidence retention and actual target business effects. Verify the real tenant's feature eligibility, email behavior, integrations and transaction controls before a deployment decision.

## Update log

- 25 December 2026: Expanded the spoken case study on cross-channel case identity, verified account access, handover acceptance, distinct claims and approved remedy reconciliation; added 35 locally executed illustrative checks.
