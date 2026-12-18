---
layout: course-lesson
title: "Before You Add Another AI Agent"
description: "Choose between a workflow and an AI agent. Build and test a read-only warehouse packing check in Python, without an API key."
permalink: /labs/ai-ready/video-lessons/agent-harness-rebuild/
study_course: videos
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_reviewed: 2026-12-12
evidence_review_mode: selective_or_heuristic
review_method: "Agent page-level editorial review: Review orchestration alternatives, completion gates and synthetic SAP diagnostic contract; product history remains speaker-reported. Original talk and transcript were not independently rechecked in this pass; no live SAP or vendor experiment claimed."
search_intent: "choose single or multi-agent harness architecture for SAP support"
last_modified_at: 2026-12-17
hide_global_cta: true
tags: [ai, agents, harness, memory, evaluation, architecture, video-learning]
career_impact: mapped
career_skills: [ai-agents-mcp, ai-evaluation, ai-readiness]
# ai-discovery-managed:start
structured_data:
  type: TechArticle
primary_topic: "ai-architecture"
ai_sidecar: "/ai/pages/labs--ai-ready--video-lessons--agent-harness-rebuild.json"
semantic_links:
  - type: "parent_context"
    title: "AI Engineering: Design, Test and Operate AI Agents"
    url: "/labs/ai-ready/video-lessons/"
  - type: "parent_context"
    title: "AI engineering and architecture"
    url: "/labs/ai-ready/"
  - type: "same_domain"
    title: "AI Engineering Terms: A Field Guide"
    url: "/labs/ai-ready/engineering/field-guide/"
  - type: "same_domain"
    title: "A Cheap Model Can Still Run an Expensive Agent"
    url: "/labs/ai-ready/video-lessons/agent-caching-task-economics/"
  - type: "same_domain"
    title: "Documentation for Humans and Agents: Small, Clear, Verifiable"
    url: "/labs/ai-ready/video-lessons/agent-first-documentation/"
  - type: "same_domain"
    title: "The Agent Was Fine. The Platform Failed."
    url: "/labs/ai-ready/video-lessons/agent-platform-beyond-model-harness/"
# ai-discovery-managed:end
---
# Before You Add Another AI Agent

**Principle: let the language model understand the request, and let ordinary code apply the business rule.** If the user already supplied everything the rule needs, start without a model.

**What you will build:** a Python program that answers one question: “Can we pack order A101?” You will run it first as a simple workflow, then as a tool an agent could call. You will also see exactly where an LLM would go if you later add a chat interface. You need Python 3, a terminal and one file from this lesson. You do not need a model account or a warehouse system.

## Ten filters on the shelf

Maya is at a packing station. Order A101 needs ten filters, and the storage screen shows ten on the shelf. Can Maya pack the order? Not yet. The shelf count says what is physically present. A **reservation** says what has been set aside for a particular order. Those ten filters could all be promised to another customer.

For this lesson the rule is simple. Read the order to find out how many filters it needs. Read the reservation for that same order. If the reservation covers the order, say “ready to pack.” If the reservation is smaller, say “hold.” If you cannot read the reservation, say “check unavailable.” That last result is not another way to say “zero.” One result means you found a shortage; the other means you could not check.

## Start with the order form

Imagine Maya opens order A101 and presses **Check packing**. The application already knows which order she means, so it can call the Python function directly. The function reads the two records, applies the rule and returns a status to the screen. No model touches that decision. That is a **workflow**: the application knows which steps to take and in what order.

In the practice file, the order and reservation are short lists of values stored in Python. For A101, the program finds ten needed and ten reserved. It returns “ready to pack” with references to both records. If you replace those lists with real read-only services later, the sequence stays the same. The key difference is that a service can fail or return stale information, so the application must check the records before it presents a result.

## What would the agent do here?

