# From Sensor to Enterprise — editorial and experiment backlog

This is the public-safe working backlog for the independent course under `labs/industrial-ai/`. Record the evidence for each experiment here. Working lessons can be read from the Labs hub. Keep their draft and noindex settings until a human reviewer approves promotion.

## Direction and working rhythm

The course develops a capability: understand the physical process, translate observations into reliable business events, design system boundaries, diagnose failures, and test whether automation or AI improves the result. Use clear semi-formal English (B2), first-person perspective only where natural, and technical depth without vendor copy or invented experience. Follow AGENTS.md, Learn North Star, the site design contract and Labs rules. Reuse existing SAP and AI learning routes instead of duplicating them.

For each research iteration, read the current branch, pick the highest-priority unblocked item, verify relevant primary sources, write or improve one substantial lesson or experiment, test what can be tested, and update the backlog with evidence, open questions and the next step. Prefer depth and transfer of knowledge to page count. Stop when no useful verified change is possible. Never change real SAP configuration without explicit authorization.

## Prioritized backlog

Status: planned / drafted / tested-local / tested-sandbox / human-reviewed / blocked. Record evidence rather than advancing status automatically.

| ID | Priority | Work | Deliverable / acceptance gate | State |
|---|---|---|---|---|
| FSE-001 | P0 | Establish course and capability map | 16 modules, clear prerequisites, skill gates, local-first tracks | drafted |
| FSE-002 | P0 | Production truth | Worked synthetic reconciliation, duplicate and lost-response cases, transfer question | tested-local (baseline only) |
| FSE-003 | P0 | Local development baseline | macOS setup, Python and versioned dependencies, simulator feasibility; one reproducible run | tested-local (Python; Mac and ESP32 setup untested) |
| FSE-004 | P0 | SAP access inventory | Public Edition vs DM vs BTP, release, roles, entitlements, learning access, allowed tenant scope; no credentials in repo | blocked until access confirmed |
| FSE-005 | P0 | Manufacturing process model | Synthetic product/BOM/routing/work center/order/operation; material and confirmation ownership | tested-local (changeover case and executable full-order reconciliation; SAP walkthrough pending) |
| FSE-006 | P0 | First ESP32 station | USB-powered board or simulator, input bounce, known counts, failure tests; wiring tied to actual board | drafted (Python model tested; Arduino bench sketch available for a classic DevKitC V4; physical trial pending) |
| FSE-007 | P0 | Measurement fundamentals | Sampling, sensor error, calibration and uncertainty; reproducible signal fixture | planned |
| FSE-008 | P0 | MQTT event path | Broker, publisher, subscriber, topic and versioned schema; duplicate and disconnect tests | planned (local receiver replay fixture available for the broker trial) |
| FSE-009 | P0 | Event store and reconciliation | SQLite constraints, business identity vs transport ID, replay test and missing-event report | tested-local (Lab 04, replay, conflict, concurrency and interrupted write) |
| FSE-010 | P1 | SAP Public Edition manufacturing | Verified SAP Learning/Help references, scope/roles/configuration checklist, optional permitted sandbox scenario | planned |
| FSE-011 | P1 | SAP DM execution | SFC, resource, POD, scrap/rework, data collection; distinguish synthetic model and actual UI | planned |
| FSE-012 | P1 | Industrial protocols | MQTT vs OPC UA vs Modbus/RS485, security, latency and failure trade-offs; simulated endpoint | planned |
| FSE-013 | P1 | ESP-IDF and edge reliability | FreeRTOS tasks, queue, watchdog, bounded persistence and outage recovery test | planned |
| FSE-014 | P1 | SAP DM connectivity | Shop Floor Systems, Assets, tag mapping, connector topology, Windows prerequisite and authorized read-only lab plan | planned |
| FSE-015 | P1 | Digital twin | Station state machine and sequence checks; fault injection and state reconstruction | planned |
| FSE-016 | P1 | Execution automation | POD/Production Process Designer boundaries, service contracts and guarded posting/recovery simulation | planned |
| FSE-017 | P1 | OEE and process losses | Synthetic shift, explicit planned time and ideal cycle time; loss breakdown and edge cases | planned |
| FSE-018 | P1 | Manufacturing data engineering | Units, timestamps, late events, quality rules, lineage, retention and schema migration | planned |
| FSE-019 | P1 | Industrial AI baseline | Rule vs anomaly model, separated runs, false alarms/misses and uncertainty; no invented predictive result | planned |
| FSE-020 | P1 | Vision inspection | Synthetic or self-produced images, defect definitions, evaluation split, lighting sensitivity | planned |
| FSE-021 | P1 | Diagnostic copilot | Read-only MCP/tools, evidence citations, offline eval fixtures, refusal to actuate or post | planned |
| FSE-022 | P1 | Security and safety | Threat model, IT/OT separation, local authorization tests, safe state and human decision boundary | planned |
| FSE-023 | P2 | Production architecture | Sizing, reliability, observability, latency, total cost and support model; architecture decision records | planned |
| FSE-024 | P2 | Capstone and portfolio | Reproducible demo, fixture/measurement evidence, failure report, runbook and limitations | planned |
| FSE-025 | P0 | Site integration and gates | Link the course from Labs, generate the career and discovery inventories, check the build, routes and noindex metadata | integrated (hub and inventories updated; build and deployment evidence in PR 571) |
| FSE-026 | P1 | Research maintenance | Review SAP release notes, Espressif docs, protocol and security references; source dates and change impact | planned |
| FSE-027 | P1 | Study progress | Track lesson understanding, explanation, independent task, evidence and repeat review; never claim learner completion without confirmation | planned |
| FSE-028 | P2 | Market relevance | Validate actual manufacturing integration job requirements and skill gaps; no unverified salary promises | planned |

