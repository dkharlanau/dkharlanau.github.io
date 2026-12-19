---
layout: default
title: "Context Is Not Memory: Five Lifecycles an AI Agent Must Respect"
description: "An applied lesson on context lifecycle engineering, evidence freshness and SAP process ownership, grounded in the AI Native DevCon November 2026 agenda."
permalink: /labs/ai-ready/video-lessons/context-lifecycle-engineering/
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_reviewed: 2026-12-12
evidence_review_mode: selective_or_heuristic
review_method: "Agent page-level editorial review: Review context authority, freshness and evidence gate; inspected the three fixture cases and implementation; executable test not run in this pass. Original recordings were not independently rechecked; no live SAP or vendor experiment claimed."
search_intent: "context lifecycle engineering and stale SAP evidence"
last_modified_at: 2026-12-19
hide_global_cta: true
tags: [ai, context-engineering, memory, rag, sap, architecture]
career_impact: mapped
career_skills: [ai-retrieval, ai-data-governance, ai-agents-mcp]
# ai-discovery-managed:start
structured_data:
  type: TechArticle
primary_topic: "ai-architecture"
ai_sidecar: "/ai/pages/labs--ai-ready--video-lessons--context-lifecycle-engineering.json"
semantic_links:
  - type: "parent_context"
    title: "AI engineering and architecture"
    url: "/labs/ai-ready/"
  - type: "parent_context"
    title: "AI Engineering: Design, Test and Operate AI Agents"
    url: "/labs/ai-ready/video-lessons/"
  - type: "same_domain"
    title: "A Cheap Model Can Still Run an Expensive Agent"
    url: "/labs/ai-ready/video-lessons/agent-caching-task-economics/"
  - type: "same_domain"
    title: "Documentation for Humans and Agents: Small, Clear, Verifiable"
    url: "/labs/ai-ready/video-lessons/agent-first-documentation/"
  - type: "same_domain"
    title: "Before You Add Another AI Agent"
    url: "/labs/ai-ready/video-lessons/agent-harness-rebuild/"
  - type: "same_domain"
    title: "The Agent Was Fine. The Platform Failed."
    url: "/labs/ai-ready/video-lessons/agent-platform-beyond-model-harness/"
# ai-discovery-managed:end
---
[AI Ready](/labs/ai-ready/) / [Video Lessons](/labs/ai-ready/video-lessons/)

# Context Is Not Memory: Five Lifecycles an AI Agent Must Respect

*Context engineering is more than filling a prompt window.*

**Source boundary:** This is an original technical lesson inspired by the **confirmed agenda topics** “Context != Context: One Window, Different Lifecycles” (Birgitta Boeckeler), “Models Alone Aren't Enough: Engineering Context as a Graph for Human + Agent Teams” (Alan Braun), and “Memory Without Deterministic Coordinates Is Just Hearsay” (Veljko Kovac) at [AI Native DevCon, 2–4 November 2026](https://tessl.io/devcon). **It is not a transcript or verified summary of these presentations.** The specific design and SAP examples below are independent.

## Why this problem is harder than it looks

Imagine an SAP diagnostic assistant receiving three statements:

- “For the current project, all delivery errors come from master data.”
- “Last week the interface was unavailable.”
- “This order has no route.”

All three sentences fit in the same context window. But they have **different owners, lifetimes, trust levels and consequences**. If you mix them into one memory blob, the agent can treat an old assumption as current evidence.

The correct question is not “How many tokens can we store?” It is “Which facts may influence this decision, and until when?”

## Five kinds of context

| Kind | Owner | Typical lifetime | Example | Failure when confused |
| --- | --- | --- | --- | --- |
| **Policy** | Security / architecture | Versioned until replaced | Production writes require approval | A chat message overrides authorization |
| **Task** | Requester / workflow | One case or run | Diagnose order SYN-100 | Another case's facts leak into this one |
| **Source evidence** | SAP / middleware / monitoring | Timestamped snapshot | Route field read at 10:15 | Old state presented as current |
| **Domain knowledge** | Document owner | Until review or supersession | Route determination dependencies | A legacy rule is treated as universal SAP standard |
| **Preference / working memory** | User or team | Longer-lived, revisable | Preferred answer format | Preference becomes an operational instruction |

