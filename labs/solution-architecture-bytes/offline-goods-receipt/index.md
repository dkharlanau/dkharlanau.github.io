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
last_modified_at: 2026-12-25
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

**A receipt needs three separate proofs: what arrived, what the purchase order permits, and what the enterprise system actually posted.** A good offline warehouse application preserves each proof even when the network is unavailable. It does not try to turn one into another.

Imagine a warehouse that receives spare parts for factory equipment. A purchase order has forty pieces of a replacement filter. The first operator counts twenty-four pieces on a pallet. In another receiving area, a second operator counts twenty pieces from a later truck. Both have handheld scanners. At the time of the count, both devices show the same purchase order with forty pieces remaining. Then the wireless network stops working.

Each device has enough information to record a count. Neither can decide whether both receipts can still be posted. If the two counts are correct, the warehouse has received forty-four pieces against a purchase order for forty. What should happen to the extra four? This is a business question for purchasing and receiving, not a synchronization problem for the mobile developer.

## The three kinds of truth

Let us take the first proof. What arrived is an observation made in the physical world. A scan may identify a package, a product or a specific handling unit. A handling unit is an object that groups goods for logistics purposes, such as a labelled pallet. The meaning of its identifier depends on the receiving process. A barcode printed on all packages of the same product does not identify a particular carton. A unique pallet identifier may identify the pallet, but it still does not tell the system that somebody counted its contents correctly.

The application should preserve the count, the unit, the reference and the context of the observation. Who counted the goods? At what location? Against which order and item? Was the count a whole pallet, part of a pallet, or a number of separate pieces? A useful operator screen asks a limited number of precise questions. It should not force someone to understand the complete enterprise data model.

The second proof concerns the purchasing contract. Forty pieces were ordered, but the two operators together counted forty-four. We need current information about the order item, its receiving location, quantities already posted, relevant delivery status and the business tolerance for a difference. Tolerance is the amount of variation the business has chosen to allow. It might be zero, or it might allow some additional delivery, depending on the applicable agreement and configuration.

SAP documents how underdelivery, overdelivery and final delivery rules can affect receiving against a purchase order. These rules need to be interpreted for the actual target process. For example, the delivery-completed indicator and the calculation of an open quantity should not be treated as a universal prohibition on further receipts. The business process owner needs to confirm how the selected SAP application behaves. Our small example assumes a strict limit of forty pieces and no overdelivery. That assumption is not the default for every SAP system.

The third proof is the result of the goods movement. A material document is the ERP record of the movement. A successful intake of a mobile request is not that record. Depending on the process, the goods movement can update inventory, purchase order history and accounting. The application must communicate a confirmed result only after it has sufficient evidence about the actual posting.

Imagine that the user sees three separate indicators: Count saved, awaiting ERP, and posted. Those words matter because they describe different states. If the screen says “completed” immediately after saving the offline form, the next operator might start using stock that, from the enterprise process perspective, has not yet been received.

## Two valid observations can compete

Now return to the two handheld devices. We have twenty-four pieces in the first receipt and twenty in the second. Assume the count of forty-four really is correct, with separate physical references for each pallet. When the first device reconnects, the server can accept the request into its durable submission register. It can ask the authoritative system to validate and post twenty-four pieces. After a confirmed posting, the remaining quantity under the agreed strict rule is sixteen.

The second request arrives a moment later. The user has counted twenty pieces; the available capacity in the purchase order is now sixteen. We should not edit the observation down to sixteen without an explicit business decision. That would hide four actual pieces from the record. The appropriate action under our example policy is to send the second request for review. A receiving supervisor and purchasing may need to verify the count, agree on an order change, return excess goods or decide another permitted exception. The app must not invent a legal or contractual permission to receive them.

What if both requests arrive at exactly the same time? Suppose two workers each read the remaining quantity as forty, then independently decide that their own receipt fits. This is a race condition. The requests are valid in isolation, but their combination is not. Adding a unique request identifier will prevent processing the same request twice. It will not prevent two different requests from exceeding a common quantity limit.

We need the actual posting authority to enforce the relevant business rule consistently under concurrent activity. An application service may serialize work for a purchase order item to reduce collisions. Serialize means that it allows one operation to complete before the next operation makes its decision. But a lock in a BTP service cannot protect the ERP against someone posting through an existing standard SAP app or another integration. Revalidation in the custom service is valuable, and it is still not a substitute for the target system's controls.

Before building a pilot, I would demonstrate competing receipts using the actual authorized test environment. One posting could come from the new app, another from the standard process. We must check the resulting material documents and purchase order history, not just HTTP responses. If the target does not enforce the required invariant, the design must change before it can claim to protect that limit.

## When two messages describe one pallet