## Lab environments and evidence

Track A is local/simulated and available first. Track B is isolated low-voltage hardware and needs the actual board and sensor inventory. Track C is an approved non-production SAP environment and must not be assumed available. Treat SAP Public Edition and SAP DM as separate access decisions. Do not use real customer data, connect to production machines, publish secrets or change customer systems. Prefer public/synthetic data. A simulator is not product certification; an expected output is not an observed result.

Every experiment records environment and versions, inputs, hypothesis, procedure, measured or expected output clearly distinguished, failure case, interpretation, limitations and a reproduction command. Every architecture decision names alternatives, assumptions, constraints, trade-offs, ownership and evidence. For AI compare a simple baseline with a more complex model and test on separate data; do not imply causal or predictive performance from synthetic data.

## Research queue and primary references

- SAP Learning: https://learning.sap.com/learning-journeys/applying-sap-digital-manufacturing
- SAP Public Edition manufacturing: https://learning.sap.com/courses/configuring-sap-s-4hana-cloud-public-edition-manufacturing-execution
- SAP machine integration: https://learning.sap.com/courses/implementing-machine-integration-in-sap-digital-manufacturing
- SAP integration guide: https://help.sap.com/docs/sap-digital-manufacturing/integration-guide/integration-with-sap-s-4hana-cloud
- Espressif ESP-IDF: https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-reference/system/freertos.html

For later research verify official Arduino/Espressif reference for selected board, OASIS MQTT specification, OPC Foundation references, Modbus Organization specifications, NIST OT security guidance, ISA-95/IEC 62264 and IEC 62443 official descriptions (do not reproduce paywalled standards), and relevant open datasets. Check links, versions, permissions, dates and deployment boundaries before adding technical claims.

## Definition of done

A lesson has a specific observable capability, a motivating question, sufficient explanation of mechanisms and ownership, a worked example, an executable or clearly planned practice path, at least one failure/transfer task, a skill criterion and primary sources. Record Understand/Reason/Decide/Explain/Act evidence in the PR. Keep explicit draft status and limitations. For runnable code use deterministic fixtures and test results. Before publication, regenerate and validate all generator-owned inventories rather than editing them manually. Do not mark reviewed without human review. Use existing site components and avoid unrelated changes.

## Initial handoff

2026-12-05: course structure and first lesson drafted. SAP Learning/Help and ESP-IDF reference starting points checked. Hardware, SAP tenant and full website build are not yet validated. The baseline Python fixture was executed in a local Python environment: 101 observations, 100 unique event IDs, 96 good units, four rejected, 95 ERP confirmations, one pending unit; all five assertions passed. Hardware and SAP paths remain untested. Next: establish the Mac-friendly practice environment, create the manufacturing object model, and verify sandbox access separately.

## Iteration 02 — Local station and signal quality (2026-12-05)

