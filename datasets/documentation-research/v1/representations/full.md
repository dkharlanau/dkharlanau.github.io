# COM-APPROVAL — Order approval threshold

This is an invented documentation example for a reproducible experiment. It is not a product specification or a production policy.

## Purpose

Give an order reviewer a clear boundary for when an external order needs an additional approval in the example market.

## Declared contract

Domain: commerce

Scope: market=DE; environment=production; release=2026.1

Rule: amount >= 10000 EUR | match: APPROVAL_REQUIRED | otherwise: NO_APPROVAL_REQUIRED

Exception: internal_order = true | result: EXEMPT

Dependencies: none

Owner: Commerce policy owner

Source: POL-COM-APPROVAL | revision: 1

Effective: 2026-12-01 | review by: 2027-03-01

Status: synthetic contract; actual runtime NOT_TESTED.

## Reasoning

A threshold is useful only when the amount basis, currency, comparison operator, and exception are visible together. A reference to a threshold without these conditions can lead to a different decision.

## Worked example

An external order for EUR 12,000 needs approval. An order for exactly EUR 10,000 also needs approval. An internal order is exempt under this invented policy.

## Limits and open questions

The amount is an input to this example; tax calculation, credit checks, exchange rates, and the identity of an approver are not modeled. This is not standard SAP behavior.

The rule and all values in this document are synthetic. Discuss an unclear case with the named owner before adapting it.

---

# COM-RETURNS — Return review window

This is an invented documentation example for a reproducible experiment. It is not a product specification or a production policy.

## Purpose

Help a support agent decide whether a return can enter the ordinary review process for the example sales channel.

## Declared contract

Domain: commerce

Scope: market=DE; environment=production; release=2026.1

Rule: age_days <= 30 days | match: RETURN_REVIEW_ALLOWED | otherwise: RETURN_WINDOW_EXPIRED

Exception: special_contract = true | result: MANUAL_REVIEW

Dependencies: none

Owner: Commerce policy owner

Source: POL-COM-RETURNS | revision: 1

Effective: 2026-12-01 | review by: 2027-03-01

Status: synthetic contract; actual runtime NOT_TESTED.

## Reasoning

The age boundary includes day thirty. A special customer agreement requires a separate review because the generic window does not describe its terms. Eligibility for review is not a promise to issue a refund.

## Worked example

A request received after twelve days can be reviewed. Day thirty is still inside the window. Day thirty-one is outside it unless an authorized agreement is checked.

## Limits and open questions

The example does not calculate age from timestamps or interpret local consumer law. Product condition, fraud checks, refund amounts, and final approval remain outside the model.

The rule and all values in this document are synthetic. Discuss an unclear case with the named owner before adapting it.

---

# COM-RELEASE — Review delayed orders

This is an invented documentation example for a reproducible experiment. It is not a product specification or a production policy.

## Purpose

Identify delayed orders for an expediter to review without treating the age of an order as permission to release it.

## Declared contract

Domain: commerce

Scope: market=DE; environment=production; release=2026.1

Rule: order_age > 2 days | match: EXPEDITE_REVIEW | otherwise: KEEP_STANDARD_QUEUE

Exception: payment_hold = true | result: DO_NOT_EXPEDITE

Dependencies: COM-APPROVAL

Owner: Commerce policy owner

Source: POL-COM-RELEASE | revision: 1

Effective: 2026-12-01 | review by: 2027-03-01

Status: synthetic contract; actual runtime NOT_TESTED.

## Reasoning

An order older than two days enters a review queue. An active payment hold overrides that route. The separate approval contract must also be checked; the age rule does not replace it.

## Worked example

An order aged three days enters expedite review. An order aged exactly two days stays in the standard queue. A payment hold prevents expedition in either case.

## Limits and open questions

The rule does not reserve stock, change a delivery date, release a credit block, or bypass another approval. Its dependency is related required context, not a second outcome silently evaluated by this prototype.

The rule and all values in this document are synthetic. Discuss an unclear case with the named owner before adapting it.

