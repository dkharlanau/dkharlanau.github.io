---
layout: default
title: "SAP IDoc status 51 after a resend. Is it safe to reprocess?"
description: "Should you use BD87 after a replacement IDoc posts? Trace three deliveries and test how a duplicate check can lose a valid correction."
permalink: /labs/solution-architecture-bytes/idoc-reprocessing/
author: "Dzmitryi Kharlanau"
content_model: architecture
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_modified_at: 2026-12-26
last_reviewed: 2026-12-12
review_method: "Agent review of SAP IDoc Channel monitoring guidance and a local three-delivery Interface as Code experiment. No SAP execution or customer records."
search_intent: "Should I reprocess a status 51 IDoc in BD87 if a replacement already posted?"
career_impact: mapped
career_skills: [integration-recovery, integration-patterns, integration-ownership]
tags: [idoc, sap-integration, bd87, idempotency, solution-architecture]
hide_global_cta: true
structured_data:
  type: TechArticle
teaches: "Distinguish a failed delivery, a repeated approval and a newer correction before choosing a recovery action."
related:
  - /atlas/diagnostics/sap-idoc-status-diagnostics/
  - /atlas/diagnostics/sap-qrfc-trfc-diagnostics/
  - /labs/solution-architecture-bytes/selective-bp-replication/
  - /labs/industrial-ai/event-replay/
source_links:
  - title: "SAP Solution Manager — IDoc Channel monitoring and status history"
    url: https://support.sap.com/en/alm/solution-manager/expert-portal/monitoring-of-integration-scenarios/idoc-channel.html
  - title: "Synthetic customer interface contract"
    url: https://github.com/dkharlanau/interface-as-code/blob/2531b5d370460e76dc1587caf2759e541336dbb0/examples/sap-mdg-to-s4-customer/interface.yaml
  - title: "Three labelled deliveries"
    url: https://github.com/dkharlanau/interface-as-code/blob/2531b5d370460e76dc1587caf2759e541336dbb0/examples/sap-mdg-to-s4-customer/fixtures/replay.json
  - title: "Offline key check and counterexamples"
    url: https://github.com/dkharlanau/interface-as-code/blob/2531b5d370460e76dc1587caf2759e541336dbb0/tests/test_key_check.py
  - title: "IETF RFC 5789 — PATCH Method for HTTP"
    url: https://www.rfc-editor.org/rfc/rfc5789.html
  - title: "IETF RFC 7396 — JSON Merge Patch"
    url: https://www.rfc-editor.org/rfc/rfc7396.html
# ai-discovery-managed:start
primary_topic: "sap-integration"
ai_sidecar: "/ai/pages/labs--solution-architecture-bytes--idoc-reprocessing.json"
semantic_links:
  - type: "related_topic"
    title: "SAP IDoc status codes 02, 03, 30, 51, 53, 56, 64, 68 and 75"
    url: "/atlas/diagnostics/sap-idoc-status-diagnostics/"
  - type: "related_topic"
    title: "SAP qRFC and tRFC Troubleshooting: SMQ1, SMQ2 and SM58"
    url: "/atlas/diagnostics/sap-qrfc-trfc-diagnostics/"
  - type: "related_topic"
    title: "Selective BP replication: send only the customer block change"
    url: "/labs/solution-architecture-bytes/selective-bp-replication/"
  - type: "related_topic"
    title: "When a machine sends the same event twice"
    url: "/labs/industrial-ai/event-replay/"
# ai-discovery-managed:end
---
# SAP IDoc status 51 after a resend. Is it safe to reprocess?

Leave a failed delivery on hold until you know which business change still needs to happen. Apply that principle when deciding whether an inbound SAP IDoc should be reprocessed. A red status tells us that a processing attempt encountered a problem. It does not tell us whether the underlying business obligation is still outstanding. Sometimes the obligation has already been fulfilled by another message. Sometimes a newer decision has changed what the receiving system needs to store.

