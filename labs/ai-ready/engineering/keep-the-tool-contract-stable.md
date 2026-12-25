---
layout: default
title: "Keep the Meaning When a Tool Changes"
description: "Test old and new tool contracts together. Keep units explicit and protect a business rule when clients upgrade at different times."
permalink: /labs/ai-ready/engineering/keep-the-tool-contract-stable/
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_reviewed: 2026-12-17
review_method: "Editorial read-aloud, primary compatibility references, and 24 offline assertions. No live provider or contract-testing service was used."
evidence_review_mode: selective_or_heuristic
primary_topic: ai-architecture
search_intent: "test backward compatible AI tool changes when clients and providers release separately"
career_impact: mapped
career_skills: [ai-agents-mcp, ai-evaluation]
last_modified_at: 2026-12-25
hide_global_cta: true
tags: [ai, engineering, integration, compatibility, contracts]
# ai-discovery-managed:start
structured_data:
  type: TechArticle
primary_topic: "ai-architecture"
ai_sidecar: "/ai/pages/labs--ai-ready--engineering--keep-the-tool-contract-stable.json"
entity_mentions:
  - "sap-integration"
semantic_links:
  - type: "same_domain"
    title: "One Deadline for the Whole Request"
    url: "/labs/ai-ready/engineering/one-deadline-for-the-whole-request/"
  - type: "parent_context"
    title: "AI engineering and architecture"
    url: "/labs/ai-ready/"
  - type: "same_domain"
    title: "AI Engineering for Consultants and Systems Analysts"
    url: "/labs/ai-ready/engineering-course/"
  - type: "same_domain"
    title: "AI Engineering 04–06 · Does the receiving desk need an agent?"
    url: "/labs/ai-ready/engineering-course/connected-systems/"
  - type: "same_domain"
    title: "AI Engineering 01–03 · What can the assistant prove?"
    url: "/labs/ai-ready/engineering-course/foundations/"
  - type: "same_domain"
    title: "AI Engineering 10–12 · Would you approve the pilot?"
    url: "/labs/ai-ready/engineering-course/production/"
# ai-discovery-managed:end
---
<nav class="breadcrumbs" aria-label="Breadcrumb"><ol><li><a href="/learn/">Learn</a></li><li><a href="/labs/ai-ready/video-lessons/">AI Engineering</a></li><li aria-current="page">Module 1 build lesson</li></ol></nav>

# Keep the Meaning When a Tool Changes

**When a tool changes, protect the meaning of the data as well as its format.** A response can be perfectly valid JSON, contain all the expected fields and still lead an AI application to make a different business decision. That is the kind of compatibility problem I would look for before independently releasing two applications that rely on each other.

Imagine a warehouse where a packing assistant helps a clerk check whether an order is ready. The assistant asks a reservation service for the age of the last confirmed stock reservation. The warehouse has agreed that a reservation must be no more than fifteen minutes old before the clerk relies on it. It also needs to verify the order, the reserved quantity and other conditions, but we will focus on the freshness check. If the evidence is stale, we should obtain a new authorised reading rather than treat the old one as current.

For the first version of the service, the age is expressed in minutes. A developer receives a record showing the number sixteen and correctly decides that the reservation is too old. Later, the provider team wants more precise information and changes the age to seconds. If they silently change what the number means, a consumer that still expects minutes could reject a perfectly current reservation. In the opposite direction, a new reader could interpret an old age of sixteen minutes as sixteen seconds and incorrectly allow the freshness check to pass. The value is an integer in every case. A person looking at the response schema might not notice anything wrong.

## Where the compatibility problem lives

Let's name the parts of the system. The clerk speaks to an application that includes a large language model, or LLM. The model can interpret a question and propose a call to a reservation tool. The application executes the call through a controlled client. The reservation service, which owns the data, returns a record. An adapter in the application checks the response and translates it into the internal form used by the freshness rule. The model can then explain the outcome to the clerk.

