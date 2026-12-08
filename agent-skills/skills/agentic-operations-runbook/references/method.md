# Design the operating loop

Begin with one business job, one measurable postcondition and one owner. Define the eligibility denominator independently of model decisions. Compare direct rules, an evidence-gathering agent and a bounded executor. Add an agent only at the decision that actually needs adaptation.

Separate authority from orchestration: the authority record defines what may be done; this runbook defines how the permitted action is performed, observed and recovered. Approval must bind the exact action, resource, scope, version and expiry. Any changed intent requires a new policy decision.

Represent transitions as OBSERVED, EVIDENCE_READY, PROPOSED, DENIED, APPROVAL_REQUIRED, EXECUTING, ACKNOWLEDGED, VERIFIED, UNKNOWN, ESCALATED. These are suggested states, not a mandatory protocol. Acknowledgement is not verification. Unknown operations need a durable owner and next check.

Set a budget by operation: maximum attempts, elapsed deadline, model and tool calls, blast radius. Retry only according to the downstream contract. A new ID for an ambiguous attempt can duplicate effects. Define quarantine, containment, recovery and review before launch.

Measure both usefulness and safety; verified resolution, escalation correctness, duplicates, unauthorized effects, unknown backlog age, cost and time to confirmed outcome. Preserve critical failures even if a candidate is faster or cheaper. Do not invent thresholds without an owner and baseline.

Related method: use ai-agent-authority-design to establish permission, ai-evaluation-guardrail-testing for release cases, operational-metrics-alert-triage for alert ownership, and agentic-operation-reconciliation for ambiguous effects.
