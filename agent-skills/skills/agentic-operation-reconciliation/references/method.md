# Reconcile business effects, not messages

Think in three layers: attempted communication, executor receipt and authoritative business effect. They may disagree. Record each layer with timestamps and identity. Correlate by the actual operation contract, not a fuzzy title or model-generated reference.

An unavailable read is UNKNOWN. A negative read supports ABSENT only if its source, scope, freshness, consistency window and retention are sufficient. If evidence confirms the exact expected postcondition, classify CONFIRMED; if only a subset holds, classify PARTIAL. If the same key binds to another intent, classify CONFLICT.

A retry is a new attempt under the same stable intent only if the downstream contract permits it. An operation key is not useful unless the receiver durably binds it to the payload and handles races. Never infer exactly-once semantics from a transport success code. Check approval validity before even proposing a retry.

Compensating an effect can itself cause a business side effect. Route to the owner; do not call it an automatic rollback. Preserve an audit trail and convert the discovered failure into a regression case with an independent oracle.

Use agentic-operations-runbook to design the lifecycle before incidents, and ai-agent-authority-design when approval or scope is unclear.
