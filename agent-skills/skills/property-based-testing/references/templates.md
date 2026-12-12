# Property Test Record

| Field | Evidence |
| --- | --- |
| Contract and owner | Accepted rule; assumptions; scope |
| Property | What is preserved, changed, rejected or related |
| Oracle | Independent contract or reference; reason to trust it |
| Strategy | Valid/invalid domain, collision rate, bounds, exclusions |
| Environment | Revision, runtime, package versions, isolation, budget |
| Baseline | Command, exit code, observed result or NOT RUN |
| Mutation | Deliberate fault, expected detection, actual result |
| Counterexample | Small sanitized input, regression path, root cause |
| Limits | Untested states, integrations, concurrency, unknowns |
| Decision | Fix, investigate, hold or retain baseline |

Do not replace missing evidence with an estimated test count. Record failed or blocked execution explicitly.
