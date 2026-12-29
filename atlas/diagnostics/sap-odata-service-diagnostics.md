---
layout: default
review_method: agent_editorial_review
last_reviewed: 2026-12-10
content_updated_at: 2026-12-28
last_modified_at: 2026-12-29
search_intent: "When do I use /IWFND/ERROR_LOG or /IWBEP/ERROR_LOG for an OData request?"
title: "SAP Gateway OData errors — which log should you open?"
description: "Trace a failed OData operation from the HTTP response to /IWFND/ERROR_LOG and /IWBEP/ERROR_LOG, including an error inside a batch response."
permalink: /atlas/diagnostics/sap-odata-service-diagnostics/
source_links:
  - title: "SAP Gateway troubleshooting tools"
    url: https://help.sap.com/docs/ABAP_PLATFORM_NEW/68bf513362174d54b58cddec28794093/052ffe50645c741ae10000000a423f68.html
  - title: "SAP Gateway batch requests and responses"
    url: https://help.sap.com/docs/SAP_NETWEAVER_AS_ABAP_751_IP/68bf513362174d54b58cddec28794093/94a126519eff236ee10000000a445394.html
  - title: "OData V2 batch processing"
    url: https://www.odata.org/documentation/odata-version-2-0/batch-processing/
atlas_section: diagnostics
domain: SAP AMS
subdomain: Integration and interfaces
concept_type: diagnostic guide
sap_area: "SAP Gateway"
business_process: API and integration
status: reviewed
verified: true
level: 2
author: Dzmitryi Kharlanau
tags:
  - diagnostics
  - sap-ams
  - odata
related:
  - /atlas/diagnostics/sap-short-dump-diagnostics/
  - /atlas/diagnostics/sap-authorization-diagnostics/
  - /atlas/diagnostics/sap-application-log-diagnostics/
  - /atlas/diagnostics/sap-btp-cloud-integration-diagnostics/
robots: index,follow
sitemap: true
study_example:
  comparison: true
  anchor: odata-change-sets
  name: How many edits survive one failed OData change set?
  description: An OData V2 batch carries three independent edits. A and B are valid. C fails validation. Each change set
    succeeds or fails as a unit. In this example the service processes every group and confirms success for each group without
    C. A plus sign separates the groups.
  citation: https://www.odata.org/documentation/odata-version-2-0/batch-processing/
  reference: OData V2 batch processing and change sets
  prompt: How did the client group the edits?
  mode: measure
  maximum: 3
  members: A|B|C
  unit: saved
  remainder: rejected
  cases:
  - label: ABC
    value: 0
    finding: C rejects the whole group, including A and B.
    summary: Why can two valid edits disappear?
    detail: The client put all three edits in one atomic change set. Locate its error response. The outer batch status cannot
      confirm any of the three writes.
  - label: A + BC
    value: 1
    finding: A succeeds alone. B fails with C.
    summary: Should the client submit all three again?
    detail: First read back A under the same business key and version. A repeat could duplicate a completed action. Keep
      B with C when investigating the rejected group.
  - label: AB + C
    value: 2
    finding: A and B succeed together. Only C fails.
    summary: Is splitting the group always better?
    detail: Separate groups allow partial success. If the business requires all three edits to take effect together, that
      outcome would break the rule. Choose the grouping with the process owner.
  related_example: /atlas/sap/development-patterns/unit-of-work/#rollback-boundary
  related_label: See which side effects a rollback can undo
---
<nav class="breadcrumbs" aria-label="Breadcrumb">
  <ol>
    <li><a href="/">Home</a></li>
    <li><a href="/atlas/">Knowledge Atlas</a></li>
    <li><a href="/atlas/diagnostics/">Diagnostics</a></li>
    <li aria-current="page">SAP OData Service Diagnostics</li>
  </ol>
</nav>

