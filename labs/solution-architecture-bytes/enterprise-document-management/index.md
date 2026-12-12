---
layout: default
title: "Document management for 65,000 users: architecture and sizing"
description: "Compare ECM and workflow platforms for 65,000 users, estimate concurrent load and storage, and design secure integration with SAP S/4HANA."
permalink: /labs/solution-architecture-bytes/enterprise-document-management/
case_id: SAB-002
case_revision: 1
solution_scope:
  product: Document platforms, process automation and SAP attachment integration
  release: Mixed vendor references, including Alfresco 26.1 and Camunda 8; target versions unknown.
  boundary: The supplied request and vendor statements do not establish measured capacity for 65,000 users.
solution_evidence:
  sources: Supplied question screenshot and public product references; original discussion not independently verified.
  local_check: Illustrative workload and capacity calculations; no performance experiment.
  target_system: No platform benchmark or target deployment tested.
case_next_check: What common workload, access and retention test would let us compare the eligible platforms fairly?
case_history:
- revision: 1
  date: '2026-12-12'
  change_type: baseline
  summary: Recorded the workload-based document-platform comparison.
  reason: Preserve the assumptions that separate user population from measured platform capacity.
  source_commit: a716bb5e5cebf7967a4293ea4fbc58ae6a7bf183
author: "Dzmitryi Kharlanau"
content_model: architecture
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_modified_at: 2026-12-12
last_reviewed: 2026-12-11
review_method: "Agent review of vendor documentation, arithmetic and design trade-offs; original discussion supplied as a screenshot, not independently verified; no production benchmark claimed."
search_intent: "Enterprise document management system for 65000 users architecture sizing SAP ECM vendor selection"
career_impact: mapped
career_skills: [lead-decision, integration-development, delivery-testing]
tags: [enterprise-architecture, document-management, ecm, capacity-planning, sap-s4hana, workflow]
hide_global_cta: true
structured_data:
  type: TechArticle
primary_topic: "sap-s4hana"
ai_sidecar: "/ai/pages/labs--solution-architecture-bytes--enterprise-document-management.json"
semantic_links:
  - type: parent_context
    title: "Solution Architecture Bytes"
    url: "/labs/solution-architecture-bytes/"
  - type: related_topic
    title: "Enterprise architecture tasks"
    url: "/labs/solution-architecture-bytes/tasks/"
  - type: related_topic
    title: "Enterprise solution patterns"
    url: "/labs/solution-architecture-bytes/patterns/"
  - type: integrates_with
    title: "SAP enterprise integration patterns"
    url: "/labs/enterprise-context/integrations/"
# ai-discovery-managed:start
primary_topic: "sap-s4hana"
ai_sidecar: "/ai/pages/labs--solution-architecture-bytes--enterprise-document-management.json"
semantic_links:
  - type: "parent_context"
    title: "SAP and AI learning labs"
    url: "/labs/"
  - type: "parent_context"
    title: "Solution Architecture Bytes — SAP S/4HANA design studies"
    url: "/labs/solution-architecture-bytes/"
  - type: "same_domain"
    title: "Business Request Radar — enterprise architecture problems and options"
    url: "/labs/solution-architecture-bytes/business-requests/"
  - type: "same_domain"
    title: "Enterprise architecture market demand — public RFPs and real projects"
    url: "/labs/solution-architecture-bytes/market-demand/"
  - type: "same_domain"
    title: "SAP solution design navigator — choose an implementation approach"
    url: "/labs/solution-architecture-bytes/solution-navigator/"
  - type: "same_domain"
    title: "From a goods movement to an FI posting"
    url: "/labs/enterprise-context/finance-logistics/"