Consider a company that maintains customer addresses in SAP Master Data Governance and distributes approved changes to another SAP system. A customer moves to house number fourteen. The first inbound delivery fails. A replacement arrives a few minutes later and succeeds. Then the data owner discovers that the house number was recorded incorrectly and approves a correction to forty-one. The correction also succeeds. At this point an operator sees the original red delivery and decides that support should clear the error list.

The operator could make the data worse. If an older address is accepted by the receiving application after the newer correction, the customer record returns to number fourteen. The error monitor might now show three successful processing attempts while the next delivery goes to the wrong address. This case uses invented address numbers and a deliberately simple overwrite behaviour to explore the architecture. It is not a report from a client system.

## The house number went back to 14

Name the three deliveries so we can reason precisely. At nine in the morning, delivery M one carries approval A seventeen for house number fourteen. The receiving IDoc has status fifty-one. At nine twelve, M two carries the same approved change. It reaches status fifty-three and the receiving application's change evidence shows number fourteen. At nine twenty, M three carries approval A eighteen, the correction to number forty-one. Its processing succeeds, and the application evidence shows forty-one.

What is actually wrong at nine thirty? The original M one has failed, but the business address is correct according to the later approval. That is an interesting difference between a technical incident and an unresolved business operation. The technical history is accurate. We should not rewrite it to make it look as though the first attempt succeeded. We also should not create a new business effect merely to obtain a green dashboard.

An IDoc is a structured intermediate document used to exchange information between applications. It contains administrative and routing information, business data segments and processing status records. Those records identify events in the processing lifecycle. SAP documents inbound status fifty-one as an application posting error and status fifty-three as an application document posted. The precise business effect and supported recovery depend on the receiving interface, its process code, message mapping and application logic. A status fifty-one on one delivery does not mean no other delivery has applied the same change. A status fifty-three does not tell us that a later address correction is still present.

Four records matter here. The first is the approved change in the source, including which field and scope it concerns. The second is the delivery and its processing history. The third is the actual application state and change evidence in the receiver. The fourth is the evidence of any required dependent effects, such as an outbound event or a business process that must react to a particular change. We may have enough evidence for the first three but not the fourth.

## What I would check before BD87

The receiving system's supported IDoc monitor, for example WE02 in an applicable SAP deployment, can help inspect the current status history and the application error. The [IDoc status guide](/atlas/diagnostics/sap-idoc-status-diagnostics/) explains those monitor boundaries in more detail. The SAP [IDoc Channel monitoring guidance]({{ page.source_links[0].url }}) explains why the status at the time of an alert may differ from the later display. A periodic background job might already have processed the failure. The first requirement is to establish what has actually happened since the alert was raised.

Start by capturing the receiving system and client, inbound delivery reference, interface or message type, relevant time, and the current processing outcome. Look for the application error rather than just the status number. Then ask the integration owner to establish what M one and M two carried. Was M two a resend of A seventeen, or did the sender read the current record and build a new message? Two deliveries for the same customer within a short interval may still represent different approved changes.

To prove equivalence, we need an agreed operation reference or independently verified mapping to the authoritative approved change, plus the relevant business content and scope. If our interface has no reliable source revision or operation identifier, do not invent one using the receiving timestamp. Ask the teams to correlate the available source record, message content, middleware trace and application evidence. A matching final house number alone cannot establish that the intended change was applied by the replacement.

The scope is important. An address might have multiple usages or validity periods. The same customer number can exist in different receiving contexts, and separate changes may concern different organisational assignments. Before comparing two deliveries, identify which target object, address use, validity and system are involved. Check whether the field is governed by the source or by the receiver. If the receiver is allowed to own part of the address, replaying a full source snapshot could overwrite a legitimate local change even when the source version is newer.

At that point we should know what evidence is missing. If the source owner proves M one and M two both represent A seventeen for the same scope. The receiver's trace proves M two was accepted and that A eighteen later replaced the address. There is also evidence that no dependent effect remains outstanding. Under those conditions I would propose leaving the old failed delivery unreplayed and ask the responsible owner to document the technical disposition under the approved support procedure. We retain the historical failure and the supporting links. We do not force a status change or clear a queue simply to improve the dashboard.

