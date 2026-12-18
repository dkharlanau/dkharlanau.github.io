---
layout: default
title: "AI Engineering Terms: A Field Guide"
description: "Understand LLMs, inference, harnesses, RAG, agents and evals through one warehouse example, with practical links to the AI Engineering course."
permalink: /labs/ai-ready/engineering/field-guide/
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_reviewed: 2026-12-18
last_modified_at: 2026-12-18
review_method: "Editorial review for terminology and course links. The examples illustrate design decisions, not production measurements."
evidence_review_mode: selective_or_heuristic
primary_topic: ai-architecture
search_intent: "AI engineering terminology explained with examples for architects and analysts"
career_impact: mapped
career_skills: [ai-agents-mcp, ai-retrieval, ai-evaluation]
hide_global_cta: true
tags: [ai, architecture, agents, retrieval, evaluation]
# ai-discovery-managed:start
structured_data:
  type: TechArticle
primary_topic: "ai-architecture"
ai_sidecar: "/ai/pages/labs--ai-ready--engineering--field-guide.json"
semantic_links:
  - type: "parent_context"
    title: "AI engineering and architecture"
    url: "/labs/ai-ready/"
  - type: "same_domain"
    title: "AI Engineering: Design, Test and Operate AI Agents"
    url: "/labs/ai-ready/video-lessons/"
  - type: "same_domain"
    title: "Before You Add Another AI Agent"
    url: "/labs/ai-ready/video-lessons/agent-harness-rebuild/"
  - type: "same_domain"
    title: "A Citation Is Not the Whole Answer"
    url: "/labs/ai-ready/engineering/a-citation-is-not-the-whole-answer/"
  - type: "same_domain"
    title: "A Cheap Model Can Still Run an Expensive Agent"
    url: "/labs/ai-ready/video-lessons/agent-caching-task-economics/"
  - type: "same_domain"
    title: "Documentation for Humans and Agents: Small, Clear, Verifiable"
    url: "/labs/ai-ready/video-lessons/agent-first-documentation/"
# ai-discovery-managed:end
---
# AI Engineering Terms: A Field Guide

[Back to the AI Engineering course](/labs/ai-ready/video-lessons/)

**Learn the job before you learn the name.** A warehouse colleague asks, “Can we pack the filters from yesterday?” Someone has to identify the order, check its reservation and explain the result. Those are different jobs. This guide uses that one question to show where a model helps, where code is enough and where neither can answer without evidence.

