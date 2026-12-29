---
layout: default
title: "Event Contracts for SAP Integrations: Payloads, Versions and Consumers"
description: "Define an event contract for SAP integrations: event meaning, payload, delivery assumptions, version changes and consumer recovery."
tags: [concept, sap-integration, event-driven, contracts]
permalink: /atlas/concepts/event-contracts/
parent: Concepts
robots: index,follow
sitemap: true
status: reviewed
verified: true
review_method: agent_source_review
last_reviewed: 2026-12-10
last_modified_at: 2026-12-29
content_updated_at: 2026-12-29
search_intent: "What should an event contract define for an SAP integration?"
atlas_section: concepts
domain: Integration
subdomain: Event-driven integration
concept_type: design guide
sap_area: Business events
business_process: Cross-system integration
level: 2
expert_context:
  enabled: false
related:
  - /atlas/sap/sap-integration-suite/
  - /atlas/concepts/synchronous-vs-asynchronous-integration/
  - /atlas/concepts/idempotency/
source_links:
  - title: "SAP Business Events on SAP Business Accelerator Hub"
    url: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/8308e6d301d54584a33cd04a9861bc52/8cbf952e55364254be2da77aa1342aa5.html
  - title: "CloudEvents specification 1.0.2"
    url: https://github.com/cloudevents/spec/blob/v1.0.2/cloudevents/spec.md
  - title: "AsyncAPI specification 3.0"
    url: https://github.com/asyncapi/spec/blob/v3.0.0/spec/asyncapi.md
  - title: "Confluent Schema Registry: Schema Evolution"
    url: https://docs.confluent.io/platform/current/schema-registry/fundamentals/schema-evolution.html
study_example:
  comparison: true
  anchor: snapshot-conflict
  name: Can the consumer replace 24 pieces with 20?
  description: A delivery event reports two cases of twelve pieces at revision 2. A correction says ten per case. In this
    example the consumer checks the source and event ID first, then compares revisions for the same delivery item. A new event
    ID alone cannot authorise replacing 24 pieces with 20.
  citation: https://github.com/cloudevents/spec/blob/v1.0.2/cloudevents/spec.md
  reference: CloudEvents 1.0.2 event identity
  prompt: What changed on the corrected event?
  mode: trace
  stages: Event ID|Revision|Replace
  cases:
  - label: Same ID
    at: 0
    finding: The payload changed under an existing event identity.
    summary: Is this an ordinary redelivery?
    detail: The original event described twelve pieces per case. The same source and ID now describe ten. Keep the saved 24
      pieces and ask the producer to resolve the conflicting records.
  - label: New ID
    at: 1
    finding: Two different quantities claim revision 2.
    summary: Why does the fresh ID fail to settle it?
    detail: The corrected event has a distinct identity, but the item revision is unchanged. In this snapshot contract, flag
      the conflict and retain the accepted quantity until the producer supplies an authoritative revision.
  - label: New ID + rev
    at: 2
    finding: Revision 3 replaces the saved quantity with 20 pieces.
    summary: Why does the consumer keep only twenty?
    detail: The corrected event has a new ID and a later revision. Two cases of ten replace the previous snapshot. Adding
      twenty to the previous quantity would count the same delivery twice.
  related_example: /atlas/concepts/rest-vs-odata-vs-soap-vs-idoc-vs-events/#notification-read-time
  related_label: Compare a change notification with a later read of the order
---

# Event contracts for SAP integrations: payloads, versions and consumers

A warehouse sends two notifications about the same delivery item. The first says 24 pieces. The second says two cases. Should the tracking application add the second quantity, replace the first, or leave the item alone?

An event contract tells the consumer how to interpret what happened. Specify the unit, whether the payload carries a complete state or an adjustment, and which identifiers distinguish a redelivery from a correction. A schema check can succeed in all three situations.

