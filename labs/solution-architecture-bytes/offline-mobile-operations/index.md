---
layout: solution-study
breadcrumb_label: Offline mobile operations
study_sections:
- {id: a-candidate-btp-architecture, label: Architecture}
- {id: start-with-the-operating-model, label: Offline work}
- {id: the-cap-decision, label: When to use CAP}
- {id: follow-one-task-through-the-boundaries, label: Receipt walkthrough, exercise: true}
- {id: when-the-reply-is-lost, label: Recovery decisions}
- {id: build-the-first-vertical-slice, label: Pilot exercise}
- {id: what-would-change-the-decision, label: Recommendation}
- {id: study-title, label: Practice questions}
title: Offline mobile operations around SAP S/4HANA
description: Design an offline warehouse application using MDK, Mobile Services, CAP and S/4HANA, with ownership,
  synchronisation and recovery decisions.
permalink: /labs/solution-architecture-bytes/offline-mobile-operations/
author: Dzmitryi Kharlanau
content_model: architecture
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_modified_at: '2026-12-16'
last_reviewed: '2026-12-16'
review_method: Agent editorial review of an illustrative architecture and linked public product documentation. No
  customer deployment or target-system test is claimed.
search_intent: Offline mobile application architecture with SAP BTP CAP MDK and S/4HANA
career_impact: mapped
career_skills:
- integration-patterns
- logistics-inventory
- integration-recovery
tags:
- enterprise-architecture
- sap-s4hana
- solution-design
hide_global_cta: true
structured_data:
  type: TechArticle
source_links:
- title: SAP Mobile Services — initialization and synchronization
  url: https://help.sap.com/doc/f53c64b93e5140918d676b927a3cd65b/Cloud/en-US/docs-en/guides/features/offline/mdk/initialization-and-sync.html
- title: SAP Mobile Services — handling failed requests
  url: https://help.sap.com/doc/f53c64b93e5140918d676b927a3cd65b/Cloud/en-US/docs-en/guides/features/offline/common/handling-failed-requests/handling-failed-requests.html
- title: CAP authorization
  url: https://cap.cloud.sap/docs/guides/security/authorization
- title: SAP BTP Connectivity — cloud to on-premise
  url: https://help.sap.com/docs/CP_CONNECTIVITY/cca91383641e40ffbe03bdc78f00f681/70b8ef33812e486d8b745a0b47fd093e.html
- title: CAP service integration
  url: https://cap.cloud.sap/docs/guides/integration/
- title: CAP Node.js — transaction management
  url: https://cap.cloud.sap/docs/node.js/cds-tx
- title: SAP S/4HANA Cloud Public Edition — Material Document API operations
  url: https://help.sap.com/docs/SAP_S4HANA_CLOUD/3f57e7df4a114edabffe8b2d581a59ed/1aef4e402acd4c8b8ec2ea2bfda7715b.html
- title: SAP S/4HANA Cloud Public Edition — material document header
  url: https://help.sap.com/docs/SAP_S4HANA_CLOUD/3f57e7df4a114edabffe8b2d581a59ed/5dcc19581bc30a02e10000000a44147b.html?locale=en-US
- title: SAP EWM — goods receipt optimisation and inbound deliveries
  url: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/9832125c23154a179bfa1784cdc9577a/73c8cb53ad377114e10000000a174cb4.html
related:
- /labs/solution-architecture-bytes/offline-goods-receipt/
- /labs/solution-architecture-bytes/b2b-order-portal/
# ai-discovery-managed:start
primary_topic: "sap-architecture-decisions"
ai_sidecar: "/ai/pages/labs--solution-architecture-bytes--offline-mobile-operations.json"
entity_mentions:
  - "sap-s4hana"
semantic_links:
  - type: "parent_context"
    title: "Solution Architecture Bytes — enterprise solution studies"
    url: "/labs/solution-architecture-bytes/"
  - type: "related_topic"
    title: "Offline warehouse goods receipt with SAP S/4HANA: MDK, CAP or RAP?"
    url: "/labs/solution-architecture-bytes/offline-goods-receipt/"
  - type: "related_topic"
    title: "B2B order portal connected to SAP S/4HANA"
    url: "/labs/solution-architecture-bytes/b2b-order-portal/"
# ai-discovery-managed:end
---
# Offline mobile operations around SAP S/4HANA

{% include labs/solution-byline.html %}

The delivery note says 48 cartons. The operator counts 36. Wi-Fi drops just as she scans the pallet. Five minutes later, Sales calls. *Can we use those 36 cartons for an urgent order?*
{: .journal-lead}

My first question for the warehouse manager would be, “Where do you put the pallet while the scanner is offline?” The answer changes both the mobile application and the process on the dock.

