---
layout: default
title: "Offline warehouse goods receipt with SAP S/4HANA: MDK, CAP or RAP?"
description: "Design offline goods receipt for SAP S/4HANA: compare MDK, CAP, RAP and standard IM/EWM, with recovery risks, security and pilot sizes."
permalink: /labs/solution-architecture-bytes/offline-goods-receipt/
author: "Dzmitryi Kharlanau"
content_model: architecture
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_modified_at: 2026-12-21
last_reviewed: 2026-12-11
review_method: "Agent source and editorial review of SAP Mobile Services, MDK, CAP, RAP, Material Document API and EWM documentation. Architecture and pilot sizes are illustrative; no SAP or physical-device test claimed."
search_intent: "SAP S/4HANA offline warehouse barcode scanning goods receipt app architecture and implementation"
career_impact: mapped
career_skills: [logistics-inventory, integration-development, integration-recovery]
tags: [sap-s4hana, sap-btp, offline-mobile, warehouse, goods-receipt, barcode, sap-mdk, sap-cap, sap-rap]
hide_global_cta: true
structured_data:
  type: TechArticle
# ai-discovery-managed:start
primary_topic: "sap-s4hana"
ai_sidecar: "/ai/pages/labs--solution-architecture-bytes--offline-goods-receipt.json"
semantic_links:
  - type: "integrates_with"
    title: "Transport demand integration: SAP S/4HANA and external TMS"
    url: "/labs/solution-architecture-bytes/transport-demand-integration/"
  - type: "parent_context"
    title: "SAP and AI learning labs"
    url: "/labs/"
  - type: "parent_context"
    title: "Solution Architecture Bytes — enterprise solution studies"
    url: "/labs/solution-architecture-bytes/"
  - type: "same_domain"
    title: "From a goods movement to an FI posting"
    url: "/labs/enterprise-context/finance-logistics/"
  - type: "same_domain"
    title: "SAP logistics capabilities across the supply chain"
    url: "/labs/enterprise-context/logistics-capabilities/"
  - type: "same_domain"
    title: "Batch master data in SAP S/4HANA"
    url: "/labs/enterprise-context/master-data/batch-master/"