source_links:
  - title: "SharePoint Online Limits"
    url: "https://learn.microsoft.com/en-us/office365/servicedescriptions/sharepoint-online-service-description/sharepoint-online-limits"
  - title: "Avoid Getting Throttled or Blocked in SharePoint Online"
    url: "https://learn.microsoft.com/en-us/sharepoint/dev/general-development/how-to-avoid-getting-throttled-or-blocked-in-sharepoint-online"
  - title: "Power Platform Request Limits and Allocations"
    url: "https://learn.microsoft.com/en-us/power-platform/admin/api-request-limits-allocations"
  - title: "Directum RX 50,000-User Load-Test Announcement"
    url: "https://www.directum.ru/blog-post/v_directum_rx_mogut_odnovremenno_rabotat_50_tys_polzovatelejj"
  - title: "Directum RX Technical Requirements"
    url: "https://www.directum.ru/products/directum/technical_requirements"
  - title: "OpenText Content Management Documentation"
    url: "https://developer.opentext.com/ce/products/content-management"
  - title: "IBM Enterprise Content Management"
    url: "https://www.ibm.com/solutions/enterprise-content-management"
  - title: "Alfresco Content Services: High-Throughput Clustering"
    url: "https://docs.hyland.com/r/Alfresco/Alfresco-Content-Services/26.1/Alfresco-Content-Services/Administer/High-availability-features/Clustering/Recommendations-for-split-architecture/Scenario-Clustering-for-high-throughput?contentId=wAMI6GmBQGdjWCsz6v5UxQ"
  - title: "Camunda Sizing and Benchmarks"
    url: "https://docs.camunda.io/docs/components/best-practices/architecture/sizing-benchmarks/"
  - title: "Connect Your Own Repository to Document Management Service"
    url: "https://help.sap.com/docs/document-management-service/sap-document-management-service/connecting-your-own-repository-to-document-management-service-integration-option?locale=en-US"
  - title: "SAP S/4HANA External Content Repositories"
    url: "https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/4c3d1c6b3d744f84aab4c273f979f430/f0c8ccb85a2f4af98abb36ffa0458a24.html"
  - title: "SAP S/4HANA Cloud Public Edition Attachment Storage"
    url: "https://help.sap.com/docs/SAP_S4HANA_CLOUD/a630d57fc5004c6383e7a81efee7a8bb/9f2f1c9e067645418a20375211e1ea04.html"
# ai-discovery-managed:end
---
# Can a document management system support 65,000 users?

I came across a question about introducing corporate document management for 65,000 users. It is an interesting number, but I would not use it to select a platform yet. A company with 65,000 employees who occasionally sign a document and a company with 65,000 people editing, uploading and searching at the same time have very different workloads.

This study is inspired by a professional discussion supplied as a screenshot on 11 December 2026. The only concrete requirement available to me is the stated user count and the need for document management. I do not know the organization, geography, existing landscape or actual concurrency. The scenarios and numbers below are illustrative design assumptions, not facts about that customer or a project I delivered.

## First decide what the system must do

Document management can mean several different things:

| Requirement | Main capability | Example |
|---|---|---|
| Everyday collaboration | Document libraries, versions and shared editing | Team policies and working documents |
| Controlled document lifecycle | Enterprise content management (ECM), records, retention and legal holds | Signed contracts and controlled records |
| Business process execution | BPM/workflow, tasks, timers and approvals | Review a supplier agreement |
| SAP business-document access | Object-linked attachments and document information records where applicable | Open a purchase order attachment |
| Legally significant exchange | Qualified or otherwise applicable signatures, exchange and evidence services | Sign and exchange an external agreement |

The boundaries overlap, but the last four requirements do not follow automatically from buying a file repository. If the customer primarily needs invoice approval, the process engine may matter more than document storage. If the customer must preserve controlled records for ten years, retention and evidence matter more than the number of collaboration features.

In discovery I would ask for total named users, peak authenticated sessions, actively interacting users and expected operation rates separately. Then I would collect the top workflows, search frequency, file sizes and versions, migration volumes, business-object links, retention and signature rules, external users, security classifications, RTO/RPO, permitted hosting, existing licenses and regional procurement restrictions. Until those are known, a product recommendation remains conditional.

## Turn user count into a workload

Assume 65,000 named users, two business operations per minute for each concurrently active user and four application/backend calls per operation. The four-call multiplier is a placeholder, not a measured API cost. Use observed transaction traces to replace it.

| Active share | Active users | Business operations/s | Application calls/s |
|---:|---:|---:|---:|
| 2% | 1,300 | 43 | 173 |
| 10% | 6,500 | 217 | 867 |
| 25% | 16,250 | 542 | 2,167 |
| 100% | 65,000 | 2,167 | 8,667 |