Worked example · [Decide which delivery revision to accept](#snapshot-conflict)

## What to record in the contract

1. **Business meaning.** Name the occurrence and the conditions under which it is emitted. Is it a fact that a delivery was created, a signal that some data changed, or a request for another system to perform work? Define the source of truth.
2. **Identity and scope.** Define the event identity, source, business-object reference and tenant or organizational scope. State whether an identity remains stable on redelivery and how a consumer distinguishes a retry from a distinct occurrence.
3. **Payload and access.** Describe required and optional fields, types, units and sensitive-data restrictions. State whether the event includes the data needed for action or whether the consumer must call a separately authorized API.
4. **Delivery and recovery.** Document the actual transport and subscription, duplicate and ordering assumptions, retention, consumer acknowledgement and recovery responsibilities. A message accepted by a broker is not evidence that a target business operation succeeded.
5. **Change and ownership.** Name the owner, versioning policy, compatibility expectations, notification channel and retirement process. Record how consumers learn about a breaking change and who approves exceptions.

These are design questions, not features automatically supplied by an event broker. A single producer and consumer still benefit from a written agreement; the level of formality should fit the risk.

## CloudEvents, AsyncAPI and the broker have different roles

[CloudEvents 1.0.2](https://github.com/cloudevents/spec/blob/v1.0.2/cloudevents/spec.md) defines a common way to describe event data and context. [AsyncAPI](https://github.com/asyncapi/spec/blob/v3.0.0/spec/asyncapi.md) can describe message-driven application operations and channels in a machine-readable document. Neither specification provides a broker or enforces business correctness by itself.

SAP's [S/4HANA on-premise business-event documentation](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/8308e6d301d54584a33cd04a9861bc52/8cbf952e55364254be2da77aa1342aa5.html) describes CloudEvents 1.0 in the documented scenario and says catalog events have payload schemas. Check the actual event catalog, SAP product, edition and release before assuming a particular event, field or format exists. Other integration events can use different contracts.

## Example: a changed delivery

Suppose a producer sends a hypothetical `delivery.changed` notification to a tracking consumer. The contract says which source and delivery reference identify the object, which fields are present, whether the message is a change notification or a full snapshot, and which authorized API supplies further details. The tracking team records how it detects a duplicate and how it reconciles state after an outage.

Test a change with two readers. Give the old reader a payload that still contains a number but now measures cases. If it silently treats two cases as two pieces, a structural check has missed a business error. Run both reader versions against a known quantity and compare the saved result. The snapshot rules in the following example belong to the illustrative contract used in the exercise below.

{% include study-comparison.html %}

## Plan changes and recovery together

Before publishing a new version, inventory active consumers, check compatibility against the supported history, run contract tests and agree a migration window. [Confluent's Schema Registry documentation](https://docs.confluent.io/platform/current/schema-registry/fundamentals/schema-evolution.html) distinguishes backward, forward and full compatibility; the result depends on the schema format and configured policy. A registry is useful for structural checks, but it cannot establish that a field still has the same business meaning.

For a failed consumer, identify the event, source and version; check the consumer error and whether a side effect already occurred; then use the documented replay or recovery path. Keep payloads and logs within the data-access rules for the landscape. For request identity and duplicate effects, see [idempotency in SAP integrations](/atlas/concepts/idempotency/).

## Listen: protect the meaning of an event
{: #listen-event-meaning-version-consumer}

An event contract should protect the meaning of a business fact, not just the shape of a message. That is the principle I would use when designing an integration between an ERP system and another application. If two teams can read the same number and reach different business conclusions, their contract is incomplete, even when every message passes validation.

Imagine a warehouse preparing a delivery for a customer. The order calls for twenty-four items. An ERP service sends a delivery event to a tracking application, and the application displays the quantity that is ready for collection. The integration looks quite small. We have an identifier for the delivery and a number for the quantity. We might think that the difficult part is connecting the systems, and that once the connection works, the rest will be easy.

Now imagine that the warehouse starts handling cases as well as individual items. One case contains twelve items. The producer sends a quantity of two. Its developers know that they mean two cases, but the tracking application still treats the number as two individual items. The message is valid JSON. The number is a positive integer. The broker delivers it correctly. Nevertheless, the customer sees that only two of the twenty-four items are ready. Where exactly did the failure occur? The first place I would investigate is the agreement about the quantity, not the networking layer.

This is what an event contract is for. It describes a business occurrence, the information carried with that occurrence, and the limits of what the receiver is allowed to conclude from it. In our example, we must agree that the event reports the quantity prepared for a particular delivery item. It is not a command to reduce warehouse stock. It is not confirmation that the carrier collected the goods. Those are different business facts with different owners. Naming the event precisely is already an important part of engineering the solution.

### Start with one business decision

Before drawing a diagram, I would ask the tracking team what decision it wants to make. Does it only want to show the latest prepared quantity, or does it need to reconstruct every movement in the warehouse? These requirements sound similar, but they can lead to very different integration designs. A dashboard showing the current quantity may be able to read the latest state through an API after receiving a notification. A movement audit needs the details of each occurrence, including corrections. Reading the latest state tomorrow cannot tell us what happened yesterday if those details have been overwritten.

For this lesson we will use a small snapshot contract. Each event carries the prepared quantity of one delivery item at the revision reported by the producer. A snapshot is the state of that item at a particular point, rather than the difference from its previous state. When the warehouse changes the quantity from twenty-four to twelve, we publish twelve, not minus twelve. The consumer replaces the earlier displayed value only when the new revision is greater. This is an explicit agreement in our example, not a general property of events.

Why does this distinction matter? Suppose the consumer misses the update from twenty-four to twelve, but later receives a snapshot with six. It can still display six correctly, assuming the source and revision are valid. If the messages contained differences instead, missing minus twelve would leave its calculation wrong. It would need to detect the missing revision, recover the missing movement and apply the changes in the correct order. The snapshot costs more when the state is large, and a movement stream can offer a better history. Choosing between them depends on the business question, the data volume and recovery requirements.

### Three identities, three purposes

Let us look at the actual message. An event has an identity, and the business object has an identity. We also need a way to distinguish successive states of the business object. These are separate concepts. A delivery can produce many events over its lifetime, so using the delivery number alone as the event identity would cause us to discard legitimate updates. On the other hand, treating every receipt of the same event as a new update can create duplicate effects.

CloudEvents is a useful standard here. It defines common metadata for describing an occurrence across different technologies. Its identity convention combines the event source with the event identifier. The producer is responsible for keeping that combination unique for distinct events. A repeated delivery of an event can retain the same identity. For this exercise the repeated event must also have the same content; changes to transport headers are outside the event body. The specification does not define our delivery item number, quantity, or business revision. Those are part of our application contract. Nor is the standard's own version number the version of our delivery payload. Both must be understood separately.

In the example, the source identifies the producing service. The event ID identifies the occurrence from that source. A delivery reference together with an item reference identifies the object whose value we are projecting. We include the source in that business key in the exercise, because two source systems can use the same local delivery number. A real landscape may have a governed enterprise identifier and an explicit mapping instead. The revision is an increasing integer assigned by the authoritative producer for that item. We cannot use it to order unrelated delivery items, and we must not assume that a broker assigned it for us.

There is a practical benefit to naming these three identities in the design. It becomes possible to explain an incident without saying that two messages are somehow the same. They can contain the same delivery reference but describe two distinct revisions. They can have the same event ID but originate from different systems. They can even report the same revision with conflicting values, which breaks our producer's contract and requires investigation. Each situation has a different response.

### Changing the contract without changing the number's meaning

Suppose version one was already running for several months. Its agreement was simple: quantity means individual items. In version two we introduce a unit field and allow either individual items or whole cases. We also supply the number of items in each case when the unit is cases. The consumer converts the quantity to individual items using the conversion supplied with that event. It must not look up today's pack size when interpreting a historical event. Packaging can change. If the pack size changes from twelve to ten, yesterday's two cases still meant twenty-four items under yesterday's agreement.

A tempting change would be to keep the original event type, add an optional unit field, and start sending the number two. This may be acceptable to a schema checker under some policies. An old consumer that ignores the new field will still read two as individual items. The structure is compatible with that reader, but the behaviour is not. This is one reason I would include representative old consumers in the design review instead of accepting a schema registry result as final approval.

One option is to preserve the old meaning completely. The producer can keep sending a normalized piece count and add extra packaging information for new readers. That may be the simplest solution for our tracking application. The old consumer still receives twenty-four, and the new consumer can show two cases where appropriate. The producer needs a reliable conversion, and it must retain the meaning of the original field. If the new use case really requires a different representation, a distinct versioned event type with a clear migration plan is another option. In our exercise we use version two of the event type and keep a reader for version one so that the new consumer can replay historical data.

Would I publish both versions at the same time? Only if the teams agree how to route them and avoid duplicate effects. One consumer might subscribe exclusively to the old contract and another exclusively to the new one. If the same downstream operation receives both versions, the messages need an agreed identity linking the same underlying occurrence, or a deliberate translation and routing boundary. We must not simply create two independent event IDs for one stock movement and hope that transport deduplication recognizes the relationship. Our exercise does not implement such a dual-publishing migration.

A migration usually starts with the readers. We list the actual consumers, including background jobs and replay tools. We find out which versions they currently accept and which old records remain within the retention period. We introduce a new reader that supports the required history and verify its business output. Only then do we move the appropriate subscription or producer. If an old consumer cannot interpret the new version, it should not receive it as a routine production message. We retire the old contract when its obligations have ended, not merely because the new producer deployed successfully.

### What to implement on the consumer side

The consumer can be a small worker process. It reads a message from its subscribed channel, checks that the message comes through an authorised integration route, identifies the contract and validates the payload. The unit conversion belongs in ordinary deterministic code. It does not require a large language model. The worker then checks whether the occurrence was already handled and compares the incoming revision with the latest saved revision for that item. If the incoming revision is higher, the new value can replace the old one. If the revision is lower, the worker must not overwrite newer state. A repeated current revision with a different normalized value cannot be settled by guessing which arrival came last. This small projection keeps only the latest revision; detecting conflicting older revisions would require a separate history or producer-side audit.

The local practice below implements the interpretation and ordering rules in memory. In a production service, the latest state and the processed occurrence record need a durable storage design. Where both belong to one database, the application can arrange an atomic transaction so a crash cannot save the new state but forget that the event was processed. The choice depends on the actual broker, database and side-effect boundary. A remote API call may need its own contract and reconciliation procedure. The exercise is not a claim that an in-memory dictionary handles concurrency or delivers exactly once.

Consider a delayed message. A quantity of twelve arrives with revision four, followed by twenty-four with revision three. If we simply save whichever message arrived most recently, the dashboard returns to twenty-four. We can reproduce that failure without SAP, a broker or a cloud account. In our snapshot design revision four remains the displayed state, because it is newer according to the producer's contract. Arrival time can still be useful for measuring delay, but it does not define the business sequence. If the producer cannot supply a reliable revision, I would reconsider this incremental projection and use an authorised current-state read with a separately defined reconciliation process instead.

Invalid inputs deserve their own handling. A missing pack size, unknown unit or unsupported payload version does not mean zero stock. The application must reject or isolate the message with a reason and leave the existing projection unchanged. Repeating the same invalid bytes will not fix the contract. Operations needs an owner who can correct the producer, a record of the failed event and a safe replay path. A failed consumer should be observable, but a reporting dashboard should also distinguish stale data from a genuinely empty delivery. Otherwise a technical error becomes a false business statement.

### Where tools fit

I would keep the event meaning in the same design record as the machine-readable contract. An AsyncAPI description can document what an application sends or receives, which channels it uses and what its messages look like. CloudEvents can provide a common envelope around the business data. A schema registry, such as Confluent Schema Registry in a suitable messaging landscape, can check structural changes against a configured compatibility policy. A backward check asks whether a new reader can read old data; a forward check asks whether an old reader can read new data. The applicable rules depend on the schema format, the policy and the versions included in the check. These tools complement each other, but none of them supplies the missing definition of a case of goods.

A useful contract test must include business examples with known expected values, not only valid message shapes. In our exercise an old message with twenty-four pieces and a new message with two cases of twelve must both normalize to twenty-four pieces. We also want two cases of ten to normalize to twenty, an unknown unit to fail, a repeated event not to create a second update, a delayed snapshot not to overwrite newer state, and a conflicting event identity to be detected. These examples make the design review much more concrete than a discussion about whether a JSON field is optional.

For an SAP integration, I would start by looking at the actual event catalog and the documentation for the relevant SAP edition and release. Determine whether the available notification carries the business facts you need or only identifiers for a later API read. If it only announces a change, do not invent a quantity field or revision and call it a standard SAP event. You may need a separate governed service that enriches the notification or provides a current snapshot under its own clearly identified contract. The application that owns the source fact remains responsible for its meaning. The integration team owns transport and mapping, and the tracking team owns the interpretation and the business result in its application.

An AI assistant can help compare two contract descriptions, propose missing test cases and explain an unfamiliar payload. Its output is an engineering suggestion. The conversion of units, version selection, access checks and revision ordering should remain explicit application rules with tests. A model that guesses that a box contains twelve items may produce an apparently reasonable result, but that guess cannot be the authority for a shipment. If the conversion is unavailable, the correct action is to obtain the missing business evidence or report the uncertainty.

When reviewing a contract I like to ask four questions: what happened, which occurrence is this, what exactly does each value mean, and what can the receiving application safely do with it? If another developer can answer all four using the contract and a small set of examples, the document is already valuable. If we can also demonstrate what happens when a message is repeated, delayed or misunderstood, we have a much stronger basis for implementation. The goal is not simply to move a message between two applications. It is to preserve the business meaning as the message travels and as both applications evolve.


## After listening: test a versioned quantity contract

The following is a local Python 3.10+ exercise for the illustrative delivery snapshot contract, not an SAP event implementation or a full CloudEvents validator. The source identifier is treated as a trusted value from an already authorised route; actual authentication, input size limits, schema validation, atomic persistence and broker configuration are outside the exercise. The version-one reader accepts quantities in individual units only; version two declares the unit and, for cases, the conversion. The approved test data retains the packaging conversion in the event.

```text
ERP item snapshot (source, delivery, item, revision)
    -> event envelope (source, id, type, specversion)
    -> subscribed worker
    -> version-specific interpretation (pieces)
    -> occurrence identity check + revision check
    -> latest item projection
        | duplicate / older  -> no replacement
        | invalid / conflict -> reason for investigation
```

Save the following as `event_contract.py` and run `python3 event_contract.py`.

```python
from copy import deepcopy
from dataclasses import dataclass
import json

V1 = "example.delivery.prepared.v1"
V2 = "example.delivery.prepared.v2"

def positive(value):
    return type(value) is int and value > 0

def text(value):
    return isinstance(value, str) and bool(value.strip())

def normalize(e):
    if not isinstance(e, dict) or e.get("specversion") != "1.0":
        raise ValueError("envelope")
    if not all(text(e.get(k)) for k in ("source", "id", "type")):
        raise ValueError("identity")
    if e["type"] not in (V1, V2):
        raise ValueError("version")
    d = e.get("data")
    if not isinstance(d, dict) or not all(text(d.get(k)) for k in ("delivery", "item")):
        raise ValueError("business identity")
    if not positive(d.get("revision")) or type(d.get("quantity")) is not int or d["quantity"] < 0:
        raise ValueError("quantity or revision")
    q = d["quantity"]
    if e["type"] == V1:
        if "unit" in d or "items_per_case" in d:
            raise ValueError("v1 cannot reinterpret quantity")
    elif d.get("unit") == "EA":
        if "items_per_case" in d:
            raise ValueError("unexpected case conversion")
    elif d.get("unit") == "CASE" and positive(d.get("items_per_case")):
        q *= d["items_per_case"]
    else:
        raise ValueError("unit or conversion")
    return (e["source"], d["delivery"], d["item"]), d["revision"], q

@dataclass(frozen=True)
class Snapshot:
    revision: int
    pieces: int

class Projection:
    def __init__(self):
        self.seen = {}
        self.latest = {}

    def receive(self, e):
        try:
            key, rev, pieces = normalize(e)
        except ValueError as exc:
            return "rejected: " + str(exc)
        identity = (e["source"], e["id"])
        fingerprint = json.dumps(e, sort_keys=True, separators=(",", ":"))
        if identity in self.seen:
            return "duplicate" if self.seen[identity] == fingerprint else "identity conflict"
        incoming = Snapshot(rev, pieces)
        current = self.latest.get(key)
        if current and rev == current.revision and incoming != current:
            return "revision conflict"
        self.seen[identity] = fingerprint
        if current and rev <= current.revision:
            return "older" if rev < current.revision else "same state"
        self.latest[key] = incoming
        return "updated"

def message(id, rev, quantity, *, source="/erp/a", item="10", version=V1, **extra):
    return {"specversion": "1.0", "source": source, "id": id, "type": version,
            "data": {"delivery": "D42", "item": item, "revision": rev,
                     "quantity": quantity, **extra}}

def run_checks():
    count = 0
    def check(actual, expected):
        nonlocal count
        assert actual == expected, (actual, expected)
        count += 1

    p = Projection()
    k = ("/erp/a", "D42", "10")
    a = message("e1", 1, 24)
    b = message("e2", 2, 2, version=V2, unit="CASE", items_per_case=12)
    check(p.receive(a), "updated")
    check(p.latest.get(k), Snapshot(1, 24))
    check(p.receive(b), "updated")
    check(p.latest.get(k), Snapshot(2, 24))
    check(p.receive(deepcopy(b)), "duplicate")
    check(p.receive(message("e2", 2, 2, version=V2, unit="CASE", items_per_case=10)),
          "identity conflict")
    check(p.receive(message("late", 1, 99)), "older")
    check(p.latest.get(k), Snapshot(2, 24))
    check(p.receive(message("same", 2, 24)), "same state")
    check(p.receive(message("conflict", 2, 23)), "revision conflict")
    check(p.receive(message("e3", 3, 2, version=V2, unit="CASE", items_per_case=10)), "updated")
    check(p.latest.get(k), Snapshot(3, 20))
    check(p.receive(message("e1", 1, 7, source="/erp/b")), "updated")
    check(p.latest[("/erp/b", "D42", "10")], Snapshot(1, 7))
    check(p.receive(message("e4", 1, 3, item="20")), "updated")
    check(p.latest[("/erp/a", "D42", "20")], Snapshot(1, 3))

    for bad, expected in [
        (message("bad", 4, 2, version=V2, unit="CASE"), "unit or conversion"),
        (message("bad", 4, 2, version=V2, unit="CASE", items_per_case=0), "unit or conversion"),
        (message("bad", 4, 2, version=V2, unit="BOX"), "unit or conversion"),
        (message("bad", 4, 2, version=V2), "unit or conversion"),
        (message("bad", 4, 2, version=V2, unit="EA", items_per_case=12), "unexpected case conversion"),
        (message("bad", 4, 2, unit="CASE"), "v1 cannot reinterpret quantity"),
        (message("bad", 4, 2, version="v3"), "version"),
        (message("bad", 4, -2), "quantity or revision"),
        (message("bad", 4, True), "quantity or revision"),
        (message("bad", 0, 2), "quantity or revision"),
        (message("bad", 4, 2, item=""), "business identity"),
        (message("", 4, 2), "identity"),
        ({**message("bad", 4, 2), "specversion": "2.0"}, "envelope"),
    ]:
        check(p.receive(bad), "rejected: " + expected)
        check(p.latest.get(k), Snapshot(3, 20))
    check(p.receive(message("bad", 4, 0, version=V2, unit="EA")), "updated")
    check(p.latest.get(k), Snapshot(4, 0))
    check(len(p.latest), 3)
    print(f"{count} checks passed")

if __name__ == "__main__":
    run_checks()
```

Expected: `45 checks passed`. The first two events both produce 24 pieces. A later version-two event with two cases of ten produces 20 pieces. An older revision leaves the current projection unchanged. A real zero-quantity update is accepted, while invalid messages leave the projection unchanged. Nine deliberately broken variants of the local exercise were also rejected by the checks. No live message delivery, schema registry, SAP system, authorisation, production persistence or concurrency was exercised.

Try extending the test with a version-one reader which receives a version-two event. It should reject the unsupported type before interpreting the quantity. Discuss whether to preserve the original piece count, use an explicit new version, or change the consumer to read current state through an API. Choose based on the required historical meaning and the active consumers, not the number of fields.

## Update log

- 25 December 2026: added a read-aloud walkthrough of business meaning, identity scope, payload versions, unit conversion, snapshot versus movement semantics and consumer migration. Checked the referenced standards and SAP catalog documentation; executed the local fixture checks and deliberately broken variants.

## Related guides

- [Event catalogs](/atlas/concepts/event-catalog/) — find contract owners, lifecycle information and discovery limits.

- [SAP Integration Suite](/atlas/sap/sap-integration-suite/) — understand the available integration capabilities.
- [Synchronous and asynchronous integration](/atlas/concepts/synchronous-vs-asynchronous-integration/) — distinguish a response from an eventual outcome.
- [Integration error handling diagnostics](/atlas/diagnostics/sap-integration-error-handling-diagnostics/) — collect evidence before a retry.

## Sources and review limitations

- [SAP Business Events on SAP Business Accelerator Hub](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/8308e6d301d54584a33cd04a9861bc52/8cbf952e55364254be2da77aa1342aa5.html)
- [CloudEvents specification 1.0.2](https://github.com/cloudevents/spec/blob/v1.0.2/cloudevents/spec.md)
- [AsyncAPI specification 3.0](https://github.com/asyncapi/spec/blob/v3.0.0/spec/asyncapi.md)
- [Confluent: Schema Evolution](https://docs.confluent.io/platform/current/schema-registry/fundamentals/schema-evolution.html)

An AI agent reviewed the guide against the linked sources on 10 December 2026. The delivery example is hypothetical; no SAP event channel, consumer or schema registry was tested. Verify release-specific contracts and delivery behavior in the actual landscape.

{% include atlas/author-block.html %}
{% include atlas/disclaimer.html %}
