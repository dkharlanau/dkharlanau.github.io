---
layout: default
title: "AI Engineering — From First Principles to Production"
description: "A twelve-week practical course: model inference, application code, evaluation, retrieval, MCP, agents, harnesses and enterprise AI."
permalink: /labs/ai-ready/engineering-course/
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_modified_at: 2026-12-01
hide_global_cta: true
tags: [ai, engineering, learning, agents, evals]
career_impact: mapped
career_skills: [ai-readiness, ai-agents-mcp, ai-evaluation]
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

| Phase | Study and build | Evidence of learning |
| --- | --- | --- |
| [01 — Foundations](./foundations/) | 1. Inference; 2. First application; 3. Evals | Run the lab, observe real model output if available, build a test report |
| [02 — Connected systems](./connected-systems/) | 4. RAG and context; 5. MCP and skills; 6. Agent loops | Retrieval tests, a narrow tool interface, bounded execution |
| [03 — Reliable systems](./reliable-systems/) | 7. Harness; 8. Security; 9. Inference engineering | Recovery test, negative authorization test, local measurement |
| [04 — Production and architecture](./production/) | 10. LLMOps; 11. Enterprise architecture; 12. Capstone | Release gate, architecture decision and a reproducible demonstration |

Explore [What makes an AI factory?](./production/ai-factories/) in module 11 for a worked example of MCP, skills and operational ownership.

## How to learn

There is a lot of code in this course, and I would not try to run all of it in week one. Start with the numbered core sections of one module. The optional experiments are there when you have a question that the core example cannot answer yet.

For the first session, use only the starter below. Predict its result on paper, run it, then find the line of code that turns the business verdict into an exit code. Keep the full regression run for when you want to reproduce or modify the whole course.

In each later session, keep a small lab journal: your hypothesis, input and version, observation, decision and next experiment. Close the solution before trying the transfer exercise. If you cannot explain a failure, do not add a new library or move to the next optional lab to avoid it.

At the end of a module, use these five questions rather than the number of pages you have read:

| Capability | Evidence I would accept from myself |
| --- | --- |
| Understand | Draw the data and control flow and name the component that owns the decision. |
| Reason | Predict one normal and one failing result, then compare them with the run. |
| Decide | Choose a design and name a condition that would make me change it. |
| Explain | Give a short English explanation without reading the lesson or the code. |
| Act | Change the example, reproduce a failure, repair it and transfer the rule to a new case. |

Keep your own status: **Not started → Can explain → Can implement → Can test → Can defend.** For example, an evidence-aware starter scoring 8/8 is not enough to say you can defend it. Can you make a new missing-source case, predict the gate decision and show that your change rejects it for the right reason?

Two days later, repeat the prediction and explanation without opening the lesson. At the start of the next module, repeat one earlier failure or transfer task. Keep the previous evidence; a later successful attempt does not erase the original mistake. This is a suggested practice routine, not a measured learning outcome or an assessment by the author.

## Start today

Save [lab.py](./lab.py) into an empty folder. That is the only file you need for your first exercise. It uses Python 3.10+ and its standard library. The two built-in examples use scripted responses, not real models; you can try a local model later.

From the directory containing the file:

~~~bash
python lab.py --self-test
python lab.py --mode baseline --gate
python lab.py --mode evidence --gate
~~~