The calculation is active users multiplied by operations per minute, divided by 60. A separate multiplier describes API fan-out. Vendor-specific quotas may be in resource units rather than raw calls, so never compare this table directly with an API quota.

A session does not mean continuous activity. Include login bursts, large downloads, expensive searches, permission checks and background work. If a deadline makes everyone submit a form in the same five-minute interval, a normal-day average will miss the peak. File transfer bandwidth, workflow events, metadata database writes and indexing queues each need their own demand model.

For storage, suppose 20,000 new documents per workday at 2 MB each, 250 workdays per year and a five-year horizon. That is 50 TB of original content using decimal units. With an illustrative 1.5 multiplier for additional versions, it becomes 75 TB. Existing migration content, rendition files, search indexes, audit, replication, backup and retention exceptions are additional. Compression and deduplication depend on the actual file mix and platform.

## Which products would I shortlist?

| Candidate | Good reason to assess it | Trade-off / validation |
|---|---|---|
| Microsoft SharePoint Online + Power Automate | Microsoft 365 is already available and collaboration dominates | Information architecture, unique permissions, throttling, workflow entitlements and connector limits |
| OpenText Content Management (Extended ECM) | Governed enterprise content integrated with SAP and other enterprise applications | Commercial and operational complexity; verify relevant SAP integration package, licensing and scale |
| IBM FileNet Content Manager | Complex content services and automation requirements | Platform skills, sizing, integration and commercial terms |
| Hyland Alfresco Content Services | A configurable ECM platform with clustering options | Design and operate repository, database, content store, search and transformation capacity |
| Directum RX | ECM/BPM and local deployment requirements where eligible | Confirm regional availability, support, applicable signature rules and actual workload against vendor benchmark |
| SAP Document Management service | Document capabilities inside SAP-connected business applications | Verify service plan, entitlements and quotas; do not equate an application document service with a complete corporate records and workflow suite |
| Custom content service + Camunda or another workflow engine | An unusual business model or constraint genuinely prevents standard fit | Highest ownership burden: access control, records, search, migration, legal evidence, upgrades and recovery must be designed |

Do not award a platform on the basis of this table. Start with procurement and security eligibility, required functions and the existing estate. Shortlist two or three eligible options and test the same workload and business processes.

### What published limits and benchmarks actually prove

Microsoft documents up to two million users per SharePoint site collection and up to 30 million items in a list or library. Its unique-permission guidance recommends limiting separate scopes to 5,000 per list or library, with a supported maximum of 50,000. These are service boundaries, not throughput guarantees. Its API protection can return HTTP 429 or 503; clients must honor retry instructions. Power Automate has separate action, connector and licensing constraints. This makes permission topology and workflow design important even when the user count fits.

Directum published a 2023 load-test announcement reporting 50,000 simultaneous connections. It extrapolates from that workload to a larger population. Its technical requirements state that installations above 5,000 users require individual sizing based on activity and data. I would request the test profile, version, data set, infrastructure, percentile results and failover behavior. It does not establish that 65,000 simultaneous active users are supported for this customer's scenario.

Hyland documents an Alfresco high-throughput reference with multiple content service nodes behind a load balancer, a shared repository database/content store and Elasticsearch. This is a useful architecture starting point, not a sizing result for the requested workload.

OpenText describes integration with SAP, Microsoft 365 and other enterprise systems. Camunda publishes workflow sizing guidance and recommends workload-specific benchmarks. Neither a workflow engine benchmark nor an ECM marketing claim establishes end-to-end capacity for this project.

## Separate responsibilities in a reference architecture

```text
Employees / partners
   |
Enterprise identity provider -- MFA, lifecycle, group membership
   |
Web / mobile experience -- load balancer or managed SaaS entry
   |
ECM / document API -------- BPM / approval engine
   |                           |
   |                           +-- approved SAP API or integration
   |                                    |
Metadata + access rules                 S/4HANA business objects
   |                                    |
Content repository <------- document ID / business object link
   |
Events / bounded queues --> malware checks, OCR, indexing, notifications
   |
Permission-aware search + records/retention + audit and monitoring
```

