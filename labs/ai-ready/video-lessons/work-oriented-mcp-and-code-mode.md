---
layout: course-lesson
title: "Stop Exposing Every API Method as an Agent Tool"
description: "Practical AI Engineer lesson on MCP design, code mode, tool composition, sandboxes. Source-based insights, SAP decisions and an exercise."
permalink: /labs/ai-ready/video-lessons/work-oriented-mcp-and-code-mode/
study_course: videos
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_reviewed: 2026-12-12
evidence_review_mode: selective_or_heuristic
review_method: "Agent page-level editorial review: Review task-oriented interfaces, sandbox isolation and deterministic composition; SAP interfaces are hypothetical. Original recordings and external product references were not independently rechecked; no live SAP or vendor experiment claimed."
search_intent: "design task oriented MCP tools and code mode for enterprise agents"
last_modified_at: 2026-12-17
hide_global_cta: true
tags: [ai, video-learning, architecture, sap, evaluation]
career_impact: mapped
career_skills: [ai-agents-mcp, ai-security, integration-ownership]
# ai-discovery-managed:start
structured_data:
  type: TechArticle
primary_topic: "ai-architecture"
ai_sidecar: "/ai/pages/labs--ai-ready--video-lessons--work-oriented-mcp-and-code-mode.json"
semantic_links:
  - type: "parent_context"
    title: "AI Engineering: Design, Test and Operate AI Agents"
    url: "/labs/ai-ready/video-lessons/"
  - type: "same_domain"
    title: "A Cheap Model Can Still Run an Expensive Agent"
    url: "/labs/ai-ready/video-lessons/agent-caching-task-economics/"
  - type: "same_domain"
    title: "Documentation for Humans and Agents: Small, Clear, Verifiable"
    url: "/labs/ai-ready/video-lessons/agent-first-documentation/"
  - type: "same_domain"
    title: "The Agent Was Fine. The Platform Failed."
    url: "/labs/ai-ready/video-lessons/agent-platform-beyond-model-harness/"
  - type: "same_domain"
    title: "How Do You Evaluate an AI Answer with No Single Right Answer?"
    url: "/labs/ai-ready/video-lessons/evaluating-answers-with-no-ground-truth/"
  - type: "same_domain"
    title: "One Changed Cell, One Defensible Decision"
    url: "/labs/ai-ready/video-lessons/evidence-for-every-data-cell/"
# ai-discovery-managed:end
---
# Stop Exposing Every API Method as an Agent Tool

**Give the agent a tool that answers a business question, not a tour of your APIs.** When the same checks are needed every time, put those checks in one tool. Save flexible investigation for the cases where the next step genuinely depends on what you find.

## The address that reached the monitor, not the warehouse

A customer corrects their delivery address from number forty-two to number twenty-four. Their online account shows the new number. The integration monitor shows that it accepted the update. But the warehouse record still shows forty-two. Support asks a reasonable question: did the change reach the warehouse?

If I give the model a list of raw customer and delivery endpoints, it may find the accepted message and finish there. That is an understandable move if the tools don't explain what acceptance means. What we actually need is evidence about three things: what the source currently says, what the message monitor knows and what the warehouse can confirm. A message can be accepted without its contents being applied to the record someone will use.

I'd build a read-only address check. It takes a customer or delivery reference and looks up those three observations. The service verifies that all three refer to the same delivery, not just to someone with the same name. It returns what each source says and when it was read. If the message was accepted and the warehouse still shows forty-two, the answer should say so plainly. If the warehouse lookup timed out, the result is different: we couldn't verify the destination. An empty field is not a sensible way to represent both cases.

## Write the contract before publishing the tool

Start with a normal function or a small web service. Give it typed inputs and results that distinguish a match, a mismatch and a result you couldn't verify. Record the source references and timestamps as part of the response. Then build three fixtures: the warehouse has the new address, the warehouse still has the old one, and the warehouse is unavailable. Add a fourth where the message belongs to another delivery. You can test the service without a model and check that it never reports success just because it found a message.

The tool runs under the permissions allowed for the person making the request. That decision belongs in the service, not in the model's prompt. The service should not return records the person cannot access, and I wouldn't add a resend or edit option to this tool. Support asked what happened. If an authorized person later needs to correct the address, that is a separate operation with its own rules.

If several agent clients need the same check, the Model Context Protocol, or MCP, can give them a common way to discover and call it. I'd expose the existing function through an MCP server rather than rewrite the checks there. The server can describe the input and what the result means. It does not turn an incomplete result into proof or grant a user access just because a client can see the tool name.

## Know when a fixed tool is too narrow

Now the same team brings two large exports. They don't know which columns match, and the useful comparisons might depend on what each file contains. This is where an agent could write a small program to inspect and compare the approved files. Run that code in a workspace with only the necessary files, restricted network access and a time limit. Have it save a compact result with enough examples for a person to verify. It doesn't need a credential that can update a warehouse record.

I would not build that workspace to answer one fixed address question. Equally, I wouldn't publish thirty separate file operations and force the model to make every comparison through them. Match the tool to the shape of the work. **If the checks stay the same, build them into the tool. If the investigation changes, give it a controlled place to run.** In both cases, start by defining the evidence the user needs.

