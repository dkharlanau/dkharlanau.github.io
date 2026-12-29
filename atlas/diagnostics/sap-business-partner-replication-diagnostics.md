---
layout: default
content_updated_at: 2026-12-25
title: "SAP Business Partner Replication Diagnostics"
breadcrumb_label: SAP Business Partner Replication Diagnostics
article_visual: bp-replication-evidence
og_image: /assets/img/articles/bp-replication-evidence.webp
og_image_width: 1200
og_image_height: 630
og_image_alt: "Trace source and selection, outbound message, transport, and target processing. A message handoff does not establish the target business result."
description: "A source-backed SAP Business Partner replication guide for DRF selection, SOAP or ALE delivery, confirmations, key mapping, and duplicates."
permalink: /atlas/diagnostics/sap-business-partner-replication-diagnostics/
last_modified_at: 2026-12-29
atlas_section: diagnostics
domain: SAP AMS
subdomain: Master data and MDG
concept_type: diagnostic guide
sap_area: "BP / MDG / replication"
business_process: Master data governance
status: reviewed
verified: true
level: 2
expert_context:
  enabled: true
  domain: sap-master-data
  topics:
    - Business Partner replication
    - master-data governance
    - customer and supplier data
  service_url: /labs/enterprise-context/mdg/
  evidence_urls:
    - /atlas/diagnostics/sap-customer-master-replication-diagnostics/
    - /atlas/diagnostics/sap-vendor-master-replication-diagnostics/
    - /atlas/data-quality/sap-master-data-quality/
last_reviewed: 2026-09-24
author: Dzmitryi Kharlanau

tags:
  - master-data
  - sap-mdg
  - diagnostics
  - replication
related:
  - /atlas/diagnostics/sap-vendor-master-replication-diagnostics/
  - /atlas/diagnostics/sap-customer-master-replication-diagnostics/
  - /atlas/diagnostics/sap-key-mapping-diagnostics/
  - /atlas/data-quality/sap-master-data-quality/
  - /atlas/diagnostics/sap-cvi-synchronization-diagnostics/
  - /atlas/data-quality/master-data-governance-failure-modes/
robots: index,follow
sitemap: true
study_example:
  comparison: true
  anchor: partner-address-version
  name: Where did the new supplier address disappear?
  description: A supplier moved from Unit 4 to Unit 9. Purchasing still sees Unit 4. In this Business Partner replication
    example, compare the same address usage and effective date under the mapped partner keys. Follow Unit 9 from the active
    source through the outbound message to the target record.
  citation: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/44e06f22436c43e582db6ccd5250e29b/511df2733fab4fcba3c1b0eaae97b0c8.html
  reference: SAP Business Partner partial data model for S/4HANA on-premise
  prompt: Where can you last confirm Unit 9?
  mode: trace
  stages: Source|Message|Target
  cases:
  - label: Source
    at: 0
    finding: The outbound message lacks the new address.
    summary: Did the sender owe this field?
    detail: Check which address segments this receiver should get. Compare the active version with the message from that
      run. A partial update can legitimately omit an unchanged segment.
  - label: Message
    at: 1
    finding: The message contains Unit 9. The target still holds Unit 4.
    summary: Can the sender close the case?
    detail: Match the outbound reference to inbound processing and inspect the application result. A delivered message can
      still fail validation. Check for a later change to the same record.
  - label: Target
    at: 2
    finding: The target holds Unit 9. Purchasing still sees Unit 4.
    summary: Which address did the buyer actually read?
    detail: Trace the address on the purchase document and when the buyer created it. Compare its partner, address usage
      and date with the updated record before considering another send.
  related_example: /atlas/diagnostics/sap-mdg-to-s4-replication-diagnostics/#receiver-selection
  related_label: Check which changes the receiver should have received
---
<nav class="breadcrumbs" aria-label="Breadcrumb">
  <ol>
    <li><a href="/">Home</a></li>
    <li><a href="/atlas/">Knowledge Atlas</a></li>
    <li><a href="/atlas/diagnostics/">Diagnostics</a></li>
    <li aria-current="page">SAP Business Partner Replication Diagnostics</li>
  </ol>
</nav>

