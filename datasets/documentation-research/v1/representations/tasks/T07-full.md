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