## How the app connects to S/4HANA
{: #a-candidate-btp-architecture}

{% include labs/offline-mobile-flow.html %}

In this workshop, a fictional distributor wants one app for receiving, picking and exceptions across several warehouses. The diagram shows the first site, which uses SAP Inventory Management. The second runs Extended Warehouse Management (EWM). I would start with a partial receipt against a purchase order at the first site.

I would use SAP Mobile Development Kit (MDK) for the app. Before the shift, it downloads assigned work into an encrypted local store. [SAP Mobile Services]({{ page.source_links[0].url }}) handles offline OData synchronisation. Defining requests specify which data the device downloads.

If the app downloads only open tasks, a completed task can disappear before the operator sees the result. I would give recent submissions their own download query.

SAP Business Technology Platform (BTP) hosts Mobile Services and, in this proposal, a service built with the SAP Cloud Application Programming Model (CAP). The CAP application exposes a small OData service to the app and keeps a record of each submission for the supervisor. Its [SAP integration]({{ page.source_links[4].url }}) calls the appropriate backend API. S/4HANA decides whether to post the receipt.

### What we add to the SAP mobile stack

I would draw the first boundary at the word “saved”. The handset can promise to remember a count. Only the inventory system can give me a posted receipt. Between those two events someone has to remember which submission we are looking for.

{% include labs/solution-architecture.html %}

The worker accepts S17 for 36 cartons. SAP posts the movement, then the reply disappears. On restart the same S17 must lead to a document number and year or to an investigation. A unique key in the CAP database alone cannot prove what happened in SAP.

## What can the warehouse do offline?
{: #start-with-the-operating-model}

For the pilot, I would agree on one measurable requirement with the site manager. Receiving must be able to unload a truck during a 30-minute outage and account for every pallet when the network returns. The warehouse manager suggests a marked bay where the team can hold goods until SAP confirms the receipt.

<div class="table-scroll study-table study-table--compact" role="region" aria-label="Proposed rules for offline warehouse work" tabindex="0">
  <table class="study-table__table">
    <thead><tr><th scope="col">Activity</th><th scope="col">Offline</th><th scope="col">Back online</th></tr></thead>
    <tbody>
      <tr><th scope="row">Receiving</th><td>Count and hold</td><td>Check and post receipt</td></tr>
      <tr><th scope="row">Picking</th><td>Pause shared picks</td><td>Verify assignment</td></tr>
      <tr><th scope="row">Damage</th><td>Isolate cartons</td><td>Review stock status</td></tr>
    </tbody>
  </table>
</div>

Why pause a pick when the same scanner can receive goods? Two operators may have downloaded the same worklist. If one takes the last carton, the other has no way to know. To control the risk of a double pick, I would allow offline picking only where the site can guarantee exclusive access to the stock throughout the outage.

At the EWM site the starting point is the [inbound delivery]({{ page.source_links[8].url }}), the handling unit and the warehouse steps the site actually uses. The mobile screen may look identical. The operation behind **Confirm** can be quite different. I would verify the supported EWM process before reusing any posting logic from the first site.

My answer to Sales is “I can confirm the count.” Even after posting, the cartons may be in quality inspection or committed to another order. The next check is [availability for the requested date](/labs/enterprise-context/atp/).

## Would I build a CAP service?
{: #the-cap-decision}

Imagine a scanner breaks at the end of the shift. Can the supervisor find out which receipts SAP accepted, which ones need attention and which ones never left that device?

A server can list the submissions it received. How could it list the ones it never saw? I would keep a physical handover procedure for unacknowledged pallets. For submissions that did reach the server, I want an answer from any authorised workstation.

First, try the standard warehouse application with the actual devices and network coverage. If offline capture is essential, test MDK and Mobile Services against a released backend service. Can it restrict work by operator, retain submissions, return a result after the task closes and support a supervisor’s investigation? If it can, I would leave CAP out.

For this distributor I assume two different backends and one supervisor queue across sites. That is where I would pay for a separate service, its database and the team to operate it. I would model two objects.

- **Assigned task.** At the first site this is an application assignment against a purchase order item. At the second it can refer to an EWM task. Refresh the assignment and its version when work changes.
- **Submission.** A record of what the operator observed. Keep its ID, task version, quantity, unit and capture time. Record the outcome and SAP reference separately.

In this design, the service restricts reads and writes by operator and warehouse assignment. A filter on the device only affects the download. Check the chosen runtime’s [CAP authorisation rules]({{ page.source_links[2].url }}) and test a request for a different warehouse.

<details class="solution-study__detail">
  <summary>Which identity reaches an on-premise S/4HANA system?</summary>
  <p>For a call in the operator’s session one option is a BTP destination, the Connectivity service and <a href="{{ page.source_links[3].url }}">Cloud Connector with principal propagation</a>. That gives SAP a user identity against which it can check permissions.</p>
  <p>A background worker may run after the operator signs out. If it uses a technical identity, limit its scope, keep the original operator in the audit trail and recheck the current business authorisation before posting. For a cloud system, check the released API and communication arrangement for that edition.</p>
</details>

## Follow the 36 cartons
{: #follow-one-task-through-the-boundaries}

<figure class="atlas-process-map" aria-labelledby="receipt-trace">
  <figcaption id="receipt-trace">One possible shift at the Inventory Management site. The times and references are illustrative.</figcaption>
  <ol class="atlas-process-map__steps">
    <li><strong>08:00 · Download</strong><span>Task R42, version 7</span><small>The purchase order item has 48 cartons open. The app downloads the assignment and the permitted unit.</small></li>
    <li><strong>08:15 · Count</strong><span>Saved on device</span><small>The operator records 36 cartons against R42. The app saves submission S17 locally and keeps its ID through a restart.</small></li>
    <li><strong>08:24 · Reconnect</strong><span>Pending in CAP</span><small>The service checks access and records S17 once. A background worker checks the current task and purchase order before requesting the receipt.</small></li>
    <li><strong>08:25 · Post</strong><span>Recorded in SAP</span><small>The unit and open quantity match, and the site accepts partial receipts. S/4HANA posts 36 cartons. The worker records the material document number and year against S17.</small></li>
    <li><strong>08:26 · Refresh</strong><span>Confirmed on device</span><small>The app downloads the outcome. The supervisor can trace the posted 36 cartons and investigate the remaining 12 separately.</small></li>
  </ol>
</figure>

{% include labs/solution-choice.html %}

For a concrete API example, SAP documents a create operation on `A_MaterialDocumentHeader` in the [Material Document API for S/4HANA Cloud Public Edition]({{ page.source_links[6].url }}). The [document number and year]({{ page.source_links[7].url }}) identify the result. Before using this operation, check the release, permitted movement and reference document at the target site.

## What if the reply never arrives?
{: #when-the-reply-is-lost}

Make one change to the example. SAP posts the 36 cartons at 08:25. The connection drops before the worker saves the document reference. On the phone, S17 is still pending. In SAP, stock has already changed.

<mark class="key-idea">A timeout tells me what the caller missed. It tells me very little about what SAP committed.</mark>

A unique key on S17 stops a second copy of the same submission in CAP. The remote posting has its own transaction. [CAP’s transaction documentation]({{ page.source_links[5].url }}) explains why a local commit cannot guarantee the result of a separate transaction.

My design would record the posting attempt before calling SAP. After a restart, the worker can then distinguish a new submission from one it may already have sent. If the outcome is **uncertain**, block automatic reposting. A **rejected** request needs a reason and a correction. Combining both under “Error” invites someone to press Retry on a receipt that may already exist.

Try changing one condition at a time. What would you ask the supervisor to do?

<details class="solution-study__detail">
  <summary>The supervisor reassigned R42 while the phone was offline.</summary>
  <p>Check the current assignment against version 7 before posting. Keep the count for investigation under the site’s access rules. If the assignment changed, stop the posting and ask the supervisor which operator has the pallet. A fresh download alone could hide the discrepancy.</p>
</details>
<details class="solution-study__detail">
  <summary>Two devices each submit a count of 36.</summary>
  <p>Compare the physical pallet reference and task history. Two different submission IDs can describe the same pallet. Conversely, two pallets may contain exactly the same quantity. When the site cannot distinguish the two, require an online assignment check before releasing the stock.</p>
</details>
<details class="solution-study__detail">
  <summary>SAP may have posted S17. Can support press Retry?</summary>
  <p>First look for a document through a supported, unique business reference. If there is a match, attach the document number and year to S17 and return the result. If the API cannot establish the outcome, route it to the receiving supervisor for a document and purchase order history check. Keep it on hold while the evidence is inconclusive.</p>
  <p>There is another failure path. A service can reject an uploaded OData request. Inspect the <a href="{{ page.source_links[1].url }}">Offline OData ErrorArchive</a> for those errors. A posting failure in the background worker belongs in the submission record and the supervisor’s queue.</p>
</details>

## The pilot I would run
{: #build-the-first-vertical-slice}

Give two operators a scanner each, disconnect one and reassign its task from the supervisor’s workstation. Then run a valid partial receipt and interrupt the reply after posting. Hand the second scanner to the next shift. Ask them to locate the pallet and prove how many cartons SAP received.

The receiving supervisor should be able to show the pallet, the integration team to trace S17 and the inventory team to find exactly one matching document for the valid receipt. Measure the age of unresolved submissions, the time needed to clear them and how long a replacement device takes to download its work. Repeat with a revoked user and check what remains on the device after sign-out.

## What would change my decision?
{: #what-would-change-the-decision}

If a shift can continue safely with a marked bay and a later posting, offline capture has a clear purpose. If the next activity needs an immediate stock guarantee, I would price reliable coverage at that point in the warehouse before funding an offline extension.

For the next workshop I would take the [goods receipt design](/labs/solution-architecture-bytes/offline-goods-receipt/) and run the same MDK client against two options, a CAP application and a suitable released ABAP service. I would ask both teams to demonstrate recovery after a lost reply. The [integration operations guide](/labs/enterprise-context/integration-operations/) helps define who investigates the exceptions.

*The SAP references describe product behaviour. This proposed workflow still needs testing in the target landscape.*
