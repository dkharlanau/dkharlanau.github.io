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

**Give the agent a tool for the job the user needs done.** Keep the steps that must happen in a fixed order inside the tool, where you can test them together.

Here’s a question that sounds easy: did a customer’s new address reach the warehouse? The message monitor says the update was accepted. The warehouse still shows the old street. Both screens may be right. The monitor is talking about the message. The warehouse is showing the record people will actually use.

I could let the agent search through every customer operation and work out which ones to call. But if we always need the same three things, I’d put them in one read-only check: the source address, the message record, and the destination address. The check should show when each was read. If it cannot read the warehouse record, it should say that the destination is unverified. I wouldn’t give this tool the ability to resend the message or change the address. The user asked what happened, and that’s the scope I’d build for.

Now suppose people also bring two large files and ask which rows disagree. The best next step might depend on what the files contain. An agent running a small program in an isolated workspace can help with that kind of work. It still needs a narrow set of approved actions. For a single known lookup, all of that machinery buys very little.

Ask yourself what must always be true of a useful answer to the user's question. Put those checks in the tool. Let the agent choose how to investigate only where the work really changes from one case to the next.

If this check must work with several agent clients, I'd consider the Model Context Protocol as a way to publish the same tool interface. For one application, a normal function or a small web service may be enough. In either case, define which user the service is acting for and what counts as a usable answer. The protocol doesn't settle those questions for you.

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
  <li><time datetime="2026-12-18">2026-12-18</time><span>Explained when a normal tool interface is enough and when MCP can help. Added an English speaking exercise with a new decision to explain and a self-check.</span></li>
</ul>