# ai-discovery-managed:end
---
# Offline warehouse goods receipt with SAP S/4HANA: MDK, CAP or RAP?
{: #offline-warehouse-goods-receipt-with-sap-s4hana}

A warehouse operator scans a pallet. The phone says the receipt was saved. But the warehouse has no network at that moment. Has the company received the goods?

The answer matters because inventory, purchasing, financial postings and the next warehouse activity can depend on the goods receipt. I would start with the meaning of that confirmation, not with a choice between RAP and CAP.

**The short answer:** check standard warehouse functionality first. If genuine disconnected operation is required and standard functionality does not meet it, SAP Mobile Services with Mobile Development Kit (MDK) is a credible mobile option. Use a transaction service with explicit recovery behavior, which may be a CAP application on BTP or a suitable RAP service. Keep S/4HANA responsible for the business posting. A scan saved on a device is an intention, not a posted material document.

This is an independent design study, not a customer implementation. SAP product capabilities below are linked to primary documentation checked on 11 December 2026. The proposed architecture, requirements and pilot sizes are my study assumptions; test them against the actual release, scope and team.

## 1. The business requirement

Assume a distribution site with Inventory Management (IM), not EWM-managed goods receipt for this prototype. Twenty operators work in two shifts. Wi-Fi can disappear for up to 30 minutes. A purchase order is the basis for receiving goods.

An operator downloads assigned open purchase order items, scans a product label, enters a quantity and captures a receipt intent. A supervisor reviews errors in an online application. A receipt becomes final only after SAP accepts the posting and returns a material document reference.

Illustrative acceptance criteria:

| Requirement | Target for the pilot |
|---|---|
| Offline capture | Up to 30 minutes; 100 queued intents per device; survive application restart |
| Barcode | Identify item or packaging through an approved mapping; manual input fallback |
| Duplicate delivery | Replaying the same intent must not create another material document |
| Conflicting quantity | No silent overwrite; reject or route to review when current SAP rules do not permit the receipt |
| Synchronization | Show queued, sent, confirmed, rejected and uncertain outcomes separately |
| Access | Operator can see and receive only assigned plants/locations; supervisor can review permitted exceptions |
| Recovery | Every captured intent has a traceable outcome; reconcile uncertain results before retry |
| Performance | Proposed pilot goal: local capture under 1 second; sync 100 intents within 5 minutes on a stable connection, measured on target devices |

These are design targets, not measured performance. A real workshop must establish acceptable downtime, ownership of inventory, existing mobile products, device type, peak volume, batch and serial requirements, receiving and overdelivery tolerances, posting dates, attachments and whether an inbound delivery is the actual reference.

Excluded initially: EWM warehouse tasks and HU lifecycle, serial and batch management, quality inspection decisions, returns, partial document reversal, photo uploads and multi-company rollout. An EWM-controlled receiving flow must use the appropriate warehouse process, not an IM API as a shortcut.

## 2. Five ways to solve it

| Option | What it offers | Where it fits | Main concern |
|---|---|---|---|
| Standard SAP IM/Fiori or EWM RF | Existing process, business checks and support model | Standard covers the workflow and connectivity is adequate | Validate offline behavior; do not assume RF is an offline solution |
| Online Fiori elements/SAPUI5 + RAP | SAP-native transactional UI and service | Stable network, requirements close to S/4HANA, released objects available | No automatic offline posting or conflict resolution |
| MDK + SAP Mobile Services + suitable OData service | Native scanning, offline OData store and synchronization | Mobile fleet, intermittent connectivity, supported offline service contract | Mobile onboarding, filtering, conflicts and recovery remain design work |
| MDK + Mobile Services + CAP on BTP | Separate receipt-intent lifecycle and SAP adapter, plus online supervisor UI | Custom process spans ERP and mobile state, independent lifecycle needed | More infrastructure, identity, database, remote transaction and support responsibilities |
| Non-SAP mobile app or PWA + service | React Native/Flutter or browser stack, independent UX | Existing non-SAP platform or vendor-independent mobile strategy | Device scanning, storage security, offline durability and synchronization must be engineered and validated |

RAP is an ABAP programming model, CAP is an application programming model, BTP is a platform, and Fiori is a user experience approach. They are not mutually exclusive products. A RAP service can be used by a mobile client; a CAP service can serve an online Fiori UI. Do not assume that a generated OData service is automatically compatible with an offline synchronization engine: verify entity keys, supported operations, protocol version, filters and error handling.

SAP EWM documents RF-based handling-unit receipt in S/4HANA 2025 FPS02. This is a reason to run a fit-to-standard workshop, not evidence that any RF app can operate disconnected.

**ADR-001 — Proposed choice for this case:** when a standard fit fails specifically because offline capture is essential, evaluate MDK and Mobile Services with a CAP receipt-intent service first. CAP owns the custom submission and exception lifecycle; S/4HANA owns the goods receipt. If an existing released RAP service meets the same transactional and recovery requirements, prefer that simpler route. If warehouse Wi-Fi can be fixed at acceptable cost and the business agrees, choose the online standard route instead.

## 3. Architecture and responsibility

```text
Operator / managed phone
  MDK app: barcode, local tasks, local intent queue
         |
         | authenticated OData upload/download
         v
SAP Mobile Services: onboarding, offline synchronization
         |
         | destination / verified OData contract
         v
CAP application on BTP: receipt intents, access checks,
  durable state, exception worklist, reconciliation worker
         |                                  ^
         | released ERP API                 | online Fiori UI
         v                                  | supervisor
S/4HANA: PO, inventory, goods movement, FI where relevant
         |
         v
Material document number + year, business outcome
```

The diagram is a candidate, not a deployed landscape. With a PWA, the first two layers can instead be a browser app with a service worker and IndexedDB plus an authenticated application service. Test installation, storage eviction, camera and scanner support, background execution limits and managed-device policy. Use an explicit sync action rather than relying on background sync to always run. With RAP, replace the CAP service only after checking the same ownership and recovery requirements.

| Data | Authoritative owner |
|---|---|
| Material, barcode mapping, PO item, permitted receiving quantity | S/4HANA or the designated master-data owner |
| Device observations and pending intents | Mobile store until acknowledged; durable server intake after acceptance |
| Intent status, error and correlation ID | Receipt service |
| Material document and resulting stock/valuation | S/4HANA |
| Supervisor permissions | Enterprise identity, application authorization and backend business controls |

Do not replicate the entire product catalog to every handheld. Download only permitted work and the required reference data. A barcode may be a GTIN, internal product code, packaging code or handling-unit identifier. Decode the label, resolve it to the business object, and validate the unit of measure. A repeated physical scan is not always a duplicate intent: an operator may intentionally receive two identical cartons.

## 4. Interface design and SAP dependencies

The custom receipt-intent contract could look like this (illustrative, not an SAP payload):

```json
{
  "intentId": "8bf63da6-48f3-4e0d-9fe9-b8860b883f2b",
  "purchaseOrder": "4500000123",
  "purchaseOrderItem": "00010",
  "plant": "P001",
  "storageLocation": "0001",
  "material": "DEMO-100",
  "quantity": 5,
  "unit": "EA",
  "capturedAt": "2026-12-11T10:15:00Z",
  "snapshotVersion": "v7"
}
```

Assign the ID once and persist it before any send. The server derives identity from authentication, not a user name or plant supplied by the mobile client. Enforce uniqueness within the correct tenant and business scope; compare immutable payloads for repeated IDs. Reject reuse of an ID with different content. Distinguish the observation timestamp from the legally and operationally permitted posting date.

A candidate for PO-based IM goods receipt is the Material Document API, documented for Public Edition 2608 and S/4HANA 2025 FPS01 (separate documentation). SAP documents POST to the A_MaterialDocumentHeader entity of API_MATERIAL_DOCUMENT_SRV, with header and item data. For the on-premise documentation, GoodsMovementCode 01 denotes PO goods receipt. Confirm the exact target contract, movement type, reference fields, units, communication scenario, authorizations and supported business scope using the API metadata and a permitted sandbox. Do not copy the custom JSON above into the SAP endpoint.

A receipt can affect stock and, depending on the process and valuation, accounting. For a valuated PO receipt, examine the inventory/expense and GR/IR consequences with FI/MM. Reversal is a controlled business transaction, not deletion of a local queue row. For EWM, inbound-delivery and HU ownership may require a different API and process.

## 5. Online/offline sequence and the hardest failure

```text
1. Online: authenticate -> download assigned tasks -> store snapshot
2. Offline: scan -> validate locally -> persist intent -> show QUEUED
3. Reconnect: authenticate again -> upload -> durable intake acknowledgement
4. Worker: authorize + revalidate current process -> call S/4HANA
5. Confirmed: persist document/year -> return outcome to device
6. Download: refresh assigned tasks and outcomes -> reconcile local queue
```

SAP documents that MDK offline upload can complete without a communication error while individual backend requests still fail. Inspect ErrorArchive; an upload success indicator is not a goods receipt confirmation. ETags may help detect a stale entity update when the service supports them; they do not by themselves protect a create operation from duplicate posting.

The important failure is this: SAP commits the receipt, but the receipt service loses the response before recording the material document.

A unique ID in CAP prevents repeated intake of the same mobile submission. It does not make a remote SAP POST atomic with a CAP database update.

Use these states:

| State | Meaning / permitted next action |
|---|---|
| QUEUED | Captured locally; send on reconnect |
| RECEIVED | Server has durably accepted the intent, not posted |
| PROCESSING | A worker is attempting posting; lock/lease protects concurrent workers |
| CONFIRMED | Material document and year known; return the same result on replay |
| REJECTED | Definitive business or authorization error; review or create corrected intent |
| UNKNOWN | Timeout, lost response or crash around remote commit; reconcile before another write |

For production, require either a backend-supported idempotency contract or a proven unique and searchable external correlation mechanism with a recovery procedure. Validate the actual API fields and their semantics; a reference field is not necessarily unique or searchable. If the outcome cannot be established, stop automatic writes for that intent and send it to an authorized operator. A generic retry with exponential backoff is appropriate only where the operation is known safe or idempotent.

A transactional outbox can make the local event durable, but it does not provide an exactly-once SAP transaction over HTTP. Avoid claiming exactly-once delivery.

### What if two scanners have different request IDs?

I would put a pallet between two operators for the next test. The purchase order has 20 pieces open. There are ten on the pallet. Two offline scanners each record ten and generate valid, different IDs. Both postings fit the open quantity. The order is now complete on screen. The other ten pieces are still on the truck.

Before choosing a duplicate rule, change one fact. A second pallet really did arrive with the other ten pieces. The two messages can look exactly the same in both exercises. Rejecting every second receipt with the same PO, item and quantity will lose a valid movement.

<details>
<summary>Which fact would justify the second posting?</summary>
<p>Give each handling unit a trusted, unique reference for this inbound process. Capture the delivery item, unit, quantity and receipt operation. If one unit can be received in parts, distinguish those parts too. I would enforce the agreed claim at a shared posting boundary and keep both device references for investigation. A barcode identifying only the material cannot do that job.</p>
<p>Without a reliable physical reference, route the ambiguous pair to receiving for a count and document check. Accept the resulting delay explicitly. A supervisor must be able to explain why two identical quantities represent two movements before releasing the second.</p>
</details>

This is a design exercise beyond the local replay test. Try reversing the question in [credit management](/labs/solution-architecture-bytes/credit-capacity/). Two legitimate requests can still break one shared limit. Which key identifies the action and which resource must be protected?

## 6. Identity, security and integration

- **Mobile:** enterprise sign-in and managed onboarding; encrypted local data, PIN/device policy, bounded offline authorization window, minimal cached work, device-loss and logout handling. Offline capture never bypasses current authorization at posting.
- **Service:** separate operator, supervisor and integration worker permissions; enforce plant/location scope on every read and write. Server authorization is independent of UI visibility. Verify tenant, identity, payload and replay.
- **SAP connectivity:** configure destinations for the selected API. For an on-premise/private system behind the corporate network, assess Cloud Connector and Connectivity service; principal propagation is an option when the backend and trust setup support it. For Public Edition, verify communication management and supported authentication for the selected scenario; do not presume the same setup.
- **Asynchronous work:** a user access token can expire before posting. Either use a supported user-context flow or a least-privilege technical integration identity with explicit application authorization, audit and approved separation of duties. Never store reusable user passwords or SAP credentials on devices.
- **Integration Suite:** add it if enterprise policy, mapping, routing or monitoring warrants another layer. A simple synchronous CAP-to-SAP API call does not automatically require middleware.
- **Operations:** log correlation ID, state transition, retry class, SAP document reference and sanitized error. Monitor queue age, rejected count, unknown outcomes and confirmed receipt reconciliation. Do not put sensitive payloads or tokens in logs.

## 7. Pilot size
{: #7-implementation-effort}

Assume one receiving site, one process, managed devices and a working identity service. Check standard fit first. I would classify the smallest useful pilot by the [handoffs it has to prove](/labs/solution-architecture-bytes/solution-navigator/#estimate-method).

| Option | Size | Main assumption |
|---|---|---|
| Existing warehouse client | S | The existing offline behaviour already meets the requirement. |
| Online Fiori or RAP extension | M | Receiving can wait for a connection. |
| MDK with a compatible service | M | One established handoff already handles recovery. |
| MDK, Mobile Services and CAP | L | The app and ERP need a durable submission register and a supervisor view. |
| Custom mobile client and service | L | The team owns offline state, device behaviour, identity and posting recovery. |

For the [MDK and CAP pilot](/labs/solution-architecture-bytes/offline-mobile-operations/) I would prove API access, scanning, local persistence, posting and supervisor recovery as one sequence. Repeat the test with a lost reply before expanding the device pool.

Recurring costs include BTP runtime, Mobile Services, database, monitoring, device management, ERP API entitlements and ongoing support; obtain regional plan and consumption figures separately. Compare with the cost of fixing Wi-Fi or adopting an existing warehouse solution.

## 8. Risk register and testing

| Risk | Initial likelihood / impact (illustrative) | Mitigation / owner |
|---|---|---|
| Duplicate goods receipt after timeout | Medium / high | Proven remote correlation, unknown-state reconciliation / integration lead |
| Stale PO or concurrent receiving | High / high | Backend validation, conflict review / MM process owner |
| Lost or shared mobile device | Medium / high | Managed fleet, scoped local store, revoke access / security |
| EWM process accidentally bypassed | Low / high | Fit-to-standard gate, warehouse ownership sign-off / EWM lead |
| Offline store grows or fails | Medium / medium | Filtered downloads, limits, device tests and recovery / mobile lead |
| Unplanned recurring cost | Medium / medium | Entitlement and consumption review before build / platform owner |

Acceptance tests include duplicate delivery, same ID with different payload, concurrent receipts against the same PO, airplane mode and restart, stale or closed PO, lost SAP response, worker restart, revoked user at reconnect, device loss, wrong barcode/UoM and reconciliation after partial sync. Verify stock, PO history and material document outcome; a green mobile screen is insufficient.

## 9. Hands-on work: simulate the hard part before provisioning BTP

The companion Python exercise models a receipt-intent queue, a simulated ERP ledger and a response lost after commit. It deliberately uses a unique lookup in the mock ERP; that capability must not be assumed for the real SAP API.

[Open the companion experiment source](https://github.com/dkharlanau/dkharlanau.github.io/tree/main/labs/solution-architecture-bytes/experiments)

Run from the repository root:

```sh
python3 labs/solution-architecture-bytes/experiments/offline_receipt.py
```

Observed local result on 11 December 2026: all eight unittest cases passed in Python using temporary SQLite databases. The tests cover successful receipt, lost response and client restart, duplicate submission, ID reuse with different payload, stale remaining quantity, revoked plant access, an unknown outcome without evidence, and revoked access during reconciliation. The repository file's Git blob hash matches the locally tested source. The mock uses a simplified caller-supplied plant permission set, not real authorization or PO-to-plant enforcement; it does not test concurrent workers, device scanning, OData or network transport. The code is a local simulation, not an MDK app, a CAP deployment, or an SAP integration. Its evidence is limited to the modeled behavior.

For the next practical stage, use a permitted SAP test system to inspect the Material Document service metadata, perform a read-only request, verify authorization and test a single approved synthetic receipt with a reversal plan. Only then create the CAP service, add the MDK client, configure Mobile Services, and test on a device in airplane mode. Access to BTP, Mobile Services, a supported client and the relevant SAP environment is a prerequisite, not assumed.

### Do not change what the operator counted

**Principle: keep the physical count separate from the rule that converts it.** If a queued receipt says “two cartons,” the system needs to know what those cartons contained when they were scanned. A successful sync cannot answer that question.

Imagine a delivery of replacement filters. The scanner is offline, and its last download says one carton contains twelve filters. The operator records two sealed cartons. By the time the device reconnects, the current product record says one carton contains ten. If the service converts the count using the new rule, it proposes twenty filters. If it simply trusts the old rule, it proposes twenty-four. Neither number has been confirmed by the operator.

The tempting fix is to always use the latest master data. That makes sense for the next scan, but not for a claim about what was already received. The opposite fix, always using the offline snapshot, will be wrong if the scanner was already out of date. I would preserve the original count, unit and conversion used, then ask receiving to check a reliable package label or count the pieces when the two rules disagree. If old and new pack sizes have distinct, reliable package identifiers, that evidence may resolve the mismatch without a manual count. Changing an unrelated product description should not put the receipt on hold.

[SAP documents the distinction between entry and stockkeeping units in Inventory Management](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/91b21005dded4984bcccf4a69ae1300c/f962bd534f22b44ce10000000a174cb4.html). The hold in this exercise is a proposed application rule, not a claim about what a particular SAP posting interface does. If receiving confirms twenty-four pieces, the corrected proposal still has to pass the target system's purchase order, unit and authorization checks. Verify what was actually posted against the material document; do not assume that the proposed quantity is the posted quantity.

**After listening: run the pre-posting check.** Save the Python below as `receipt_units.py` and run `python3 receipt_units.py`. In this exercise the item, packaging identity and base unit have already been matched. The receiving service supplies the conversion for that exact package from the current approved reference. The code returns an expected piece count for the next check, or no count if the evidence is insufficient. It makes no posting.

```python
def expected_pieces(cartons, captured_factor, current_factor):
    values = (cartons, captured_factor, current_factor)
    if any(type(value) is not int or value <= 0 for value in values):
        return "review", None
    if captured_factor != current_factor:
        return "review", None
    return "check_po_and_permissions", cartons * captured_factor


assert expected_pieces(2, 12, 12) == ("check_po_and_permissions", 24)
assert expected_pieces(2, 10, 10) == ("check_po_and_permissions", 20)
assert expected_pieces(2, 12, 10) == ("review", None)
assert expected_pieces(2, 10, 12) == ("review", None)
assert expected_pieces(2, 12, None) == ("review", None)
assert expected_pieces(2, None, 12) == ("review", None)
assert expected_pieces(0, 12, 12) == ("review", None)
assert expected_pieces(True, 12, 12) == ("review", None)
print("Eight receipt checks passed.")
```

Now try the interview follow-up: “Both counts fit on the purchase order. Why not post twenty and ask later?” A remaining quantity only tells you what the order can accept. It cannot tell you what came off the truck. Point to the piece of evidence that would settle the count, then say who can release the hold.

## 10. The AI question

AI is optional. A deterministic barcode decoder, quantity validation and an explicit state machine solve the critical workflow. An AI assistant may explain an error in plain language or group repeated exceptions, using sanitized logs, read-only access and reviewed documentation. Evaluate whether it reduces investigation time without inventing fixes. It must not resolve uncertain posting outcomes, override business rules or perform a stock movement by itself.

## What should be in the design pack?

A context diagram, sequence diagrams for success and failure, ADR, interface contract and field mapping, authorization matrix, data retention rules, error/retry catalogue, deployment and rollback plan, test evidence, effort assumptions, operating model and reconciliation runbook. Keep architecture ownership visible: the functional lead validates process semantics, integration and mobile engineers validate the contracts, security owns identity approval, and operations owns recovery after go-live.

A useful architecture review question: if the business accepts a 15-minute delay but cannot accept duplicate stock, how does that change the design? If the answer is still simply “use CAP and BTP,” the decision is not ready.

## Update log

- **21 December 2026:** Added an offline carton conversion exercise with a changed pack size and missing reference cases. The Python checks use local fixtures; no SAP system was run.

## Sources

Primary references checked on 2026-12-11. Product, release and configuration differences must still be confirmed in the target system.

- [SAP Mobile Services: offline OData overview](https://help.sap.com/doc/f53c64b93e5140918d676b927a3cd65b/Cloud/en-US/docs-en/guides/features/offline/overview.html)
- [SAP MDK: initialization and synchronization](https://help.sap.com/doc/f53c64b93e5140918d676b927a3cd65b/Cloud/en-US/docs-en/guides/features/offline/mdk/initialization-and-sync.html)
- [SAP MDK: error handling](https://help.sap.com/doc/f53c64b93e5140918d676b927a3cd65b/Cloud/en-US/docs-en/guides/features/offline/mdk/error-handling.html)
- [SAP MDK: OpenBarcodeScanner](https://help.sap.com/doc/3642933ef2e1478fb1578ef2acba4ae9/Latest/en-US/reference/schemadoc/Action/OpenBarcodeScanner.schema.html)
- [SAP S/4HANA Cloud Public Edition 2608: Material Document API operations](https://help.sap.com/docs/SAP_S4HANA_CLOUD/3f57e7df4a114edabffe8b2d581a59ed/1aef4e402acd4c8b8ec2ea2bfda7715b.html)
- [SAP S/4HANA 2025 FPS01: create material documents](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/eb2a39dd0c124fed8252f684002d55e1/8bb0d08295044ee3af444b4f2a6e4457.html)
- [SAP S/4HANA 2025 FPS02 EWM: RF receipt of handling units](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/9832125c23154a179bfa1784cdc9577a%20/466c454573cc4c9b8b675d568a12677e.html?locale=en-US&state=PRODUCTION&version=2025.002)
- [SAP RAP documentation](https://help.sap.com/docs/abap-cloud/abap-rap/abap-restful-application-programming-model?source=redirect)
- [CAP: outbound authentication](https://cap.cloud.sap/docs/guides/security/remote-authentication)
- [SAP BTP: configuring principal propagation](https://help.sap.com/docs/SAP_CMH/7fed87e523cd47e195510bf124a2f532/9eb1edf91805441fa772ddcc69eefac5.html?locale=en-US)
- [MDN: offline and background operation for PWAs](https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/Guides/Offline_and_background_operation)
- [Microsoft Learn: PWA local data storage](https://learn.microsoft.com/en-us/microsoft-edge/progressive-web-apps/how-to/offline)

## Continue learning

- [Find similar business requirements](/labs/solution-architecture-bytes/tasks/)
- [Compare offline-first, idempotency and recovery patterns](/labs/solution-architecture-bytes/patterns/)

- [Solution Architecture Bytes](/labs/solution-architecture-bytes/)
- [SAP inventory management](/labs/enterprise-context/inventory-management/)
- [SAP development architecture](/labs/enterprise-context/development/)
- [SAP integration operations](/labs/enterprise-context/integration-operations/)
- [Decision Design](/ddd/)
