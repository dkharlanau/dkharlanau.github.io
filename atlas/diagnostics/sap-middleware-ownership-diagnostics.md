---
layout: default
title: 'SAP middleware incident: find the failed handoff'
description: Trace a missing SAP business document across sender, middleware and receiver. Match the evidence and
  assign the next check to the right owner.
permalink: /atlas/diagnostics/sap-middleware-ownership-diagnostics/
atlas_section: diagnostics
domain: SAP AMS
subdomain: Integration ownership
concept_type: diagnostic guide
sap_area: SAP integration
business_process: Cross-system integration
status: reviewed
verified: true
last_reviewed: '2026-12-10'
author: Dzmitryi Kharlanau
tags:
- sap-ams
- integration
- middleware
- ownership
- diagnostics
robots: index,follow
sitemap: true
search_intent: How can I find which system or handoff failed when an SAP integration message is missing?
review_method: agent_editorial_review
expert_context:
  enabled: false
last_modified_at: '2026-12-10'
content_updated_at: '2026-12-10'
source_links:
- title: SAP sender and receiver IDoc numbers
  url: https://help.sap.com/docs/SUPPORT_CONTENT/sewm/3900061692.html
- title: SAP message processing log identifiers
  url: https://help.sap.com/docs/integration-suite/sap-integration-suite/using-ids-to-filter-messages
- title: SAP outbound IDoc status records
  url: https://help.sap.com/docs/SUPPORT_CONTENT/abapconn/3354079753.html
- title: SAP IDoc integration troubleshooting
  url: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/9c4986bda35f4840ae438960ffbef64d/a3efc4219e234f38a98ce23064bdbdf9.html
level: 2
---
<nav class="breadcrumbs" aria-label="Breadcrumb"><ol><li><a href="/">Home</a></li><li><a href="/atlas/">Knowledge Atlas</a></li><li><a href="/atlas/diagnostics/">Diagnostics</a></li><li aria-current="page">SAP middleware incident: find the failed handoff</li></ol></nav>
<article class="section note-detail atlas-page"><header class="note-header"><p class="eyebrow">SAP integration operations</p><h1>SAP middleware incident: find the failed handoff</h1><p class="note-subtitle">Trace a missing SAP business document across sender, middleware and receiver. Match the evidence and assign the next check to the right owner.</p><div class="atlas-pill-row">{% include atlas/status-badge.html %}</div></header>
<div class="note-body"><p>Start with the last handoff you can prove for one business transaction. A sender's success message, a middleware processing record, and a posted SAP document describe different checkpoints. Each team can report a correct local result while the overall transaction remains incomplete.</p>
<h2>Build a shared timeline</h2>
<p>Record the business reference, sender and receiver systems, message direction, timestamp and time zone. Add the identifiers used at each hop. In SAP Cloud Integration, a message processing log ID identifies a particular log, while a correlation ID can connect related logs. The propagation and availability of those IDs depend on the actual flow. An IDoc number can differ between sender and receiver, so agree on the mapping instead of assuming identical numbers.</p>
<ol><li><strong>Sender.</strong> Did the source create the intended message for the intended receiver? Capture the original identifier, destination and recorded response.</li><li><strong>Integration runtime.</strong> Find the same business transaction using the identifiers available for that flow. Check which receiver branch was called and what the recorded status covers. A completed archive branch does not prove that another branch reached the business receiver.</li><li><strong>Receiver transport.</strong> Search the receiver's appropriate monitor using the actual interface type and selection window. An empty search is evidence about that search, so verify the system, client, filters and retention before concluding that nothing arrived.</li><li><strong>Receiver application.</strong> Check the business object and its state. A transport record or acknowledgement can precede business validation and posting.</li></ol>
<h2>Two different interpretations of status 03</h2>
<p>For example, in a synthetic SAP-to-SAP IDoc flow, the sending system reports status 03 and the order is missing at the receiver. SAP describes 03 as data passed to the outbound port. It does not establish that the target created the order. If the route uses transactional RFC and the receiving IDoc is absent, inspect the sender's SM58 record and destination before assigning a technical investigation. SAP documents logon problems as one possible cause, not the only cause.</p>
<p>If the receiving system instead contains the matching IDoc in status 64, the boundary has moved. The IDoc is present and ready for application processing. Compare its processing mode and relevant background selection with the actual record. Use the <a href="/atlas/diagnostics/sap-idoc-status-diagnostics/">IDoc status guide</a> for status-specific checks.</p>
<h2>Make the handoff actionable</h2>
<p>Send the next team a small evidence pack: business reference, time window, system and client, each known message ID, last confirmed checkpoint, missing evidence, and the next check requested. Name an incident coordinator separately from the team investigating the suspected layer. A receiver-side validation error may need the data owner and the application team together.</p>
<p>If a timeout leaves the receiver outcome uncertain, check for an existing business object before resending. Use the <a href="/atlas/diagnostics/sap-integration-error-handling-diagnostics/">retry decision guide</a> to assess duplicate and ordering risks. For monitor selection across interface types, start with the <a href="/atlas/diagnostics/sap-integration-diagnostics-hub/">integration diagnostics hub</a>.</p><h2>Sources</h2><ul><li><a href="https://help.sap.com/docs/SUPPORT_CONTENT/sewm/3900061692.html">SAP sender and receiver IDoc numbers</a></li><li><a href="https://help.sap.com/docs/integration-suite/sap-integration-suite/using-ids-to-filter-messages">SAP message processing log identifiers</a></li><li><a href="https://help.sap.com/docs/SUPPORT_CONTENT/abapconn/3354079753.html">SAP outbound IDoc status records</a></li><li><a href="https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/9c4986bda35f4840ae438960ffbef64d/a3efc4219e234f38a98ce23064bdbdf9.html">SAP IDoc integration troubleshooting</a></li></ul>
<p>An AI agent reviewed the technical claims against the linked SAP documentation on 10 December 2026. The examples are synthetic and no live SAP system was tested. Monitor selection and recovery behavior depend on the configured interface and release.</p></div></article>
{% include atlas/author-block.html %}
{% include atlas/disclaimer.html %}