---

**After listening**

<h2 id="speak-it-through">Speak it through</h2>

Close the article and take about a minute to answer aloud in English. An agent needs to verify an address change, then a different team asks it to compare two large files. Explain which task belongs in one read-only tool and where isolated code might be worth it.

<details>
<summary>What to listen for in your answer</summary>
<p>The address check has known steps: read the source, message and destination, and report an unverified destination when needed. File exploration may benefit from small programs in an isolated workspace with approved access. Neither job grants permission to change the address.</p>
</details>

**Tool design problem.** Raw methods let a model choose too much: which records to fetch, which fields to combine, and which credentials to use. For a repeated business task, first give it one narrow read-only tool that returns evidence an owner can check.

Abhi Arya (Reducto) describes a redesign in [Why We Deleted Our MCP Server and Rebuilt It](https://aietalks.com/talks/why-we-deleted-our-mcp-server-and-rebuilt-it). Mikyo King (Arize AI) looks at isolated execution in [Stop Giving Your Agent Tools. Give It a Sandbox](https://aietalks.com/talks/stop-giving-your-agent-tools-give-it-a-sandbox). One changes the tool interface; the other changes where and how work runs.

## Two engineering levers

| Lever | Solves | Doesn't solve |
| --- | --- | --- |
| **Task-oriented MCP** | The model sees domain workflows, state and validators rather than a raw endpoint catalog | Authorization, source truth and transaction semantics still belong to services |
| **Code mode + sandbox** | Dynamic tool discovery, sequential/parallel calls, filtering large outputs | Sandbox escape risk, secrets, resource budgets, unbounded external actions |
| **Plain direct API** | One stable operation with minimal orchestration | Complex multi-step business process without external coordination |
| **Deterministic workflow** | Known sequence, fixed validation and recovery | Adaptive exploration when next evidence is uncertain |

Reducto's redesign used fewer, more meaningful tools and a **state snapshot** tool so agents could inspect the pipeline rather than guess its current state. Code mode, in Arize's account, can cut token-heavy tool catalogs, but requires real isolation, permission controls and careful failure handling. Reported token/cost savings from one benchmark are not portable guarantees.

## SAP tool design: expose the job, not the transaction dump

Instead of twenty raw technical methods, consider these **conceptual** read-only tools:

~~~text
get_customer_consistency_snapshot(customer_ref)
  -> source and target values, observation times, missing evidence

explain_replication_status(business_object_ref)
  -> message IDs, processing states, owner, safe next checks

validate_order_readiness(order_ref)
  -> required inputs, documented gaps, no write operation
~~~

These are **design names, not released SAP APIs or transactions**. The real implementation may call approved OData APIs, integration-monitoring services or existing internal adapters. Its business contract must not imply that a successful message proves an updated customer record.

For the address check, name the source record, destination record and the time each was read. Return a different status when the destination is unavailable. Try a case in which the message was accepted but the warehouse record cannot be read. The result should say that the destination is unverified, not that the address arrived. This check is useful even without a model.

## When code mode is appropriate

Use an isolated code environment when the agent must transform large synthetic files, combine several read tools, extract field-level differences, or run deterministic validations. Keep the high-risk endpoints outside the agent's unrestricted code environment.

For example, a sandbox can compare two synthetic CSV exports and return only mismatched rows and counts. The agent need not read thousands of unchanged customers into its prompt.

A programming shell with broad credentials, filesystem access and unrestricted network egress is **not** safe merely because it is called a sandbox. Set file scopes, allowlisted destinations, time/memory budgets, separate identities, and full tool traces.

## 50-minute exercise: redesign a tool catalog

Take six synthetic operations: read source BP, read target BP, list message status, get trace, resend message, change field. Build a task-oriented interface for **diagnosis only**.

Then compare:
1. Six generic operations directly offered to an agent.
2. One read-only snapshot tool that composes four reads in deterministic code.
3. A sandbox script with only the four read functions.

Measure which produces the most accurate evidence, fewest model tokens, clear error states and smallest permission surface. **Do not add resend or change-field actions to the experimental agent.**

**Architect question:** When should a tool return a structured state snapshot rather than let the LLM query all underlying APIs individually?

**Takeaway:** Give the agent an operation it can name, evidence it can inspect, and no permission beyond the job.

Related: [Tools and MCP](/labs/ai-ready/tools-mcp/) · [Agent with Approval](/labs/ai-ready/labs/agent-approval/) · [Reducto transcript](https://aietalks.com/talks/why-we-deleted-our-mcp-server-and-rebuilt-it).

**Source boundary:** Tool redesign and sandbox benefits are speaker-reported. SAP tools and interface names above are synthetic architecture sketches.

*Agent-reviewed educational interpretation; all SAP scenarios are synthetic. Speaker reports are not independent findings.*

## Update log

<ul class="ai-lesson-log" role="list" aria-labelledby="update-log">
  <li><time datetime="2026-12-18">2026-12-18</time><span>Expanded the spoken lesson with an address verification tool, four test cases and a comparison with isolated code.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Explained when a normal tool interface is enough and when MCP can help. Added an English speaking exercise with a new decision to explain and a self-check.</span></li>
</ul>
