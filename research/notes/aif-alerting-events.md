---
layout: default
title: "AIF Alerts, Events and Destinations: Research Draft"
description: "Draft troubleshooting questions and next actions for SAP AIF alerts, workflow events, proxy destinations and DRF replication."
tags: [sap-aif, alerting, event-handling, data-replication]
permalink: /research/notes/aif-alerting-events/
status: needs_verification
verified: false
robots: noindex,follow
sitemap: false
hide_global_cta: true
---
<style>.aif-details{border-top:1px solid #dce1e8;margin:1.5rem 0 2rem}.aif-details section{padding:1rem 0;border-bottom:1px solid #dce1e8}.research-canvas .aif-details :is(h3,h4){font-size:1rem!important;letter-spacing:-.015em;line-height:var(--leading-heading);margin:0 0 .75rem}.aif-details dl{display:grid;grid-template-columns:minmax(8rem,13rem) minmax(0,1fr);gap:.5rem 1rem;margin:0}.aif-details dt{font-weight:600}.aif-details dd{margin:0}.aif-details code{overflow-wrap:anywhere}@media(max-width:600px){.aif-details dl{display:block}.aif-details dt{margin-top:.75rem}.aif-details dd{margin-top:.2rem}}</style>
<nav class="breadcrumbs" aria-label="Breadcrumb"><ol><li><a href="/">Home</a></li><li><a href="/labs/enterprise-context/aif/">SAP AIF</a></li><li aria-current="page">Working notes</li></ol></nav>
<div class="research-canvas"><header class="research-canvas__hero"><div class="research-canvas__hero-copy"><h1>AIF alerts, events and destinations</h1><p>Working notes on configuration and integration boundaries, pending technical review.</p></div></header>
<section class="research-canvas__inventory" id="alerting">
<header>
<p class="research-canvas__eyebrow">Hands-on configuration / Alerting</p>
<h2>Configure an AIF alert that reaches the right person.</h2>
<p>An AIF error does not automatically become a useful email. You need an AIF message with an error, a recipient rule, a user assignment, an alert category, and a working notification channel. The recipient determines responsibility; the alert category determines the notification content.</p>
</header>
<div aria-label="AIF error notification sequence" class="ecg-rail">
<div class="ecg-rail__branch">
<span class="ecg-node ecg-node--input">Message error</span><span aria-hidden="true" class="ecg-arrow">→</span>
<span class="ecg-node ecg-node--decision">AIF recipient</span><span aria-hidden="true" class="ecg-arrow">→</span>
<span class="ecg-node ecg-node--decision">Alert category</span><span aria-hidden="true" class="ecg-arrow">→</span>
<span class="ecg-node ecg-node--output">User notification</span>
</div>
</div>
<ol>
<li><strong>Define responsibility.</strong> Open <code>/AIF/CUST</code> → Error Handling → Define Namespace-Specific Features → Define Recipients. Create a recipient for a business support group, such as <code>ZSD_ORDER_SUPPORT</code>.</li>
<li><strong>Connect the recipient to the interface.</strong> For simple routing, use Error Handling → Define Interface-Specific Features → Assign Recipients Without Key Fields. If a recipient assignment table is maintained under Configure Alerts, check that table first: it can take precedence over the simple interface assignment.</li>
<li><strong>Assign actual users.</strong> In <code>/AIF/RECIPIENTS</code>, assign the responsible users to the recipient. Check authorizations and whether the interface is included in their monitor overview.</li>
<li><strong>Start with the delivered alert.</strong> SAP supplies <code>/AIF/ALERT_CAT_DEF</code>. Trigger a controlled test error and verify that the default notification reaches the intended user before adding a custom template.</li>
<li><strong>Customise the email in <code>ALRTCATDEF</code>.</strong> Create a customer alert category, for example <code>Z_AIF_SD_ERROR</code>. Maintain its priority, title, short/long text and container variables. To reuse AIF's namespace, interface name and interface version, copy the corresponding container element names from <code>/AIF/ALERT_CAT_DEF</code>. You can also include one configured key field, such as an external order reference.</li>
<li><strong>Assign the category and test delivery.</strong> In <code>/AIF/CUST</code> → Error Handling → Define Namespace-Specific Features → Configure Alerts, assign the category to the relevant interface settings. Confirm the email text, link, recipient and business key in the actual delivered notification.</li>
</ol>
<div class="ecg-decision-columns">
<div><h3>No email</h3><p>The user does not receive email notifications for that interface/recipient combination.</p></div>
<div><h3>Email for next alert</h3><p>A further alert may be suppressed until the existing alert is confirmed or expires. This is useful for reducing repeated emails from the same unresolved problem.</p></div>
<div><h3>Email for every error</h3><p>The user receives an email for each error. Use this only when volume and business criticality justify it.</p></div>
</div>
<p>Users can manage these options in <code>/AIF/IFMON</code> or the corresponding Message Dashboard. When email is missing, check the AIF alert state first, then the user email and SAPconnect delivery in <code>SOST</code> and <code>SCOT</code>. Creating an alert category alone does not configure SMTP. For country-, company- or business-key-specific routing, use AIF key fields and a recipient assignment table instead of hard-coded email logic in the action function module.</p>
<p><strong>SAP references:</strong> <a href="https://learning.sap.com/courses/mastering-sap-application-interface-framework/managing-recipients-and-notifications" rel="noopener" target="_blank">Recipients and custom alert categories</a>; <a href="https://help.sap.com/docs/ABAP_PLATFORM_BW4HANA/4db1676c3f114f119b500bd80ccd944d/d8a4c86fd5784c38bc498c2cc2dd8db0.html" rel="noopener" target="_blank">Interface Monitor notification modes</a>.</p>
</section>
<section class="research-canvas__inventory" id="events">
<header>
<p class="research-canvas__eyebrow">Event-driven integration / Two distinct patterns</p>
<h2>“Event-triggered AIF interface” can mean two different architectures.</h2>
<p>One pattern starts an outbound AIF process after a classic SAP Business Workflow event. Another uses AIF to monitor events consumed through Enterprise Event Enablement. They share AIF monitoring concepts, but they do not use the same trigger configuration.</p>
</header>
<div class="ecg-decision-columns">
<div><h3>Business Workflow event → outbound AIF</h3><p>Use the classic Workflow Event Trigger feature when an existing BOR object event must start reading business data and sending an outbound proxy. Configure event linkage in <code>SWE2</code>.</p></div>
<div><h3>Enterprise Event → AIF monitoring</h3><p>Use event monitoring for an event consumer registered through Enterprise Event Enablement. AIF observes the consuming interface by repository, registration and topic. This does not itself publish a new event.</p></div>
<div><h3>Custom business event → integration</h3><p>An application may use a separate BAdI, released business event, API or custom action to produce data. Adding an AIF monitor does not automatically create the event producer, queue or external subscription.</p></div>
</div>
<h3>Pattern A: trigger an outbound proxy from a Business Workflow event</h3>
<div aria-label="Classic workflow event to outbound proxy" class="ecg-rail">
<div class="ecg-rail__branch">
<span class="ecg-node ecg-node--input">BOR event</span><span aria-hidden="true" class="ecg-arrow">→</span>
<span class="ecg-node ecg-node--decision">SWE2 linkage</span><span aria-hidden="true" class="ecg-arrow">→</span>
<span class="ecg-node ecg-node--decision">AIF reading interface</span><span aria-hidden="true" class="ecg-arrow">→</span>
<span class="ecg-node ecg-node--decision">AIF sending interface</span><span aria-hidden="true" class="ecg-arrow">→</span>
<span class="ecg-node ecg-node--output">Outbound proxy</span>
</div>
</div>
<ol>
<li>Identify the BOR business object and event. The standard AIF Workflow Event Trigger described here supports <strong>BOR Object Type</strong> events, not arbitrary ABAP class events. Use <code>SWO1</code> to inspect the object key.</li>
<li>Use <code>/AIF/WET_GEN</code> to generate the reading-interface SAP structure from a suitable business-object read function module or BAPI.</li>
<li>In <code>SWE2</code>, activate the event linkage with receiver function module <code>/AIF/WET_EVENT_TRIGGERED</code>. Maintain the runtime group in <code>/AIF/WET_CONFIG</code> and the event-trigger scenario in <code>/AIF/CUST</code> → Interface Development → Event Trigger Settings.</li>
<li>Create the <strong>reading interface</strong>: raw structure <code>/AIF/WET_EVENT_DETAILS_PROXY</code>, generated SAP structure, XML application and persistence engines, event-key mapping, after-mapping FM <code>/AIF/WET_FILL_SAP_STRUCT</code>, and action <code>/AIF/WET_AC_TRIGGER_NEXT_INF</code>. Assign the read BAPI under Event Trigger Settings → Define Interface-Specific Settings and the runtime group in <code>/AIF/WET_INF_CONFIG</code>.</li>
<li>Create the <strong>sending interface</strong>: map the read data to the outbound proxy structure, assign action <code>/AIF/WET_AC_TRIGGER_PROXY_OUT</code>, and specify proxy class and method under Define Proxy-Specific Settings. Use <code>/AIF/WET_PRXY_CONFIG</code> when a non-default proxy logical port is required.</li>
<li>Trigger a test event. Use <code>SWELS</code>/<code>SWEL</code> for the workflow event trace, <code>SM58</code> for possible tRFC delivery problems, and <code>/AIF/ERR</code> for errors in the AIF stages. Confirm the receiver outcome, not only the local event record.</li>
</ol>
<p>This is the classic SAP-supported configuration flow. It is not a general instruction to activate workflow events for every integration; first check that the object and proxy scenario are available in the target release.</p>
<h3>Pattern B: monitor a consumed Enterprise Event</h3>
<ol>
<li>Confirm that the Event Consumption Model and event subscription already exist. Record the repository ID, registration ID/version and event topic.</li>
<li>Create an AIF interface and suitable event payload structure. SAP documents <code>/AIF/EVENT_GEN_CONTAINER_RAW_S</code> for generic JSON attribute-value pairs. A dedicated DDIC payload mapping can require BAdI <code>/AIF/GET_PAYLOAD_EVENT_RT</code>.</li>
<li>In <code>/AIF/CUST</code> → Interface Development → Additional Interface Properties → Define Event Settings, bind the interface to the repository, registration, version and topic.</li>
<li>Assign recipients, deliver a controlled event, and inspect it in AIF Monitoring and Error Handling. If several AIF interfaces match the same event identifiers, review interface determination; SAP documents BAdI <code>/AIF/EVENT_SELECT_INTERFACE</code> for a unique selection.</li>
</ol>
<p><strong>SAP references:</strong> <a href="https://help.sap.com/docs/ABAP_PLATFORM_NEW/4db1676c3f114f119b500bd80ccd944d/30dcfd56d50d5c38e10000000a44147b.html" rel="noopener" target="_blank">Workflow Event Trigger</a>; <a href="https://help.sap.com/docs/ABAP_PLATFORM_NEW/4db1676c3f114f119b500bd80ccd944d/50339d9923864659b509f1816967c0cc.html?version=202210.000" rel="noopener" target="_blank">Configuring Event Monitoring</a>.</p>
</section>
<section class="research-canvas__inventory" id="destinations">
<header>
<p class="research-canvas__eyebrow">Connectivity / Destination ownership</p>
<h2>Choose the destination by transport, not by the AIF interface name.</h2>
<p>An AIF interface is a processing and monitoring definition. Its target connection may live in an RFC destination, a partner profile, a SOAP logical port or an external service configuration. “Destination” also means something different for an alert going to SAP BTP than for a business message going to a receiver.</p>
</header>
<div aria-label="Where to configure destinations for AIF-related scenarios" class="aif-details"><section><h3>Local file/Fiori upload → custom FM/BAPI</h3><dl><dt>Where to configure</dt><dd>The application and its ABAP processing logic; AIF runtime or enabler integration where implemented</dd><dt>What to verify</dt><dd>No external destination is needed for a local BAPI. Verify how errors are persisted in AIF and how the application handles commit and duplicate requests.</dd></dl></section><section><h3>Outbound IDoc</h3><dl><dt>Where to configure</dt><dd><code>WE20</code> partner profile, <code>WE21</code> port and, where RFC is used, <code>SM59</code></dd><dt>What to verify</dt><dd>Message type, partner, port, RFC target, status and receiver application result. AIF does not replace ALE configuration.</dd></dl></section><section><h3>Outbound SOAP/ABAP consumer proxy</h3><dl><dt>Where to configure</dt><dd><code>SOAMANAGER</code> logical port; for the classic workflow event trigger, optional port selection in <code>/AIF/WET_PRXY_CONFIG</code></dd><dt>What to verify</dt><dd>Correct proxy and endpoint, authentication, certificates, logical-port selection and receiver-side processing.</dd></dl></section><section><h3>AIF alert → SAP BTP Alert Notification service</h3><dl><dt>Where to configure</dt><dd><code>SM59</code> HTTP destination, OAuth configuration in <code>OA2C_CONFIG</code>, and AIF destination mapping in <code>/AIF/ANS_DEST</code></dd><dt>What to verify</dt><dd>Token flow, HTTPS connectivity, service event condition, alert confirmation and notification delivery.</dd></dl></section></div>
<p>For a remote application call, keep the connectivity configuration with the component that actually sends the request. Test the destination independently before investigating business mapping. Do not put service URLs, passwords or client secrets into AIF mapping tables, alert texts or source code.</p>
<p><strong>SAP references:</strong> <a href="https://help.sap.com/docs/ABAP_PLATFORM_NEW/4db1676c3f114f119b500bd80ccd944d/f0d1b60ff43c45efad71398b1214db04.html" rel="noopener" target="_blank">Interface Creation prerequisites</a>; <a href="https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/95a7320cd4054d4e9fed6b5b70f3d004/f39cf89678f04649bc9cb40c577778c9.html" rel="noopener" target="_blank">Configure a consumer proxy logical port</a>.</p>
</section>
<section class="research-canvas__inventory" id="btp-alerts">
<header>
<p class="research-canvas__eyebrow">Optional extension / SAP BTP</p>
<h2>Route AIF message alerts to SAP Alert Notification service.</h2>
<p>If the operating model needs notifications beyond classic AIF email, SAP documents an integration with SAP Alert Notification service for SAP BTP. This is an additional service integration, not the default behavior of <code>ALRTCATDEF</code>.</p>
</header>
<ol>
<li>Enable SAP Alert Notification service in the relevant BTP subaccount and obtain a service key through the approved platform administration process.</li>
<li>In the ABAP system, configure an <code>SM59</code> HTTP destination (type G) for the service endpoint. SAP's published setup uses path <code>/cf/producer/v1/resource-events</code> and an HTTPS connection.</li>
<li>Use <code>OA2C_CONFIG</code> with OAuth profile <code>/AIF/CP_ANS_OAUTH_PROFILE</code> to configure client-credentials authentication from the service key. Let Basis/security manage the secret and certificates.</li>
<li>Maintain the destination and OAuth configuration reference in <code>/AIF/ANS_DEST</code> according to the documentation and maintenance procedure supported by your installed AIF version.</li>
<li>Where the documented deployment applies, activate monitoring via <code>/AIF/CONTENT_EXTRACT</code> for <code>SAP_COM_0578</code>, then assign namespace <code>/AIFAL</code>, recipient <code>RECIPIENT_ALERTING_ANS</code> in <code>/AIF/RECIPIENTS</code>. In BTP, configure the matching notification condition for event type <code>MessageMonitoringAlertingEvent</code>.</li>
<li>Cause one controlled application error. Check AIF alert creation, HTTP/OAuth delivery and the actual BTP notification. Confirm the underlying alert before expecting another “next alert” notification.</li>
</ol>
<p>Follow the <a href="https://help.sap.com/docs/help/08396ebe30e245e69ea8b1f00be0f9d0/a192ab2bfe7b4f358b4199962c3c103a.html" rel="noopener" target="_blank">SAP setup guide for AIF and Alert Notification service</a> for the precise configuration supported by your release; this route and its objects are not a universal setup for S/4HANA Cloud Public Edition.</p>
</section>
<section class="research-canvas__inventory" id="drf-aif">
<header>
<p class="research-canvas__eyebrow">Deep dive / DRFOUT + AIF XML enabler</p>
<h2>How can DRFOUT hand outbound replication data to SAP AIF?</h2>
<p><code>DRFOUT</code> executes a replication model. The outbound implementation prepares and sends object-specific data. AIF can monitor an existing interface, or a custom DRF implementation can hand the outbound payload to AIF for further processing. These are different designs: calling the XML enabler does not simply attach a log to the original DRF send.</p>
</header>
<div aria-label="Custom DRF outbound implementation handing a message to SAP AIF XML Runtime" class="ecg-rail">
<div class="ecg-rail__branch">
<span class="ecg-node ecg-node--input">DRFOUT / direct output</span><span aria-hidden="true" class="ecg-arrow">→</span>
<span class="ecg-node ecg-node--decision">Outbound implementation</span><span aria-hidden="true" class="ecg-arrow">→</span>
<span class="ecg-node ecg-node--decision">XML enabler</span><span aria-hidden="true" class="ecg-arrow">→</span>
<span class="ecg-node ecg-node--decision">AIF mapping + action</span><span aria-hidden="true" class="ecg-arrow">→</span>
<span class="ecg-node ecg-node--output">Receiver</span>
</div>
</div>
<p><strong>Where does the method call belong?</strong> Not in the <code>DRFOUT</code> transaction code. For a custom outbound implementation, it belongs at the approved handoff point after the DRF payload is assembled and before the original send is executed. One published Business Partner example puts it in the outbound implementation class method <code>IF_DRF_OUTBOUND~SEND_MESSAGE</code>, replacing the original proxy send with an AIF handoff. That is a <strong>custom design example</strong>, not an SAP requirement for every DRF interface or release.</p>
<div aria-label="Three design options for monitoring or processing DRF messages with SAP AIF" class="aif-details"><section><h3>Observe standard outbound SOAP/IDoc replication</h3><dl><dt>Suggested path</dt><dd>First check existing AIF content and whether the underlying proxy or IDoc technology can be monitored. Keep the DRF send and connectivity unchanged.</dd><dt>Main trade-off</dt><dd>Less custom code, but the available AIF payload, errors and restart actions depend on the delivered scenario.</dd></dl></section><section><h3>Validate, transform and send the message from AIF</h3><dl><dt>Suggested path</dt><dd>Use a supported custom DRF outbound implementation to pass its RAW payload through <code>/AIF/CL_ENABLER_XML=&gt;TRANSFER_TO_AIF</code>. Configure an XML AIF interface and a sending action.</dd><dt>Main trade-off</dt><dd>AIF becomes part of the processing path. You must design the action, delivery, queuing, commits, retries and duplicate prevention.</dd></dl></section><section><h3>Publish an event from DRF data to Event Mesh</h3><dl><dt>Suggested path</dt><dd>Prefer a standard DRF outbound service → SAP Integration Suite → event broker when it meets the requirement. A direct custom DRF → AIF/AIFAEM design is possible but adds ABAP and maintenance effort.</dd><dt>Main trade-off</dt><dd>Direct routing may remove a middleware hop, but usually makes the backend implementation harder to maintain and upgrade.</dd></dl></section></div>
<h3>Step by step: custom DRF outbound → AIF XML Runtime</h3>
<ol>
<li><strong>Trace what DRF already does.</strong> In <code>DRFIMG</code>, find the active replication model, outbound implementation class, business object, target system and communication channel. Run one controlled object through <code>DRFOUT</code> and check <code>DRFLOG</code> and the real transport monitor. If the existing SOAP/IDoc interface is already AIF-enabled, you may not need a new call.</li>
<li><strong>Choose one owner for sending.</strong> If AIF should transform and send the data, use an approved customer outbound implementation or supported enhancement. Do not modify the SAP-delivered DRF class or insert a second enabler call after its standard proxy/IDoc send. Inspect the actual implementation and release-specific extension options before coding.</li>
<li><strong>Prepare a stable RAW structure.</strong> Map the selected business object and target into a DDIC structure containing the payload plus useful correlation values: object key, receiver, replication request or run identifier when available, and an event/message identifier. For example, use a project-defined <code>Z_DRF_AIF_RAW</code>; this is an illustrative name, not a delivered SAP structure.</li>
<li><strong>Create the AIF interface.</strong> In <code>/AIF/CUST</code> → Interface Development → Define Interfaces, maintain namespace, interface name, version, RAW structure (the same type passed in <code>IS_ANY_STRUCTURE</code>) and SAP structure. Under Additional Interface Properties → Specify Interface Engines, use the <strong>XML application engine</strong> and an appropriate AIF persistence engine (XML is the straightforward example; structured persistence requires its own setup). Maintain mappings, checks and the action that will perform the outgoing call.</li>
<li><strong>Check interface determination.</strong> If the same RAW type is used for several interfaces, configure XML interface determination under <code>/AIF/CUST</code> → System Configuration → Interface Determination, using appropriate business or receiver values. Otherwise AIF may not select the intended interface.</li>
<li><strong>Choose the AIF runtime group.</strong> Maintain a group in <code>/AIF/PERS_CGR</code> for controlled package size, jobs and synchronous/asynchronous execution. You can pass its namespace and name in <code>IV_QUEUE_NS</code> and <code>IV_QUEUE_NAME</code>; if omitted, the default runtime group applies. Confirm that the group is active before relying on automatic processing.</li>
<li><strong>Hand off the message and make the action the sender.</strong> Call the XML enabler from your approved custom implementation. The AIF action must perform the one intended outbound operation, using the corresponding destination configuration (for example <code>SOAMANAGER</code> for SOAP). An AIF message created successfully is not proof that the receiver accepted the business object.</li>
<li><strong>Give support a worklist.</strong> Maintain key fields and recipient rules in <code>/AIF/CUST</code>, user assignments in <code>/AIF/RECIPIENTS</code>, and optional alert categories as described in the <a href="#alerting">alerting section</a>.</li>
</ol>
<h3>Minimal ABAP handoff — illustrative template</h3>
<p>The following is the <em>handoff fragment only</em>, not a complete DRF implementation. The RAW type and mapping are project-specific. Use <code>SE24</code> in the installed system to confirm the method signature and supported exception classes before implementation.</p>
<pre><code class="language-abap">DATA ls_aif_raw TYPE z_drf_aif_raw.

" Fill ls_aif_raw from the DRF outbound payload:
" business object, receiver, correlation key and data.
" The RAW structure must match the AIF interface definition.

/aif/cl_enabler_xml=&gt;transfer_to_aif(
  EXPORTING
    is_any_structure = ls_aif_raw
    iv_queue_ns      = 'ZDRF'
    iv_queue_name    = '001' ).
" Wrap the call in release-specific exception handling.
" Translate failures into the supported DRF error contract.
" Do not add an independent COMMIT WORK or a second receiver send.</code></pre>
<p>The <code>ZDRF</code> group and <code>Z_DRF_AIF_RAW</code> type are example values. The optional runtime group parameters do not select an external receiver: they select <em>how AIF schedules its own work</em>. For a batch of RAW messages, SAP also provides <code>/AIF/CL_ENABLER_XML=&gt;TRANSFER_TO_AIF_MULT</code> with <code>IT_ANY_STRUCTURE</code>; each table row becomes a separate AIF message, not one atomic business transaction.</p>
<p>The <code>IV_QUEUE_NAME</code> argument follows the SAP Learning XML Runtime example. Some SAP Help editions instead document the second optional runtime-group argument as <code>IV_QUEUE_TYPE</code>. <strong>Inspect the actual method signature in <code>SE24</code> for the target release</strong>; these names are not interchangeable in ABAP source. The handoff fragment deliberately omits implementation-specific exception handling and DRF return parameters. Catch the relevant exceptions, translate failures into the supported DRF log/return contract, and do not report a failed enqueue as successful replication.</p>
<h3>Transactional boundaries: design before enabling a retry</h3>
<p><strong>Documented AIF behavior:</strong> the XML enabler persists or queues work for AIF runtime, and the AIF action executes configured processing. That does not establish whether the source business-object save, AIF queue record, outbound send and receiver commit share one transaction. <strong>Architecture decision to validate:</strong> define who owns the ABAP LUW, AIF action Commit Mode/Commit Level, background scheduling, and receiver acknowledgement. A DRF Direct Output callback can run close to the source save: an extra <code>COMMIT WORK</code> in a custom enhancement can break the intended rollback semantics. Do not assume AIF persistence plus remote delivery is atomic.</p>
<div aria-label="Custom DRF AIF retry and transaction failure decisions" class="aif-details"><section><h4>DRF calls the enabler; enqueue fails</h4><dl><dt>Check before recovery</dt><dd>DRF log/return status, exception and AIF message existence</dd><dt>Safe design rule</dt><dd>Propagate failure through the DRF contract. Do not send directly as an undocumented fallback.</dd></dl></section><section><h4>Source LUW rolls back after the handoff</h4><dl><dt>Check before recovery</dt><dd>Source object state, persisted AIF queue state and job scheduling</dd><dt>Safe design rule</dt><dd>Prove rollback behavior in a sandbox. Prevent orphaned messages about uncommitted business changes.</dd></dl></section><section><h4>AIF action fails before receiver delivery</h4><dl><dt>Check before recovery</dt><dd>AIF error, action log, retry eligibility and commit settings</dd><dt>Safe design rule</dt><dd>Correct the cause and restart only the failed message; preserve previously successful actions.</dd></dl></section><section><h4>Receiver committed, but response was lost</h4><dl><dt>Check before recovery</dt><dd>Receiver business key, transport acknowledgment and idempotency record</dd><dt>Safe design rule</dt><dd>Reconcile before retrying. Neither AIF nor DRF retry guarantees exactly-once delivery.</dd></dl></section></div>
<p><strong>Duplicate prevention contract (project design, not standard DRF functionality):</strong> use a durable operation identifier such as source object type + source object key + receiver + source change/request ID. A business-partner number alone is insufficient because later legitimate changes must still replicate. Make the outbound action or receiver enforce idempotency, record the receiver reference and completion state, and distinguish <em>queued</em>, <em>sent</em> and <em>confirmed</em>. Reconcile uncertain outcomes before replay. Review AIF action flags such as <em>Restart Always</em> and <em>Stop Processing on Error</em>; neither substitutes for receiver-side duplicate protection.</p>
<p><strong>Cross-check with the companion Fiori mass-validation draft (PR #497):</strong> a Fiori file feeder, a custom action that calls a BAPI and a DRF outbound XML enabler are different entry points. They share AIF monitoring, explicit commit ownership, business-key correlation and safe retries, but should not share an unreviewed <code>BAPI_TRANSACTION_COMMIT</code> snippet. See <a href="https://github.com/dkharlanau/dkharlanau.github.io/pull/497" rel="noopener" target="_blank">the companion proposal</a> and <a href="https://learning.sap.com/courses/mastering-sap-application-interface-framework/exploring-the-role-of-actions-in-the-sap-application-interface-framework" rel="noopener" target="_blank">SAP Learning on AIF action commit and restart settings</a>.</p>
<h3>Concrete Business Partner example — why the call appears in custom DRF code</h3>
<p>In a published community example for Business Partner replication, the author creates a customer outbound implementation based on standard <code>986_3</code>, adapts the outbound class, maps data prepared by DRF into the corresponding proxy request structure, and replaces the regular outbound proxy call with an AIF enabler call. The AIF interface then maps the payload and uses an action to publish an event. The example references <code>IF_DRF_OUTBOUND~SEND_MESSAGE</code> and a mapping method in <code>CL_MDG_BP_BUPA_SI_OUT</code>. These are <strong>implementation details of that example</strong>; copying a standard DRF class creates upgrade and clean-core risks. Prefer a released extension or the standard DRF-to-Integration-Suite path where possible.</p>
<h3>Verify the whole chain, not only the AIF entry</h3>
<div aria-label="DRF to AIF validation and failure isolation" class="aif-details"><section><h4>DRF selected and prepared the object</h4><dl><dt>Evidence</dt><dd><code>DRFOUT</code>, <code>DRFLOG</code>, outbound implementation debug trace</dd><dt>Failure means</dt><dd>Fix the model, filter, outbound implementation or data selection first.</dd></dl></section><section><h4>AIF accepted the handoff</h4><dl><dt>Evidence</dt><dd><code>/AIF/ERR</code>, <code>/AIF/IFMON</code>, RAW payload and business key</dd><dt>Failure means</dt><dd>Check RAW type, XML interface determination, engine and enabler exceptions.</dd></dl></section><section><h4>AIF actually executed the action</h4><dl><dt>Evidence</dt><dd>AIF application log, runtime group in <code>/AIF/PERS_CGR</code>, jobs in <code>SM37</code></dd><dt>Failure means</dt><dd>A queued message can be waiting or failing before any outbound send.</dd></dl></section><section><h4>Receiver received the intended message</h4><dl><dt>Evidence</dt><dd>SOAP/IDoc/HTTP transport evidence and receiver business object</dd><dt>Failure means</dt><dd>A successful handoff or outbound job is not a receiver commit.</dd></dl></section></div>
<p><strong>Safe test:</strong> run one synthetic Business Partner, then a case with a deliberate mapping error, then a retry of the same external request. The target should contain one correct object. The error should be traceable by its business key, the support recipient should see it, and a restart must not produce a duplicate send. Decide who owns retries at each layer before enabling automatic reprocessing.</p>
<p><strong>Product scope:</strong> the classic ABAP <code>DRFOUT</code>, <code>/AIF/CUST</code> and XML enabler steps are relevant to supported on-premise/private-edition or comparable classic ABAP landscapes. Do not assume that S/4HANA Cloud Public Edition exposes the same extension points or configuration transactions.</p>
<p><strong>Further reading:</strong> <a href="https://learning.sap.com/courses/mastering-sap-application-interface-framework/aif-xml-runtime" rel="noopener" target="_blank">SAP Learning — AIF XML Runtime</a>; <a href="https://help.sap.com/docs/ABAP_PLATFORM_NEW/4db1676c3f114f119b500bd80ccd944d/5857a106a19843fcb5007616a5373395.html" rel="noopener" target="_blank">SAP Help — XML Runtime and Persistence</a>; <a href="https://learning.sap.com/courses/mastering-standard-interface-technologies-with-sap-application-interface-framework/building-and-monitoring-outbound-interfaces" rel="noopener" target="_blank">SAP Learning — Outbound Proxy Patterns</a>; <a href="https://community.sap.com/t5/integration-blog-posts/event-enabling-sap-data-replication-framework-with-advanced-event-mesh-amp/ba-p/14156554" rel="noopener" target="_blank">SAP Community — DRF to AIF/AEM custom example</a>; <a href="/labs/enterprise-context/integrations/drf/">DRF configuration guide on this site</a>.</p>
</section>
<section class="research-canvas__inventory" id="aif-checks">
<header>
<p class="research-canvas__eyebrow">Verification / Troubleshooting</p>
<h2>Prove each hop before changing the configuration.</h2>
<p>Use a synthetic test message and record its message ID, external business key, timestamp, interface and expected business result. A missing email, missing AIF message and missing receiver document are different incidents.</p>
</header>
<div aria-label="AIF alert and event diagnostic checkpoints" class="aif-details"><section><h3>Interface not visible to a user</h3><dl><dt>First evidence to check</dt><dd><code>/AIF/RECIPIENTS</code>, recipient-interface rule, include-in-overview setting and authorizations</dd><dt>Next decision</dt><dd>Correct ownership before changing the message engine.</dd></dl></section><section><h3>Error exists, but no email arrived</h3><dl><dt>First evidence to check</dt><dd><code>/AIF/IFMON</code> notification mode and unconfirmed alert; then <code>SU01</code> email, <code>SOST</code> and <code>SCOT</code></dd><dt>Next decision</dt><dd>Separate alert suppression from mail-delivery failure.</dd></dl></section><section><h3>Classic workflow event did not start AIF</h3><dl><dt>First evidence to check</dt><dd><code>SWE2</code> linkage, <code>SWELS</code>/<code>SWEL</code> trace and <code>SM58</code></dd><dt>Next decision</dt><dd>Repair the event delivery before debugging AIF mappings.</dd></dl></section><section><h3>Consumed enterprise event absent from AIF</h3><dl><dt>First evidence to check</dt><dd>Event subscription, repository/registration/topic in Define Event Settings, payload and interface determination</dd><dt>Next decision</dt><dd>Determine whether the event reached the consumer at all.</dd></dl></section><section><h3>AIF succeeded, receiver did not</h3><dl><dt>First evidence to check</dt><dd>Proxy logical port, middleware/transport log and target business object</dd><dt>Next decision</dt><dd>Check receiver commit state before any replay.</dd></dl></section><section><h3>File upload creates duplicate orders</h3><dl><dt>First evidence to check</dt><dd>External request ID, BAPI success/commit sequence, idempotency or duplicate checks</dd><dt>Next decision</dt><dd>Prove whether a prior attempt committed before retrying.</dd></dl></section></div>
<h3>Practice case: monitored sales-order mass upload</h3>
<p><strong>Illustrative design, not a statement about an existing client system:</strong> a Fiori application accepts a file of sales orders, calls a custom ABAP function module, and that logic invokes a sales-order creation API/BAPI. AIF can be used to monitor the processing <em>if</em> the application actually registers the data and errors through a supported AIF runtime or enabler. Merely calling a BAPI and adding text to an application worklist does not prove that a complete AIF interface is configured.</p>
<p>Start with three synthetic rows: one valid order, one with a missing mapping, and one duplicate external request. Check that the valid order exists in SAP, the failed row is searchable in <code>/AIF/ERR</code>, the intended support recipient gets one actionable alert, and the duplicate cannot create a second order on retry. If any of those checks fail, locate the responsible layer before calling the design ready.</p>
</section>
</div>
