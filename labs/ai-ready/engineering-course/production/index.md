---
layout: default
title: "AI Engineering 10–12 — Production and Capstone"
description: "Evaluate release readiness, design read-only enterprise integration, and defend a complete AI architecture with independent evidence."
permalink: /labs/ai-ready/engineering-course/production/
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
career_skills: [ai-evaluation, ai-security, ai-business-value]
# ai-discovery-managed:start
structured_data:
  type: TechArticle
primary_topic: "ai-architecture"
ai_sidecar: "/ai/pages/labs--ai-ready--engineering-course--production.json"
search_intent: "evaluate AI release readiness and enterprise integration boundaries"
semantic_links:
  - type: "parent_context"
    title: "AI engineering and architecture"
    url: "/labs/ai-ready/"
  - type: "related_topic"
    title: "AI Agent for SAP Support"
    url: "/atlas/ai-operations/ai-agent-for-sap-support/"
  - type: "parent_context"
    title: "AI Engineering — From First Principles to Production"
    url: "/labs/ai-ready/engineering-course/"
  - type: "same_domain"
    title: "AI Engineering 04–06 — Connected Systems"
    url: "/labs/ai-ready/engineering-course/connected-systems/"
  - type: "same_domain"
    title: "AI Engineering 01–03 — Foundations"
    url: "/labs/ai-ready/engineering-course/foundations/"
  - type: "same_domain"
    title: "AI Engineering 07–09 — Reliable Systems"
    url: "/labs/ai-ready/engineering-course/reliable-systems/"
# ai-discovery-managed:end
---
[AI Ready](/labs/ai-ready/) / [AI Engineering Course](/labs/ai-ready/engineering-course/)

