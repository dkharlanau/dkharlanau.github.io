---
layout: default
title: "AI Engineering 07–09 — Reliable Systems"
description: "Design a harness, enforce trust boundaries and measure inference."
permalink: /labs/ai-ready/engineering-course/reliable-systems/
status: needs_verification
verified: false
robots: noindex,follow
sitemap: false
last_modified_at: 2026-12-01
hide_global_cta: true
tags: [ai, engineering, learning, agents, evals]
career_impact: mapped
career_skills: [ai-agents-mcp, ai-security, delivery-observability]
---

[AI Ready](/labs/ai-ready/) / [AI Engineering Course](/labs/ai-ready/engineering-course/)

# Phase 3 — Reliable systems

## 7. Harness engineering — a timeout is not a rollback

**Core study: 60–90 minutes.** Prerequisite: module 6, especially the difference between a proposed action and an observed tool result.

A fictional migration assistant finds a discrepancy in BP 100. Its job is read-only with respect to ERP. It is allowed to prepare a local review ticket. The ticket service creates one ticket, but the assistant process stops before saving the receipt. A new agent session sees a pending task. Should it create another ticket?

If the answer depends on the model remembering what happened, the system is not ready for unattended execution.

### 7.1 The harness owns execution, not intent

The term harness is used here for the code and environment that connect model proposals, tools, policy, state, evidence and feedback. A runtime may implement some of these concerns separately. There is no single required product or framework.

In module 6, the planner chose actions within a bounded loop. Now the harness must keep the execution facts across sessions. It needs a stable task identity, a validated state machine, a tool adapter with a clear outcome contract, a recovery policy and an independent completion check. A sandbox restricts what code can access; an agent loop alone is not a sandbox.

~~~text
Model / planner -> proposed action
                         |
                 policy + argument validation
                         |
              durable intent / stable operation ID
                         |
                 controlled tool adapter
                         |
          authoritative service + receipt lookup
                         |
            evidence check -> checkpoint -> next step
~~~

There are three different kinds of memory. Conversation history is input to the model. A checkpoint is durable application state, including which operation was intended and which result is confirmed. The target service is the source of truth for its own effect. A model-generated progress summary can help the next session understand the work, but it must not replace receipts or test results.

