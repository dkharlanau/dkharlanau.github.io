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

The adapter calls localhost. Use a trusted local model, not a cloud model or a client dataset. No real inference run has been measured in this course draft. Module 5 includes a partial MCP stdio implementation and a real two-process protocol exercise, not a production SDK integration. Live model, SAP and remote MCP integration remain untested.

## Reproduce the course before changing it

When you have all the course Python files and eval_cases.json in one directory from the same revision, use [check_course.py](./check_course.py). No API key or package installation is needed. On macOS use python3; on Windows PowerShell use py -3 if python is not available.

~~~bash
python check_course.py --self-test
python check_course.py > course-report.json
~~~

The first command tests the checker itself. The second runs 38 planned checks across 17 teaching scripts, including the independent report reviewer and the full observed capstone. Its target is 38/38 and exit code 0 (echo $? in a macOS shell, $LASTEXITCODE in PowerShell). On 1 December 2026, Python 3.13.5 passed all twelve checker self-tests and all five new observed-capstone CLI checks in separate runs. Earlier partial runs covered the small observer and independent reviewer. The complete 38-check suite is still pending: the full checkout was unavailable.

The full capstone observer runs one mode per subprocess, not all three modes in one long self-test. For a slower machine, use `python check_course.py --timeout 60`; the timeout applies to each checker subprocess, not the whole course. The three observed-mode checks were executed with this 60-second limit, and two negative single-case checks with 30 seconds. This is a reproducibility setting, not a latency target. See [Python 3.13 subprocess](https://docs.python.org/3.13/library/subprocess.html#subprocess.run) (checked 1 December 2026).

In the new regression checks, `rows.15.events` identifies the expected event list for case H06. The checker tests every expected case identity, gate, error list, read order, authorization decision and upstream result (including 404, 403 and the simulated transport failure). A gateway can allow a read while the upstream source rejects it. Do not confuse a gateway authorization decision with the upstream response. A correct overall count is not enough: changing one expected upstream status from 403 to 200 must produce WITNESS_MISMATCH. Try this first in a disposable copy of OBSERVED_RESULTS, then restore the value. The new indexed witness tests actually reject a changed result and a string in place of an integer.

The checks are fixed to the current public fixture order; they are not a generic audit of arbitrary JSON reports. They check the expected row positions and the reported total but do not independently reject an extra trailing row. The controller is not a separately authenticated observer or a security sandbox.

A failed release candidate is only a successful test when both the expected exit code and the expected report fields agree. A crash with exit code 1 is not evidence of a working gate. The checker records file hashes and checks that inputs did not change during execution. Missing files, changed inputs, timeouts and unexpected outputs prevent a successful course report.

For the observer, the gate checks the actual event sequence, failure reason, case, mode and child exit. A denied read attempt and a crash are different failures, even when both controller exits are 1. A JSON report with two gate keys, a non-finite number, or an event sequence number of true instead of 1 is not acceptable evidence. Python's default JSON decoder accepts some ambiguous or non-standard inputs; our local report contract rejects them. See the [Python 3.13 JSON interoperability notes](https://docs.python.org/3.13/library/json.html#standard-compliance-and-interoperability) (checked 1 December 2026).

Predict first: which of the candidate gates should return 1, and why? Read the report to identify the failing command. In a disposable copy, change an expected JSON value in CHECKS or remove eval_cases.json. The course gate must fail. Restore the files. For a second break/fix exercise, change the expected hidden-request event from DENY to ALLOW; its CLI check must become WITNESS_MISMATCH. Restore the expectation, then explain why an HTTP denial and a successful policy test can coexist. Transfer the idea to an invoice reader: define the allowed event sequence before looking at its report. Explain in English the difference between a candidate gate rejecting an unsafe release and a regression runner rejecting a broken test.

This is an offline regression runner, not a security sandbox or independent audit of the reported claims. Run only trusted source; it executes local Python processes. It does not enforce a process-tree deadline, limit output size, measure model quality or replace site CI. See the [Python subprocess reference](https://docs.python.org/3.13/library/subprocess.html) (checked 1 December 2026) for exit-code and timeout semantics.

## How to learn

Each module starts with a failure, explains the smallest useful mental model, then asks you to change one thing and observe the result. Keep a lab journal with the hypothesis, input and version, result, failure, decision and next experiment. Do not let a coding agent do every exercise for you: predict the result first, inspect what it changes, and explain the outcome without reading the code.

Use these self-assessment levels: **Not started → Can explain → Can implement → Can test → Can defend.** A lesson is complete only when you can transfer the idea to a changed scenario. Keep your progress in your own journal; the static website does not yet store course progress.

## Where this course fits

Use the existing [architecture map](/labs/ai-ready/#architecture-map) as the reference library. The [video curriculum](/labs/ai-ready/video-lessons/) adds current talks and alternative designs; it is not a prerequisite. The existing [Business AI glossary](/labs/business-ai/glossary/) helps with enterprise vocabulary. The course adds a connected sequence of experiments rather than copying those pages.

[Start module 1 →](./foundations/)

**Status:** working course draft. Public indexing and claims of human review remain disabled. The course is independent educational material, not SAP or vendor certification.