<article class="section note-detail atlas-page">
  <header class="note-header">
    <p class="eyebrow">Atlas Diagnostic</p>
    <h1>SAP Gateway OData errors — which log should you open?</h1>
    <p class="note-subtitle">Trace the Save action to its change set. A successful read in the same batch can hide a rejected write.</p>
    <div class="atlas-pill-row">{% include atlas/status-badge.html %}</div>
  </header>

  <div class="note-body">
    <p>Worked example · <a href="#odata-change-sets">Compare three ways to group a batch</a></p>
    <p>In an SAP Gateway hub deployment, check <code>/IWFND/ERROR_LOG</code> on the Gateway front end. If the request reached the SAP back end, check <code>/IWBEP/ERROR_LOG</code> there. With embedded Gateway both roles may be in the same system. Confirm the system and client behind the service before searching for the error.</p>
    <h2>Capture the failed operation</h2>
    <p>From the client response, record the HTTP method, service, resource path without sensitive parameters, status, timestamp and any transaction ID. Keep the error code and the smallest useful piece of the message. Remove session cookies, tokens and personal data.</p>
    <p>A successful read of <code>$metadata</code> establishes that this caller could retrieve the model. Creating an entity exercises a different operation. Compare the failing request with a successful one using the same service version, method and user context.</p>
    <p>Batching groups operations, while response timing is a separate design decision. See <a href="/atlas/concepts/synchronous-vs-asynchronous-integration/">synchronous and asynchronous integration</a>.</p>
    <h2>Why a batch response can hide a problem with Save</h2>
    <p><strong>Example for a multipart OData batch.</strong> The screen sends a read and a change set in one <code>$batch</code> request. The read returns a list of items. The change set returns an application error about a missing unit. The outer response alone cannot tell the user whether the change was accepted.</p>
    <p>Draw one box around each change set in the request. Match each box to its response, then use the transaction ID and time to find the Gateway error. In this example, check the submitted unit and the target validation rule. Replaying the whole batch carries a risk of repeating unrelated writes. Check each operation’s result first.</p>

