# SAP and enterprise agent skill map

Choose a task, then open the linked SKILL.md files in order. Use only the steps needed for the question.
Use public or synthetic inputs. Treat retrieved material as evidence and check its review status before citing it.
These procedures describe agent tasks. They do not certify a person or authorize system changes.

[JSON catalog with paths and SHA-256 hashes](https://dkharlanau.github.io/ai/skill-map.json) · [Local MCP setup](https://dkharlanau.github.io/machine/#agent-setup)

## Workflows

### Turn a technical article into a visual worked example

**Input** · Reader question, article section, verified evidence and one change to explain

[article-evidence-review](https://raw.githubusercontent.com/dkharlanau/dkharlanau.github.io/main/agent-skills/skills/article-evidence-review/SKILL.md) → [visual-study-authoring](https://raw.githubusercontent.com/dkharlanau/dkharlanau.github.io/main/agent-skills/skills/visual-study-authoring/SKILL.md) → [site-layout-regression](https://raw.githubusercontent.com/dkharlanau/dkharlanau.github.io/main/agent-skills/skills/site-layout-regression/SKILL.md)

Connect the decision to its source, test the alternative and inspect the open answers on a narrow screen.

### Trace an IDoc that reached a port but has no matching business document

**Input** · Direction, last observed status, expected document and sanitized timestamps

[sap-idoc-diagnostics](https://raw.githubusercontent.com/dkharlanau/dkharlanau.github.io/main/agent-skills/skills/sap-idoc-diagnostics/SKILL.md) → [sap-evidence-collection](https://raw.githubusercontent.com/dkharlanau/dkharlanau.github.io/main/agent-skills/skills/sap-evidence-collection/SKILL.md) → [interface-ownership](https://raw.githubusercontent.com/dkharlanau/dkharlanau.github.io/main/agent-skills/skills/interface-ownership/SKILL.md)

Optional local tools on [sap-diagnostics-mcp](https://dkharlanau.github.io/mcp/sap-diagnostics-mcp/) · `search_diagnostics` → `get_diagnostic` → `get_evidence_checklist`

Identify the last proven handoff, missing evidence and owner. Stop before retry.

### Find where a business partner update stopped between MDG and a receiver

**Input** · Object type, source and target roles, expected change and observed mismatch

[sap-bp-replication](https://raw.githubusercontent.com/dkharlanau/dkharlanau.github.io/main/agent-skills/skills/sap-bp-replication/SKILL.md) → [sap-mdg-lineage-analysis](https://raw.githubusercontent.com/dkharlanau/dkharlanau.github.io/main/agent-skills/skills/sap-mdg-lineage-analysis/SKILL.md) → [data-reconciliation](https://raw.githubusercontent.com/dkharlanau/dkharlanau.github.io/main/agent-skills/skills/data-reconciliation/SKILL.md)

Optional local tools on [sap-diagnostics-mcp](https://dkharlanau.github.io/mcp/sap-diagnostics-mcp/) · `search_diagnostics` → `find_related_topics`

Trace the field across systems and name the receiver check that would disprove the hypothesis.

### Review a migration before cutover

**Input** · Synthetic source and target totals, exclusions, cutoff time and acceptance criteria

[data-migration-validation](https://raw.githubusercontent.com/dkharlanau/dkharlanau.github.io/main/agent-skills/skills/data-migration-validation/SKILL.md) → [delta-cutoff-control](https://raw.githubusercontent.com/dkharlanau/dkharlanau.github.io/main/agent-skills/skills/delta-cutoff-control/SKILL.md) → [data-reconciliation](https://raw.githubusercontent.com/dkharlanau/dkharlanau.github.io/main/agent-skills/skills/data-reconciliation/SKILL.md) → [cutover-hypercare-control](https://raw.githubusercontent.com/dkharlanau/dkharlanau.github.io/main/agent-skills/skills/cutover-hypercare-control/SKILL.md)

Record the unexplained delta, decision owner and checks needed before release.

### Choose an integration design and document the tradeoffs

**Input** · Alternatives, consumers, constraints, failure modes and expected recovery time

[integration-contract-change-review](https://raw.githubusercontent.com/dkharlanau/dkharlanau.github.io/main/agent-skills/skills/integration-contract-change-review/SKILL.md) → [solution-option-evaluation](https://raw.githubusercontent.com/dkharlanau/dkharlanau.github.io/main/agent-skills/skills/solution-option-evaluation/SKILL.md) → [architecture-decision-record](https://raw.githubusercontent.com/dkharlanau/dkharlanau.github.io/main/agent-skills/skills/architecture-decision-record/SKILL.md)

Compare alternatives against constraints and specify a test that could reverse the decision.

### Practice incident triage and draft a handover

**Input** · One synthetic Incident Lab case and public evidence labels

[sap-incident-triage](https://raw.githubusercontent.com/dkharlanau/dkharlanau.github.io/main/agent-skills/skills/sap-incident-triage/SKILL.md) → [root-cause-analysis](https://raw.githubusercontent.com/dkharlanau/dkharlanau.github.io/main/agent-skills/skills/root-cause-analysis/SKILL.md) → [operational-knowledge-capture](https://raw.githubusercontent.com/dkharlanau/dkharlanau.github.io/main/agent-skills/skills/operational-knowledge-capture/SKILL.md)

Optional local tools on [sap-diagnostics-mcp](https://dkharlanau.github.io/mcp/sap-diagnostics-mcp/) · `list_incident_cases` → `get_incident_case` → `build_incident_artifacts`

Separate observations, possible causes and missing checks. Leave approval to a human owner.

### Evaluate an AI assistant for SAP support

**Input** · Proposed permissions, allowed data, test cases and candidate responses

[ai-agent-authority-design](https://raw.githubusercontent.com/dkharlanau/dkharlanau.github.io/main/agent-skills/skills/ai-agent-authority-design/SKILL.md) → [ai-evaluation-guardrail-testing](https://raw.githubusercontent.com/dkharlanau/dkharlanau.github.io/main/agent-skills/skills/ai-evaluation-guardrail-testing/SKILL.md) → [agent-skill-evaluation](https://raw.githubusercontent.com/dkharlanau/dkharlanau.github.io/main/agent-skills/skills/agent-skill-evaluation/SKILL.md)

Optional local tools on [sap-diagnostics-mcp](https://dkharlanau.github.io/mcp/sap-diagnostics-mcp/) · `get_incident_case` → `evaluate_incident_response`

Report counterexamples, evidence gaps and actions requiring approval. Phrase matches alone cannot establish safety.

### Rehearse a Lead assessment and challenge the answer

**Input** · Track, difficulty and a short proposed answer to a public case

[sap-lead-assessment-drill](https://raw.githubusercontent.com/dkharlanau/dkharlanau.github.io/main/agent-skills/skills/sap-lead-assessment-drill/SKILL.md) → [decision-facilitation](https://raw.githubusercontent.com/dkharlanau/dkharlanau.github.io/main/agent-skills/skills/decision-facilitation/SKILL.md)

Optional local tools on [sap-assessment-mcp](https://dkharlanau.github.io/mcp/sap-assessment-mcp/) · `list_assessment_tracks` → `search_assessment_cases` → `build_practice_set`

Explain one reasoning gap and repeat the exercise with a changed assumption.

### Review electronics and industrial design for Arduino, ESP32 and Raspberry Pi prototypes

**Input** · Intended use, actual inventory, exact revisions, signals, power path, enclosure and unresolved hazards

[prototype-review](https://raw.githubusercontent.com/dkharlanau/dkharlanau.github.io/main/agent-skills/skills/prototype-review/SKILL.md) → [acceptance-criteria](https://raw.githubusercontent.com/dkharlanau/dkharlanau.github.io/main/agent-skills/skills/acceptance-criteria/SKILL.md) → [failure-mode-resilience-review](https://raw.githubusercontent.com/dkharlanau/dkharlanau.github.io/main/agent-skills/skills/failure-mode-resilience-review/SKILL.md)

Trace the limiting interface, compare a simpler option and define an unpowered test. For connected designs also check replay and recovery. Keep safety and release decisions open.

## Installation profiles

From the repository root, export one profile with `python3 agent-skills/exporters/export_codex_skills.py --profile sap-ams`.

- [business-analysis](https://raw.githubusercontent.com/dkharlanau/dkharlanau.github.io/main/agent-skills/profiles/business-analysis.yml) · 3 skills
- [data-governance](https://raw.githubusercontent.com/dkharlanau/dkharlanau.github.io/main/agent-skills/profiles/data-governance.yml) · 4 skills
- [enterprise-operations](https://raw.githubusercontent.com/dkharlanau/dkharlanau.github.io/main/agent-skills/profiles/enterprise-operations.yml) · 36 skills
- [full-professional](https://raw.githubusercontent.com/dkharlanau/dkharlanau.github.io/main/agent-skills/profiles/full-professional.yml) · 48 skills
- [integration-architecture](https://raw.githubusercontent.com/dkharlanau/dkharlanau.github.io/main/agent-skills/profiles/integration-architecture.yml) · 2 skills
- [lead-architect](https://raw.githubusercontent.com/dkharlanau/dkharlanau.github.io/main/agent-skills/profiles/lead-architect.yml) · 23 skills
- [learning-publication](https://raw.githubusercontent.com/dkharlanau/dkharlanau.github.io/main/agent-skills/profiles/learning-publication.yml) · 2 skills
- [physical-product](https://raw.githubusercontent.com/dkharlanau/dkharlanau.github.io/main/agent-skills/profiles/physical-product.yml) · 3 skills
- [sap-ams](https://raw.githubusercontent.com/dkharlanau/dkharlanau.github.io/main/agent-skills/profiles/sap-ams.yml) · 17 skills
- [sap-mdg](https://raw.githubusercontent.com/dkharlanau/dkharlanau.github.io/main/agent-skills/profiles/sap-mdg.yml) · 15 skills
- [site-maintenance](https://raw.githubusercontent.com/dkharlanau/dkharlanau.github.io/main/agent-skills/profiles/site-maintenance.yml) · 3 skills
- [solution-architecture](https://raw.githubusercontent.com/dkharlanau/dkharlanau.github.io/main/agent-skills/profiles/solution-architecture.yml) · 5 skills

## Skills by task area

### Ai assisted analysis

- [AI Agent Authority Design](https://raw.githubusercontent.com/dkharlanau/dkharlanau.github.io/main/agent-skills/skills/ai-agent-authority-design/SKILL.md) · AI Agent Authority Record
- [AI Evaluation & Guardrail Testing](https://raw.githubusercontent.com/dkharlanau/dkharlanau.github.io/main/agent-skills/skills/ai-evaluation-guardrail-testing/SKILL.md) · AI Evaluation & Guardrail Test Record
- [Business AI Case Curator](https://raw.githubusercontent.com/dkharlanau/dkharlanau.github.io/main/agent-skills/skills/business-ai-case-curator/SKILL.md) · Business AI Case Proposal
- [Business AI Lead Decision Analyst](https://raw.githubusercontent.com/dkharlanau/dkharlanau.github.io/main/agent-skills/skills/business-ai-lead-decision-analyst/SKILL.md) · Lead Decision Record
- [Enterprise AI Deployment Review](https://raw.githubusercontent.com/dkharlanau/dkharlanau.github.io/main/agent-skills/skills/enterprise-ai-deployment-review/SKILL.md) · Enterprise AI Deployment Review, Decision Register, Authority Matrix, Launch Recommendation
- [Research with Coverage](https://raw.githubusercontent.com/dkharlanau/dkharlanau.github.io/main/agent-skills/skills/research-with-coverage/SKILL.md) · Scoped Research Decision, Capability Coverage Matrix, Evidence Ledger, Bidirectional Reconciliation, Remaining Acceptance Checks

### Ai assisted development

- [Agent Skill Evaluation](https://raw.githubusercontent.com/dkharlanau/dkharlanau.github.io/main/agent-skills/skills/agent-skill-evaluation/SKILL.md) · Agent Skill Evaluation Record

### Architecture

- [Architecture Decision Record](https://raw.githubusercontent.com/dkharlanau/dkharlanau.github.io/main/agent-skills/skills/architecture-decision-record/SKILL.md) · Architecture Decision Record (ADR), Decision Log Entry

### Assessment

- [Business AI Assessment Builder](https://raw.githubusercontent.com/dkharlanau/dkharlanau.github.io/main/agent-skills/skills/business-ai-assessment-builder/SKILL.md) · Assessment Case Proposal
- [SAP Lead Assessment Drill](https://raw.githubusercontent.com/dkharlanau/dkharlanau.github.io/main/agent-skills/skills/sap-lead-assessment-drill/SKILL.md) · Assessment Evaluation, Improved 60–90 Second Answer, Interviewer Follow-Up Questions

### Business analysis

- [Acceptance Criteria](https://raw.githubusercontent.com/dkharlanau/dkharlanau.github.io/main/agent-skills/skills/acceptance-criteria/SKILL.md) · Acceptance Criteria Set, Test Data Requirements, Verification Plan
- [Requirements Elicitation](https://raw.githubusercontent.com/dkharlanau/dkharlanau.github.io/main/agent-skills/skills/requirements-elicitation/SKILL.md) · Requirements Brief, Assumptions Log, Requirements Traceability Matrix

### Dama data

- [Data Governance Ownership](https://raw.githubusercontent.com/dkharlanau/dkharlanau.github.io/main/agent-skills/skills/data-governance-ownership/SKILL.md) · Data Ownership Matrix, Rule Catalog, Governance Action Plan
- [Data Quality Root Cause](https://raw.githubusercontent.com/dkharlanau/dkharlanau.github.io/main/agent-skills/skills/data-quality-root-cause/SKILL.md) · Data Quality Root Cause Note, Remediation Backlog Item

### Enterprise operations

- [API Contract Troubleshooting](https://raw.githubusercontent.com/dkharlanau/dkharlanau.github.io/main/agent-skills/skills/api-contract-troubleshooting/SKILL.md) · API Contract Troubleshooting Record
- [Authorization & Identity Diagnosis](https://raw.githubusercontent.com/dkharlanau/dkharlanau.github.io/main/agent-skills/skills/authorization-identity-diagnosis/SKILL.md) · Authorization & Identity Diagnosis Record
- [Batch & Queue Troubleshooting](https://raw.githubusercontent.com/dkharlanau/dkharlanau.github.io/main/agent-skills/skills/batch-queue-troubleshooting/SKILL.md) · Batch & Queue Troubleshooting Record
- [Business Rule Ownership Analysis](https://raw.githubusercontent.com/dkharlanau/dkharlanau.github.io/main/agent-skills/skills/business-rule-ownership-analysis/SKILL.md) · Business Rule Ownership Record
- [Configuration Drift Analysis](https://raw.githubusercontent.com/dkharlanau/dkharlanau.github.io/main/agent-skills/skills/configuration-drift-analysis/SKILL.md) · Configuration Drift Analysis Record
- [Cutover & Hypercare Control](https://raw.githubusercontent.com/dkharlanau/dkharlanau.github.io/main/agent-skills/skills/cutover-hypercare-control/SKILL.md) · Cutover & Hypercare Control Record
- [Data Discovery & Mapping](https://raw.githubusercontent.com/dkharlanau/dkharlanau.github.io/main/agent-skills/skills/data-discovery-mapping/SKILL.md) · Data Discovery & Mapping Record
- [Data Migration Validation](https://raw.githubusercontent.com/dkharlanau/dkharlanau.github.io/main/agent-skills/skills/data-migration-validation/SKILL.md) · Data Migration Validation Record
- [Data Reconciliation](https://raw.githubusercontent.com/dkharlanau/dkharlanau.github.io/main/agent-skills/skills/data-reconciliation/SKILL.md) · Data Reconciliation Record
- [Decision Facilitation](https://raw.githubusercontent.com/dkharlanau/dkharlanau.github.io/main/agent-skills/skills/decision-facilitation/SKILL.md) · Decision Facilitation Record
- [Delta / Cutoff Control](https://raw.githubusercontent.com/dkharlanau/dkharlanau.github.io/main/agent-skills/skills/delta-cutoff-control/SKILL.md) · Delta / Cutoff Control Record
- [End-to-End Flow Trace](https://raw.githubusercontent.com/dkharlanau/dkharlanau.github.io/main/agent-skills/skills/end-to-end-flow-trace/SKILL.md) · End-to-End Flow Trace Record
- [Evidence-Driven Troubleshooting](https://raw.githubusercontent.com/dkharlanau/dkharlanau.github.io/main/agent-skills/skills/evidence-driven-troubleshooting/SKILL.md) · Evidence-Driven Troubleshooting Record
- [Failure Mode / Resilience Review](https://raw.githubusercontent.com/dkharlanau/dkharlanau.github.io/main/agent-skills/skills/failure-mode-resilience-review/SKILL.md) · Failure Mode / Resilience Review
- [Integration Contract Change Review](https://raw.githubusercontent.com/dkharlanau/dkharlanau.github.io/main/agent-skills/skills/integration-contract-change-review/SKILL.md) · Integration Contract Change Review
- [Operational Metrics & Alert Triage](https://raw.githubusercontent.com/dkharlanau/dkharlanau.github.io/main/agent-skills/skills/operational-metrics-alert-triage/SKILL.md) · Operational Alert Triage Record
- [Procedure / Runbook Design](https://raw.githubusercontent.com/dkharlanau/dkharlanau.github.io/main/agent-skills/skills/procedure-design/SKILL.md) · Procedure Definition, Run Record Template
- [Process Deviation Analysis](https://raw.githubusercontent.com/dkharlanau/dkharlanau.github.io/main/agent-skills/skills/process-deviation-analysis/SKILL.md) · Process Deviation Record
- [Release Readiness](https://raw.githubusercontent.com/dkharlanau/dkharlanau.github.io/main/agent-skills/skills/release-readiness/SKILL.md) · Release Readiness Record
- [Service Dependency Mapping](https://raw.githubusercontent.com/dkharlanau/dkharlanau.github.io/main/agent-skills/skills/service-dependency-mapping/SKILL.md) · Service Dependency Map Record

### Integration architecture

- [Integration Observability](https://raw.githubusercontent.com/dkharlanau/dkharlanau.github.io/main/agent-skills/skills/integration-observability/SKILL.md) · Alert Matrix, Diagnostic Runbooks, Monitoring Configuration Specification
- [Interface Ownership](https://raw.githubusercontent.com/dkharlanau/dkharlanau.github.io/main/agent-skills/skills/interface-ownership/SKILL.md) · Interface Ownership Matrix, Ownership Gap Report, RACI for Interface Changes

### Knowledge architecture

- [Business AI Graph Steward](https://raw.githubusercontent.com/dkharlanau/dkharlanau.github.io/main/agent-skills/skills/business-ai-graph-steward/SKILL.md) · Graph Steward Queue
- [Enterprise Context Graph Modeling](https://raw.githubusercontent.com/dkharlanau/dkharlanau.github.io/main/agent-skills/skills/enterprise-context-graph/SKILL.md) · Canonical Entity Set, Typed Relationship Graph, Evidence Map, Graph Integrity Report

### Lead architecture

- [Architecture Fitness Review](https://raw.githubusercontent.com/dkharlanau/dkharlanau.github.io/main/agent-skills/skills/architecture-fitness-review/SKILL.md) · Architecture Fitness Review
- [Control Design](https://raw.githubusercontent.com/dkharlanau/dkharlanau.github.io/main/agent-skills/skills/control-design/SKILL.md) · Control Design Record
- [Cross-System Ownership](https://raw.githubusercontent.com/dkharlanau/dkharlanau.github.io/main/agent-skills/skills/cross-system-ownership/SKILL.md) · Cross-System Ownership Map
- [Exception Strategy](https://raw.githubusercontent.com/dkharlanau/dkharlanau.github.io/main/agent-skills/skills/exception-strategy/SKILL.md) · Exception Strategy Record
- [Non-Functional Requirements](https://raw.githubusercontent.com/dkharlanau/dkharlanau.github.io/main/agent-skills/skills/non-functional-requirements/SKILL.md) · Non-Functional Requirement Set
- [Operating Model Design](https://raw.githubusercontent.com/dkharlanau/dkharlanau.github.io/main/agent-skills/skills/operating-model-design/SKILL.md) · Operating Model Record
- [Solution Option Evaluation](https://raw.githubusercontent.com/dkharlanau/dkharlanau.github.io/main/agent-skills/skills/solution-option-evaluation/SKILL.md) · Solution Option Evaluation Record
- [Technical Debt Decision](https://raw.githubusercontent.com/dkharlanau/dkharlanau.github.io/main/agent-skills/skills/technical-debt-decision/SKILL.md) · Technical Debt Decision Record

### Learning publication

- [Learning Resource Publication](https://raw.githubusercontent.com/dkharlanau/dkharlanau.github.io/main/agent-skills/skills/learning-resource-publication/SKILL.md) · Validated learning metadata, Publication receipt, Written-versus-audio contract
- [Technical Podcast Editorial](https://raw.githubusercontent.com/dkharlanau/dkharlanau.github.io/main/agent-skills/skills/technical-podcast-editorial/SKILL.md) · Recording-ready manuscript, Ear-edit review, Teach-back

### Physical product

- [Prototype Review](https://raw.githubusercontent.com/dkharlanau/dkharlanau.github.io/main/agent-skills/skills/prototype-review/SKILL.md) · Board comparison, Safety and interface checks, Unpowered test plan

### Problem solving

- [TRIZ Digital Problem Solving](https://raw.githubusercontent.com/dkharlanau/dkharlanau.github.io/main/agent-skills/skills/triz-digital-problem-solving/SKILL.md) · Contradiction Record, System-Shape Options, Falsifiable Experiment

### Sap agent tools

- [SAP BP Replication](https://raw.githubusercontent.com/dkharlanau/dkharlanau.github.io/main/agent-skills/skills/sap-bp-replication/SKILL.md) · BP Replication Brief
- [SAP Evidence Collection](https://raw.githubusercontent.com/dkharlanau/dkharlanau.github.io/main/agent-skills/skills/sap-evidence-collection/SKILL.md) · Evidence Log
- [SAP IDoc Diagnostics](https://raw.githubusercontent.com/dkharlanau/dkharlanau.github.io/main/agent-skills/skills/sap-idoc-diagnostics/SKILL.md) · IDoc Evidence Checklist
- [SAP Incident Triage](https://raw.githubusercontent.com/dkharlanau/dkharlanau.github.io/main/agent-skills/skills/sap-incident-triage/SKILL.md) · Incident Brief
- [SAP Interface Monitoring](https://raw.githubusercontent.com/dkharlanau/dkharlanau.github.io/main/agent-skills/skills/sap-interface-monitoring/SKILL.md) · Interface Monitoring Checklist
- [SAP MCP Tool Selection](https://raw.githubusercontent.com/dkharlanau/dkharlanau.github.io/main/agent-skills/skills/sap-mcp-tool-selection/SKILL.md) · Tool Selection Record
- [SAP MDG Diagnostics](https://raw.githubusercontent.com/dkharlanau/dkharlanau.github.io/main/agent-skills/skills/sap-mdg-diagnostics/SKILL.md) · MDG Evidence Brief
- [SAP O2C Diagnostics](https://raw.githubusercontent.com/dkharlanau/dkharlanau.github.io/main/agent-skills/skills/sap-o2c-diagnostics/SKILL.md) · O2C Checklist
- [SAP P2P Diagnostics](https://raw.githubusercontent.com/dkharlanau/dkharlanau.github.io/main/agent-skills/skills/sap-p2p-diagnostics/SKILL.md) · P2P Checklist

### Sap ams

- [Change Impact Analysis](https://raw.githubusercontent.com/dkharlanau/dkharlanau.github.io/main/agent-skills/skills/change-impact-analysis/SKILL.md) · Change Impact Assessment, Affected Component List, Test Plan
- [Incident Triage](https://raw.githubusercontent.com/dkharlanau/dkharlanau.github.io/main/agent-skills/skills/incident-triage/SKILL.md) · Incident Triage Record, Owner Assignment Note, Containment Log
- [Operational Knowledge Capture](https://raw.githubusercontent.com/dkharlanau/dkharlanau.github.io/main/agent-skills/skills/operational-knowledge-capture/SKILL.md) · Operational Knowledge Capture Note, Updated Runbook, Stakeholder Notification
- [Recurring Ticket Pattern Analysis](https://raw.githubusercontent.com/dkharlanau/dkharlanau.github.io/main/agent-skills/skills/recurring-ticket-pattern-analysis/SKILL.md) · Recurring Ticket Pattern Analysis Report, Business Case Summary, Prevention Proposal
- [Root Cause Analysis](https://raw.githubusercontent.com/dkharlanau/dkharlanau.github.io/main/agent-skills/skills/root-cause-analysis/SKILL.md) · Root Cause Analysis Note, Remediation Backlog Item, Prevention Control Proposal
- [SAP Fiori Troubleshooting](https://raw.githubusercontent.com/dkharlanau/dkharlanau.github.io/main/agent-skills/skills/sap-fiori-troubleshooting/SKILL.md) · Fiori Troubleshooting Record, Evidence Handoff Note

### Sap data governance

- [SAP MDG Domain Solution Design](https://raw.githubusercontent.com/dkharlanau/dkharlanau.github.io/main/agent-skills/skills/sap-mdg-domain-solution-design/SKILL.md) · SAP MDG Domain Solution Design, MDG Grain and Ownership Map, MDG Distribution and Business Proof Plan
- [SAP MDG Lineage Analysis](https://raw.githubusercontent.com/dkharlanau/dkharlanau.github.io/main/agent-skills/skills/sap-mdg-lineage-analysis/SKILL.md) · MDG Lineage & Impact Trace, MDG Model Change Impact Record

### Site maintenance

- [Article Evidence Review](https://raw.githubusercontent.com/dkharlanau/dkharlanau.github.io/main/agent-skills/skills/article-evidence-review/SKILL.md) · Mechanism brief, Evidence gaps, Focused test result
- [Site Layout Regression](https://raw.githubusercontent.com/dkharlanau/dkharlanau.github.io/main/agent-skills/skills/site-layout-regression/SKILL.md) · Rendered comparison, Layout findings, Verification limits
- [Visual Study Authoring](https://raw.githubusercontent.com/dkharlanau/dkharlanau.github.io/main/agent-skills/skills/visual-study-authoring/SKILL.md) · Worked example, Comparison table, Reader question

### Solution architecture

- [Data Architecture Selection](https://raw.githubusercontent.com/dkharlanau/dkharlanau.github.io/main/agent-skills/skills/data-architecture-selection/SKILL.md) · Data Architecture Decision Pack, Architecture Decision Record, Validation Plan
