---
layout: default
title: "SAP S/4HANA Adaptive Mass Processing — Millions of Material Updates"
description: "Compare SAP options for large material updates. Plan concurrency limits, restartable packages and reconciliation in S/4HANA."
permalink: /labs/enterprise-context/performance/adaptive-mass-processing/
status: needs_verification
verified: false
robots: noindex,follow
sitemap: false
last_modified_at: 2026-11-30
hide_global_cta: true
primary_topic: sap-s4hana
career_impact: mapped
career_skills:
  - delivery-observability
  - integration-recovery
  - logistics-master-data
tags: [sap, s4hana, material-master, mdg, mass-processing, parallel-processing, shdb-pfw, hana, aif, bgrfc, bgpf]
search_intent: "SAP S/4HANA resource-aware parallel processing for millions of material master updates SHDB PFW"
structured_data:
  type: TechArticle
source_links:
  - title: "SHDB PFW Enablement — SAP S/4HANA 2025"
    url: "https://help.sap.com/docs/PRODUCTS/f5d3e1005efd4e86acf9a65abf428082/2f9595ee93da473c8cd1722fd86e2938.html?version=2025.000"
  - title: "SAP KBA 3683678 — PFW Resource Collector (public preview)"
    url: "https://userapps.support.sap.com/sap/support/knowledge/en/3683678"
  - title: "Reuse Parallel Application — S/4HANA 2025 FPS01, Market Process Management"
    url: "https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/f5d3e1005efd4e86acf9a65abf428082/332e923bcda44551bcff9806942b634b.html"
  - title: "Generic Article BOM Maintenance — Performance Enhancements, 2025 FPS01"
    url: "https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/f5d3e1005efd4e86acf9a65abf428082/726c6c128a884379a7f711bad9db8462.html"
  - title: "Mass Processing of Master Data"
    url: "https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/6d52de87aa0d4fb6a90924720a5b0549/0c490c57a99c104ce10000000a4450e5.html"
  - title: "Configuration of MDG, Consolidation and Mass Processing"
    url: "https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/6d52de87aa0d4fb6a90924720a5b0549/869b1154aeb08a24e10000000a4450e5.html"
  - title: "Configure Parallelization for Update — 2025 FPS02"
    url: "https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/6d52de87aa0d4fb6a90924720a5b0549/aa5bfb56accf9517e10000000a4450e5.html"
  - title: "Using Validation Rules — 2025 FPS01"
    url: "https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/6d52de87aa0d4fb6a90924720a5b0549/3e034647df8746e1b459e8c37dc3b65d.html"
  - title: "Parallelization in SAP MDG, consolidation — MDG 9.2 (historical configuration reference)"
    url: "https://help.sap.com/docs/SAP_MASTER_DATA_GOVERNANCE/6b8255b03aa44628880b5b71c16ddb91/1c1d13c61cd349c4a8c95d010837c89f.html?locale=en-US&state=PRODUCTION&version=MDG92.latest"
  - title: "Mass Maintenance of Material Master Data — 2025 FPS01"
    url: "https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/7b24a64d9d0941bda1afa753263d9e39/bd9b645296991257e10000000a445394.html"
  - title: "Product migration object — follow-on mass update of existing data (F2505)"
    url: "https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/29193bf0ebdd4583930b2176cb993268/289644d401a844878ce84670517dfa98.html"
  - title: "Material Master BAPIs — SAP Support Content"
    url: "https://help.sap.com/docs/SUPPORT_CONTENT/plm/3363506145.html"
  - title: "APIs for Product Master — S/4HANA 2025 FPS02"
    url: "https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/18fe3fab96864826bfa0be0de4f65b85?locale=en-US"
  - title: "Parallel Processing with Asynchronous RFC"
    url: "https://help.sap.com/docs/ABAP_PLATFORM_NEW/753088fc00704d0a80e7fbd6803c8adb/489aa5b948c673e8e10000000a42189b.html"
  - title: "Implementing Parallel Processing — RFC groups and resource checks"
    url: "https://help.sap.com/docs/ABAP_PLATFORM_NEW/7bfe8cdcfbb040dcb6702dada8c3e2f0/4d909309eba36e73e10000000a15822b.html"
  - title: "CL_ABAP_PARALLEL — ABAP Platform 2022"
    url: "https://help.sap.com/docs/PRODUCT_ID/b5670aaaa2364a29935f40b16499972d/1193647aaf804eee8d8356ffe4096423.html?locale=en-US&state=PRODUCTION&version=202210.000"
  - title: "Background Processing Framework (bgPF)"
    url: "https://help.sap.com/docs/ABAP_PLATFORM_NEW/8132142fd1a144a59303663a03a7c2d4/e1fbe70d8dd54a2db2df3a208b2cb68e.html"
  - title: "AIF XML Runtime Using Jobs and Structured Persistence — 2025 FPS01"
    url: "https://help.sap.com/docs/ABAP_PLATFORM_NEW/4db1676c3f114f119b500bd80ccd944d/5857a106a19843fcb5007616a5373395.html"
  - title: "SAP HANA 2.0 SPS 08 — Managing Workload with Workload Classes"
    url: "https://help.sap.com/docs/SAP_HANA_PLATFORM/6b94445c94ae495c83a19646e7c3fd56/5066181717df4110931271d1efd84cbc.html"
  - title: "SAP Learning — HANA Workload Management and Admission Control"
    url: "https://learning.sap.com/courses/using-monitoring-and-performance-tools-in-sap-hana/setting-up-sap-hana-workload-management_a9071839-b893-4c60-9551-eaecf50bbed0"
  - title: "SAP S/4HANA Cloud Public Edition — Product Process Templates"
    url: "https://help.sap.com/docs/SAP_S4HANA_CLOUD/f86dc2eb1f8b48c880a7607213104b27/2ca9278bb6c344719bba02f2554c2b2a.html"
