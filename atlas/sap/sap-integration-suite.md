---
layout: default
title: 'SAP Integration Suite: Cloud Integration, APIs and Events'
description: Choose between Cloud Integration, API Management, event capabilities
  and B2B tooling, and understand the runtime and migration boundaries.
permalink: /atlas/sap/sap-integration-suite/
atlas_section: sap
domain: SAP operations
subdomain: Integration middleware
concept_type: product
sap_area: Integration Suite
business_process: System integration
status: reviewed
verified: true
last_reviewed: '2026-12-10'
author: Dzmitryi Kharlanau
tags:
- sap-integration-suite
- middleware
- integration
related:
- /atlas/maps/sap-s4hana-landscape-map/
- /atlas/maps/sap-product-landscape-map/
- /atlas/maps/sap-integration-landscape-map/
- /atlas/maps/integration-architecture-map/
- /atlas/maps/event-driven-architecture-map/
- /atlas/maps/integration-monitoring-reliability-map/
- /atlas/sap/sap-btp/
- /atlas/sap/sap-s4hana/
- /atlas/sap/business-events/
- /atlas/sap/idoc/
- /atlas/concepts/sap-integration-architecture/
- /atlas/concepts/integration-pattern-decision-matrix/
- /atlas/concepts/sap-event-driven-architecture/
- /atlas/concepts/event-contracts/
- /atlas/concepts/idempotency/
robots: index,follow
sitemap: true
last_modified_at: '2026-12-29'
content_updated_at: '2026-12-29'
search_intent: What does SAP Integration Suite do and when should I use its capabilities?
level: 2
review_method: agent_editorial_review
expert_context:
  enabled: false
source_links:
- title: SAP Integration Suite feature scope
  url: https://help.sap.com/doc/e50e61e7b66c4b60ae5e88c00c01486a/CLOUD/en-US/FSD_IntegrationSuite.pdf
- title: What is API Composition?
  url: https://help.sap.com/docs/integration-suite/sap-integration-suite/what-is-graph
- title: Event Mesh bridge and subscription prerequisites
  url: https://help.sap.com/docs/integration-suite/sap-integration-suite/activating-event-mesh-bridge?locale=en-US
- title: Connectivity options and adapters
  url: https://help.sap.com/docs/integration-suite/sap-integration-suite/connectivity-options?q=Cloud+Integration
- title: Known limitations of Migration Assessment
  url: https://help.sap.com/docs/integration-suite/sap-integration-suite/known-limitations-of-migration-assessment?locale=en-US
- title: Migration Tooling
  url: https://help.sap.com/docs/SAP_INTEGRATION_SUITE/9519789d5664487f8b9cd89eba514477/what-is-migration-tooling
- title: SAP BTP Connectivity
  url: https://help.sap.com/docs/connectivity/sap-btp-connectivity-cf/e54cc8fbbb571014beb5caaf6aa31280.html
study_example:
  comparison: true
  anchor: customer-region-rejection
  name: Where did the customer region update stop?
  description: A partner submits a customer region change through SAP Integration Suite. In this example API Management checks
    the caller, Cloud Integration maps the region code and S/4HANA validates the customer update. The old region is still
    visible. Match the request reference to the first explicit rejection before changing a rule.
  citation: https://help.sap.com/docs/integration-suite/sap-integration-suite
  reference: SAP Integration Suite capability overview
  prompt: Which record explains the rejection?
  mode: trace
  stages: API|Mapping|S/4HANA
  cases:
  - label: Policy
    at: 0
    finding: The API policy refused the call.
    summary: Should the mapping team change anything?
    detail: The gateway recorded a denial before forwarding the request. Ask the API owner to compare the permitted operation
      with the one requested. The mapper never received this attempt.
  - label: Code lookup
    at: 1
    finding: The integration flow could not translate the region.
    summary: Which value needs checking?
    detail: The caller passed the API check. Compare the incoming country and region with the approved mapping for that pair.
      Check whether the source value is valid before adding a conversion.
  - label: Validation
    at: 2
    finding: The target application rejected the mapped value.
    summary: Does that prove the target rule is wrong?
    detail: Compare the actual mapped code with the country on the target record. An incorrect translation can produce a target
      rejection. After correction, verify the saved customer region.
  related_example: /atlas/concepts/integration-pattern-decision-matrix/#file-poll-deadline
  related_label: Test whether a scheduled transfer can meet the promised deadline
