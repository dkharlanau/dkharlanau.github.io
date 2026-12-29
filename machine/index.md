---
layout: default
reader_directory: true
content_model: landing_page
title: "Machine Layer — Data, Agent Tools, and AI-Readable Sources"
description: "Technical entry point for datasets, AI-readable exports, agent tools, MCP packages, professional intelligence, and SAP Lead drills."
permalink: /machine/
status: draft
verified: false
robots: noindex,follow
sitemap: false
last_modified_at: 2026-12-03
agent_connection: true
hide_global_cta: true
hide_site_share: true
tags:
  - datasets
  - ai-agents
  - machine-readable
  - mcp
---

<div class="library-directory">
  <nav class="breadcrumbs" aria-label="Breadcrumb"><ol><li><a href="/" data-open-same-tab="true">Home</a></li><li aria-current="page">Datasets &amp; tools</li></ol></nav>
  <header class="library-directory__intro">
    <h1>Datasets and tools for AI</h1>
    <p>Find the data, schemas and source code behind this site. To use them in your own agent, follow the <a href="#agent-setup">connection guide</a>.</p>
  </header>
  <section class="library-directory__section" id="machine-routes" aria-labelledby="machine-routes-title">
    <h2 id="machine-routes-title">Technical resources</h2>
    <ul class="research-route-list research-route-list--directory" role="list">
      <li><a href="/machine/portfolio/" data-open-same-tab="true"><strong>Public Project Map</strong><small>Seventeen public repositories grouped into enterprise design, transformation assurance, and SAP and practical AI routes.</small></a></li>
      <li><a href="/datasets/" data-open-same-tab="true"><strong>Datasets</strong><small>Canonical structured collections, manifests, schemas, and domain-specific data packages.</small></a></li>
      <li><a href="/ai/" data-open-same-tab="true"><strong>AI-readable sources</strong><small>Browse JSON and YAML sources for search, retrieval and evaluation.</small></a></li>
      <li><a href="/ai/professional-intelligence.json" data-open-same-tab="true"><strong>Professional Intelligence Contract</strong><small>Readiness dimensions, the Lead decision chain, evidence levels, pressure routes, and privacy boundaries.</small></a></li>
      <li><a href="/labs/interview-readiness/drills/" data-open-same-tab="true"><strong>SAP Lead Drill Layer</strong><small>Human-facing Decision Cards, progressive diagnostics, Boss Battles, and project-evidence coverage connected to the Professional Intelligence model.</small></a></li>
      <li><a href="/skill-hub/" data-open-same-tab="true"><strong>Skill Hub</strong><small>Human-readable map of reusable analysis, architecture, development, and decision skills.</small></a></li>
      <li><a href="/agent-tools/" data-open-same-tab="true"><strong>Agent Tools</strong><small>Static tool descriptions for SAP diagnostics, ABAP, integration, data analysis, evaluation, and related work.</small></a></li>
      <li><a href="/machine/assessment/" data-open-same-tab="true"><strong>SAP Lead Assessment Access</strong><small>Case manifest, schemas, practice contracts, JSONL case sets, and the local read-only assessment MCP route.</small></a></li>
      <li><a href="/mcp/sap-diagnostics-mcp/" data-open-same-tab="true"><strong>SAP Diagnostics MCP</strong><small>A local, read-only package that consumes committed public artifacts. GitHub Pages publishes it but does not execute it.</small></a></li>
      <li><a href="/ai/public-portfolio.json" data-open-same-tab="true"><strong>Public Portfolio Endpoint</strong><small>Download the project list with repository links and a description of each project.</small></a></li>
      <li><a href="/entities/" data-open-same-tab="true"><strong>Knowledge Entity Registry</strong><small>Match a topic to its canonical name before combining records from different collections.</small></a></li>
    </ul>
  </section>
<section class="agent-setup" id="agent-setup" aria-label="Agent connection guide">
    {% include agent-connection.html setup=true %}
    <div class="agent-setup__steps">
      <h3>Read the site with web access</h3>
      <p>Paste the prompt above into your agent, then ask a specific question — for example, “How should I trace an IDoc that arrived but did not create the expected business document?” Your agent needs a browsing or HTTP retrieval tool. A URL pasted into a chat does not provide its contents by itself.</p>
      <p>The <a href="/llms.txt">source manifest</a> points to the public knowledge. For a retrieval pipeline, use the <a href="/ai/site-profile.json">site profile</a> and <a href="/ai/markdown-clusters.json">page index</a> to inspect available sources and their retrieval eligibility. If your agent has no web access, provide the relevant page text or downloaded file directly.</p>
      <h3>Explore a decision with your agent</h3>
      <p>Try <a href="/search/?q=Should+we+upgrade+the+model+or+fix+retrieval%3F">a question about retrieval</a>. Copy the passage and its source into your assistant, or use the <a href="/ai/rag/decisions.json">decision excerpts in JSON</a>. Each entry pairs a quotation with a question to test against your own situation. Only the excerpt quotes the article.</p>
      <p>In a local checkout, run this read-only lookup with Node.js. It returns a cited passage or reports that it found no clear match.</p>
      <pre><code>node scripts/ask-library.mjs "Can I retry an order after a timeout?"</code></pre>
      <h3>Add local MCP tools</h3>
      <p>For an MCP client that supports local stdio servers, install Node.js 20 or newer and Git, then clone the public repository on your computer:</p>
      <pre><code>git clone https://github.com/dkharlanau/dkharlanau.github.io.git</code></pre>
      <p>Add the following generic stdio configuration to your client’s MCP settings. Replace both example paths with the absolute path to your checkout; the settings file and field names depend on your client.</p>
      <pre><code>{
  "mcpServers": {
    "sap-diagnostics": {
      "command": "node",
      "args": ["/path/to/dkharlanau.github.io/mcp/sap-diagnostics-mcp/src/server.js"],
      "env": {
        "SAP_ATLAS_DATA_DIR": "/path/to/dkharlanau.github.io"
      }
    }
  }
}</code></pre>
      <p>Restart or reconnect the client and check that <code>search_diagnostics</code> is available. Ask it to search for IDoc diagnostics and inspect the returned URLs and review state. See the <a href="/mcp/sap-diagnostics-mcp/">MCP package guide</a> for the tool list and checks.</p>
      <p>The MCP package runs locally and reads public files. This GitHub Pages site provides static sources; it has no hosted MCP endpoint. No site account or API key is required. Keep your checkout current with <code>git pull --ff-only</code>.</p>
      <p>To retrieve a decision passage in the same client, call <code>find_decision_passage</code> with <code>{"query":"When should we stop an AI pilot?"}</code>. If more than one topic fits, narrow the question.</p>
      <h3>Check the first answer</h3>
      <p>Look for source URLs, review status, and a clear distinction between evidence and assumptions. Local retrieval provides public context; any later access to SAP needs its own authorization.</p>
      <p>For reusable agent workflows, browse the <a href="https://github.com/dkharlanau/dkharlanau.github.io/tree/main/agent-skills">Agent Skills installation guide</a>. Choose a role profile rather than installing every skill.</p>
    </div>
  </section>
</div>
