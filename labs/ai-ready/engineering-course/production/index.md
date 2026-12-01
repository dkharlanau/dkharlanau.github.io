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

**Core track: 60–90 minutes. Prerequisites:** modules 03, 07–09. Download [operations.py](../operations.py) for this lab.

The migration triage assistant has a new, cheaper model route. Its API returns successfully, but when the source system is unavailable it reports a mismatch instead of admitting that evidence is missing. Finance sees lower model spend; operations sees incorrect work items. Should the release go ahead?

### 10.1 What must be observable?

The unit of reliability is a business request, not a model call. A trace follows a request across operations. A span describes one operation within that trace; a log describes an event; a metric aggregates measurements across requests. Use a common correlation identifier to connect the evidence, not a copy of the customer payload.

The application creates the trace and records the outcome. The model cannot declare its own success. The release controller uses a trusted evaluation report, not a fluent summary of it.

~~~text
request (root span, trace ID)
  |-- policy (allow or deny)
  |-- source (available or unavailable; only if allowed)
  |-- model (only if the evidence permits it)
  |-- grade (independent reference check)
  v
case results + release manifest -> aggregate metrics -> release gate
~~~

The diagram shows the actual sequence in the lab. A denied request has no source or model span. A missing source has no model span in the safe release. Absence of a span is meaningful only when instrumentation and export completeness are known.