This diagram shows responsibilities, not a prescription to build every component. A mature ECM may provide several layers internally. A SaaS deployment may hide its infrastructure. For a self-managed deployment, use supported high-availability architecture, capacity-test stateful dependencies and define restore procedures. Adding more application servers does not remove a bottleneck in a database, search service or content store.

I would keep SAP as the owner of purchase orders, invoices and other business transactions, and a designated ECM as the authority for document versions and retention. A workflow engine owns the approval state unless that process is already owned by SAP. Define which system may create, update, release and delete each object.

## How SAP integration could work

Consider a procurement agreement approved in the ECM. The ERP object and document have different lifecycles. Use stable identifiers and an authorized relationship between the document ID, version and business object key. A workflow can call a released SAP service only where business scope and authorizations permit it. Store the integration result and reconcile uncertain outcomes before retrying. A technical approval success is not evidence that the purchase order was changed.

SAP documents its Attachment Service, DMS and external content repository mechanisms. In S/4HANA on-premise 2025 FPS02, the documented options include CMIS and ArchiveLink-based repositories; in Public Edition 2608, SAP describes a CMIS-based default repository on BTP and supported third-party integration. The application stores relevant metadata while the binary content resides in the repository. Check the specific business object's attachment support, repository compatibility, communication arrangement and release rather than assume one universal SAP interface.

SAP Document Management service provides CMIS-based document capabilities and can use its own storage or supported external repositories. It may be an integration or application component, not necessarily the company-wide system.

Avoid storing the same file in both SAP and ECM without a deliberate replication and retention policy. Do not expose unrestricted storage URLs or rely on a document ID as authorization. Use the supported integration contract, not direct writes to SAP attachment tables.

## Security is part of capacity

A document must remain protected when opened from search results, previews, OCR output, cached metadata and an AI assistant. Use centralized identity, group-based access where feasible, explicit exceptions, least-privilege integration accounts and independent authorization at each service. Test access revocation and permission changes through search and cache. A search index that reveals document titles to unauthorized users is already a data leak.

Retention rules, legal holds, audit integrity, encryption, malware handling, document deletion and signature validity must follow the business and regulatory context. Establish regional requirements before selecting a platform. Verify that backup and restoration preserve content, versions, metadata, permissions and document-to-ERP links, not only files.

## A practical proof before a 65,000-user rollout

Start with a representative, authorized test environment; for managed SaaS, agree load-test rules and limits with the provider. Use synthetic documents and users. Do not stress a production tenant.

| Test | Evidence to collect |
|---|---|
| Normal peak mixed reads/writes and approvals | p50/p95/p99 latency, operation rates, failure rate |
| Burst of logins and deadline submissions | Admission rate, authentication errors, queue age |
| Large documents and sustained upload | Transfer throughput, storage errors, scan backlog |
| Search while indexing and changing access | Search latency, freshness and zero unauthorized results |
| Downstream SAP unavailable or response lost | Durable workflow state, safe retry/reconciliation, no duplicated business action |
| Failure of a supported infrastructure component | Measured recovery within agreed RTO/RPO |
| Migration and version reconciliation | Counts, hashes where suitable, metadata, permissions, links and exception closure |

A useful initial acceptance target might be p95 under two seconds for small metadata operations at the agreed normal peak, with different budgets for search, large files and asynchronous approvals. This is a proposed target, not measured product performance. Agree actual SLOs with the business. Run ramp, steady-state, burst and soak tests, including background indexing and normal security checks.

## Estimate the first decision, not the whole program

For a small discovery and evaluation team with access to the environment and test tooling, I would reserve these illustrative person-day ranges:

| Work package | Person-days |
|---|---:|
| Process, security, compliance and workload discovery | 8–15 |
| Product fit, integration and licensing shortlist | 8–15 |
| Prototype two candidate routes and one representative workflow | 15–30 |
| Load model, migration sample, failure and security tests | 15–30 |
| ADR, cost assumptions and phased rollout proposal | 5–10 |
| Total evaluation effort | 51–100 |