---

# API-RATE — Shared API request limit

This is an invented documentation example for a reproducible experiment. It is not a product specification or a production policy.

## Purpose

Explain a shared-plan request limit so support and integration teams can reason about an example client configuration.

## Declared contract

Domain: saas

Scope: market=GLOBAL; environment=production; release=2026.1

Rule: requests_per_minute > 120 requests/min | match: THROTTLE | otherwise: WITHIN_LIMIT

Exception: dedicated_plan = true | result: USE_PLAN_CONTRACT

Dependencies: none

Owner: Saas policy owner

Source: POL-API-RATE | revision: 1

Effective: 2026-12-01 | review by: 2027-03-01

Status: synthetic contract; actual runtime NOT_TESTED.

## Reasoning

The numeric input is the count in one already defined measurement window. Requests above the boundary are throttled. Dedicated plans use their own contract and must not inherit a default silently.

## Worked example

A count of two hundred requests exceeds the limit. A count of exactly one hundred and twenty is still inside it. A dedicated-plan client is routed to its own contract.

## Limits and open questions

Window alignment, burst handling, distributed counters, concurrency, and the exact HTTP response are not implemented. This is an invented product policy, not a claim about a cloud provider.

The rule and all values in this document are synthetic. Discuss an unclear case with the named owner before adapting it.

---

# API-RETRY — Retry attempt limit

This is an invented documentation example for a reproducible experiment. It is not a product specification or a production policy.

## Purpose

Show a bounded retry decision for a caller that already knows the operation and its current attempt number.

## Declared contract

Domain: saas

Scope: market=GLOBAL; environment=production; release=2026.1

Rule: attempt_number <= 3 attempts | match: RETRY_ALLOWED | otherwise: STOP_RETRYING

Exception: unsafe_operation = true | result: DO_NOT_RETRY

Dependencies: API-RATE

Owner: Saas policy owner

Source: POL-API-RETRY | revision: 1

Effective: 2026-12-01 | review by: 2027-03-01

Status: synthetic contract; actual runtime NOT_TESTED.

## Reasoning

A permitted attempt must also respect the shared API limit. An operation classified as unsafe must not be repeated through this generic rule. The caller must supply that classification explicitly.

## Worked example

Attempts two and three can proceed in the numeric model. Attempt four stops. If the operation is unsafe, the exception prevents a retry even on attempt one.

## Limits and open questions

The model does not establish idempotency, inspect HTTP methods, schedule a backoff, or prove that a prior request failed. An incorrect unsafe-operation flag remains an input-quality risk.

The rule and all values in this document are synthetic. Discuss an unclear case with the named owner before adapting it.

---

# API-RETENTION — Retention review threshold

This is an invented documentation example for a reproducible experiment. It is not a product specification or a production policy.

## Purpose

Make an example retention threshold visible while keeping deletion approval separate from a calculated age.

## Declared contract

Domain: saas

Scope: market=GLOBAL; environment=production; release=2026.1

Rule: age_days > 30 days | match: DELETE_ELIGIBLE | otherwise: KEEP_DATA

Exception: legal_hold = true | result: KEEP_ON_HOLD

Dependencies: none

Owner: Saas policy owner

Source: POL-API-RETENTION | revision: 1

Effective: 2026-12-01 | review by: 2027-03-01

Status: synthetic contract; actual runtime NOT_TESTED.

## Reasoning

Records older than thirty days become eligible for a deletion workflow. A known hold takes priority. If the hold status is unknown, a reviewer needs evidence before using the numeric outcome.

## Worked example

At forty-five days a record is eligible for the workflow. At thirty days it is kept. A record on hold is kept regardless of its age in this model.

## Limits and open questions

The example is not legal advice or a recommended retention period. It does not delete anything, discover hold obligations, or validate geographic residency and contractual commitments.

The rule and all values in this document are synthetic. Discuss an unclear case with the named owner before adapting it.

---

# DATA-NULLS — Required-field quality gate

