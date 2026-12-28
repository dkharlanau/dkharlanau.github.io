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
last_modified_at: 2026-12-27
review_method: "Editorial and primary source review of model, context, tool, MCP and evidence responsibilities; local design-card exercise executed in Python. No live model, MCP, warehouse or SAP test."
evidence_review_mode: selective_or_heuristic
primary_topic: ai-architecture
study_course: videos
search_intent: "AI engineering terminology explained with examples for architects and analysts"
career_impact: mapped
career_skills: [ai-agents-mcp, ai-retrieval, ai-evaluation]
hide_global_cta: true
tags: [ai, architecture, agents, retrieval, evaluation]
source_links:
  - title: "Hugging Face Transformers: Text generation"
    url: https://huggingface.co/docs/transformers/llm_tutorial
  - title: "Model Context Protocol: Architecture overview, 2026-07-28"
    url: https://modelcontextprotocol.io/docs/2026-07-28/learn/architecture
  - title: "JSON Schema: Object"
    url: https://json-schema.org/understanding-json-schema/reference/object
  - title: "OpenTelemetry: Traces"
    url: https://opentelemetry.io/docs/concepts/signals/traces/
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

<nav aria-label="Course navigation"><a href="/labs/ai-ready/video-lessons/">Back to the AI Engineering course</a></nav>

**Learn the job before you learn the name.** When an AI system gives an answer, ask which part understood the question, which part obtained the evidence, and which part made the decision. They do not have to be the same component. Once these responsibilities are clear, words such as inference, agent, harness and MCP begin to describe real parts of a system rather than a list of new technologies.

## Start here: follow one request from question to answer {#one-request-three-different-jobs}

A colleague in the warehouse asks, “Can we pack the filters from yesterday?” What would you need to know before answering? Yesterday there may have been two orders for filters. The stock on the shelf may already be reserved for another order. It is also possible that somebody has put a hold on packing. The conversation alone cannot resolve any of these questions.

Start with the order number. A form can require that number directly, which is a perfectly reasonable design. If we want to accept a conversation instead, a language model can help us interpret an incomplete request and ask the next question. “Which order do you mean?” is much more useful than an invented reference.

The colleague confirms order forty-two. Now the system has a new piece of evidence: which business object the colleague wants to discuss. The application should save that selection with the current request. It should check that the person may see the order, then obtain the current reservation and evaluate the packing rule. Notice that a different kind of work has begun. Understanding the words helped us establish an identity. It did not tell us whether anything was reserved.

### What is the model actually doing?

An LLM, or large language model, is a mathematical model trained to work with language. It contains learned numerical parameters, often called weights. Training is the process that changes those parameters. For a typical text-generation model, inference means using those learned parameters and an input to calculate likely next tokens and generate an output.

A token is a small unit of text the model processes. A word may be one token or several, and punctuation can have its own representation. The model generates a sequence, one part at a time in the usual autoregressive design. It can produce a helpful question because it has learned patterns from many examples of language. It is not performing an approved stock transaction simply by producing a sentence about stock.

A runtime, or inference service, is the software that makes the model available to an application. We can run a model on a suitable computer or call a service over a network. We still need application code to prepare the request, interpret the result and manage failure. Running a model locally does not by itself make an answer more accurate. Calling a remote model does not give it access to an internal warehouse. Those are separate deployment decisions.

This distinction matters when we choose tools. If the answer only requires comparing two numbers, use ordinary code. If someone asks for an explanation in natural language, a model may earn a place. A smaller classifier might be enough to recognize a few known types of question. The correct choice depends on the task, quality requirements, waiting time and cost, not simply on which model has the biggest context window.

### The instruction, the working context and the memory

The prompt describes the model's assignment. For example, ask for a confirmed order number, then express only what the reservation evidence supports. The context is the material supplied with that assignment. It could include the user's words, the confirmed order reference, a relevant packing rule and a tool description.

Think of a small desk where you prepare everything needed to handle one request. You might have a filing cabinet nearby, but you cannot spread all its contents across the desk. A model's context window is the finite space it can process for a request or conversation. The exact token limit depends on the model and service, including how they handle input and output. Even if a document fits, it does not guarantee that the model notices the right detail.

Conversation memory is a different part of the system. An application may store previous messages, facts or summaries, and choose what to bring back for the next request. The model need not permanently learn anything from those messages. If the user discussed order forty-three on Monday and confirms order forty-two today, we should not use the older number just because it appears in memory.

