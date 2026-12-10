---
layout: default
title: MCP for SAP Integration and OData
description: How to expose a bounded SAP OData capability as an MCP tool, with API ownership, authorization and write controls.
permalink: /agent-tools/integration/
robots: index,follow
sitemap: true
status: reviewed
verified: true
last_reviewed: 2026-12-10
last_modified_at: 2026-12-10
content_updated_at: 2026-12-10
review_method: agent_editorial_review
structured_data:
  type: TechArticle
search_intent: How can an MCP tool use an SAP OData API safely?
author: Dzmitryi Kharlanau
source_links:
  - title: SAP Integration Suite MCP servers
    url: https://help.sap.com/docs/integration-suite/isuite-integrations-and-apis/model-context-protocol-mcp?locale=en-US
  - title: Configure an MCP server from an API artifact
    url: https://help.sap.com/docs/integration-suite/isuite-integrations-and-apis/govern-and-manage-mcp-server-created-from-api-artifact
  - title: Configure external identity provider access
    url: https://help.sap.com/docs/integration-suite/isuite-integrations-and-apis/configure-mcp-server-access-using-external-identity-provider?locale=en-US
  - title: OData 4.02 protocol
    url: https://docs.oasis-open.org/odata/odata/v4.02/odata-v4.02-part1-protocol.html
  - title: MCP tool annotations as risk vocabulary
    url: https://blog.modelcontextprotocol.io/posts/2026-03-16-tool-annotations/
---
<section class="section note-detail">
  <p class="eyebrow">SAP integration / Agent tools</p>
  <h1>MCP for SAP Integration and OData</h1>
  <p class="lead">An MCP tool can make a business API callable by an AI client. The API's owner, permissions and operational consequences remain part of the design.</p>
  <div class="note-body">
    <h2>What is the access path?</h2>
    <p>An MCP client discovers and invokes tools exposed by a server. A server may in turn call an SAP API. The path therefore has at least two boundaries: client to MCP server, and server to the underlying API. Record who operates each component, which identity is used at each boundary, what data can leave the API, and where calls and failures can be traced.</p>
    <p>SAP documents MCP server artifacts in Integration Suite, with availability depending on the service plan. Its documented option for creating a server from an API artifact has specific constraints: the source must be a supported OData or REST API artifact deployed on the Integration Cell runtime, and the documented source APIs use OAuth. These are constraints of that creation path, not rules for every MCP server or every SAP integration.</p>
    <h2>Example: read a purchase order status</h2>
    <p>In this hypothetical design, a support analyst needs the status of one purchase order, not a general purchasing administration tool. An API owner identifies a released read endpoint and the fields needed for the question. The tool accepts a purchase order reference, returns only the allowed status fields and a source timestamp, and reports authorization or lookup failures explicitly. The application still needs to check whether the caller may see that particular record.</p>
    <p>A successful tool call is evidence that the endpoint returned a response at a particular time. It does not prove that a downstream delivery or invoice has completed. Follow the <a href="/labs/enterprise-context/integrations/">integration path and its ownership boundaries</a> when the business outcome depends on other systems.</p>
    <h2>Separate reads from actions</h2>
    <p>Classify each operation from the API contract and actual implementation, rather than its tool name. Under the OData protocol, functions have no observable side effects; actions may have side effects. Create, update and delete operations change state. Treat an action as potentially write-capable until its documented behavior is checked, even if a tool describes it as a harmless lookup.</p>
    <p>For a write-capable operation, define the business owner, the exact change, the user's authorization and any required approval before execution. Decide how the user can review the proposed object and parameters, how duplicate requests are handled and how the result will be checked. A model's choice to call a tool is not, by itself, business authorization.</p>
    <h2>Choose and test the boundary</h2>
    <ol>
      <li><strong>Identify the API:</strong> confirm that the endpoint is released and supported for the product, edition and intended use. Check the source API's owner and service contract.</li>
      <li><strong>Limit access:</strong> select only the operations and fields needed for the task. Map identities, scopes and backend authorizations separately; do not assume a token accepted by one layer grants appropriate access at the next.</li>
      <li><strong>Protect data:</strong> decide which records, fields and error details may be returned to the client and where logs are retained. Avoid placing credentials or sensitive payloads in ordinary logs.</li>
      <li><strong>Exercise failure cases:</strong> try an unauthorized caller, an out-of-scope record, an invalid reference and a backend outage in a test environment. Confirm that errors do not become fabricated answers.</li>
      <li><strong>Review changes:</strong> recheck exposed tools and permissions when the API or server changes. A read-only description is a hint, not a substitute for enforcing permissions at the API and runtime.</li>
    </ol>
    <h2>What this guide does not establish</h2>
    <p>An AI agent reviewed the linked documentation on 10 December 2026. The purchase-order example is hypothetical; no SAP tenant, MCP server or authorization setup was tested. Product features, supported runtimes, identity providers, API contracts and regional availability can change. Confirm the current documentation and the actual tenant configuration before implementation.</p>
    <h2>Sources</h2>
    <ul>
      <li><a href="https://help.sap.com/docs/integration-suite/isuite-integrations-and-apis/model-context-protocol-mcp?locale=en-US">SAP: MCP server artifacts</a>.</li>
      <li><a href="https://help.sap.com/docs/integration-suite/isuite-integrations-and-apis/govern-and-manage-mcp-server-created-from-api-artifact">SAP: MCP server created from an API artifact</a>.</li>
      <li><a href="https://help.sap.com/docs/integration-suite/isuite-integrations-and-apis/configure-mcp-server-access-using-external-identity-provider?locale=en-US">SAP: external identity provider configuration</a>.</li>
      <li><a href="https://docs.oasis-open.org/odata/odata/v4.02/odata-v4.02-part1-protocol.html">OASIS: OData protocol, actions and functions</a>.</li>
      <li><a href="https://blog.modelcontextprotocol.io/posts/2026-03-16-tool-annotations/">MCP project: limits of tool annotations</a>.</li>
    </ul>
  </div>
</section>
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "BreadcrumbList",
  "@id": {{ page.url | absolute_url | append: '#breadcrumb' | jsonify }},
  "itemListElement": [
    {"@type": "ListItem", "position": 1, "name": "Home", "item": {{ '/' | absolute_url | jsonify }}},
    {"@type": "ListItem", "position": 2, "name": "Machine", "item": {{ '/machine/' | absolute_url | jsonify }}},
    {"@type": "ListItem", "position": 3, "name": {{ page.title | jsonify }}, "item": {{ page.url | absolute_url | jsonify }}}
  ]
}
</script>
