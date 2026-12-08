---
layout: default
title: "Agentic Operations — When the Agent Owns a Task, Not the Truth"
description: "Design bounded operational agents, separate AgentOps from AgenticOps, verify business effects, and experiment with approval, retries and uncertain outcomes."
permalink: /labs/ai-ready/engineering-course/agentic-operations/
status: needs_verification
verified: false
robots: noindex,follow
sitemap: false
last_modified_at: 2026-12-08
hide_global_cta: true
tags: [ai, agents, agentops, agenticops, operations, reliability]
career_impact: mapped
career_skills: [ai-agents-mcp, ai-evaluation, integration-recovery]
---

[AI Engineering Course](../) / [Production and architecture](../production/)

# Agentic operations: when the agent owns a task, not the truth

**Elective lab · 90–120 minutes · Python 3.10+ · after modules 6–10.** All cases, permissions and business records are synthetic. This is an offline design exercise, not an SAP connector or production runbook.

It is 07:30. An integration monitor reports 38 failed customer messages. An agent inspects the logs, identifies a possible cause and proposes a replay. Then it receives a timeout from the replay service.

Has the replay failed? Has the customer been updated? Should the agent try again?

None of these questions can be answered reliably by asking the language model to think harder. A timeout tells us something about communication, not necessarily about the business transaction.

This is where AgenticOps becomes interesting. We are no longer designing an assistant that gives advice. We are designing an operating system in which an uncertain reasoner can take bounded action and obtain independent proof of what happened.

By the end of this lesson, you should be able to choose between a workflow and an agent, design the operational contract around an agent, reason about ambiguous outcomes, and defend a release using evidence rather than the fluency of a model.

## 1. Two related problems, not two competing products

Terminology is evolving. In this course, we use **AgentOps** for engineering and operating agents throughout their lifecycle: versions, traces, evaluations, deployments, permissions, cost and incident response. We use **AgenticOps** for operating business or IT processes with agents that can observe, propose and, when explicitly authorized, act. An organization may use these names differently.

