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
last_modified_at: 2026-12-30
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

The first principle of AI engineering is to separate interpretation from execution. A language model can help us understand a request or find the next useful step. The application must still control what is allowed to happen, use reliable business data and verify the result.

This distinction gives us a practical way to decide when to build an AI agent and when a simpler solution is enough. Before selecting a model or an agent framework, establish what the system has to achieve, which parts require judgment, and which parts already follow established rules.

Think about a familiar application that submits a purchase order. The application knows which fields are mandatory, who can approve the order and which system owns the document. It does not need a language model to enforce those rules. However, if someone describes a purchasing problem in natural language without specifying a document number, the system needs to interpret the request. These are different kinds of work, even though they belong to the same business process.

Let's start with the components. An LLM, or large language model, is a model that processes a sequence of tokens and generates a response. Tokens are pieces of text represented as numbers. The model can recognize patterns in language, suggest a classification or propose an action. Its response depends on its training and the information we give it. It does not automatically know the current stock level, the status of a purchase order or what the person asking the question is permitted to see.

A tool is a capability that code makes available to the system. It can be a small Python function or a connection to a business API, a database or a search service. A tool can return information that the model does not have. Some tools can also change the outside world. Reading an order and releasing an order are two very different capabilities, and they should not have the same access rules.

A workflow is an arrangement of steps that the application defines in advance. For example, receive a document number, read the document, validate its status and show the result. The steps may include a model call, but the application determines the route. A workflow can contain conditions and alternative paths. It does not have to be one straight line.

An agent has more flexibility: the model can propose subsequent actions based on earlier results. It might ask a question, search for a record, inspect its status and decide which additional read would help. The system still defines the permitted capabilities and when to stop. An agent is not a model acting independently of the application. It is a way of organizing a system around a model that can influence the next step.

The code that coordinates the model, the tools, the task state and the limits is often called an agent harness. It is useful to distinguish the harness from the model itself. If we replace the model tomorrow, the rules for approving a tool call, measuring a deadline and accepting a result should not disappear with it. Those rules belong to the application.

With these components in mind, we can design something real. We will compare three approaches to the same business decision: an ordinary workflow, a workflow with a language interface, and an agent that can investigate a less predictable request. The important difference is not how many agents we can draw. It is how much control the application should give the model, and why.

## Ten filters on the shelf

A warehouse employee needs to pack an order for ten filters. Ten filters are visible on the shelf. Would you say the order is ready?

We need one more fact. The filters may already be allocated to another order. Physical stock tells us how many items are present. A reservation or allocation tells us how much stock has been assigned to a particular purpose. In a real warehouse, the precise meaning of these quantities depends on the process and inventory system. For this lesson, we define a simple readiness rule: compare the required quantity with the quantity reserved for this specific order.

Give the order a reference, A one oh one. It requires ten filters. If ten are reserved for it, the check passes. If four are reserved, six are missing. The order must wait. This is ordinary arithmetic based on a business rule, not a judgment that we should ask a model to invent.

Now consider another possible result. The service which provides the reservations stops responding. We don't know the reserved quantity. A zero would be a very specific observation: we checked and found nothing assigned. Unknown means that we could not establish the value.

Why does that matter? A confirmed shortage calls for a discussion with the person who allocates stock. An unavailable check calls for an investigation into the source of the missing information. If our system treats the two outcomes as identical, the warehouse receives the wrong advice.

We now have a decision that is precise enough to implement. There are three possible outcomes: ready, hold, and check unavailable. Each outcome comes with a different reason and potentially a different next step. Notice that this decision has been defined before introducing any AI component.

## Start with the order form

The simplest implementation starts from an existing order screen. A button says Check Packing. The reference of the open order is already known; the system does not need to interpret a sentence to discover it. A service reads the required quantity and the corresponding reservation, checks the data, then applies the rule we just defined.

In the practice example, that service is a Python function. It receives the order identifier and returns a structured result containing the status, the quantities if available and references to the evidence. It is a read-only check. It cannot change the reservation, release an order or authorize a shipment. A connected implementation would use the actual order and warehouse services and confirm that the records have compatible units, location, identity and freshness. The exact rules would be agreed with the business owner.

Put the comparison in one function rather than copying it into every interface. A scanner can use that function. A support dashboard can use it. An AI assistant can use it too. When the rule changes, we have one place to make the change and one set of tests which defines the expected behavior.

This is our workflow. We can explain the execution path without mentioning an LLM: identify, read, validate, decide, return. A model is unnecessary for that part of the task.

A practical question to ask at any architecture review is whether the solution would remain useful if we removed the model. Here, the answer is yes. That tells us we have created a reusable service instead of hiding a business rule in an AI prompt.

## What would the agent do here?

Now change the way the request arrives. Rather than opening a specific order, a user types, "Can I pack the filters from yesterday?"

The business rule has not changed. We still need a confirmed order and the relevant reservation. But we do not know which order the user means. There may be several reasonable interpretations.

One possibility is a conventional search form. The user selects the right record, and the existing workflow runs. If people usually know the order number, I would probably keep that design. It is predictable, quick and easy to support.

A language interface becomes useful when the input is less predictable. The model can help interpret the words, formulate a search or ask a clarifying question. Once the user confirms the order, the application knows which record the task concerns. The confirmed reference belongs in the application's state; the model should not be able to replace that reference with a different one in its response.

