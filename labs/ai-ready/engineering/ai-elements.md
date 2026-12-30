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
last_modified_at: "2026-12-30"
review_method: "Source and editorial review; twelve local checks exercise a deterministic tool-call stub. No model, MCP server, warehouse or SAP test was run."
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

**Principle: an AI application is easier to understand when you separate prediction, observation and decision.** A language model predicts what to say or which operation to request. A tool obtains an observation from another system. A rule decides what that observation means for the business. If we assign these three jobs to the right components, we can build a useful assistant without expecting the model to know everything.

## The problem: what we are actually building {#the-problem-one-question-several-handoffs}

Suppose a colleague in the warehouse asks, “Can we pack order O-204 now?” The order requires six filters. There are twelve filters on the shelf, but eight have been reserved for other orders. Under the rule in our example, that leaves only four for this order. The warehouse has stock, yet this particular order cannot be packed in full. That is the distinction we want the assistant to understand.

It is tempting to open a chat application, paste in the stock figures and ask a model for advice. For a demonstration, this might be enough. But what happens when someone else reserves two more filters? Where does the assistant obtain the new number? How do we make sure it is looking at the right item? If we intend to use the application every day, these questions are more important than the choice of model.

I would build the first version in three layers. The first receives and understands the colleague's question. The second communicates with the warehouse system. The third controls the decision and provides an explanation. We can run all three in one Python programme; they do not have to be three separate services. The division is about responsibility, not how many servers we buy.

In [Lesson 0, AI Engineering Foundations](/labs/ai-ready/engineering/field-guide/), we named the parts. Here we will look at what actually travels between them, starting with the model itself.

## What happens inside a language model? {#first-build-the-input-then-run-inference}

An LLM, or large language model, is not a chat window. It is a mathematical model with a large number of learned numerical settings called weights. During training, many of these settings change as the model learns patterns from examples. When we use the finished model to answer a question, we are performing inference. The software that makes the model available to our application can run on our own machine or on a service elsewhere.

Before it can process our warehouse question, the model needs a numerical representation. A tokenizer divides the input into units called tokens and maps them to identifiers from its vocabulary. A token might represent a word, part of a word or punctuation. An item number such as F-12 could take several tokens; the exact split depends on the tokenizer. This is one reason not to assume that a thousand words always mean a thousand tokens.

In a typical transformer-based language model, those token identifiers become numeric vectors. The model processes them through its layers. One important operation, called attention, helps the model combine information from different positions in the input. For example, the word “reserved” needs to be interpreted together with the quantity and the order it refers to. Attention is not a guarantee that the model gets that relationship right. It is part of the calculation that makes interpreting relationships possible.

The output of a text-generation model is a distribution over possible next tokens. A decoding method chooses the next token from those possibilities, and the operation repeats. The model can produce a compelling sentence even if it has not received the facts needed to answer the warehouse question. It learned patterns of language and reasoning during training, but it does not automatically see today's reservations.