I would not put the conversion from minutes to seconds inside the model prompt. We know the conversion exactly, so ordinary code can do it more reliably. The model also should not infer the version from the size of the number or decide that missing age information means the reservation is fresh. It is not the authority on the warehouse's business rule. The application must understand the interface, validate identity and units, and only then ask the model to explain what has been established.

An interface contract is an agreement about what the consumer sends, what the provider returns and what the information represents. We can describe a field's data type, whether it is required, the valid values, and the expected behaviour when the operation succeeds or fails. For a network interface, we also need an agreed way to select a supported contract and identify the version actually returned. If the versions are incompatible, a predictable failure is better than a response that appears valid with the wrong meaning.

I distinguish changes that break a program's ability to read a response from changes that break the meaning of a response. Renaming an expected field can cause an obvious error. Changing the unit while retaining the same name and data type can create a more subtle issue. Google's API compatibility guidance distinguishes source, wire and semantic compatibility. The last is especially relevant here: what will an existing client reasonably assume the provider's answer means? The particular guidance is for API design under stated conditions, but this question is useful in many enterprise integrations.

## Build one decision on a common internal representation

I would start by making both versions explicit. In the first example, a version-one record contains the reservation age in whole minutes. Version two supplies the age in seconds. A mixed-version reader can accept either approved form, validate the fields for that version, and convert an exact age to seconds. The fifteen-minute limit becomes nine hundred seconds. We then have one business rule rather than a different rule for each provider representation.

Take the following three records. The old provider returns sixteen whole minutes. Under an exact-minute contract, multiply by sixty and get nine hundred and sixty seconds, which is too old. The new provider returns nine hundred seconds, exactly at the limit, which qualifies as fresh evidence. Another new record returns nine hundred and one seconds, which is stale. These values make useful acceptance tests because they lie close to the decision boundary.

Now suppose we need to serve the last record to an old client. The new service observes nine hundred and one seconds, but the old contract can represent only exact whole minutes. If a converter discards the remainder and returns fifteen, that older client will treat the reservation as current. We have not preserved the decision. If we round up to sixteen, the check rejects it, but we have changed the actual age that other consumers may use for a different purpose. Neither conversion is automatically compatible with the original exact-value contract. An approximation needs an explicit agreement, and consumers need to know its meaning.

The original exercise takes a simple and strict approach: it refuses to express a non-whole-minute age in the exact legacy representation. That makes the limitation visible and protects the warehouse rule. However, if the legacy service has always reported truncated minutes, the situation is different. We must first discover what its old number actually represented.

## When the measurement has already lost precision

Imagine an old service that calculates age by taking the number of seconds since the last confirmation, dividing by sixty and dropping everything after the decimal point. The value fifteen could represent any whole-second age from nine hundred to nine hundred and fifty-nine. The original nine hundred and one seconds and the exactly nine hundred seconds produce the same legacy value. We cannot recover the missing precision merely by multiplying by sixty. The measurement has already lost information.

Here is a way to reason about it. Instead of assigning one exact age to the old estimate, identify the range of ages that could have produced it. With a limit of nine hundred seconds, fourteen truncated minutes represents eight hundred and forty through eight hundred and ninety-nine seconds, so the recorded age is definitely within the limit. Sixteen truncated minutes represents nine hundred and sixty through one thousand and nineteen seconds, so it is definitely outside the limit. Fifteen truncated minutes crosses the boundary: the reservation might be fresh, or it might be stale.

What should an application say in that third case? I would return an unresolved freshness result and ask for a more precise authorised reading. Avoid claiming that the reservation is stale when the available evidence does not establish that, and do not let the packing step rely on it. This is an example of preserving uncertainty rather than inventing precision. The old reader may have been assuming that the number fifteen was exact. If so, the provider cannot silently fix that reader just by changing the field's meaning. We need a compatible, separately agreed release, or we keep the unsafe combination out of service.

This reasoning applies to other values that have been rounded, such as currency amounts and quantities. We must know how the producer calculated the number, what the consumer uses it for, and what rounding rules are allowed. The correct compatibility policy for a display field might not be suitable for a decision about credit, billing or inventory movements. A change which loses information can be accepted for one consumer and unacceptable for another.