This excludes procurement waiting, vendor infrastructure lead times, full migration, production rollout, training, legal assessment and ongoing support. It is not a delivery estimate for 65,000 users. Build a five-year TCO model covering license units, workflow/action entitlements, storage growth, HA/DR, search, integration, support, migration, upgrades and exit. Do not calculate elapsed delivery time by simply dividing person-days by team size.

If the company already has an approved ECM or Microsoft 365 and ordinary collaboration is the dominant need, I would investigate reuse first. If controlled records and SAP-centric business content dominate, I would compare established ECM products and native SAP integration. If an eligible regional on-premise solution is mandatory, change the shortlist accordingly. Custom development is the exception, not a default response to the large number.

## What I would take into the next design meeting

The first decision is not the vendor. It is whether the requirement is collaboration, records management, process automation, SAP attachments or a combination. The next step is a common workload model and measurable acceptance criteria. Only then can we compare platforms with evidence.

Reusable patterns: [standard-first fit](/labs/solution-architecture-bytes/patterns/#p01), [side-by-side application](/labs/solution-architecture-bytes/patterns/#p04), [bounded workers](/labs/solution-architecture-bytes/patterns/#p08), [API facade](/labs/solution-architecture-bytes/patterns/#p10), [human approval](/labs/solution-architecture-bytes/patterns/#p13), [reconciliation](/labs/solution-architecture-bytes/patterns/#p17), [identity and business authorization](/labs/solution-architecture-bytes/patterns/#p18).

The transferable skill is capacity-aware platform selection: translate a large user count into a testable demand profile, eliminate unsuitable products, and defend a recommendation without pretending that a vendor limit is a measured capacity result.

## References

Primary product documentation and vendor announcements consulted on 11 December 2026. Vendor claims and illustrative calculations are not independent performance tests.

- [Microsoft: SharePoint Online service limits](https://learn.microsoft.com/en-us/office365/servicedescriptions/sharepoint-online-service-description/sharepoint-online-limits)
- [Microsoft: avoiding SharePoint throttling](https://learn.microsoft.com/en-us/sharepoint/dev/general-development/how-to-avoid-getting-throttled-or-blocked-in-sharepoint-online)
- [Microsoft: Power Platform requests and allocations](https://learn.microsoft.com/en-us/power-platform/admin/api-request-limits-allocations)
- [Directum: 2023 load-test announcement (Russian)](https://www.directum.ru/blog-post/v_directum_rx_mogut_odnovremenno_rabotat_50_tys_polzovatelejj)
- [Directum RX technical requirements (Russian)](https://www.directum.ru/products/directum/technical_requirements)
- [OpenText Content Management and API documentation](https://developer.opentext.com/ce/products/content-management)
- [IBM enterprise content management](https://www.ibm.com/solutions/enterprise-content-management)
- [Hyland Alfresco high-throughput clustering, 26.1](https://docs.hyland.com/r/Alfresco/Alfresco-Content-Services/26.1/Alfresco-Content-Services/Administer/High-availability-features/Clustering/Recommendations-for-split-architecture/Scenario-Clustering-for-high-throughput?contentId=wAMI6GmBQGdjWCsz6v5UxQ)
- [Camunda 8: workload-specific benchmarks](https://docs.camunda.io/docs/components/best-practices/architecture/sizing-benchmarks/)
- [SAP Document Management service overview](https://help.sap.com/docs/document-management-service/sap-document-management-service/connecting-your-own-repository-to-document-management-service-integration-option?locale=en-US)
- [SAP S/4HANA: external content repositories](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/4c3d1c6b3d744f84aab4c273f979f430/f0c8ccb85a2f4af98abb36ffa0458a24.html)
- [SAP S/4HANA Cloud Public Edition: attachment storage](https://help.sap.com/docs/SAP_S4HANA_CLOUD/a630d57fc5004c6383e7a81efee7a8bb/9f2f1c9e067645418a20375211e1ea04.html)

[Back to Solution Architecture Bytes](/labs/solution-architecture-bytes/) · [Explore the task catalog](/labs/solution-architecture-bytes/tasks/)

{% include solution-case-record.html %}
