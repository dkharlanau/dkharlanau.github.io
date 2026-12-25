---
layout: default
title: "Document management for 65,000 users: architecture and sizing"
description: "Compare ECM and workflow platforms for 65,000 users, estimate concurrent load and storage, and design secure integration with SAP S/4HANA."
permalink: /labs/solution-architecture-bytes/enterprise-document-management/
author: "Dzmitryi Kharlanau"
content_model: architecture
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_modified_at: 2026-12-25
last_reviewed: 2026-12-11
review_method: "Agent review of vendor documentation, arithmetic and design trade-offs; original discussion supplied as a screenshot, not independently verified; no production benchmark claimed."
search_intent: "Enterprise document management system for 65000 users architecture sizing SAP ECM vendor selection"
career_impact: mapped
career_skills: [lead-decision, integration-development, delivery-testing]
tags: [enterprise-architecture, document-management, ecm, capacity-planning, sap-s4hana, workflow]
hide_global_cta: true
structured_data:
  type: TechArticle
# ai-discovery-managed:start
primary_topic: "sap-s4hana"
ai_sidecar: "/ai/pages/labs--solution-architecture-bytes--enterprise-document-management.json"
semantic_links:
  - type: "parent_context"
    title: "SAP and AI learning labs"
    url: "/labs/"
  - type: "same_domain"
    title: "Business Request Radar — enterprise architecture problems and options"
    url: "/labs/solution-architecture-bytes/business-requests/"
  - type: "same_domain"
    title: "From a goods movement to an FI posting"
    url: "/labs/enterprise-context/finance-logistics/"
  - type: "same_domain"
    title: "SAP logistics capabilities across the supply chain"
    url: "/labs/enterprise-context/logistics-capabilities/"
  - type: "same_domain"
    title: "Batch master data in SAP S/4HANA"
    url: "/labs/enterprise-context/master-data/batch-master/"
  - type: "same_domain"
    title: "SAP Equipment and Serial Numbers: When Is Equipment Required?"
    url: "/labs/enterprise-context/master-data/equipment/"
