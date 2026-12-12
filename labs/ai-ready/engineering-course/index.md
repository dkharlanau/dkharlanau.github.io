---
layout: default
title: "AI Engineering — From First Principles to Production"
description: "Build a read-only ERP migration assistant in Python. Test retrieval, MCP, agent recovery and release decisions in a twelve-week AI engineering course."
permalink: /labs/ai-ready/engineering-course/
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_reviewed: 2026-12-10
evidence_review_mode: owner_review_and_agent_sample
last_modified_at: 2026-12-12
study_course: engineering
hide_global_cta: true
tags: [ai, engineering, learning, agents, evals]
career_impact: mapped
career_skills: [ai-readiness, ai-agents-mcp, ai-evaluation]
# ai-discovery-managed:start
structured_data:
  type: TechArticle
primary_topic: "ai-architecture"
ai_sidecar: "/ai/pages/labs--ai-ready--engineering-course.json"
search_intent: "practical AI engineering course from model fundamentals to deployment"
semantic_links:
  - type: "parent_context"
    title: "AI engineering and architecture"
    url: "/labs/ai-ready/"
  - type: "related_topic"
    title: "AI Agent for SAP Support"
    url: "/atlas/ai-operations/ai-agent-for-sap-support/"
  - type: "deep_dive"
    title: "AI Engineering 04–06 — Connected Systems"
    url: "/labs/ai-ready/engineering-course/connected-systems/"
  - type: "deep_dive"
    title: "AI Engineering 01–03 — Foundations"
    url: "/labs/ai-ready/engineering-course/foundations/"
  - type: "deep_dive"
    title: "AI Engineering 10–12 — Production and Capstone"
    url: "/labs/ai-ready/engineering-course/production/"
  - type: "deep_dive"
    title: "AI Engineering 07–09 — Reliable Systems"
    url: "/labs/ai-ready/engineering-course/reliable-systems/"
# ai-discovery-managed:end
---
[AI Ready](/labs/ai-ready/) / [AI Engineering Course](/labs/ai-ready/engineering-course/)