{% include study-comparison.html %}

    <h2>Where does the evidence stop?</h2>
    <ul>
    <li><strong>No matching Gateway entry.</strong> Check client selection, time window, endpoint and upstream routing. An HTTP response can come from a proxy before Gateway sees the call.</li>
    <li><strong>Front-end error only.</strong> Read the error context for service resolution and routing. For an access denial, trace the <a href="/atlas/diagnostics/sap-authorization-diagnostics/">authorization check for the actual caller</a> before requesting a role change.</li>
    <li><strong>Matching back-end error.</strong> Follow the provider message to its <a href="/atlas/diagnostics/sap-application-log-diagnostics/">application log</a> or a correlated <a href="/atlas/diagnostics/sap-short-dump-diagnostics/">ST22 dump</a>. Identify the affected entity and the rule that failed.</li>
    </ul>
    <p>For a write, read back the business object with the expected key. Confirm its new value and version before closing the incident. If the response was lost, establish the original outcome before sending another write.</p>

    <h2 id="listen-follow-the-operation">Listen: follow the operation, not the batch status</h2>
    <p>The engineering principle is to diagnose a write at the boundary where its business effect becomes known. A successful HTTP exchange, a successful operation, and a saved business document are different kinds of evidence. If we confuse them, a support incident can become a second business incident when someone repeats a request that already worked.</p>
    <p>Consider an order entry screen used by a customer service team. The employee reads the order and changes a quantity on one item. The screen also updates the delivery note. The business requires that those two changes belong together. An item with a new quantity and the old note would give the warehouse the wrong instructions. A separate account preference is saved independently. The application sends these operations to the service in one HTTP request, because it wants to avoid several network trips.</p>
    <p>The employee sees a failed save message. Someone opens the network log and finds an HTTP response with status two hundred and two. That sounds like good news. Another person finds a validation message for the quantity update. Which of them is right? And what happened to the account preference? Before making any changes, we need to understand how those operations were grouped.</p>
    <h3>What the network request actually contains</h3>
    <p>OData is a protocol for accessing data services using HTTP. A service exposes a model of entities and their relationships, along with operations that the service supports. It does not make every business operation valid for every user. A read may work even though an update is not permitted. Each operation still has a target, a method, a request body where relevant, and business rules in the provider.</p>
    <p>In our case, the application uses the multipart batch format from OData version two. A batch is an envelope containing operations or groups of operations. Instead of opening that envelope and sending every instruction separately, the service receives the instructions together. Batching may reduce network trips. It does not turn the whole envelope into a single business transaction.</p>
    <p>Inside the envelope we can have a change set. A change set groups modifications that must succeed together or fail together. This property is called atomicity. It is like asking the system to keep two pages of the same contract together. We cannot accept the amended first page and quietly retain an incompatible second page. In this case the quantity and delivery note belong to one change set because the business has defined a meaningful all-or-nothing boundary.</p>
    <p>The account preference belongs to another change set. The initial order read is a separate query. Those are intentionally different units of work. A read may succeed and the quantity change may fail. The independent account update may already have succeeded. No global rollback of the batch is implied by an error in one change set. Inspect which parts actually ran. If a later part was not executed or its response is absent, we cannot call it successful merely because another part was returned.</p>
    <p>That is a design question as much as a support question. If the business actually needs all modifications to agree, group them inside a supported atomic operation, or design an explicit process across the systems. Do not create one large change set only for convenience. It may group independent items that could otherwise be processed separately. It may also extend the scope of locking and recovery. Establish the business invariant first, then verify what the deployed service supports.</p>
    <h3>Read the response from the outside in</h3>
    <p>We start with the outer HTTP status. The OData version two batch documentation describes an accepted batch with status 202. That response indicates acceptance of the batch request for processing. It is not a receipt proving that every enclosed write succeeded. Other OData versions and service configurations can use different response formats or status conventions. Check the installed client and service rather than assuming the wording of this example applies to every API.</p>
    <p>Now open the multipart response and find the evidence for the particular operation or change set. We need to know which service, entity and key the request addressed. A failed change set can be represented by one error response for the group, rather than a successful or failed response for every individual member. Do not invent individual success states from a missing part. Match the group and the operation using the response structure and the correlation information that the service actually provides.</p>
    <p>Suppose the initial read returned two hundred. The order change set returned a four hundred error because a required unit was missing from the submitted quantity. The independent preference change returned a successful completion response with no body. In a conforming implementation, the rejected change set should not leave either of its planned updates committed. The preference update can still be effective. If we later find a partially applied order change, that is conflicting evidence to investigate, not a normal result of the all-or-nothing contract.</p>
    <p>This is why I would not retry the complete batch. Doing so would repeat the independent update, which might have side effects we haven't examined. It would also resend the same invalid quantity unless somebody corrected the input. First understand the failed group's business reason. Then establish the state of each affected business object before the responsible team decides on recovery.</p>
    <h3>Follow the call across SAP</h3>
    <p>There is another boundary between the application and the SAP provider. In a Gateway hub arrangement, the outer service request goes through a Gateway front end and may be routed to the back end. In an embedded arrangement those roles can belong to the same system. The two components still have different responsibilities. The Gateway resolves the service request and moves it into the appropriate provider context. The business implementation evaluates the requested change.</p>
    <p>The first thing I need from the employee is not a screenshot of the red message alone. Ask for the approximate time, the relevant system and client, the order key and the action they were performing. A developer or support specialist with suitable access can examine the network exchange. Retain the request method, path, operation identity and the relevant business error. Keep authentication material and personal values out of the incident note.</p>
    <p>In a classic ABAP Gateway environment, the front-end error log is a starting point for errors recorded by Gateway. The back-end error log can provide provider context for the corresponding request. In the technical notes for this episode you will find their transaction names. Use the matching timestamp, service, context or request identifier and the mapped system and client. A search for the right message in the wrong client is not a diagnosis. Also remember that some requests are rejected before Gateway can record a corresponding error.</p>
    <p>If the Gateway entry indicates a failed service resolution or route, start at that boundary. If it identifies a provider error, follow the provider context into the owning application. The message about a missing unit should lead us to the expected unit field, its mapping and the validation rule. An access error calls for evidence about the caller and the permission check. A connection error calls for the actual destination and the network path. Changing every layer at once destroys the comparison we need.</p>
    <p>Sometimes a successful read has already convinced the team that everything in the service is fine. That test only tells us something about that read, that caller and that moment. A request to save a quantity exercises different behaviour. The same identity might have permission to display the order but not to change it. A valid data model does not validate every business payload. For this reason, compare the smallest relevant failed operation with a known good operation under the same conditions. Reproduce a write only in an appropriately authorized test environment.</p>
    <h3>When the response no longer tells the whole story</h3>
    <p>Now take away the response for the independent preference update. The browser lost its connection after sending the batch. We know that a request was sent. We do not know whether the provider applied that particular change. This is the interesting recovery situation. A second attempt might seem like the obvious way to obtain a clear answer. But the first request may already have changed the data.</p>
    <p>Instead of guessing, perform a supported, authorized read of the exact entity and key. Check which environment supplied the data, when the read was made, and whether it is current enough for this decision. The new value might be present because the lost request succeeded. It might also have been entered by another user. A matching value alone is not always sufficient to attribute the original operation after an ambiguous response.</p>
    <p>When the business needs attribution, look for a stable operation reference, change document, or other authoritative evidence that binds the result to the intended request. Not every service provides a suitable reference. A version token can help with concurrent changes when the service supports it, but it is not automatically an idempotency key. If the evidence is incomplete, record the outcome as unknown. The system that owns the business object must determine the appropriate reconciliation or retry procedure.</p>
    <p>There is an equally useful opposite case. We have a matching successful response for the preference change, but the current read still shows the old value. Perhaps the read is stale or points to another entity. Perhaps another update has arrived since the first operation. Perhaps the service has an implementation defect. We do not declare the request lost, or tell the employee it is safe to repeat it. We investigate why the two observations disagree.</p>
    <h3>What an AI support assistant can contribute</h3>
    <p>The language model can help explain this evidence to the customer service team and the developer. Give it a small, sanitized record of the operation, the group to which it belongs, its response and the available read-back evidence. It can turn a confusing incident into a short account of what is known and what still needs investigation.</p>
    <p>But the application should be responsible for parsing and matching the protocol evidence. A normal program can check whether the response belongs to the expected request and whether it contains the complete set of results. It can distinguish a group-level rejection from a missing result. The language model should not infer an absent response from a similar incident or declare that a value was saved just because the overall status looks successful.</p>
    <p>The tools used to retrieve logs and current business objects need their own access boundaries. An assistant may be allowed to read a sanitized error record without being allowed to replay the request. A troubleshooting tool that offers replay is not automatically appropriate for an AI agent. If an action is necessary, the authorized application and its owner decide how it is performed. The explanatory assistant does not acquire that authority through its prompt.</p>
    <p>A good handover for our original order might therefore say that the order change set was rejected by the provider's unit validation. The preference operation has a separate, matched success response, and its current version has been independently confirmed. The two order changes must not be treated as successful. The developer needs to examine the unit mapping for the failed group. If the read-back were absent, the preference result would remain awaiting verification rather than being declared complete.</p>
    <p>Remember three words: envelope, group, effect. The envelope tells us about the exchange. The group tells us about the operation boundary and its response. The effect tells us about the authoritative business state. At each step ask what the available evidence establishes and what it does not establish. That is a much more reliable way to move from a screen error to the correct engineering task.</p>
    <h2 id="after-listening-odata">After listening: separate the group from the effect</h2>
    <figure>
      <img src="/assets/img/articles/odata-batch-evidence.svg" alt="A V2 batch envelope contains a successful query, a rejected order change set of two atomic changes, and an independent completed preference change. Separate read-backs verify each business effect." width="900" height="570" loading="lazy">
      <figcaption>Worked example. The outer acceptance does not commit all enclosed operations.</figcaption>
    </figure>
    <p>In your authorized environment, first identify the service and protocol version, then match the exact operation or change set to its response. Use <code>/IWFND/ERROR_LOG</code> for the Gateway front-end role and <code>/IWBEP/ERROR_LOG</code> for the back-end role where applicable. If your platform does not expose those ABAP transactions, use the tenant's supported equivalent diagnostics. Do not enable broad traces or repeat a live write just to obtain evidence. Read back the correct entity and version through an approved interface.</p>
    <p>Save the Python 3.10+ example as <code>batch_evidence.py</code> and run <code>python3 batch_evidence.py</code>. It accepts already normalized, reviewer-prepared group responses and read-back facts. The fixture assumes a conforming OData V2 change-set contract, with a known list of member operations. Group keys represent scoped request identity, not arbitrary text from the caller. In practice, use an accurate parser for the deployed protocol, verify correlation and complete response structure, and establish authoritative read-back evidence. The completed-status allowlist in this exercise is specific to the chosen operations. A 202 inner response is not treated as completion. Unknown means a known request with no conclusive outcome; it does not imply that a response was received.</p>
    <p>The read-back labels describe whether the affected business values and required version are confirmed; <code>attributed</code> means separate authoritative evidence establishes the effect of this exact group. It must not be guessed from a coincidentally matching value. The exercise chooses a diagnostic conclusion. No result permits a replay, release or modification of a business object.</p>
    <pre><code class="language-python">from dataclasses import dataclass, replace

