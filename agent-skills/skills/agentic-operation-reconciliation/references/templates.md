# Reconciliation record

## Intent
Business operation | effect key | approved action | resource | destination | request fingerprint | owner | deadline

## Attempt and receipt register
Attempt ID | time | operation ID | tool/adapter | response status | receipt reference | evidence provenance | scope match

## Target evidence
Authoritative source | query time | consistency window | identity verified | expected state | observed state | completeness | limitation

## Conclusion
CONFIRMED / ABSENT / PARTIAL / CONFLICT / UNKNOWN | discriminating evidence | duplicates checked | risk | next permitted step | owner | next observation | stop/resume condition

## Regression witness
Synthetic case | invariant | expected action sequence | expected target effect | evidence needed | failure injection

Never record private customer payloads, credentials or unrestricted logs in portable examples.