This is an invented documentation example for a reproducible experiment. It is not a product specification or a production policy.

## Purpose

Explain when an example data batch should be quarantined because too many required values are missing.

## Declared contract

Domain: data

Scope: market=EU; environment=production; release=2026.1

Rule: null_rate > 0.5 percent | match: QUARANTINE | otherwise: QUALITY_GATE_PASSED

Exception: approved_backfill = true | result: MANUAL_REVIEW

Dependencies: none

Owner: Data policy owner

Source: POL-DATA-NULLS | revision: 1

Effective: 2026-12-01 | review by: 2027-03-01

Status: synthetic contract; actual runtime NOT_TESTED.

## Reasoning

The unit is percent, so the threshold means half of one percent. A fraction such as 0.005 is not an interchangeable input without an explicit conversion. Approved backfills follow a review route.

## Worked example

A batch at one percent is quarantined. A batch at exactly 0.5 percent passes this single quality gate. A backfill goes to manual review rather than receiving a silent pass.

## Limits and open questions

The prototype receives a precomputed rate. It does not count rows, validate the denominator, assess bias, or prove that records with populated fields are correct.

The rule and all values in this document are synthetic. Discuss an unclear case with the named owner before adapting it.

---

# DATA-FRESH — Publication freshness gate

This is an invented documentation example for a reproducible experiment. It is not a product specification or a production policy.

## Purpose

State the allowed age of data before a publisher considers it fresh enough for the example consumer.

## Declared contract

Domain: data

Scope: market=EU; environment=production; release=2026.1

Rule: age_hours <= 6 hours | match: FRESHNESS_GATE_PASSED | otherwise: STALE

Exception: maintenance_window = true | result: PUBLISH_BLOCKED

Dependencies: DATA-NULLS

Owner: Data policy owner

Source: POL-DATA-FRESH | revision: 1

Effective: 2026-12-01 | review by: 2027-03-01

Status: synthetic contract; actual runtime NOT_TESTED.

## Reasoning

Fresh data can still be incorrect, which is why the quality-gate contract is required context. A maintenance window blocks publication even if the age is acceptable. Passing freshness alone does not authorize publication.

## Worked example

Data aged two hours passes the freshness condition. Exactly six hours also passes. At 6.01 hours the data is stale. The maintenance exception overrides those comparisons.

## Limits and open questions

The model does not inspect lineage, synchronize clocks, or check the upstream system. It evaluates a supplied age and keeps dependency decisions separate.

The rule and all values in this document are synthetic. Discuss an unclear case with the named owner before adapting it.

---

# DATA-LATE — Late-arrival replay window

This is an invented documentation example for a reproducible experiment. It is not a product specification or a production policy.

## Purpose

Help an operator understand which late-arriving data falls inside an invented automatic replay window.

## Declared contract

Domain: data

Scope: market=EU; environment=production; release=2026.1

Rule: lateness_minutes <= 90 minutes | match: AUTOMATIC_REPLAY_ALLOWED | otherwise: MANUAL_REPLAY_REVIEW

Exception: corrupt_archive = true | result: DO_NOT_REPLAY

Dependencies: DATA-NULLS

Owner: Data policy owner

Source: POL-DATA-LATE | revision: 1

Effective: 2026-12-01 | review by: 2027-03-01

Status: synthetic contract; actual runtime NOT_TESTED.

## Reasoning

A bounded window limits the amount of historical work a routine replay may touch. A corrupt archive must not be replayed. The quality contract remains a separate prerequisite for data publication.

## Worked example

An event sixty minutes late is inside the window. Exactly ninety minutes is also inside it. Ninety-one minutes needs manual review. A corrupt archive stops replay regardless of age.

## Limits and open questions

This rule does not implement event time, a watermark, duplicate removal, transactional writes, or replay recovery. No pipeline is connected to the demonstrator.

The rule and all values in this document are synthetic. Discuss an unclear case with the named owner before adapting it.

---

# OPS-QUEUE — Queue backlog investigation