<article class="section note-detail atlas-page">
  <header class="note-header">
    <p class="eyebrow">Atlas Diagnostic</p>
    <h1>SAP business partner replication diagnostics</h1>
    <p class="note-subtitle">A supplier can exist in both systems and still have two different addresses. Trace one changed field through the message and the receiving application.</p>
    <div class="atlas-pill-row">{% include atlas/status-badge.html %}</div>
  </header>

  <div class="note-body">
    <p>Worked example · <a href="#partner-address-version">Trace a supplier’s new address</a></p>
    {% include article-visual.html %}
    <h2 id="listen-first-unproven-boundary">Listen: the first missing piece of evidence</h2>
    <p>The principle is to diagnose a distributed process at its first unproven boundary. When an SAP Business Partner is replicated, a green message is a statement about one step, not a certificate for the entire business process. Before we send the data again, we should know what was selected, what was sent, what the receiver did with it, and which business object was affected. This principle helps us solve the incident without accidentally creating a second one.</p>
    <p>Imagine that a company has a central master data system and two operational SAP systems. The central system is responsible for approving supplier data. The operational teams use their local supplier records when they create purchase orders. A supplier has changed its address. The change is approved in the central system, and the purchasing team in one country can see the new address. In the second country, the old address is still displayed. Both systems appear to have received messages today. Where would you begin?</p>
    <p>I would start by writing down what the purchasing team actually needs. It is not a green interface monitor. It is the correct address on the correct supplier record in the second country. We also need to understand which address they are looking at. A document created before the change may still contain the previous information, while a new document may behave differently. If the local supplier master already contains the new address, we may be looking at document behaviour rather than a master data replication incident. The first question is about the object the user sees.</p>
    <h3>Give the business object an identity</h3>
    <p>A Business Partner, or BP, represents a person or an organisation. In SAP, roles and additional data allow that partner to participate in different business processes. A supplier used for purchasing needs purchasing-related data. If invoices are to be paid, the relevant accounting data must also be maintained. When we say that a BP exists in the receiver, we have not yet established that it contains everything that the business process requires.</p>
    <p>Suppose the central record is partner one hundred and the local record is partner nine hundred. These numbers do not have to be equal. Different systems may assign identifiers independently. Key mapping is the link between identifiers that represent the same business object. An external number is only meaningful together with the system or identification scheme to which it belongs. Searching for partner one hundred in the receiver may therefore find nothing, or worse, a different person or company.</p>
    <p>When I prepare a diagnostic case, I identify the source system, the partner identifier, the active change, the intended receiver and the required outcome. If a stable technical identifier such as a UUID is available for this interface, I include it too. This gives the investigation a common reference. We do not need to inspect every supplier, or expose their bank details or tax numbers, to determine whether a particular approved address change reached the right place.</p>
    <h3>Separate the decision to send from the act of sending</h3>
    <p>Now let us look at the Data Replication Framework, commonly called DRF. Imagine it as a dispatcher. The replication model describes the configured replication scope: what kind of data should be distributed and which business systems should receive it. Filters can narrow that scope. The outbound implementation is the part that prepares the data and invokes the relevant interface. The dispatcher does not itself guarantee that the receiver has accepted the result.</p>
    <p>On the source side, a partner can be active but outside the replication selection for a particular receiver. This is why the successful update in the first country is helpful but not conclusive. It tells us that at least one path worked; it does not prove that the other path had the same filters, schedules or communication settings. One receiver may have been selected while the second was not.</p>
    <p>In a classic ABAP system, the replication log can be examined with the transaction DRFLOG, where available. I would select the relevant period, replication model and object, then compare the evidence for the two receivers. If the second receiver was excluded, I would investigate why. Maybe the filter is correct and the business expectation is wrong. Maybe the approved change did not enter the scheduled replication run. Those are different decisions. A filter should not be removed just to make one record appear in a target system.</p>
    <p>There is a useful distinction between no evidence and evidence of absence. If I have a complete selection log for the relevant run showing that the object was deliberately excluded, I can explain why it was not sent in that run. If the log has expired or I cannot access it, I cannot make the same statement. I need another reliable source, such as a retained message reference or an authorised check by the replication owner. The difference is important when someone asks us to run the interface again.</p>
    <h3>Follow one message, not a colour</h3>
    <p>Let us assume that DRF did select the partner for the second receiver. The next question is whether it produced the outbound message for this particular change. For a landscape using SOAP web services, the sender may create a Business Partner replication request. An integration platform such as SAP Cloud Integration may then carry or transform the request before it reaches the receiving SAP system. Not every landscape uses middleware, and not every DRF implementation uses SOAP. We must follow the path that is configured, rather than the path we remember from a previous project.</p>
    <p>A message identifier or correlation reference allows us to follow one request across those components. On a suitable ABAP stack, SRT_MONI is the web service message monitor. If an integration platform is in the middle, its monitoring information may contain the relationship between the incoming and outgoing references. These references need not be identical. What matters is that we can connect the records with evidence, rather than assuming that two messages created at similar times are the same request.</p>
    <p>Here is a small detail that can save hours. Suppose the interface monitor contains a successful message at eight in the morning, but the address was approved at ten. The message at eight may have carried an earlier version of the partner. The monitor is not lying. We are asking its status to prove a change that happened later. I would use the reference for the specific replication run and compare the content, or an authorised record of its content, with the expected change.</p>
    <p>A response from an intermediate service may mean that it has accepted a request for further processing. It may not mean the receiving business application has changed a record. In an asynchronous integration, those steps can happen at different times. For a support team, this means that technical delivery and business processing deserve separate observations. A network success, a middleware success and an application success are useful signals, but their meanings are not interchangeable.</p>
    <h3>Look inside the business result</h3>
    <p>We have now found the message. It reached the second system. Imagine we read its approved payload and discover that the address segment does not contain the new address. The next useful investigation is on the sending or transformation side. Why would we ask the receiving team to fix the missing address if it never received that value?</p>
    <p>Now change one detail. The actual request contains the new address, but the local system retains the old one. At this point we would look at the application processing, the address usage, transformation and validation rules, and whether the update was applied to the intended partner. A payload is the data carried by a message; it is not proof that every field was accepted. The application result establishes how the receiver handled it.</p>
    <p>Partial updates require special care. An interface may distinguish between a field that is not included and a field that is explicitly cleared. Depending on the service and its configuration, a list of entries may represent additions to existing data or a complete replacement. SAP's partial data model and complete transmission indicators are relevant in some Business Partner SOAP scenarios. Do not assume that an omitted segment should be deleted. Read the applicable service contract before deciding what the missing data means. If the receiver has additional data maintained locally, a full replay can have a much wider effect than the correction we intended.</p>
    <p>This is also a useful architecture discussion. Who owns the address, and who owns the local purchasing or accounting extension? If one system is authoritative for an attribute, the receiving system should not silently undo its change. But a centrally maintained BP does not necessarily mean every attribute in every receiving system belongs to the central master data team. A field-level ownership agreement turns a replication question into a decision that the right team can resolve.</p>
    <h3>When the confirmation is missing</h3>
    <p>Consider a final variation. The source system sent the request, but the confirmation did not arrive. The operations dashboard shows an uncertain result. An automatic retry looks attractive. Before using it, I want to know whether the receiving application already saved the intended change.</p>
    <p>The safest first move is a read-only comparison using the source and target identity relationship. If the target partner exists and has the approved address, we have evidence of the business result. We may still need to reconcile the original request and its confirmation. A matching value alone does not prove which message produced it; another change could have produced the same result. If we have a correlated application result, however, there is a stronger basis for closing the incident.</p>
    <p>If the response is missing and the target state cannot be established, resending is a new business decision. A repeated operation is called idempotent if applying the same logical operation again has the same intended effect. This property is not guaranteed just because an interface uses the same partner number or a reliable transport protocol. The receiver has to recognise the logical operation and handle it appropriately. The design must also account for a newer valid change that may have arrived in the meantime.</p>
    <p>For example, the supplier address was changed again at eleven. An old message from ten arrives late. Even if the duplicate handling prevents a second new partner, we still have a problem if the older address replaces the newer approved one. <a href="/labs/solution-architecture-bytes/selective-bp-replication/">Version checks, ordering or explicit reconciliation rules</a> may be necessary. The correct solution depends on the interface and data ownership agreement. Those mechanisms must be verified in the actual receiving system; they cannot be inferred from an interface name.</p>
    <h3>A helpful AI tool has a smaller role than we might expect</h3>
    <p>An AI assistant can make this investigation easier. It can organise the available message references, summarise error texts, group similar incidents and suggest the next read-only check. But the model should not decide that an object was replicated just because a message looks successful. Give the assistant <a href="/labs/ai-ready/video-lessons/ai-oncall-sap-ams/">a small evidence contract</a> instead. For each boundary, allow a result of proven, contradicted or unknown, together with its source reference. Validate system identifiers, partner identity and versions in application code. Show the suggested action to the accountable owner. No model-generated message should grant itself permission to repeat a business write.</p>
    <p>I would begin with a simple rule-based diagnostic aid and add a language model when there is a genuine interpretation task. A rule can flag a reply belonging to a different receiver, or a message created before the approved change. A model may be useful when explaining an unfamiliar application log to a support analyst. The model does not need the whole supplier record or access to production write tools to do that job.</p>
    <p>The value of this approach is not only a faster explanation. It creates a record of what the team knows and what it is still waiting to establish. When handing the incident to another team, say which partner and receiver were expected, identify the latest verified handoff, and name the first unresolved boundary. Add the source or target owner who can check it. That is much more actionable than asking everyone to inspect their interface.</p>
    <p>Here is a way to remember the method for an interview or a support call: select, send, arrive, apply, identify. Selection proves scope. Sending proves that a request was created. Arrival proves that it reached the intended receiving boundary. Application proves the required business result. Identity connects that result to the right object and change. These are evidence questions rather than five guaranteed chronological steps. Some are established together; some need to be investigated in a different order. If the address is still wrong in the second country, explain which one you can prove, which you cannot, and what evidence would change your answer. That is a more valuable skill than memorising a list of transaction codes.</p>

    <h2 id="after-listening-replication">After listening: classify the evidence</h2>
    <p>Use Python 3.10 or newer to run the example below. Each flag represents independently checked evidence about one approved change for one receiver, not a field returned by an SAP API. A false flag means evidence contradicts the expectation; None means the evidence is missing. This deliberately simplified classifier only recommends the next read-only investigation. It never authorises a replay. A real implementation may need to revisit earlier stages when evidence conflicts.</p>
    <p>In the address example, the last two cases contrast a matching target state without a correlated application result and a fully evidenced result. Change the receiving identity or change version and predict why the classifier will no longer close the case.</p>
    <pre><code class="language-python"># Illustrative read-only evidence classifier. No SAP connection.
