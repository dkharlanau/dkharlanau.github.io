---
layout: default
title: "AI Engineering — From First Principles to Production"
description: "A twelve-week practical course: model inference, application code, evaluation, retrieval, MCP, agents, harnesses and enterprise AI."
permalink: /labs/ai-ready/engineering-course/
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_reviewed: 2026-12-10
evidence_review_mode: owner_review_and_agent_sample
last_modified_at: 2026-12-01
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

# AI Engineering: From First Principles to Production

Imagine an AI tool that reports a migration mismatch when the source system is unavailable. Its answer looks convincing, but the evidence is missing. The problem is not just a weak model: the application has confused a failed read with a business finding.

The goal of this course is to help you locate that failure, choose which component should own the decision, and prove that your next version is better. You will build and test the system yourself, not just ask a coding agent to produce it.

This course is for software practitioners and enterprise consultants who want to move beyond demos. You do not need a machine-learning degree. You need basic Python, a terminal, curiosity, and a willingness to measure what you build.

**12 weeks · suggested 4–6 hours per week · self-paced · English B2.** These are planning estimates, not a certification.

## One system, twelve decisions

We build a read-only migration triage assistant for fictional business partners. It receives a request, looks up evidence, identifies whether data match, differ or cannot be checked, and prepares a decision for a reviewer. The source records, policies and errors are invented. No SAP connection or customer data is needed.

The model is never the authority for exact values, permissions or production changes. We first use a deterministic baseline and then decide where a real model adds value.

For example, a missing target record must lead to insufficient evidence, not a confirmed mismatch. Start with [model inference and evaluation](/labs/ai-ready/engineering-course/foundations/), then examine [recovery and authorization](/labs/ai-ready/engineering-course/reliable-systems/) before applying the boundaries in the [production capstone](/labs/ai-ready/engineering-course/production/).

| Phase | Study and build | Evidence of learning |
| --- | --- | --- |
| [01 — Foundations](./foundations/) | 1. Inference; 2. First application; 3. Evals | Run the lab, observe real model output if available, build a test report |
| [02 — Connected systems](./connected-systems/) | 4. RAG and context; 5. MCP and skills; 6. Agent loops | Retrieval tests, a narrow tool interface, bounded execution |
| [03 — Reliable systems](./reliable-systems/) | 7. Harness; 8. Security; 9. Inference engineering | Recovery test, negative authorization test, local measurement |
| [04 — Production and architecture](./production/) | 10. LLMOps; 11. Enterprise architecture; 12. Capstone | Release gate, architecture decision and a reproducible demonstration |

**Elective — [Beyond happy paths: Property-Based Testing](./property-based-testing/).** After module 3, learn to formulate invariants, generate counterexamples with Python Hypothesis and test stateful agent behavior. Revisit after module 7. Optional dependency; the standard-library starter is unchanged.

## Start today

Save [lab.py](./lab.py) into an empty folder. That is the only file you need for your first exercise. It uses Python 3.10+ and its standard library. The two built-in examples use scripted responses, not real models; you can try a local model later.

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

