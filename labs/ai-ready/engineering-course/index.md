---
layout: default
title: "AI Engineering — From First Principles to Production"
description: "A twelve-week practical course: model inference, application code, evaluation, retrieval, MCP, agents, harnesses and enterprise AI."
permalink: /labs/ai-ready/engineering-course/
status: needs_verification
verified: false
robots: noindex,follow
sitemap: false
last_modified_at: 2026-12-01
hide_global_cta: true
tags: [ai, engineering, learning, agents, evals]
career_impact: mapped
career_skills: [ai-readiness, ai-agents-mcp, ai-evaluation]
---

[AI Ready](/labs/ai-ready/) / [AI Engineering Course](/labs/ai-ready/engineering-course/)

# AI Engineering: From First Principles to Production

You can ask a coding agent to build a tool. But can you explain why the tool fails, find the responsible layer, and prove that your next version is better? That is the difference between using AI and engineering with AI.

This course is for software practitioners and enterprise consultants who want to move beyond demos. You do not need a machine-learning degree. You need basic Python, a terminal, curiosity, and a willingness to measure what you build.

**12 weeks · suggested 4–6 hours per week · self-paced · English B2.** These are planning estimates, not a certification.

## One system, twelve decisions

We build a read-only migration triage assistant for fictional business partners. It receives a request, looks up evidence, identifies whether data match, differ or cannot be checked, and prepares a decision for a reviewer. The source records, policies and errors are invented. No SAP connection or customer data is needed.

The model is never the authority for exact values, permissions or production changes. We first use a deterministic baseline and then decide where a real model adds value.

| Phase | Study and build | Evidence of learning |
| --- | --- | --- |
| [01 — Foundations](./foundations/) | 1. Inference; 2. First application; 3. Evals | Run the lab, observe real model output if available, build a test report |
| [02 — Connected systems](./connected-systems/) | 4. RAG and context; 5. MCP and skills; 6. Agent loops | Retrieval tests, a narrow tool interface, bounded execution |
| [03 — Reliable systems](./reliable-systems/) | 7. Harness; 8. Security; 9. Inference engineering | Recovery test, negative authorization test, local measurement |
| [04 — Production and architecture](./production/) | 10. LLMOps; 11. Enterprise architecture; 12. Capstone | Release gate, architecture decision and a reproducible demonstration |

## Start today

Download or clone the course source after it is integrated into the site. The runnable [Python starter](./lab.py) uses only Python 3.10+ and the standard library. It deliberately includes a weak mock and an evidence-aware mock. Neither represents an actual model. The optional Ollama adapter makes real local inference possible; it is not required for the first exercise.

From the directory containing the file:

~~~bash
python lab.py --self-test
python lab.py --mode baseline
python lab.py --gate
~~~

A reference offline run passes seven assertions. The weak mock passes two of eight cases and fails the gate; the evidence-aware mock passes eight. These are designed teaching results, not a benchmark or proof of production reliability.

For module 2, also download [application.py](./application.py) alongside lab.py. Run python application.py --self-test to test the strict response boundary against a scripted loopback HTTP server. When you have a locally installed model, use its exact name from your local runtime:

~~~bash
ollama list
python lab.py --ollama YOUR_INSTALLED_MODEL --gate
~~~

The adapter calls localhost. Use a trusted local model, not a cloud model or a client dataset. No real inference run has been measured in this course draft. The MCP server and advanced runtime features are implementation exercises, not prebuilt integrations.

## How to learn

Each module starts with a failure, explains the smallest useful mental model, then asks you to change one thing and observe the result. Keep a lab journal with the hypothesis, input and version, result, failure, decision and next experiment. Do not let a coding agent do every exercise for you: predict the result first, inspect what it changes, and explain the outcome without reading the code.

Use these self-assessment levels: **Not started → Can explain → Can implement → Can test → Can defend.** A lesson is complete only when you can transfer the idea to a changed scenario. Keep your progress in your own journal; the static website does not yet store course progress.

## Where this course fits

Use the existing [architecture map](/labs/ai-ready/#architecture-map) as the reference library. The [video curriculum](/labs/ai-ready/video-lessons/) adds current talks and alternative designs; it is not a prerequisite. The existing [Business AI glossary](/labs/business-ai/glossary/) helps with enterprise vocabulary. The course adds a connected sequence of experiments rather than copying those pages.

[Start module 1 →](./foundations/)

**Status:** working course draft. Public indexing and claims of human review remain disabled. The course is independent educational material, not SAP or vendor certification.