For the time exercise, we also need to remember that a reservation's age is measured at a particular observation point. A valid record can become stale while the application waits for another service or a model response. In a real system, record the relevant observation and expiry semantics, establish the clock assumptions and recheck freshness at the point where the decision relies on it. The small fixture in this lesson compares the provided age, not live transport time or actual warehouse state.

## Make a release plan the two teams can follow

On Monday, the provider team is ready to deploy version two. The consumer team will not deploy its updated application until Thursday. What happens on Tuesday? If the new provider no longer returns a view the old reader understands, we have a release dependency. One way to resolve it is to keep a compatible version-one endpoint or adapter available while the new representation is introduced. The old application stays on the old contract. The new application supports the intended versions and eventually switches to version two. That arrangement requires additional maintenance and a clear removal date.

The alternative is to release the consumer first, provided that the new consumer supports the old provider correctly. It can continue to operate with the old representation until version two becomes available. This is often convenient when the consumer and provider are both under our control. In either order, the important question is not whether a release calendar looks reasonable. It is whether each combination that may actually run, including an agreed rollback combination, preserves its contract.

The case is more complicated if other applications use the same provider. A dashboard might need only a coarse age for display, while the packing assistant makes a decision at the freshness boundary. We need an inventory of those consumers and the versions they actually use. A rollback is also a real deployment combination. Rolling back the consumer might fail if its legacy endpoint has already been removed. Rolling back the provider might fail if the new consumer accepts only seconds. We should know which combinations are supported before we remove the old route.

I would use a schema or an interface description such as OpenAPI to document the HTTP operation, the response versions and the expected fields. For independently deployed services, consumer-driven contract testing can help. With a tool such as Pact, a consumer records the interactions it expects, the provider runs those interactions in its own test environment, and the team retains the verification result against the relevant versions. A deployment check can use that evidence to decide whether the candidate has been verified with the versions it needs to communicate with. It is not sufficient to say that the provider passed a test last week if we cannot identify the version that was actually tested.

Contract testing does not replace tests of the business rule. I would add explicit cases just below, at and just above the limit. Include the old and new representations, a missing version, an unknown version, a conflicting field, an invalid value and a different order. The original exercise checks the supported exact-minute combinations. The additional exercise compares prepared observations from a producer with confirmed truncation semantics. It refuses to transform an ambiguous observation into a freshness pass. That distinction is the lesson, not a recommendation to change an undocumented production contract.

## Know when to retire the adapter

During rollout, measure how many calls still use the old route, which applications made them, how often the system receives unknown versions, and how many useful freshness decisions become unresolved because precision is insufficient. If the traffic history says that no legacy requests were observed, check whether rarely used consumers and approved recovery procedures are accounted for before removing the route. Do not rely on a quiet week alone. A service can look healthy because an important client has not run yet.

The same approach is useful when an AI agent calls an integration tool through an SDK or a Model Context Protocol server. The tool description tells the agent how to request something. It does not excuse the application from checking the returned data, or give the language model authority to reinterpret an unfamiliar unit. Track the contracts that matter, keep old and new behaviour explicit, and verify a business example across the versions that can actually meet in production.

My mental model is to name the unit, check the version and test the decision. When a representation loses precision, ask what values it could really mean. If those values cross the business boundary, the answer is uncertain, even if the response looks valid. That is a useful outcome for an architect. It tells the team where it needs a more precise interface, an agreed compatibility rule or a different release sequence, instead of trusting a conversion that happens to produce a number.

---

## After listening: test both sides of a tool upgrade

**Problem.** A rollout may preserve the response format and still change a warehouse decision. Compare what old and new callers conclude from the same reservation, not just whether both parse the response. An unknown version must never turn a missing freshness check into permission to proceed.

**Operating context.** Two teams deploy on different schedules. The reservation provider needs finer time precision, but the packing application must keep one business rule during the transition. The exercise checks freshness of recorded inputs only: it does not confirm stock quantity, authorize packing or call a live service.