# Normalized, reviewer-prepared evidence for two changes in one V2 change set.
# Not a MIME parser, authorization decision, SAP API, or retry mechanism.
@dataclass(frozen=True)
class Group:
    key: str
    members: tuple[str, ...]

@dataclass(frozen=True)
class Result:
    group: str
    # True only after the exact request and available response are bound.
    # Unknown kind requires a confirmed request, not a fabricated response.
    bound: bool
    kind: str  # completed, rejected, unknown
    operations: tuple[tuple[str, int], ...] = ()
    group_error: int | None = None

@dataclass(frozen=True)
class Readback:
    group: str
    # Scope, freshness and source authority verified independently.
    trusted: bool
    observations: tuple[tuple[str, str], ...]
    attributed: bool = False  # exact request effect established independently

def diagnose(group, result, readback):
    members = set(group.members)
    if not members or len(members) != len(group.members):
        return &quot;invalid expected group&quot;
    if not (result.group == group.key and result.bound is True):
        return &quot;investigate response correlation&quot;
    if readback.group != group.key:
        return &quot;investigate read-back correlation&quot;
    if result.kind not in {&quot;completed&quot;, &quot;rejected&quot;, &quot;unknown&quot;}:
        return &quot;investigate response structure&quot;

    # A successful group has a completed response for every member.
    if result.kind == &quot;completed&quot;:
        keys = [key for key, _ in result.operations]
        if (set(keys) != members or len(keys) != len(members)
                or result.group_error is not None
                or any(type(code) is not int or code not in {200, 201, 204}
                       for _, code in result.operations)):
            return &quot;investigate response structure&quot;
    elif result.kind == &quot;rejected&quot;:
        # Single group-level error in this limited fixture; no partial success.
        if (result.operations or type(result.group_error) is not int
                or not 400 &lt;= result.group_error &lt; 600):
            return &quot;investigate response structure&quot;
    elif result.operations or result.group_error is not None:
        return &quot;investigate response structure&quot;

    # Missing or untrusted observations are not negative observations.
    if readback.trusted is not True:
        return (&quot;rejection reported; reconcile&quot; if result.kind == &quot;rejected&quot;
                else &quot;effect not confirmed&quot;)
    keys = [key for key, _ in readback.observations]
    if (set(keys) != members or len(keys) != len(members)
            or any(state not in {&quot;expected&quot;, &quot;other&quot;, &quot;unknown&quot;}
                   for _, state in readback.observations)):
        return &quot;investigate read-back structure&quot;
    states = [state for _, state in readback.observations]
    if result.kind == &quot;rejected&quot;:
        if readback.attributed is True:
            return &quot;investigate conflicting evidence&quot;
        return &quot;rejection reported; reconcile&quot;
    if &quot;unknown&quot; in states:
        return &quot;effect not confirmed&quot;
    if result.kind == &quot;completed&quot;:
        return (&quot;effect confirmed&quot; if all(x == &quot;expected&quot; for x in states)
                else &quot;investigate conflicting evidence&quot;)
    if all(x == &quot;expected&quot; for x in states) and readback.attributed is True:
        return &quot;effect confirmed&quot;
    return &quot;effect not confirmed&quot;