Let's look at the connection between the model and the actual tool. We describe the packing check to the LLM by providing its name, purpose and expected input. For example, it accepts an order identifier. This is a tool definition. If the model needs the result, it can return a structured request naming that tool and supplying the identifier. That request is not evidence that the function has been executed.

The harness receives the request. Its dispatcher, the part of the code responsible for directing a request to the appropriate function, checks that the tool is allowed for this task and that the input matches the expected structure. It compares the requested order with the confirmed reference and checks access using trusted identity information. Only then can it invoke the function.

Why do we need those checks if the model has been instructed to use the correct order? Because an instruction describes the behavior we want. It does not enforce authorization. A model can give us a perfectly formatted request for the wrong order. Even the correct order reference does not prove that the person has permission to view it. The application needs independent checks.

The tool returns its result to the harness. If the result is valid, the application can display the official status directly. It may supply the same evidence to an LLM for an explanation in natural language. For example, we know that an order needs ten filters and four are reserved. The explanation can help the employee understand why packing must wait, but the authoritative status remains the one calculated by the service.

What makes this different from a workflow with an LLM step? In a fixed design the application always follows a defined sequence. In a more flexible agent design, the model can request another permitted read if it needs information, or return a question if it cannot identify the order. The harness must limit that freedom. Define a maximum amount of work, a time limit, the permitted operations and the conditions which mean the task is complete. If the agent reaches a limit without enough evidence, the correct result may still be unknown.

We could implement these interfaces with Python and the chosen model's tool-calling API. If several applications need access to the same tools, a technology like the Model Context Protocol, or MCP, can provide a common interface for discovering and invoking them. It does not replace the business service or remove the need for access control. An orchestration framework may be useful when the application needs to pause, resume or manage complex execution state. None of these technologies is a prerequisite for our first read-only service.

At this point, we have two important boundaries. The model interprets a request and can propose a next action. The harness controls that action and the service establishes the business result.

## What I'd check before calling it useful

I would build and test the service first. Test the exact quantity, a genuine shortage, zero reserved stock and missing reservation data. These cases establish the meaning of the result without a model account.

Next, test the dispatcher with prepared inputs. Provide the correct order reference, another valid order reference and a tool name that is not allowed. The expected behavior should be clear from the application's rules. You can test those boundaries without measuring the quality of a language model.

Then connect a model in a test environment. Evaluate whether it identifies an order from realistic questions, asks for clarification when there are several candidates, and explains the verified result accurately. That is a separate evaluation of the model, not a substitute for testing the function. Measure whether the language interface improves the time and effort required to reach a usable decision, compared with the existing form or search.

Only when a distinct responsibility becomes visible would I introduce another agent. If the reservation source is unavailable, diagnosing the failed integration may involve checking the status of a service, reading an authorized trace and comparing observations. That is a different task. It has different tools, access restrictions and success criteria. An agent that helps investigate an integration failure might be justified there. A second agent repeating the same stock comparison would not solve the missing information.

There is a useful way to remember the architecture. Ask three questions: what needs interpretation, what must be executed, and what establishes that the result is correct? For our warehouse decision, the model can interpret the language, the harness executes a permitted tool request, and the service calculates the status from reliable records. If we cannot explain those responsibilities separately, adding another agent will probably make the design harder to understand.

Start with the simplest system that can support the decision. Add an LLM when language interpretation creates value. Give it more freedom only when the task genuinely needs a flexible sequence of actions. Keep the rules and evidence in components we can inspect, test and change. This principle will still be useful when today's models and frameworks have been replaced.

The practical part follows the same design using Python and prepared records. In the next lesson, we will look at what happens when a permitted action has already left our application but the reply fails to arrive.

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

**Engineering references:** [Building effective agents](https://www.anthropic.com/research/building-effective-agents) discusses the workflow and agent distinction; [function calling](https://developers.openai.com/api/docs/guides/function-calling) documents one provider’s tool interface. The lesson uses its own prepared packing rule and does not assume a specific provider.

**Course source:** [Fuad Ali, “We Kept Rebuilding Our AI Agent. Here’s What Survived” (AI Engineer)](https://www.youtube.com/watch?v=YIhvrvHtonk). The packing case is a practice exercise.

**Next lesson:** [How to hand work from one agent to another](/labs/ai-ready/video-lessons/safe-multi-agent-handoffs/).

## Update log

<ul class="ai-lesson-log" role="list" aria-labelledby="update-log">
  <li><time datetime="2026-12-30">2026-12-30</time><span>Rebuilt the spoken narrative around the engineering principle, then the components and practical decision; retained the existing diagram and executable lab.</span></li>
  <li><time datetime="2026-12-24">2026-12-24</time><span>Reworked the read-aloud narrative for the solo episode; retained the practical lesson and stable URL. <a href="https://github.com/dkharlanau/dkharlanau.github.io/pull/740">Publication record</a>.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Stated the outcome first and traced one order through the form and chat, including the model, dispatcher, tool and visible result.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Expanded the read-aloud lesson into a full walkthrough of the packing rule, workflow, agent, harness and tests. Fixed the two command flags for copying.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Added an English speaking exercise with a new decision to explain and a self-check.</span></li>
  <li><time datetime="2026-12-17">2026-12-17</time><span>Reworked the packing case to show where a fixed workflow is enough and where an agent can clarify the order.</span></li>
</ul>