---

# Adaptive mass processing in SAP S/4HANA

Changing two million material records is not simply a larger version of changing two thousand. More parallel workers can make the load slower by competing for enqueue locks, database resources, update work processes and replication capacity. The objective is the highest **sustainable rate of correctly committed and reconciled business objects**, within an agreed production-service budget.

This is an independent engineering study, not an SAP benchmark or a customer case report. Product facts refer to the linked SAP documentation; the workload-control design and example measurements below are proposed patterns to test, not SAP defaults.

The practical constraint is how much work can finish and reconcile inside the window while normal business traffic continues. Measure both under the same load.

## Choose the business write path before the execution engine

Start with the type of change: a uniform material group correction, a plant-specific planning rule, a sales-area attribute, a new organizational extension or a valuation change. A different write contract may be required even when the rows are all called material master data.

| Option | Appropriate use | What still needs checking |
|---|---|---|
| MM17 / MASS | Supported straightforward field changes, especially an occasional correction | Field coverage, selection and background processing behavior at realistic volumes |
| Mass Maintenance for Master Data (F2505) | Supported changes to existing products, including after initial migration | Edition, app version, business roles, file and process limits |
| MDG consolidation and mass processing | Large governed changes with staging, validation, activation and repeatable templates | Component and license availability, step configuration, approval and activation mode |
| Material BAPI or product API | Custom rules, integration-driven changes or a requirement not covered by standard mass maintenance | Exact API field coverage, release status, LUW, errors and side effects |
| AIF runtime | Durable inbound messages, operational correction and reprocessing around a supported write adapter | Message granularity, job pressure, persistence, application locks and retry semantics |
| bgRFC / bgPF | Durable asynchronous units or ordered processing | Release, transaction contract, queue dependencies and scheduler limits |
| aRFC / CL_ABAP_PARALLEL | Independent computation or bounded custom execution | Available work processes, resource failures, completion tracking and restart |
| SHDB PFW | Standard SAP applications explicitly enabled for resource-aware parallel processing | Do not assume an internal PFW class is a released customer API |