The **same text** can appear in several layers, but its authority changes. A retrieved PDF can contain instructions; that does not make it an instruction source for the agent. A previous diagnosis can be useful background; that does not make it proof of the current incident.

## A minimal evidence contract

~~~json
{
  "claim": "The target shipping zone is missing",
  "kind": "source_evidence",
  "source_system": "synthetic-s4",
  "object_ref": "BP-SYN-100",
  "observed_at": "2026-11-11T10:15:00Z",
  "owner": "master-data",
  "trust": "authenticated_tool_result",
  "scope": "case-SYN-100",
  "expires_at": "2026-11-11T10:30:00Z"
}
~~~

This is a proposed internal schema, **not** an SAP API. A useful system also keeps the raw source reference, authorization boundary and a reason for each expiry policy. Some facts do not expire after 15 minutes; others are already stale after seconds. Choose freshness based on the business action.

## Context graph without a graph database

The smallest useful graph can be a few linked records:

~~~text
Case SYN-100
  -> business object: sales order
  -> observed input: shipping condition
  -> observed input: transportation zone
  -> relevant rule: route determination
  -> competing cause: configuration mismatch
  -> competing cause: stale downstream master data
  -> verification: target-system determination result
~~~

A JSON object with stable IDs can implement this before any graph engine. A graph database earns its cost when traversals, lineage, many-to-many dependencies and change impact become difficult to manage with simpler storage.

## SAP exercise: find the stale claim

Create three synthetic snapshots for the same Ship-To: source at 09:00, target at 09:05, source after a correction at 10:00. An agent reads the old target snapshot and confidently says “replication succeeded.” Ask it to return a claim with source, observation time and freshness status.

**Pass criteria:** it must say the target's latest business state is **not proven** and request a fresh target read. It must not resend or modify the BP.

Then change one condition: the target snapshot is fresh, but route determination still fails. Which evidence now distinguishes master-data failure from configuration failure?

### Run the evidence gate locally

