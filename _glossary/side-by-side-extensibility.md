---
topics: ["glossary", "side-by-side-extensibility"]
layout: default
title: "Side-by-Side Extensibility"
description: "Understand side-by-side extensibility in the context of SAP Clean Core and see where a separate application connects to the ERP system."
permalink: /atlas/glossary/side-by-side-extensibility/
last_modified_at: 2026-06-13
defined_term: "Side-by-Side Extensibility"
term_code: "Side-by-Side"
related_terms:
  - /atlas/glossary/clean-core/
status: needs_verification
verified: false
robots: noindex, follow
sitemap: false
---

<nav class="breadcrumbs" aria-label="Breadcrumb">
  <ol>
    <li><a href="/">Home</a></li>
    <li><a href="/atlas/">Knowledge Atlas</a></li>
    <li><a href="/atlas/glossary/">Glossary</a></li>
    <li aria-current="page">Side-by-Side Extensibility</li>
  </ol>
</nav>

<article class="section note-detail atlas-page">
  <header class="note-header">
    <p class="eyebrow">Glossary term</p>
    <h1>Side-by-Side Extensibility</h1>
    <div class="atlas-pill-row">{% include atlas/status-badge.html %}</div>
  </header>

  <div class="note-body">
    <p><strong>Side-by-Side Extensibility</strong> is the practice of extending SAP functionality through external applications, services, and integrations rather than modifying code inside the ERP core. It is a key enabler of the clean-core strategy.</p>

    <h2>Why it matters</h2>
    <p>Side-by-side extensions can be upgraded, replaced, and scaled independently of the core ERP. They rely on stable APIs and clear data contracts.</p>
    <p>Check what happens if the external service fails after SAP saves a document. Define the retry owner and the transaction boundary before choosing the extension.</p>

    <h2>Related terms</h2>
    <ul>
      <li><a href="/atlas/glossary/clean-core/">Clean Core</a></li>
    </ul>
  </div>
</article>