The adapter calls localhost. Use a trusted local model, not a cloud model or a client dataset. The Ollama localhost adapter has not yet been exercised with a real model. A separate [custom loopback HTTP experiment](./foundations/#244-optional-experiment-a-closed-stream-is-not-a-cancelled-model) did run the pinned pretrained model: the client closed after one ID while the server generated three; terminal usage was unknown to the client. This does not prove provider cancellation or billing. Separately, [module 1.6.2](./foundations/#162-optional-deep-dive-watch-a-pretrained-model-reuse-its-kv-cache) reports one actual pretrained CPU inference experiment with a pinned checkpoint; it does not establish HTTP streaming or provider usage. [Module 3.8](./foundations/#38-optional-experiment-valid-output-wrong-business-decision) reports a real paired diagnostic: clearer instructions fixed output format but left four of six business decisions wrong. Module 5 includes real legacy stdio interoperability with the official Python MCP SDK in both directions, but not production identity, remote transport or full protocol conformance. SAP integration remains untested.

## Reproduce the course before changing it

For the full check, get the 19 files from [the tested source folder](https://github.com/dkharlanau/dkharlanau.github.io/tree/ee2f8392a5ff8c9d296daeefaa7164780b18e0a2/labs/ai-ready/engineering-course): all 18 Python files (including check_course.py and observe_capstone.py) and eval_cases.json. Keep them in one directory from the same revision. No API key or package installation is needed. On macOS use python3 if needed; on Windows PowerShell use py -3 if python is unavailable.

~~~bash
python check_course.py --self-test
python check_course.py > course-report.json
~~~

The first command runs 12 checker self-tests. The second runs 38 course checks across 17 teaching scripts, including five observed capstone checks. On 2 December 2026, all 38 passed with Python 3.12.16 using the linked source files. A successful run exits with code 0. These local fixtures do not measure live model performance or verify a SAP or remote MCP connection. The pinned result predates streaming. It does not cover the latest checker.

To try the current course candidate, use all 22 inputs (21 Python files, including [check_course.py](./check_course.py), [streaming.py](./streaming.py), [streaming_application.py](./streaming_application.py) and [retry_policy.py](./retry_policy.py), plus eval_cases.json) from a single revision of [PR #558](https://github.com/dkharlanau/dkharlanau.github.io/pull/558). Run the same commands. The candidate defines 44 checks and 14 checker self-tests. On 2 December 2026 all 14 checker self-tests passed under Python 3.13.5; six streaming/retry runner entries passed separately on an earlier revision. On 2 December 2026, [hosted regression 46978827199](https://github.com/dkharlanau/dkharlanau.github.io/actions/runs/46978827199) ran all 44 checks successfully on Python 3.12.16/Linux at [revision 5dec634](https://github.com/dkharlanau/dkharlanau.github.io/tree/5dec634990bf01535076874ba883cec24aa5d7ee/labs/ai-ready/engineering-course). The downloaded report confirms 44 PASS rows, 22 unchanged inputs and gate=true; the 14 checker tests passed. This is offline evidence, not live inference or publication approval.

Predict the exit code for both `python streaming.py --scenario ok` and `python streaming.py --scenario no-done`. Both exit zero: the second demonstrates a controlled refusal, not successful model generation. The checker reads the JSON witness as well as the exit. In a disposable copy, change the no-done report's stream value to COMPLETE while leaving its exit zero; the corresponding check must become WITNESS_MISMATCH. Restore the code. Repeat for a document extraction tool that must refuse an unfinished document. Explain in English why process success is not business success, and why a file hash helps reproduce a test but does not prove the test is adequate. See [Python 3.13 hashlib](https://docs.python.org/3.13/library/hashlib.html) (checked 2 December 2026).

The full capstone observer runs one mode per subprocess, not all three modes in one long self-test. For a slower machine, use `python check_course.py --timeout 60`; the timeout applies to each checker subprocess, not the whole course. The three observed-mode checks were executed with this 60-second limit, and two negative single-case checks with 30 seconds. This is a reproducibility setting, not a latency target. See [Python 3.13 subprocess](https://docs.python.org/3.13/library/subprocess.html#subprocess.run) (checked 1 December 2026).

In the new regression checks, `rows.15.events` identifies the expected event list for case H06. The checker tests every expected case identity, gate, error list, read order, authorization decision and upstream result (including 404, 403 and the simulated transport failure). A gateway can allow a read while the upstream source rejects it. Do not confuse a gateway authorization decision with the upstream response. A correct overall count is not enough: changing one expected upstream status from 403 to 200 must produce WITNESS_MISMATCH. Try this first in a disposable copy of OBSERVED_RESULTS, then restore the value. The new indexed witness tests actually reject a changed result and a string in place of an integer.

A report can claim 20 cases and contain 21 rows. Checking only the first 20 positions would miss the extra result. The runner now checks the actual array type and length with `ArrayLength(20)` before checking individual case IDs, outcomes and events. This is a local contract, not a complete JSON Schema validator. The analogous JSON Schema 2020-12 constraints are `type: array`, `minItems` and `maxItems` (see [validation vocabulary, section 6.4](https://json-schema.org/draft/2020-12/json-schema-validation#name-validation-keywords-for-arra), dated 16 June 2022, checked 2 December 2026).

Predict: does a report with 20 valid rows plus one extra row pass if its declared total is still 20? Run `python check_course.py --self-test`. In a disposable copy, remove `('rows', ArrayLength(20))` from `observed_fields`; the contract test must fail. Restore it. Then design a supplier invoice report where exactly one row per requested invoice is required; reject a missing or extra row before reading its verdict. Hint: an object with numeric keys is not an array. Solution: check the actual list type and length, then check each expected identity; for unordered invoices compare unique IDs instead of positions. Explain in English why an aggregate total is a claim, not evidence of complete coverage.

The checks are fixed to the current public fixture order and selected fields. They do not authenticate the reporter, validate every claim or replace an independent audit or security sandbox.

A failed release candidate is only a successful test when both the expected exit code and the expected report fields agree. A crash with exit code 1 is not evidence of a working gate. The checker records file hashes and checks that inputs did not change during execution. Missing files, changed inputs, timeouts and unexpected outputs prevent a successful course report.

For the observer, the gate checks the actual event sequence, failure reason, case, mode and child exit. A denied read attempt and a crash are different failures, even when both controller exits are 1. A JSON report with two gate keys, a non-finite number, or an event sequence number of true instead of 1 is not acceptable evidence. Python's default JSON decoder accepts some ambiguous or non-standard inputs; our local report contract rejects them. See the [Python 3.13 JSON interoperability notes](https://docs.python.org/3.13/library/json.html#standard-compliance-and-interoperability) (checked 1 December 2026).

Predict first: which of the candidate gates should return 1, and why? Read the report to identify the failing command. In a disposable copy, change an expected JSON value in CHECKS or remove eval_cases.json. The course gate must fail. Restore the files. For a second break/fix exercise, change the expected hidden-request event from DENY to ALLOW; its CLI check must become WITNESS_MISMATCH. Restore the expectation, then explain why an HTTP denial and a successful policy test can coexist. Transfer the idea to an invoice reader: define the allowed event sequence before looking at its report. Explain in English the difference between a candidate gate rejecting an unsafe release and a regression runner rejecting a broken test.

The course now proposes a separate [pull request regression workflow](https://github.com/dkharlanau/dkharlanau.github.io/blob/learning/ai-engineering-from-first-principles/.github/workflows/ai-engineering-course.yml). It checks out the exact candidate SHA instead of the synthetic merge commit, runs the checker tests and all offline checks on Python 3.12, and retains the revision, checker log and JSON report for seven days. This job has no model credentials or deployment permission and is independent of the site publication gate. The first hosted job passed. Use its artifact to inspect the result; configuration alone is not a test result.

Predict: if the checker fails, should the course suite still run? If the suite rejects a candidate, should the report disappear? Inspect the workflow and the artifact from its first completed run. The expected behavior is a failed job with the available evidence retained. A timeout or cancelled job may leave no complete report. Match revision.txt to the PR head and compare the report's input hashes to that revision before citing it. Transfer: design a CI check for an invoice reconciliation tool with a failing quality gate and retained row-level evidence. Hint: distinguish the process exit code from the report's business verdict. Solution: preserve the real exit code, upload evidence on failure, and keep publication as a separate decision. Explain in English why a green site build cannot replace an executable regression receipt.

See [GitHub Actions pull request events](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#pull_request), [workflow syntax](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax) and [workflow artifacts](https://docs.github.com/en/actions/tutorials/store-and-share-data) (checked 2 December 2026).

This is an offline regression runner, not a security sandbox or independent audit of the reported claims. Run only trusted source; it executes local Python processes. It does not enforce a process-tree deadline, limit output size, measure model quality or replace site CI. See the [Python subprocess reference](https://docs.python.org/3.13/library/subprocess.html) (checked 1 December 2026) for exit-code and timeout semantics.

## How to learn

Each module starts with a failure, explains the smallest useful mental model, then asks you to change one thing and observe the result. Keep a lab journal with the hypothesis, input and version, result, failure, decision and next experiment. Do not let a coding agent do every exercise for you: predict the result first, inspect what it changes, and explain the outcome without reading the code.

Use these self-assessment levels: **Not started → Can explain → Can implement → Can test → Can defend.** A lesson is complete only when you can transfer the idea to a changed scenario. Keep your progress in your own journal; the static website does not yet store course progress.

## Where this course fits

Use the existing [architecture map](/labs/ai-ready/#architecture-map) as the reference library. The [video curriculum](/labs/ai-ready/video-lessons/) adds current talks and alternative designs; it is not a prerequisite. The existing [Business AI glossary](/labs/business-ai/glossary/) helps with enterprise vocabulary. The course adds a connected sequence of experiments rather than copying those pages.

[Start module 1 →](./foundations/)

**Status:** a working educational course. Its examples and limitations are described in each module. It is independent material, not SAP or vendor certification.
