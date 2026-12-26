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
last_modified_at: 2026-12-24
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

You're asked to build an AI assistant for a warehouse. The team has access to a language model, and someone suggests putting several agents together. One could look at orders, one could check inventory, and a third could put everything into a nice response.

Before I draw that architecture, I'd like to know one thing. What does the person in the warehouse actually need to decide?

Let's follow one small request through two different designs. I want to show where a language model can help, what an agent application actually does, and why some of the most important decisions belong in ordinary software.

## Ten filters on the shelf

Picture a packing station. Maya works there, and she has an order for ten filters. She can see ten filters on the shelf. She could take a box and start packing.

But the colleague next to her is preparing another order. Those same filters might already be reserved for that customer. In a business system, the physical quantity and the quantity assigned to a particular order are separate pieces of information. A reservation is a record of the second quantity.

So what Maya really needs is a check for her own order. We'll call it A one oh one.

For this example, let's agree on a simple packing rule. The system checks how many filters the order needs and how many are reserved for that order. If the reservation covers the required quantity, the check passes. If it doesn't, Maya has to hold the order for now.

There is a third situation. The reservation service might be down. We can't establish the quantity at all. It would be quite misleading to display zero. Zero would tell Maya that the system checked and found nothing reserved. An unavailable check tells her that the system didn't find out.

Imagine the next conversation on the warehouse floor. In the first case, Maya can speak to the person who allocates stock. In the second, the technical team needs to investigate the service. If our assistant gives her the same response in both cases, it sends her to the wrong colleague.

That's already a useful design decision. We have three outcomes: ready to pack, hold, and check unavailable. And we know what each one means before we choose any AI technology.

## Start with the order form

How would you implement this if you didn't have a language model?

I would begin with the existing order screen. Maya opens order A one oh one. We add a Check Packing button, so the application already knows which order to check.

Behind the button is a small service. The service reads the order and its reservation, verifies that the information belongs to the same order, and compares the quantities. With a real warehouse, it would also have to check the warehouse, the unit of measure and the freshness of the records. It sends back a status together with the data it used.

That is a workflow. The steps are known before the request arrives, and we can express the packing rule in a function. There are plenty of ways to implement such a workflow; for the practice exercise that accompanies this episode, I chose plain Python. There is no need for a model account. The local records stand in for the information a production service would need.

One benefit of this approach becomes clear when a second application wants the same answer. Perhaps another employee scans a label instead of using the order screen. I wouldn't copy the calculation into the scanner application. I would let it use the same service, once the order has been identified and access has been checked.

The business rule has a home. When it changes, we know which function to update and which tests to run.

## What would the agent do here?

Now let's make the request a little less predictable.

Instead of opening an order, Maya starts a chat. She writes, "Can I pack the filters from yesterday?"

The program still has a good packing check, but this time we have a problem getting the order number. There might be several orders that match that description. A search form could help Maya choose one from a list. Or, if people often express their requests in different ways, we could use a language model to help with the conversation.

A large language model, usually called an LLM, receives a message and produces a response based on its training and the context we give it. If Maya hasn't identified an order, a useful response could be a follow-up question. The model should never treat its best guess as confirmation.

Suppose Maya replies with A one oh one. I would have the application keep that confirmed reference as part of the task. Then the application can send the model a description of the operation it is allowed to request. It says, in effect, "Here is a packing check. It needs an order number."

This is called tool calling. It helps to think of a model's tool request as a submitted form. The model fills out the name of the operation and its input. The application reads those fields. Before it does anything else, it checks that the operation is permitted, that the input is valid, and that the requested order is the one Maya confirmed.

The piece of software making these checks is often called a dispatcher. In this design it belongs to the harness, which is the code that connects the model to the rest of the application and controls how requests, actions and results are handled.

Here's a small experiment worth thinking through. What if the model asks for another order, A one oh two, even though Maya confirmed A one oh one? The dispatcher should stop that request. And confirming an order number isn't the same as receiving permission to access it. The service needs a separate access check based on Maya's actual identity.

Only after those checks pass does the ordinary packing function run. It retrieves the records and sends the official result back to the application. We can give the result to the language model if we want it to explain the outcome. The application still owns the official status.

At this point we have an agent application with a very limited job. It can help Maya identify the order, call the approved function and explain the response. It can't release the order or move stock.

## What I'd check before calling it useful

I'd test the function before I connect a model. First, give it the order with ten reserved filters. Then give it one with a confirmed reservation of zero, and one whose reservation information is unavailable. The three results should be distinct. Next, simulate the model submitting the wrong order number or requesting an operation that isn't allowed. The dispatcher should refuse both requests. The practice file on my site lets you try these cases without a real warehouse or an LLM.

After that, we have a separate question to investigate with real users and a model: does the conversation actually help? If people normally scan an order label, an assistant may be slower than the screen they have now. But if they spend a lot of time working out which case or record somebody meant, language understanding could make a real difference. I'd compare both paths on the same set of requests, including unclear ones, and look at how often the person reaches the correct confirmed order without extra work.

Only then would I consider another agent. Imagine the assistant finds that the reservation is unavailable. A separate specialist might make sense if diagnosing the failed service is a task with different data, permissions and investigative steps. That would be a new responsibility, not a second opinion on the number ten.

Let me take you back to the packing station. Maya didn't ask us to demonstrate an agent framework. She needed to know whether she could start packing. With the correct order and reliable records, ordinary software can answer her. If it isn't clear which order she means, we can add a model to help the application understand her request. We keep the rule and the evidence in the service, where we can inspect them and test them independently.

So here's the principle I'd take into an architecture meeting: use a model where the request requires interpretation, and keep an established business rule in code. Start with the decision the person needs, then design the smallest system that can support it reliably.

If you want to put that idea into practice, the lesson on my website has a short Python exercise with both interfaces. Try it, and see if you can explain the difference between the workflow and the agent without referring to the diagram.

In the next episode, we'll look at a harder problem: a tool call appears to fail, but its action may already have happened. How do we hand over that work without doing it twice?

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
  <li><time datetime="2026-12-24">2026-12-24</time><span>Reworked the read-aloud narrative for the solo episode; retained the practical lesson and stable URL. <a href="https://github.com/dkharlanau/dkharlanau.github.io/pull/740">Publication record</a>.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Stated the outcome first and traced one order through the form and chat, including the model, dispatcher, tool and visible result.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Expanded the read-aloud lesson into a full walkthrough of the packing rule, workflow, agent, harness and tests. Fixed the two command flags for copying.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Added an English speaking exercise with a new decision to explain and a self-check.</span></li>
  <li><time datetime="2026-12-17">2026-12-17</time><span>Reworked the packing case to show where a fixed workflow is enough and where an agent can clarify the order.</span></li>
</ul>
