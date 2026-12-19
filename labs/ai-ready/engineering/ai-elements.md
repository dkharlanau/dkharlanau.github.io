---
layout: default
title: "AI Elements: What Runs Behind One Answer"
description: "Trace one stock question through tokens, inference, context, tool calls, MCP and the harness, then test the result with Python."
permalink: "/labs/ai-ready/engineering/ai-elements/"
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_reviewed: "2026-12-19"
last_modified_at: "2026-12-19"
review_method: "Source and editorial review; eight local checks exercise a deterministic tool-call stub. No model, MCP server, warehouse or SAP test was run."
evidence_review_mode: selective_or_heuristic
primary_topic: ai-architecture
search_intent: "how AI engineering components work together in one tool calling request"
career_impact: mapped
career_skills: [ai-agents-mcp, ai-retrieval, ai-evaluation]
hide_global_cta: true
tags: [ai, architecture, agents, retrieval, evaluation]
related:
  - /labs/ai-ready/video-lessons/
  - /labs/ai-ready/engineering/field-guide/
  - /labs/ai-ready/engineering/prompt-context/
  - /labs/ai-ready/engineering/observability/
source_links:
  - title: "Hugging Face Transformers: Text Generation"
    url: https://huggingface.co/docs/transformers/llm_tutorial
  - title: "Hugging Face: The two phases of inference"
    url: https://huggingface.co/docs/course/en/chapter1/8
  - title: "Model Context Protocol: Architecture"
    url: https://modelcontextprotocol.io/docs/learn/architecture
# ai-discovery-managed:start
structured_data:
  type: TechArticle
primary_topic: "ai-architecture"
ai_sidecar: "/ai/pages/labs--ai-ready--engineering--ai-elements.json"
semantic_links:
  - type: "related_topic"
    title: "AI Engineering: Design, Test and Operate AI Agents"
    url: "/labs/ai-ready/video-lessons/"
  - type: "related_topic"
    title: "AI Engineering Terms: A Field Guide"
    url: "/labs/ai-ready/engineering/field-guide/"
  - type: "related_topic"
    title: "Prompt and Context | AI Engineering"
    url: "/labs/ai-ready/engineering/prompt-context/"
  - type: "related_topic"
    title: "Follow One Request Before You Change the Model"
    url: "/labs/ai-ready/engineering/observability/"
# ai-discovery-managed:end
---
# AI Elements: What Runs Behind One Answer

**Principle: give each part of the system one job you can inspect.** The language model interprets the question and proposes what to do next. A tool reads the system. The application checks what the tool returned and decides what it can safely say. Those jobs may feel like one action in a chat window. They're not.

## The problem: one question, several handoffs

“Can we pack order O-204 now?” It sounds like a yes-or-no question. The order needs six filters. The warehouse has twelve on the shelf. Eight are reserved for other orders, so only four are available for this one under the rule in this example. An assistant can quote the number twelve correctly and still tell the team to do the wrong thing.

In [Lesson 0, AI Engineering Foundations](/labs/ai-ready/engineering/field-guide/), we named the parts. Here we open up the handoffs. For each one, ask: what went in, what came out, and who is allowed to decide? We'll stay with the same order so you can follow the technical details without having to learn a new business process at every step.

## First: build the input, then run inference

The application receives the question and knows which account asked it. It resolves the order reference and supplies instructions, the relevant order data and a description of the stock tool. That's the **context** for this call. The latest chat message is only one part of it. A search system can add an applicable policy passage, but a policy passage isn't a stock count. If you need a current number, the source for that number is the warehouse tool, not the search index. When we retrieve documents and give them to a model to help it answer, that's retrieval-augmented generation, or RAG. Teams sometimes use embeddings, which represent passages as numbers so search can compare meaning. Similarity can help you find a rule. It cannot tell you the live quantity.