SAP documents [MM17][mm17] and recommends [F2505 for existing product updates][f2505]. The [MDG mass processing documentation][mass] describes packages, queues, parallel execution, background work and staging-to-active activation for products; central governance is optional for the technical mass processing capability. Check licensing, authorization and business policy separately.

For a custom solution, compare both `BAPI_MATERIAL_SAVEDATA` and `BAPI_MATERIAL_SAVEREPLICA`. SAP's [material BAPI reference][bapi] identifies the latter as a mass-maintenance BAPI for multiple materials. This is a useful benchmark candidate, not evidence of a particular speedup or permission to use it in ABAP Cloud. Verify the API's supported input and transaction behavior in the target release. For external integrations, SAP's [product API catalog][productapi] lists synchronous OData and bulk SOAP replication contracts. Replication is not a generic bypass of material maintenance rules.

Never write standard material tables directly using SQL or AMDP to avoid business checks. HANA is an excellent place to compute a delta, not a replacement for the application that owns the write.

## The newer SAP direction: resource-controlled PFW

The **SHDB Parallelization Framework** is important because worker admission is not merely a fixed count. The public preview of [SAP KBA 3683678][collector] describes the ABAP dispatcher as the control for application-server resources and separate collection of HANA resource observations.

Three specific release signals support this architecture:

- In S/4HANA 2025, selected Revenue Accounting reports moved from PPF to [SHDB PFW][pfw].
- In 2025 FPS01, the Market Process Management mass-trigger transactions gained [Reuse Parallel Application][reuse], allowing new work to join an existing parallel instance.
- In 2025 FPS01, [generic article BOM maintenance][bom] combines delta handling, bgRFC queues and PFW parallelism.

These are application-specific enablements, not proof that every material master API uses PFW. Nor do they establish a universal public PFW API. Inspect the exact installation, ADT API state and SAP's applicable extensibility contract before depending on internal objects. The reusable lesson is to remove unnecessary work, bound admission and reuse capacity, rather than start a new unconstrained worker for each record.

## Start with the standard MDG engine

For an authorized S/4HANA on-premise or Private Edition product-master correction, I would benchmark the standard mass process first if the required fields and process are supported.

In Customizing, inspect **Master Data Governance → Consolidation and Mass Processing**. The [configuration guide][mdg] describes configurable process steps; the [2025 FPS02 Update configuration][update] exposes the number of parallel processes and a queue prefix. The [validation configuration overview][validation] points to validation and material activation. Check the exact available adapters and settings for both validation and activation in the installed release, rather than assuming all process steps share one worker setting.

Inspect bgRFC destination configuration and monitor it with SBGRFCCONF and SBGRFCMON where available. The [MDG 9.2 configuration reference][mdgrfc] documents inbound destinations, the MDC_QUEUE_ prefix and the Open Connections cap. It is a historical reference: confirm the current S/4HANA destination and scheduler behavior locally before changing it. Configure the process-level parallelism and the underlying scheduler capacity together; increasing one alone may only increase waiting.

Public Edition has its own supported apps and configuration surfaces. Its [product mass-maintenance template][public] explicitly includes removal of unchanged data before validation and activation. Do not transfer classic transaction or direct database administration assumptions to Public Edition.

## Design the workload, not just the package size

Imagine a synthetic correction across two million materials. The input might contain six million plant rows and additional sales-area rows. The material count, row count, write call count and replication count are different measures.

First build a deterministic change plan: target business key, requested field mask, old or expected value, desired value, rule version and source reference. Normalize units, formats and organizational keys; distinguish an absent field from a deliberate clear. Reject contradictory requests. Remove unchanged records with a set-based ABAP SQL, CDS or, when justified, AMDP comparison against authorized data access. Recheck the expected old state before writing to avoid overwriting a newer business change.