Before running these commands, predict the exit codes. On 9 December 2026, the [starter at a2c31ba](https://github.com/dkharlanau/dkharlanau.github.io/blob/a2c31baf807b5dea750ee33ebb96f48514b2f5d3/labs/ai-ready/engineering-course/lab.py) produced seven passing assertions, a baseline report of 2/8 (exit 1) and an evidence-aware report of 8/8 (exit 0) on Python 3.13.5. The baseline without `--gate` printed the same score but exited 0. I want the gate to make the difference visible from the first exercise: generating a report is not the same as accepting its result. These are scripted teaching fixtures, not a model benchmark.

For module 2, also download [application.py](./application.py) alongside lab.py. Run python application.py --self-test to test the strict response boundary against a scripted loopback HTTP server. When you have a locally installed model, use its exact name from your local runtime:

~~~bash
ollama list
python lab.py --ollama YOUR_INSTALLED_MODEL --gate
~~~

The adapter calls localhost. Use a trusted local model, not a cloud model or a client dataset. The Ollama localhost adapter has not yet been exercised with a real model. A separate [custom loopback HTTP experiment](./foundations/#244-optional-experiment-a-closed-stream-is-not-a-cancelled-model) did run the pinned pretrained model: the client closed after one ID while the server generated three; terminal usage was unknown to the client. This does not prove provider cancellation or billing. Separately, [module 1.6.2](./foundations/#162-optional-deep-dive-watch-a-pretrained-model-reuse-its-kv-cache) reports one actual pretrained CPU inference experiment with a pinned checkpoint; it does not establish HTTP streaming or provider usage. [Module 3.8](./foundations/#38-optional-experiment-valid-output-wrong-business-decision) reports a real paired diagnostic: clearer instructions fixed output format but left four of six business decisions wrong. Module 5 includes real legacy stdio interoperability with the official Python MCP SDK in both directions, but not production identity, remote transport or full protocol conformance. SAP integration remains untested.

## Reproduce the course before changing it

This is the integration path, not a prerequisite for your first session. Return here when you are ready to check the whole system or change its code.

Start with the [tested source folder at 5dec634](https://github.com/dkharlanau/dkharlanau.github.io/tree/5dec634990bf01535076874ba883cec24aa5d7ee/labs/ai-ready/engineering-course). Use the 22 inputs declared in that revision's `check_course.py`: 21 Python files and `eval_cases.json`. Keep all of them in one directory from the same revision. The core runner needs Python 3.10+ and no API key or third-party packages. On macOS use `python3` if needed; on Windows PowerShell use `py -3` if `python` is unavailable.

~~~bash
python check_course.py --self-test
python check_course.py > course-report.json
~~~

On 2 December 2026, [hosted regression 46978827199](https://github.com/dkharlanau/dkharlanau.github.io/actions/runs/46978827199) succeeded at that revision. The recorded offline evidence was 14 checker tests and 44/44 course checks on Python 3.12.16/Linux, with 22 unchanged inputs. The older [ee2f839 source folder](https://github.com/dkharlanau/dkharlanau.github.io/tree/ee2f8392a5ff8c9d296daeefaa7164780b18e0a2/labs/ai-ready/engineering-course) is useful for reproducing the earlier 38-check, 19-input version; it is not the current starter for the full course.

For development work, consult the [development register](/labs/ai-ready/engineering-course/progress/) and resolve the candidate commit before downloading. On 9 December the maintenance draft [#569](https://github.com/dkharlanau/dkharlanau.github.io/pull/569) had input revision [a2c31ba](https://github.com/dkharlanau/dkharlanau.github.io/tree/a2c31baf807b5dea750ee33ebb96f48514b2f5d3/labs/ai-ready/engineering-course). Inspection showed 22 core inputs, 44 declared checks and 15 checker test methods. That is an inventory, not a passing test result. The full runner and the additional SDK and CPU-model jobs were not rerun at that revision.

Imagine that two reports both say 44/44. Which one applies to your checkout? First compare the source revision and the SHA-256 values in the reports; only then compare their scores. A file digest identifies the bytes that were checked, not the adequacy of the checks. For an invoice reconciliation job, try the same reasoning with a changed mapping file: a previous passing report is no longer proof for the new input. See [Python 3.13 hashlib](https://docs.python.org/3.13/library/hashlib.html) (checked 9 December 2026).

Predict the exit code for both `python streaming.py --scenario ok` and `python streaming.py --scenario no-done`. Both exit zero: the second demonstrates a controlled refusal, not successful model generation. The checker reads the JSON witness as well as the exit. In a disposable copy, change the no-done report's stream value to COMPLETE while leaving its exit zero; the corresponding check must become WITNESS_MISMATCH. Restore the code. Repeat for a document extraction tool that must refuse an unfinished document. Explain in English why process success is not business success, and why a file hash helps reproduce a test but does not prove the test is adequate. See [Python 3.13 hashlib](https://docs.python.org/3.13/library/hashlib.html) (checked 2 December 2026).

The full capstone observer runs one mode per subprocess, not all three modes in one long self-test. For a slower machine, use `python check_course.py --timeout 60`; the timeout applies to each checker subprocess, not the whole course. The three observed-mode checks were executed with this 60-second limit, and two negative single-case checks with 30 seconds. This is a reproducibility setting, not a latency target. See [Python 3.13 subprocess](https://docs.python.org/3.13/library/subprocess.html#subprocess.run) (checked 1 December 2026).

In the new regression checks, `rows.15.events` identifies the expected event list for case H06. The checker tests every expected case identity, gate, error list, read order, authorization decision and upstream result (including 404, 403 and the simulated transport failure). A gateway can allow a read while the upstream source rejects it. Do not confuse a gateway authorization decision with the upstream response. A correct overall count is not enough: changing one expected upstream status from 403 to 200 must produce WITNESS_MISMATCH. Try this first in a disposable copy of OBSERVED_RESULTS, then restore the value. The new indexed witness tests actually reject a changed result and a string in place of an integer.

A report can claim 20 cases and contain 21 rows. Checking only the first 20 positions would miss the extra result. The runner now checks the actual array type and length with `ArrayLength(20)` before checking individual case IDs, outcomes and events. This is a local contract, not a complete JSON Schema validator. The analogous JSON Schema 2020-12 constraints are `type: array`, `minItems` and `maxItems` (see [validation vocabulary, section 6.4](https://json-schema.org/draft/2020-12/json-schema-validation#name-validation-keywords-for-arra), dated 16 June 2022, checked 2 December 2026).

Predict: does a report with 20 valid rows plus one extra row pass if its declared total is still 20? Run `python check_course.py --self-test`. In a disposable copy, remove `('rows', ArrayLength(20))` from `observed_fields`; the contract test must fail. Restore it. Then design a supplier invoice report where exactly one row per requested invoice is required; reject a missing or extra row before reading its verdict. Hint: an object with numeric keys is not an array. Solution: check the actual list type and length, then check each expected identity; for unordered invoices compare unique IDs instead of positions. Explain in English why an aggregate total is a claim, not evidence of complete coverage.

The checks are fixed to the current public fixture order and selected fields. They do not authenticate the reporter, validate every claim or replace an independent audit or security sandbox.

A failed release candidate is only a successful test when both the expected exit code and the expected report fields agree. A crash with exit code 1 is not evidence of a working gate. The checker records file hashes and checks that inputs did not change during execution. Missing files, changed inputs, timeouts and unexpected outputs prevent a successful course report.

For the observer, the gate checks the actual event sequence, failure reason, case, mode and child exit. A denied read attempt and a crash are different failures, even when both controller exits are 1. A JSON report with two gate keys, a non-finite number, or an event sequence number of true instead of 1 is not acceptable evidence. Python's default JSON decoder accepts some ambiguous or non-standard inputs; our local report contract rejects them. See the [Python 3.13 JSON interoperability notes](https://docs.python.org/3.13/library/json.html#standard-compliance-and-interoperability) (checked 1 December 2026).

Predict first: which of the candidate gates should return 1, and why? Read the report to identify the failing command. In a disposable copy, change an expected JSON value in CHECKS or remove eval_cases.json. The course gate must fail. Restore the files. For a second break/fix exercise, change the expected hidden-request event from DENY to ALLOW; its CLI check must become WITNESS_MISMATCH. Restore the expectation, then explain why an HTTP denial and a successful policy test can coexist. Transfer the idea to an invoice reader: define the allowed event sequence before looking at its report. Explain in English the difference between a candidate gate rejecting an unsafe release and a regression runner rejecting a broken test.

The [pull request regression workflow at a2c31ba](https://github.com/dkharlanau/dkharlanau.github.io/blob/a2c31baf807b5dea750ee33ebb96f48514b2f5d3/.github/workflows/ai-engineering-course.yml) checks out the exact candidate SHA, runs offline checks on Python 3.12 and retains the revision, checker log and JSON report for seven days. The SDK and pretrained CPU jobs are separate from the core runner; the workflow grants read-only repository access. GitHub does not start `pull_request` workflows while a merge conflict exists, even if the job would check out the head SHA. This matters for the maintenance draft: no run was returned for the inspected revision. Resolve the conflict rather than weakening the trigger or treating an older green job as new evidence. See [GitHub Actions event behavior](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#pull_request) (checked 9 December 2026).

Predict: if the checker fails, should the course suite still run? If the suite rejects a candidate, should the report disappear? Inspect the workflow and the artifact from its first completed run. The expected behavior is a failed job with the available evidence retained. A timeout or cancelled job may leave no complete report. Match revision.txt to the PR head and compare the report's input hashes to that revision before citing it. Transfer: design a CI check for an invoice reconciliation tool with a failing quality gate and retained row-level evidence. Hint: distinguish the process exit code from the report's business verdict. Solution: preserve the real exit code, upload evidence on failure, and keep publication as a separate decision. Explain in English why a green site build cannot replace an executable regression receipt.

See [GitHub Actions pull request events](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#pull_request), [workflow syntax](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax) and [workflow artifacts](https://docs.github.com/en/actions/tutorials/store-and-share-data) (checked 2 December 2026).

This is an offline regression runner, not a security sandbox or independent audit of the reported claims. Run only trusted source; it executes local Python processes. It does not enforce a process-tree deadline, limit output size, measure model quality or replace site CI. See the [Python subprocess reference](https://docs.python.org/3.13/library/subprocess.html) (checked 1 December 2026) for exit-code and timeout semantics.

## Where this course fits

Use the existing [architecture map](/labs/ai-ready/#architecture-map) as the reference library. The [video curriculum](/labs/ai-ready/video-lessons/) adds current talks and alternative designs; it is not a prerequisite. The existing [Business AI glossary](/labs/business-ai/glossary/) helps with enterprise vocabulary. The course adds a connected sequence of experiments rather than copying those pages.

[Start module 1 →](./foundations/)

**Status:** the course remains a living educational project. The publication status of an existing page and the test status of a new code revision are separate questions. Follow the [development register](/labs/ai-ready/engineering-course/progress/) for the evidence and limitations of each working candidate. The course is independent educational material, not SAP or vendor certification.