The model service turns the input into **tokens**, which can be words, parts of words or symbols. The **tokenizer** defines how text maps to those units. The **weights** are numeric settings learned during training. At **inference** time, the model uses those weights and the input to predict possible next tokens. It generates output a token at a time until a stop condition is reached. In a typical text-generation service, the model processes the input first. Then it generates the answer step by step. Engineers call these phases [prefill and decoding](https://huggingface.co/docs/course/en/chapter1/8). A long context can add work before the first visible token; a long answer adds work during decoding. Training changed the weights. Looking up this order gives the model temporary context; it doesn't train the model. See the [Transformers text-generation guide](https://huggingface.co/docs/transformers/llm_tutorial) for how generation works.

The **context window** is the model's limit for the information available in a call. A larger window isn't permission to put the whole warehouse into it. The constraint is practical: reserve room for the order, the relevant rule, the tool result and the response. If the business only needs a stock calculation for a known order ID, a form and fixed code might do it without a model. The LLM earns its place when it helps people express the question naturally or understand an exception.

## Next: a tool call is a request, not a result

In a tool-enabled application the first model output might be a structured request: call `read_stock` for item F-12. It has not looked up anything yet. The application checks that the tool is allowed, that the arguments have the expected shape, and that F-12 actually belongs to the order the user selected. Valid JSON doesn't prove any of that. A request for the wrong item can be perfectly well formed.

The **harness** is the application code around the model. It controls the loop: check the request, run the tool, collect the result, and decide whether to call the model again or stop. When it runs in one fixed order, that's a workflow. If the model chooses among allowed next steps and the harness repeats the cycle, that is an agent pattern. Either way, permission, time limits and the stop rule belong to the application, not to the model's explanation.

[Model Context Protocol, or MCP](https://modelcontextprotocol.io/docs/learn/architecture), is one way for an application to discover and call tools. The host app uses an MCP client to communicate with a server that advertises tool names and input descriptions and handles calls. A stock tool on that server may read an ordinary warehouse API behind it. MCP is the connection between these parts, not the policy engine or the inventory system. A small application with one direct, read-only API can start without it.

<figure>
  <img src="/assets/img/learning/ai-engineering/ai-elements-request-flow.svg" width="480" height="380" loading="lazy" decoding="async" alt="A request flows from the app to a language model that proposes a call. The harness checks permissions before reading the warehouse. It checks the returned values, then displays a verified result or an unknown status.">
  <figcaption>The LLM proposes a call. The harness checks and runs it. The warehouse supplies the observation; the application owns the decision.</figcaption>
</figure>

## Finally: turn the observation into an answer

A successful tool result should identify the item, quantities and the time it observed them. The application checks that the response is for F-12 and recent enough. In this practice case it subtracts eight reserved units from twelve on hand, then compares the four remaining units with the six required. The decision is “not enough.” It isn't “no stock,” and it doesn't reserve anything.

A timeout is different. There is no confirmed observation, so the right answer is “stock unknown.” A stale snapshot also makes the decision unverified, even if it contains a plausible number. If you ask the model to turn the checked decision into a sentence, provide the result and limit which facts it may add. For a short status like this, a fixed template is often enough. Either way, you should be able to see in a **trace** what the first model call proposed, whether the tool ran and which check produced the result.

The test harness below records those steps with names. A real system can add timings and request IDs without copying every prompt or business record to a shared log. When something goes wrong, you can ask a concrete question, such as “Did the model request another item?” or “Did the warehouse call time out?” That's more useful than guessing that the model is bad.

**Remember: propose, verify, decide.** The LLM proposes. The tool returns an observation. The application checks the evidence and owns the decision.

## After listening: replay the request

<h2 id="speak-it-through">Speak it through</h2>

Explain it in English without looking at the diagram. The stock tool times out right after the model requests F-12. Which part actually tried to read the stock? Why is “zero available” wrong? Where would you look to confirm what happened?

<details>
<summary>Check your explanation</summary>
<p>The application or its tool adapter attempted the read; the model only proposed it. A timeout means the quantity is unknown, not zero. Check whether the tool ran, which status it returned, and whether the harness produced an unknown result instead of inventing a stock figure.</p>
</details>

Copy the block into `ai_elements.py` and run `python3 ai_elements.py`. This local exercise feeds a prepared model proposal into a simulated stock tool. It doesn't run inference, fit a model, make an MCP call or connect to a warehouse. Compare the traces for **zero** and **timeout**. Then check that an unapproved caller and a request for the wrong item both stop before the tool. The numbers and five-minute freshness limit are assumptions for this practice only.

~~~python
ORDER = "O-204"
SKU = "F-12"
REQUIRED = 6
NOW = 100
MAX_AGE = 5  # Minutes in this practice fixture.
DEFAULT_CALL = {"name": "read_stock", "sku": SKU}

def read_stock(sku, mode):
    if mode == "timeout":
        return {"status": "timeout"}
    if mode == "wrong sku":
        sku = "F-99"
    return {
        "status": "ok", "sku": sku,
        "on_hand": 12,
        "reserved": {"enough": 4, "zero": 12}.get(mode, 8),
        "observed_at": 92 if mode == "stale" else 99,
    }

def run(can_read, call, mode):
    trace = ["context", "model_proposal"]  # A stub supplies the call.
    if not can_read:
        return ("access_denied", None), trace + ["stop_before_tool"]
    if call != DEFAULT_CALL:
        return ("invalid_call", None), trace + ["stop_before_tool"]

    trace.append("tool_read")
    row = read_stock(call["sku"], mode)
    if row["status"] != "ok":
        return ("stock_unknown", None), trace + ["tool_timeout"]
    if row["sku"] != SKU:
        return ("wrong_item", None), trace + ["reject_mismatch"]
    if not 0 <= NOW - row["observed_at"] <= MAX_AGE:
        return ("stale_snapshot", None), trace + ["reject_stale"]

    available = row["on_hand"] - row["reserved"]
    status = "enough" if available >= REQUIRED else "not_enough"
    return (status, available), trace + ["check_rule", "show_result"]

cases = [
    ("enough", True, DEFAULT_CALL, ("enough", 8), True),
    ("reserved stock", True, DEFAULT_CALL, ("not_enough", 4), True),
    ("zero", True, DEFAULT_CALL, ("not_enough", 0), True),
    ("timeout", True, DEFAULT_CALL, ("stock_unknown", None), True),
    ("stale", True, DEFAULT_CALL, ("stale_snapshot", None), True),
    ("wrong sku", True, DEFAULT_CALL, ("wrong_item", None), True),
    ("access", False, DEFAULT_CALL, ("access_denied", None), False),
    ("bad call", True, {"name": "read_stock", "sku": "F-99"},
     ("invalid_call", None), False),
]

for mode, allowed, call, result, tool_used in cases:
    actual, trace = run(allowed, call, mode)
    assert actual == result, (mode, actual, result)
    assert ("tool_read" in trace) == tool_used, (mode, trace)
    print(f"{ORDER} {mode}: {actual} via {' / '.join(trace)}")
print(f"{len(cases)} checks passed")
~~~

You should see eight checks pass. Change the amount already reserved or the maximum age, then predict which outcomes will change before you run the code again. To connect the ideas to the rest of the course, use [Prompt and Context Engineering](/labs/ai-ready/engineering/prompt-context/) for building inputs and [Follow One Request Before You Change the Model](/labs/ai-ready/engineering/observability/) for finding a broken handoff in a running system.

## Update log

<ul class="ai-lesson-log" role="list" aria-labelledby="update-log">
  <li><time datetime="2026-12-19">2026-12-19</time><span>Added a technical walk through context, inference, tool execution and result validation, with a diagram and eight offline checks.</span></li>
</ul>

[Back to AI Engineering](/labs/ai-ready/video-lessons/)
