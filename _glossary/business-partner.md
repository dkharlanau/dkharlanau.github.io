---
topics: ["glossary", "business-partner"]
layout: default
title: 'SAP Business Partner: Category, Role and Relationship'
description: Understand SAP Business Partner categories, roles, relationships and customer/supplier synchronization,
  with a practical example.
permalink: /atlas/glossary/business-partner/
last_modified_at: '2026-12-11T07:23:18+00:00'
defined_term: Business Partner
term_code: BP
related_terms:
- /atlas/diagnostics/sap-cvi-synchronization-diagnostics/
- /atlas/diagnostics/sap-business-partner-replication-diagnostics/
- /atlas/data-quality/sap-master-data-quality/
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_reviewed: '2026-12-10'
content_updated_at: '2026-12-10'
review_method: agent_source_review
search_intent: What is SAP Business Partner, and how do its categories, roles and relationships differ?
expert_context:
  enabled: false
source_links:
- title: SAP Business Partner
  url: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/74b0b157c81944ffaac6ebc07245b9dc/45653b5856de0846e10000000a441470.html
- title: Contact Person
  url: https://help.sap.com/docs/SAP_S4HANA_CLOUD/f86dc2eb1f8b48c880a7607213104b27/0cd54e10713244d0b958039cb746847b.html
- title: Business Partner Approach (Customer/Supplier Integration)
  url: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/7b24a64d9d0941bda1afa753263d9e39/25b46c8241fd4852bf7876d87bed8fd0.html
- title: Business Partner Master Data Structure
  url: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/25a41481f62e469ba0e61015a0d39d20/776fbd534f22b44ce10000000a174cb4.html
---

<nav class="breadcrumbs" aria-label="Breadcrumb">
  <ol>
    <li><a href="/">Home</a></li>
    <li><a href="/atlas/">Knowledge Atlas</a></li>
    <li><a href="/atlas/glossary/">Glossary</a></li>
    <li aria-current="page">Business Partner</li>
  </ol>
</nav>

<article class="section note-detail atlas-page">
  <header class="note-header">
    <p class="eyebrow">Glossary term</p>
    <h1>SAP Business Partner: category, role and relationship</h1>
    <div class="atlas-pill-row">{% include atlas/status-badge.html %}</div>
  </header>

  <div class="note-body">
    <p>An <strong>SAP Business Partner (BP)</strong> represents a person, organization or group in which a company has a business interest. SAP uses the BP approach to maintain central data alongside roles and application-specific customer or supplier data. The object helps describe a party once, but having a BP record does not by itself establish that every role and organizational view needed for a transaction is ready.</p>

    <h2>Category, role and relationship</h2>
    <ul>
      <li><strong>Category</strong> identifies whether the BP represents a person, an organization or a group. Available data depends on the category.</li>
      <li><strong>Role</strong> provides a view of the BP for a business function. A BP can have more than one role; the actual roles and required data depend on the application.</li>
      <li><strong>Relationship</strong> connects two BPs. For example, SAP documents a contact-person relationship linking a person and an organization in supported scenarios.</li>
    </ul>
    <p>A BP role and a sales-document partner function answer different questions. The first is part of the BP model; a partner function identifies a party's responsibility in a particular business context. Check the configured process before assuming that one role assignment supplies every function.</p>

    <h2>Why it matters for customer and supplier data</h2>
    <p>SAP describes the BP as the leading object when creating customer or supplier master data in the S/4HANA approach. Customer/Supplier Integration, commonly called CVI, synchronizes the related BP and customer or supplier representations in supported configurations. It does not mean a BP record alone proves that every sales area, purchasing organization or company-code view exists.</p>
    <p>Consider a hypothetical organization that is both a customer and a supplier. It may have the relevant BP roles and common identity data, while its customer sales-area data and supplier purchasing data must still be checked for the intended processes. A contact person can be represented by another person BP and a relationship; confirm the exact application and configuration.</p>

    <h2>Where to investigate</h2>
    <ul>
      <li><a href="/atlas/diagnostics/sap-cvi-synchronization-diagnostics/">CVI synchronization diagnostics</a> — check synchronization between local BP and customer or supplier representations.</li>
      <li><a href="/atlas/diagnostics/sap-business-partner-replication-diagnostics/">BP replication diagnostics</a> — trace distribution between systems.</li>
      <li><a href="/atlas/data-quality/sap-master-data-quality/">SAP master data quality</a> — connect a missing or incorrect field to its business effect.</li>
    </ul>

    <h2>Sources and scope</h2>
    <ul>
      <li><a href="https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/74b0b157c81944ffaac6ebc07245b9dc/45653b5856de0846e10000000a441470.html">SAP Business Partner</a> — categories, roles and relationships.</li>
      <li><a href="https://help.sap.com/docs/SAP_S4HANA_CLOUD/f86dc2eb1f8b48c880a7607213104b27/0cd54e10713244d0b958039cb746847b.html">SAP Contact Person</a> — a documented relationship scenario.</li>
      <li><a href="https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/7b24a64d9d0941bda1afa753263d9e39/25b46c8241fd4852bf7876d87bed8fd0.html">SAP Business Partner Approach</a> and <a href="https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/25a41481f62e469ba0e61015a0d39d20/776fbd534f22b44ce10000000a174cb4.html">master data structure</a>.</li>
    </ul>
    <p>An AI agent reviewed this definition against the linked sources on 10 December 2026. The example is hypothetical; no SAP system was tested. Roles, synchronization and required data depend on the product, release and configuration.</p>
    {% include atlas/author-block.html %}
    {% include atlas/disclaimer.html %}
  </div>
</article>