Partition by the real lock and dependency scope. For material master, a conservative initial partition is the complete material key: keep MARA, MARC, MVKE, MBEW and related modifications for one material with a single worker at a time. Different plant keys do not prove independent locking. Test actual enqueue behavior, custom exits and downstream effects. Shared classification, BOM relationships, accounting state or cross-material rules may require larger dependency groups or explicit stages.

Use a bounded pool of workers that claim the next independent package when ready. Stable package identities support audit and resume; cost-based grouping or smaller packages mitigate skew. A large run can use a hierarchy of run, wave, package and object. Do not create millions of jobs or place all work behind one ordered queue.

## Separate three different resource controls

### ABAP admission

For classic ABAP, SAP documents `CALL FUNCTION ... STARTING NEW TASK ... DESTINATION IN GROUP` as the [resource-aware aRFC variant][arfc]. A dedicated RFC server group configured with Basis in RZ12 limits eligible servers; [SPBT_INITIALIZE and group management][groups] can help discover resources, but availability is only a snapshot. Handle RESOURCE_FAILURE with bounded backoff, not a busy retry loop. The group reserves no blanket guarantee of HANA capacity.

[CL_ABAP_PARALLEL][parallel] is a useful higher-level ABAP option where supported; it is not a durable queue or a database workload controller. Verify the target API contract and transaction restrictions before using it for writes.

### Database admission

HANA can saturate while ABAP still has free work processes. [HANA workload classes][hana] support context-based priorities and thread or memory limits. [Admission control][admission] can queue or reject work when configured resource thresholds are crossed. Basis and DBA must own these controls; confirm workload-class mappings actually distinguish the mass workload from interactive SAP traffic. Do not adjust global thresholds merely to accelerate one correction. A dedicated cutover has different trade-offs from ongoing productive operation.

### Business and integration admission

Watch enqueue waits, update backlog, change documents, change pointers, DRF/IDoc/API volume and receiving-system throughput. A successfully committed material is not necessarily distributed. Agree which downstream changes are required and whether they can be scheduled, and reconcile them separately. Do not suppress normal business side effects without an approved, proven alternative.

## AIF and bgPF are complementary, not automatic accelerators

The [AIF runtime][aif] can persist messages from custom reports, form runs and packages, and execute them in background jobs. Configure /AIF/PERS_CGR; structured persistence is recommended by SAP for new interfaces. AIF's additional persistence and job overhead may be justified by operability. Benchmark it against direct API execution with equivalent logging and recovery; do not confuse fast ingestion with completed business changes.

[bgPF][bgpf], built on bgRFC, provides reliable asynchronous local method execution with transactional or queued operations and AIF monitoring integration. Check availability and the released APIs for the target ABAP release. An exactly-once transport or unit does not automatically make external effects or an independently committed business operation idempotent. Respect the framework's LUW rules: do not embed a commit-owning BAPI inside a managed transaction unless the contract explicitly allows it.

## A proposed adaptive controller

The following is an authored design, not an implementation of SAP PFW. Use it only if standard process scheduling cannot meet the requirements.

Maintain a persistent work ledger and a global concurrency limit per workload. Admission is the minimum of the policy cap, available ABAP resources, database headroom, and capacity of the business dependencies. Stop starting new packages when a hard service guardrail is breached; let safe in-flight work finish. If resources and business service levels remain healthy across several observation windows and pending work exists, increase concurrency gradually. If throughput flattens, lock or database waits rise, or service latency violates the budget, reduce it sharply. Use a cooldown and hysteresis to avoid oscillation. Treat stale or missing telemetry as a reason to hold or reduce admission.

A simple starting policy is additive increase and multiplicative decrease, with all thresholds agreed and calibrated with Basis. Keep independent limits for packages in flight, queued work and payload size. This prevents an admission slowdown from becoming a memory or queue explosion. It is also reasonable to schedule a small canary first and approve a larger wave after reconciliation.