from dataclasses import dataclass, replace

@dataclass(frozen=True)
class Evidence:
    selected: bool | None = None
    sent: bool | None = None
    arrived: bool | None = None
    identity_matches: bool | None = None
    version_matches: bool | None = None
    address_matches: bool | None = None
    application_correlated: bool | None = None

def next_check(e):
    if e.selected is not True:
        return "selection"
    if e.sent is not True:
        return "outbound request"
    if e.arrived is not True:
        return "delivery"
    if e.identity_matches is not True:
        return "identity"
    if e.version_matches is not True:
        return "change version"
    if e.address_matches is not True:
        return "payload and application"
    if e.application_correlated is not True:
        return "reconcile application evidence"
    return "required result evidenced"

good = Evidence(True, True, True, True, True, True, True)
cases = [
    (Evidence(), "selection"),
    (replace(good, selected=False), "selection"),
    (replace(good, sent=None), "outbound request"),
    (replace(good, arrived=False), "delivery"),
    (replace(good, identity_matches=False), "identity"),
    (replace(good, version_matches=False), "change version"),
    (replace(good, address_matches=False), "payload and application"),
    (replace(good, application_correlated=None), "reconcile application evidence"),
    (good, "required result evidenced"),
]
for e, expected in cases:
    actual = next_check(e)
    assert actual == expected, (e, actual, expected)
    print(actual)