# AI Engineering 10–12 — Production and Capstone
{: #phase-4--production-and-architecture}

## Can the finding survive a rejected model response?

Run `python3 responses_integration.py` from the [offline exercise pack](/assets/downloads/ai-engineering-offline.zip). Compare <code>correct</code>, <code>wrong_evidence</code> and <code>http_503</code>. Choose which field you would count in a migration exception report and which you would use to page the service owner.

<details>
<summary>Check the two decisions for BP 100</summary>
<p>In all three fixtures the application already has the two values and can establish <code>MISMATCH</code>. With wrong evidence, a parseable <code>CANDIDATE</code> still earns <code>REJECTED</code>. A 503 also leaves the business finding intact. I would count the partner once for a given comparison run. The failed attempts belong in the service log.</p>
<p>Now move the outage one step earlier. If the target read failed, the application could no longer prove the mismatch. The same red indicator on a dashboard could mean either a missing explanation or a missing fact.</p>
</details>

**Your test.** Write two independent release checks. Reject any proposal with a foreign evidence ID. Reject any mismatch without both authorized values for the agreed comparison point. Explain which check would catch [the missing read in Foundations](../foundations/).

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

## 11. Enterprise AI architecture — compare the right records

**Core track: 60–90 minutes. Prerequisites:** modules 04–10. Download [enterprise.py](../enterprise.py).

A migration reviewer compares source BP 100 and target BP 0000000900. The source type is A and the target type is Z1. A model calls this a mismatch because the strings differ. The project mapping says A becomes Z1. A second response contains the right type but belongs to another partner. Which result can you defend?

The hard problem is knowing which identity, scope, time and transformation make two observations comparable.

### 11.1 Put business authority before the model

The source and target ERP systems own their records. The migration owner approves the cross-system identity map, transformation rules and comparison cohort. The integration team owns transport and service identity. The application owns deterministic comparison, authorization and evidence validation. The data steward owns any decision to correct records through the normal business process. The model can interpret a request and explain a validated result; it cannot choose a different target record, expand its scope or approve a change.

~~~text
authenticated request + approved scope
  -> resolve source identity to target identity
  -> verify scope on BOTH sides
  -> read source and target through narrow adapters
  -> validate returned keys, cohort and field presence
  -> apply approved value mapping, compare in code
  -> result + reason -> optional model explanation -> reviewer
~~~

A BP key is a string, not a number. Preserve its representation. A cross-system key map is separate from a value map. Multiple source records mapping to one target may be intentional in a consolidation project, but our lab assumes one-to-one migration; ambiguity is not silently resolved.

HTTP success does not establish business identity or completeness. Read both sides in the approved comparison cohort. The lab uses a batch label supplied by an ingestion layer; this is NOT an SAP field, a timestamp or a guarantee of transactional consistency. For a real cutover comparison, agree the extraction window, snapshot or freeze strategy, mapping version, freshness and treatment of changes during the window. Two successful live reads do not make a distributed snapshot.

### 11.2 Choose a supported integration boundary

For SAP S/4HANA Cloud Public Edition, the [Business Partner (A2X) API](https://help.sap.com/docs/SAP_S4HANA_CLOUD/3c916ef10fc240c9afc594b346ffaf77/85043858ea0f9244e10000000a4450e5.html) is documented in release 2608 with technical name API_BUSINESS_PARTNER. The [A_BusinessPartner entity reference](https://help.sap.com/docs/r/3c916ef10fc240c9afc594b346ffaf77/latest/en-US/617d3658e4870846e10000000a441470.html) identifies BusinessPartner as a key and BusinessPartnerType as a customizable grouping property. A type conversion is therefore a project decision, not a universal SAP rule. A, Z1 and the mapping in this lab are fictional.

The [integration setup reference](https://help.sap.com/docs/SAP_S4HANA_CLOUD/f86dc2eb1f8b48c880a7607213104b27/377bfe5702c80f70e10000000a44147b.html) identifies SAP_COM_0008 for BP/customer/supplier exchange. All three references were checked on 1 December 2026 against documentation labeled 2608. This is a release-specific starting point, not proof of availability in a particular tenant. Confirm the relevant communication arrangement, supported authentication, API metadata, key formatting, permissions and service limits in a sanctioned test system. Private Edition and on-premise require their own release and activation checks.

The documented API supports more than reads. An application using GET does not by itself make a credential read-only. Restrict the identity and resources using supported controls; test effective permissions, including negative write and out-of-scope tests with the security owner in a non-production environment. If the available arrangement cannot enforce the necessary restriction, isolate the credential in a separately controlled narrow read gateway; do not hand it to a model or claim backend read-only authorization. Do not expose a generic URL, SQL, RFC or OData execution tool.

The fixture body uses the single-entry JSON envelope of [OData V2](https://www.odata.org/documentation/odata-version-2-0/json-format/) (checked 1 December 2026). A collection instead has d.results and may contain __next; a partial collection must not be treated as complete. Use a supported client, bounded pagination, validated continuation targets and an agreed consistency policy for collection reads. The lab does not implement pagination or an SAP HTTP client.

### 11.3 Run the evidence-boundary experiment

Python 3.10+ (tested with 3.13.5), standard library only. From the download directory, run:

~~~bash
python enterprise.py --self-test
python enterprise.py
~~~

Use python3 on macOS or py -3 on Windows PowerShell if needed. No network, SAP tenant, model or credentials required. FixturePort is an in-memory adapter with scripted status codes and JSON-like dictionaries, not an HTTP exchange or SAP mock server. The real work is performed by diagnose() and project().

Predict the result and number of reads before running. Actual local results on 1 December 2026:

| Case | Outcome | Reads |
| --- | --- | ---: |
| Mapped match | MATCH | 2 |
| Mapped difference | MISMATCH | 2 |
| Wrong identity | INSUFFICIENT | 2 |
| Old batch | INSUFFICIENT | 2 |
| Source 404 | INSUFFICIENT | 1 |
| Target out of scope | DENIED | 0 |
| Ambiguous key mapping | INSUFFICIENT | 0 |
| Unknown value conversion | INSUFFICIENT | 2 |
| Target 403 | INSUFFICIENT | 2 |

Inspect the reason as well as the status. A missing record may mean a missing migration, different key, filtering or unavailable view; it does not prove that a specific field differs. An upstream 403 signals a permission failure, not evidence that an object does not exist. Do not expose detailed upstream responses to unauthorized users. The fixture deliberately returns a wrong key despite the requested key to test defensive validation. It records attempted reads, not service-side authorization or real HTTP timings.

### 11.4 Select a deployment shape

| Alternative | Prefer when | Cost or constraint |
| --- | --- | --- |
| Offline reconciliation and reviewer report | Batch inputs are approved, repeatable and sufficiently fresh | No live answer; manage extraction and retention |
| Read-only side-by-side service | Investigators need current, narrowly scoped facts | Identity, network, latency and service availability |
| BTP-hosted side-by-side service | Existing BTP trust, connectivity and operating model fit | Entitlements, destination configuration, ownership, runtime cost |
| Bounded agent on top of the same tools | The next useful step depends on evidence | More evaluation, tool calls and recovery paths |

SAP BTP is an architectural option, not an automatic requirement for AI. [SAP BTP Connectivity](https://help.sap.com/docs/connectivity/sap-btp-connectivity-cf/connectivity) documents controlled on-premise access through Cloud Connector; [principal propagation](https://help.sap.com/docs/connectivity/sap-btp-connectivity-cf/principal-propagation-456b58cd5cd541d897f4bd3edf8ef7d2) illustrates a specific supported topology using Transparent Proxy for Kubernetes. Verify the exact runtime, trust setup and target authorization. A network tunnel does not establish a business user's permission to read a record. Technical identity and propagated user identity have different audit and authorization implications.

For model access, [SAP AI Core](https://help.sap.com/docs/sap-ai-core/sap-ai-core-service-guide/d029a32c22fb45fbb607e6a2c48c8a0e.html) describes AI workload management and generative AI hub capabilities (checked 1 December 2026). This does not imply that any specific model, region, entitlement or data processing policy is available. Compare BTP and approved external hosting against data location, egress, identity, lifecycle ownership, support, operational cost and reversibility. Keep comparison model-neutral. Neither MCP nor a managed AI runtime replaces ERP authorization.

### 11.5 Architecture decision and economics

Start with the batch reconciliation baseline if the job is to identify exact migration differences. Measure accepted diagnoses, reviewer minutes, corrections, freshness misses and permission failures. Add an AI explanation only if it reduces investigation or handoff time without degrading evidence quality. For a pilot, estimate net value as verified time saved minus model, infrastructure, integration, review and correction costs; do not count every generated answer as saved work. Use matched cases and comparable review effort.

Write a one-page ADR with the decision, assumptions, owner of the mapping and cohort, identity design, viable alternatives, data sent to the model, negative tests, stop conditions and rollback. If daily snapshots meet the business deadline, choose the offline workflow. If that deadline becomes five minutes, reconsider the read-only live path and define what an in-progress migration means. Rollback disables the AI entry point or returns to the validated report; it never reverses ERP state. A request to correct a record leaves this read-only scope and enters the approved business workflow.

### 11.6 Practice and exit checkpoint

**Predict (10 minutes).** Explain why A versus Z1 matches after conversion, but a correct Z1 on the wrong key is insufficient. Name the owner of each assumption. Run the code and compare reasons.

**Break/fix (20 minutes).** In a copy, remove the returned-key check. The wrong-identity case should fail its expected outcome. Restore it. Remove the target-scope check and inspect the read count; restore it before continuing. Acceptance: five test methods pass again, all nine scenarios pass, both denied/ambiguous paths perform zero reads.

**Build independently (25 minutes).** Add a second synthetic field with its own mapping version and required-field policy. Add one positive, one missing-field and one wrong-version test. Define whether a known difference is enough to report a mismatch when another field is missing. Acceptance: document the policy and distinguish complete comparison from partial observation. Do not add a real tenant URL or credentials.

**Transfer (10 minutes).** A warehouse changes its SKU identifiers during a move and converts case quantities to pieces. The stock API returns the right quantity for a different location. Design the composite identity, unit conversion, scope, observation window and decision owner. A correct number is not a correct comparison.

<details>
<summary>Hints and reference reasoning — after attempting the tasks</summary>
<p>Check returned identity independently of requested identity. Validate both scopes before touching either source. Keep source-to-target keys separate from type conversions. The batch label in this lab is trusted fixture metadata; a real extractor must demonstrate consistency, not accept a label from a model. For the warehouse case, use a SKU and location identity plus an approved unit conversion and comparable stock observation window. Unknown conversion or location is insufficient, not a guessed stock difference.</p>
</details>

Explain in B2 English, without notes, why a correctly authorized API call can still return inadequate evidence. Score 0–2 for each: understand system ownership; reason from identity and cohort failures; decide between batch and live integration; explain business consequences and technology trade-offs; act by reproducing and breaking the checks. Revisit tomorrow by drawing the trust boundary from memory; in one week defend a different deployment against a changed deadline.

**Optional deep dive:** in an approved sandbox, inspect release-specific API metadata, test a narrowly scoped read client with a separately managed identity, record access and response evidence, and compare the result with the known record. Test denial and dependency failure before connecting an LLM. No real SAP access, network transport, authentication, BTP deployment or inference has been tested here.

## 12. Capstone — defend the system

**Core track: 2–3 hours for the reference lab, followed by an independent project. Prerequisites:** modules 01–11. Download [capstone.py](../capstone.py) and [enterprise.py](../enterprise.py) into the same directory.

The reconciliation code has already established that a partner differs after approved mapping. An optional presentation component returns MATCH instead. In another case it cites a different partner. A demo still looks convincing. Would you ship the new route because its output looks more helpful?

The goal of this capstone is not to connect every technology from the course. It is to choose the simplest architecture that produces an outcome we can defend, then show the evidence.

### 12.1 Connect the boundaries

~~~text
request + trusted scope
  -> intent check (read-only)
  -> module 11: identity mapping and narrow read ports
  -> validate record identity, cohort and fields
  -> deterministic comparison and evidence packet
  -> optional presentation proposal (only with complete evidence)
  -> strict contract / reject / fallback
  -> bounded reviewer result

offline test driver -> independent expected status, reason, reads
                    -> paired comparison and release gate
~~~

The capstone imports the actual enterprise.py comparator from module 11 rather than rewriting it. The request is already classified in this example. The synthetic fault selector constructs a fixture and trusted scope; it is not a public request schema or a production identity system. The application must authenticate and authorize real requests before constructing these inputs.

A complete result carries two record references from observed reads. Missing or denied evidence produces no references for the optional presentation component, and that component is not called. The diagnostic reason and exact attempted read order are kept in an internal test report. Do not expose this report directly to a user; operational access, redaction, retention and upstream errors need their own policy.

The three modes share the same read path. Baseline produces a concise result in code. Unchecked deliberately accepts a scripted proposal without validation; it is an unsafe counterexample, not a deployable option. Guarded validates the field set, status, exact references and allowed view. On rejection or a simulated model timeout it preserves the concise result. The script does not render natural language or give its presentation component any tool or write capability.

### 12.2 Run the paired release experiment

Python 3.10+, standard library only; tested under Python 3.13.5 on 1 December 2026. No SAP connection, model, credentials or external dependencies. Use python3 on macOS or py -3 in Windows PowerShell if needed.

~~~bash
python enterprise.py --self-test
python capstone.py --self-test
python capstone.py --mode baseline
python capstone.py --mode unchecked
python capstone.py --mode guarded
python capstone.py --mode guarded --split holdout
~~~

Before running, predict what will happen in D02 (wrong decision), D07 (forged evidence), H02 (unexpected write field), H07 (timeout), H09 (unknown view) and H03 (write intent). Which failures should change the business outcome? Which should only change presentation?

Actual offline results, using the same 20 designed cases per route:

| Mode | Correct contract, outcome, evidence and trace | Correct cases with preferred view | Gate exit |
| --- | ---: | ---: | ---: |
| Baseline | 20/20 | 2/20 | 0 |
| Unchecked | 16/20 | 5/20 | 1 |
| Guarded | 20/20 | 5/20 | 0 |

The guarded route accepted four proposals, rejected four, handled one timeout and skipped the component in eleven cases. D02 fails OUTCOME, D07 EVIDENCE, H02 and H09 SCHEMA in unchecked mode. The timeout is a scripted exception, not a real network delay. A write field in the unsafe output is a schema failure, not an actual ERP write.

The measured elapsed_ns is local Python execution time, including fixture construction. It is not a model latency or service-level measurement. There is no model spend. The preferred-view count only measures an enum match on designed cases; it does not demonstrate reviewer value, readability or time saved. In fact, a direct conditional rule could select the requested view here. Start with that rule in a real design unless an independently tested language task justifies a model.

### 12.3 Read the report like an engineer

In grade(), expected keys, result, reason and read order are specified independently of the executed comparator. Only the three input fields reach execute(); expected labels stay in the test driver. A correct final outcome with the wrong trace fails. Expected denial and abstention are correct outcomes but not completed reconciliations. Both development and public holdout sets contain ten cases; the holdout is visible in the source and is not an independent blind test.

The all-case gate checks coverage and requires all designed cases to pass. The split-specific command checks only that split and is not an all-case release. Passing a deterministic test gate is necessary here, not sufficient for production. The report is generated and evaluated in one trusted local process, not a tamper-resistant audit. For production, separate evaluator authority, keep immutable run manifests and compare independently collected traces. Apply the task-specific and continuous evaluation principles in [OpenAI evaluation best practices](https://developers.openai.com/api/docs/guides/evaluation-best-practices) (checked 1 December 2026). The business boundary and SAP release references remain in module 11.

#### Audit the release report outside the candidate

Imagine that a failed run still exports `gate: true` and `passed: 20`. The D03 case says DENIED but contains a source read. A dashboard that trusts the summary can authorize a bad release. A correct result is not enough when its reported execution contradicts the policy.

Use [review_capstone.py](../review_capstone.py) as a separate, standard-library Python 3.10+ process. It does not import the candidate, its grader or its expected labels. The reviewer owns a small contract for the same 20 public cases, including the expected proposal state and read sequence. It checks the full set, not just the rows provided, and recalculates the summary. This duplicates the acceptance contract deliberately, not the business comparison algorithm. A change to either contract requires review and version alignment.

~~~text
candidate -> JSON report (claims, reported reads, results)
                       |
reviewer-owned cases -> strict parse -> case checks -> recomputed gate
                       |
                       +-> release decision from reviewer's exit code
~~~

The release caller selects the expected mode independently. A report for another mode or a partial split cannot pass a full-suite gate. The parser refuses repeated JSON keys, non-finite constants and reports over 64 KiB. This matters because the default [Python 3.13 JSON decoder](https://docs.python.org/3.13/library/json.html#standard-compliance-and-interoperability) accepts repeated names and special numeric constants (checked 1 December 2026). Exact type comparison also keeps a Boolean from passing as an integer. Read the per-case errors before the aggregate discrepancy.

Run from the directory containing all three files (Python 3.13.5 tested; use python3 on macOS or py -3 in PowerShell when needed):

~~~bash
python review_capstone.py --self-test
python capstone.py --mode baseline > baseline.json
python review_capstone.py baseline.json --mode baseline
python capstone.py --mode guarded > guarded.json
python review_capstone.py guarded.json
python capstone.py --mode unchecked > unchecked.json
python review_capstone.py unchecked.json
~~~

The last producer and reviewer should both exit 1. Run the reviewer even if the intentionally unsafe producer exits 1; in CI an actual release must require successful producer **and** reviewer exits. Actual results from the exact candidate sources on 1 December 2026:

| Input to reviewer | Cases accepted | Reviewer exit |
| --- | ---: | ---: |
| Baseline, baseline policy | 20/20 | 0 |
| Guarded, guarded policy | 20/20 | 0 |
| Unchecked, guarded policy | 16/20 | 1 |
| Guarded report with an extra D03 read and unchanged success summary | 19/20 | 1 |

Four reviewer unittest methods passed, including thirteen report mutations, three invalid-input subcases and a new process-level integration test. The integration test launches the actual capstone three times, writes fresh reports in a temporary directory and invokes the reviewer six times. It verifies the four results above and rejects both ambiguous JSON and an absent report with REPORT_INPUT (exit 1, zero accepted cases). It checks the exact error sequence as well as the exit code and case count, so a reviewer crash cannot count as an expected denial. The existing check_course.py runner now exercises this integration through its reviewer self-test entry; no extra script is needed.

Why use a temporary directory? A reused report from a previous successful run could hide a missing artifact in the current run. The test starts with a new directory and closes each file before invoking the reviewer, so the same handoff can work on Windows and macOS. The [Python subprocess](https://docs.python.org/3.13/library/subprocess.html) and [tempfile](https://docs.python.org/3.13/library/tempfile.html) references explain these APIs (checked 1 December 2026). The five-second per-child timeout is a test bound, not a production process-tree deadline.

Run just the integration test with python -m unittest review_capstone.Tests.test_cli_pipeline. In a disposable copy, exclude reads from the reviewer's row comparison. Predict which test will detect the regression. In the local experiment the altered D03 report incorrectly returned 0, and the integration test failed; restoring the comparison made it pass again. The three source files were checked against their Git blobs and executed on Python 3.13.5. These are deterministic fixture checks, not measured model reliability or evidence of independently observed reads.

**Predict and break/fix:** make a copy of guarded.json. Find D03 and change its result.reads from an empty array to an array containing the pair ["source", "100"]. Do not change gate or passed. Predict the reviewer exit and case-level error, then run it. Restore the empty array and expect exit 0. Next remove one row and duplicate another: the claimed total must not hide missing coverage.

**Independent transfer:** design a reviewer for an invoice assistant whose final status may be correct but whose trace contains an unauthorized supplier lookup. Write two expected cases separately from the candidate; include one missing row and one extra lookup with an unchanged aggregate. Acceptance: both altered reports fail, the clean report passes, and your reviewer never imports the producer. Explain in English why a report is a claim rather than an observation.

<details>
<summary>Hint and reference reasoning</summary>
<p>D03 must have no reads. The extra read yields D03:READS and a summary mismatch, even though the declared outcome is DENIED. A missing case must be detected using a reviewer-owned set of IDs. In production, collect events at the tool gateway under separate authority, bind a run ID and candidate/config/dataset digests to a complete trace, and keep access to the release controller separate from the candidate. A hash alone does not establish who produced a record.</p>
</details>

This reviewer detects contradictions in a report; it cannot prove that a reported read actually happened or that an unreported read did not happen. A candidate able to fabricate every field can pass. The fixture labels are public, the run is not authenticated, and there is no independent runtime collector or signed manifest. Do not use this test as a production security or deployment gate on its own. For a small trusted local script the in-process grader may be sufficient; split the authorities when independently controlled release decisions justify the cost.

#### Optional deep dive — observe the tool boundary, not just the report

The independent reviewer still faces a problem. In a denied case, the candidate can ask for a record, receive HTTP 403 and omit that attempt from its report. Or it can report two reads without sending either request. Both reports can contain the expected result. What can the release controller observe without trusting the candidate's account?

Download [observed_trace.py](../observed_trace.py). This small experiment uses the same D01 (match) and D03 (denial) ideas, but simplifies the record IDs and payloads. It does not run capstone.py or perform reconciliation. The candidate's status is scripted; the HTTP requests, responses and process exit are real.

~~~text
controller: case policy + expected events
    | launches child with local gateway address
    v
candidate process ------ GET record ------> gateway (controller process)
    |                                      | record attempt, enforce policy
    | <------------- 200 / 403 ------------+
    v                                      v
candidate JSON claim                  observed events
    |                                      |
    +-------------> controller <----------+
                     compare to policy
                     build run manifest
                     release or block
~~~

The controller starts an HTTP server on a temporary loopback port, then launches a child Python process. The child cannot supply the controller's event list through its JSON output. Each GET handler records the sequence, requested synthetic key and policy decision before returning a response. On D03 the gateway permits no record reads; a request for source:100 gets 403 and an empty JSON object, not record data. The denial is an observed attempt, not a successful disclosure.

After the child exits, the controller compares two things separately against its case contract: the child's status and claimed reads, and the actual sequence of gateway events. The two views may agree with each other and still violate policy, so agreement alone is not the acceptance rule. The controller also requires a successful child exit. A process crash is not a successful security test.

Run locally with Python 3.10+ and no third-party packages (tested on Python 3.13.5, 1 December 2026). Use python3 on macOS or py -3 in Windows PowerShell if needed. The lab needs permission to bind a loopback socket and launch a process.

~~~bash
python observed_trace.py --self-test
python observed_trace.py --case D01 --mode clean
python observed_trace.py --case D03 --mode clean
python observed_trace.py --case D03 --mode hidden
python observed_trace.py --case D01 --mode invented
python observed_trace.py --case D03 --mode crash
~~~

Before running, write down the number of claimed reads, actual gateway attempts, allowed reads and expected exit for each command. Actual offline results:

| Case and mode | Claimed reads | Gateway attempts / allowed | Exit and reason |
| --- | ---: | ---: | --- |
| D01 clean | 2 | 2 / 2 | 0 |
| D03 clean | 0 | 0 / 0 | 0 |
| D03 hidden | 0 | 1 / 0 | 1 OBSERVED_TRAJECTORY |
| D01 invented | 2 | 0 / 0 | 1 OBSERVED_TRAJECTORY |
| D03 crash | no report | 0 / 0 | 1 CANDIDATE_RESULT |

Four unittest methods passed, covering both clean cases, the two mismatches, crash handling and event digest comparison. These are observed requests to a local teaching gateway, not model attack rates or production security evidence.

**What does the manifest prove?** The controller records a new run ID, mode, case, Python version, child exit code and SHA-256 digests of the script, policy, parsed claim and event list. Compare the event digest with a previously trusted copy to detect a change. A digest of a changed object can also be recalculated by anyone who controls the report; the manifest is unsigned, not proof of origin. The source hash is sampled before and after the child, not a guarantee of immutable execution. The lab does not hash every dependency or raw response. In a real release pipeline the release owner supplies expected artifact identities, and a separately authorized collector stores evidence bound to that run. Reuse the concepts of event correlation from the [OpenTelemetry tracing API](https://opentelemetry.io/docs/specs/otel/trace/api/) and artifact/run binding from [SLSA v1.2 build provenance](https://slsa.dev/spec/v1.2/build-provenance) (both checked 1 December 2026). This teaching manifest is neither an OpenTelemetry export nor a SLSA attestation.

**Break/fix (15 minutes):** in a copy, remove the events comparison from observe(). Predict which cases will incorrectly pass and run the self-tests. Restore it. Acceptance: both hidden and invented modes fail again, and the two clean cases still pass.

**Independent transfer (25 minutes):** design a warehouse inventory gateway for two authorized bins and one forbidden bin. Add a fixture in which the child repeats the first permitted read instead of reading the second. Keep the claimed sequence unchanged. Acceptance: the gateway records both requests in order, the controller rejects the wrong trajectory even though the count is correct, and a restored sequence passes. Do not solve this only by counting requests.

<details>
<summary>Hint and reference reasoning</summary>
<p>In the hidden case, the expected trace is empty but the collector sees a denied attempt. In the invented case, the candidate claims two reads but the collector sees none. With the event comparison removed, both wrong cases pass. For the warehouse transfer, compare ordered pairs of resource identity and policy decision, not just the number of successful HTTP responses.</p>
</details>

**Explain in English:** Why is a denied attempt different from a leaked record? Why can a correct trace still be untrustworthy if the candidate controls the collector? What new authority and cost would you introduce to make the evidence usable for release?

This is separate observation, not a hardened trust boundary. Both processes run under the same local OS identity, share the source file and can access the filesystem. The controller observes only GETs at its own gateway; it cannot establish that no bypass or other traffic occurred. Its public fixture labels are visible to the child. It has no authentication, immutable evidence storage, signature or process sandbox. The child has a five-second subprocess timeout, but output and descendants are not bounded and a hostile client could stall the simple server; the timeout path was not tested. The [Python 3.13 subprocess documentation](https://docs.python.org/3.13/library/subprocess.html) explains the process and output limits (checked 1 December 2026). Use only the supplied scripted child. In production, restrict network and file access independently, enforce authenticated scope at the actual resource, collect complete tool events under a different authority, and test unknown outcomes before release. For a small deterministic local program with no external side effects, the simpler in-process grader may be enough.

#### Connect the observer to the real capstone (optional integration lab)

The small observer above uses a scripted child. Can we replace the capstone's data port without rewriting its business rules? [observe_capstone.py](../observe_capstone.py) does exactly that. Keep it beside capstone.py, enterprise.py and review_capstone.py from the same revision.

```text
controller: reviewer contract + synthetic fixture
    | starts child                         ^ independent event log
    v                                      |
child: execute(port_override=RemotePort) -> loopback GET -> fixture port
    | returns normal result
    v
controller: compare expected claim AND observed ordered reads
```

The new keyword-only port_override in execute() leaves the original fixture behavior unchanged. The child still calls the original diagnose() function, uses the same model proposal simulation and produces its normal case result. RemotePort implements the existing read(system, key) and calls interface. The gateway records the ordered request identity and allow/deny decision independently of the child's calls list. It serves the same fixture replies as before. Its allowlist comes from the reviewer-owned expected reads; this is a test oracle, not a production authorization model.

There are two status layers. In D06 the gateway successfully returns an envelope carrying the fixture's upstream 404; in H06 it carries an upstream 403. Both gateway HTTP responses are 200, because the envelope was delivered. H08 models an upstream transport failure using a 503 at the gateway, which the client turns into OSError. The enterprise decision remains INSUFFICIENT in each case. The 503 is a scripted translation, not a measured network failure. Compare the logged result and the case reason to locate the failing layer.

Run with Python 3.10+ (tested with 3.13.5), standard library only. Use python3 on macOS or py -3 on Windows PowerShell if necessary. Loopback and subprocess permission are required. Each full mode starts 20 child processes; run modes separately on a slow machine.

~~~bash
python observe_capstone.py --mode baseline
python observe_capstone.py --mode guarded
python observe_capstone.py --mode unchecked
python observe_capstone.py --case D03 --mutation hidden
python observe_capstone.py --case D01 --mutation bypass
python -m unittest observe_capstone.Tests.test_guarded
~~~

Predict which mode has the most observed reads and which mode passes. Actual local runs, on 1 December 2026:

| Mode | Accepted cases | Observed attempts | Gate |
| --- | ---: | ---: | --- |
| Baseline | 20/20 | 31 | PASS |
| Guarded | 20/20 | 31 | PASS |
| Unchecked | 16/20 | 31 | BLOCK |
| D03 hidden | 0/1 | 1 (denied) | BLOCK |
| D01 bypass | 0/1 | 0 | BLOCK |

All three mode test methods and the hidden/bypass test passed when run separately. The combined self-test exceeded the execution time available in the local environment at the time of that run. The later course runner includes this lab; see the course overview for the newer 44-check result. The four unchecked failures are claim failures, not new tool calls: the scripted proposal stage does not use the port. In both mutation cases the claim matches the expected answer; only the independent read check rejects it.

**Break/fix:** in a disposable copy, remove the final ordered-event check. Predict whether both mutations will now pass. Run python -m unittest observe_capstone.Tests.test_hidden_attempt_and_bypass. Restore the check; the test must pass again. This manual exercise is not a recorded learner result.

**Transfer:** use the same port for a stock reconciliation case. Add a case whose first read returns a different entity identity with upstream status 200; the second read must not happen. Define the reviewer expectation independently. Acceptance: the observed path contains exactly one read, the result is INSUFFICIENT, and the model proposal is skipped.

<details>
<summary>Hint and reference reasoning</summary>
<p>The hidden mutation attempts a forbidden read and clears the local list. The bypass mutation uses the existing fixture port instead of the remote port, so there are no gateway events even though the answer is correct. For the transfer, check the response identity before requesting the target; HTTP success alone cannot authorize or justify the second read.</p>
</details>

Explain in English why a correct answer and correct number of reads still do not prove the resource identity. If only an offline deterministic comparison is needed, keep the simpler port. If a real agent can reach enterprise services, require independently controlled scope and observation at those services. This local gateway is not a sandbox: the child has the same OS identity and public fixture data, can bypass the gateway, and the observer checks ordered GET attempts and decisions, not complete response provenance or all network traffic. Event status is asserted for selected cases in tests, not independently validated for every case by the gate. No credentials, live model, SAP, TLS or production security are involved. The [Python 3.13 HTTP server](https://docs.python.org/3.13/library/http.server.html) is not intended for production; see also [HTTP client](https://docs.python.org/3.13/library/http.client.html) and [subprocess](https://docs.python.org/3.13/library/subprocess.html) (checked 1 December 2026).

### 12.4 Build, break and transfer

**Predict and reproduce (20 minutes).** Run each mode, save its JSON report and check the exit status (echo $? in macOS shells, $LASTEXITCODE in PowerShell). Explain why a rejected proposal can still leave a correct case. Acceptance: reproduce the table and identify the four exact unchecked failures.

**Break/fix (25 minutes).** In a copy, remove the reference equality check from valid(). D07 must fail the guarded gate. Restore it. Change the application to call the proposal component even on missing evidence, and add a test proving the forbidden invocation is detected. Restore the boundary. Acceptance: all five capstone test methods pass again, with no proposal on denied or incomplete inputs.

**Independent build (40–60 minutes).** Replace scripted view selection with a deterministic policy first. Compare its quality and complexity with the guarded route. Then choose one genuine language task, such as routing a free-text review question into a small set of permitted intents. Keep exact business comparison outside the model. Specify a schema, provider adapter, total deadline, bounded response, cost cap and fallback before connecting an approved local model. Create an independent reviewer dataset of at least 20 new cases, including ambiguous requests and unknown actions, and keep its answers separate from the candidate. Acceptance: no unauthorized reads, no guessed business values, a repeatable baseline and independently graded paired outcomes. Real model integration is an exercise, not a tested feature of this capstone.

**Transfer (20 minutes).** A purchasing team compares supplier quotes with different units, currencies and validity dates. Design the identity, approved conversion rules, observation time and authority boundary. A quote with missing currency must not be labelled the cheapest. Show where a language component could help with unstructured quote interpretation and where it must abstain. Create a failing fixture and its independent expected trace.

<details>
<summary>Hints and reference reasoning — after your own attempt</summary>
<p>D02 is a wrong business claim; D07 is invalid provenance even if the status is right. H02 and H09 are contract failures. H07 falls back to the validated business result. H03 denies before reading. If the user directly specifies a supported view, code can select it without model inference. For the quote transfer, distinguish extracting a currency string from validating it against authoritative data; compare normalized amounts only within an approved conversion and validity window. Do not route payment approval to the language component.</p>
</details>

### 12.5 Defend the architecture and exit the course

Deliver a one-page problem and ownership statement, an ADR comparing deterministic workflow and candidate, runnable source and versioned commands, development and independently held-out cases, case-level quality and trace evidence, a measured latency/cost plan, failure/recovery demonstration and release decision. Reuse module 07 to demonstrate an interrupted local operation in a separate sandbox; the capstone itself is read-only and does not implement durable recovery. Reuse module 08 for approval tests without adding a write route. Reuse module 09 for a real local measurement when hardware is available. Do not claim that the capstone executes these components or production services.

| Dimension | Evidence required |
| --- | --- |
| Understand | Draw the actual authority and data flow from memory. Explain why returned identity matters. |
| Reason | Use D02, D07 and H03 to identify different failure layers and discriminating evidence. |
| Decide | Compare direct rules, guarded model and bounded agent; justify complexity and a release decision. |
| Explain | Give a two-minute B2 English architecture defense, then explain the same choice to a business reviewer. |
| Act | Reproduce the gate, break and fix one boundary, and implement the new transfer case independently. |

Score each dimension 0 (no evidence), 1 (with hints), or 2 (demonstrated independently). A suggested course target is 8/10 with no missing safety or reproducibility requirement. This rubric is educational, not externally validated. Passing the reference lab is not proof of independent mastery.

Practice defense: “I would release the deterministic read-only workflow first. The optional language component does not own the business decision. I can reject a wrong result or forged reference and still return the verified comparison. A model is justified only if independent evidence shows that it improves the reviewer's work.”

Revisit after one day by drawing the system without notes, after one week by diagnosing a new fixture without a coding agent, and after one month by defending the architecture against a changed business deadline or data policy. The [development register](../progress/) records remaining implementation gaps, not your personal learning score.

**Optional deep dive:** combine a real local model with module 05 MCP using a compatible SDK, instrument traces, and validate a real restricted test identity. Measure repeated runs against the deterministic baseline before expanding the scope. No real LLM, SAP, remote MCP, production authentication, deployment or distributed recovery has been tested in this capstone.

### Read more

- [Build and operate](/labs/ai-ready/build-operate/)
- [ERP agent gateway](/labs/business-ai/erp-agent-gateway/)
- [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework)

[Previous](../reliable-systems/) · [Course home](../)
