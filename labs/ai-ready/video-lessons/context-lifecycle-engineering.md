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
last_modified_at: 2026-11-11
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
    title: "AI Engineering: From First Agent to Production"
    url: "/labs/ai-ready/video-lessons/"
  - type: "same_domain"
    title: "A Cheap Model Can Still Run an Expensive Agent"
    url: "/labs/ai-ready/video-lessons/agent-caching-task-economics/"
  - type: "same_domain"
    title: "Documentation for Humans and Agents: Small, Clear, Verifiable"
    url: "/labs/ai-ready/video-lessons/agent-first-documentation/"
  - type: "same_domain"
    title: "Why One Bounded Agent Can Beat Ten Specialists"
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

**Related:** [Memory and State](/labs/ai-ready/engineering/memory-state/) · [Data and RAG](/labs/ai-ready/data-rag/) · [Agent Architecture](/labs/ai-ready/agent-architecture/).

*Agent-reviewed original educational design. The conference presentations were not independently reviewed.*
