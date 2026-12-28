---
layout: solution-study
breadcrumb_label: Subscription access after cancellation
study_sections:
- id: problem
  label: Access policy
- id: architecture
  label: Systems and ownership
- id: walkthrough
  label: Replay W7
  exercise: true
- id: pilot-test
  label: Handle uncertainty
- id: study-title
  label: Practice questions
title: Subscription access with Stripe Entitlements and AWS Lambda
description: Design a subscription access service that handles late Stripe events, duplicate deliveries and
  partial failures without reopening a cancelled feature.
permalink: /labs/solution-architecture-bytes/subscription-access/
author: Dzmitryi Kharlanau
content_model: architecture
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_modified_at: '2026-12-27'
last_reviewed: '2026-12-16'
review_method: Agent review of public sources and the proposed design. The scenario and pilot size are illustrative.
  No implementation or measured result is claimed.
search_intent: Subscription access with Stripe Entitlements and AWS Lambda architecture, alternatives, failure
  tests and pilot size
career_impact: mapped
career_skills:
- integration-recovery
- integration-observability
tags:
- enterprise-architecture
- solution-design
- distributed-systems
- event-driven
hide_global_cta: true
structured_data:
  type: TechArticle
market_signal:
  date: '2024-04-24'
  organisation: Stripe
  kind: Product announcement
  finding: Stripe introduced an Entitlements API to associate product features with billing plans.
  question: How would a software vendor reconcile its own access records when notifications arrive out of
    sequence?
source_links:
- title: Stripe Sessions · Feature entitlements
  url: https://stripe.com/blog/biggest-updates-sessions-2024
- title: Stripe · Webhook delivery
  url: https://docs.stripe.com/webhooks
- title: Stripe · Active entitlements
  url: https://docs.stripe.com/billing/entitlements
- title: AWS · Lambda with Amazon SQS
  url: https://docs.aws.amazon.com/lambda/latest/dg/with-sqs.html
- title: AWS · Amazon S3 presigned URLs
  url: https://docs.aws.amazon.com/AmazonS3/latest/userguide/using-presigned-url.html
- title: OWASP · Authorization Cheat Sheet
  url: https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html
related:
- /labs/solution-architecture-bytes/catalogue-stream/
- /labs/solution-architecture-bytes/trip-recovery/
# ai-discovery-managed:start
primary_topic: "solution-architecture"
ai_sidecar: "/ai/pages/labs--solution-architecture-bytes--subscription-access.json"
semantic_links:
  - type: "parent_context"
    title: "Solution Architecture Bytes — enterprise solution studies"
    url: "/labs/solution-architecture-bytes/"
  - type: "related_topic"
    title: "Keeping marketplace search current with Kafka and OpenSearch"
    url: "/labs/solution-architecture-bytes/catalogue-stream/"
  - type: "related_topic"
    title: "Rebooking a disrupted trip with Temporal and Python"
    url: "/labs/solution-architecture-bytes/trip-recovery/"
# ai-discovery-managed:end
---
# Subscription access with Stripe Entitlements and AWS Lambda

{% include labs/solution-byline.html %}

A billing event should request a fresh entitlement decision, not directly grant permission to an application user. Subscription management and authorization are related responsibilities, but combining them into a single flag creates a subtle risk whenever events are delayed or arrive more than once.
{: .journal-lead}

Consider a software product with a paid export feature. A customer belongs to workspace W7 and has an active export entitlement. At ten minutes past ten, a support engineer notices that a user can still export a report even though the entitlement has ended. The integration logs contain two successfully delivered billing notifications. One says the feature ended, the other refers to an earlier renewal. The renewal notification arrived later.

It would be tempting to issue another update that switches the export button off. That might correct the symptom, but it does not solve the architecture problem. The application cannot treat the latest received billing notification as if it were the current subscription state. And even an active subscription does not mean that every member of a workspace is allowed to export its data.