There are two stages worth knowing when you run inference. First the service processes the input. Engineers call this prefill. Then it generates the output step by step, a phase called decoding. A longer input can increase the work before the first visible output; a longer response can increase the work after that. The actual timings depend on the implementation, the hardware and any reusable cached computation. This distinction helps explain why two apparently similar requests can feel very different in a chat interface. The [Hugging Face guides to inference](https://huggingface.co/docs/course/en/chapter1/8) and [generation](https://huggingface.co/docs/transformers/llm_tutorial) explain these stages in more detail.

Notice that the model has not changed its weights just because we sent a new question. If we give it a newer stock record next time, we have changed the input, not trained a new model.

## Why a local model needs more memory than its file

Let us stay with the warehouse assistant and imagine running its model on a small computer near the packing area. Before writing the application, we need to know whether the computer can actually run the model while other work is happening.

The learned weights take up memory. An eight-billion-parameter model would need sixteen billion bytes just to represent its weights if every parameter were stored in sixteen bits. If we could use four bits for every parameter, the ideal weight payload would fall to four billion bytes. That is a calculation about the numbers themselves, not the size of a particular downloaded model or its full memory use.

Reducing the precision of those numbers is called quantization. It can make a model practical on a smaller computer. There may be extra information needed to interpret the compressed values, and some weights or calculations may still use higher precision. A particular runtime may even expand compressed data when loading it. Quality and speed can change, so we have to compare the actual formats our computer supports rather than assume that fewer bits always means a faster or equally capable model.

There is another kind of memory to consider. During generation, many transformer runtimes keep information derived from earlier tokens, so they do not need to calculate all of it again at every new step. This is called a key-value cache, or KV cache. Think of it as working notes for an active conversation. It is not the learned memory of the model, and it is not a database containing current warehouse facts.

In one simple serving process, several requests may share the same loaded model weights while retaining their own working state. Longer conversations, larger responses and more active requests can therefore increase memory demand, even though we have not changed the model. Different attention and caching implementations manage that state differently.

Suppose our inference service has a twelve-gibibyte budget. A gibibyte is a unit of memory based on powers of two. In a prepared example, the loaded model occupies five, and we reserve another two for the runtime's other work. Four short requests need half a gibibyte each for their working state. Together they fit. But if every request needs two gibibytes, the total becomes fifteen, above our budget. The same model that starts successfully when we test it alone may be unsuitable for four longer requests at once.

I would use that calculation to decide what to measure. Start the model with the intended format and runtime; check resident and peak memory, response quality, time to the first token and time to finish. Then repeat with the input and output lengths and concurrency the service must support. The actual peak can exceed the simple estimate. On a shared-memory computer, the operating system and other applications are competing for that same physical resource.

If the model cannot be loaded, reducing the context alone may not solve the problem. If it loads but runs out of memory under several requests, decreasing concurrency or limiting the length of accepted work may be more useful than changing the weights again. A smaller context still has to preserve every required fact. Make that choice at the application boundary rather than silently taking evidence away.

That is how an inference runtime fits into our architecture. It provides predictions within a particular resource envelope. The harness still obtains the current stock observation, and the business rule still decides whether the order is ready.

## What information does the application give the model?

The colleague's message is only part of the request. The application can send instructions that define the job, the selected order number, a description of an available tool and any relevant evidence it already has. The prompt is how we describe the task; context is the information that helps the model perform it. The application is responsible for assembling both.

A useful instruction could say: check stock for the selected order, and report that the quantity is unknown if the warehouse does not respond. Then the context says that O-204 requires six filters. That establishes the question. It does not establish the answer, because we still need the reservation record.

Sometimes a relevant fact is in a document rather than a live system. Imagine the warehouse has a manual about damaged goods. We could search the manual and supply the relevant passage to the model. This pattern is called retrieval-augmented generation, or RAG. An embedding model can produce a vector representing a passage for similarity search. That vector is for finding relevant material; it is not the reservation record, and it is not the same thing as a token identifier.

I would use exact lookup for an order number and search for the applicable passage in a manual. If the team already knows the order number and only needs a calculation, even the first language model call might be unnecessary. A simple form could be a better starting point.

There is also a practical limit to how much information a model can process in a request: its context window. We have to allow space for relevant input and generated output, according to the model's documented limits. More context can make a request expensive and confusing. Worse, it might expose records the current user should never see. Select the relevant evidence before passing it to the model rather than asking the model to decide which restricted facts it should ignore.

## How does a model call a tool? {#next-a-tool-call-is-a-request-not-a-result}

We need to make one distinction very clear. When a model proposes a tool call, it is supplying a request to its host application. It is not opening a connection to the warehouse by itself.

For example, we can describe an operation called read stock and tell the model that it accepts an item number. The model's response might request that operation for F-12. Tool-capable model interfaces commonly return a structured representation of such a request: a tool name and its arguments. Our Python application reads that response. It checks that the requested tool is allowed, that the arguments have the correct shape and that F-12 actually belongs to the order confirmed by the user. It must also enforce the caller's access rights. A plausible request for a different item is still the wrong request.

Where does the real connection live? In the tool handler. That is a function or service which knows how to ask the warehouse for current stock. It may use an HTTP API, a database adapter or another approved interface. Credentials belong in the controlled application environment, not in text that is submitted to the model. A returned record should tell us which item it describes, what quantity was observed and when.

In a small programme I would begin with a direct function. If multiple compatible AI applications need to discover and use our warehouse operations, we can introduce the Model Context Protocol, or MCP. An MCP server is software that describes the tools it offers and implements their handlers. A client inside the host application sends a discovery request. After a tool call has been approved by the application's controls, the client sends a call naming the tool and its arguments. The server executes the handler and returns the result. The data and access checks behind that handler are still our responsibility.

For instance, an MCP tool may require an item number of type string. That is an input schema. The schema can tell us whether the argument is structurally valid, but it cannot tell us whether the user may read this particular item. Those permission checks are a separate part of the implementation. The [MCP architecture guide](https://modelcontextprotocol.io/docs/learn/architecture) explains the host, client and server roles.

## What turns these pieces into an agent?

The harness is the code that coordinates them. Think of it as the conductor who knows which operation can run next, how long to wait for it, and which results are ready to use. The LLM can propose another action, but the harness controls whether that action happens.

For our first version, the harness could always follow the same order: validate the request, read stock, apply the rule and explain the result. That is a workflow. If we allow the model to choose its next action based on what it has found, we are moving toward an agent. For example, the model could ask the colleague to clarify which of two orders they meant before requesting stock. Both designs can use the same tool handler and the same validation code.

Why would I start with the workflow? It is easy to test, and the warehouse decision itself follows a known rule. Add the agent only when handling varied questions or exceptions justifies the extra freedom. Preserve the application limits in either case: count tool calls, limit the time, stop on denied access and avoid treating a timeout as an observation.

<figure>
  <img src="/assets/img/learning/ai-engineering/ai-elements-request-flow.svg" width="480" height="380" loading="lazy" decoding="async" alt="A request flows from the app to a language model that proposes a call. The harness checks permissions before reading the warehouse. It checks the returned values, then displays a verified result or an unknown status.">
  <figcaption>The LLM proposes a call. The harness checks and runs it. The warehouse supplies the observation; the application owns the decision.</figcaption>
</figure>

## Finally: turn the observation into a decision {#finally-turn-the-observation-into-an-answer}

Read the actual response before forming an answer. In the normal case, the warehouse returns twelve on hand and eight reserved elsewhere. We need six; four are available. The business rule returns “not enough.” We have a verified shortage of two under our example rule. No stock has been moved or reserved by this read.

If the service fails to respond, we do not have a verified shortage. We have an unknown quantity. If it returns an observation from yesterday, we have a number, but not one we can rely on for a current decision. There is another failure that is easy to miss: a response could contain a negative quantity or even claim that more items are reserved on this shelf than are present. In the simplified practice model here, those are invalid values. Checking the shape of the record does not prove those values are possible.

In a larger inventory system, negative availability and reservations beyond physical stock may have specific business meanings. Do not impose our classroom rule on a real API without agreeing its contract with the business owner. The point is to decide which checks belong to the system's own meaning of the data.

Once the application has accepted the observation, it can generate a short answer by using a text template or passing the checked result to the LLM. I prefer the template for this example because there is little value in asking the model to rewrite two numbers. If I need to explain several possible causes of a shortage in everyday English, a second model call can be useful. That explanation must stick to the checked facts.

How would we investigate a complaint that the answer was wrong? Give the request an identifier and record a trace: which context was assembled, which tool was requested, whether that call was permitted, which record came back and which rule was applied. A trace does not need to include the complete customer's record or the credentials used for the lookup. What we need is enough evidence to locate a failure. That is how we distinguish a model mistake from a timeout in the warehouse, or a bug in our own decision code.

If you want to build this yourself, start with the Python exercise below. It lets you run the same question against several responses without paying for a model or connecting to SAP. The first useful result is not a polished chat window. It is being able to explain why the programme returns “unknown” when there is no reliable observation, and to watch the same checks stop a request for the wrong item.

**Remember: predict, observe, decide.** The model predicts a response, the tool obtains the observation, and the application owns the decision. Keep those three jobs separate and it becomes much easier to tell where a new AI component will help, and where it will only add complexity.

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
        "on_hand": -1 if mode == "negative stock" else 12,
        "reserved": {"enough": 4, "zero": 12, "overreserved": 13,
                     "wrong type": "8", "negative reserved": -1}.get(mode, 8),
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

    on_hand, reserved = row["on_hand"], row["reserved"]
    # The simplified record contract requires nonnegative integer counts.
    if (type(on_hand) is not int or type(reserved) is not int
            or not 0 <= reserved <= on_hand):
        return ("invalid_quantity", None), trace + ["reject_quantity"]
    available = on_hand - reserved
    status = "enough" if available >= REQUIRED else "not_enough"
    return (status, available), trace + ["check_rule", "show_result"]

cases = [
    ("enough", True, DEFAULT_CALL, ("enough", 8), True),
    ("reserved stock", True, DEFAULT_CALL, ("not_enough", 4), True),
    ("zero", True, DEFAULT_CALL, ("not_enough", 0), True),
    ("timeout", True, DEFAULT_CALL, ("stock_unknown", None), True),
    ("stale", True, DEFAULT_CALL, ("stale_snapshot", None), True),
    ("wrong sku", True, DEFAULT_CALL, ("wrong_item", None), True),
    ("negative stock", True, DEFAULT_CALL, ("invalid_quantity", None), True),
    ("negative reserved", True, DEFAULT_CALL, ("invalid_quantity", None), True),
    ("wrong type", True, DEFAULT_CALL, ("invalid_quantity", None), True),
    ("overreserved", True, DEFAULT_CALL, ("invalid_quantity", None), True),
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

You should see twelve checks pass. The four invalid quantity cases must stop before the decision rule, even though the tool reported success. Change the amount already reserved or the maximum age, then predict which outcomes will change before you run the code again. To connect the ideas to the rest of the course, use [Prompt and Context Engineering](/labs/ai-ready/engineering/prompt-context/) for building inputs and [Follow One Request Before You Change the Model](/labs/ai-ready/engineering/observability/) for finding a broken handoff in a running system.

### After listening: estimate a local inference memory budget
{: #estimate-local-inference-memory }

Use the ideal packed weight payload to compare representations, then use **separately supplied runtime estimates** to plan one serving instance. For example, an eight-billion-parameter model represented entirely with sixteen bits has an ideal payload of 16,000,000,000 bytes (about 14.90 GiB). At four bits the ideal payload is 4,000,000,000 bytes (about 3.73 GiB). Neither figure includes extra format data, unquantized tensors, allocator overhead, activations, working buffers or the cache.

The local exercise assumes a 12 GiB budget for one instance, a 5 GiB loaded model estimate, and 2 GiB reserved for other runtime memory. Active requests use separately supplied KV-state estimates: 512 MiB for a short request, 2 GiB for a longer one. These are practice inputs, not measurements of a real model or computer. A GiB contains 1,024 MiB. Use integer bytes for the arithmetic; reject an unknown estimate rather than treating it as zero.

Save as `inference_memory.py` and run `python3 inference_memory.py`.

~~~python
MiB, GiB = 2**20, 2**30

def packed_weight_bytes(parameters, bits):
    if (type(parameters) is not int or parameters <= 0
            or type(bits) is not int or bits <= 0):
        raise ValueError("invalid representation")
    # Round a partial final byte up in an ideal bit-packed payload.
    return (parameters * bits + 7) // 8

def budget(capacity, resident, reserve, active):
    amounts = (capacity, resident, reserve, *active)
    if (any(type(x) is not int or x < 0 for x in amounts)
            or capacity == 0 or resident == 0):
        raise ValueError("missing or invalid byte estimate")
    total = resident + reserve + sum(active)
    return total, capacity - total, total <= capacity

assert packed_weight_bytes(8_000_000_000, 16) == 16_000_000_000
assert packed_weight_bytes(8_000_000_000, 4) == 4_000_000_000
assert packed_weight_bytes(3, 4) == 2
assert budget(12*GiB, 5*GiB, 2*GiB, ()) == (7*GiB, 5*GiB, True)
assert budget(12*GiB, 5*GiB, 2*GiB, (512*MiB,)*4) == (
    9*GiB, 3*GiB, True)
assert budget(12*GiB, 5*GiB, 2*GiB, (2*GiB,)*4) == (
    15*GiB, -3*GiB, False)
assert budget(12*GiB, 5*GiB, 2*GiB, (2*GiB, 3*GiB)) == (
    12*GiB, 0, True)
assert budget(12*GiB, 5*GiB, 2*GiB, (2*GiB, 3*GiB+1)) == (
    12*GiB+1, -1, False)
assert budget(6*GiB, 5*GiB, 2*GiB, ()) == (7*GiB, -GiB, False)

for args in [
    (12*GiB, 5*GiB, 2*GiB, (None,)),
    (12*GiB, 5*GiB, 2*GiB, (-1,)),
    (12*GiB, 0, 2*GiB, ()),
    (0, 5*GiB, 2*GiB, ()),
]:
    try:
        budget(*args)
    except ValueError:
        pass
    else:
        raise AssertionError("invalid memory estimate accepted")
print("13 memory planning checks passed")
~~~

Four short requests leave 3 GiB of nominal headroom. Four longer ones exceed the budget by 3 GiB. An exact fit is true **under the arithmetic assumptions**, not a safe runtime configuration. An instance which already exceeds its budget with no active requests is not fixed by reducing concurrency.

The [Transformers quantization guide](https://huggingface.co/docs/transformers/quantization/overview) explains representation and accuracy, and its [cache strategies guide](https://huggingface.co/docs/transformers/en/kv_cache) describes different cache memory behaviors. A real runtime can allocate per-batch working memory, cache blocks or replicas, reuse state, or offload data; measure its peak memory rather than assuming that this additive estimate is a universal sizing law. Keep hardware, model revision, quantization method, token limits and session count in the record. No actual inference was run here. Continue with [Your Self-Hosted LLM Must Learn to Say No](/labs/ai-ready/video-lessons/llm-admission-control/) to decide which requests should wait or be rejected when capacity is constrained.

## Update log

<ul class="ai-lesson-log" role="list" aria-labelledby="update-log">
  <li><time datetime="2026-12-30">2026-12-30</time><span>Explained ideal weight payload, quantization and per-request working memory; added local arithmetic checks with explicit runtime assumptions.</span></li>
  <li><time datetime="2026-12-24">2026-12-24</time><span>Expanded the spoken explanation of tokens, attention, inference, context, tool handlers and MCP; added four local cases for invalid stock quantities.</span></li>
  <li><time datetime="2026-12-19">2026-12-19</time><span>Added a technical walk through context, inference, tool execution and result validation, with a diagram and eight offline checks.</span></li>
</ul>

[Back to AI Engineering](/labs/ai-ready/video-lessons/)