If M two instead belonged to another address use, or if the application reference could not be found, the decision would change. The incident remains open until the source and target owners can establish the unmet obligation. Even where reprocessing is supported by an operational transaction such as BD87, its availability does not authorize this particular recovery. Confirm the original cause is corrected, establish whether the proposed recovery is still valid and safe under current versions, and use the authorised procedure. Do not use the failed message as an instruction to write arbitrary data to the receiver.

## Which identifier would you keep?

This is where an architect has to make the word duplicate precise. Take the customer number as a proposed idempotency key. An idempotent operation can be repeated without producing an additional intended effect. The customer number is certainly useful for locating the record to update. But if the receiving system remembers the customer number as the identity of a completed operation, a later legitimate correction to that same customer can be suppressed. The lookup identity and the operation identity have different jobs.

A second option is to use the IDoc or delivery identifier. That tells us which transmission we are looking at. But a resend may receive a different delivery number even though it carries the same approved operation. If M one and M two are considered different business operations merely because their delivery identifiers differ, our duplication check does not protect that operation.

A third option is an authoritative change identifier, scoped to the producer, consumer and business object or operation boundary as appropriate. The same operation must retain its identity over retries. A newly approved correction receives a different identity. The consumer should also establish whether a repeated identity carries the same intended change. If an identity reappears with a different address or incompatible scope, it is a contract violation rather than a harmless retry. Treat it as a conflict and investigate.

The public [customer interface contract]({{ page.source_links[1].url }}) in Interface as Code provides a small example of these questions. Its declared key is the customer identifier. The [labelled delivery fixture]({{ page.source_links[2].url }}) independently groups M one and M two as the same approval, and M three as a separate correction. The key check compares whether two deliveries that belong to one operation actually share the same key, and whether deliveries for different operations are accidentally grouped together.

Customer ID yields a collision across separate approvals. Delivery ID splits one approval into two keys. Change ID matches the intended grouping for this sample. Now change only the second delivery's proposed change key from A seventeen to A eighteen. The number of different keys is still two, and the number of independent operations is also two. But the first operation now has two keys, and the second key refers to two different operations. Matching totals hide both mistakes.

Notice what this test does not prove. It does not demonstrate that a particular standard IDoc exposes the proposed change identifier, that the receiving system actually uses the key, or that an application write is protected by it. A transport tool can test the grouping with prepared data. An integration design needs to verify where the identity is generated, how it is propagated, how conflicts are handled, how long processing evidence is retained and where the receiver enforces the contract.

## A perfect duplicate check still lets the wrong address through

Remove M two from the case. The correction A eighteen arrives first and posts the correct address. A seventeen arrives later. Both operation identifiers are new to the receiver. If the only check is whether the identifier has been seen before, the second message can still overwrite the first. Uniqueness does not enforce sequence.

For a current-address replica, consider an authoritative version rule for the relevant address scope. The source owner defines how two revisions can be compared. The consumer records the applied version with the updated value under a suitable atomic consistency boundary. A repeated version with a different value requires investigation. An older snapshot should not replace a newer approved snapshot simply because it arrived last. A receiver-side timestamp is not a source approval sequence.

This is a proposed design for replacing a complete, independently valid current value. A partial update has different semantics. If A seventeen changes a street and A eighteen changes only a delivery preference, the later patch does not necessarily supersede the earlier one. Rejecting every older message could lose the street change. Likewise, an operation that creates a financial transaction, sends a notification or triggers work may have an effect that cannot be inferred from the final current record. We need the required movement or event history to reconcile those obligations.

### A late change can still be necessary

Change the example slightly. Approval A seventeen now moves the shipping address to Birch Road, house number fourteen. Approval A eighteen changes the delivery instruction to use the side entrance. It does not correct the address. The second approval arrives first. If our receiver stores only one customer-wide version, it records version eighteen and rejects version seventeen when that arrives. The result contains the new instruction and the old address. Both approvals were valid, but one of them disappeared from the current record.