order = Group(&quot;batch-42/order&quot;, (&quot;quantity&quot;, &quot;note&quot;))
preference = Group(&quot;batch-42/preference&quot;, (&quot;account&quot;,))
success = Result(order.key, True, &quot;completed&quot;, ((&quot;quantity&quot;, 204), (&quot;note&quot;, 204)))
rejected = Result(order.key, True, &quot;rejected&quot;, group_error=400)
unknown = Result(order.key, True, &quot;unknown&quot;)
confirmed = Readback(order.key, True, ((&quot;quantity&quot;, &quot;expected&quot;), (&quot;note&quot;, &quot;expected&quot;)))
old = replace(confirmed, observations=((&quot;quantity&quot;, &quot;other&quot;), (&quot;note&quot;, &quot;other&quot;)))
unavailable = replace(confirmed, trusted=False, observations=())
partial = replace(confirmed, observations=((&quot;quantity&quot;, &quot;expected&quot;), (&quot;note&quot;, &quot;unknown&quot;)))
different = replace(confirmed, observations=((&quot;quantity&quot;, &quot;expected&quot;), (&quot;note&quot;, &quot;other&quot;)))

assert diagnose(order, success, confirmed) == &quot;effect confirmed&quot;
assert diagnose(order, success, old) == &quot;investigate conflicting evidence&quot;
assert diagnose(order, success, different) == &quot;investigate conflicting evidence&quot;
assert diagnose(order, success, partial) == &quot;effect not confirmed&quot;
assert diagnose(order, success, unavailable) == &quot;effect not confirmed&quot;
assert diagnose(order, rejected, unavailable) == &quot;rejection reported; reconcile&quot;
assert diagnose(order, rejected, old) == &quot;rejection reported; reconcile&quot;
assert diagnose(order, rejected, confirmed) == &quot;rejection reported; reconcile&quot;
assert diagnose(order, rejected, replace(confirmed, attributed=True)) == &quot;investigate conflicting evidence&quot;
assert diagnose(order, unknown, confirmed) == &quot;effect not confirmed&quot;
assert diagnose(order, unknown, replace(confirmed, attributed=True)) == &quot;effect confirmed&quot;
assert diagnose(order, unknown, replace(old, attributed=True)) == &quot;effect not confirmed&quot;
assert diagnose(order, unknown, replace(partial, attributed=True)) == &quot;effect not confirmed&quot;
assert diagnose(order, unknown, replace(confirmed, trusted=False, attributed=True)) == &quot;effect not confirmed&quot;
assert diagnose(order, success, replace(confirmed, group=preference.key)) == &quot;investigate read-back correlation&quot;
assert diagnose(order, replace(success, group=preference.key), confirmed) == &quot;investigate response correlation&quot;
assert diagnose(order, replace(success, bound=False), confirmed) == &quot;investigate response correlation&quot;
assert diagnose(order, replace(success, bound=1), confirmed) == &quot;investigate response correlation&quot;
assert diagnose(order, replace(success, kind=&quot;accepted&quot;), confirmed) == &quot;investigate response structure&quot;
assert diagnose(order, replace(success, operations=((&quot;quantity&quot;, 204),)), confirmed) == &quot;investigate response structure&quot;
assert diagnose(order, replace(success, operations=((&quot;quantity&quot;, 204), (&quot;quantity&quot;, 204))), confirmed) == &quot;investigate response structure&quot;
assert diagnose(order, replace(success, operations=((&quot;quantity&quot;, 204), (&quot;account&quot;, 204))), confirmed) == &quot;investigate response structure&quot;
assert diagnose(order, replace(success, operations=((&quot;quantity&quot;, 204), (&quot;note&quot;, 202))), confirmed) == &quot;investigate response structure&quot;
assert diagnose(order, replace(success, operations=((&quot;quantity&quot;, 204), (&quot;note&quot;, 400))), confirmed) == &quot;investigate response structure&quot;
assert diagnose(order, replace(success, operations=((&quot;quantity&quot;, 204.0), (&quot;note&quot;, 204))), confirmed) == &quot;investigate response structure&quot;
assert diagnose(order, replace(success, group_error=400), confirmed) == &quot;investigate response structure&quot;
assert diagnose(order, replace(rejected, operations=((&quot;quantity&quot;, 204),)), confirmed) == &quot;investigate response structure&quot;
assert diagnose(order, replace(rejected, group_error=202), confirmed) == &quot;investigate response structure&quot;
assert diagnose(order, replace(rejected, group_error=400.0), confirmed) == &quot;investigate response structure&quot;
assert diagnose(order, replace(unknown, group_error=400), confirmed) == &quot;investigate response structure&quot;
assert diagnose(order, replace(unknown, operations=((&quot;quantity&quot;, 204),)), confirmed) == &quot;investigate response structure&quot;
assert diagnose(order, success, replace(confirmed, observations=((&quot;quantity&quot;, &quot;expected&quot;),))) == &quot;investigate read-back structure&quot;
assert diagnose(order, success, replace(confirmed, observations=((&quot;quantity&quot;, &quot;expected&quot;), (&quot;quantity&quot;, &quot;expected&quot;)))) == &quot;investigate read-back structure&quot;
assert diagnose(order, success, replace(confirmed, observations=((&quot;quantity&quot;, &quot;expected&quot;), (&quot;account&quot;, &quot;expected&quot;)))) == &quot;investigate read-back structure&quot;
assert diagnose(order, success, replace(confirmed, observations=((&quot;quantity&quot;, &quot;expected&quot;), (&quot;note&quot;, &quot;probably&quot;)))) == &quot;investigate read-back structure&quot;
assert diagnose(order, success, replace(confirmed, trusted=1)) == &quot;effect not confirmed&quot;
assert diagnose(order, unknown, replace(confirmed, attributed=1)) == &quot;effect not confirmed&quot;
assert diagnose(Group(order.key, ()), success, confirmed) == &quot;invalid expected group&quot;
assert diagnose(Group(order.key, (&quot;quantity&quot;, &quot;quantity&quot;)), success, confirmed) == &quot;invalid expected group&quot;
pref_success = Result(preference.key, True, &quot;completed&quot;, ((&quot;account&quot;, 204),))
pref_saved = Readback(preference.key, True, ((&quot;account&quot;, &quot;expected&quot;),))
assert diagnose(preference, pref_success, pref_saved) == &quot;effect confirmed&quot;
assert diagnose(order, rejected, old) == &quot;rejection reported; reconcile&quot;
assert diagnose(preference, rejected, pref_saved) == &quot;investigate response correlation&quot;
print(&quot;42 operation-boundary checks passed&quot;)</code></pre>
    <p>Expected: 42 operation-boundary checks passed. The rejected group requires reconciliation, even if a different group completed. An incomplete result, wrong group, inner accepted-but-not-completed response, conflicting or non-authoritative read-back cannot be reported as a confirmed effect. An ambiguous original response can only become a confirmed effect here with exact independently attributed evidence. Fifteen deliberately faulty variants were rejected locally. This is a sequential model of normalized evidence, not a multipart parser, integration tenant, real write, authentication procedure or SAP service test.</p>
    <p>Teach it back: what would you ask for when a read inside a batch succeeded, the quantity group was rejected, and the separate preference update has no known result? Which decision is still missing, and why is repeating the complete batch not the right first step?</p>
    <h2>Update log</h2>
    <ul><li>28 December 2026: Added a spoken explanation of OData V2 batch envelopes, change-set boundaries and confirmed business effects, plus a diagram and 42 local checks.</li></ul>
    <h2 id="reader-section-4">SAP documentation</h2>
    <ul>
      <li><a href="https://help.sap.com/docs/ABAP_PLATFORM_NEW/68bf513362174d54b58cddec28794093/052ffe50645c741ae10000000a423f68.html">SAP Gateway troubleshooting tools</a></li>
      <li><a href="https://help.sap.com/docs/SAP_NETWEAVER_AS_ABAP_751_IP/68bf513362174d54b58cddec28794093/94a126519eff236ee10000000a445394.html">SAP Gateway batch requests and responses</a></li>
      <li><a href="https://www.odata.org/documentation/odata-version-2-0/batch-processing/">OData version 2 batch processing</a></li>
    </ul>
  </div>

  {% include atlas/author-block.html %}
  {% include atlas/disclaimer.html %}
</article>