print(f"{len(cases)} cases passed")
</code></pre>
    <p><strong>Expected result:</strong> nine classifications pass, including a wrong receiver identity, an old version, missing address data and missing correlated application evidence. These are local Python checks, not tests against SAP, a middleware service or an AI model.</p>
    <p>For actual transaction and service evidence, see the diagnostic reference below and the SAP documentation on <a href="https://help.sap.com/docs/SAP_ERP/3eeb9608741f4ba484678c5288d6c962/64412aece113412eac43ca179dedb1d1.html">replication logs</a> and <a href="https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/44e06f22436c43e582db6ccd5250e29b/f69dc6a7cd2f418f9ae309b2906f2c57.html">BP confirmation</a>.</p>
    <p>Use the following compact checks when you are working with the actual landscape. Exact monitor and service behaviour depends on the installed release and configuration.</p>

    <h2>Replication is a chain, not one status</h2>
    <p>A Business Partner can be correct in the source system and still be absent, incomplete, or duplicated in the target. The useful question is not simply whether “replication worked.” We need to know which decision in the chain was last proven.</p>
    <p>For the difference between DRF, ALE/IDoc, SLT and local CVI synchronization, see <a href="/atlas/data-quality/sap-master-data-replication-patterns/">SAP master data replication patterns</a>.</p>
    <p>For a DRF-based landscape, a practical model is:</p>
    <p><strong>source BP → replication model and filters → outbound implementation → SOAP or IDoc delivery → target inbound processing → target identity and confirmation</strong></p>
    <p>Each boundary has different evidence. A successful source-side replication run does not by itself prove that the receiving system created or updated the intended BP.</p>

    <h2>Find the first unproven handoff</h2>
    <div class="decision-table"><table><thead><tr><th>Boundary</th><th>Question</th><th>Useful evidence</th></tr></thead><tbody>
      <tr><td>Source object</td><td>Is this the correct BP version and is it ready for the configured replication process?</td><td>BP number and UUID where available, roles, activation/change context, expected target.</td></tr>
      <tr><td>DRF scope</td><td>Did the active replication model and its filters select this object for this target?</td><td>Replication model, outbound implementation, target business system, filter values, replication run/log.</td></tr>
      <tr><td>Outbound message</td><td>Was a message actually created through the configured channel?</td><td>Run ID, message or IDoc identifier, sender/receiver, timestamp.</td></tr>
      <tr><td>Technical delivery</td><td>Did the message reach the receiving system?</td><td>SOAP runtime evidence or IDoc status according to the channel.</td></tr>
      <tr><td>Target processing</td><td>Did the target accept the payload and apply the relevant BP segments?</td><td>Inbound message result, application log, target BP, roles and organizational segments.</td></tr>
      <tr><td>Identity</td><td>Did both systems agree which source and target records represent the same BP?</td><td>Confirmation, source/receiver identifiers, key mapping, duplicate evidence.</td></tr>
    </tbody></table></div>

    {% include atlas/expert-context.html %}

    <h2>Start with the architecture that actually ran</h2>
    <p>SAP S/4HANA supports Business Partner integration through several interfaces, including SOAP, IDoc, and OData. In MDG scenarios, the Data Replication Framework is commonly the selection and orchestration layer, but DRF does not imply one transport technology. SAP also documents DRF-based BP replication through IDoc for ALE scenarios.</p>
    <p>This matters during support. If the configured outbound implementation uses SOAP, an empty IDoc monitor tells us nothing. If it uses ALE, a SOAP monitor is the wrong place to start. First identify the replication model, outbound implementation, target business system, and communication channel. Then follow the evidence produced by that path.</p>
    <p>For replication to SAP S/4HANA, SAP currently recommends SOA-based BP replication when possible because ALE does not cover all Business Partner-related attributes. Existing ALE landscapes are still valid scenarios, but a missing attribute can be a channel-scope issue rather than a failed resend.</p>

    <h2>Did DRF select this partner for the intended target?</h2>
    <p>If one system received the change and another did not, <a href="/atlas/diagnostics/sap-mdg-to-s4-replication-diagnostics/">compare the two receiver selections in DRFLOG</a>. Once you have a message for the missing target, take its reference to the <a href="/atlas/diagnostics/sap-soap-diagnostics/">ABAP SOAP monitor</a> or <a href="/atlas/diagnostics/sap-outbound-processing-diagnostics/">outbound IDoc history</a>, depending on the channel.</p>
    <p>The replication model answers who should receive which business object under which filters. The outbound implementation determines how that object is prepared and sent. Object Replication Status and its replication log can then show the progress and result of a replication run for a business object and business system.</p>
    <p>Once an outbound message exists, switch from configuration to runtime evidence. For SOAP-based BP replication, SAP documents the <code>BusinessPartnerSUITEBulkReplicateRequest</code> service and message monitoring in <code>SRT_MONI</code>. For ALE, follow the actual IDoc control record and status history. Do not keep changing DRF filters after the correct object and target have already produced a message.</p>