# AI Engineering — From First Principles to Production
{: #ai-engineering-from-first-principles-to-production}

A migration lead asks for the list of business partners to reload. Your assistant returns 18 mismatches. Six came from a target system that stopped answering halfway through the run. How many records would you send back?

I would hold the list. The problem starts with treating a failed read as a fact about a partner. Twelve is a useful lead. I still need to see which keys we compared, at what time and under whose access. Those are the questions we will turn into executable checks.

You will build a read-only assistant for fictional business partners. Start with Python and a terminal. You can do the core exercises without a model or an API key. The optional model experiments give you a way to measure what a model actually adds.

**12 weeks · suggested 4–6 hours per week · self-paced · English B2.** Basic Python is enough to begin.

[Download the offline exercises (ZIP)](/assets/downloads/ai-engineering-offline.zip) · [Run the checks](#reproduce-the-course-before-changing-it) · [Start with two missing values](/labs/ai-ready/engineering-course/foundations/)

## One system, twelve decisions

Keep two columns in your notes. In the first, write what the application can prove from authorized reads. In the second, write what the model proposed. By week twelve you should be able to reject a fluent explanation and still keep a valid business finding.

| Phase | Study and build | Evidence of learning |
| --- | --- | --- |
| [01 — Foundations](/labs/ai-ready/engineering-course/foundations/) | 1. Inference; 2. First application; 3. Evals | Run the lab, observe real model output if available, build a test report |
| [02 — Connected systems](/labs/ai-ready/engineering-course/connected-systems/) | 4. RAG and context; 5. MCP and skills; 6. Agent loops | Retrieval tests, a narrow tool interface, bounded execution |
| [03 — Reliable systems](/labs/ai-ready/engineering-course/reliable-systems/) | 7. Harness; 8. Security; 9. Inference engineering | Recovery test, negative authorization test, local measurement |
| [04 — Production and architecture](/labs/ai-ready/engineering-course/production/) | 10. LLMOps; 11. Enterprise architecture; 12. Capstone | Release gate, architecture decision and a reproducible demonstration |

## Start today

Use the extracted folder or download [lab.py](./lab.py) alone. Run this first example with Python 3.10 or later. It uses scripted responses.

~~~bash
python3 lab.py --self-test
python3 lab.py --mode baseline --gate
python3 lab.py --gate
~~~

The middle command should exit with code 1. Run the commands individually. Compare C04 across the two reports and find the evidence for the target value. Which answer would cause a bad reload?

For module 2, run `python3 application.py --self-test` in the same folder. The [application](./application.py) uses a loopback HTTP server to test what crosses the response boundary.

<details>
<summary>Optional experiments with a model or an MCP client</summary>
<p>With a trusted local Ollama installation, run <code>ollama list</code> and substitute an installed name in <code>python3 lab.py --ollama YOUR_INSTALLED_MODEL --gate</code>. Use fictional data. This adapter has not been verified with a live model.</p>
<ul>
  <li>The <a href="./foundations/#162-optional-deep-dive-watch-a-pretrained-model-reuse-its-kv-cache">pretrained CPU experiment</a> examines reuse of a prompt prefix.</li>
  <li>In a separate <a href="./foundations/#244-optional-experiment-a-closed-stream-is-not-a-cancelled-model">loopback experiment</a> the client closed after one ID. The server generated three. The client could not establish terminal usage.</li>
  <li>In the <a href="./foundations/#38-optional-experiment-valid-output-wrong-business-decision">paired diagnostic</a>, clearer instructions fixed the format. Four of six business decisions were still wrong.</li>
  <li><a href="/labs/ai-ready/engineering-course/connected-systems/">Module 5</a> covers local stdio interoperability with the Python MCP SDK. Remote identity, full protocol conformance and an SAP integration remain outside that test.</li>
</ul>
</details>

## Reproduce the course before changing it

Extract the [offline exercises](/assets/downloads/ai-engineering-offline.zip). Open the `ai-engineering` directory. The core runner uses 22 input files. Five additional files support the phase exercises. Review the [source](https://github.com/dkharlanau/dkharlanau.github.io/tree/main/labs/ai-ready/engineering-course) before running local processes. The HTTP fixtures need loopback access.

~~~bash
python3 check_course.py --self-test
python3 check_course.py --timeout 60 > course-report.json
~~~

The 12 December 2026 offline run on Python 3.12.14 passed **14 checker self-tests and 44 core checks**. Twelve checks expect a program to exit with code 1. Open the report before celebrating a green gate.

Try `python3 lab.py --mode baseline --gate`. The weak mock gets two of eight cases right. The course checker expects that rejection and checks the report fields too. A crashed script can return the same exit code. It cannot supply the expected evidence.

Try the opposite mistake. A capstone report declares 20 results and supplies 21 rows. A reviewer who inspects only positions 1 to 20 can approve a report containing a surprise. Find `ArrayLength(20)` in [check_course.py](./check_course.py). In a disposable copy remove the length check from `observed_fields`, predict which self-test will fail and run it again.

The runner records file hashes and compares them after execution. The timeout applies per subprocess. The checks exercise known fixtures. They cannot establish model quality, authenticate a report or certify a deployment. The three additional phase experiments run separately. Optional model and SDK exercises have their own setup in the lessons.

## How to learn

Each module starts with a failure, explains the smallest useful mental model, then asks you to change one thing and observe the result. Keep a lab journal with the hypothesis, input and version, result, failure, decision and next experiment. Do not let a coding agent do every exercise for you: predict the result first, inspect what it changes, and explain the outcome without reading the code.

Use these self-assessment levels: **Not started → Can explain → Can implement → Can test → Can defend.** A lesson is complete only when you can transfer the idea to a changed scenario. Keep your progress in your own journal; the static website does not yet store course progress.

## Where this course fits

Use the existing [architecture map](/labs/ai-ready/#architecture-map) as the reference library. The [video curriculum](/labs/ai-ready/video-lessons/) adds current talks and alternative designs; it is not a prerequisite. The existing [Business AI glossary](/labs/business-ai/glossary/) helps with enterprise vocabulary. The course adds a connected sequence of experiments rather than copying those pages.

[Start module 1 →](/labs/ai-ready/engineering-course/foundations/)

**Status:** a working educational course. Its examples and limitations are described in each module. It is independent material, not SAP or vendor certification.