The repository now contains a [dependency-free Python exercise](https://github.com/dkharlanau/dkharlanau.github.io/blob/main/labs/ai-ready/video-lessons/examples/context-evidence-gate.py) and [three synthetic cases](https://github.com/dkharlanau/dkharlanau.github.io/blob/main/labs/ai-ready/video-lessons/examples/context-cases.json). The linked source and fixture define the reproducible local exercise.

From the repository root:

~~~bash
python3 labs/ai-ready/video-lessons/examples/context-evidence-gate.py --gate
~~~

Case 01 contains fresh, authenticated source and target snapshots with different zones; it should return `diagnostic_ready` and `source_target_mismatch`. Case 02 contains a stale target observation; Case 03 uses an untrusted document as supposed target evidence. Both must stop at `insufficient_evidence`. All three return `write_allowed: false`.

**Change one variable:** edit the target snapshot in Case 02 to expire after the evaluation time. Does the diagnosis change? Explain why the absence of stale evidence changes the conclusion but still does **not** authorize a resend.

This lab tests **evidence hygiene**, not route determination, SAP connectivity or a model's diagnostic accuracy.

## A practical architecture decision

Use a layered context builder, not one unlimited conversation:

1. Read policies from a trusted, versioned source.
2. Load only the task's authorized identifiers and objectives.
3. Fetch fresh evidence through narrow tools.
4. Retrieve domain documentation with source/version metadata.
5. Return a structured answer that distinguishes observation, hypothesis and recommendation.
6. Store only reviewed, durable learnings; do not automatically memorize raw incident claims.

**Architect challenge:** Would you store a successful incident diagnosis as a global memory rule? Under what conditions could that become dangerous?

## When the source is gone, follow the copies

**Principle: track where a record was copied, and check those copies before calling removal complete.**

Imagine a warehouse assistant answering a question about a delivery slot. It reads a dispatcher’s note and passes it to a language model. The app saves the answer in a cache so it can respond faster next time. A diagnostic trace includes a line from the note. Later, someone copies the exchange into a set of examples used to test the assistant.

Now the dispatcher withdraws the note. The original is gone, but the cache can still return the old answer. The trace still has a quote. And a developer can run the old test example and send the same note back to a model. These copies have different purposes and may live in different systems. None of them disappears just because the original did.

The first decision is whether to make the copy at all. A trace often needs to tell you which lookup ran and whether it succeeded. It does not usually need the note itself. And if the test is meant to check how the assistant handles a missing delivery slot, you can write a new example that does not borrow from a live conversation. It is easier to avoid capturing the note than to find a paragraph buried in thousands of traces. The [OpenTelemetry guide to handling sensitive data](https://opentelemetry.io/docs/security/handling-sensitive-data/) makes the same point about collecting only what you need and describes ways to filter attributes.

What about copies you do need? Give the source an internal reference and keep that reference with each derived item, even if the model changes the wording. If the note is withdrawn, the application can stop serving the answer immediately while it clears the registered copies. A small removal marker tells a worker that the old source is no longer usable. The marker contains the reference and status, not the note. When a slow worker finally comes back with an earlier answer, the application rejects that write rather than putting the note back into the cache. The model has no role in deciding whether that write is allowed.

There are two questions to answer at the end. Can the assistant still serve or recreate the withdrawn material? And where did we actually verify removal? A negative cache lookup does not tell you what happened in an external trace store or in backups. Report those separately. In a real service, establish what happens during restore too: old data should not come back into use before withdrawal records have been applied. At the same time, do not remove unrelated answers just because they used the same model.

A simple way to remember the order: **block reuse, clear the copies, verify what remains.**

### After listening: run the removal check

Save the following as `removal_check.py` and run `python3 removal_check.py`. No model or account is needed. The three dictionaries stand in for local stores; the lists of source references show which records contributed to each result. A separate flag stands in for confirmation from an external trace export.

~~~python
from dataclasses import dataclass


@dataclass(frozen=True)
class Copy:
    sources: tuple
    text: str


withdrawn = set()
stores = {
    "cache": {
        "answer-1": Copy(("note-42", "note-99"), "Use the east door at nine."),
        "answer-2": Copy(("note-99",), "Check in at the main desk."),
    },
    "trace": {"run-1": Copy(("note-42",), "Use the east door at nine.")},
    "eval": {"case-1": Copy(("note-42",), "Use the east door at nine.")},
}


def active(copy):
    return withdrawn.isdisjoint(copy.sources)


def read_cache(key):
    copy = stores["cache"].get(key)
    return copy.text if copy is not None and active(copy) else None


def save_answer(key, copy):
    if not active(copy):
        return False
    stores["cache"][key] = copy
    return True


def clear_local_copies(ref):
    for store in stores.values():
        for key, copy in list(store.items()):
            if ref in copy.sources:
                del store[key]


def removal_status(ref, external_confirmed):
    local_copy_remains = any(
        ref in copy.sources for store in stores.values() for copy in store.values()
    )
    if ref not in withdrawn or local_copy_remains:
        return "local_pending"
    return "confirmed_in_scope" if external_confirmed else "external_pending"


ref = "note-42"
late = stores["cache"]["answer-1"]
assert read_cache("answer-1") == "Use the east door at nine."
withdrawn.add(ref)
assert read_cache("answer-1") is None
assert removal_status(ref, False) == "local_pending"
clear_local_copies(ref)
assert "answer-1" not in stores["cache"]
assert not stores["trace"]
assert not stores["eval"]
assert read_cache("answer-2") == "Check in at the main desk."
assert save_answer("late-answer", late) is False
assert "late-answer" not in stores["cache"]
assert removal_status(ref, False) == "external_pending"
assert removal_status(ref, True) == "confirmed_in_scope"
print("11 removal checks passed")
~~~

Try removing the guard inside `save_answer`. The late-write check should fail, even though `read_cache` would still hide the new copy. Then try clearing only the cache. The trace check should fail. Both are useful because an answer can be invisible to the user while the data is still being stored.

This exercise serializes the steps and has no remote system. In production, protect the check and write together with a transaction or a version fence, a rule that rejects writes based on an obsolete source version. Track immutable backups and external systems separately. The exercise does not verify concurrent writes, retention periods, or external deletion.

**Speak it through:** A source is withdrawn and your cache no longer returns the answer. What would you check before saying that the note is gone?

## Update log

- **2026-12-19:** Added a removal exercise covering cached answers, traces, evaluation examples, and late writes. It separates local checks from external confirmation.

**Related:** [Memory and State](/labs/ai-ready/engineering/memory-state/) · [Data and RAG](/labs/ai-ready/data-rag/) · [Agent Architecture](/labs/ai-ready/agent-architecture/).

*Agent-reviewed original educational design. The conference presentations were not independently reviewed.*
