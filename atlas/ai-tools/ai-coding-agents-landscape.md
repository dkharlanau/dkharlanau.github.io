---
layout: default
title: "AI Coding Agents Landscape"
description: "Choose a coding-agent workflow by execution environment, permissions, review, data handling, and evidence from a bounded pilot."
permalink: /atlas/ai-tools/ai-coding-agents-landscape/
atlas_section: ai-tools
domain: AI-assisted development
subdomain: Coding agents
concept_type: decision framework
sap_area: Developer automation / support tooling
business_process: Knowledge work
status: reviewed
verified: true
review_method: agent_source_review
level: 2
search_intent: "How to choose and evaluate an AI coding agent for a development workflow"
robots: index,follow
sitemap: true
last_reviewed: 2026-12-12
last_modified_at: 2026-12-12
author: Dzmitryi Kharlanau
tags:
  - ai-tools
  - coding-agents
  - claude-code
  - codex
  - cursor
  - copilot
  - aider
  - developer-automation
related:
  - /atlas/ai-tools/repository-context-packaging/
  - /atlas/ai-tools/repomix-for-ai-codebase-analysis/
  - /atlas/ai-tools/mcp-for-development-workflows/
  - /atlas/ai-tools/ai-code-review-agents/
  - /atlas/automation/agent-assisted-development-workflows/
  - /skill-hub/ai-assisted-development/ai-coding-agent-task-design/
  - /skill-hub/ai-assisted-development/ai-tool-selection-for-development/
---
<nav class="breadcrumbs" aria-label="Breadcrumb">
  <ol>
    <li><a href="/">Home</a></li>
    <li><a href="/atlas/">Knowledge Atlas</a></li>
    <li><a href="/atlas/ai-tools/">AI Tools</a></li>
    <li aria-current="page">AI Coding Agents Landscape</li>
  </ol>
</nav>

<article class="section note-detail atlas-page">

<header class="note-header">
  <p class="eyebrow">Knowledge Atlas</p>
  <h1>AI coding agents landscape</h1>
  <p class="note-subtitle">The right agent depends on where you work, how much context you can share, and how much autonomy you are willing to delegate.</p>
  <div class="atlas-pill-row">{% include atlas/status-badge.html %}</div>
</header>

<div class="note-body">
    <p>Locating a call site and applying a migration require different permissions. Define the smallest useful goal before granting a tool access to the repository.</p>
<h2>Choose the workflow, not a label</h2>
<p>A coding agent may inspect source, propose edits and use tools within the access it receives. Choosing one requires more than a claim that it is a “terminal agent” or an “autonomous engineer”: the same product can have local, editor and remote interfaces with different permissions and data paths.</p>
<p>Start with a task you can review. Identify where code and commands execute, which data may leave the environment, who can approve a change, and how success will be checked. An agent that fits a team’s editor but cannot access the required test environment may not fit the task.</p>

<h2>Three useful workflow questions</h2>
<ul>
  <li><strong>Interactive local work:</strong> can the developer inspect the diff and control commands as the agent works? Verify the process identity, writable paths, network access and any sandbox or approval settings.</li>
  <li><strong>Editor-assisted work:</strong> can the team see proposed changes in its normal review environment? Check which files and diagnostics are sent to the provider and whether the editor integration supports the required language and platform.</li>
  <li><strong>Delegated remote work:</strong> can an isolated task run while the developer does something else, and can the result be reviewed later? Check repository access, secrets, environment setup, branch protection, costs and what remains behind after the run.</li>
</ul>
<p>These categories overlap. A terminal interface is not proof that inference stays local; a remote workspace is not proof that a task is safe to merge. Read the actual configuration and product terms.</p>

<h2>Examples, not a ranking</h2>
<p>As of 12 December 2026, OpenAI describes <a href="https://developers.openai.com/api/docs/guides/code-generation">Codex</a> across CLI, IDE, web and SDK surfaces. Anthropic describes <a href="https://code.claude.com/docs/en/overview">Claude Code</a> in terminal, IDE, desktop and browser environments. GitHub documents <a href="https://docs.github.com/en/copilot/concepts/copilot-surfaces/copilot-on-github">Copilot on GitHub</a> for repository questions and delegated changes. <a href="https://aider.chat/docs/">Aider's documentation</a> describes multiple model connections and development integrations. These examples illustrate overlapping surfaces, not equivalent features, privacy terms or measured performance.</p>
<p>Ownership and availability also change. Cognition <a href="https://cognition.com/blog/windsurf">announced an agreement to acquire Windsurf in July 2025</a>; an earlier version of this guide incorrectly described an OpenAI acquisition in 2026. Check the current product, contract and support terms before a procurement decision.</p>

<h2>Design a small comparison</h2>
<p>Use a permitted repository or a synthetic fixture. Select a few representative tasks with known acceptance criteria: a small bug, a test that exposes a boundary defect, and a change that requires understanding a cross-file contract. Give each candidate the same starting revision, task description, allowed tools, time and budget where possible. Record differences in environment and model settings rather than treating them as identical.</p>
<p>For each result, check whether the requested behavior works, relevant tests pass, the diff contains unrelated changes, and a reviewer can explain the solution. Record time spent preparing, reviewing and correcting the output as well as run time and cost. A passing test suite covers the cases it executes; it does not prove the patch has no other defect.</p>
<p>For example, if an agent fixes a duplicated retry but removes the retry entirely, a happy-path test might pass while transient failures stop recovering. The reviewer needs the intended retry contract and tests for both outcomes. This is a fictional evaluation case, not a measured product comparison.</p>

<h2>Set the boundaries first</h2>
<ul>
  <li>Use least-privilege repository, filesystem and service access; verify the effective permissions rather than relying on the interface label.</li>
  <li>Decide whether network access, credentials, package installation and production systems are needed. Use synthetic or approved test data and limit secrets.</li>
  <li>Set task, time and spend limits, including what happens when a run cannot finish. Confirm how the product counts usage and whether a limit is enforced or only estimated.</li>
  <li>Require review and approval according to the repository's policy. Inspect the current diff and check results before merging or deploying.</li>
  <li>Review logs, retention and deletion rules for each provider and execution surface. A local shell may still send source context to a remote model.</li>
</ul>
<p>For focused source snapshots, see <a href="/atlas/ai-tools/repository-context-packaging/">Repository Context Packaging</a>. For evaluating pull-request comments, see <a href="/atlas/ai-tools/ai-code-review-agents/">AI Code Review Agents</a>.</p>

<h2>Sources and scope</h2>
<p>Product documentation and the Cognition announcement above were checked on 12 December 2026. Features, ownership, pricing and availability can change. No agent was benchmarked for this article; the comparison procedure is independent guidance, not a recommendation to purchase a particular product.</p>
</div>

  <aside class="atlas-meta-panel atlas-record">
    <details class="atlas-record-info"><summary>Article details</summary>
    <dl>
    <div><dt>Domain</dt><dd>AI-assisted development</dd></div>
    <div><dt>Type</dt><dd>decision framework</dd></div>
    <div><dt>Last reviewed</dt><dd>2026-12-12</dd></div>
  </dl>
    </details>
  </aside>

{% include atlas/author-block.html %}
{% include atlas/disclaimer.html %}

</article>