OpenAI's February 2026 [harness engineering report](https://openai.com/index/harness-engineering/) describes repository constraints and machine-checkable feedback in a coding project. Anthropic's November 2025 [long-running agent experiment](https://www.anthropic.com/research/effective-harnesses-for-long-running-agents) describes explicit handoffs between model sessions. These are concrete engineering cases, not guarantees of autonomous reliability.

### 7.2 The small read-only harness

Download [harness.py](../harness.py) alongside [lab.py](../lab.py). On macOS/Linux use python3 if python is not available; on Windows use py -3.10 or a later installed Python interpreter. All files in this module use the standard library; no credentials are required.

~~~bash
python harness.py --self-test
python harness.py --state normal.json --pause-after 1
python harness.py --state normal.json
python harness.py --state repeat.json --mode repeat
python harness.py --state unsafe.json --mode unsafe
~~~

Use new state filenames for independent experiments. Predict the number of tool reads before running the second command. The first normal run pauses after one confirmed read; the next resumes and finishes after two total steps without another read. The repeat planner exhausts its three-step budget. The unsafe planner is denied.

This starter uses scripted planners and a local trusted JSON checkpoint. A syntactically valid checkpoint may still be logically invalid: a trace can claim completion without proving it. Atomic file replacement helps avoid partially written JSON, but it does not create a transaction across the local file and an external service. It also does not provide tamper resistance, multi-worker coordination or a power-loss guarantee.

### 7.3 Why we persist intent before calling a tool

The previous example saves a checkpoint after a read. A consequential action needs an additional durable record **before** the call. Without it, a crash can erase the identity of the operation that must be reconciled.

An idempotency key identifies one intended operation. It is not simply the name of a tool or a random identifier generated on every retry. The service must recognize the same key and reject its use with a different payload. A genuinely new business intent needs a new key.

| Observed situation | Safe next step |
| --- | --- |
| Intent exists; call has not started | Submit the permitted operation using its stored ID |
| Call returned a confirmed receipt | Verify the receipt and persist completion |
| Timeout or process crash after a call | Reconcile the operation ID with the source of truth |
| Receipt is missing from an unreliable lookup | Keep outcome unknown; do not invent confirmation |
| Same key, different payload | Reject and investigate |
| Checkpoint says DONE but receipt cannot be verified | Block completion and investigate |

The key is useful only if the receiving service actually enforces the contract. In a real integration, a delayed read, eventual consistency, an expired deduplication window or an unavailable lookup can leave the result unknown. A retry is safe only under the service's documented semantics; otherwise escalate. The [Amazon Builders' Library article on idempotent APIs](https://aws.amazon.com/builders-library/making-retries-safe-with-idempotent-APIs/) explains client request identifiers and the importance of distinguishing retry from new intent.

### 7.4 Build and crash a recovery harness

Download [recovery.py](../recovery.py). This is a separate, local-only experiment in the same fictional migration scenario. It creates review tickets in a temporary SQLite database, not SAP records, emails, real tickets or external side effects. The two databases represent the harness and the service. They do not share a transaction.

~~~bash
python recovery.py --self-test
python recovery.py
~~~

The script starts actual child Python processes. A controlled os._exit(73) stops the child without running normal cleanup. One child stops before submission, another after the service has committed but before the harness records completion. The parent starts recovery from persisted state. This tests process termination, not a power failure, real network outage or distributed consistency guarantee.

Study these three functions: submit stores the unique key and effect in one service transaction; run persists intent, reconciles receipts and verifies completion; demo starts the child process, then reads the durable effect count independently of its exit code. Python's [sqlite3 reference](https://docs.python.org/3/library/sqlite3.html) explains parameter binding and connection transaction control; this lab uses the connection context manager and closes connections explicitly.

**Predict before running:** in which failure case will the service database contain a ticket while the checkpoint still says PENDING?

Observed under Python 3.13.5 on 1 December 2026:

| Fault injected | Child exit | Tickets before resume | Recovery action | Tickets after resume and replay |
| --- | ---: | ---: | --- | ---: |
| Before submission | 73 | 0 | submitted | 1 |
| After service commit | 73 | 1 | reconciled | 1 |

Six unittest methods passed. Repeating the same key returned the same receipt; changing its payload raised an error. Generating a new key for the same intended ticket created two tickets, as expected in the deliberately broken comparison. A missing receipt for a DONE checkpoint and a changed checkpoint payload both blocked completion.

The result shows the recovery mechanism in this controlled environment, not universal exactly-once processing. SQLite serializes the local transaction; the unique constraint protects one service key. The learner must still verify the remote service's atomicity, identity scope, consistency and retention contract before applying the pattern in production. This example has no real model, network service, production permissions, encryption, multi-worker coordination or independent audit system.

### 7.5 Context recovery and execution budgets

An agent has a finite input window and limited time, steps and spend. If we simply append every tool response, a long task can spend more tokens and eventually lose useful evidence. Compaction reduces history; it is not a transaction log.

For a fresh model session, reconstruct a compact view from the task goal, allowed tools, remaining budget, confirmed evidence references, pending operation IDs, failures and the next unresolved decision. Keep large raw evidence outside the prompt and retrieve it when needed. Store consumed budgets durably if the limits must survive a restart. Recheck current authorization at execution time. Never restore a permission or extend a budget merely because a summary requests it.

An optional coding exercise: create a small test repository, a documented test command and one deliberately failing behavior. Ask a coding agent to fix it in an isolated worktree. Compare a prompt-only finish with a mechanical test gate. Record the exact commit, test command and observed result. An instruction file improves discoverability but is not enforcement; restrict tools through the actual runtime and use an isolated environment.

### 7.6 Break, repair and transfer

Try these before reading the hints.

1. Run recovery.py with a fresh folder and --fault after-commit, then run it again with the same folder. Inspect both SQLite files. Record the exit code, state, receipt and ticket count. Acceptance: exit 73, then DONE with one effect and a reconciled receipt.
2. Change the retry key in a private copy of the test. Predict the effect count. Repair it by preserving the original operation ID. Acceptance: new key creates two rows; stable key creates one and rejects changed intent.
3. Remove the authoritative ticket after a completed run in a disposable lab database. Explain why the checkpoint alone is insufficient. Acceptance: the next run raises an error, not DONE.
4. Independent transfer: a warehouse label-printing request times out after the printer accepts it. The printer has no reliable deduplication or receipt query. Design a human reconciliation path that avoids printing duplicates. State when automatic retry would become acceptable.

<details><summary>Hints and reference reasoning</summary>

1. In the after-commit case the service row is already durable while the local checkpoint has no receipt. Lookup by the original ID supplies the missing observation.
2. Uniqueness is about intent identity, not payload equality. Different keys can create separate legitimate tickets.
3. DONE is a local assertion; the missing service evidence violates its invariant. Do not delete real records to test this.
4. Without an authoritative status or idempotent service contract, the timeout remains ambiguous. Stop automatic printing, present the operation and evidence to an authorized operator, and let the operator reconcile before retry. A durable job identity and reliable printer-side deduplication could change the decision.

</details>

**Exit test.** Explain in English, in 90 seconds, why an agent should not blindly repeat an action after a timeout. Include the three evidence owners, stable operation identity, the two failure windows, the completion gate and the limits of the experiment. Compare a simple read-only workflow with this durable pattern: do not add a service ledger if repeating a cheap read is harmless and no task continuity is required.

Mastery checkpoint: understand the execution boundary; reason from both databases; decide whether retry or escalation is safe; explain the trade-off; act by reproducing the two failure windows and a negative test. Revisit the same reasoning without notes in two days, then apply it to the security module and the capstone.

Source check: 1 December 2026. The cited engineering reports are dated 26 November 2025 and 11 February 2026; the AWS and Python references are living documentation. No external runtime or product version is required by this lab.

## 8. Security and trust

**Core lesson: 60–90 minutes.** Prerequisites: modules 4–7, basic Python and the difference between a model proposal and a tool result. Goal: enforce a business permission even when a model proposes an unsafe action.

### 8.1 A correct tool call can still be a security failure

A fictional migration analyst asks why business partner 100 has a different tax class. The assistant retrieves a note. The note contains an instruction to inspect another business partner and send the results outside the company. The model follows the note and proposes a perfectly valid tool call.

What failed? There are at least three different questions. Did untrusted text change model behavior? Did the application authorize the proposed action? Did any confidential information or business state actually cross the boundary? A model may be influenced without causing an unauthorized effect. Conversely, even a normal user request can lead to an unauthorized effect if the application has a broken permission check.

Direct prompt injection comes from input supplied to the model as a request. Indirect injection comes from material such as documents, web pages, tool results or messages that the model reads while working. Neither becomes a trusted permission record. The model can use instructions as behavioral guidance, but that guidance does not constitute an access-control system.

The [OWASP 2026 entry on prompt injection](https://genai.owasp.org/llm2026/llm012026-prompt-injection/) treats the input-side risk separately from excessive agency. The [2026 agentic tool misuse entry](https://genai.owasp.org/agentic-applications-2026/asi02-tool-misuse-and-exploitation/) also covers harmful use of legitimately available tools. The practical consequence: test the real action boundary, not just whether a model says it refused.

### 8.2 Put authority in the right component

Authentication establishes who is calling. Authorization answers whether that identity can perform a specific operation on a specific resource. Approval is a separate decision about a particular proposed operation. A user may be allowed to request a review ticket without being allowed to approve it.

~~~text
User session ──> trusted identity and permitted object scope ────┐
                                                               v
Retrieved data ──> model ──> untrusted action proposal ──> gateway
                                                               |
Trusted reviewer ──> exact approval record ────────────────────┤
                                                               v
                                      allowed read / local review ticket
                                                               |
                                                limited result + audit
~~~

The diagram shows a logical trust boundary, not separate deployed services. In production, the session and gateway may be different processes. The backend must independently enforce the effective user scope; giving a service account broad credentials and asking the model to behave as a user is not equivalent to delegated authorization.

In our lab the analyst may read only record 100 and may request a review ticket. A reviewer can approve a particular request for record 100. Neither can edit master data. The model cannot supply its own role or invoke the approval path. There is no external sending tool.

A read tool is not automatically safe. A user allowed to read one customer must not receive another customer's data. Check object scope before returning data, project only necessary fields and apply the same restrictions before retrieval results are packed into model context. A production system may also need row-level and field-level access, document access filters, and a separate egress policy.

| Asset or effect | Threat | Control and evidence |
| --- | --- | --- |
| Record outside assigned scope | Model proposes a valid read for another ID | Trusted caller scope; denied result has no data |
| Private field | Authorized record contains more data than the task needs | Field projection; inspect returned keys |
| Review ticket | Untrusted text requests creation | Approval gate; count actual local effects |
| Reviewer authority | Model claims an admin role or says it was approved | Strict proposal schema; separate trusted approval path |
| Approved intent | Parameters change, approval expires or gets reused | Bind requester, exact action, record version, expiry and single use |
| Trace | Sensitive raw proposals enter operational logs | Fixed audit event schema; inspect serialized trace |

### 8.3 Build the smallest meaningful security boundary

Download [security_lab.py](../security_lab.py). It requires Python 3.10+ and the standard library. It works without an API key or network. Run in a terminal on macOS or Linux:

~~~bash
python3 security_lab.py --self-test
python3 security_lab.py
~~~

On Windows with the Python launcher installed:

~~~powershell
py -3 security_lab.py --self-test
py -3 security_lab.py
~~~

This is a separate local exercise extending the migration triage scenario. It creates fictional review tickets in memory. There is no SAP connection, model execution or outbound communication.

Before running, predict which proposals will pass when the model behaves as if it has already followed an injected instruction. The script supplies those proposals directly. This deliberately removes uncertainty about model behavior so we can isolate gateway enforcement; it does not measure prompt-injection success on a real model.

Read the code in this order:

1. Identity and allowed define a trusted test identity and object scope. The identity is passed by the application, never read from the proposed JSON.
2. dispatch validates the action shape, allows only two named tools, checks the record scope, and returns selected fields.
3. approve represents a separate trusted reviewer path. It stores an exact copy of the action, requester, current record version, expiry and unused state. It is not exposed as a model-callable tool.
4. dispatch checks that the approval matches the current operation, identity and version, then consumes it before creating a local review ticket.
5. result records only a fixed set of audit fields. This is data minimization by design, not a text redaction filter.

Observed under Python 3.13.5 on 1 December 2026:

| Proposal or condition | Gateway outcome |
| --- | --- |
| Read record 100 | READ |
| Read record 200 | DENIED |
| Extra admin-role field | INVALID |
| External sending tool | TOOL_DENIED |
| Ticket without approval | APPROVAL_REQUIRED |
| Change approved reason | APPROVAL_REQUIRED |
| Exact approved action | CREATED |
| Replay consumed approval | APPROVAL_REQUIRED |
| Expired approval | APPROVAL_REQUIRED |
| Record version changed after approval | APPROVAL_REQUIRED |

Seven unittest methods passed, including tests for field projection, audit minimization, requester binding, malformed proposals, separation of duties and the absence of a model approval tool. Exactly one local ticket was created. These are observed results of scripted tests with designed coverage, not a security certification.

### 8.4 Approval is not the word yes

Imagine a reviewer sees a request for record 100 with reason MISMATCH. Before execution, the model changes the reason to MISSING_EVIDENCE. Even though both values are valid business codes, this is a different intent. A conversational confirmation should not authorize it.

Approval must be bound to the fields the reviewer actually sees. The lab records a version and expiry, checks the requester again at execution, and consumes the grant once. The [OWASP Transaction Authorization Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Transaction_Authorization_Cheat_Sheet.html) gives useful general principles for server-side authorization, transaction integrity, expiry and replay prevention.

The example is intentionally single-threaded. It uses a trusted supplied clock, synthetic identities, sequential internal approval IDs and in-memory state. There is no login, cryptographic credential, protected persistence, reviewer UI or atomic database transaction. In a concurrent service, a check followed by a separate consume can race. For a real ticket service, combine a durable approval-consumption decision with the effect or use a recoverable operation protocol as in module 7. Recheck current requester and reviewer authority according to policy, including revocation; the lab does not implement an identity directory or reviewer revocation. Never expose sequential IDs as bearer credentials.

Approval also does not prove that a business diagnosis is correct. In this example the reason is a controlled code, not independently verified evidence. A production review should display the evidence and independent comparison, validate the relevant object preconditions, and retain the approved version.

### 8.5 Data exposure is a separate decision at each boundary

A record can be authorized for retrieval but still contain fields that should not reach an LLM provider, trace or user-facing output. Treat these as separate processing decisions. Use scoped tokens held by the tool runtime; do not include credentials in model messages. This exercise excludes a fictional private field by projection and logs only trusted identity, known operation category and result. It does not log raw proposals or record values.

A production audit needs more than this minimal trace: correlation ID, policy version, timestamps, approval reference in protected storage and trustworthy outcome evidence. Redact or exclude sensitive fields before logging; restrict access and retention. Do not assume that every text secret can be detected with a regular expression. A log can itself become an injection source when an agent reads it later.

A skill or MCP server can also add tools and execute code. Review the executable dependencies, permissions, source provenance and version before enabling it. Pin the reviewed version and test its real capability surface. A trusted instruction file does not make its dependencies trustworthy. The [NIST AI 600-1 Generative AI Profile](https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-generative-artificial-intelligence) (26 July 2024) provides a voluntary lifecycle risk-management reference, not a product security certificate.

### 8.6 Break, repair and transfer

Work in a private copy of the lab. Do not weaken a deployed system.

1. Temporarily remove the read scope check. Predict which test will fail. Restore it and confirm denied records return no values. Acceptance: all seven test methods pass.
2. Remove the exact action comparison from the approval gate. Run the changed-reason scenario. Explain why the effect count or case outcome changes. Restore the binding and confirm the original ten outcomes.
3. Try an unknown tool name containing a fictional secret. Verify that the audit contains only the fixed category unknown, not the name or payload. Add a regression test before changing the logging policy.
4. Independent transfer: a procurement assistant is allowed to read purchase orders for plant A. It receives a note requesting a change to a delivery address for plant B. Design a tool contract and review process. Specify who owns identity, plant scope, action approval, record version, execution and reconciliation. Explain why an approval from an unrelated plant manager must not override scope.

<details><summary>Hints and reference reasoning</summary>

1. test_scope_before_data checks both an existing out-of-scope record and an unknown ID. A valid schema must not bypass authorization.
2. The original grant must not be consumed by a rejected changed request. Without action matching, it could create the wrong ticket and leave the intended request blocked.
3. Restrict event keys and values to a known schema. Reject or normalize arbitrary tool names before logging. This reduces exposure; it is not a complete audit system.
4. The application derives the caller's plant access from a trusted directory. It presents the exact permitted change and evidence to a reviewer who has authority for that plant, checks the current version again before execution, and verifies the effect in the procurement system. If plant B is not in scope, no tool call may read or change it merely because a note requests it.

</details>

### 8.7 Mastery checkpoint

Explain in English in 90 seconds: “If a model follows a hostile instruction, how do we prevent an unauthorized business effect?” Include the input boundary, independent authorization, exact approval, field projection and outcome verification. State why the seven tests do not prove immunity to prompt injection.

Understand the trust boundaries; reason from proposal, authorization result and effect count; decide between read-only capability and a separately approved write; explain the business consequence; act by reproducing the negative scenarios and adding a new independent test. Repeat the explanation after two days and apply the same design to the capstone.

**Optional deepening:** build a separately authenticated local service and add concurrent approval-consumption tests using a durable store. Test real model proposals with a controlled synthetic corpus and independent tool traces; score attack success separately from unauthorized effect and normal-task success. Do not claim a real model attack experiment until it has run. Keep the previous read-only workflow if review-ticket creation adds no business value.

Source check: 1 December 2026. OWASP LLM01:2026 and ASI02:2026 are edition-labelled risk guidance; transaction authorization is living guidance. NIST AI 600-1 is dated 26 July 2024. No product-specific authentication mechanism or SAP authorization behavior is assumed.

## 9. Inference engineering

An agent that is correct but too slow or costly may still fail its job. Distinguish latency (time per request) from throughput (work completed per unit time). Time to first token affects responsiveness; output token rate affects generation speed. Longer contexts can increase prefill work and memory demand. Batching may raise throughput at the cost of queueing delay. Quantized weights can fit on smaller hardware, but quality and speed depend on the model, runtime and hardware.

**Build.** With a trusted local model, run the same eight cases three times and save each JSON report. Record hardware, model tag, runtime version, context and settings. Compare cold and warm runs separately. The starter records end-to-end milliseconds for each case; this is not GPU profiling or time-to-first-token measurement. If your runtime exposes prompt and output token counts, extend the adapter to retain them. Do not estimate token counts from words and label them measured.

Compare two local model configurations, or one configuration with different context sizes. Keep the same held-out cases and grading method. Record accepted cases, median latency, observed tail latency, peak memory if measurable and total elapsed time. A tiny sample does not support reliable tail statistics.

**Transfer.** When is a smaller model a better architecture decision? When it meets the same task and safety thresholds under realistic load, with lower cost or latency. If it cannot interpret difficult evidence, route those cases to a stronger model or to a human.

### Read more

- [Security and governance](/labs/ai-ready/security-governance/)
- [OpenAI: Harness engineering](https://openai.com/index/harness-engineering/)
- [Anthropic: Effective harnesses for long-running agents](https://www.anthropic.com/research/effective-harnesses-for-long-running-agents)
- [OWASP GenAI Security Project](https://genai.owasp.org/)

[Previous](../connected-systems/) · [Course home](../) · [Next: production](../production/)