[Models](#models-and-inference) · [Instructions and evidence](#instructions-and-evidence) · [Agents and tools](#agents-and-tools) · [Testing](#testing-the-answer) · [Running the system](#running-the-system)

## One request, three different jobs

The problem is easy to miss: a clear reply can sound as if the order has already been checked. In this example, a colleague asks about order 42. The order needs ten filters, but the current reservation shows eight. Code can compare the two numbers and report a shortage of two. A language model can explain that result in a short reply. If the lookup times out instead, there is no shortage figure to report.

Two constraints matter throughout this guide: the application may read only records the caller is allowed to see, and a verified reservation does not authorize anyone to release the order. Those checks belong in the application, even when a model writes the reply.

## Models and inference

**LLM and inference.** A large language model can read the colleague's message and suggest a follow-up question. *Inference* is using the trained model to produce that result. *Training* is the earlier work that changes what the model has learned. Calling a model again with a better prompt is another inference call, not another training run.

**Token and context window.** A token is a unit a model processes. It might be a whole word, part of a word or a mark such as a comma. The context window limits how much material the model can work with at once. Filling it with the entire shipping manual leaves less room for the records that matter. And having a record in the window does not mean the model will use it correctly.

**Model choice.** Use ordinary code to compare the reserved and requested quantities. A small classifier can help if you only need to pick among a few known categories. Consider a language model when a person asks a question in an unexpected way or when you need an explanation. Compare the options on the same tasks and count wrong answers, waiting time and review effort. Start with [Lesson 7: Not Every Agent Decision Needs a Language Model](/labs/ai-ready/video-lessons/decision-models-before-llms/).

## Instructions and evidence

**Prompt engineering and context engineering.** A prompt tells the model what job it has: confirm the order before checking it and report an unknown if a record is unavailable. Context engineering decides what goes into the request: the confirmed order, the current reservation and the relevant rule. An excellent instruction cannot make a missing record appear. A correct record does not tell the model what to do with it. Try both in [Prompt and Context Engineering](/labs/ai-ready/engineering/prompt-context/).

**Retrieval, embeddings and RAG.** Retrieval is finding material for the answer. Use an exact lookup for the confirmed order number. For different ways of asking the same process question, compare keyword search with embeddings, which represent text as numbers so a search tool can compare similarity. RAG, or retrieval-augmented generation, puts retrieved material in front of the model before it answers. A relevant document can still be old, restricted or about the wrong order. See [Lesson 9: Fix Retrieval Before Buying a Smarter Model](/labs/ai-ready/video-lessons/retrieval-before-model-upgrade/).

**Graph and ontology.** A graph records links such as “order contains parcel” and “parcel was reissued as another parcel.” An ontology defines what those types and links mean so teams use them consistently. Start with a join when the path is fixed. Consider following typed links when it changes. Neither design turns a loading scan into a delivery confirmation. Try [Lesson 10: Three Graphs Behind a Dependable Agent](/labs/ai-ready/video-lessons/graph-engineering-execution-context/).

## Agents and tools

**Workflow, agent and harness.** A workflow can follow a defined sequence once it has the order number. An agent can choose a next step, such as asking for the order number or requesting a lookup. The harness is the application code around the model. It controls which tools are available, applies limits and checks a tool request before it runs. Think **the model proposes, the application checks**. Follow the [packing check in Lesson 1](/labs/ai-ready/video-lessons/agent-harness-rebuild/).

**Tool call and MCP.** A tool call asks a program to do a named job with specific inputs. The host still decides whether and how to run it. The [Model Context Protocol](https://modelcontextprotocol.io/specification/) is a shared way for compatible clients and servers to expose tools and other resources. It is not needed to call an ordinary function inside your own app, and it does not replace access rules. See [Lesson 20: Stop Exposing Every API Method as an Agent Tool](/labs/ai-ready/video-lessons/work-oriented-mcp-and-code-mode/).

**Structured output and authorization.** [JSON Schema](https://json-schema.org/understanding-json-schema/reference/object) can describe the required fields and types in a result. It cannot decide whether the proposed order is the one the user confirmed or whether the requester may release it. The app must check those separately. Try [A Valid AI Response Can Still Be Wrong](/labs/ai-ready/engineering/structured-output/).

## Testing the answer

**An eval, a baseline and a regression.** An eval asks whether a system meets a stated test. A baseline is the current method or the simplest credible alternative you measure against. A regression is a behavior that gets worse after a change. A better average score is not a reason to accept a model that now clears the wrong order. Try [When a Better Score Hides a Worse Decision](/labs/ai-ready/engineering/when-a-better-score-hides-a-worse-decision/).

**Grounding and abstention.** A grounded answer can point to evidence that actually supports its claim. If the reservation service times out, the right result may be “I couldn't verify it.” That is abstention, not a claim that nothing is reserved. Test a confirmed shortage and a missing reservation side by side. See [When the Record Is Not Enough](/labs/ai-ready/engineering/when-the-record-is-not-enough/).

## Running the system

**Latency, deadline and admission.** Latency is how long something took. A deadline tells you when the result stops being useful. Admission control decides whether work should start, wait or be declined before it overwhelms the system. Count on-time business results, including jobs you turned away in the total. Practise with [the queue in Lesson 6](/labs/ai-ready/video-lessons/llm-admission-control/).

**Trace and idempotency.** A [trace](https://opentelemetry.io/docs/concepts/signals/traces/) follows the steps of a request across services. It can show that a delivery update was sent, not necessarily that the destination applied it. An idempotent operation can be repeated with the same intended effect as one attempt. A key helps only if the receiving system enforces that rule for the operation. Start with [Lesson 2: Before You Ask an AI Agent to Try Again](/labs/ai-ready/video-lessons/safe-multi-agent-handoffs/).

## Try to explain it without the guide

A user names the right order. The model calls the right tool. The reservation service times out, and the reply still says “ready.” What would you change first? Start with the harness and the outcome it gives the model. Then add a test that checks the exact timeout case and expects an unknown result. Do not buy a bigger model to fix a rule the application can enforce.

Remember: **instructions set the job; evidence supports the answer; code controls the action; tests check the result.**
