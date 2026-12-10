---
layout: default
title: Who owns an SAP integration incident?
description: Assign an incident coordinator and technical owners when an IDoc or API crosses SAP, middleware and
  an external system.
permalink: /scenarios/idoc-api-integration-failures-ownership/
scenario_cluster: Integration & Monitoring Pain
domain: SAP AMS
subdomain: Integration error handling
concept_type: business scenario
sap_area: IDoc / AIF / API / middleware
business_process: Integration operations
status: reviewed
verified: true
last_reviewed: '2026-12-10'
author: Dzmitryi Kharlanau
tags:
- integration
- idoc
- middleware
- diagnostics
robots: index,follow
sitemap: true
search_intent: Who should coordinate an SAP integration incident involving several teams, and what evidence should
  each handoff contain?
review_method: agent_editorial_review
expert_context:
  enabled: false
last_modified_at: '2026-12-10'
content_updated_at: '2026-12-10'
source_links:
- title: SAP message processing identifiers
  url: https://help.sap.com/docs/integration-suite/sap-integration-suite/using-ids-to-filter-messages
- title: SAP Cloud Integration message status
  url: https://help.sap.com/docs/cloud-integration/sap-cloud-integration/message-status
- title: SAP IDoc troubleshooting example
  url: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/9c4986bda35f4840ae438960ffbef64d/a3efc4219e234f38a98ce23064bdbdf9.html
---
<nav class="breadcrumbs" aria-label="Breadcrumb"><ol><li><a href="/">Home</a></li><li><a href="/scenarios/">Scenarios</a></li><li aria-current="page">Who owns an SAP integration incident?</li></ol></nav>
<article class="section note-detail atlas-page"><header class="note-header"><p class="eyebrow">SAP integration operations</p><h1>Who owns an SAP integration incident?</h1><p class="note-subtitle">Assign an incident coordinator and technical owners when an IDoc or API crosses SAP, middleware and an external system.</p><div class="atlas-pill-row">{% include atlas/status-badge.html %}</div></header>
<div class="note-body"><p>When an SAP order is missing, a business process can be delayed while the sender, integration team and SAP application team each hold part of the evidence. Give one person responsibility for coordinating the incident from the first report to a verified business outcome. That coordinator does not need to own every component.</p>
<h2>An ownership approach to the evidence</h2>
<ul><li><strong>Incident coordinator.</strong> Maintains the timeline, agrees the next handoff, tracks impact and ensures that the business result is checked.</li><li><strong>Sender owner.</strong> Establishes what was sent, to which endpoint or partner, under which reference and at what time.</li><li><strong>Integration runtime owner.</strong> Traces the route, mapping, target branch, runtime response and relevant correlation identifiers.</li><li><strong>Receiver application owner.</strong> Checks the received message and business object, including validation and posting state.</li><li><strong>Business or data owner.</strong> Confirms the intended result and decides how to correct an invalid business value when necessary.</li></ul>
<p>One team can hold several roles. The split depends on the organization and the interface. Do not infer fault from a team name or a single green monitor.</p>
<h2>A synthetic handoff</h2>
<p>A supplier sends an order change. The sender records a successful handoff and the integration runtime shows a completed flow, but the SAP order still shows the old quantity. The coordinator asks the integration owner for the exact receiver branch and the message reference, then asks the SAP application owner to search the corresponding inbound record and order change. The sender supplies the original reference and intended quantity.</p>
<p>To distinguish the cause, if the matching inbound IDoc is in status 51, inspect the application message and involve the owner of the rejected value or rule. If the matching IDoc is absent, first check the receiver system, client and search criteria, then investigate the preceding handoff. These observations do not establish that every completed middleware flow has reached its intended business receiver.</p>
<h2>Define the incident handoff</h2>
<ol><li>State the business impact and affected reference without copying unnecessary sensitive payload data.</li><li>List the route and identifiers at each checkpoint, including which identifiers were mapped or unavailable.</li><li>Separate verified facts from an untested hypothesis. Record the exact time window and time zone.</li><li>Name the next team, the question it can answer, and when the coordinator will review the result.</li><li>Before any resend, establish the receiver outcome and use the <a href="/atlas/diagnostics/sap-integration-error-handling-diagnostics/">retry decision guide</a> to check duplicate and ordering risks.</li></ol>
<h2>Close on the business outcome</h2>
<p>Link the original message to the recovery record, then confirm the intended order state with the responsible application or business owner. A cleared queue or successful retry is a useful technical signal, but the coordinator should verify the result the business needed. For the practical boundary checks, see <a href="/atlas/diagnostics/sap-middleware-ownership-diagnostics/">find the failed handoff</a>.</p><h2>Sources</h2><ul><li><a href="https://help.sap.com/docs/integration-suite/sap-integration-suite/using-ids-to-filter-messages">SAP message processing identifiers</a></li><li><a href="https://help.sap.com/docs/cloud-integration/sap-cloud-integration/message-status">SAP Cloud Integration message status</a></li><li><a href="https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/9c4986bda35f4840ae438960ffbef64d/a3efc4219e234f38a98ce23064bdbdf9.html">SAP IDoc troubleshooting example</a></li></ul>
<p>An AI agent reviewed the technical claims against the linked SAP documentation on 10 December 2026. The examples are synthetic and no live SAP system was tested. Monitor selection and recovery behavior depend on the configured interface and release.</p></div></article>
{% include atlas/author-block.html %}
{% include atlas/disclaimer.html %}
