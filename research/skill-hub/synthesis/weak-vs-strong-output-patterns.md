---
topics: ["skill-hub", "weak-vs-strong-output-patterns"]
title: "Weak vs. Strong Output Patterns: Synthetic Templates"
robots: noindex
sitemap: false
last_reviewed_at: "2026-12-10"
review_method: agent_source_review
---

# Weak vs. Strong Output Patterns

A practical takeaway is to remove the suggested answer and ask a second reader whether the remaining evidence still supports the same decision.

> Internal examples, not a public guide. Every stronger example below is a synthetic template. Bracketed fields must be filled with verified project evidence and approved local policy. No example describes a real person, incident, system, decision, metric, or threshold.

## Data governance recommendation

### Weak

> Implement data governance. Create policies and assign owners.

### Stronger template

> - **Decision requested:** [specific governance decision]
> - **Scope:** [data domains, systems, and business processes]
> - **Current evidence:** [observed gap, source, date, and affected process]
> - **Options considered:** [options, including the status quo]
> - **Proposed ownership:** [roles named by the approved governance model]
> - **Pilot boundary:** [scope and duration chosen for this case]
> **Expansion check:** [measures, owners, and acceptance criteria]

The template asks for evidence and a bounded decision without prescribing a universal pilot length, role model, or control.

## Acceptance criteria

### Weak

> The user should be able to log in. The system should be fast and secure.

### Stronger template

> - **Story:** As [user], I need [capability] so that [outcome].
> - **Given** [starting condition], **when** [action], **then** [observable result].
> - **Given** [error or boundary condition], **when** [action], **then** [safe and observable response].
> **Performance target:** [measurable target from the applicable service requirement].
> **Security and accessibility checks:** [requirements and versions approved for this service].

Do not invent authentication lockout rules, latency targets, or notification behavior. Obtain them from the service requirements, threat assessment, and applicable policy.

## Architecture decision record

### Weak

> We chose [technology] because it is scalable.

### Stronger template

> - **Decision:** [one specific choice]
> - **Status, date, owner:** [current values]
> - **Context:** [verified problem, constraints, and evidence]
> - **Options:** [credible alternatives and the status quo]
> - **Decision drivers:** [measurable or otherwise reviewable needs]
> - **Consequences:** [benefits, costs, risks, and operational work]
> - **Validation:** [tests or evidence that would confirm the decision is working]

A technology choice does not by itself establish scalability, compliance, resilience, or an audit trail. State those outcomes only when the design and evidence support them.

## Incident triage brief

### Weak

> There is an outage. We are looking into it. We will update soon.

### Stronger template

> - **Service and scope:** [verified affected service, users, and region]
> - **Severity:** [classification under the organization's incident policy]
> - **Impact and evidence:** [measured effect, source, and observation time]
> - **Known / unknown:** [confirmed facts and open questions]
> - **Incident roles:** [assigned roles, not assumed names]
> - **Current action and owner:** [specific mitigation or investigation step]
> - **Next update:** [time and time zone, or the event that will trigger an update]
> **Decision or help needed:** [request, owner, and deadline, if any]

Keep suspected causes separate from confirmed findings. Never fabricate impact numbers, a severity, a root cause, an owner, or a status-page update.

## Agent tool-use instruction

### Weak

> Use search to find information and calculate if needed.

### Stronger template

> - **Tool:** [name and contract]
> - **Use when:** [conditions that require this tool]
> - **Inputs:** [required and optional fields, types, constraints, and examples]
> - **Do not use when:** [known exclusions]
> - **Failure handling:** [empty, ambiguous, partial, or unavailable results]
> - **Validation:** [how to confirm the result is relevant and complete]
> **User-facing behavior:** [what to disclose or ask when the tool cannot answer]

Do not add arbitrary query-length or result-count limits unless the actual tool contract or measured system behavior requires them.

## Risk triage

### Weak

> This project has some risks. We should monitor them.

### Stronger template

> | Field | Entry |
> |---|---|
> | Risk statement | Because [cause], [uncertain event] may occur, affecting [objective]. |
> | Evidence and assumptions | [source, observation date, and unresolved assumption] |
> | Likelihood and impact | [rating using the organization's defined scales] |
> | Treatment and owner | [action, accountable role, and due date] |
> | Review trigger | [date or event that should cause reassessment] |
> | Escalation threshold | [approved risk-appetite or policy threshold] |

Do not invent numeric scores, risk-appetite limits, treatment deadlines, or named owners. A scoring scale and escalation rule must come from the organization's approved framework.

## Review rule

These templates improve structure only. They do not establish that the underlying facts are true, that a proposed control is safe, or that a decision is appropriate. Review claims against their sources and local policy before using an example as guidance or publishing it.