Change the example. Instead of two separate pallets, both operators accidentally count the same twenty pieces. Their devices generate different request identifiers because each operator has started a different submission. The purchase order can accept forty pieces, and the two proposals both fit. The ERP might have no reason to reject the second request if only the order quantity is checked.

We now need to distinguish two types of identity. The first identifies a submission. It tells the application that a network retry is asking about an earlier operation. The second identifies the physical receipt claim. It tells the business whether two requests refer to the same goods. If the second operator independently counts the same pallet, the physical claim may repeat even though the submission does not.

This distinction changes how we design the interface. If the process has trusted unique pallet or delivery-package references, include a reference with the right receipt scope. We should agree whether each reference represents a whole package or whether there can be multiple legitimate receipt operations against it. For example, one package may contain goods for multiple purchase order items. If a warehouse permits receiving parts separately, a package identifier alone is too broad a business key.

A shared receiving register can help enforce a contract defined for such claims. In our exercise, we choose the simplest case: one complete package for one order item, with a trusted package identity and no partial receipts. When the same claim appears with a new request identifier, the app sends the new request for review rather than issuing another posting. Real warehouses need a key and lifecycle appropriate to their process. Across other posting channels, the claim also needs protection through the agreed business procedure or posting authority. A service-side key cannot prove that a pallet was physically received if someone typed the wrong identifier.

Without a reliable reference, a quick matching algorithm will not solve the ambiguity. Two transactions with the same order, item and quantity might mean two identical deliveries. A real second delivery cannot be rejected simply because its numbers look familiar. Bring ambiguous observations to the attention of receiving while they still have access to the goods and paperwork. We can make the investigation easier without pretending it is automatic.

## Choose the application boundary

This is where technology choices become useful. If the warehouse already has a standard supported mobile receipt process that meets the business and connectivity requirements, I would start there. A large custom solution brings its own maintenance cost. If improving network coverage is cheaper than engineering reliable disconnected operation, that can also be a perfectly good architecture decision.

When disconnected capture is necessary, SAP Mobile Development Kit, or MDK, is one possible mobile application framework. With SAP Mobile Services and a compatible offline OData service, the application can download a permitted subset of business objects and retain local changes for later synchronization. OData is an interface protocol for exposing structured resources and operations. The mobile framework helps manage the offline store and communication. It does not determine whether a warehouse has received goods or whether an order can accept the quantities.

SAP's MDK documentation makes an important distinction between a completed upload and the outcome of the individual requests sent during that upload. An upload can finish from the transport perspective even when the backend has rejected particular operations. The application's error handling must examine those individual outcomes, including entries in ErrorArchive as applicable. Show the operator which count needs attention. Do not regard an empty progress bar as a material document.

A separate service implemented using the SAP Cloud Application Programming Model, or CAP, could own our receipt-intent register, the state of exceptions and an online worklist for supervisors. The ABAP RESTful Application Programming Model, or RAP, may be an alternative if the relevant business objects and service capabilities are available in the target system. We should compare the implementation and support responsibilities, not choose the programming model based on its acronym. Either route needs explicit rules around synchronization, authorization, business identity, transaction authority and recovery.

In the initial IM case, investigate the released Material Document API for the exact target edition and process. SAP provides examples of posting goods movements with header data and item information, including the purchase order reference and entered quantity. The real contract defines supported movements and references. Use the actual metadata and documentation rather than copying an illustrative mobile payload into the endpoint. In an EWM-controlled warehouse, use the correct inbound-delivery or warehouse process instead of bypassing its authority through an ordinary inventory interface.

## Protect what remains uncertain

One last scenario changes how we should implement recovery. The first device's twenty-four-piece receipt reaches the ERP. The posting succeeds, but the response is lost. The custom service does not yet know whether twenty-four pieces have been accepted. Meanwhile, the second device's request is waiting.

If we retry the first posting without establishing the outcome, we may create an additional material document. If we proceed with the second request based only on a cached figure, we may be reasoning about a quantity that is already out of date. A well-designed service marks the first outcome as unknown and reconciles it against an authorized source of posting evidence. If the agreed contract cannot establish a definitive result, recovery has to involve a responsible operator. In our example we hold competing requests at the same item while that uncertainty remains. In a real process, decide the narrowest relevant hold scope and how long the warehouse can tolerate it.

One important detail is that an integration reference is not automatically a unique idempotency key. SAP documentation for an API may include a reference field, but the presence of that field does not prove uniqueness or a reliable lookup after a timeout. Prove those properties for the actual posting contract. Without them, a local database that carefully remembers every request cannot guarantee that a remote write happened just once.

