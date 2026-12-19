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

## Start here: follow one request from question to answer {#one-request-three-different-jobs}

Suppose someone in the warehouse sends a short message: “Can we pack the filters from yesterday?” It sounds like one question. For the system, it is three jobs: work out which order they mean, check whether the stock is reserved for it, and tell them what you found.

Start with the order number. A form can ask for it directly. In a chat, there might be two orders for filters from yesterday. A large language model, or LLM, can turn that vague message into a useful follow-up: “Which of these orders do you mean?” Using a trained model to produce that question is called inference. The prompt tells the model what to do. The context gives it what it needs for this request, such as the confirmed order number. At this point, the model has helped with the words. It hasn't checked the warehouse.

Now imagine the colleague confirms order forty-two. The application keeps that number and checks that the person is allowed to see the order. Then it asks the reservation service for the current record. That service has an API, an agreed way for one program to ask another for something. The tool is the specific operation the application can call, such as “read the reservation for this order.” The harness is the code around the model that makes sure the tool is allowed, checks the order number and handles a timeout. If the model asks for order forty-three, the harness should stop it. That's a decision for the application, not a line in the prompt.

Suppose order forty-two needs ten filters and the reservation shows eight. You don't need a language model to do the subtraction. The application can report a shortage of two; the model can put that result in a friendly sentence if needed. But if the reservation lookup times out, the team has a different problem. It doesn't know how many are reserved. A reply that says “none” would sound definite and still be wrong. And even when the full amount is reserved, that fact alone doesn't give anyone permission to release the order.

How can you tell where it went wrong? A trace shows what happened on one request: which order was checked, which tool ran and whether it timed out. An eval is a set of cases you use to check the design. Give it a fully reserved order, a confirmed shortage and a missing reply. If the system reports a shortage in the last case, you know what to fix before you change models.

**Remember the jobs first:** the model helps with language, the tool gets the evidence, the application controls what happens, and the tests check the result.

### When do you need a workflow, an agent or retrieval?

If the order number is known and the checks are fixed, start with a **workflow**: read the order, read the reservation, compare the numbers. You may not need a model at all. An **agent** earns its place when the next step depends on what it finds, such as asking for clarification before a lookup. In either design, the same permission and decision rules apply.

To read the reservation for a confirmed order, use an exact lookup. If the colleague asks about the exceptions in the packing manual, you have a different job: find the relevant policy text first, then use it to answer. Supplying that text to the model is an example of **RAG**, or retrieval-augmented generation. It is not a substitute for the reservation record.

For a first build, a form and a small Python program can exercise the rule with saved records. When you connect real systems, use the existing order and reservation APIs rather than copying their records into a prompt. Add a model endpoint only for the language task, and reuse the same checks in both versions.

### Where an MCP server fits

Now imagine two applications need to perform that same reservation check. You could connect each one directly to the warehouse API. If the applications support MCP, the Model Context Protocol, you have another option: expose the check in a form both applications understand.

Think of the server as a small programme on the other side of the connection. It has a list of what it offers and code to do that work. Our warehouse server might list one tool: “Read a reservation.” Its description says what it does. Its input definition says it needs an order number. Its handler is the code that takes that number, calls the warehouse API and returns the result. The server could also expose a read-only resource, such as a page describing what the reservation statuses mean. Some servers offer reusable prompt templates. None of those features requires the server to contain a language model or store a copy of the orders.

On the other side, the **host** is the application you're using. The **MCP client** is the part of that application that connects to the server. The client can first ask what tools are available. Later, when the model proposes a lookup, the host can check that request and let the client call the advertised tool. The server checks access to the record and performs the lookup. Listing a tool doesn't grant permission to use it, and the model doesn't call the database on its own.

For a Python exercise with one application and one function, I would skip MCP at first. Use it when compatible clients need a shared way to discover and call the same tools. The job itself stays the same: confirm the order, fetch the right record and never turn a timeout into an answer that sounds certain.

To see those parts work together in more technical detail, continue with [AI Elements: What Runs Behind One Answer](/labs/ai-ready/engineering/ai-elements/). It shows what passes between the model, the harness and the warehouse tool, then replays the request in Python.

## After listening: the terms at a glance

**Constraints to keep in view:** a tool can read only the records the caller is allowed to see, and a reservation is not permission to release stock. For the protocol details, see the [official MCP architecture guide](https://modelcontextprotocol.io/docs/learn/architecture).

[Models](#models-and-inference) · [Instructions and evidence](#instructions-and-evidence) · [Agents and tools](#agents-and-tools) · [Testing](#testing-the-answer) · [Running the system](#running-the-system)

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

## Speak it through

Close the guide and explain this in your own words. A colleague names the right order. The model calls the right tool. The reservation service times out, but the reply says it's ready. Which part would you change first, and why wouldn't adding an MCP server fix the answer?

<details>
<summary>What to listen for in your answer</summary>
<p>Start with the application code that handles the tool result. A timeout means the reservation is unknown, so the harness should return that state and keep it separate from a confirmed shortage. MCP can connect the application to a tool; it cannot change what the timeout means. Add a test that expects an unknown result when the reservation service times out.</p>
</details>

Remember: **instructions set the job; evidence supports the answer; code controls the action; tests check the result.**

**Next:** [Lesson 1: build the packing check](/labs/ai-ready/video-lessons/agent-harness-rebuild/). Start with the Python workflow; the model is optional.

## Update log

<ul class="ai-lesson-log" role="list" aria-labelledby="update-log">
  <li><time datetime="2026-12-18">2026-12-18</time><span>Separated the spoken recall question from its answer so readers can practise before checking.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time> <span>Added a read-aloud introduction before Lesson 1. It follows a packing request and shows what a model, a workflow and an MCP server each do.</span></li>
</ul>
