# SAP Diagnostics MCP

Local-first, credential-free, read-only MCP server for the public SAP Atlas. It uses stdio and reads committed static artifacts from a local checkout. Version 1 never contacts SAP, fetches remote URLs, stores credentials, writes files, or sends telemetry.

## Install and run

From this directory, run `npm install .` (there are no runtime dependencies), then either run `node src/server.js` or point an MCP client at the server. Copy `examples/mcp.json` and replace both absolute paths. The shown configuration is a generic stdio shape; verify the exact configuration syntax against your selected client’s current official documentation.

`SAP_ATLAS_DATA_DIR` must point to a checkout containing `atlas/manifest.json`, `ai/atlas-compact-index.json`, `ai/rag/related.json`, and `ai/agent-tools.json`.

## Decision lookup

Call `find_decision_passage` with `{"query":"Can I retry an order after a timeout?"}`.
It reads `ai/rag/decisions.json` locally and returns one excerpt, a link to its
section and an editorial question. Only the excerpt quotes the original article.
A broad or ambiguous question returns `no_clear_match`. An older checkout without
the index returns `index_unavailable`. The client should cite the URL and ask
for missing evidence before applying a scenario. The author has not assessed
the caller's case.

## Skill routing

With a current checkout, `get_skill_workflow` with no arguments lists public tasks.
Pass `{"id":"idoc"}` for an ordered plan, expected output and optional tool names.
For a narrower lookup use `find_agent_skills` with
`{"query":"IDoc","profile":"sap-ams","limit":3}`. Exact skill IDs rank first.
The resolver reads `ai/skill-map.json` locally. Each entry includes the repository
path and SHA-256 of the instruction file. Neither call installs skills or runs steps.
See [map maintenance](../../agent-skills/README.md#workflow-map).

## Tools

`search_diagnostics`, `get_diagnostic`, `find_related_topics`, `get_evidence_checklist`, `get_tables_and_transactions`, `find_agent_tools`, `get_tool_risk_profile`, and `build_incident_brief` provide deterministic local retrieval. Responses preserve URLs, review state, limitations, and public evidence references.

`build_incident_artifacts` turns a synthetic case plus evidence labels into four bounded Markdown drafts: Incident Brief, Evidence Checklist, RCA Draft, and Jira-ready Markdown. It accepts evidence labels rather than raw production payloads, keeps hypotheses explicitly unconfirmed, and preserves the human approval boundary from the Incident Lab case.

The synthetic Incident Lab adds `list_incident_cases`, `get_incident_case`, `evaluate_incident_response`, and `run_incident_loop`. The tools find literal phrases and source strings in a response. They cannot establish evidence coverage, identify all unsafe actions, interpret negation, or assess the meaning of an approval boundary. A qualified human must review the complete response. No SAP action is authorized.

Version 0.4 removes the response score and the automatic ready/revise decision. Consumers should read the individual phrase matches and treat `needs_human_review` as the only loop state.

## Test

Run `npm test` and `npm run smoke`. The smoke test is a stdio JSON-RPC protocol check; use the current MCP Inspector separately when validating a client integration.

## Boundaries

Every result is Level 0 public knowledge. It is not a SAP connector, production approval, or source of landscape-specific fact. A human owner must approve any later access to SAP or write-capable tool.