The opposite mistake is to allow any older change to update any field. A street and house number usually form one meaningful address. If we update the street from one approval and the house number from another, we could create a combination that the data owner never approved. At this point the most important design decision is not the size of a payload. It is the unit of meaning that may be replaced together.

Consider a contract where the shipping address and delivery instruction are genuinely independent, approved groups. Each message carries the complete values and authoritative revision for its own group. The receiver retains the last applied revision separately for each group. The instruction can advance to version eighteen while the address is still at sixteen. The later arrival of the complete address at seventeen can then update the address without changing the instruction. By contrast, if the address has already advanced to nineteen, the older address cannot replace it.

I would use that approach only after the process owner and integration owner establish that the two groups really are independent. A combined business approval, a cross-field validation rule or a required downstream effect might make them dependent. In that situation, use a jointly consistent snapshot or an ordered operation history, rather than assembling a new business state from pieces of different approvals. If an update contains only the house number, we cannot pretend that it carries a complete approved address group.

Partial updates also need an explicit representation of omission and removal. A missing instruction is not an instruction to erase it. A contract may represent intentional removal as an empty value or another explicit operation. For an HTTP API, the patch format and atomic update rules must be agreed; the HTTP PATCH standard does not prescribe one default format. SAP message semantics must be verified separately. The small exercise later in this article makes an explicit group contract so that we can see exactly when a late arrival is still needed, and when it would make the receiver inconsistent.

<figure>
  <img src="/assets/img/learning/architecture-bytes/group-versions.svg" width="480" height="353" loading="lazy" decoding="async" alt="In an independent-group example, delivery instruction revision 18 arrives before shipping address revision 17. A customer-wide cursor loses address revision 17; group versions retain it while preserving instruction revision 18.">
  <figcaption>Only use group revisions when the business contract proves independent, complete groups; keep jointly approved address fields together.</figcaption>
</figure>

### The cost of waiting for a missing change

There are therefore two useful alternatives. If the consumer needs every business transition, a version gap should be visible and may need to hold subsequent work until the missing operation is recovered under the agreed policy. That costs time and operational effort. If the consumer needs only the latest authoritative snapshot, it may be possible to accept a newer complete snapshot, retain the earlier delivery history and investigate separate required effects with their owners. That can improve availability, but only within the explicit snapshot contract. I would not extend it silently to instructions where missing an earlier step creates an obligation that remains outstanding.

The same reasoning applies to an API or event bus. In the [selective business partner replication study](/labs/solution-architecture-bytes/selective-bp-replication/) and the [machine event replay exercise](/labs/industrial-ai/event-replay/), the central question remains whether the receiver needs the latest state or every business event. Changing the transport does not remove the need for stable business operation identity, scope, sequence and reconciliation. A newer platform can support these mechanisms, but the contract must state what they mean. A large language model can help a support analyst gather authorised evidence and propose a classification. It should not press reprocess, modify statuses or infer that a write is safe from a green message alone. The current business decision and recovery authority remain with the responsible owners.

Before approving a design I would rehearse the original failure, the successful replacement, the late correction, arrival in reverse order, an identity reused with changed content, and an unavailable or contradictory target record. Verify that the same operation is recognized without losing a later correction. Verify that the current value remains correct and that each required downstream effect is accounted for. If the application cannot establish the outcome of an earlier attempt, keep that uncertainty visible.

The mental model is delivery, decision, sequence and effect. A delivery tells us how the data travelled. A decision tells us which approved operation it represents. Sequence tells us which change may replace another, under a declared contract. Effect tells us what actually happened in the receiving application and beyond. If we cannot answer one of those questions, a red status is not enough evidence to choose a recovery action.


## After listening: compare key grouping and recovery evidence