---
<nav class="breadcrumbs" aria-label="Breadcrumb">
  <ol>
    <li><a href="/">Home</a></li>
    <li><a href="/atlas/">Knowledge Atlas</a></li>
    <li><a href="/atlas/sap/">SAP</a></li>
    <li aria-current="page">SAP Integration Suite</li>
  </ol>
</nav>

<article class="section note-detail atlas-page">
  <header class="note-header">
    <p class="eyebrow">Atlas Product</p>
    <h1>SAP Integration Suite: Cloud Integration, APIs and events</h1>
    <p class="note-subtitle">SAP BTP integration capabilities for process integration, APIs, events, B2B exchange, and hybrid runtime needs.</p>
    <div class="atlas-pill-row">{% include atlas/status-badge.html %}</div>
  </header>

  <div class="note-body">
    <p>Worked example · <a href="#customer-region-rejection">Find where the region update stopped</a></p>
    <section>
    <h2 id="listen-contract-mediation-distribution-runtime">Listen: choose an integration capability for the business promise</h2>
    <p>The principle I would use when designing with SAP Integration Suite is to choose an integration capability for the business interaction we need, and then decide where that capability runs. Those are two separate decisions. We cannot choose a message processor, an API gateway, an event broker and a private runtime as though they were four alternative names for the same thing.</p>
    <p>Imagine a manufacturer selling spare parts. A distributor uses a portal to submit an order and asks for an immediate answer. A warehouse needs to react when the order has been accepted. A reporting application should receive the same business event without making the order slower. Another trading partner sends purchase orders in an agreed electronic document format. The company also has an older SAP system inside a private network. Which part of Integration Suite should we use? The answer depends on what each interaction is supposed to accomplish.</p>
    <h3>Start with the promise to the consumer</h3>
    <p>The portal first needs to communicate with a service that can accept an order. An application programming interface, or API, is the contract that explains how a consumer can request an operation or obtain information. It defines the request, response, relevant data and error behaviour. The SAP application that owns order creation still has to validate the customer, product, order quantities and business rules. Neither the network endpoint nor an integration platform automatically owns that business operation.</p>
    <p>If the portal can call a supported S/4HANA API directly through an existing secure internal connection, that may be enough. But suppose the organisation wants several external applications to use a stable interface with a controlled access policy, an agreed traffic limit and a consistent endpoint lifecycle. API Management becomes a useful capability at this boundary. It can regulate access and traffic, manage API products and consumers, and provide the relevant gateway monitoring. We should still enforce business authorisation in the service that owns the operation, rather than assuming successful authentication at the gateway authorises any order for any customer.</p>
    <p>A gateway is like the reception desk of a building. It checks that someone has permission to enter the appropriate area and helps direct the request. It does not automatically decide whether the person is entitled to perform every operation in that area. If a distributor is authorised to submit orders only for its own account, the application must still establish the scope of the requested order. This is one reason why I would test a permitted customer and a forbidden customer separately.</p>
    <p>The API might need to expose a simplified view of business objects or compose data from multiple sources. SAP documents API-centric integration and API Composition, including the use of connected business data for queries through supported interfaces. This is different from simply placing traffic policies around an existing service. Some integration logic can be defined in supported API artifacts; more involved message or process integration may need a separate flow. Before designing, check the current capability and runtime scope instead of assuming every API task needs a separate middleware component.</p>
    <h3>Decide where message processing belongs</h3>
    <p>Now imagine the distributor submits its own order structure. Its product code must be mapped to the ERP product, its account identifier has to be translated to the appropriate business partner and the requested quantities need an agreed unit of measure. The ERP contract expects a different representation. This is the kind of task for which Cloud Integration is often appropriate.</p>
    <p>An integration flow, frequently called an iFlow, describes message reception, processing and delivery. A sender adapter accepts information through a supported protocol. Steps can validate, transform or route that information, and a receiver adapter communicates with the next system. The flow runs in an integration runtime. It may also call a reference service or split a message when the agreed processing contract requires that behaviour. The selected adapter, transformation and runtime must support the actual scenario.</p>
    <p>I would define the inbound contract for the distributor and the outbound contract for ERP before building the mapping. If the incoming request contains a product code we cannot identify, we should not replace it with an arbitrary default just to keep the flow green. Return a clear rejection or route the unresolved item to the authorised worklist, depending on the agreed request model. If one party sends a quantity of four boxes, we must not silently turn it into four pieces. Validate the agreed conversion and record the relevant mapping version.</p>
    <p>The portal may need both a governed API and a message flow. The first provides the controlled consumer-facing boundary; the second handles the transformation and transport for the ERP request. A flow alone might be sufficient for a smaller private exchange without a separate consumer API lifecycle. A direct provider API may be simpler when the request already matches the provider contract. Avoid building a gateway, flow and broker for every interface just because they are available. Each extra component adds an additional failure point, deployment lifecycle and operating responsibility.</p>
    <p>An important part of that responsibility is deciding when the consumer can receive a success response. If the portal tells a distributor that an order was accepted, does that mean ERP generated the order, or does it mean that we have durably received a request for later processing? Both are valid designs under different contracts, but they are not the same response. If we accept work asynchronously, we need to return a reference that the distributor can use to obtain its eventual business result. A fast acknowledgement is not proof that the order exists in SAP.</p>
    <h3>Separate accepted business events from commands</h3>
    <p>Once ERP has accepted the order, the warehouse and reporting application need to react. We could have the original portal request wait while separate calls are made to both recipients. That would couple the distributor&#x27;s order experience to applications that do not necessarily need to finish before the customer receives an answer. The reporting system might be unavailable for maintenance. We do not want its temporary outage to prevent the company from accepting orders.</p>
    <p>A business event records that something relevant has taken place. In our case, an order has been accepted in the authoritative system. An event broker allows interested consumers to receive notifications through the appropriate subscriptions without requiring the producer to call each consumer directly. SAP Integration Suite has event capabilities, including Event Mesh and advanced event mesh under the applicable subscription or service plan. Examine the documented capability, availability and limits for the chosen landscape.</p>
    <p>The warehouse may use the event to start preparing an allocation process; reporting may use it to update its view of accepted orders. Neither consumer should interpret the event as permission to create the original sales order again. An event tells them about an observation or fact, while a command represents a request to perform an operation. A command can be sent asynchronously too. The choice of synchronous or asynchronous exchange does not by itself define the business meaning.</p>
    <p>I would give the event a stable identity and include the relevant authoritative document reference, type and version. If event data is insufficient for the consumer&#x27;s work, it can obtain permitted current information using the agreed contract. The source must use a reliable mechanism that connects the committed business change to event publication. In a custom system, a transactional outbox can help connect those two responsibilities. In standard SAP, investigate the supported business event and change mechanisms for the relevant object and edition rather than assuming an arbitrary outbox can be inserted into standard transactions.</p>
    <p>Consumers must handle retries, duplicates and out-of-order delivery according to their business needs. Suppose the warehouse receives an accepted-order event twice because its acknowledgement was lost. It should not reserve the goods twice. The receiving application needs an operation-specific identity and a durable way to apply the business effect once according to its contract. The broker can help deliver the event, but successful publishing does not prove every subscriber applied its business action. We need separate processing evidence and a recovery policy for each consumer.</p>
    <h3>Understand partner-specific exchange and runtime selection</h3>
    <p>Our other trading partner sends purchase orders using an agreed electronic document format. This is a business-to-business integration, usually called B2B. The challenge is not necessarily that the format is different. The partner has its own identifiers, supported message version, communication agreement, acknowledgement rules and perhaps certificate lifecycle. These requirements must be managed as the number of partners grows.</p>
    <p>SAP documents Integration Advisor artifacts such as Message Implementation Guidelines and Mapping Guidelines. These help represent the relevant message structures and mapping decisions. Trading Partner Management supports the partner-specific profiles and agreements that govern exchanges. The integration flow still receives, transforms, routes and monitors the runtime messages as appropriate. I would not create a completely isolated custom implementation for every partner if a shared runtime flow with clear partner-specific contracts can satisfy the need. But I would not combine unrelated agreements so aggressively that a mapping change for one partner unexpectedly changes commercial data for another.</p>
    <p>Now return to the old SAP application in the private network. We have to distinguish connectivity from execution. SAP Cloud Connector supports controlled connectivity between services on BTP and selected private-network resources. It does not mean the cloud integration logic now runs inside the customer&#x27;s data centre. If the processing itself must remain in the private landscape because of an approved latency, data-handling or operational requirement, investigate Edge Integration Cell. SAP documents it as an optional hybrid runtime for supported integration scenarios in a customer-managed Kubernetes environment, with cloud-based design and monitoring. This is not the same as choosing another network proxy.</p>
    <p>A Kubernetes environment provides a way to run and manage containerised workloads. It also introduces responsibilities for operating the underlying cluster, networking, storage, recovery and supported versions. If the organisation has no such operating capability, the private runtime may be a much larger investment than a controlled cloud connection. Verify the exact supported adapters, artifacts, service plan, deployment topology and what information still reaches the cloud management or monitoring plane. Do not claim that every byte remains inside the private environment simply because the message flow executes there.</p>
    <p>This distinction also helps when modernising an SAP Process Integration or Process Orchestration landscape. SAP provides Migration Assessment and Migration Tooling for supported scenarios. They can help identify and convert suitable integration artifacts. A conversion tool cannot decide whether a legacy interface should become an API, a durable event flow or a partner-specific exchange. Nor can it establish that custom adapters, process dependencies, retry behaviour and operational responsibilities will work unchanged. I would inventory the existing contracts first, classify the interfaces by business promise and supported migration scope, and verify the redesigned behaviour through controlled comparisons.</p>
    <h3>Make the architecture observable before release</h3>
    <p>Before deploying the distributor example, define what constitutes success at every boundary. For the API, we can observe a request being authorised, forwarded and answered. For the mapping flow, we can observe validation, transformation and receipt at the next interface. For ERP, we need the actual accepted or rejected order result. For the warehouse and reporting consumers, we need evidence that each processed the intended committed event. A green API proxy or integration flow is useful, but it does not replace the business result.</p>
    <p>For a first test, I would send one valid order and record the operation identifier across the relevant systems. Then send a request from a distributor for a customer outside its approved scope, a request with an unknown product code, and a repeat of an accepted operation after a lost response. Pause the reporting consumer and check that the agreed order acceptance process is not blocked by that consumer. Restore reporting and prove it catches up under the selected recovery policy. If a private runtime is proposed, test the deployment, connectivity, permissions, runtime recovery and supported management dependencies in the actual environment.</p>
    <p>Keep the evidence separate for each decision. A direct service with a stable business contract might be the simplest solution. A mapping flow may be justified by real format differences. A gateway may be justified by a governed consumer relationship. A broker may be justified by independent subscribers. A private runtime may be required by approved processing constraints. These are reasons to introduce components, not reasons to introduce as many components as possible.</p>
    <p>The memory cue is contract, mediation, distribution and runtime. First establish what the parties promise to each other. Then determine whether we need to govern the API, mediate messages, distribute business facts or manage partner agreements. Finally choose where the supported components run and who owns their recovery. If you can explain the distributor&#x27;s order from request through committed business result and subsequent consumers, you understand much more than a menu of SAP products.</p>
    </section>

    <section>
    <h2 id="after-listening-integration-boundaries">After listening: compare the interaction boundaries</h2>
    <p>Write down four distinct interactions for the spare-parts manufacturer: a governed order API, a message requiring mapping, the accepted order event with independent subscribers, and a partner-specific agreement. Decide whether private processing is mandatory, or controlled connectivity is sufficient. The following Python 3 exercise expresses a simplified requirement-to-capability choice. It is not a sizing or licensing calculator and does not assert that every capability is available in a tenant. Save it as <code>integration_boundaries.py</code> and run <code>python3 integration_boundaries.py</code>.</p>
    <pre><code class="language-python">from dataclasses import dataclass, replace