Do not increase worker count and package size at the same time during tuning. Otherwise the effect of each change is impossible to isolate.

## Restart and transaction contract

Define which unit owns the database commit. For a classic material API, follow its documented commit and rollback contract; for managed MDG, bgRFC or RAP execution, leave the LUW to the owning framework where required. Do not assume that a package is atomic. A package may contain partial business outcomes, and the monitor's completion state may not prove a write was committed.

Track a stable run ID, package ID, object key, desired-state fingerprint, attempts and evidence. Useful states include planned, validated, ready, in flight, committed, verified, retryable failure, rejected and unknown outcome. A worker lease or claim prevents two workers from deliberately processing the same package. A timeout or lost callback is an unknown outcome, not automatic permission to repeat the write.

After an interruption, reread the business state for unknown outcomes and compare it with the desired state. Retry only confirmed transient failures with limits; route validation failures for correction. If the target changed independently, report a conflict. If a change must be reversed, use an approved compensating business operation based on captured old values; do not promise a universal rollback of millions of already committed records.

Reconcile source intention, activation, committed target data and required downstream delivery by key and field. Separate missing, rejected, unchanged, successfully verified, conflicting and unknown objects. Counts alone cannot establish correct values or correct organizational assignments.

## Measure the throughput knee

Benchmark on representative material types and organizational fan-out using the same write semantics, data mix and recovery requirements. Compare standard MDG or F2505 where supported, single-worker BAPI, bounded parallel BAPI or mass BAPI, and AIF if the use case needs it. Do not call the fastest option a winner if its scope or correctness is weaker.

Illustrative test grid (not measured SAP results):

| Dimension | Candidate experiment |
|---|---|
| Concurrency | 1, 2, 4, 8, 16 workers, stopping at agreed guardrails |
| Package size | 50, 200, 500, 1,000 materials, initially with fixed concurrency |
| Scope | Identical changed fields and object population; separate simple and high-fan-out cases |
| Measurements | Verified materials/s, field changes/s, commit latency, lock conflicts, retry rate, ABAP work-process wait, HANA CPU/memory/log pressure, interactive p95 latency and replication lag |
| Failure tests | Lost worker, interrupted response after a possible commit, repeated payload, conflicting update, invalid material and downstream outage |

For example, these synthetic outcomes illustrate the decision: 4 workers complete 80 verified materials/s, 8 complete 130/s, and 16 complete 132/s while dialog latency rises materially. Eight is the better candidate, subject to the service budget. If two million input materials contain only 200,000 genuine changes, processing the delta reduces the write volume tenfold. At a sustained illustrative 130 verified materials/s, the write phase alone takes about 26 minutes, not counting extraction, validation, reconciliation or downstream lag. Neither number predicts a real SAP system's performance.

Use SM50/SM66 and ST03N for ABAP capacity and workload where available; SM12 for lock behavior, SM13 for update failures, SM37 for background jobs, SBGRFCMON for bgRFC, ST12/ST05 for targeted diagnosis and HANA cockpit or DBA Cockpit for database evidence. Use edition-appropriate equivalents in Public Edition. The [performance guide](/labs/enterprise-context/performance/) explains why these are distinct diagnostic layers.

## Decision and handoff

For millions of existing materials, the default shortlist is supported standard mass maintenance and MDG Mass Processing. If neither supports the change contract or throughput target, benchmark the supported material APIs and choose a bounded, restartable executor. Use AIF when message recovery is part of the operational requirement; use aRFC or another supported runtime when the main problem is independent parallel work. Treat SHDB PFW as a valuable SAP design example unless support and API release status explicitly establish a permitted extension path.

The acceptance test is not a finished job: it is the expected material state, safe production service levels, bounded recovery, and the required downstream business effect.