Now take away the order form. Maya types, “Can I pack the filters from yesterday?” The warehouse has several orders that fit. The application needs an order number, but there is no safe way to infer it from that sentence alone. This is a useful place for an **LLM**, a large language model: it can understand the wording and ask a useful question, such as “Which order number should I check?” It should not pick an order and hope it is right. If a search box and a short list solve this problem for your users, that is still the simpler choice.

The **agent application** is the program that manages this conversation. It passes Maya’s message and the list of allowed tools to the LLM. When Maya confirms A101, the application keeps that confirmed number. The LLM can then propose one tool call: “run the packing check for A101.” A tool call is a request to run a named function. It is not the result of running it.

The **tool** is the same Python packing check we used from the form. Before calling it, the application uses a small **dispatcher**, which checks whether the tool name is allowed and whether the requested order matches the confirmed order. That dispatcher is one part of the **harness**, the code around the model that controls what it can do. If the model asks for A102 after Maya confirms A101, the dispatcher refuses the request without checking A102. This check protects the task from using the wrong record; a real service also needs its own access checks.

When the tool returns, the screen can show the actual status. The LLM may explain it in plain language, but the official status still comes from Python. Neither path can move stock or release an order.

## What I'd check before calling it useful

I would compare the two paths with the same confirmed order. Both should give the same status and evidence. Then I would try a confirmed zero reservation, an unavailable reservation and a request for the wrong order. These are different failures, and the reader should be able to tell them apart without reading the implementation.

When is the agent worth keeping? When users regularly need help clarifying messy requests, and it does that without making the checks less reliable. When input is already clear, keep the workflow. Reading another known record is usually another workflow step, not a reason to add a second agent.

**Remember the path: confirm the order, then check the rule.** The model can help with the first part. The second belongs to code.

---

**After listening**

<h2 id="speak-it-through">Speak it through</h2>

Close the article and take about a minute to answer aloud in English. The order reference is clear, but the reservation service is down. A teammate wants to add another agent. Explain what you would build, what you would tell the warehouse, and what would make you reconsider.

<details>
<summary>What to listen for in your answer</summary>
<p>Keep one read-only workflow for the confirmed order. Report an unavailable check, not zero stock. An agent can clarify an ambiguous order; another agent makes sense only if there's a distinct investigation that needs its own judgment and access.</p>
</details>

**Lab scope and constraints.** The problem is deciding whether a specific order has enough reserved stock to start packing. The practice workflow checks local records in Python, without changing an order or writing to a warehouse system. A missing reservation is an unknown, not a confirmed zero.

## The architecture at a glance

![An order form goes directly to the Python packing check. In the optional chat path, the agent app calls the LLM API and passes any tool request through a gate that checks the confirmed order ID. Both paths produce the same kind of JSON result.](/assets/img/learning/packing-check-architecture.svg)

[Open the full-size diagram](/assets/img/learning/packing-check-architecture.svg).

**How to read the sketch.** In the dashed area, the agent app sends the message and the tool description to the LLM API. The model can propose a question or a tool call. The app owns the conversation; its tool gate checks the request and decides whether the tool may run. The packing decision itself stays in Python.

**What you can run now.** The lab uses Python 3, local order and reservation records, and a JSON result. The tool command simulates the gate without an LLM. To connect real data later, replace the local records with read-only adapters for the order service and warehouse API. The rule and test cases can stay the same.

## After listening: build it yourself

You'll build one read-only packing check and use it in two ways: directly from a workflow, then through the same tool interface an agent would use. The second run supplies a sample tool request. It does not call a language model.

### What you need

- **Python 3** to run the check and handle tool requests.
- **A terminal** to run the commands and see the result.
- **A text editor** to change the practice records. Download [packing_check.py](/assets/examples/packing_check.py) into a folder you can open in your terminal.

You don't need a model, API key, SAP system, database, or extra Python packages for this lab. On Windows, try **py -3** if **python3** isn't available.

### 1. Run the rule without AI

