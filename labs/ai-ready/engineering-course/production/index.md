---
layout: default
title: "AI Engineering 10–12 — Production and Capstone"
description: "Operate an AI application, design enterprise boundaries and defend the result."
permalink: /labs/ai-ready/engineering-course/production/
status: needs_verification
verified: false
robots: noindex,follow
sitemap: false
last_modified_at: 2026-12-01
hide_global_cta: true
tags: [ai, engineering, learning, agents, evals]
career_impact: mapped
career_skills: [ai-evaluation, ai-security, ai-business-value]
---

[AI Ready](/labs/ai-ready/) / [AI Engineering Course](/labs/ai-ready/engineering-course/)

# Phase 4 — Production and architecture

## 10. LLMOps and observability

An agent returns a poor diagnosis. Which model, prompt, retrieved evidence, tool response and runtime version produced it? Without a trace, you are guessing. Observability connects the business request to the execution that produced the result.

A trace records correlated operations and their timing, inputs or redacted references, outcomes and errors. Logs are events; metrics aggregate behavior; traces connect steps. Do not store customer records, credentials, or unrestricted conversation content by default.

Version the model identifier, prompts, retrieval corpus, tools, runtime and evaluation dataset. Compare a candidate with a baseline before rollout. A passing build proves code checks ran; a release gate needs task quality and safety evidence as well.

~~~bash
python lab.py --self-test
python lab.py --gate > report.json
~~~

The toy gate requires every designed case to pass. A production gate needs agreed thresholds, representative coverage, independent safety checks and human review of consequential failure classes. A fixture is not a live service.

**Build.** Add a version field and run ID to the JSON report. Create a CI job in a test repository that executes the offline tests and fails when a regression is introduced. Save case-level results as a build artifact. Change the mock to produce an incorrect reference; prove the gate blocks it, then restore the code. For real inference use a separate, budgeted evaluation job with approved credentials and data.

**Economics experiment.** Define accepted task, cost per accepted task, latency, correction rate, escalation rate and reviewer time. Divide total measured inference and execution cost by accepted tasks, not total requests. If no tasks are accepted, the ratio is undefined; report the failure rather than zero cost. A local model still consumes hardware and time. Record assumptions separately from measured spend.

## 11. Enterprise AI architecture

A customer requests “AI that fixes all master-data migration problems.” Before selecting tools, identify the business job, accountable owner, evidence, permission boundary, failure cost and target operating model.

In our fictional SAP-like scenario, the source and target systems own the records. A deterministic reconciliation service proves differences. An AI application interprets a request, retrieves approved rules and proposes an investigation or an explanation. A human owns the change decision; the normal business system owns authoritative writes. MCP can expose selected capabilities but is not a replacement for the system's supported API or authorization model.

| Option | When it fits | Important limit |
| --- | --- | --- |
| Deterministic workflow | Known sequence and exact rules | Limited interpretation of unfamiliar requests |
| LLM with retrieval | Questions about changing documented rules | Does not establish live business state |
| Typed read-only tools | Current facts and evidence collection | Must enforce identity and scope |
| Bounded agent | Next step genuinely depends on findings | More cost, error paths, and testing |
| Approved write workflow | Explicit, authorized change with verification | Never treat model text as approval |

**Build.** Write an architecture decision record: context, alternatives, decision, consequences, verification and rollback. Sketch a supported API or integration layer, read-only service account, approval owner and monitoring. If a SAP BTP or S/4HANA option is considered, confirm its actual availability for the customer release, deployment and entitlement in official SAP documentation before claiming support. No specific SAP endpoint is assumed here.

**Transfer.** Imagine the source is temporarily unavailable. The target remains visible and the business wants an immediate answer. Explain why the system should abstain or escalate instead of reporting a confirmed mismatch. Then explain the same issue in one sentence to a manager.

## 12. Capstone — defend the system

Build your own version of the migration triage assistant, or choose an equally bounded non-SAP workflow. It must have one useful business outcome, exact rules handled by code, a defined role for the model, a typed read-only interface, evaluation cases, failure handling and a reproducible evidence report.

Deliver the following artifacts:

1. A one-page problem and system boundary with named owners.
2. A runnable baseline and candidate, with commands and dependency versions.
3. A development set and held-out set; at least 20 designed scenarios overall, including missing evidence, conflicting records, bad output, failure, and unauthorized actions.
4. A case-level comparison with actual latency, quality and cost evidence where available. Clearly label mocks and synthetic scenarios.
5. A failure and recovery demonstration, security boundary tests, and a release decision.
6. A two-minute spoken architecture explanation in English and a five-minute demo.

**Self-review rubric**

| Dimension | Evidence required |
| --- | --- |
| Understand | Explain where the model ends and application authority begins. |
| Reason | Trace a failure to a specific layer using discriminating evidence. |
| Decide | Compare a workflow with an agent and defend when complexity pays off. |
| Explain | Describe the business impact and precise technical boundary in B2 English. |
| Act | Reproduce the system, run checks, and show a safe failure or recovery. |

Score each dimension from 0 (no evidence) to 2 (demonstrated). A suggested course target is 8/10, with no missing safety or reproducibility requirement. This is a learning rubric, not an externally validated assessment.

Practice answer: “I would start with a read-only workflow. Exact checks stay in code, while the model interprets requests and explains verified evidence. I would introduce adaptive tool selection only if fixed steps fail on representative cases. Before rollout, I would test missing evidence, unsafe actions, recovery, and cost per accepted diagnosis.”

### Read more

- [Build and operate](/labs/ai-ready/build-operate/)
- [ERP agent gateway](/labs/business-ai/erp-agent-gateway/)
- [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework)

[Previous](../reliable-systems/) · [Course home](../)