# ai-discovery-managed:end
---
# Document management for 65,000 users: architecture and sizing
{: #can-a-document-management-system-support-65000-users}

**Size a document management system around the work it must complete, not the number of people who have an account.** A platform can support a very large directory of users and still fail when a department submits important documents near a deadline. The architecture needs to preserve the meaning of a successful submission under that pressure.

Imagine a company with sixty-five thousand employees. It wants one place to manage documents, including supplier agreements, policies and internal approval forms. A project manager asks for a platform that can support all sixty-five thousand users. That sounds like a clear requirement, but I would not start buying servers or comparing vendor performance numbers yet. I would ask the business to explain what people need to do, and when they need to do it.

There is a useful original study behind this example. The user count came from a professional discussion available as a screenshot, and we do not have verified details of that company's actual activity. So let's use the number to explore a design. Everything we calculate here is a planned scenario, not a measured result for a deployed document management product.

## What does a document management system do?

At the simplest level, we need to save a file and find it again. There is a repository for the file itself, such as a PDF, and a database for information about it. We call that information metadata. It includes the document identifier, its name, the current version, perhaps the supplier or project number, and the relevant access rules.

But consider a contract. One employee prepares a draft, another reviews it, and a third signs an authorized version. A year later an auditor asks what was agreed. It is not enough to retrieve a file with a similar name. We need the exact approved version, information about its lifecycle, evidence of who approved it, and applicable retention rules. That means we may need enterprise content management, or ECM, in addition to ordinary collaboration.

The workflow engine has another responsibility. It coordinates the actual business process: assign a review task, wait for the result, respond to a rejection, and indicate that a version has been approved. An ECM repository can often provide workflow capabilities, but these concepts are still different. A file in a repository is not automatically a completed workflow, and a completed workflow does not automatically prove a corresponding transaction was executed in an ERP system.

There are different ways to acquire these capabilities. A company already using Microsoft 365 may need document libraries, collaboration and ordinary approval processes. Another might need deeply governed records linked to SAP business objects or complex retention requirements. A third might have a strict hosting requirement. I would first establish which of the capabilities are mandatory, and which can already be provided by the existing landscape. Each missing capability means integration work, support responsibility and potentially a different cost structure.

## Turn the number of employees into a demand profile

Let's take ten percent of the sixty-five thousand named users. We have six thousand five hundred active users in this example. Active means people actually performing operations, not simply people who have an open browser session. Assume each performs two business operations per minute. A business operation could be opening a record, uploading a file or submitting a review.

Six thousand five hundred multiplied by two gives thirteen thousand operations per minute. Divide by sixty and we get roughly two hundred and seventeen operations per second. Now imagine that each operation requires four application or backend calls on average. That gives about eight hundred and sixty-seven calls per second.

Where did four come from? It is a placeholder for our first calculation. To replace it, I would take a sample of real transaction traces from the candidate application and count the work performed at each boundary. Opening a document might involve an authorization check, a metadata read and a request to retrieve the content. Loading a page with many document previews may require much more work. One business operation and one technical request are not necessarily the same thing.

We also need to distinguish between the operations themselves. A search for a word in many millions of indexed documents has a different cost from retrieving a known document identifier. A download of a fifty-megabyte design file consumes much more bandwidth than a metadata response. A new document may need to be scanned for malware, converted for preview, indexed for search, and possibly processed with optical character recognition, or OCR. OCR extracts text from an image so that other software can search or interpret it. It can require considerable CPU time and create additional files.

If our normal load includes a hundred small documents each second, all averaging two megabytes, that is two hundred megabytes of original content per second at the upload boundary. But if five of those documents are much larger than the rest, the data transfer could be very different. I would measure the file-size distribution, not just the average. Separate the quantities that constrain the network, the database, the repository and the processing workers. More servers at the web layer will not help much if the content store cannot accept the data.

## Design the deadline before you design the queue

Imagine that six thousand five hundred employees have a deadline at nine in the morning. They each submit one document during the final twenty seconds. On average we now have three hundred and twenty-five submissions per second. Assume the downstream archive can complete two hundred per second.

At the end of the twenty seconds, it will have completed four thousand documents if it was continuously processing at that rate from an empty queue. The remaining two thousand five hundred documents need another twelve and a half seconds with no further arrivals. These calculations assume a uniform arrival rate and constant processing capacity. They do not measure an actual platform.

The question is whether the company considers those remaining documents late. There are two quite different answers.

One process may require the employee to hand over a document before nine. The platform can receive the file durably, record its identity and time, and create a receipt. A separate worker can finish the archive later. If the process owner explicitly accepts the receipt as the deadline milestone, a queue can absorb a temporary burst without forcing every downstream operation to finish immediately.

Another process may require the controlled record to exist in its final archive before nine. A receipt from the upload service would not meet that requirement. A queue cannot make a completion deadline disappear. We may need more downstream capacity, different submission windows, or a change to the way the business schedules its work.

I would ask the process owner to define the difference between received, accepted for processing, archived and rejected. A user may see a confirmation message that looks final but actually means only that the application put a request into memory. If a server restarts before storing it durably, the document may be lost even though a receipt was shown. We should only make a claim that we can support from the state that actually exists.

A queue can be implemented using a supported messaging service and a set of bounded workers. A worker retrieves a task, performs the appropriate document operation and records its result. Bounded means that the number of simultaneous operations or the amount of pending work is limited deliberately. We want to protect downstream services, not allow all incoming requests to create unbounded work.

If the arrival rate remains higher than the processing rate, the backlog grows. It will not be solved by retrying more aggressively. We need a clear admission policy: perhaps slow down new uploads, limit the amount of unprocessed content, schedule the work differently or increase the capacity of the bottleneck. When an item cannot be accepted, the application should tell the person what happened. A false confirmation is more damaging than a visible request to retry.

## Think about storage as a lifecycle

A simple storage calculation starts with the amount of new content. Assume twenty thousand new documents per workday, two decimal megabytes each, and two hundred and fifty workdays a year. We create forty gigabytes each workday, ten terabytes per year, and fifty terabytes over five years. If additional document versions add fifty percent to the original content, our illustration reaches seventy-five terabytes before other storage requirements.

This still doesn't tell us what storage capacity to purchase. The company might need to migrate many existing documents before the first new submission. It might keep high-resolution scanned originals as well as searchable text, thumbnails and preview versions. A separate search index needs space. Replication and backup need their own estimates, and retention exceptions can keep data from being deleted when the usual period ends.

Imagine the same supplier contract is updated five times. In a collaboration library, users might expect the previous versions to remain available. In a records system, an approved version could have a different retention rule from working drafts. If we simply delete older files when storage becomes expensive, we may destroy the evidence that the process was designed to preserve. The business owner has to define what must be retained, what can be deleted and what must remain under a legal hold or another authorized retention exception. Product and hosting eligibility also need to be checked under the actual regulatory and procurement requirements.

I would model storage by document class and over time. Estimate the initial migration, daily growth, versions, additional files and the retention schedule. Then test representative files through the complete lifecycle. It is better to have a conservative, explained estimate with explicit assumptions than to cite a vendor's maximum library size as though it were a capacity forecast for our company.

## Integrate by business responsibility

Let's imagine a procurement specialist opens a purchase order in SAP and wants to see its signed agreement. The purchase order belongs to the ERP system. The approved document version may belong to a central content repository. A workflow might have established that the procurement review was completed. Those systems need a reliable relationship between the business object and the relevant document version.

I would avoid copying the entire file into every application as the default pattern. A supported attachment service can associate the ERP business object with a document reference while the content is stored in a designated repository. SAP describes repository options for the Attachment Service, including Content Management Interoperability Services, or CMIS, in supported configurations. CMIS is a standard interface for interacting with content repositories. On-premise scenarios can have other options, including ArchiveLink. The exact business-object support and integration path depend on the edition and release.

When we integrate a workflow with the ERP system, an approved supplier agreement and an updated purchase order are separate facts. If a request to change the order times out, the remote system may have processed it already. We need a business reference and a way to reconcile the outcome before repeating the action. The same principle applies to document uploads: if the first receipt was lost, a retry should not create an uncontrolled second version of a signed document. Use a supported idempotency or reconciliation contract that distinguishes the same submission from an intentional new version.

The document relationship should also survive restoration from backup. Restoring a million binary files is not a successful recovery if their versions, access information or business-object relationships cannot be restored. I would include a small migration and recovery test in the evaluation, rather than wait until after the contract has been signed.

## Security changes the amount of work

Document access is a very important part of capacity planning. A search service may know where every document is located, but it must not reveal a restricted document title, preview, extracted text or search result to somebody who cannot access the document. An AI assistant built over those documents has the same requirement. It cannot use a document just because the indexing service had permission to read it.

If a user transfers from procurement to another department, access to certain documents may need to be removed. When we test the system, we should change that user's access and verify the effects across search, cached content, preview and direct download. A system with simple group-based access may have a different workload from a system where every contract has its own unique permissions. Microsoft publishes SharePoint service boundaries for permission scopes, but those boundaries do not provide a prediction of latency with our particular mixture of search, uploads and permission checks.

We also need to consider throttling. A cloud service may temporarily reject a client request when it exceeds permitted usage. Microsoft documents HTTP responses that tell clients to wait before trying again. A well-designed integration honors that instruction, limits concurrent calls, and reconciles uncertain writes. We cannot assume that doubling the number of parallel requests will double the useful throughput of a managed service.

## How would I select a platform?

I would take two or three eligible candidates and give each the same small set of business workflows and the same demand assumptions. Start with normal activity, then test a deadline burst, a large document mix, search during indexing, and access revocation. Measure not only how quickly a user gets a response, but also whether their document was durably received and archived in time. Report how long the oldest accepted work is waiting and how much unprocessed data remains. Use appropriate load testing tools in authorized environments and agree provider-specific restrictions before testing a managed platform.

A queue table calculated in Python is useful for discussing the business deadline and testing the logic of a capacity estimate, but it doesn't establish the speed of SharePoint, OpenText, SAP or any other product. A workload-specific test needs the actual chosen configuration and legitimate access. An AI tool might help generate varied test documents or summarize non-sensitive test results, but the evidence for a purchase decision must come from checked workload and recovery observations rather than generated performance claims.

My memory cue is people, work, evidence. The number of people tells us about the potential audience. The work tells us where the system may become overloaded. The evidence tells us whether the business outcome was actually achieved. That is how I would make a defensible platform recommendation, rather than start with a vendor's maximum user count and hope that it covers our process.

## After listening: document management architecture and sizing reference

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

## What happens at 08:59?

I would ask the business to put one deadline on the load test. Suppose the same 6,500 active users each submit one document in the final 20 seconds. That is 325 submissions per second on average during the burst. At four calls per submission it is 1,300 calls per second, even before retries.

Now give the downstream archive capacity for 200 submissions per second. Starting empty and processing at that rate throughout a uniform burst, it has 2,500 left at the deadline. It needs another 12.5 seconds to drain with no new arrivals. Ask Legal whether a durable receipt before 09:00 counts or whether the final archived record must exist. I would settle that wording before buying capacity.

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

## Size the evaluation
{: #estimate-the-first-decision-not-the-whole-program}

I would call the evaluation **L** on the [pilot scale](/labs/solution-architecture-bytes/solution-navigator/#estimate-method). It needs two candidate routes, one representative SAP workflow and the same permission, load and recovery tests for both. I would include a migration sample so the shortlist reflects what happens to old versions.

Switching all departments with a coordinated fallback would move the project to **XL**. For that decision, compare five-year costs for licensing, storage growth, recovery, search, integration, support, upgrades and exit. Keep the production rollout outside the evaluation.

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

## Practice: test a deadline and bounded acceptance

Use Python 3.10 or later, no packages. Save the example as `burst.py` and run `python3 burst.py`. The model receives 325 submissions at the start of each of 20 one-second intervals and completes up to 200 at the end of each interval. It tracks received and archived records independently, limits pending documents by both count and decimal megabytes, and allows only an exact retry to reuse a prior receipt. Each submission's content identifier stands for already checked content identity; no actual files, hashes, durable commits, workers or network operations are executed. The `durable` flag represents a prepared observation of a successful durable acceptance, not an implementation of durability.

~~~python
from collections import deque
from dataclasses import dataclass, replace
from fractions import Fraction

@dataclass(frozen=True)
class Submission:
    key: str
    version: int
    digest: str
    size_mb: int

class QueueModel:
    """A discrete accounting model, not a durable repository or load test."""
    def __init__(self, pending_mb_limit, pending_count_limit):
        self.mb_limit = pending_mb_limit
        self.count_limit = pending_count_limit
        self.pending = deque()
        self.pending_mb = 0
        self.receipts = {}  # key -> (immutable submission, accepted tick)
        self.archived = {}  # key -> completed tick

    def submit(self, item, tick, *, durable):
        if item.key in self.receipts:
            saved, _ = self.receipts[item.key]
            return "same receipt" if saved == item else "conflict"
        if item.size_mb <= 0:
            return "invalid"
        if (self.pending_mb + item.size_mb > self.mb_limit
                or len(self.pending) >= self.count_limit):
            return "backpressure"
        if not durable:
            return "not accepted"
        # In a real system the content, receipt and durable scheduling intent
        # need a recoverable relationship. Here this is an input assumption.
        self.receipts[item.key] = (item, tick)
        self.pending.append(item)
        self.pending_mb += item.size_mb
        return "received"

    def work(self, tick, capacity):
        for _ in range(min(capacity,len(self.pending))):
            item = self.pending.popleft()
            self.pending_mb -= item.size_mb
            self.archived[item.key] = tick

    def before_deadline(self, deadline, milestone):
        if milestone == "receipt":
            return {k for k,(_,tick) in self.receipts.items() if tick <= deadline}
        if milestone == "archive":
            return {k for k,tick in self.archived.items() if tick <= deadline}
        raise ValueError("unknown milestone")

def simulate(rate=325, capacity=200, seconds=20, mb_limit=6000,
             count_limit=3000, size=2):
    q = QueueModel(mb_limit,count_limit)
    rejected = []
    for second in range(1,seconds+1):
        for i in range(rate):
            key=f"{second}-{i}"
            item=Submission(key,1,f"content-{key}",size)
            if q.submit(item,second,durable=True) != "received":
                rejected.append(key)
        q.work(second,capacity)
    return q,rejected

checks=0
def check(actual,expected):
    global checks
    assert actual == expected, (actual,expected)
    checks += 1

def verify():
    q,rejected=simulate()
    check(Fraction(6500*2,60), Fraction(650,3))
    check(Fraction(6500*2*4,60), Fraction(2600,3))
    check(20_000*2*250*5, 50_000_000) # decimal MB
    check(50_000_000*Fraction(3,2),75_000_000)
    check(len(q.receipts),6500)
    check(len(q.archived),4000)
    check(len(q.pending),2500)
    check(q.pending_mb,5000)
    check(rejected,[])
    check(len(q.before_deadline(20,"receipt")),6500)
    check(len(q.before_deadline(20,"archive")),4000)
    check(Fraction(2500,200),Fraction(25,2))
    for tick in range(21,33):
        q.work(tick,200)
    check(len(q.pending),100)
    q.work(33,200)
    check(len(q.pending),0)
    check(q.pending_mb,0)
    check(len(q.archived),6500)
    check(len(q.before_deadline(20,"archive")),4000)
    check(len(q.before_deadline(33,"archive")),6500)
    check(set(q.archived),set(q.receipts))
    q2,rejected2=simulate(mb_limit=500,count_limit=3000)
    check(bool(rejected2),True)
    check(len(q2.receipts)+len(rejected2),6500)
    check(set(q2.receipts).intersection(rejected2),set())
    check(len(q2.archived)+len(q2.pending),len(q2.receipts))
    q3,rejected3=simulate(mb_limit=6000,count_limit=250)
    check(bool(rejected3),True)
    check(len(q3.receipts)+len(rejected3),6500)
    q4=QueueModel(4,10)
    a=Submission("A",1,"hash-A",3)
    b=Submission("B",1,"hash-B",2)
    check(q4.submit(a,1,durable=False),"not accepted")
    check(q4.receipts,{})
    check(q4.submit(a,1,durable=True),"received")
    check(q4.submit(a,2,durable=True),"same receipt")
    check(q4.receipts["A"][1],1)
    check(q4.submit(replace(a,digest="different"),2,durable=True),"conflict")
    check(q4.submit(replace(a,version=2),2,durable=True),"conflict")
    check(q4.submit(b,2,durable=True),"backpressure")
    check("B" in q4.receipts,False)
    q4.work(2,1)
    check(q4.submit(b,3,durable=True),"received")
    check(q4.before_deadline(2,"receipt"),{"A"})
    check(q4.before_deadline(3,"archive"),{"A"})
    q4.work(4,1)
    check(q4.before_deadline(4,"archive"),{"A","B"})
    check(q4.submit(a,5,durable=True),"same receipt")
    check(len(q4.pending),0)
    check(q4.archived["A"],2)
    check(q4.submit(Submission("C",1,"hash-C",0),5,durable=True),"invalid")
    print(f"{checks} checks passed")

if __name__ == "__main__":
    verify()
~~~

Expected: `42 checks passed`. By the deadline, 6,500 documents are durably received in the illustrative model, but only 4,000 archived; 2,500 remain (5,000 MB). With no new arrivals, the continuous drain estimate is 12.5 seconds; the discrete model finishes in the thirteenth interval. A smaller byte or count capacity rejects some admissions rather than issuing a receipt for work it cannot accept. A lost response and identical retry reuse the original receipt; changed content or version under the same submission key conflicts. The offline checks reject nine deliberately incorrect variants, including conflating receipt and archive, ignoring either queue limit, or accepting before durable intake.

This is arithmetic and a sequential in-memory admission model. It does not measure a platform, simulate actual data transfers, provide atomic persistence, enforce access or retention, or implement crash recovery. A real repository and worker queue must coordinate durable content, receipt, and scheduling intent; test interruption, retries, capacity constraints, security and the agreed business milestone in an approved environment. Add background processing, actual file-size distribution, observed API fan-out, outages, continuing arrivals and storage overhead in the workload-specific test. Do not use these rates or storage assumptions as a provider capacity guarantee.

**Additional reading.** See [Microsoft's permission-scope guidance](https://learn.microsoft.com/sharepoint/manage-permission-scope), [SharePoint throttling and retry guidance](https://learn.microsoft.com/en-us/sharepoint/dev/general-development/how-to-avoid-getting-throttled-or-blocked-in-sharepoint-online), and [SAP's Public Edition third-party repository integration](https://help.sap.com/docs/SAP_S4HANA_CLOUD/a630d57fc5004c6383e7a81efee7a8bb/fe051b8031274f919dae94150971c621.html). These define platform features and constraints, not measured capacity for this case.

## Update log

- 25 December 2026: expanded the spoken explanation of document lifecycle, named users versus activity, throughput and storage, deadline semantics, bounded acceptance, repository integration and security. Added a local 42-check model with nine rejected faulty variants and checked primary product guidance. Original architecture, study assumptions and technical references preserved; no platform benchmark, live API, storage or failover test.