1. Download [the Python contract exercise](/assets/examples/ai-tool-contracts/reservation_contract.py) and run it with `python3 reservation_contract.py`. It checks ten saved records, twelve app/provider combinations and two assertions for a value that the old form cannot express exactly, using the standard library.
~~~text
Old app   -> version 1 view -> minutes -> convert -> freshness rule
Mixed app -> version 1 or 2 view       -> convert -> same rule
~~~

2. **Worked example.** Compare the old form `version: 1, age_minutes: 16` and the new form `version: 2, age_seconds: 900`. Both have integer age fields. Only the second is current under the fifteen-minute rule, which accepts exactly nine hundred seconds. The fixture treats whole minutes as an exact value; for real inputs, establish whether the older producer rounds or truncates before promising equivalence.
3. A version-one reader rejects a version-two record on purpose. Run the matrix twice: once as if the upgraded provider still serves the version-one view to the old reader, and once as if it mistakenly sends version two. The second path must stop, even when the number would indicate current evidence. A reader that supports both normalizes either supported version before the check. Add a case for fifteen minutes on the mixed-version reader. Then try removing the version. The first case should pass the freshness check; the second should stay unverified.

**Choose the tool.** Start with unit tests like these when you control both sides and the formats are small. Use an interface description such as [OpenAPI](https://spec.openapis.org/oas/latest.html) for an HTTP boundary. When teams release independently, use a consumer contract check, such as [Pact](https://docs.pact.io/getting_started/what_is_pact), to verify the response the consumer depends on against the provider version you're about to deploy. Still write explicit business assertions near the age limit: a wire-format contract alone cannot prove that both sides agree on units. [Google's backward-compatibility guidance](https://google.aip.dev/180) distinguishes compatibility at the wire from the meaning clients rely on.

**Release constraint.** Keep the previous representation available or roll out a compatible adapter before switching callers. Remove the old contract only after checking who still uses it and agreeing what happens if the rollout needs to be reversed. This example refuses to translate 901 seconds to a whole-minute value rather than silently choosing a rounding rule. It does not test Pact, deployed routing, or a real rollback.

**Related:** [Module 1: Agent architecture](/labs/ai-ready/video-lessons/#1-agent-architecture-and-safe-execution) · [When the Record Is Not Enough](/labs/ai-ready/engineering/when-the-record-is-not-enough/) · [Tool Selection Playbook](/labs/ai-ready/video-lessons/tool-selection-playbook/).


## After listening: preserve uncertainty in a less precise field

The original exercise models exact whole minutes. This separate fixture models a producer with confirmed truncation semantics, on an integer-second observation grid. It does not infer the provider's measurement or rounding policy from the payload. The application must choose the approved policy for that provider and contract outside the model. Here the same version-one payload can have different meanings under separately specified provider policies; they are not interchangeable contracts.

**Practice.** Save as `precision.py` and run with Python 3.10+ using `python3 precision.py`. For each prepared observation, determine the inclusive range of possible whole-second ages. If it is entirely inside the limit, the freshness check passes. If entirely outside, it is stale. If it crosses the limit, obtain a more precise authorised read or keep the result unverified.

~~~python
"""Prepared integer-second age observations; no actual clock or service."""
LIMIT = 900

def classify(record, policy, order="A101"):
    # policy is selected from a verified provider contract, not from the model
    if not isinstance(record, dict) or record.get("order_id") != order:
        return "unverified record"
    version = record.get("version")
    if type(version) is not int:
        return "unknown contract"
    if version == 1 and policy in {"exact-minute", "truncated-minute"}:
        field = "age_minutes"
    elif version == 2 and policy == "exact-second":
        field = "age_seconds"
    else:
        return "unknown contract"
    if set(record) != {"order_id", "version", field}:
        return "unverified record"
    amount = record[field]
    if type(amount) is not int or amount < 0:
        return "unverified record"
    low = amount * 60 if version == 1 else amount
    high = low + 59 if policy == "truncated-minute" else low
    if high <= LIMIT:
        return "fresh evidence"
    if low > LIMIT:
        return "stale evidence"
    return "precision insufficient"

def old(n):
    return {"order_id": "A101", "version": 1, "age_minutes": n}

def new(n):
    return {"order_id": "A101", "version": 2, "age_seconds": n}

def checks():
    cases = [
        (old(14), "truncated-minute", "fresh evidence"),
        (old(15), "truncated-minute", "precision insufficient"),
        (old(16), "truncated-minute", "stale evidence"),
        (old(15), "exact-minute", "fresh evidence"),
        (old(16), "exact-minute", "stale evidence"),
        (new(899), "exact-second", "fresh evidence"),
        (new(900), "exact-second", "fresh evidence"),
        (new(901), "exact-second", "stale evidence"),
        (new(959), "exact-second", "stale evidence"),
        (old(0), "truncated-minute", "fresh evidence"),
        (old(-1), "truncated-minute", "unverified record"),
        (new(-1), "exact-second", "unverified record"),
        (old(True), "exact-minute", "unverified record"),
        (new(900.0), "exact-second", "unverified record"),
        (new("900"), "exact-second", "unverified record"),
        ({**old(1), "version": True}, "exact-minute", "unknown contract"),
        ({**old(1), "version": 3}, "exact-minute", "unknown contract"),
        (old(1), None, "unknown contract"),
        (new(5), "truncated-minute", "unknown contract"),
        (old(1), "exact-second", "unknown contract"),
        ({"order_id": "A101", "age_minutes": 1}, "exact-minute", "unknown contract"),
        ({**new(5), "order_id": "B202"}, "exact-second", "unverified record"),
        ({**old(1), "age_seconds": 60}, "exact-minute", "unverified record"),
        ({"order_id": "A101", "version": 2}, "exact-second", "unverified record"),
        (None, "exact-second", "unverified record"),
    ]
    for raw, policy, expected in cases:
        observed = classify(raw, policy)
        assert observed == expected, (raw, policy, observed, expected)

    # Exhaust a bounded second-resolution range. A definitive conclusion
    # from a truncated observation must agree with the exact observation.
    # Independently calculate the exact threshold decision.
    for seconds in range(0, 1801):
        actual = "fresh evidence" if seconds <= 900 else "stale evidence"
        observed = classify(old(seconds // 60), "truncated-minute")
        assert observed == "precision insufficient" or observed == actual, seconds
    print(f"{len(cases)} named checks, 1801 bounded comparisons passed")

if __name__ == "__main__":
    checks()
~~~

Expected result: 25 named checks and 1,801 bounded comparisons pass. The latter verify that no definitive classification of truncated minutes disagrees with the exact threshold result in the range zero through 1,800 seconds. Nine deliberately faulty variants were rejected. Fifteen truncated minutes stays unresolved; fifteen exact minutes qualifies. Neither result confirms that the stock is reserved or that the order can be packed.

~~~text
Tool response + approved producer contract
               |
               v
Validate identity, version, fields and units
               |
               v
Exact age or range of possible whole-second ages
               |
               v
Fresh / stale / insufficient precision
               |
               v
Application decides whether another read is needed;
LLM explains only the verified outcome
~~~

This is a local classification example, not a deployed client, clock simulator, live tool contract, Pact verification, or warehouse authorization. See [Google AIP-180](https://google.aip.dev/180), the [OpenAPI specification](https://spec.openapis.org/oas/latest.html), and [Pact's deployment check documentation](https://docs.pact.io/pact_broker/can_i_deploy) for the distinct contract and deployment concerns.

## Update log

- 2026-12-25: Expanded the spoken architectural explanation and added an interval-based freshness exercise for a deliberately less precise producer. Re-ran the original 24 offline assertions and tested 25 named cases, 1,801 bounded comparisons and nine deliberately faulty variants. Existing review record and first exercise retained. No model, provider, contract-testing service or production system ran.