Context engineering is the work of choosing, preparing and controlling that material. The current order, the authorized reservation and the applicable rule belong on the desk. Irrelevant customer records do not. A prompt can remind the model to use a confirmed identity, but the application must also validate the identity before it uses a tool. We want an error to become visible at the earliest boundary, not appear as a confident answer at the end.

### The tool and the decision are different jobs

Return to the warehouse. Order forty-two requires ten filters. Its reservation shows eight. The relevant fact comes from the system that records the reservation, not from the model's training or conversation history.

An API is an agreed interface through which one program requests information or an operation from another. A tool is a named operation that an application makes available for a particular job. In our example, we might offer a read-reservation tool that accepts one confirmed order reference. It can call the warehouse API behind the scenes.

The model can propose that tool and provide its arguments. The surrounding program checks the proposal. If the selected reference is forty-two and the model asks for forty-three, it rejects the request. The warehouse service checks the caller's access too. A tool result is then returned to the application. If a model needs that result to explain the answer, the application can supply it in another inference call.

This surrounding program is often called a harness. It manages available tools, validates inputs, controls permissions and budgets, deals with timeouts, and decides whether to stop. An orchestration framework can help structure this code. But the business behavior still comes from the application and its controls.

Once there is a current, authorized reservation, ordinary code can calculate that two filters are missing. A language model can help express that result in a sentence. If the retrieval fails, however, there is no number to compare. We know neither that the reservation is empty nor that the order is ready. The harness must preserve the difference between an unknown and a confirmed shortage.

Even a fully reserved order is a fact about availability under this example's rule. It does not authorize the assistant to release the order. Different people and services may be responsible for that decision. The useful first assistant is a read-only packing check, not an agent with all the permissions of a warehouse operator.

### When do you need a workflow, an agent or retrieval?

With a known order and fixed checks, use a workflow. This means an explicitly designed sequence of operations, including possible conditional branches. A normal program can ask for a missing order number, handle a timeout or repeat a permitted read. None of these capabilities requires an agent.

An agent is an approach in which a model has some responsibility for proposing the next action or choosing among tools based on its observations. The flexibility may help when a colleague's problem is unfamiliar and the next useful read is not known in advance. For example, an exception may require checking an order, a delivery and a policy document in different combinations. The same application must enforce permissions, evidence and stop rules. Start by writing the simplest workflow and identify the actual cases it cannot handle.

Retrieval is the process of locating information needed for a request. For order forty-two, the correct starting point is usually an exact lookup. For a question about a paragraph in the packing manual, a document search is more suitable. Retrieval-augmented generation, or RAG, means supplying retrieved material to the model so that its response can use that evidence.

An embedding model converts text into a numerical representation that can help a search system find passages with related meaning. That can be useful if the manual uses different words from the colleague. Keyword search, exact lookups and filters are still important. Similar wording does not establish that a rule applies to the particular order, and finding an old policy cannot establish the current reservation. Search for the rule and read the live record as different tasks.

### Where an MCP server fits

Two applications now need to perform the same reservation check. They could each connect to the warehouse API. If both support MCP, the Model Context Protocol, they have another way to connect to a shared set of operations.

The host is the application that the person uses. The MCP client is its component responsible for communication with a particular server. The server is another programme that exposes capabilities in a standard form. These may include tools, resources such as a published explanation of reservation statuses, and reusable prompt templates.

The reservation tool can have a name, an explanation and a schema, meaning a description of the required data. Its handler is the code that receives an order reference and calls the authorized backend. A client can discover the advertised tools and request a call. The host controls whether to present a capability to the model or execute a proposed operation. The server still validates the operation and the caller's access. A discovered tool is not an authorization to use it.

