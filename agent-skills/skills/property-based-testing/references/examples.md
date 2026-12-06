# Examples

## Migration patch
Good: for every authorized changed field, emit its proposed value; never emit an unauthorized or unchanged field. Generate independent current and proposed records, including empty strings. Bad: assert only that the output is a dictionary or contains no forbidden fields; an empty result passes.

## Agent review ticket
Good: an authorized new operation ID creates one receipt, a same-payload replay creates none, a conflicting replay is rejected, and denied requests do not change the snapshot. Generate a small ID domain to induce collisions; compare the observed queue with a separate reference model after each action. Bad: use a fresh UUID for every generated request and check only the status.

## Counterexample handoff
If a mutation drops a deliberately empty value, preserve the specific failing record and check that the repaired implementation passes. Do not assert exact model prose for a nondeterministic task; use bounded contract checks and separate quality evals. A sequential mock is not proof of remote exactly-once execution.