What would demonstrate the completed flow? Match the original request to the authoritative material document and its relevant item lines, quantity, unit, order reference and organizational scope. Reconcile the purchase order history and, where relevant, the downstream inventory and accounting consequences. If an expected twenty-four-piece receipt actually appears as twenty pieces or against the wrong item, the existence of a document number is not enough. We need to find out why the record differs from the intended business movement. A reversal, when necessary and authorized, is another business transaction that must be traceable.

In the pilot, I would measure how many observations are captured, how many are accepted by the intake service, how many have confirmed material documents, how many need review, and how old the unresolved cases are. Always make the denominator explicit. A hundred captured observations and ninety confirmed postings do not mean ten failures. Some may be waiting for a connection, some may be disputed, and a few may have an outcome that cannot yet be established. Those states require different responses.

I would keep AI outside the authoritative receiving decision. A language model can make a complex error message easier to understand, or suggest which documented issue an exception resembles. It cannot confirm the physical count from a generic barcode or create a permission to exceed the agreed quantity. A carefully designed set of deterministic checks and a real receiving supervisor are more appropriate for the critical path.

When you next see a warehouse application that promises offline operation, ask what its green receipt indicator actually means. Does it represent a locally captured observation, a request accepted into a server queue, or a confirmed material document? Then ask which component protects shared quantity when two different operators submit valid observations. If you can explain the difference between request identity, physical claim identity, and the ERP's business authority, you have moved beyond mobile synchronization to designing a reliable warehouse process.

## After listening: original design and implementation reference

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


## Test the physical claim and the shared posting capacity

Run the following small Python model before choosing an offline framework. It assumes one plant, one receiving location, whole pieces, no overdelivery, and one complete trusted package for one PO item. It distinguishes an observation, request identity, physical claim and the modeled ERP posting. All mock posting channels use the same in-memory authority; its `post` operation is treated as atomic in this single-threaded model. There is no real concurrent transaction or network. The local register holds an entire claim; a changed or rejected observation requires a separately authorized resolution workflow, not an automatic retry with a smaller quantity.

Save the code as `receipt_claims.py` and run `python3 receipt_claims.py` (Python 3, standard library only).

~~~python
from dataclasses import dataclass, replace

@dataclass(frozen=True)
class Count:
    request: str
    package: str
    item: tuple
    unit: str
    qty: int
    actor: str

class PostingAuthority:
    """One simplified atomic in-memory posting boundary, not SAP."""
    def __init__(self):
        self.orders = {("PO1", "10", "P1", "S1"): ("EA", 40),
                       ("PO1", "20", "P1", "S1"): ("EA", 30)}
        self.documents = {}

    def remaining(self, item):
        unit, limit = self.orders[item]
        return limit - sum(c.qty for c in self.documents.values()
                           if c.item == item)

    def post(self, key, c):
        # Treat this function as one atomic operation in the model.
        # All channels call the same authority.
        if key in self.documents:
            return "posted" if self.documents[key] == c else "review"
        if (c.item not in self.orders or c.unit != self.orders[c.item][0]
                or type(c.qty) is not int or c.qty <= 0
                or c.qty > self.remaining(c.item)):
            return "review"
        self.documents[key] = c
        return "posted"

class Intake:
    def __init__(self, authority):
        self.erp = authority
        self.requests = {}
        self.claims = {}
        self.states = {}
        self.allowed = {("Ana", "P1", "S1"), ("Ben", "P1", "S1")}

    def submit(self, c, lose_reply=False):
        if (len(c.item) != 4 or
                (c.actor, c.item[2], c.item[3]) not in self.allowed):
            return "review"
        if c.request in self.requests:
            return (self.states[c.request]
                    if self.requests[c.request] == c else "review")
        if (not c.request or not c.package or c.item not in self.erp.orders
                or c.unit != self.erp.orders[c.item][0]
                or type(c.qty) is not int or c.qty <= 0):
            return "review"
        # In this pilot one trusted package is received in full for one item.
        claim = (c.item, c.package)
        if claim in self.claims:
            return "review"
        if any(self.states[k] == "unknown" and v.item == c.item
               for k, v in self.requests.items()):
            return "hold"
        self.requests[c.request] = c
        self.claims[claim] = c.request
        state = self.erp.post("mobile:" + c.request, c)
        self.states[c.request] = ("unknown" if lose_reply and state == "posted"
                                  else state)
        return self.states[c.request]

    def reconcile(self, request):
        if self.states.get(request) != "unknown":
            return "review"
        c = self.requests[request]
        if (c.actor, c.item[2], c.item[3]) not in self.allowed:
            return "review"
        # A trusted exact lookup is assumed only in this mock.
        actual = self.erp.documents.get("mobile:" + request)
        if actual != c:
            return "hold"
        self.states[request] = "posted"
        return "posted"

