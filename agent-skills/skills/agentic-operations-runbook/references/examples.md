# Examples (synthetic)

Good: one integration message, known transient error, current failure state, a deterministic policy allows replay, effect key tied to message and destination, independent target read verifies delivery. If a response disappears, stop and invoke reconciliation.

Bad: "Retry every failed customer update until the agent says success." It has no scope, proof, deadline or duplicate-effect protection.

Transfer: a repository-maintenance agent checks open work before preparing a draft PR, records exact revision and CI results, and stops before merge unless separately authorized. Missing CI is UNKNOWN, not PASS.

Routing contrast: a request to design permissions should invoke ai-agent-authority-design. An incident after a lost response should invoke agentic-operation-reconciliation. A request to decide the operating sequence, stop criteria and recovery plan invokes this skill.
