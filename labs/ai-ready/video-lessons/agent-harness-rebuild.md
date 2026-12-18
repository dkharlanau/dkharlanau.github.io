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

**Put the rule in code and use the model where the next step really needs judgment.** That is the principle I would start with before choosing an agent framework or drawing a group of agents on a whiteboard. In this lesson, I want to show where I would draw that line in a small warehouse application, and what I would test before trusting it.

## Ten filters on the shelf

Imagine that Maya is getting an order ready for a customer. She needs ten filters and sees ten in stock. She asks the warehouse assistant, “Can I pack the order now?” If the assistant reads the stock screen and says yes, the answer sounds reasonable. Then Maya opens the reservation record and sees that all ten filters belong to a different order. The stock figure was accurate. The assistant used it to answer a question it couldn't settle.

A reservation tells the warehouse who has a claim on part of the stock. For this exercise, the warehouse starts packing only when the full order has been reserved for that order. With that rule, I need two records: the order, which tells me what is required, and its reservation, which tells me what is set aside. I also need to check that both refer to the same order. There is no benefit in asking a language model to guess whether those ten filters are enough if the service can tell us they belong to someone else.

There are three possible answers here. The order meets the reservation rule, it does not meet the rule, or we could not check the rule. The last two feel similar to Maya because she can't start packing either way, but they are different pieces of information. If the reservation is short, the warehouse can deal with the shortage. If the reservation service didn't reply, someone needs to check the service or use an approved backup. I wouldn't say “nothing is reserved” just because a screen failed to load. And I wouldn't let this check release the order. It answers one question about packing, not every question the business might ask before a shipment leaves.

## Start with the order form

Here's how I would build the first version. Give Maya an order form with the reference already filled in. When she asks for a packing check, the application reads the order, looks up its reservation, then applies the rule. These steps are known in advance and can run in the same order each time. That's a workflow. You could put it in a small Python function backed by two read-only service calls. The exercise later uses local records, so you can see the rule work without an account or a model.

Now let Maya use chat instead. She types, “Can we pack the filters from yesterday?” Three orders might fit. That changes the work. The system may need to ask which customer she means or ask her to confirm an order number. That's where a language model can help: it can use the conversation to decide which question to ask next. If a simple lookup or selection list handles the same situation well, I'd still use that. But when the questions arrive in many forms, the model can make the conversation easier without changing the packing rule.

So the order form and the chat don't need two different checks. The form already has the reference. The chat helps Maya confirm it. After that, both arrive at the same piece of code. If the answer differs between the two routes for the same confirmed order and evidence, I want to know why.

## What would the agent do here?

In the chat version, the language model can ask a question or propose a tool call. A tool call is a request for ordinary software to do a named job, such as checking an order. The model doesn't get to run that job directly. The application checks which tools are available and whether the requested order matches the one Maya confirmed. The code around the model that controls those steps is often called the harness. In this system, it can refuse a request for the wrong order, and there's no tool for moving stock in the first place.

That makes it easier to decide whether to add another agent. Suppose the only next step is to read the reservation service. That's a known lookup, so I'd keep it inside the workflow. Now suppose several sites have stopped receiving reservations and the support team must decide which records to compare across systems with different access rules. That is a different investigation. I would start by giving it a clear owner and a separate read-only job. A second agent is worth considering only if that separate job calls for its own decisions and the handoff is clearer with it than without it.

## What I'd check before calling it useful

Run the form and chat routes against the same order. Give them one reservation that is complete, one that is short, and one that cannot be read. Then try a chat request for a different order after Maya has confirmed the first one. I would look at the application's record of which tool ran, not just whether the reply sounded sensible. The first three cases should agree across both routes. The last should be refused before any lookup for the different order.

That's the test I'd take to an architecture review. Can the chat make a messy request easier to handle without quietly changing how the business makes its decision? If you remember one thing, remember the three steps: **confirm the order, check the reservation, report what you know.** Give each of those jobs to the simplest part of the system that can do it well.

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
  <li><time datetime="2026-12-18">2026-12-18</time><span>Expanded the read-aloud lesson into a full walkthrough of the packing rule, workflow, agent, harness and tests. Fixed the two command flags for copying.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Added an English speaking exercise with a new decision to explain and a self-check.</span></li>
  <li><time datetime="2026-12-17">2026-12-17</time><span>Reworked the packing case to show where a fixed workflow is enough and where an agent can clarify the order.</span></li>
</ul>