This is an invented documentation example for a reproducible experiment. It is not a product specification or a production policy.

## Purpose

Make an example investigation threshold available to an operator without describing every queue increase as an incident.

## Declared contract

Domain: operations

Scope: market=EU; environment=production; release=2026.1

Rule: backlog > 500 jobs | match: INVESTIGATE_BACKLOG | otherwise: NORMAL_QUEUE

Exception: planned_load_test = true | result: FOLLOW_LOAD_PLAN

Dependencies: none

Owner: Operations policy owner

Source: POL-OPS-QUEUE | revision: 1

Effective: 2026-12-01 | review by: 2027-03-01

Status: synthetic contract; actual runtime NOT_TESTED.

## Reasoning

The metric is a count of waiting jobs at a chosen observation time. A planned load test uses an approved load plan. That exception prevents a generic threshold from becoming an inappropriate automated response.

## Worked example

A backlog of eight hundred jobs calls for investigation. Exactly five hundred does not cross the boundary. During a planned load test the operator follows the load plan.

## Limits and open questions

Queue age, arrival rate, priority, service capacity, and customer impact are not modeled. The outcome is an investigation route, not a decision to restart a service or scale capacity.

The rule and all values in this document are synthetic. Discuss an unclear case with the named owner before adapting it.

---

# OPS-BACKUP — Backup age check

This is an invented documentation example for a reproducible experiment. It is not a product specification or a production policy.

## Purpose

Separate the age of an example backup from evidence that the backup can be restored.

## Declared contract

Domain: operations

Scope: market=EU; environment=production; release=2026.1

Rule: backup_age <= 24 hours | match: BACKUP_AGE_ACCEPTABLE | otherwise: BACKUP_TOO_OLD

Exception: restore_test_failed = true | result: BACKUP_UNTRUSTED

Dependencies: none

Owner: Operations policy owner

Source: POL-OPS-BACKUP | revision: 1

Effective: 2026-12-01 | review by: 2027-03-01

Status: synthetic contract; actual runtime NOT_TESTED.

## Reasoning

A recent backup may still be unusable. A known failed restore test overrides the age result. The numeric check offers one bounded signal to an operator, not a recovery guarantee.

## Worked example

A twelve-hour-old backup passes the age check. A backup exactly twenty-four hours old also passes. At twenty-five hours it is too old for this invented rule.

## Limits and open questions

The prototype does not create, inspect, or restore a backup. Completeness, encryption access, integrity, recovery time, and the latest successful recovery test remain separate evidence.

The rule and all values in this document are synthetic. Discuss an unclear case with the named owner before adapting it.

---

# OPS-FAILOVER — Failover lag precondition

This is an invented documentation example for a reproducible experiment. It is not a product specification or a production policy.

## Purpose

Make one lag precondition for an example failover review explicit without presenting it as a complete failover runbook.

## Declared contract

Domain: operations

Scope: market=EU; environment=production; release=2026.1

Rule: replication_lag <= 60 seconds | match: FAILOVER_CHECK_ALLOWED | otherwise: LAG_TOO_HIGH

Exception: active_migration = true | result: DO_NOT_FAILOVER

Dependencies: OPS-BACKUP

Owner: Operations policy owner

Source: POL-OPS-FAILOVER | revision: 1

Effective: 2026-12-01 | review by: 2027-03-01

Status: synthetic contract; actual runtime NOT_TESTED.

## Reasoning

A replica within the threshold can enter the next checks. An active migration blocks this route. Backup evidence must be inspected separately because a small replication lag does not establish recoverability.

## Worked example

A lag of thirty seconds passes this condition. Exactly sixty seconds also passes. At sixty-one seconds the lag is too high. An active migration prevents failover review through this path.

## Limits and open questions

The model does not move traffic, fence a primary, guarantee consistency, verify backup dependencies, or handle a split-brain condition. An operator still needs the complete approved runbook.

The rule and all values in this document are synthetic. Discuss an unclear case with the named owner before adapting it.
