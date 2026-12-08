# Examples (synthetic)

Lost response: OP-42 times out. Target read confirms the intended effect and matches identity. Conclusion CONFIRMED; do not replay.

Unavailable target: OP-43 times out and verification is unavailable. Conclusion UNKNOWN; no blind retry. Assign the owner and next observation window.

False success: ACK exists, but the only target read is stale. Conclusion UNKNOWN, not ABSENT. Acquire a reliable read before considering a retry.

Conflict: an existing effect key maps to a different resource. Conclusion CONFLICT; contain and escalate, preserve both intent records.

Transfer: CI says a job ran, but an agent cannot establish the revision or actual check results. Record UNKNOWN release evidence. Do not call the candidate verified.