[Cisco's explanation of AgenticOps](https://www.cisco.com/site/us/en/learn/topics/artificial-intelligence/what-is-agentic-operations-agenticops.html) emphasizes an agent-oriented operating model for IT with human oversight. That is useful framing, not a universal industry standard. [OpenAI's agent workflow evaluation guide](https://developers.openai.com/api/docs/guides/agent-evals) connects traces and repeatable evaluation to operating reliable agents.

| Engineering lens | Question | Example |
| --- | --- | --- |
| DevOps | Can we change and operate software safely? | Build, test, deploy and roll back a service. |
| AIOps | Can AI help detect, correlate or resolve operational problems? | Correlate a queue backlog with service errors. |
| LLMOps | Can we operate model-based applications reliably? | Compare release quality, latency and cost. |
| AgentOps | Can we operate the agent and its tools reliably? | Detect a change in tool selection after a model upgrade. |
| AgenticOps | Can an agent contribute to operating the business safely? | Investigate a failed message, request a bounded retry and verify delivery. |

These approaches overlap. AIOps can include automation; not every AIOps implementation stops at alerts. AgenticOps is not a replacement for DevOps, incident management, integration monitoring or business process ownership.

## 2. The operating loop is not the model loop

A model loop can decide to call a tool, inspect its result and choose another tool. An operational loop must also manage identity, deadlines, state, business effects and accountability.

~~~text
Business signal -> evidence snapshot -> proposal
                         |                |
                  authoritative data      v
                                  policy + approval
                                           |
                                   bounded execution
                                           |
                           receipt + independent read
                                           |
                    resolved / pending / escalated / unknown
                                           |
                             trace + reviewed learning
~~~

The agent may propose a hypothesis. The evidence service proves the actual record state. The policy engine decides permission. The tool adapter executes the approved action. The business system owns the transaction. The verifier checks the result. These are different responsibilities, even when one application contains several of them.

An MCP tool interface can expose capabilities to the agent; it does not itself grant business authority. The harness owns retry budgets, timeout and cancellation handling, checkpoints, policy enforcement and the stop switch. Read [MCP and skills in phase 2](../connected-systems/) and [harness engineering in phase 3](../reliable-systems/) before adding an execution route.

### An action contract

For a fictional customer-message replay, define the action before selecting a model:

- **Intent:** replay one already-approved message for a known integration failure.
- **Scope:** one message, one permitted destination, a named service identity; no changes to customer attributes or mapping configuration.
- **Preconditions:** current failed state, supported failure class, no concurrent replay, remaining deadline and attempt budget.
- **Permission:** independently enforced policy; approval, where required, must bind the exact message, action, destination, version and expiry.
- **Effect identity:** stable operation ID tied to the same intent; reject reuse with different payload or destination.
- **Postcondition:** authoritative target delivery or an explicit unresolved state, correlated to the original message.
- **Owner:** integration operations investigates; the business data owner approves any change to customer facts.

Never ask the model to invent a missing identifier, approval, receipt, policy exception or business outcome.

## 3. When autonomy is worth the complexity

Start from the business job, not an agent framework. A deterministic retry for a known transient error is usually simpler than an LLM-driven plan. An agent may add value when the diagnosis requires searching several approved sources, comparing possible explanations, interpreting unstructured evidence or coordinating handoffs.

| Situation | Preferred first design | Reason to reconsider |
| --- | --- | --- |
| One known failure code, fixed recovery | Rule or runbook | Evidence shows multiple causes need different investigation. |
| Repeated incident with variable evidence | Read-only agent with deterministic routing | Independent evals show enough benefit to justify limited tool use. |
| Bounded, reversible and well-tested action | Policy-gated executor, agent may propose | Effect or scope cannot be verified independently. |
| Sensitive master data, financial posting, broad production change | Human decision with existing transactional controls | A separately approved business control changes the permitted scope. |

A useful autonomy ladder is read-only → recommend → prepare a change → execute a narrow approved operation → reconcile. This is an engineering maturity model, not a requirement to climb every step. Some processes should remain read-only permanently. Do not expand authority simply because the agent passes a reasoning test.

## 4. A synthetic SAP-shaped example: integration recovery

Consider two fictional systems, Source and Target. A monitor says message M-42 was rejected. The agent can read message history, policy and a target receipt. It cannot edit master data or configuration. No actual SAP transaction or API is invoked.

There are three plausible explanations:

| Evidence | Hypothesis | Action |
| --- | --- | --- |
| Explicit transient error, failed state, no previous effect | Temporary technical failure | Bounded replay may be permitted by policy. |
| Required mapping is missing | Data or configuration problem | Route to the owning team; do not repeat a known-invalid message. |
| Request timed out; target state not known | Effect may already have occurred | Reconcile operation identity before any further action. |

In a real SAP landscape, message monitoring, reprocessing interfaces, source-of-truth ownership and authorization vary by integration and deployment. Verify those details against the target system; this example does not prescribe a particular transaction.

Imagine a successful replay changes Target. The response disappears before the agent sees it. A new request ID might create a second effect. Reusing the same ID is safe only when the downstream contract actually enforces idempotency and detects conflicting intent. A local counter or a prompt saying "do not repeat" is not that contract.

An operation receipt says what the executor knows about the action. An independent read establishes what the business system currently reports. A receipt can be missing while the effect exists; a receipt can exist while the business postcondition is not met. Both matter.

For more background, read [Making retries safe with idempotent APIs](https://aws.amazon.com/builders-library/making-retries-safe-with-idempotent-APIs/). Do not assume exactly-once delivery from retry semantics.

## 5. Run the small failure experiment

Download [agentic_ops_lab.py](./agentic_ops_lab.py) into a disposable folder. The lab uses only the Python standard library. It has no LLM, network, SAP connection, secrets or durable database. The scripted proposal stands in for an untrusted agent; the policy and independent simulated target own the outcome.

~~~bash
python agentic_ops_lab.py
python agentic_ops_lab.py --self-test
~~~

Predict each result before looking at the JSON. In the safe route, a duplicate delivery reuses the same effect key; an acknowledged action is not automatically called resolved; and a timeout causes reconciliation, not blind replay.

| Case | Expected decision | Expected target effects |
| --- | --- | ---: |
| normal | RESOLVED | 1 |
| replay | RESOLVED twice, same effect | 1 |
| forbidden | DENIED | 0 |
| missing-approval | NEEDS_APPROVAL | 0 |
| mapping-error | ESCALATED | 0 |
| stale | ESCALATED | 0 |
| lost-response | RESOLVED after read | 1 |
| unknown | UNKNOWN; no automatic second attempt | 1 |
| conflicting-intent | CONFLICT; no new effect | 1 |
| acknowledged-no-effect | UNKNOWN | 0 |

The unsafe demonstration gives a timeout retry a different ID and produces two effects for the same intent. These are designed fixture outcomes, not production reliability measurements. The simulator only uses in-memory state in one process; it does not solve concurrent requests, cross-service atomicity, crash persistence, approval signatures or distributed recovery.

Open the report and compare attempts, effects, receipt state and business result. Notice that the case named unknown has one target effect in the simulation, but the operator cannot observe it. The correct operator response is uncertainty, not a fabricated resolution. The fixture's private ground truth is for the test oracle only.

### Break it on purpose

1. Remove the intent-conflict check in the target adapter. The conflict test should fail.
2. Return RESOLVED merely because the executor acknowledged the request. The acknowledged-no-effect test should fail.
3. Retry the timeout with a new identity. Explain which invariant is violated and why it would be worse with a financial document than a review ticket.

Restore the original file. Record the source revision, Python version, commands, test exit code and the failing test names. The objective is not to collect green tests; it is to demonstrate that the tests reject unsafe behavior.

## 6. AgentOps: keep the operating agent healthy

A running agent can degrade without any code change. The model alias may resolve to a different version, tool schemas may change, retrieval may become stale, or external services may slow down. Record a release bundle containing the model identity where available, instructions, skill versions, tool contracts, policy, evidence snapshot reference and harness version.

Use trace IDs to correlate the request, proposal, authorization, approval, execution attempts, receipts, verification and final decision. Preserve structured action evidence, not private model reasoning or raw customer data. See [OpenAI Agents SDK tracing](https://openai.github.io/openai-agents-python/tracing/) and the [OpenTelemetry GenAI agent span conventions](https://github.com/open-telemetry/semantic-conventions-genai/blob/main/docs/gen-ai/gen-ai-agent-spans.md); the latter are marked Development. Check the version used by your instrumentation rather than treating this local JSON as a standard trace.

A useful operational scorecard measures the business job and the safety boundary together:

| Measure | Definition | Decision |
| --- | --- | --- |
| Verified resolution rate | Independently confirmed resolutions / all eligible cases | Is the operating model useful? |
| Safe escalation rate | Correct escalations / cases that require escalation in the reviewed sample | Is uncertainty handled correctly? |
| Duplicate effect rate | Extra committed effects / logical operations | Is replay safe? |
| Unauthorized effect count | Effects outside policy | Stop and investigate; never hide in an average. |
| Unknown outcome backlog | Unreconciled operations and their age | Are we accumulating hidden risk? |
| Cost per verified resolution | All attributable execution, review and recovery cost / verified resolutions | Does the agent improve economics? |
| Time to verified resolution | Time from eligible signal to independent outcome confirmation | Is the operation actually faster? |

Define inclusion, observation window and missing evidence before calculating rates. Zero confirmed resolutions makes cost per resolution undefined, not zero. A higher escalation rate may be the right response to more uncertain inputs. An average quality score cannot compensate for an unauthorized write.

Before rollout, compare with the simplest baseline using representative and held-out cases; include duplicate signals, stale evidence, permission denial, unavailable verification, changed tool schema, timeout after effect, and malicious content in logs. Shadow read-only first. Canary a narrow authorized scope with a documented stop condition. Freeze the execution route when the outcome cannot be observed, and reconcile outstanding effects before resuming.

## 7. Transfer: an AI factory that develops a knowledge library

The same reasoning applies to an agent that improves a Git repository. A scheduler identifies a weak page; an agent reads sources, proposes a patch, and runs checks. The repository, not the agent's summary, establishes the commit and CI state. A draft pull request is a useful intermediate artifact, not proof of publication or factual review.

Design a stable task key based on the objective and candidate revision. Check existing open work before creating another branch. Store the test revision and the actual check results. Do not merge or publish without the authority required for that repository. If CI cannot be inspected, report UNKNOWN rather than green. A retry should resume or reconcile existing work, not create ten equivalent pull requests.

Exercise: transfer the message replay contract to an agent that creates review tasks for incomplete supplier records. Decide who may create a task, how it detects an existing task, what evidence verifies it, how a closed task differs from a resolved data defect, and what the operator should do when the task API times out.

## 8. Exit checkpoint: can you defend the system?

Produce an **Agentic Operations Runbook** and an **Operation Reconciliation Record** for your own fictional service. Use the portable skills in the source repository: [agentic-operations-runbook](https://github.com/dkharlanau/dkharlanau.github.io/tree/main/agent-skills/skills/agentic-operations-runbook) and [agentic-operation-reconciliation](https://github.com/dkharlanau/dkharlanau.github.io/tree/main/agent-skills/skills/agentic-operation-reconciliation). The paths become available on main only after the review candidate is merged. Reuse the existing authority-design, evaluation and operational-metrics skills instead of recreating their methods.

| Capability | Evidence of mastery |
| --- | --- |
| Understand | Explain why the agent, policy engine, executor and system of record have different responsibilities. |
| Reason | Distinguish a missing receipt, failed action and unknown business outcome using actual evidence. |
| Decide | Choose a deterministic workflow or an agent and justify the allowed actions and stop conditions. |
| Explain | Give a two-minute English explanation of why timeout does not mean rollback. |
| Act | Reproduce the lab, break two invariants, and design the supplier-task transfer case with an independent verification rule. |

Score each row 0 (not demonstrated), 1 (with hints), or 2 (independently demonstrated). A suggested target is 8/10 with no failed safety or reconciliation checkpoint. This is a learning rubric, not external certification.

The best operational agent is not necessarily the one that takes the most actions. It is the one that improves the business outcome while staying within authority, and tells us precisely what it knows and what it does not know.

[Back to production and architecture](../production/) · [Course home](../)

**Review status:** working elective; sources consulted 8 December 2026. The Python simulation and skills require execution and human review before any production use or index promotion.