Related reading: [Controlled Bulk Loading](/labs/enterprise-context/integrations/data-migration/), [AIF](/labs/enterprise-context/aif/), [Integration Operations](/labs/enterprise-context/integration-operations/), [MDG Consolidation](/labs/enterprise-context/mdg/consolidation/), and [Development Architecture](/labs/enterprise-context/development/).

## Evidence and release checks

The links above identify documented SAP behavior as checked on 2026-11-30. The target S/4HANA release, licenses, material field coverage, active configuration and API release states have not been inspected. All proposed controller settings and throughput figures are hypothetical. A human review and target-system performance experiment are still required before using this study as an operational prescription.

[pfw]: https://help.sap.com/docs/PRODUCTS/f5d3e1005efd4e86acf9a65abf428082/2f9595ee93da473c8cd1722fd86e2938.html?version=2025.000
[collector]: https://userapps.support.sap.com/sap/support/knowledge/en/3683678
[reuse]: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/f5d3e1005efd4e86acf9a65abf428082/332e923bcda44551bcff9806942b634b.html
[bom]: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/f5d3e1005efd4e86acf9a65abf428082/726c6c128a884379a7f711bad9db8462.html
[mass]: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/6d52de87aa0d4fb6a90924720a5b0549/0c490c57a99c104ce10000000a4450e5.html
[mdg]: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/6d52de87aa0d4fb6a90924720a5b0549/869b1154aeb08a24e10000000a4450e5.html
[update]: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/6d52de87aa0d4fb6a90924720a5b0549/aa5bfb56accf9517e10000000a4450e5.html
[validation]: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/6d52de87aa0d4fb6a90924720a5b0549/3e034647df8746e1b459e8c37dc3b65d.html
[mdgrfc]: https://help.sap.com/docs/SAP_MASTER_DATA_GOVERNANCE/6b8255b03aa44628880b5b71c16ddb91/1c1d13c61cd349c4a8c95d010837c89f.html?locale=en-US&state=PRODUCTION&version=MDG92.latest
[mm17]: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/7b24a64d9d0941bda1afa753263d9e39/bd9b645296991257e10000000a445394.html
[f2505]: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/29193bf0ebdd4583930b2176cb993268/289644d401a844878ce84670517dfa98.html
[bapi]: https://help.sap.com/docs/SUPPORT_CONTENT/plm/3363506145.html
[productapi]: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/18fe3fab96864826bfa0be0de4f65b85?locale=en-US
[arfc]: https://help.sap.com/docs/ABAP_PLATFORM_NEW/753088fc00704d0a80e7fbd6803c8adb/489aa5b948c673e8e10000000a42189b.html
[groups]: https://help.sap.com/docs/ABAP_PLATFORM_NEW/7bfe8cdcfbb040dcb6702dada8c3e2f0/4d909309eba36e73e10000000a15822b.html
[parallel]: https://help.sap.com/docs/PRODUCT_ID/b5670aaaa2364a29935f40b16499972d/1193647aaf804eee8d8356ffe4096423.html?locale=en-US&state=PRODUCTION&version=202210.000
[bgpf]: https://help.sap.com/docs/ABAP_PLATFORM_NEW/8132142fd1a144a59303663a03a7c2d4/e1fbe70d8dd54a2db2df3a208b2cb68e.html
[aif]: https://help.sap.com/docs/ABAP_PLATFORM_NEW/4db1676c3f114f119b500bd80ccd944d/5857a106a19843fcb5007616a5373395.html
[hana]: https://help.sap.com/docs/SAP_HANA_PLATFORM/6b94445c94ae495c83a19646e7c3fd56/5066181717df4110931271d1efd84cbc.html
[admission]: https://learning.sap.com/courses/using-monitoring-and-performance-tools-in-sap-hana/setting-up-sap-hana-workload-management_a9071839-b893-4c60-9551-eaecf50bbed0
[public]: https://help.sap.com/docs/SAP_S4HANA_CLOUD/f86dc2eb1f8b48c880a7607213104b27/2ca9278bb6c344719bba02f2554c2b2a.html