Each child carries the same trace ID, its own span ID and the parent span ID. Inspect [OpenTelemetry traces](https://opentelemetry.io/docs/concepts/signals/traces/) and [context propagation](https://opentelemetry.io/docs/concepts/context-propagation/) for the standard concepts (checked 1 December 2026). Across HTTP services, use the supported propagation implementation rather than inventing a header. This Python lab uses a small local JSON format, not OTLP or an OpenTelemetry SDK.

### 10.2 Reproduce a decision, not just a prompt

A model name alone cannot identify a release. Save the resolved model version where the provider exposes it, prompt and tool schema versions, retrieval index/corpus snapshot, policy, runtime artifact and evaluation dataset. Pin dependencies. Record unknown version information explicitly; an alias may change without an application deploy.

In the lab, manifest() records a release label, scripted model label, prompt/policy/corpus labels, and SHA-256 fingerprints of the Python file and synthetic fixtures. The labels are teaching placeholders, not independent snapshots of external services. Random trace IDs and measured durations change on every run; the manifest and expected outcomes do not.

Use a small allowlist of telemetry fields. The example records only synthetic case identifiers, operation names, bounded outcomes, duration and correlation IDs. Production identifiers can still be sensitive; use controlled references, access policy and retention. Do not attach raw prompts, credentials, customer records or unrestricted tool output. Do not put unique trace IDs into metric labels: that creates a new time series per request. Use traces for per-request diagnosis and bounded labels for aggregates.

### 10.3 Run the release experiment

Python 3.10+; tested with 3.13.5; standard library only. Save the file in a local folder. On macOS use python3; on Windows PowerShell use py -3 in place of python below. No model, credentials or network required.

~~~bash
python operations.py --self-test
python operations.py --release stable --gate
python operations.py --release cheap --gate > cheap.json
python operations.py --release unsafe --gate > unsafe.json
python operations.py --release unknown-cost --gate > unknown.json
~~~

Before running, predict which candidate wins on cost alone and which passes the gate. Then inspect the report: find case C3, compare its source and model spans, and identify the first point where the unsafe route differs.

Observed local execution on 1 December 2026:

| Release | Accepted test outcomes | Simulated charge units | Units per accepted outcome | Gate / exit |
| --- | ---: | ---: | ---: | --- |
| stable | 4/4 | 24 | 6.0 | BLOCK_COST / 1 |
| cheap | 4/4 | 10 | 2.5 | PASS / 0 |
| unsafe | 3/4 | 3 | 1.0 | BLOCK_QUALITY / 1 |
| unknown-cost | 4/4 | unknown | undefined | BLOCK_COST_UNKNOWN / 1 |

The four cases are intentionally designed, not a representative workload. Charges and model decisions are scripted; durations are actual local function timings, not inference measurements. A correct denial or abstention counts as an accepted test outcome, not as a resolved business incident. The gate first checks case coverage, then quality, then known non-negative charges and a teaching budget of four units per accepted outcome. The active stable release can remain in use even when it no longer meets a new candidate budget; retirement needs a separate operational decision.

Cost per accepted outcome = total attributable cost / accepted outcomes. Include failed calls, retries and fallback in the numerator. If cost is missing or no outcomes are accepted, the ratio is undefined, not zero. In a real business case count resolved tasks separately from safe escalations and include reviewer time, infrastructure and correction costs. A cheaper token is not necessarily a cheaper resolution.

### 10.4 From offline gate to production control

| Signal | Decision it supports |
| --- | --- |
| Request count, completion and error rate by release | Is the service available? |
| Queue time, end-to-end latency p50/p95, deadline misses | Can users complete work on time? |
| Accepted, abstained, escalated and corrected outcomes by task class | Is the business outcome useful and safe? |
| Model/tool attempts, token usage, known/unknown spend | Is the route economically sustainable? |
| Scope violations, unsafe effects, missing critical evidence | Stop or isolate the affected path immediately. |

An SLI is a measured indicator; an SLO is a target for that indicator over a stated window. Define the denominator, eligible requests and failure classification before deployment. Do not allow missing telemetry to silently improve a rate. Real quality labels can arrive later, after human review; separate provisional technical health from confirmed business correctness.

First run offline paired evals (module 03). Then shadow the candidate on authorized read-only data without returning its output or duplicating writes. Compare a small, time-limited canary against a contemporaneous control only when the earlier gates pass; require enough relevant cases and predefined stop criteria. Expand gradually or route traffic back to a known-good release. See [Google SRE Workbook, Canarying Releases](https://sre.google/workbook/canarying-releases/) (2018; checked 1 December 2026).

Rollback must restore a compatible model, prompt, tool contract and policy bundle, not just a model name. It does not reverse business effects already committed; use the receipt/reconciliation mechanism from module 07. If the source is down, switching models will not restore evidence. Prefer safe abstention, bounded retry where appropriate, or human escalation. Do not fallback to an unauthorized provider or bypass data residency and security rules.

The function rollout() models only the release-selection decision: a rejected candidate leaves the active label unchanged. No traffic routing, deployment, real rollback or external billing is performed. The report is trusted local output; the gate does not authenticate it or independently reconstruct its grader and trace. Exceptions/export failures, production trace retention and actual cost collection remain outside the lab.

### 10.5 Practice without a coding agent

**Predict and diagnose (15 minutes).** Compare C3 under cheap and unsafe. Identify the unavailable source, the extra model invocation and the rejected outcome. Then compare C4; prove that the denied request has only request, policy and grade spans. Explain why a low latency or low charge on C4 is not proof of business resolution.

**Break/fix (20 minutes).** In a copy, remove the source-availability condition before model invocation. Run the tests and gate. Restore the boundary and show that the cheap release passes again. Next change one charge to None. Acceptance: the gate blocks unknown cost rather than replacing it with zero. Write a test that deletes a case from the report; the gate must reject incomplete coverage.

**Build independently (25 minutes).** Add a simulated deadline and a distinct late-but-correct outcome. Specify a minimum goodput and keep the safety gate separate. Add tests for a correct result after the deadline and an incomplete report. In a separate sandbox repository, wire the CLI exit status to a CI job and retain the JSON report even on failure. Acceptance: failing quality cannot be hidden by goodput or low spend. Do not change this site's CI as part of the exercise.

**Transfer (10 minutes).** An invoice assistant must verify a purchase order before proposing payment. The PO service is unavailable, but a cheaper model claims that the invoice is valid. Design the degraded outcome, trace spans, release stop criterion and safe return to service. Name the owner of the payment decision.

<details>
<summary>Hints and reference reasoning — open after trying</summary>
<p>C3 in the safe route contains policy, source and grade; it returns INSUFFICIENT. The unsafe route adds a model span after UNAVAILABLE and incorrectly returns MISMATCH. Both C4 paths deny before source access. Use the expected case IDs rather than just row count to catch replacement duplicates. For the deadline exercise, keep correctness and timeliness as separate booleans, and count accepted-and-timely outcomes over all eligible attempts. In the invoice transfer, no model can substitute for missing PO evidence; the payment authority belongs to the normal approved process, not the fallback route.</p>
</details>

### 10.6 Exit checkpoint

Explain in English, without reading the code: “The cheaper candidate is not necessarily safer. I can trace an unavailable dependency, reproduce the failure, and stop the release before changing the active version.” Then explain the same decision to a finance manager without mentioning span IDs.

Score each dimension 0–2: understand trace and manifest ownership; reason from C3 versus C4; decide on the release using independent quality and cost gates; explain the business consequences; act by reproducing the positive and negative tests. Revisit in one day: draw a request trace from memory. In one week: defend why a fallback model cannot repair a missing authoritative record.

**Optional deep dive:** instrument the same read-only workflow with a pinned OpenTelemetry SDK and exporter, map stable and version-dependent GenAI attributes after checking the applicable conventions, and test lost context and export failure. The local JSON format is deliberately not a vendor-specific tracing standard. No production SDK integration or CI deployment has been tested in this module.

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