[Stripe's Entitlements announcement]({{ page.source_links[0].url }}) describes a way to associate product features with purchased plans. The product's own application still has to decide how those features relate to its workspaces and users. Our case is intentionally small: one billing customer maps to one workspace, and the application protects one export capability. We can investigate what changes as the model becomes more complicated, without confusing enterprise access management with the billing integration.

## Give the billing event a smaller job
{: #problem}

Start with the question that the export endpoint must answer. Is the person authenticated? Are they still a member of the requested workspace? Does their role permit export? And is the workspace currently entitled to use the paid feature? These are separate conditions. A customer can pay for an export feature while a particular guest user has no right to access the workspace's documents.

Billing owns the paid feature assignment. The application owns workspace membership, roles and the object that is being exported. The protected API has to combine those responsibilities at the point where the action is requested. A front-end button can accurately display the last known available features, but hiding or showing a button is not an authorization mechanism.

There is another important distinction between an event and a state. [Stripe's webhook guide]({{ page.source_links[1].url }}) explains that notifications can be delivered more than once and not necessarily in their original order. An event ID can identify a repeated delivery, but two different events can refer to different observations of the same customer. Timestamps are useful for audit purposes and do not provide a reliable ordering mechanism for all provider events. In particular, they may have the same timestamp.

I would use a notification that concerns subscription features as a signal that our local understanding might be stale. We do not need to translate every event type into an irreversible change of access. Fetch the current active entitlement assignment for the relevant billing customer and reconcile that complete assignment with the application. If the cost or latency of retrieving state is high, coalesce repeated refresh requests in a controlled way, but make sure a newer outstanding request cannot disappear when an older job finishes.

## Where would I store the answer?
{: #architecture}

There are four responsibilities in the proposed design. First is a webhook receiver, which accepts authenticated notifications from the billing provider. Second is a durable work queue for processing refresh requests. Third is a reconciliation worker, responsible for obtaining the billing assignment and updating the local entitlement record. Fourth is a protected application endpoint that checks feature eligibility alongside its own access rules.

The receiver verifies the signature on the original request body using the provider's supported library and the correct endpoint secret. A JSON object that claims to be from Stripe is not proof of its origin. The receiver must also use the correct provider account and test or production context when resolving the event. It should not accept a customer identity from an untrusted browser request as a reason to change a workspace's subscription record.

{% include labs/solution-architecture.html %}

Once the receiver has established that a notification is genuine and belongs to the intended integration, record its stable event identity and arrange durable processing before acknowledging it successfully. If it acknowledges and then loses the only record of the pending refresh, we may never learn about the change. If event deduplication and queue publication occur in separate systems, use a recoverable inbox or another durable transition; do not mark the event as finished while the request can still be lost. The queue payload only needs the information required for reconciliation. Financial records and secret keys do not belong in routine application logs.

The reconciliation worker obtains the customer's [active entitlements]({{ page.source_links[2].url }}) using the billing provider's API. It validates the account-to-workspace mapping and reads the complete result, handling all relevant pages of the response. It then saves the normalized feature assignment, a local reconciliation revision and the time of the last successfully completed check. The local revision identifies a particular change to the application's stored observation; it is not the billing provider's business version.

[AWS Lambda with Amazon SQS]({{ page.source_links[3].url }}) is one possible implementation for such a worker. The queue can redeliver a record. A worker may process a batch and fail on one message. Verify that your configuration handles retries and, where used, partial batch failures correctly. Replaying a complete verified assignment is easier to reason about than toggling a Boolean each time an event arrives. The same operation can be run again without inverting a feature that was already turned off.

There is a race to consider. A worker reads an active assignment from the provider and then is suspended. Another worker reads a newer observation in which export is absent and commits it to the local database. The older worker wakes up and tries to store what it read earlier. If we do not protect that local write, we can reopen the feature.

I would use a conditional update against the local reconciliation revision, or serialize refreshes for the same workspace with a durable, correctly enforced ownership mechanism. In a conditional-update design, the older worker presents the revision it observed before reading the provider. If another refresh has updated that revision, the write fails. The worker must start again with a fresh provider lookup. This protects our local write from an already superseded local observation. It does not prove that the remote provider response is itself globally consistent or that pagination observed an atomic snapshot. Read the provider's contract and keep a freshness policy and periodic reconciliation. If strict immediate revocation is a requirement, an asynchronous cache alone is not a sufficient guarantee.

## Replay a renewal after the feature ends
{: #walkthrough}

Picture W7 just before the subscription feature expires. At ten o'clock the export feature is active, and the local entitlement revision is forty. An older worker reads that active list and stalls. At one minute past ten, a second worker obtains the current assignment, which no longer includes export. It records revision forty-one.

At four minutes past ten, the earlier renewal notification arrives or the stalled worker resumes. These are two different cases with the same underlying concern. The late notification should initiate a new lookup rather than reapply a historical grant. The stalled worker attempting to save its earlier result should fail its conditional write because the revision has changed. On recovery, it obtains the current assignment and records only a complete accepted observation.

<figure class="atlas-process-map" aria-labelledby="case-flow">
  <figcaption id="case-flow">The product has one protected export capability</figcaption>
  <ol class="atlas-process-map__steps">
    <li><strong>10:00</strong><span>Feature active</span><small>W7 holds revision 40. A worker reads the active feature list and stalls.</small></li>
    <li><strong>10:01</strong><span>Feature ends</span><small>A new worker sees no export entitlement and commits revision 41.</small></li>
    <li><strong>10:04</strong><span>Late write</span><small>The old worker tries to update revision 40. Its condition fails. A fresh read still excludes export.</small></li>
    <li><strong>Support</strong><span>Check the endpoint</span><small>An old browser tab attempts an export. The server rejects it and shows the last successful check.</small></li>
  </ol>
</figure>

{% include labs/solution-choice.html %}

The protected export endpoint reads the latest allowed feature state and verifies the user's current membership and permission to export that particular data. It does not trust the browser's button state or treat a valid authentication token as a current paid entitlement. If exports run asynchronously, define at what time authorization is required, including when a completed file can be downloaded. Check again at any business-defined sensitive boundary where access might have been revoked. Keep those rules explicit instead of assuming all long-running operations have the same policy.

## The export request is not a download permission

Follow the export feature beyond the button. At nine fifty-eight, a member of W7 requests a report containing several thousand records. The application checks the paid entitlement, the user's membership and the right to export those records. All three checks pass. It creates a job because preparing the file will take some time. At ten o'clock the workspace loses its export entitlement. At two minutes past ten the worker finishes and the browser receives a link to the file. Does the original successful decision still authorize that download?

The answer depends on a product decision that must come before implementation. A contract might allow work accepted during a paid period to be completed and collected after that period. Or it might require the recipient to remain entitled whenever they receive protected information. These are different policies. For our pilot, adopt the second rule: a paid export requires current entitlement, membership and access to the requested report when it starts and when its output is released. A customer who leaves the workspace cannot recover a file merely because it was requested earlier.

That gives us three distinct boundaries. The API accepts a request. A background worker takes that request and reads the information needed to build the report. Finally, the application makes the completed result available to a recipient. Permission to place a job on the queue is not permission for the worker to reveal data later. Each sensitive boundary has to make its own decision using current evidence appropriate to the agreed policy.

At the first boundary, the record should capture the identity of the requester, the workspace, the exact report and the job identifier. The application determines those values from authenticated and authorized context. The worker should receive a reference to that stored job, not an unrestricted storage path or a claim from the user's browser that access was granted. Give the worker the service permissions needed for its task, but do not mistake those permissions for the user's authority to receive the data.

The next boundary is where the worker begins sensitive reading. Suppose the user has lost membership while waiting in the queue. Even if the subscription remains active, the worker must not start that particular export under the policy we chose. Some products may choose a different point at which work becomes committed, especially for costly jobs. In that case, they must still distinguish the right to perform a job from the right to release its result. An interrupted or cancelled job needs a defined retention and cleanup procedure.

Once the file exists, keep it in private storage. Use a job record to associate the storage object with the requester, workspace and report. A request to download a different workspace's object must fail even if the person has paid for the same feature. We protect a particular resource, not a general category of authorized users. In this pilot, only the requester may retrieve the file. A shared export is a separate policy that would require its own authorization.

There is a practical choice between returning bytes through an authenticated application endpoint and issuing a temporary storage link. Amazon S3 supports [presigned URLs]({{ page.source_links[4].url }}). These are signed requests valid for a limited time, subject to the signing credentials and applicable policies. A recipient with the link can use it under those conditions. Removing the recipient's application membership does not by itself rewrite an already issued URL. A short lifetime reduces the exposure but does not give immediate revocation when the application's policy changes.

A download endpoint that checks current permissions before returning a private object is a reasonable first design for this requirement. This follows the [OWASP authorization guidance]({{ page.source_links[5].url }}) to verify access for each protected request. It can refuse a new retrieval after the application's authoritative membership or entitlement evidence changes. The trade-off is that the application must handle the download path and its capacity, including potentially large files. For a lower-risk product that explicitly accepts a limited remaining access window, issuing a narrowly scoped temporary URL only after authorization may be reasonable. The storage service and credential expiry can shorten the actual lifetime, and the link should not appear in general logs or messages to other people.

Do not overpromise either design. A check performed before an HTTP transfer does not take back bytes already delivered. Permission may also change during a long stream or between a policy check and the storage operation. If immediate interruption is required, specify where authorization must be enforced, how the service observes revocation and what can stop an in-flight stream. Neither a database flag nor a five-minute cache can establish that guarantee on its own. Decide the acceptable behavior before selecting the infrastructure.

For our pilot, compare two events. A member loses access before a queued job starts. Another member loses access after their file has been prepared but before a download request arrives. Record whether the job is held and whether the application denies the retrieval. Also test an ordinary still-eligible member who requests their own report. That avoids approving a design that appears secure simply because nobody can use it.

The way I remember the distinction is that acceptance, execution and release are three different decisions. A queue stores intent, not a permanent grant. A completed file is a private resource, not a permission. Keeping those two facts separate allows the application to handle delayed work without carrying the customer's old access decision into the present.


<figure>
  <img src="/assets/img/learning/architecture-bytes/export-boundaries.svg" width="760" height="372" loading="lazy" decoding="async" alt="Three independent checks at request admission, worker start and release of the private output. A protected endpoint checks every retrieval request; a signed storage link has a separate lifetime.">
  <figcaption>Three decision boundaries for the chosen export policy. A completed job does not establish the right to download.</figcaption>
</figure>

## When “empty” is a dangerous answer
{: #pilot-test}

An empty successful entitlement assignment is different from an incomplete response. Suppose the API returns the first page, the worker knows another page is available, and the next request times out. Do not replace the existing entitlement assignment with the partial list. Preserve the last completed observation and record that the refresh was incomplete. In the authorization layer, apply the agreed freshness rule.

This is a product and security choice. For this pilot, assume the product owner accepts a five-minute maximum age for a completed local observation when granting a paid export, subject also to current membership checks. After that age, the feature waits for a successful refresh rather than granting access from potentially stale information. That reduces the exposure to stale access, but it may inconvenience an entitled paying user during a provider outage. High-risk capabilities may require a stricter check; less sensitive document viewing may have a different policy. Decide those requirements before choosing a cache duration.

Test an older notification arriving after cancellation, duplicate delivery, a concurrent refresh, an interrupted paginated read and a user who loses workspace membership while the paid entitlement remains active. Finally, withhold a notification entirely. A scheduled reconciliation against current provider state gives us a way to detect such missed changes, rather than relying on a queue that never received the event.

Measure incorrect grants, incorrectly denied eligible requests, age of the last complete observation and time to recover from a failed refresh. Agree acceptable limits and a rollback or hold decision before extending the pilot to more features. Do not claim immediate revocation from a system that explicitly tolerates a cache window.

My three-part model for this architecture is purchase, permission and freshness. Billing tells us which feature the workspace has purchased. The application tells us who may exercise it. Freshness tells us whether our observation is reliable enough for this particular action. Conflating those three turns normal integration delays into access-control defects.

**After listening: Separate a grant from authorization.** Compare a complete active entitlement list, a partial list following a failed second page and a revoked member with a still-active paid feature. Then replay a worker's old observation after the local revision has changed. The twelve prepared checks covered incomplete results, stale writes, freshness and membership; no Stripe, Lambda, authentication service or concurrent database boundary was tested.

### Predict the result at three protected boundaries

Save the program as `export_access.py` and run `python3 export_access.py`. The facts supplied to the exercise are assumed to come from trusted authentication, membership, resource and billing sources. All time values are prepared seconds on one elapsed-time reference; the five-minute maximum age is the existing illustrative cache rule. A job marked ready means its file has been generated and retained privately, not that the user has permission to retrieve it. The program returns a decision only, with no data retrieval, queue, storage request or actual authorization enforcement.

Predict the result before running the checks. Will a queued job start when its requester loses membership? Will a finished report be released when its entitlement ends, or when a valid member supplies another workspace's file reference? Which condition makes the result hold rather than deny? At an age of precisely five minutes, this illustrative policy permits a complete active assignment to be considered; one second later the observation is stale.

~~~python
"""Prepared authorization decisions for a private asynchronous export.
No actual authentication, storage, queue, Stripe call, URL or concurrent transfer.
"""
from dataclasses import dataclass, replace

MAX_AGE_SECONDS = 300  # the article's illustrative entitlement cache policy
REQUIRED_STATUS = {"REQUEST": "new", "START": "queued", "RELEASE": "ready"}


@dataclass(frozen=True)
class Job:
    id: str
    requester: str
    workspace: str
    report: str
    status: str


@dataclass(frozen=True)
class Evidence:
    # Prepared facts from trusted application and billing sources for this boundary.
    subject: str
    workspace: str
    report: str
    authenticated: bool
    member: bool
    may_export: bool
    may_read_report: bool
    complete_assignment: bool
    export_active: bool | None
    checked_at: int | None


@dataclass(frozen=True)
class Output:
    # Trusted server-owned record, not values parsed from a download URL.
    job_id: str
    workspace: str
    report: str
    private: bool
    finalized: bool


def decide(stage, job, facts, now, output=None):
    """Return an illustrative decision only; execution/enforcement is separate."""
    if stage not in REQUIRED_STATUS or job.status != REQUIRED_STATUS[stage]:
        return "DENY"
    if (facts.subject != job.requester or facts.workspace != job.workspace
            or facts.report != job.report):
        return "DENY"
    if not all(x is True for x in (facts.authenticated, facts.member,
                                   facts.may_export, facts.may_read_report)):
        return "DENY"
    if stage == "RELEASE":
        if (output is None or output.job_id != job.id
                or output.workspace != job.workspace or output.report != job.report
                or output.private is not True or output.finalized is not True):
            return "DENY"
    if (facts.complete_assignment is not True
            or type(facts.checked_at) is not int or type(now) is not int
            or not 0 <= now - facts.checked_at <= MAX_AGE_SECONDS):
        return "HOLD"
    if facts.export_active is False:
        return "DENY"
    if facts.export_active is not True:
        return "HOLD"
    return "ALLOW"


if __name__ == "__main__":
    job = Job("J7", "u7", "W7", "report-1", "new")
    facts = Evidence("u7", "W7", "report-1", True, True, True, True,
                     True, True, 100)
    queued = replace(job, status="queued")
    ready = replace(job, status="ready")
    output = Output("J7", "W7", "report-1", True, True)
    assert decide("REQUEST", job, facts, 120) == "ALLOW"
    assert decide("START", queued, facts, 140) == "ALLOW"
    assert decide("RELEASE", ready, facts, 160, output) == "ALLOW"
    assert decide("START", queued, replace(facts, member=False), 140) == "DENY"
    assert decide("START", queued, replace(facts, export_active=False), 140) == "DENY"
    assert decide("RELEASE", ready, replace(facts, member=False), 160, output) == "DENY"
    assert decide("RELEASE", ready, replace(facts, export_active=False), 160, output) == "DENY"
    assert decide("RELEASE", ready, replace(facts, may_export=False), 160, output) == "DENY"
    assert decide("RELEASE", ready, replace(facts, may_read_report=False), 160, output) == "DENY"
    assert decide("RELEASE", ready, replace(facts, authenticated=False), 160, output) == "DENY"
    assert decide("RELEASE", ready, replace(facts, subject="other"), 160, output) == "DENY"
    assert decide("RELEASE", ready, replace(facts, workspace="W8"), 160, output) == "DENY"
    assert decide("RELEASE", ready, replace(facts, report="report-2"), 160, output) == "DENY"
    assert decide("RELEASE", ready, facts, 160, None) == "DENY"
    assert decide("RELEASE", ready, facts, 160, replace(output, job_id="J8")) == "DENY"
    assert decide("RELEASE", ready, facts, 160, replace(output, workspace="W8")) == "DENY"
    assert decide("RELEASE", ready, facts, 160, replace(output, report="report-2")) == "DENY"
    assert decide("RELEASE", ready, facts, 160, replace(output, private=False)) == "DENY"
    assert decide("RELEASE", ready, facts, 160, replace(output, finalized=False)) == "DENY"
    assert decide("RELEASE", queued, facts, 160, output) == "DENY"
    assert decide("UNKNOWN", ready, facts, 160, output) == "DENY"
    assert decide("RELEASE", ready, replace(facts, complete_assignment=False), 160, output) == "HOLD"
    assert decide("RELEASE", ready, replace(facts, export_active=None), 160, output) == "HOLD"
    assert decide("RELEASE", ready, facts, 400, output) == "ALLOW"
    assert decide("RELEASE", ready, facts, 401, output) == "HOLD"
    assert decide("RELEASE", ready, facts, 99, output) == "HOLD"
    assert decide("RELEASE", ready, replace(facts, checked_at=None), 160, output) == "HOLD"
    assert decide("RELEASE", ready, replace(facts, checked_at=True), 160, output) == "HOLD"
    assert decide("RELEASE", ready, replace(facts, member=1), 160, output) == "DENY"
    assert decide("RELEASE", ready, replace(facts, export_active=1), 160, output) == "HOLD"
    assert decide("RELEASE", ready, replace(facts, complete_assignment=1), 160, output) == "HOLD"
    print("31 prepared export boundary assertions passed.")
~~~

**Expected result:** all 31 prepared decision checks pass. A job cannot progress with revoked membership, missing object rights, an unrelated private result, incomplete billing evidence or a stale grant. Change the scope check so it does not compare the job and the user's workspace. The wrong-workspace assertion should fail. Restore it and test the freshness boundary. This demonstrates the decision conditions in a single sequential fixture; actual authenticated identities, consistent policy reads, storage access, in-flight streaming, cancellation and concurrency require separate tests.

## Update log

- **27 December 2026:** Expanded asynchronous export admission, worker start and private artifact release; checked 31 sequential decisions with 18 deliberately faulty variants and re-ran the original twelve reconciliation assertions. No service or production test.

- **24 December 2026:** Expanded narrated entitlement reconciliation, duplicate and stale updates, freshness, and independent authorization.