```sh
python3 packing_check.py workflow A101
python3 packing_check.py workflow A102
python3 packing_check.py workflow A104
```

**A101** has all ten filters reserved and returns **ready_to_pack**. **A102** has a confirmed reservation of zero for this order and returns **hold**. For **A104** the reservation is unavailable and the program returns **check_unavailable**. It doesn't replace missing evidence with a zero. Open the file, change A102's reservation from zero to ten, and rerun it. Only that order should change.

### 2. Run the same check through a tool

```sh
python3 packing_check.py tool A101
python3 packing_check.py tool
```

The first command sends a sample tool request for the confirmed order. It produces the same result as the workflow. The second has no order number and returns **ask_for_order_id**. Try adding `--requested-order A102` to the first command: the program rejects the mismatch. Try `--tool release_order`: the program refuses that tool. The check never writes to the order.

### Read one result before changing the code

The workflow and simulated tool command for A101 both reach `check_order`. Look at the result of either command:

~~~json
{
  "order_id": "A101",
  "needed": 10,
  "evidence": ["order:A101", "reservation:A101"],
  "state": "ready_to_pack",
  "reserved": 10
}
~~~

The order reference tells you what was checked. The two evidence references tell you where the numbers came from. The state is the answer to this specific rule, not a shipment approval. Now compare A104. The reservation value is `null`, meaning it was not available; A102 returns an actual zero. Both block packing, but they lead to different next steps.

To trace the chat path in the file, read these functions in this order: `main` accepts the confirmed order and the practice request; `dispatch` accepts or refuses the named tool; `check_order` looks up the practice records and returns the status. There is no LLM in this file. The `tool` command replaces a model's proposed call with an input you control so you can test the rest first.

### 3. Connect a model when the request really needs one

In a test environment, use your model runtime's tool-calling feature. That feature lets the model ask your code to run a named function; the model doesn't run the function itself.

1. **Define the tool.** Expose one read-only function named **check_order**. It takes one required text field, **order_id**, and returns the status, quantities when known, and evidence references. You don't need a warehouse write tool.
2. **Keep the confirmed reference in your application.** Give the model this instruction: “Ask for the order number if it's missing. Only request the packing check for the confirmed order. Explain the result. If the check is unavailable, say what is missing.”
3. **Run the request through the same dispatcher.** Map the model's tool request to the name and order number the lab accepts. Reject unknown tools and mismatched references in code. Return the verified result to the model for an explanation, and show the status from the tool separately so a polished reply can't change the decision.
4. **Replace the practice records last.** Connect read-only adapters to the order service and the warehouse reservation API in a test environment. Translate a timeout, denied read or uncertain match into **check_unavailable**. Check that both records refer to the same order, warehouse and unit of measure.

Before calling a connected version ready, repeat the lab cases, then add a stale reservation and two orders with similar references. The local script checks the stated packing rule; it doesn't prove that a real warehouse uses that rule or that a model will always choose the right tool.

**Course source:** [Fuad Ali, “We Kept Rebuilding Our AI Agent. Here’s What Survived” (AI Engineer)](https://www.youtube.com/watch?v=YIhvrvHtonk). The packing case is a practice exercise.

**Next lesson:** [How to hand work from one agent to another](/labs/ai-ready/video-lessons/safe-multi-agent-handoffs/).

## Update log

<ul class="ai-lesson-log" role="list" aria-labelledby="update-log">
  <li><time datetime="2026-12-18">2026-12-18</time><span>Stated the outcome first and traced one order through the form and chat, including the model, dispatcher, tool and visible result.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Expanded the read-aloud lesson into a full walkthrough of the packing rule, workflow, agent, harness and tests. Fixed the two command flags for copying.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Added an English speaking exercise with a new decision to explain and a self-check.</span></li>
  <li><time datetime="2026-12-17">2026-12-17</time><span>Reworked the packing case to show where a fixed workflow is enough and where an agent can clarify the order.</span></li>
</ul>