[Run the original offline key check](https://github.com/dkharlanau/interface-as-code/blob/2531b5d370460e76dc1587caf2759e541336dbb0/docs/sap-idoc-interface-documentation.md#can-the-duplicate-check-lose-the-next-correction) at the pinned Interface as Code revision. The [key-check tests]({{ page.source_links[3].url }}) distinguish collisions and splits even when the totals match. In the labelled three-delivery fixture, the customer key merges two independent operations, the delivery key splits the repeated approval, and the change key fits the prepared labels. These are grouping results, not a posting test.

<details class="study-review">
  <summary>Compare the pairs</summary>
  <p>M1 and M2 now carry different keys for the same operation. M2 and M3 share a key across two operations. I would put those two pairs in the acceptance test. A comparison of the totals passes both versions.</p>
</details>

[Try the decision with two systems that disagree](/learn/packs/bp-mdg-replication/#case-4). Change which system owns the field and decide which evidence is required before making a recommendation.

For the additional local fixture, a source owner supplies independently verified approval and current target-state records for one scoped complete address value. A replacement proof includes an application reference, verified posting evidence and a separately supplied indication that all required effects are accounted for. The model assumes these observations are already authorised and trustworthy when the completeness flag is true. It is not a real IDoc parser, SAP recovery transaction, general idempotent receiver, ordering algorithm for partial updates or remote-write protocol. Save as `recovery.py` and run `python3 recovery.py` with Python 3.10 or newer.

```python
from dataclasses import dataclass, replace

@dataclass(frozen=True)
class Change:
    source: str
    target: str
    customer: str
    use: str
    operation: str
    revision: int
    house: str

def scope(c):
    return (c.source, c.target, c.customer, c.use)

def identity(c):
    return scope(c) + (c.operation,)

@dataclass(frozen=True)
class Delivery:
    number: str
    change: Change
    status: int

@dataclass(frozen=True)
class Posting:
    delivery: Delivery
    verified: bool
    effects_complete: bool
    reference: str

def disposition(failed, postings, approved, current, complete):
    # These are independently supplied, verified records for the declared scope.
    # The verdict is a review recommendation, never authority to reprocess.
    if complete is not True or approved is None or current is None:
        return "evidence unresolved"
    if failed.status != 51:
        return "check current delivery status"
    if scope(failed.change) != scope(approved) or current != approved:
        return "reconcile current state"
    if approved.revision < failed.change.revision:
        return "reconcile approval sequence"
    # A repeated identity with a different intended operation is a conflict.
    for p in postings:
        if identity(p.delivery.change) == identity(failed.change):
            if p.delivery.change != failed.change:
                return "operation conflict"
    if identity(approved) == identity(failed.change) and approved != failed.change:
        return "operation conflict"
    # Exact scoped, content-matched independent application evidence.
    matches = [p for p in postings
               if p.delivery.number != failed.number and p.delivery.status == 53
               and p.delivery.change == failed.change
               and p.verified is True and p.reference]
    if not matches:
        return "replacement unresolved"
    if len({p.reference for p in matches}) != 1:
        return "replacement evidence ambiguous"
    if any(p.effects_complete is not True for p in matches):
        return "effects unresolved"
    return "do not replay; owner disposition"

class Snapshot:
    # A teaching model of an independently approved complete address value.
    # Not durable, concurrent, or a real application transaction.
    def __init__(self):
        self.current = {}
        self.seen = {}

    def accept(self, c):
        key = identity(c)
        if key in self.seen:
            return "duplicate" if self.seen[key] == c else "operation conflict"
        previous = self.current.get(scope(c))
        if previous and previous.revision == c.revision and previous != c:
            return "revision conflict"
        self.seen[key] = c
        if previous and c.revision < previous.revision:
            return "stale"
        self.current[scope(c)] = c
        return "applied"

def checks():
    count = 0
    def check(actual, expected):
        nonlocal count
        assert actual == expected, (actual, expected)
        count += 1

    a = Change("MDG","S4","C7","shipping","A17",17,"14")
    b = replace(a, operation="A18", revision=18, house="41")
    m1 = Delivery("M1",a,51)
    m2 = Delivery("M2",a,53)
    proof=Posting(m2,True,True,"ref-17")

    def ask(postings=(proof,), approved=b, current=b, complete=True, failed=m1):
        return disposition(failed,postings,approved,current,complete)

    check(ask(), "do not replay; owner disposition")
    check(ask(approved=a,current=a), "do not replay; owner disposition")
    check(ask(complete=False), "evidence unresolved")
    check(ask(current=None), "evidence unresolved")
    check(ask(failed=replace(m1,status=53)), "check current delivery status")
    check(ask(current=a), "reconcile current state")
    check(ask(approved=replace(b,target="other"),current=replace(b,target="other")),
          "reconcile current state")
    check(ask(approved=replace(a,operation="A16",revision=16),
              current=replace(a,operation="A16",revision=16)), "reconcile approval sequence")
    check(ask(postings=()), "replacement unresolved")
    check(ask(postings=(replace(proof,verified=False),)), "replacement unresolved")
    check(ask(postings=(replace(proof,reference=""),)), "replacement unresolved")
    check(ask(postings=(replace(proof,delivery=replace(m2,status=51)),)), "replacement unresolved")
    check(ask(postings=(replace(proof,delivery=replace(m2,number="M1")),)), "replacement unresolved")
    check(ask(postings=(replace(proof,delivery=replace(m2,change=replace(a,use="billing"))),)),
          "replacement unresolved")
    check(ask(postings=(replace(proof,delivery=replace(m2,change=replace(a,operation="A99"))),)),
          "replacement unresolved")
    check(ask(postings=(replace(proof,delivery=replace(m2,change=replace(a,house="90"))),)),
          "operation conflict")
    check(ask(approved=replace(a,house="90"),current=replace(a,house="90")), "operation conflict")
    check(ask(postings=(replace(proof,effects_complete=False),)), "effects unresolved")
    check(ask(postings=(proof,replace(proof,reference="another"))), "replacement evidence ambiguous")
    check(ask(postings=(proof,proof)), "do not replay; owner disposition")

    s=Snapshot()
    check(s.accept(a),"applied")
    check(s.accept(a),"duplicate")
    check(s.accept(b),"applied")
    check(s.accept(a),"duplicate")
    check(s.current[scope(a)],b)
    check(s.accept(replace(a,house="90")),"operation conflict")
    check(s.current[scope(a)],b)
    t=Snapshot()
    check(t.accept(b),"applied")
    check(t.accept(a),"stale")
    check(t.current[scope(a)],b)
    check(t.accept(replace(b,operation="other",house="90")),"revision conflict")
    check(t.accept(replace(a,use="billing")),"applied")
    check(t.current[scope(a)],b)
    print(f"{count} checks passed")

if __name__ == "__main__":
    checks()
```

Expected: `33 checks passed`. The exact posted replacement, complete effect evidence and correct current revision produce a recommendation not to replay the old failure, subject to the owner's approved disposition. Missing or contradictory evidence, missing effects, mismatched scope and changed identity content stay unresolved. The separate in-memory snapshot projection shows why a late older version cannot overwrite the current value even when its operation ID is new. Eleven deliberately faulty variants were rejected in local checks. No SAP execution, production access, actual address change, concurrent processing or status manipulation was performed.

## Practice: when the customer-wide cursor is the wrong boundary

This is a separate variant from the original address correction. The new approval A18 changes only a delivery instruction, not the shipping address; A17 remains required. Compare the two receivers against the same prepared events. One incorrectly uses a single customer-wide cursor. The second accepts independently governed, complete group snapshots with comparable authoritative revisions, one known baseline per group and a stable operation identity within each group. The address is one group containing street and house number; the instruction is another. These are classroom-defined groups, not a claim about standard SAP field or message semantics. If the actual business approval couples the groups, this model must refuse it rather than split the update.

Save the example as `group_versions.py` and run `python3 group_versions.py` with Python 3.10 or later. The receiver checks the declared scope, prepared approval and coverage indicators, identity and revision, exact group membership and value rules. An omitted field is rejected, not treated as a clear. A blank delivery instruction is deliberately permitted by this local contract. For HTTP APIs, compare [RFC 5789](https://www.rfc-editor.org/rfc/rfc5789.html) on atomic application of a patch and conditional requests with [RFC 7396](https://www.rfc-editor.org/rfc/rfc7396.html) for the specific JSON Merge Patch omission and removal semantics. Neither defines a SAP IDoc contract; inspect the exact mapping and processing owner before applying those ideas.

~~~python
"""Prepared current-state projection, not SAP IDoc or API execution."""
from dataclasses import dataclass, replace

SCOPE = ("MDG", "S4", "C7", "shipping")
FIELDS = {
    "address": {"street", "house"},
    "instruction": {"delivery_note"},
}


@dataclass(frozen=True)
class GroupChange:
    scope: tuple
    group: str
    operation: str
    revision: int
    fields: tuple
    complete: bool = True
    approved: bool = True


class GroupReplica:
    def __init__(self, baseline, independent=True):
        # Independent approved groups and baseline coverage are assumptions.
        self.current = dict(baseline)
        self.independent = independent
        self.seen = {}

    def apply(self, change):
        if self.independent is not True:
            return "joint contract required"
        if (change.scope != SCOPE or change.approved is not True
            or change.group not in FIELDS or not change.operation):
            return "scope or authority unresolved"
        fields = dict(change.fields)
        if (change.complete is not True
            or len(change.fields) != len(fields)
            or set(fields) != FIELDS[change.group]
            or any(not isinstance(v, str) for v in fields.values())
            or (change.group == "address" and not all(fields.values()))
            or type(change.revision) is not int or change.revision < 0):
            return "incomplete or invalid group"
        if change.group not in self.current:
            return "group baseline unresolved"
        # Field order in a record does not change its business content.
        normalized = replace(change, fields=tuple(sorted(fields.items())))
        key = change.group, change.operation
        if key in self.seen:
            return "duplicate" if self.seen[key] == normalized else "operation conflict"
        previous_revision, previous_fields = self.current[change.group]
        if change.revision < previous_revision:
            return "stale in group"
        if change.revision == previous_revision:
            return "revision unresolved"
        # One complete group is replaced together in this in-memory model.
        self.current[change.group] = (change.revision, normalized.fields)
        self.seen[key] = normalized
        return "applied"


def legacy_customer_cursor(baseline, changes):
    """Incorrect control for this independent-group exercise."""
    result = dict(baseline)
    latest = max(v[0] for v in result.values())
    for c in changes:
        if c.revision > latest:
            result[c.group] = c.revision, tuple(sorted(c.fields))
            latest = c.revision
    return result


def exercise():
    count = 0

    def check(actual, expected):
        nonlocal count
        assert actual == expected, (actual, expected)
        count += 1

    baseline = {
        "address": (16, (("house", "6"), ("street", "Oak Lane"))),
        "instruction": (16, (("delivery_note", "Call first"),)),
    }
    address = GroupChange(
        SCOPE, "address", "A17-address", 17,
        (("street", "Birch Road"), ("house", "14"))
    )
    note = GroupChange(
        SCOPE, "instruction", "A18-instruction", 18,
        (("delivery_note", "Use side entrance"),)
    )
    corrected = replace(
        address, operation="A19-address", revision=19,
        fields=(("street", "Birch Road"), ("house", "41"))
    )
    clear = replace(
        note, operation="A20-instruction", revision=20,
        fields=(("delivery_note", ""),)
    )

    # The customer-wide cursor incorrectly loses the independently required group.
    wrong = legacy_customer_cursor(baseline, (note, address))
    check(wrong["address"], baseline["address"])
    check(wrong["instruction"][0], 18)

    first = GroupReplica(baseline)
    check(first.apply(note), "applied")
    check(first.apply(address), "applied")
    check(first.current["address"], (17, (("house", "14"), ("street", "Birch Road"))))
    check(first.current["instruction"], (18, note.fields))

    forward = GroupReplica(baseline)
    check(forward.apply(address), "applied")
    check(forward.apply(note), "applied")
    check(forward.current, first.current)

    check(first.apply(replace(address, fields=tuple(reversed(address.fields)))), "duplicate")
    check(first.apply(replace(address, fields=(("street", "Birch Road"), ("house", "99")))),
          "operation conflict")
    check(first.apply(corrected), "applied")
    check(first.apply(address), "duplicate")
    check(first.current["address"], (19, (("house", "41"), ("street", "Birch Road"))))

    reverse = GroupReplica(baseline)
    check(reverse.apply(corrected), "applied")
    check(reverse.apply(address), "stale in group")
    check(reverse.current["address"], first.current["address"])
    check(reverse.apply(replace(corrected, operation="another")), "revision unresolved")

    before = dict(first.current)
    # A house-only patch is not a complete address group.
    invalid = replace(corrected, operation="A21-address", revision=21, fields=(("house", "7"),))
    check(first.apply(invalid), "incomplete or invalid group")
    check(first.apply(replace(invalid, fields=(("house", "7"), ("street", "")))),
          "incomplete or invalid group")
    check(first.apply(replace(invalid, fields=(("house", "7"), ("house", "8"), ("street", "Oak Lane")))),
          "incomplete or invalid group")
    check(first.apply(replace(clear, fields=())), "incomplete or invalid group")
    check(first.apply(replace(clear, fields=(("delivery_note", None),))), "incomplete or invalid group")
    check(first.apply(replace(clear, fields=(("delivery_note", ""), ("house", "7")))),
          "incomplete or invalid group")
    check(first.apply(replace(clear, complete=False)), "incomplete or invalid group")
    check(first.apply(replace(clear, group="local_preference")), "scope or authority unresolved")
    check(first.apply(replace(clear, approved=False)), "scope or authority unresolved")
    check(first.apply(replace(clear, scope=("MDG", "S4", "C7", "billing"))), "scope or authority unresolved")
    check(first.current, before)

    check(first.apply(clear), "applied")
    check(first.current["instruction"], (20, (("delivery_note", ""),)))
    check(first.current["address"], before["address"])
    check(first.apply(clear), "duplicate")
    check(GroupReplica({"address": baseline["address"]}).apply(note), "group baseline unresolved")
    check(GroupReplica(baseline, independent=False).apply(address), "joint contract required")
    print(f"{count} independent group checks passed")


if __name__ == "__main__":
    exercise()
~~~

Expected: `35 independent group checks passed`. The incorrect receiver retains the address at revision sixteen after receiving instruction eighteen and address seventeen. The group-based receiver reaches the same prepared current state in either arrival order. A newer complete address at nineteen supersedes address seventeen, but an incomplete address, a conflicting identity, an unapproved value, a missing baseline or a joint contract cannot be silently accepted. Clearing an instruction leaves the address intact.

Challenge the implementation by replacing the group revision comparison with a maximum revision across the entire customer. The late-but-required address case should fail. Then relax the rule for complete address membership or allow an empty street; the checks should reject those incorrect designs. These checks concern only a prepared in-memory current-state projection. They are not evidence of actual SAP payloads, field ownership, transactional concurrency, transport, authority, dependent effects or ordered transition delivery. The real write service must verify those boundaries independently.

## Evidence and limitations

The [SAP IDoc Channel guidance]({{ page.source_links[0].url }}) describes monitoring, status history and the distinction between an earlier alert and a later display. SAP's [inbound processing test documentation](https://help.sap.com/saphelp_em900/helpdata/en/4b/4c3bba3b71265ce10000000a421937/content.htm?no_cache=true) explains inbound 51 and 53 processing outcomes. Verify the actual message mapping, business data ownership, target application behaviour, retention, authorizations and approved support procedure in the relevant release. The sample approval references and address numbers are illustrative and do not imply that a standard message carries such identifiers. The pinned key-check project tests grouping only; the additional fixture tests a limited decision and snapshot model, not real SAP posting behaviour.

## Update log

- 26 December 2026: added the independent-group variant, directional arrival-order diagram, RFC patch boundary references and 35 local group-revision checks. Original replacement and snapshot checks rerun; 13 incorrect group implementations rejected. No SAP execution.

- 25 December 2026: expanded the spoken case with technical delivery versus business approval, scoped replacement evidence, independent effects, sequence, partial updates and controlled recovery. Checked SAP guidance and the exact pinned Interface as Code contract, labelled fixture and test source. Executed 33 local checks and 11 deliberately faulty variants. Retained the original review record.