@dataclass(frozen=True)
class Interaction:
    governed_api: bool = False
    mapping_needed: bool = False
    independent_subscribers: bool = False
    partner_agreements: bool = False
    private_processing_required: bool = False

def design(req):
    capabilities = {&quot;provider contract&quot;}
    if req.governed_api:
        capabilities.add(&quot;API Management&quot;)
    if req.mapping_needed:
        capabilities.add(&quot;message mediation&quot;)
    if req.independent_subscribers:
        capabilities.add(&quot;event broker&quot;)
    if req.partner_agreements:
        capabilities.add(&quot;partner management&quot;)
    return capabilities, (&quot;evaluate private runtime&quot; if req.private_processing_required
                          else &quot;evaluate managed runtime&quot;)

def result(response_contract, durable_receipt, committed):
    if response_contract == &quot;confirmed&quot;:
        return &quot;confirmed&quot; if committed else &quot;not confirmed&quot;
    if response_contract == &quot;receipt&quot;:
        return &quot;confirmed&quot; if committed else (&quot;pending&quot; if durable_receipt else &quot;not accepted&quot;)
    raise ValueError(&quot;unrecognised contract&quot;)

def admit(caller_accounts, target_account, gateway_auth):
    return gateway_auth and target_account in caller_accounts

class Consumer:
    # In-memory fixture only; not durable, concurrent or atomic with a real effect.
    def __init__(self):
        self.applied = {}
    def accept(self, source, event_id, payload):
        k = (source, event_id)
        if k in self.applied:
            return &quot;repeat&quot; if self.applied[k] == payload else &quot;conflict&quot;
        self.applied[k] = payload
        return &quot;applied&quot;

