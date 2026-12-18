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

**Put the rule in code and give the model only the work that needs judgment.** Start by asking what facts would settle the question. If you know which records to check and how to read them, you can build a workflow for that part. An agent can still help with a request that doesn't arrive in the form you expected.

## Ten filters on the shelf

A warehouse colleague asks whether they can start packing an order for ten filters. The stock screen shows ten filters on the shelf. That sounds like a yes until you open the reservation record and see that those ten belong to another order. The stock screen was right. It just answered a different question.

Suppose the warehouse only starts packing once the entire order is reserved. That makes the check straightforward. If ten filters are reserved for this order, it meets that rule. If none are reserved for it, the order has to wait. If the reservation service doesn't answer, we don't know yet. I'd keep those outcomes separate because the warehouse can act on a shortage, while a missing record gives support something to investigate.

## What would the agent do here?

If the person gives you the order number, the workflow can check it directly. Things change when the message says, “Can we pack the filters from yesterday?” Several orders might fit that description. An agent can ask which order the person means. If you later give it permission to search, it can find a possible match and ask the person to confirm it. Once the number is confirmed, it uses the same check as the order form.

Behind that conversation, the model proposes an action and the application checks whether it can run. The application makes sure the lookup uses the confirmed number. We often call the code that enforces these limits a harness. In this example it never gives the model a tool that releases an order or moves stock.

I would look for a second agent only if there's a separate investigation that needs its own judgment and access. If the warehouse team can give me the answer through a read-only service, I don't need another model. Before adding one, I'd make the reservation record unavailable in a test and check that both routes report the same gap. The useful design is one where the agent can clarify the question and the same rule still decides the outcome.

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

The first command sends a sample tool request for the confirmed order. It produces the same result as the workflow. The second has no order number and returns **ask_for_order_id**. Try adding **--requested-order A102** to the first command: the program rejects the mismatch. Try **--tool release_order**: the program refuses that tool. The check never writes to the order.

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
  <li><time datetime="2026-12-18">2026-12-18</time><span>Added an English speaking exercise with a new decision to explain and a self-check.</span></li>
  <li><time datetime="2026-12-17">2026-12-17</time><span>Reworked the packing case to show where a fixed workflow is enough and where an agent can clarify the order.</span></li>
</ul>
