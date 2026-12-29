---
layout: default
reader_directory: true
content_model: landing_page
title: "SAP Agent Tools and Skills"
description: MCP servers, agent skills and machine-readable SAP knowledge for practical SAP work.
permalink: /agent-tools/
robots: noindex,follow
sitemap: false
status: needs_verification
verified: false
last_reviewed: 2026-07-14
last_modified_at: 2026-12-03
tags: [sap, mcp, agent-tools]
---

<div class="library-directory" data-agent-tools>
  <nav class="breadcrumbs" aria-label="Breadcrumb"><ol><li><a href="/" data-open-same-tab="true">Home</a></li><li aria-current="page">Agent tools</li></ol></nav>
  <header class="library-directory__intro">
    <h1>SAP agent tools</h1>
    <p>Find an MCP server or agent skill by SAP domain, access level and deployment type. Check a tool’s permissions before connecting it to a system.</p>
  </header>
<section class="agent-tool-workbench" aria-labelledby="tool-catalogue-title">
    <header><h2 id="tool-catalogue-title">Tool catalogue</h2></header>
    <form class="agent-tool-filters" aria-label="Filter SAP Agent Tools">
      <label class="agent-tool-filters__search"><span>Search</span><input name="q" type="search" placeholder="CAP, ABAP, documentation" /></label>
      <label><span>Status</span><select name="status"><option value="">All</option><option>official</option><option>community</option><option>experimental</option></select></label>
      <label><span>Domain</span><select name="domain"><option value="">All</option><option>abap</option><option>cap</option><option>ui5</option><option>fiori</option><option>integration-suite</option><option>sap-documentation</option></select></label>
      <label><span>Access</span><select name="access"><option value="">All</option><option>read-only</option><option>mixed</option><option>write-capable</option></select></label>
      <label><span>Location</span><select name="deployment"><option value="">All</option><option>local</option><option>local-http</option><option>remote</option></select></label>
      <label><span>Maturity</span><select name="maturity"><option value="">All</option><option>maintained</option><option>emerging</option><option>experimental</option></select></label>
    </form>
    <div class="agent-tool-workbench__result-head"><p data-tool-count aria-live="polite"></p><p>Read the access and system-modification risk before connecting a tool to a landscape.</p></div>
    <div data-tool-list class="agent-tool-grid" aria-live="polite"></div>
  </section>
  <section class="library-directory__section" id="agent-guides" aria-labelledby="agent-guides-title">
    <h2 id="agent-guides-title">Guides and examples</h2>
    <ul class="research-route-list research-route-list--directory" role="list">
      <li><a href="/agent-tools/mcp-for-sap-work/" data-open-same-tab="true"><strong>MCP for SAP work</strong><small>What a tool connection can and cannot do.</small></a></li>
      <li><a href="/agent-tools/incident-lab/" data-open-same-tab="true"><strong>Incident Lab</strong><small>Diagnostic material for repeat support work.</small></a></li>
      <li><a href="/agent-tools/security/" data-open-same-tab="true"><strong>Security boundaries</strong><small>Credentials, permissions, and production risk.</small></a></li>
      <li><a href="/agent-tools/skills/" data-open-same-tab="true"><strong>SAP AI skills</strong><small>Portable instructions for repeatable work.</small></a></li>
      <li><a href="/machine/portfolio/" data-open-same-tab="true"><strong>Public project map</strong><small>Choose a repository by its enterprise design, assurance, or practical AI job.</small></a></li>
    </ul>
  </section>
</div>
<script src="/assets/agent-tools.js" defer></script>