direct = Interaction()
assert design(direct) == ({&quot;provider contract&quot;}, &quot;evaluate managed runtime&quot;)
assert design(replace(direct, governed_api=True))[0] == {&quot;provider contract&quot;, &quot;API Management&quot;}
assert design(replace(direct, mapping_needed=True))[0] == {&quot;provider contract&quot;, &quot;message mediation&quot;}
assert design(Interaction(True, True))[0] == {&quot;provider contract&quot;, &quot;API Management&quot;, &quot;message mediation&quot;}
assert design(replace(direct, independent_subscribers=True))[0] == {&quot;provider contract&quot;, &quot;event broker&quot;}
assert design(replace(direct, partner_agreements=True))[0] == {&quot;provider contract&quot;, &quot;partner management&quot;}
assert design(replace(direct, private_processing_required=True)) == (
    {&quot;provider contract&quot;}, &quot;evaluate private runtime&quot;)
assert &quot;event broker&quot; not in design(Interaction(True, True, False, True))[0]
assert result(&quot;confirmed&quot;, True, False) == &quot;not confirmed&quot;
assert result(&quot;confirmed&quot;, True, True) == &quot;confirmed&quot;
assert result(&quot;receipt&quot;, True, False) == &quot;pending&quot;
assert result(&quot;receipt&quot;, False, False) == &quot;not accepted&quot;
assert result(&quot;receipt&quot;, True, True) == &quot;confirmed&quot;
assert admit({&quot;C100&quot;}, &quot;C100&quot;, True)
assert not admit({&quot;C100&quot;}, &quot;C200&quot;, True)
assert not admit({&quot;C100&quot;}, &quot;C100&quot;, False)
warehouse, reporting = Consumer(), Consumer()
assert warehouse.accept(&quot;ERP&quot;, &quot;E1&quot;, (&quot;order-1&quot;, 1)) == &quot;applied&quot;
assert warehouse.accept(&quot;ERP&quot;, &quot;E1&quot;, (&quot;order-1&quot;, 1)) == &quot;repeat&quot;
assert warehouse.accept(&quot;ERP&quot;, &quot;E1&quot;, (&quot;order-1&quot;, 2)) == &quot;conflict&quot;
assert warehouse.accept(&quot;other-ERP&quot;, &quot;E1&quot;, (&quot;order-2&quot;, 1)) == &quot;applied&quot;
assert len(reporting.applied) == 0
assert reporting.accept(&quot;ERP&quot;, &quot;E1&quot;, (&quot;order-1&quot;, 1)) == &quot;applied&quot;
assert len(warehouse.applied) == 2 and len(reporting.applied) == 1
print(&quot;23 illustrative integration boundary checks passed&quot;)
</code></pre>
    <p>Expected: 23 illustrative integration boundary checks passed. A provider contract alone can be sufficient; a governed API, mediation, event exchange and partner agreements are separate requirements that may coexist. Private processing changes runtime evaluation, not the business capabilities automatically. A durable receipt is not a confirmed order. The application checks the permitted account, and repeat event delivery does not create another effect in this in-memory fixture. Actual security, durable atomic processing, SAP deployment, subscriber recovery and runtime availability require real integration tests. No SAP services were called.</p>
    <h3>Product reference points</h3>
    <ul>
      <li><a href="https://help.sap.com/docs/integration-suite/isuite-integrations-and-apis/centralized-developer-hub-38422de917ee40e1a47df0b368def295-1188">SAP Help: Build Your Integrations and APIs</a> — flow and API-centric capabilities.</li>
      <li><a href="https://help.sap.com/docs/integration-suite/sap-integration-suite/runtimes">SAP Help: Deployment Options and Runtimes</a> and <a href="https://help.sap.com/docs/integration-suite/sap-integration-suite/supported-features-and-limitations-of-edge-integration-cell">Edge Integration Cell Runtime Scope</a> — supported private execution limits.</li>
      <li><a href="https://help.sap.com/docs/integration-suite/sap-integration-suite/trading-partner-management?locale=en">SAP Help: Trading Partner Management</a> — agreements and runtime exchange.</li>
    </ul>
    </section>

    <p>SAP Integration Suite brings several integration capabilities together on SAP BTP. A single customer update can pass through an API policy, a message transformation and an application check. To diagnose it, identify the decision each component made and the evidence it kept.</p>

    <p>For a different requirement, the design may need asynchronous event distribution, a partner agreement or private processing. Describe the interaction before choosing the runtime. Integration Advisor and Trading Partner Management support B2B work, while connectivity and runtime choices determine where and how the exchange can run.</p>

    <h2>Which capability fits the task?</h2>
    <p>In a customer-data integration example, a CRM update needs a field mapping before S/4HANA receives it. Cloud Integration can run that message flow. If a partner application also needs a governed endpoint, API Management can apply access and traffic policies to an API; it does not replace the message mapping or the target system’s business validation. The two capabilities can be used together when the requirements call for both.</p>

