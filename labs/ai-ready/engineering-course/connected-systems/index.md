---
layout: default
title: "AI Engineering 04–06 — Connected Systems"
description: "Make AI work with evidence, typed tools and bounded decisions."
permalink: /labs/ai-ready/engineering-course/connected-systems/
status: needs_verification
verified: false
robots: noindex,follow
sitemap: false
last_modified_at: 2026-12-01
hide_global_cta: true
tags: [ai, engineering, learning, agents, evals]
career_impact: mapped
career_skills: [ai-retrieval, ai-agents-mcp, ai-evaluation]
---

[AI Ready](/labs/ai-ready/) / [AI Engineering Course](/labs/ai-ready/engineering-course/)

# Phase 2 — Connected systems

## 4. Context engineering and RAG

A support assistant confidently quotes an old rule. A larger model may still repeat the wrong rule if it receives the wrong evidence. Context engineering is the work of selecting, organizing and refreshing the information available to a model at a particular step.

Retrieval-augmented generation (RAG) finds relevant material and puts it into the generation context. It normally separates indexing, retrieval and answer generation. Text may be split into chunks with source IDs, dates and access metadata. Lexical retrieval uses term matching; vector retrieval uses embeddings to find semantically similar content; hybrid retrieval combines approaches. Reranking can improve candidate order. None of these stages guarantees that a citation supports the answer.

**Build.** Open lab.py. The small DOCS dictionary contains fictional policies; retrieve ranks them by shared words. It is a lexical toy, not a vector database. Run:

~~~python
from lab import retrieve, DOCS
for key in retrieve("missing source evidence"):
    print(key, DOCS[key])
~~~

Add six queries with expected source IDs. Compare top-one and top-three retrieval hit rates. Add a deliberately outdated policy and a conflicting current version. Implement a version filter before ranking. Keep access filtering outside the model.

**Experiment.** Ask a real model the same question with no evidence, with the correct policy and with a distracting policy. Record whether the answer is correct and grounded. If a local model is unavailable, test only retrieval; do not fabricate generation results.

**Transfer.** When a factual answer is wrong, test retrieval recall first, then ranking, then generation. If the correct evidence never enters the context, changing the model alone is unlikely to fix the underlying gap.

## 5. Tools, MCP and Skills

A model cannot know the current stock or master-data value from training alone. It can propose a typed operation. Your application checks the operation, executes an allowed function and returns the result. This is the tool-calling boundary.

MCP (Model Context Protocol) standardizes exchanges between an AI host, its client components and servers. A server can offer tools, resources and prompt templates. A host may connect to several servers. The transport can be local stdio or remote Streamable HTTP. MCP does not replace an ERP API, decide user permissions, or provide a complete agent runtime.

A skill is a reusable procedure packaged for an agent's environment. It can describe when to use a tool, how to interpret results, and what evidence to collect. A skill is not permission to run arbitrary code and its file format is not universal across hosts.

**Build.** Inspect execute in the starter. Define a contract for read_record: input business-partner ID, output source and target, explicit unavailable state. Write a test for an unknown ID and a rejected write. Use the [official MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk) and its current getting-started example to wrap the read function in a local server. Pin the SDK version and follow its matching documentation. Use the Inspector or a supported host to list and call the read-only tool. No real SAP connector is needed. Do not expose a shell or filesystem tool to solve this exercise.

Create a small skill file describing the permitted job, evidence requirements, and stop condition. Compare with and without the skill using the same eval cases. Record whether the host actually discovers and follows it.

**Check.** Does a successful MCP call mean the answer is correct? No. It proves a protocol-level exchange succeeded; business meaning, authorization and verification still belong to the surrounding application.

## 6. Agent loops and orchestration

You know how to verify a tax class. Do you need an autonomous agent? If the steps are always read source, read target, compare, and return, a workflow is simpler. Use a bounded agent when the next useful action depends on information discovered during the task.

A minimal tool loop asks a model what to do, validates the selected operation, executes it, appends the result, and either continues or stops. State includes the request, evidence collected, allowed operations, budget and final status. A router selects a path; an orchestrator coordinates work; a worker has a narrower responsibility. More workers introduce coordination, duplicated context and failure modes.

**Build.** Extend the starter with a separate synthetic loop. Begin with a scripted planner; replace it with a real model only after the loop is tested.

~~~python
for step in range(3):
    action = planner(state)
    if action["name"] == "finish":
        break
    result = execute(action["name"], action["bp"])
    state["evidence"].append(result)
else:
    state["status"] = "BUDGET_EXHAUSTED"
~~~

This is a teaching fragment: define planner and state, validate action types and IDs, and verify that finish is accepted only when required evidence exists. A maximum iteration count is not a complete wall-clock or spend budget. Add timeouts and explicit error states. The original starter is a fixed workflow, not an autonomous agent.

**Experiment.** Inject a planner that repeats the same read. Show that the loop stops after three steps. Inject an unknown tool and verify rejection before execution. Compare the fixed workflow and adaptive loop on the same cases and record tool calls and elapsed time.

**Exit test.** Design a read-only SAP incident investigation with three allowed tools. Explain the condition that justifies adaptive planning rather than a fixed workflow, and why adding a second agent would or would not help.

### Read more

- [Data and RAG](/labs/ai-ready/data-rag/)
- [Tools and MCP](/labs/ai-ready/tools-mcp/)
- [Agent architecture](/labs/ai-ready/agent-architecture/)
- [MCP architecture overview](https://modelcontextprotocol.io/docs/learn/architecture) — protocol roles and scope.
- [Building effective agents](https://www.anthropic.com/research/building-effective-agents) — workflow and agent patterns.

[Previous](../foundations/) · [Course home](../) · [Next: reliable systems](../reliable-systems/)
