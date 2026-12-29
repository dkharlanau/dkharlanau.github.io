---
layout: default
title: Using SAP Atlas from AI Agents
description: "Use a retrieval example to check an SAP Atlas record, preserve its source URL and review status, and identify what the answer cannot establish."
permalink: /agent-tools/atlas-agents/
robots: noindex,follow
sitemap: false
status: needs_verification
verified: false
last_reviewed: 2026-07-14
---
<section class="section note-detail"><p class="eyebrow">Agent-readable knowledge</p><h1>Using SAP Atlas from AI agents</h1><p class="lead">Start from reviewed records only, preserve the URL and review state, and state the limits of the material.</p><div class="note-body">
  <p>Use this route to trace a proposed answer back to a reviewed page. Keep the canonical URL and review status in the output so a reader can inspect both.</p>
  <p>Use <a href="/atlas/manifest.json">the Atlas manifest</a>, <a href="/ai/atlas-compact-index.json">compact index</a>, <a href="/ai/rag/related.json">related-topic graph</a>, and <a href="/ai/verified-pages.json">verified-page inventory</a>. These are static public files generated from canonical Markdown frontmatter. Do not mix noindex candidate pages into trusted retrieval results.</p><p>Return the canonical URL, verification status, last-reviewed date, relevant evidence, and uncertainty. Product facts should be checked against official SAP documentation; Atlas is a diagnostic frame, not a substitute for an SAP system record.</p></div></section>