{% include study-comparison.html %}

    <h2>Cloud Integration processes message flows</h2>
    <p>Cloud Integration is the message-processing capability. An integration flow receives a message through a sender adapter, applies steps such as routing, mapping, transformation, or calls to other systems, and sends the result through one or more receiver adapters. SAP provides adapters for SAP and non-SAP protocols and applications, while message monitoring records how deployed flows behave at runtime.</p>

    <p>For runtime investigation, see <a href="/atlas/sap/integration-monitoring/">Cloud Integration monitoring and correlation</a>.</p>

    <p>The integration flow can decouple systems technically, but it does not remove the business contract between them. We still need to know which system owns each field, which identifier makes a message unique, whether the exchange is synchronous or asynchronous, what a retry is allowed to repeat, and how a failed message is reconciled with the business object.</p>

    <h2>API Management governs a consumer-facing API</h2>
    <p>API Management addresses a different boundary. It can place a managed API in front of an existing backend service or integration endpoint and apply policies for concerns such as authentication, authorization, traffic control, monitoring, and selected transformations. API products, subscriptions, analytics, and Developer Hub capabilities support the producer-consumer lifecycle around that endpoint.</p>

    <p>This does not move the business operation into the gateway. A proxy can authenticate a caller and control traffic before forwarding the request, while the provider still owns the business semantics and the authorization required to execute the operation. Keeping that boundary clear makes it much easier to understand whether a failure belongs to the consumer, API policy, connectivity, integration logic, or backend application.</p>

    <p>When an AI client needs to use an SAP API, see <a href="/agent-tools/integration/">MCP for SAP Integration and OData</a> for the authorization and operation boundaries.</p>

    <p><strong>API Composition</strong> is a capability of API Management. It exposes a semantically connected business data graph that clients can query using OData V4 or GraphQL. That data-access model has a different purpose from placing policies around an existing provider API.</p>

    <h2>Events change the interaction model</h2>
    <p>For event-driven integration, SAP offers the Event Mesh capability and SAP Integration Suite, advanced event mesh. The latter requires its own subscription; availability depends on the service plan. Here a producer publishes an event and consumers react through brokered subscriptions instead of holding a synchronous request open for a response. This is useful when several consumers should react independently or when the producer should not know every downstream process.</p>

    <p>The broker does not define the business meaning of the event for us. Event name, payload, versioning, delivery expectations, duplicate handling, ordering requirements, and consumer recovery still need explicit design. Those details matter more than whether the initial event left the source system successfully.</p>

    <h2>B2B integration has partner-specific design objects</h2>
    <p>B2B integration adds another layer of variability because the same business transaction can use different message standards, mappings, identifiers, certificates, and communication agreements for different partners. Integration Advisor supports interface and mapping design with artifacts such as Message Implementation Guidelines and Mapping Guidelines. Trading Partner Management keeps partner profiles and agreements that describe how a company exchanges B2B messages with each partner.</p>

    <p>These capabilities complement Cloud Integration rather than replace it. The design-time artifacts and partner agreements help define the exchange; runtime integration content still has to receive, transform, route, send, and monitor the actual messages. This separation is important when troubleshooting: a mapping defect, an expired partner certificate, and a failed runtime delivery are three different problems even if they affect the same purchase order or invoice.</p>

    <h2>Specialized capabilities should stay specialized</h2>
    <p>Open Connectors provides prebuilt connectivity to supported non-SAP cloud applications. Data Space Integration is for offering, consuming, and maintaining assets in a data space. Prepackaged integration content can accelerate common scenarios. These capabilities can reduce implementation effort, but they do not remove the need to understand data ownership, security, retries, monitoring, or release dependencies in the target landscape.</p>

    <p>The same rule applies to prebuilt integration packages: they are implementation assets, not proof that the local architecture is correct. Before adopting one, we still need to understand its message contract, dependencies, extension points, operational model, and what happens when either endpoint changes.</p>

    <h2>Cloud and edge are runtime choices</h2>
    <p>In the standard deployment model, integration content runs in SAP-managed cloud runtimes on SAP BTP. SAP also provides <strong>Edge Integration Cell</strong> as a hybrid runtime for supported integration flows and API artifacts in a customer-managed private landscape. SAP documents the model as cloud-based design and monitoring with execution in the customer's Kubernetes environment.</p>

    <p>That is different from SAP Cloud Connector. <a href="/atlas/sap/cloud-connector/">Cloud Connector</a> provides controlled connectivity from SAP BTP services to resources in a private network; it is not a private Integration Suite runtime. A standard cloud integration may use Cloud Connector for supported on-premise communication, while an Edge Integration Cell actually executes supported integration content inside the private landscape. The runtime choice therefore changes the operational boundary, not just the network route.</p>

    <h2>PI/PO migration is an assessment and redesign exercise</h2>
    <p>SAP provides Migration Assessment to analyze supported SAP Process Integration and SAP Process Orchestration scenarios, and Migration Tooling can convert supported objects through pattern-based migration into Integration Suite artifacts. Neither capability means that an entire PI/PO estate can be renamed and moved unchanged.</p>

    <p>SAP documents assessment limits: custom adapter code and settings are not analyzed in detail, and BPM process internals and cross-interface dependencies require additional analysis. A sensible modernization therefore separates interfaces that can be migrated with limited change from interfaces that should be redesigned around APIs, events, B2B capabilities, or a different runtime model.</p>

    <h2>Source references</h2>
    <ul>
      <li>SAP Help Portal — <a href="https://help.sap.com/docs/integration-suite/sap-integration-suite/activating-event-mesh-bridge?locale=en-US">Event Mesh Bridge Prerequisites</a>.</li>
      <li>SAP Help Portal — <a href="https://help.sap.com/doc/e50e61e7b66c4b60ae5e88c00c01486a/CLOUD/en-US/FSD_IntegrationSuite.pdf">Integration Suite Feature Scope</a>.</li>
      <li>SAP Help Portal — <a href="https://help.sap.com/docs/integration-suite/sap-integration-suite/what-is-graph">What Is API Composition?</a> and <a href="https://help.sap.com/docs/integration-suite/sap-integration-suite/connectivity-options?q=Cloud+Integration">Connectivity Options</a>.</li>
      <li>SAP Help Portal — <a href="https://help.sap.com/docs/integration-suite/sap-integration-suite/known-limitations-of-migration-assessment?locale=en-US">Known Limitations of Migration Assessment</a> and <a href="https://help.sap.com/docs/SAP_INTEGRATION_SUITE/9519789d5664487f8b9cd89eba514477/what-is-migration-tooling">What Is Migration Tooling?</a>.</li>
      <li>SAP Help Portal — <a href="https://help.sap.com/docs/connectivity/sap-btp-connectivity-cf/e54cc8fbbb571014beb5caaf6aa31280.html">SAP BTP Connectivity</a>.</li>
      <li>SAP Help Portal — <a href="https://help.sap.com/docs/integration-suite/sap-integration-suite">SAP Integration Suite documentation and current capability scope</a>.</li>
      <li>SAP Help Portal — <a href="https://help.sap.com/docs/integration-suite/sap-integration-suite/runtimes">Deployment Options and Runtimes</a>.</li>
      <li>SAP Help Portal — <a href="https://help.sap.com/docs/integration-suite/sap-integration-suite/graph-odata-v4-api">API Composition OData V4 API</a>.</li>
      <li>SAP Help Portal — <a href="https://help.sap.com/docs/integration-suite/sap-integration-suite/what-is-migration-tooling">Migration Tooling</a>.</li>
      <li>SAP Help Portal — <a href="https://help.sap.com/docs/connectivity/sap-btp-connectivity-cf">SAP BTP Connectivity documentation</a>.</li>
    </ul>

    <h2>Verification limitations</h2>
    <p>An AI agent reviewed the claims against the linked SAP documentation on 10 December 2026. The customer-data and spare-parts examples are design scenarios; no live SAP system was tested. The December 25 extension checked the cited product boundaries against current SAP documentation and ran only the local illustrative exercise. SAP changes Integration Suite capabilities, service plans, regional availability, quotas, runtime profiles, and feature scope over time. Verify the exact service plan and runtime used in the target landscape before turning these architectural boundaries into a detailed solution design.</p>
    <h2>Update log</h2>
    <ul><li><time datetime="2026-12-25">25 December 2026</time>: added a spoken walkthrough for integration capability and runtime selection, with 23 locally executed illustrative checks.</li></ul>
  </div>

  <aside class="atlas-meta-panel atlas-record">
    <details class="atlas-record-info"><summary>Article details</summary>
    <dl>
      <div><dt>Process</dt><dd>System integration</dd></div>
      <div><dt>SAP area</dt><dd>Integration Suite</dd></div>
    </dl>
    </details>
  </aside>

  <section class="atlas-related">
    <h2>Related pages</h2>
    <ul>
      <li><a href="/atlas/maps/sap-integration-landscape-map/">SAP Integration Landscape Map</a></li>
      <li><a href="/atlas/sap/sap-btp/">SAP BTP</a></li>
      <li><a href="/atlas/sap/business-events/">Business Events</a></li>
      <li><a href="/atlas/sap/idoc/">IDoc</a></li>
    </ul>
  </section>

  <p>For how notifications travel from an SAP object change to consumers, see <a href="/atlas/sap/business-events/">SAP business events</a>. For event payload, ownership and compatibility decisions, see <a href="/atlas/concepts/event-contracts/">event contracts for SAP integrations</a>.</p>

  {% include atlas/author-block.html %}
  {% include atlas/disclaimer.html %}
</article>