def setup():
    return Intake(PostingAuthority())

item = ("PO1", "10", "P1", "S1")
other = ("PO1", "20", "P1", "S1")
a = Count("r1", "pallet-a", item, "EA", 24, "Ana")
b = Count("r2", "pallet-b", item, "EA", 20, "Ben")
checks = []
def check(value):
    checks.append(value)
    assert value, f"check {len(checks)}"

s = setup()
check(s.submit(a) == "posted")
check(s.erp.remaining(item) == 16)
check(s.submit(b) == "review")
check(s.requests["r2"].qty == 20)
check(len(s.erp.documents) == 1)
check(s.submit(a) == "posted")
check(len(s.erp.documents) == 1)
check(s.submit(replace(a, qty=23)) == "review")
check(s.erp.remaining(item) == 16)

s = setup()
small = replace(a, qty=20)
check(s.submit(small) == "posted")
check(s.submit(replace(small, request="copy", actor="Ben")) == "review")
check(s.submit(b) == "posted")
check(s.erp.remaining(item) == 0)
check(len(s.erp.documents) == 2)

s = setup()
# Standard-app posting uses the same modeled authority, not this intake.
external = replace(a, request="standard", package="other", qty=25)
check(s.erp.post("standard:1", external) == "posted")
check(s.submit(b) == "review")
check(s.erp.remaining(item) == 15)
check(s.submit(replace(a, item=other, qty=15)) == "posted")
check(s.erp.remaining(other) == 15)

s = setup()
check(s.submit(a, lose_reply=True) == "unknown")
check(s.submit(a) == "unknown")
check(s.submit(b) == "hold")
check(s.submit(replace(b, request="other", item=other)) == "posted")
check(s.erp.remaining(item) == 16)
s.allowed.remove(("Ana", "P1", "S1"))
check(s.reconcile(a.request) == "review")
s.allowed.add(("Ana", "P1", "S1"))
actual = s.erp.documents.pop("mobile:r1")
check(s.reconcile(a.request) == "hold")
s.erp.documents["mobile:r1"] = replace(actual, qty=23)
check(s.reconcile(a.request) == "hold")
s.erp.documents["mobile:r1"] = actual
check(s.reconcile(a.request) == "posted")
check(s.submit(b) == "review")
check(s.erp.remaining(item) == 16)

for faulty in (
    replace(a, package=""), replace(a, request=""),
    replace(a, qty=0), replace(a, qty=-1), replace(a, qty=True),
    replace(a, unit="BOX"), replace(a, actor="Guest"),
    replace(a, item=("PO1", "10", "P2", "S1")),
    replace(a, item=("PO1", "99", "P1", "S1")),
    replace(a, item=("PO1", "10", "P1", "S2"))
):
    s = setup()
    check(s.submit(faulty) == "review")
    check(not s.erp.documents)
print(f"{len(checks)} receipt-claim checks passed.")
~~~

Expected: `50 receipt-claim checks passed.` The 24-piece receipt leaves only 16 against an assumed strict limit of 40; a separate 20-piece receipt remains recorded but is not posted. Two different request IDs for the same whole-package claim require review, while distinct claims can legitimately use the full quantity. A standard-channel receipt also reduces capacity in the shared authority. A lost reply prevents further automatic processing for the same item until exact evidence resolves it; a missing or mismatched document and a revoked permission do not confirm the outcome. Ten deliberately faulty implementations were rejected by the checks. This does not prove concurrency control, device persistence, real identities, global claim enforcement across channels, physical counting, SAP API semantics or any real stock movement. The mock uses a trusted lookup that must be independently established in a real system. A change of process, closure or tolerance can require a different business rule.

For real design, see SAP's [underdelivery, overdelivery and final-delivery guidance](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/9905622a5c1f49ba84e9076fc83a9c2c/af63bd534f22b44ce10000000a174cb4.html), [material document creation](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/eb2a39dd0c124fed8252f684002d55e1/8bb0d08295044ee3af444b4f2a6e4457.html) and [MDK error handling](https://help.sap.com/doc/f53c64b93e5140918d676b927a3cd65b/Cloud/en-US/docs-en/guides/features/offline/mdk/error-handling.html). Validate the applicable edition and scope before implementing a pilot. For the mobile-service lifecycle and recovery architecture, use the companion [offline mobile operations study](/labs/solution-architecture-bytes/offline-mobile-operations/).

## Update log

- **25 December 2026:** Added the spoken goods-receipt walkthrough on physical observations, shared PO capacity, distinct receipt identity and authoritative posting evidence. Added the local 50-check model (ten defective variants rejected), preserving the original architecture, unit-conversion practice and references. No SAP, device, network, warehouse or hardware test performed.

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