{% include study-comparison.html %}

    <h2>When the BP exists but some data is missing</h2>
    <p>An incomplete target BP is not automatically a transport failure. The current SOAP Business Partner service has segment-level behavior, and SAP supports partial-data handling through DRF segment filters and Complete Transmission Indicators (CTI). A role, tax number, address usage, customer sales-area partner function, or another segment may therefore be absent because it was outside the selected payload scope or handled differently by the target.</p>
    <p>Compare the source data, the outbound payload, and the target result at the first missing segment. If the field was not sent, investigate selection or service scope. If it was sent but rejected or transformed, move to target validation, value mapping, or application logic.</p>
    <p>Relationships also deserve their own trace. SAP exposes separate SOAP services for Business Partner relationships, and relationship processing can depend on the main BP message. A BP that exists correctly while its contact or other relationship is missing is therefore a different incident from a missing BP header.</p>

    <h2>Identity must be proven before a resend</h2>
    <p>Keep the sender key and receiver key side by side. If two records share the same name, compare the actual mapping used by this message. A second send to the wrong key can repeat a perfectly successful update on the wrong partner.</p>
    <p>Different BP numbers across systems can be intentional. Key mapping records that the source and receiver identifiers represent the same business object. SAP's SOAP confirmation service can return the receiver BP identifiers together with replication status, which is useful evidence when the target uses a different number.</p>
    <p>This makes blind resends risky. If the first message created a target BP but the confirmation or key mapping did not complete as expected, another send may not follow the same identity path. Before replaying, establish whether a target object already exists, which source and receiver IDs are linked, and whether the previous confirmation was processed. For deeper identity analysis, use the <a href="/atlas/diagnostics/sap-key-mapping-diagnostics/">SAP Key Mapping Diagnostics</a>.</p>

    <h2>A practical trace</h2>
    <ol>
      <li><strong>Define one case.</strong> Capture the source BP number and UUID where available, expected target, required roles or segments, and the business change that should have replicated.</li>
      <li><strong>Prove DRF scope.</strong> Confirm the active model, outbound implementation, target business system, and filter values for this BP. If the object was not selected, stay on the source side.</li>
      <li><strong>Capture the outbound identity.</strong> Record the replication run and the actual SOAP message or IDoc identifier. This is the handoff from configuration to runtime evidence.</li>
      <li><strong>Follow the configured channel.</strong> For SOAP, trace the web-service message and its receiver result. For ALE, follow the IDoc and its statuses. If middleware is present, use the same message or correlation identity across the hop.</li>
      <li><strong>Inspect the target object.</strong> Compare the required BP roles, customer or supplier segments, addresses, identifiers, relationships, and other relevant data with what the payload contained.</li>
      <li><strong>Close the identity loop.</strong> Check confirmation and key mapping where the scenario uses them. Only then decide whether a resend, mapping correction, source-data correction, or target-side fix is appropriate.</li>
    </ol>

    <h2>Four patterns that look similar but are not</h2>
    <p><strong>No outbound message exists.</strong> Stay with source readiness, replication model selection, filters, and the outbound implementation. Transport is not yet the problem.</p>
    <p><strong>The message exists but never reaches the target.</strong> Follow the configured SOAP, middleware, or ALE route. This is a delivery problem until evidence shows otherwise.</p>
    <p><strong>The target BP exists but one role or segment is missing.</strong> Compare payload scope with target processing. Check DRF segment filters, service coverage, CTI behavior where relevant, mapping, and target validation before resending the full BP.</p>
    <p><strong>A duplicate BP appears.</strong> Stop treating the incident as simple delivery. Establish source and target identifiers, confirmation history, key mapping, and how the target decided between create and update. Duplicate remediation can affect downstream documents and usually needs master-data governance ownership.</p>

    <h2>Update log</h2>
    <p><strong>25 December 2026:</strong> Added a spoken diagnostic walkthrough following an approved address change across two receivers, clarified evidence and replay boundaries, and added a locally checked Python evidence-classification example. The existing diagnostic reference and prior review date remain unchanged.</p>

    <h2>Official references</h2>
    <ul>
      <li>SAP Help Portal — <a href="https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/44e06f22436c43e582db6ccd5250e29b/9fca825858239244e10000000a4450e5.html">APIs for Business Partner</a> (SAP S/4HANA 2025 FPS01).</li>
      <li>SAP Help Portal — <a href="https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/44e06f22436c43e582db6ccd5250e29b/f4edce62151b421bbb45d4c92a98b9fc.html">Business Partner – Replicate to Client</a> (SOAP).</li>
      <li>SAP Help Portal — <a href="https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/44e06f22436c43e582db6ccd5250e29b/f69dc6a7cd2f418f9ae309b2906f2c57.html">Business Partner – Receive Confirmation from Client</a>.</li>
      <li>SAP Help Portal — <a href="https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/44e06f22436c43e582db6ccd5250e29b/511df2733fab4fcba3c1b0eaae97b0c8.html">Business Partner – Partial Data Model</a>.</li>
      <li>SAP Help Portal — <a href="https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/6d52de87aa0d4fb6a90924720a5b0549/6fe343fea9b943f4875eb4425f19ed43.html">Data Replication of Business Partner Master Data Using ALE</a>.</li>
      <li>SAP Help Portal — <a href="https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/8308e6d301d54584a33cd04a9861bc52/543df06bbf584228ad293552d4ece873.html">Display of Object Replication Status</a>.</li>
      <li>SAP Help Portal — <a href="https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/6d52de87aa0d4fb6a90924720a5b0549/8f3d0f8274e642b5aed793f4f4f8e5a4.html">Key Mapping</a>.</li>
    </ul>

    <h2>Boundary</h2>
    <p>This page covers the end-to-end diagnostic boundary for Business Partner replication. Exact outbound implementations, filters, service versions, middleware routes, target validation, number assignment, and key-harmonization rules depend on the product and release. The customer- and supplier-specific pages cover their organizational segments; the <a href="/atlas/diagnostics/sap-cvi-synchronization-diagnostics/">CVI diagnostic</a> covers synchronization between BP and customer or supplier objects inside an SAP system.</p>
  </div>

  <aside class="atlas-meta-panel atlas-record">
    <details class="atlas-record-info"><summary>Sources and article details</summary>
    <dl>
      <div><dt>Process</dt><dd>Master data governance</dd></div>
      <div><dt>SAP area</dt><dd>BP / MDG / replication</dd></div>
    </dl>
    <p><strong>Sources.</strong> <a href="https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/44e06f22436c43e582db6ccd5250e29b/9fca825858239244e10000000a4450e5.html">SAP APIs for Business Partner</a>, <a href="https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/6d52de87aa0d4fb6a90924720a5b0549/6fe343fea9b943f4875eb4425f19ed43.html">SAP Business Partner replication using ALE</a>, and <a href="https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/8308e6d301d54584a33cd04a9861bc52/543df06bbf584228ad293552d4ece873.html">SAP Object Replication Status</a>.</p>
    <p><strong>Date checked.</strong> 2026-09-24</p>
    <p><strong>Confidence.</strong> high for the DRF, SOAP, and ALE diagnostic boundaries; medium for mapping and target behavior that depend on the configured landscape.</p>
    <p><strong>Practical implication.</strong> Follow one BP to the first unproven handoff before changing master data or resending it.</p>
    </details>
  </aside>

  <section class="atlas-related">
    <h2>Verify the target before replaying replication</h2>
    <p>If outbound Business Partner replication times out, use the source reference and key mapping to look up the partner in the target. If the target partner is present, compare roles and required organizational data and reconcile the result. If the target state is unknown, send the comparison to the replication owner before allowing another write. Track how often this read-only check resolves the incident and how often it needs review. <a href="/labs/enterprise-context/decisions/retry-idempotency/">Check when an integration replay is safe</a>.</p>

    <p>For example, source partner BP-100 maps to target partner BP-900. The target record exists, but the company-code segment expected by the replication contract is missing. Record the partial result and ask the owner of that segment to investigate before replaying the whole partner message.</p>

    <h2>Practise with an incident</h2>
    <p>A new address was approved, yet the receiver still displays the old one. Use the <a href="/datasets/incident-lab/#bp-replication">synthetic case</a> to locate the earliest missing step. The <a href="/agent-tools/incident-lab/#business-partner-replication-gap">draft browser exercise</a> asks what would justify another transfer.</p>

    <h2>Related Atlas Pages</h2>
    <ul>
      <li><a href="/atlas/diagnostics/sap-vendor-master-replication-diagnostics/">SAP Vendor Master Replication Diagnostics</a></li>
      <li><a href="/atlas/diagnostics/sap-customer-master-replication-diagnostics/">SAP Customer Master Replication Diagnostics</a></li>
      <li><a href="/atlas/diagnostics/sap-key-mapping-diagnostics/">SAP Key Mapping Diagnostics</a></li>
      <li><a href="/atlas/data-quality/sap-master-data-quality/">SAP Master Data Quality</a></li>
    </ul>
  </section>

  {% include atlas/expert-cta.html %}
  {% include atlas/author-block.html %}
  {% include atlas/disclaimer.html %}
</article>

{% include resource-measurement.html %}
