---
layout: default
title: How to Connect an SAP MCP Server
description: "Check an SAP MCP connection before first use. Run a read-only tool within a narrow permission boundary and confirm the identity behind the result."
permalink: /agent-tools/connect/
robots: noindex,follow
sitemap: false
status: needs_verification
verified: false
last_reviewed: 2026-07-14
---
<section class="section note-detail"><p class="eyebrow">Setup</p><h1>How to connect an SAP MCP server</h1><p class="lead">Use the configuration syntax from the selected client’s current official documentation; configuration formats differ by client.</p><div class="note-body">
  <p>Use this checklist to confirm the selected server and its permissions before making the first read.</p>
  <ol><li>Read the original maintainer documentation and inspect the server source or package.</li><li>Confirm local versus remote transport and enumerate available tools.</li><li>Use a non-production environment and least-privilege identity.</li><li>Store tokens in the client’s secret mechanism, never in a repository.</li><li>Enable read-only tools first and capture audit evidence.</li></ol><p>For the local SAP Diagnostics MCP, no SAP credential or endpoint is used. Its concrete stdio configuration is included with the package README.</p></div></section>