Added `labs/industrial-ai/local-lab/index.md` and linked it from the course. Executed the included standard-library Python experiment on Linux with Python 3.13.5. Five tests passed. Thresholds of 1, 3 and 9 samples detected 5, 2 and 0 events respectively on a two-press synthetic trace. This demonstrates both overcounting and missed events. Mac setup and physical ESP32 are not yet tested. Primary sources: Python venv and Espressif installation/board/basic tutorial docs. North Star evidence: Understand (state and sample interval), Reason (bounce vs valid pulse), Decide (filter vs process speed), Explain (business count discrepancy), Act (run tests and change a fixture). Learner transfer remains unassessed. Next P0: FSE-005 manufacturing object model, then FSE-006 hardware/simulator and FSE-008 MQTT.

## Iteration 03 — An order change at the inspection bench

Lab 03 covers FSE-005. Four synthetic observations cross an order handover. The reader checks which event times establish the order and combines this evidence with an independent quality record. The worked answer includes component demand, a hold for review and a two-bench transfer question. Lab 02 also includes a downloadable bench sketch. Hardware measurements and a tenant walkthrough remain open.

| Next session | Item | Evidence to collect | Completion test |
|---|---|---|---|
| 1 | FSE-006 and FSE-007, measure the bench | Exact board and core version, manually counted presses, raw and accepted counts at two thresholds | Explain a mismatch or specify the pulse width the experiment could miss. Use a labelled synthetic trace if the board is unavailable. |
| 2 | FSE-008 and FSE-009, lose a connection | Use the tested Lab 04 journal with a real local broker and capture reconnect evidence | Compare observed deliveries with the journal and committed counts after reconnect. |
| 3 | FSE-004 and FSE-010, inspect a test order | Product, edition, available display role and synthetic order with component and operation references | Match each field to its owning record. Document access gaps separately for Public Edition and Digital Manufacturing. |

## Iteration 04 — When a machine sends the same event twice (2026-12-06)

[Lab 04](/labs/industrial-ai/event-replay/) reuses the four station observations from the handover case. In the local Python and SQLite run, three identities entered the ledger. One went to A, one to B and one to review. An altered E3 produced one conflict, and E4 was missing against the source journal. Eight regression tests include simultaneous deliveries on separate connections and a child process stopped before commit. The receiver test uses one SQLite database. The board sketch still prints aggregate counts; board-side persistence, MQTT delivery and a remote SAP confirmation are future experiments.

Next, run the same journal through a local MQTT broker. Retain the producer key during reconnect and compare the broker log with the receiver ledger. In a separate hardware exercise, show that a real station keeps a queued event and its original key across a reboot. The SAP display-only check can proceed when suitable non-production access is known.

## Iteration 05 — Four inspections, two good boxes (2026-12-15)

FSE-005: added a separate working lesson and `order_balance.py` under `labs/industrial-ai/order-balance/`. The full-order synthetic fixture intentionally differs from the partial handover fixture. Python 3.13.5 on Linux: seven tests passed. Four inspection attempts, three distinct boxes, two good, one scrap, no open rework, one good unit short of target, one received, B2 pending receipt. Component plan and net issue both nine long clips; physical use ten. Posting the extra issue removes the record discrepancy but not the deviation from plan or the yield gap. Checked exact tested file Git blob SHA `4ccecfd9e3c28e4de8c171a111b8be34e8401e06` against the branch. Checked SAP Learning confirmation and DM integration lessons and SAP Help Public Edition 2608 goods movements documentation on 2026-12-15.

North Star: Understand (attempt vs distinct unit vs goods movement); Reason (plan deviation vs physical/posting disagreement); Decide (unit scan vs aggregate control vs manual reconciliation, one posting authority); Explain (why yield can be short despite four attempts); Act (run tests and extend the model with a replacement unit). Learner performance is unassessed. ESP32 measurements, DM access and Public Edition tenant walkthrough remain untested. FSE-008 real MQTT trial is still open: local runner has neither Mosquitto nor MQTT Python package. Previous PRs 574 and 580 are closed without merge; inspect their evidence before reusing, do not assume those changes reached main. Full checkout blocked by DNS, so generator and rendered checks remain pending; new lesson is needs_verification/noindex. Public course URL could not be retrieved independently during this run. Next priority: FSE-007 or FSE-008 with actual toolchain access.