MCP is useful for making interfaces reusable across compatible hosts. It is not the model itself, nor a database or a guarantee of security. For a first Python application with exactly one backend function, connect that function directly. Add the protocol when there is a real integration need. The [MCP architecture guide](https://modelcontextprotocol.io/docs/2026-07-28/learn/architecture) describes these roles in more detail.

### How do you know which part to improve?

A trace is a record of the steps a request took through the system. It might show the selected order, the call to the reservation service and whether the service responded. An eval is a check against an expected result or behavior. Both reveal different things. A trace helps us locate what happened; an eval tells us whether the observed behavior meets the requirement.

Prepare three cases for the packing check. The first has a reservation that covers the order. The second has a confirmed shortage. In the third, the service never replies. If the third answer says that no stock was reserved, look at the way the application interprets missing evidence before replacing the model. If the trace shows a different order number, investigate selection and validation. If the facts are correct but the explanation is confusing, examine the model's assignment.

This is how we turn a collection of fashionable terms into an engineering plan. The model works with language. The tool obtains an observation. The application checks authority and applies the rule. The eval verifies the result. If we can tell which part is needed before naming a technology, we have a useful basis for the rest of the course.

Continue with [AI Elements: What Runs Behind One Answer](/labs/ai-ready/engineering/ai-elements/) when you want to see the actual messages and control steps between those parts.

<figure>
  <img src="/assets/img/learning/ai-engineering/field-guide-responsibilities.svg" width="620" height="660" loading="lazy" decoding="async" alt="Four jobs: understand the order question, obtain live reservation evidence, compare the quantities in application code, and verify the result with traces and tests. The harness applies access and stop rules across these stages.">
  <figcaption>Understand, observe, decide, verify. The model, service and transport may change without changing those responsibilities.</figcaption>
</figure>

## After listening: the terms at a glance

**Constraints to keep in view:** a tool can read only the records the caller is allowed to see, and a reservation is not permission to release stock. For the protocol details, see the [official MCP architecture guide](https://modelcontextprotocol.io/docs/2026-07-28/learn/architecture).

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

**Workflow, agent and harness.** A workflow follows defined operations and conditions. With an agent, a model can propose the next operation when the useful sequence is not known in advance. A model is not needed just to ask for a missing order number. The harness is the application code around the model. It controls which tools are available, applies limits and checks a tool request before it runs. Think **the model proposes, the application checks**. Follow the [packing check in Lesson 1](/labs/ai-ready/video-lessons/agent-harness-rebuild/).

**Tool call and MCP.** A tool call asks a program to do a named job with specific inputs. The host still decides whether and how to run it. The [Model Context Protocol](https://modelcontextprotocol.io/specification/) is a shared way for compatible clients and servers to expose tools and other resources. It is not needed to call an ordinary function inside your own app, and it does not replace access rules. See [Lesson 20: Stop Exposing Every API Method as an Agent Tool](/labs/ai-ready/video-lessons/work-oriented-mcp-and-code-mode/).

**Structured output and authorization.** [JSON Schema](https://json-schema.org/understanding-json-schema/reference/object) can describe the required fields and types in a result. It cannot decide whether the proposed order is the one the user confirmed or whether the requester may release it. The app must check those separately. Try [A Valid AI Response Can Still Be Wrong](/labs/ai-ready/engineering/structured-output/).

## Testing the answer

**An eval, a baseline and a regression.** An eval asks whether a system meets a stated test. A baseline is the current method or the simplest credible alternative you measure against. A regression is a behavior that gets worse after a change. A better average score is not a reason to accept a model that now clears the wrong order. Try [When a Better Score Hides a Worse Decision](/labs/ai-ready/engineering/when-a-better-score-hides-a-worse-decision/).

**Grounding and abstention.** A grounded answer can point to evidence that actually supports its claim. If the reservation service times out, the right result may be “I couldn't verify it.” That is abstention, not a claim that nothing is reserved. Test a confirmed shortage and a missing reservation side by side. See [When the Record Is Not Enough](/labs/ai-ready/engineering/when-the-record-is-not-enough/).

## Running the system

**Latency, deadline and admission.** Latency is how long something took. A deadline tells you when the result stops being useful. Admission control decides whether work should start, wait or be declined before it overwhelms the system. Count on-time business results, including jobs you turned away in the total. Practise with [the queue in Lesson 6](/labs/ai-ready/video-lessons/llm-admission-control/).

**Trace and idempotency.** A [trace](https://opentelemetry.io/docs/concepts/signals/traces/) follows the steps of a request across services. It can show that a delivery update was sent, not necessarily that the destination applied it. An idempotent operation can be repeated with the same intended effect as one attempt. A key helps only if the receiving system enforces that rule for the operation. Start with [Lesson 2: Before You Ask an AI Agent to Try Again](/labs/ai-ready/video-lessons/safe-multi-agent-handoffs/).

### Practise the decision before choosing the stack

Use six design cards: a confirmed order in a form, an ambiguous chat request, a confirmed order in chat, a question about a packing rule, a known case with unpredictable next reads, and a shared tool used from several compatible hosts. Decide which responsibility is essential and which technology is optional. A conditional workflow may be all you need. A request outside the approved read scope must not be granted new authority.

For a small reproducible version, save the example as <code>design_cards.py</code> and run <code>python3 design_cards.py</code>. The cards already contain the scenario's known conditions. The program tests one prepared design policy; it does not classify text, measure a model, query a warehouse or implement an MCP server. In a real application, a responsible architect establishes the actual requirements and permissions before choosing a component. A model or protocol labelled as a candidate still needs evidence that introducing it improves the result.

~~~python
from dataclasses import dataclass, replace


@dataclass(frozen=True)
class Card:
    intent: str          # "reservation" or "policy"
    input_kind: str      # "form" or "conversation"
    order_confirmed: bool
    read_allowed: bool
    unknown_steps: bool = False
    shared_hosts: bool = False
    write_requested: bool = False


def choose(card):
    # The scenario is already classified by a learner.
    # This is a design exercise, not an intent classifier.
    if not card.read_allowed or card.write_requested:
        return ("STOP",)
    if card.intent not in {"reservation", "policy"}:
        return ("REVIEW_SCOPE",)
    if card.input_kind not in {"form", "conversation"}:
        return ("REVIEW_INPUT",)

    components = ["harness and tests"]
    if card.intent == "reservation" and not card.order_confirmed:
        return ("CONFIRM_ORDER",)
    if card.input_kind == "conversation":
        components.append("language model candidate")
    if card.intent == "reservation":
        components += ["exact reservation read", "deterministic comparison"]
    else:
        components.append("document retrieval")
        if card.input_kind == "conversation":
            components.append("grounded explanation candidate")
    if card.unknown_steps:
        components.append("consider bounded agent")
    else:
        components.append("fixed workflow")
    if card.shared_hosts:
        components.append("consider MCP")
    return tuple(components)


known = Card("reservation", "form", True, True)
vague = replace(known, input_kind="conversation", order_confirmed=False)
known_chat = replace(known, input_kind="conversation")
policy = Card("policy", "conversation", False, True)
assert choose(known) == (
    "harness and tests", "exact reservation read",
    "deterministic comparison", "fixed workflow")
assert choose(vague) == ("CONFIRM_ORDER",)
assert choose(known_chat) == (
    "harness and tests", "language model candidate",
    "exact reservation read", "deterministic comparison", "fixed workflow")
assert "fixed workflow" in choose(policy)
assert "document retrieval" in choose(policy)
assert "exact reservation read" not in choose(policy)
assert "grounded explanation candidate" in choose(policy)
assert "grounded explanation candidate" not in choose(
    replace(policy, input_kind="form"))
assert "consider bounded agent" not in choose(known_chat)
assert "consider bounded agent" in choose(
    replace(known_chat, unknown_steps=True))
assert "fixed workflow" not in choose(replace(known_chat, unknown_steps=True))
assert "consider MCP" in choose(replace(known, shared_hosts=True))
assert "consider MCP" not in choose(known)
assert choose(replace(known, read_allowed=False)) == ("STOP",)
assert choose(replace(policy, write_requested=True)) == ("STOP",)
assert choose(replace(vague, shared_hosts=True)) == ("CONFIRM_ORDER",)
assert choose(replace(known, intent="other")) == ("REVIEW_SCOPE",)
assert choose(replace(known, input_kind="unknown")) == ("REVIEW_INPUT",)

print("18 design-card checks passed.")
~~~

**Expected result:** the known form needs neither a model nor MCP. The unclear reservation request waits for a confirmed identity. Policy retrieval does not replace a live reservation. The exercise rejects requests that lack access or ask for a write. Change the code to force a model on a form or to skip identity confirmation; the prepared assertions should fail. These are local logic checks, not evidence about LLM quality or production licensing.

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
  <li><time datetime="2026-12-27">2026-12-27</time><span>Reworked the Lesson 0 narration, clarified runtime, context and memory, conditional workflows versus model-guided agents, and added a design-card exercise and architecture map.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Separated the spoken recall question from its answer so readers can practise before checking.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time> <span>Added a read-aloud introduction before Lesson 1. It follows a packing request and shows what a model, a workflow and an MCP server each do.</span></li>
</ul>
