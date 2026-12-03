# COM-APPROVAL — Order approval threshold

Domain: commerce

Scope: market=DE; environment=production; release=2026.1

Rule: amount >= 10000 EUR | match: APPROVAL_REQUIRED | otherwise: NO_APPROVAL_REQUIRED

Exception: internal_order = true | result: EXEMPT

Dependencies: none

Owner: Commerce policy owner

Source: POL-COM-APPROVAL | revision: 1

Effective: 2026-12-01 | review by: 2027-03-01

Status: synthetic contract; actual runtime NOT_TESTED.

---

# COM-RETURNS — Return review window

Domain: commerce

Scope: market=DE; environment=production; release=2026.1

Rule: age_days <= 30 days | match: RETURN_REVIEW_ALLOWED | otherwise: RETURN_WINDOW_EXPIRED

Exception: special_contract = true | result: MANUAL_REVIEW

Dependencies: none

Owner: Commerce policy owner

Source: POL-COM-RETURNS | revision: 1

Effective: 2026-12-01 | review by: 2027-03-01

Status: synthetic contract; actual runtime NOT_TESTED.

---

# COM-RELEASE — Review delayed orders

Domain: commerce

Scope: market=DE; environment=production; release=2026.1

Rule: order_age > 2 days | match: EXPEDITE_REVIEW | otherwise: KEEP_STANDARD_QUEUE

Exception: payment_hold = true | result: DO_NOT_EXPEDITE

Dependencies: COM-APPROVAL

Owner: Commerce policy owner

Source: POL-COM-RELEASE | revision: 1

Effective: 2026-12-01 | review by: 2027-03-01

Status: synthetic contract; actual runtime NOT_TESTED.

---

# API-RATE — Shared API request limit

Domain: saas

Scope: market=GLOBAL; environment=production; release=2026.1

Rule: requests_per_minute > 120 requests/min | match: THROTTLE | otherwise: WITHIN_LIMIT

Exception: dedicated_plan = true | result: USE_PLAN_CONTRACT

Dependencies: none

Owner: Saas policy owner

Source: POL-API-RATE | revision: 1

Effective: 2026-12-01 | review by: 2027-03-01

Status: synthetic contract; actual runtime NOT_TESTED.

---

# API-RETRY — Retry attempt limit

Domain: saas

Scope: market=GLOBAL; environment=production; release=2026.1

Rule: attempt_number <= 3 attempts | match: RETRY_ALLOWED | otherwise: STOP_RETRYING

Exception: unsafe_operation = true | result: DO_NOT_RETRY

Dependencies: API-RATE

Owner: Saas policy owner

Source: POL-API-RETRY | revision: 1

Effective: 2026-12-01 | review by: 2027-03-01

Status: synthetic contract; actual runtime NOT_TESTED.

---

# API-RETENTION — Retention review threshold

Domain: saas

Scope: market=GLOBAL; environment=production; release=2026.1

Rule: age_days > 30 days | match: DELETE_ELIGIBLE | otherwise: KEEP_DATA

Exception: legal_hold = true | result: KEEP_ON_HOLD

Dependencies: none

Owner: Saas policy owner

Source: POL-API-RETENTION | revision: 1

Effective: 2026-12-01 | review by: 2027-03-01

Status: synthetic contract; actual runtime NOT_TESTED.

---

# DATA-NULLS — Required-field quality gate

Domain: data

Scope: market=EU; environment=production; release=2026.1

Rule: null_rate > 0.5 percent | match: QUARANTINE | otherwise: QUALITY_GATE_PASSED

Exception: approved_backfill = true | result: MANUAL_REVIEW

Dependencies: none

Owner: Data policy owner

Source: POL-DATA-NULLS | revision: 1

Effective: 2026-12-01 | review by: 2027-03-01

Status: synthetic contract; actual runtime NOT_TESTED.

---

# DATA-FRESH — Publication freshness gate

Domain: data

Scope: market=EU; environment=production; release=2026.1

Rule: age_hours <= 6 hours | match: FRESHNESS_GATE_PASSED | otherwise: STALE

Exception: maintenance_window = true | result: PUBLISH_BLOCKED

Dependencies: DATA-NULLS

Owner: Data policy owner

Source: POL-DATA-FRESH | revision: 1

Effective: 2026-12-01 | review by: 2027-03-01

Status: synthetic contract; actual runtime NOT_TESTED.

---

# DATA-LATE — Late-arrival replay window

Domain: data

Scope: market=EU; environment=production; release=2026.1

Rule: lateness_minutes <= 90 minutes | match: AUTOMATIC_REPLAY_ALLOWED | otherwise: MANUAL_REPLAY_REVIEW

Exception: corrupt_archive = true | result: DO_NOT_REPLAY

Dependencies: DATA-NULLS

Owner: Data policy owner

Source: POL-DATA-LATE | revision: 1

Effective: 2026-12-01 | review by: 2027-03-01

Status: synthetic contract; actual runtime NOT_TESTED.

---

# OPS-QUEUE — Queue backlog investigation

Domain: operations

Scope: market=EU; environment=production; release=2026.1

Rule: backlog > 500 jobs | match: INVESTIGATE_BACKLOG | otherwise: NORMAL_QUEUE

Exception: planned_load_test = true | result: FOLLOW_LOAD_PLAN

Dependencies: none

Owner: Operations policy owner

Source: POL-OPS-QUEUE | revision: 1

Effective: 2026-12-01 | review by: 2027-03-01

Status: synthetic contract; actual runtime NOT_TESTED.

---

# OPS-BACKUP — Backup age check

Domain: operations

Scope: market=EU; environment=production; release=2026.1

Rule: backup_age <= 24 hours | match: BACKUP_AGE_ACCEPTABLE | otherwise: BACKUP_TOO_OLD

Exception: restore_test_failed = true | result: BACKUP_UNTRUSTED

Dependencies: none

Owner: Operations policy owner

Source: POL-OPS-BACKUP | revision: 1

Effective: 2026-12-01 | review by: 2027-03-01

Status: synthetic contract; actual runtime NOT_TESTED.

---

# OPS-FAILOVER — Failover lag precondition

Domain: operations

Scope: market=EU; environment=production; release=2026.1

Rule: replication_lag <= 60 seconds | match: FAILOVER_CHECK_ALLOWED | otherwise: LAG_TOO_HIGH

Exception: active_migration = true | result: DO_NOT_FAILOVER

Dependencies: OPS-BACKUP

Owner: Operations policy owner

Source: POL-OPS-FAILOVER | revision: 1

Effective: 2026-12-01 | review by: 2027-03-01

Status: synthetic contract; actual runtime NOT_TESTED.
