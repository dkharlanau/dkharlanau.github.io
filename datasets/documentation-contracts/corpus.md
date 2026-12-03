# Synthetic documentation corpus

<!-- record:COM-RET -->
# COM-RET — Physical goods return window

This policy explains when a customer may return a physical item bought through the demonstration shop. The support team uses the delivery date and the condition of the item when opening a return.

## Responsibility and provenance

Source: SYN-COM-RET at revision 3.

Status: approved.

Effective from: 2026-11-01.

Owner: Returns operations.

## Decision rules

- This rule covers physical goods sold by the demonstration shop in the EU.
- Accept return requests received within 30 calendar days of delivery, including day 30.
- The item must be unused and include its original accessories.
- Personalized items require manual review and must not be auto-approved.
- Count days from confirmed delivery, not the order or payment date.

## Why this rule exists

The window starts at delivery rather than payment because shipping times vary. Exceptions need to remain visible when an agent gives a short answer. This is a fictional shop policy, not a statement of consumer law.

## Worked example

An unused item delivered on 1 November can be requested for return on day 30. A personalized item follows a separate review route even when the request is inside the window.

<!-- record:COM-REF -->
# COM-REF — Refund execution after a return

A return approval and a money movement are separate steps. This rule describes what the demonstration shop does after the warehouse accepts a returned item.

## Responsibility and provenance

Source: SYN-COM-REF at revision 1.

Status: approved.

Effective from: 2026-11-01.

Owner: Payments operations.

## Decision rules

- This rule covers refunds for accepted physical-goods returns.
- Start the refund clock only after warehouse acceptance of the return.
- Issue the refund within 5 business days after warehouse acceptance.
- Refund to the original payment method.
- An active fraud review suspends the refund clock until release.
- Return eligibility is governed by COM-RET.

## Why this rule exists

A promised payment date can mislead customers if the warehouse has not inspected the item. Keeping the acceptance event separate from the customer request helps support explain the current state.

## Worked example

The warehouse accepts a return on Monday. The payment team schedules the refund within five business days; a fraud review can suspend that schedule.

<!-- record:COM-SHIP -->
# COM-SHIP — Free shipping threshold

The demonstration shop displays a free-shipping offer during checkout. The offer is computed after discounts so the customer sees the same basket amount that checkout evaluates.

## Responsibility and provenance

Source: SYN-COM-SHIP at revision 1.

Status: approved.

Effective from: 2026-11-01.

Owner: Fulfilment operations.

## Decision rules

- This offer covers mainland EU delivery routes for physical goods.
- Free shipping applies when the basket value after discounts is >= 75 EUR.
- Use EUR and exclude gift-card purchases from the qualifying basket value.
- Island destinations require a separate shipping quote.
- A qualifying basket of exactly 75 EUR receives free shipping.

## Why this rule exists

Using an exact inclusive threshold prevents inconsistent boundary decisions. The island exception is part of the offer and must remain attached to the headline threshold.

## Worked example

A discounted basket of exactly EUR 75 qualifies for free shipping on a mainland route. A EUR 75 basket with an island destination does not qualify automatically.

<!-- record:SAS-LIMIT -->
# SAS-LIMIT — Workspace API rate limit

The demonstration SaaS service limits API traffic by workspace. The rule helps customers design retries and prevents one workspace from consuming another workspace’s capacity.

## Responsibility and provenance

Source: SYN-SAS-LIMIT at revision 1.

Status: approved.

Effective from: 2026-11-01.

Owner: API platform team.

## Decision rules

- This limit applies to the standard plan and is shared by all users in one workspace.
- Allow at most 120 requests per rolling 60-second window per workspace.
- Return HTTP 429 when the workspace limit is exceeded.
- Clients must respect Retry-After and must not retry immediately.
- Enterprise plans use the separately agreed workspace limit.

## Why this rule exists

The unit of enforcement is the workspace, not the user. A short summary that keeps only a request number can lead engineers to multiply the allowance incorrectly across users.

## Worked example

Two users in one workspace share the same limit. A rate-limit response includes a retry delay that both clients should respect.

<!-- record:SAS-INV -->
# SAS-INV — Workspace invitation expiry

An administrator can invite a person to a demonstration workspace. The invitation is a time-limited capability and should not remain valid indefinitely.

## Responsibility and provenance

Source: SYN-SAS-INV at revision 1.

Status: approved.

Effective from: 2026-11-01.

Owner: Identity product team.

## Decision rules

- This rule covers invitations to demonstration SaaS workspaces.
- An invitation is valid only while current_time < issued_at + 48 hours.
- Evaluate invitation timestamps in UTC.
- Issuing a replacement invitation revokes every earlier invitation for that email and workspace.
- A suspended workspace must not accept invitations even before expiry.

## Why this rule exists

The expiration boundary is strict: a request at the expiration timestamp is rejected. Resending an invitation does not extend the old link because more than one valid link makes support and revocation harder.

## Worked example

A link issued at 12:00 UTC expires at 12:00 UTC two days later. A newly issued invitation invalidates the previous link immediately.

<!-- record:SAS-EXPORT -->
# SAS-EXPORT — Workspace data export

Workspace administrators may request a data export for their own tenant. The export contains customer-visible data but excludes operational secrets.

## Responsibility and provenance

Source: SYN-SAS-EXPORT at revision 1.

Status: approved.

Effective from: 2026-11-01.

Owner: Data product team.

## Decision rules

- An export may contain data from exactly one requested workspace.
- The requester must be an active administrator of that workspace.
- Exclude access tokens, password hashes, and other authentication secrets.
- Delete the generated export file 24 hours after creation.
- An export download link is single-use and bound to the requesting administrator.

## Why this rule exists

The authorization check and the export scope must travel together. A compressed instruction that mentions only administrator access can omit the tenant boundary or the exclusion of secrets.

## Worked example

An administrator from workspace A may export A. The same administrator cannot export workspace B without a role in B, and access tokens never appear in the export.

<!-- record:DAT-RET -->
# DAT-RET — Analytics event retention

This fictional retention schedule applies to a demonstration analytics event store. It is a configuration requirement for the experiment and does not describe a legal obligation.

## Responsibility and provenance

Source: SYN-DAT-RET at revision 1.

Status: approved.

Effective from: 2026-11-01.

Owner: Analytics governance team.

## Decision rules

- This schedule covers raw analytics events in the demonstration production event store.
- Queue events for deletion when their event timestamp is older than 90 days.
- Run the deletion batch once per day at 02:00 UTC.
- Do not delete events covered by an active legal hold.
- Backup expiry is controlled separately by DAT-BACK.

## Why this rule exists

Operational schedules distinguish a retention threshold from a guarantee of immediate deletion. The legal-hold exception is critical because it changes the permitted action even when the age threshold has passed.

## Worked example

An event older than 90 days enters the next daily deletion batch. An event subject to an active hold remains until the hold is explicitly released.

<!-- record:DAT-BACK -->
# DAT-BACK — Analytics backup recovery

A backup copy is not the same object as the live analytics store. The demonstration recovery policy records how long snapshots remain available and who may request a restoration.

## Responsibility and provenance

Source: SYN-DAT-BACK at revision 1.

Status: approved.

Effective from: 2026-11-01.

Owner: Data reliability team.

## Decision rules

- This rule covers daily snapshots of the demonstration analytics event store.
- Retain each backup snapshot for 14 calendar days.
- Restoration requires approval from the data owner and the incident lead.
- Restore into an isolated environment before any production replacement.
- A failed integrity check blocks restoration even when approvals exist.

## Why this rule exists

Deleting a live event does not instantly remove every backup copy. Keeping these responsibilities explicit prevents a retention summary from promising a stronger deletion outcome than the system can support.

## Worked example

A verified restore request may select an available snapshot from the last fourteen days. Restored data is isolated until the owner validates the result.

<!-- record:DAT-QUAL -->
# DAT-QUAL — Daily dataset publication gate

The demonstration pipeline publishes a customer dataset once daily. This gate checks both missing mandatory identifiers and late-arriving source data before the dataset becomes available.

## Responsibility and provenance

Source: SYN-DAT-QUAL at revision 1.

Status: approved.

Effective from: 2026-11-01.

Owner: Data quality team.

## Decision rules

- This gate covers the daily customer dataset in the demonstration warehouse.
- Missing mandatory identifiers must be <= 0.5 percent of rows.
- The source arrival timestamp must be <= 04:00 UTC on the publication day.
- Publish only when both the identifier check and the source-arrival check pass.
- Any schema-breaking change requires review even when both numerical checks pass.

## Why this rule exists

Two conditions must pass together. A single quality percentage does not establish freshness, and fresh data can still contain invalid identifiers.

## Worked example

A dataset with 0.4 percent missing identifiers and a source arrival of 03:30 UTC passes the stated thresholds. A dataset arriving after 04:00 UTC waits for review.

<!-- record:INT-RETRY -->
# INT-RETRY — Outbound webhook retries

The demonstration webhook sender retries a limited set of failures. The receiver may have processed a request even when the sender did not receive a response.

## Responsibility and provenance

Source: SYN-INT-RETRY at revision 1.

Status: approved.

Effective from: 2026-11-01.

Owner: Integration reliability team.

## Decision rules

- This policy covers outbound business-event webhooks in the demonstration integration service.
- Retry network timeouts and HTTP 429, 502, 503, or 504 responses.
- Allow at most 5 delivery attempts including the initial attempt.
- Do not automatically retry HTTP 400, 401, 403, or 404 responses.
- Reuse the same idempotency key across retries as required by INT-KEY.
- Use the larger of the configured backoff and any valid Retry-After value.

## Why this rule exists

Retry rules therefore need both a failure condition and an idempotency requirement. Broad language such as retry on failure can create duplicate business events or repeated unauthorized requests.

## Worked example

An HTTP 503 response permits another attempt. An HTTP 401 response stops automatic retry and opens a credential investigation.

<!-- record:INT-KEY -->
# INT-KEY — Webhook idempotency keys

The demonstration webhook receiver stores a key for each accepted event. Repeated requests with the same key should not create a second business effect.

## Responsibility and provenance

Source: SYN-INT-KEY at revision 1.

Status: approved.

Effective from: 2026-11-01.

Owner: Integration platform team.

## Decision rules

- Idempotency keys are unique within the tenant and operation pair.
- Retain the key and stored outcome for 72 hours after first acceptance.
- A matching key with an identical payload returns the stored outcome without repeating the business effect.
- A matching key with a different payload returns HTTP 409 and must not be executed.
- A request after the key-retention window requires application-level duplicate handling.

## Why this rule exists

The key is scoped to a tenant and operation. Reusing a key with a different payload is a conflict, not a safe repeat, because the receiver cannot know which intended operation is correct.

## Worked example

A retry with the original payload returns the stored outcome. The same key paired with an altered quantity returns a conflict response.

<!-- record:INT-SCHEMA -->
# INT-SCHEMA — Event schema compatibility

The demonstration event contract separates additive changes from changes that break existing consumers. Consumers can adopt an optional field at different times.

## Responsibility and provenance

Source: SYN-INT-SCHEMA at revision 1.

Status: approved.

Effective from: 2026-11-01.

Owner: Event platform team.

## Decision rules

- This policy covers published event schemas in the demonstration event catalogue.
- Adding an optional field is allowed within the current major version.
- Removing or renaming a required field requires a new major version.
- A change in field meaning requires owner review even when the schema shape is unchanged.
- Keep the previous major version available for at least 30 calendar days after the new version is published.

## Why this rule exists

An interface may remain syntactically valid while changing business meaning. This narrow contract describes structural compatibility only, and a meaning change still needs an owner review.

## Worked example

Adding an optional tracking note is compatible. Renaming a required customer identifier creates a new major schema version.

<!-- record:SUP-P1 -->
# SUP-P1 — Critical service incident escalation

This demonstration support rule defines the response to a confirmed production outage. It separates the response target from a promise to restore service.

## Responsibility and provenance

Source: SYN-SUP-P1 at revision 1.

Status: approved.

Effective from: 2026-11-01.

Owner: Incident command team.

## Decision rules

- This rule covers a confirmed complete outage of the demonstration production service.
- The incident lead must acknowledge the incident within 15 minutes after confirmation.
- Escalate to the backup incident lead if acknowledgement is missing at 15 minutes.
- Sandbox-only incidents do not use this critical-production escalation route.
- The acknowledgement target is not a service-restoration deadline.

## Why this rule exists

A response timer begins with confirmation rather than the creation of an unverified ticket. Sandbox incidents belong to another service expectation and should not enter the production escalation route.

## Worked example

A confirmed complete production outage at 10:00 UTC needs an incident-lead acknowledgement by 10:15 UTC. A sandbox-only issue does not enter this route.

<!-- record:SUP-COMM -->
# SUP-COMM — Incident customer updates

The demonstration support team sends a periodic status update during an active critical incident. A useful update states what is known, what remains uncertain, and when the next update is due.

## Responsibility and provenance

Source: SYN-SUP-COMM at revision 1.

Status: approved.

Effective from: 2026-11-01.

Owner: Customer operations team.

## Decision rules

- This cadence covers active critical incidents handled under SUP-P1.
- Publish a customer status update at least every 30 minutes while the incident remains active.
- State unknowns explicitly and avoid an unsupported recovery estimate.
- Do not include customer identifiers or internal authentication details in public updates.
- Stop the active-incident cadence only after recovery has been confirmed.

## Why this rule exists

An empty promise to update soon is hard to audit. A scheduled update remains useful even when there is no new technical finding, provided uncertainty is explicit.

## Worked example

After the first confirmed incident notice, the team issues an update at least every thirty minutes until recovery is confirmed.

<!-- record:SUP-ACCESS -->
# SUP-ACCESS — Temporary support access

The demonstration support process allows short-lived diagnostic access when an authorized customer owner approves it. Access should be narrow enough to investigate the reported issue.

## Responsibility and provenance

Source: SYN-SUP-ACCESS at revision 1.

Status: approved.

Effective from: 2026-11-01.

Owner: Service security team.

## Decision rules

- This rule covers temporary support access to one named customer workspace.
- Access requires approval from an authorized owner of that workspace.
- Temporary access expires after 2 hours or earlier revocation.
- Access is read-only; customer-data writes require a separate approved change.
- Record every support access session in the audit log.

## Why this rule exists

A support role does not imply unrestricted access to customer data. The time limit, the owner’s approval, and the action log are part of one authorization decision.

## Worked example

A support engineer receives read-only access for two hours after approval. Writing customer data requires a separate approved change.

<!-- record:ERP-APP -->
# ERP-APP — Purchase approval threshold

This fictional enterprise purchasing rule determines when an external purchase needs a manager approval. It is an example contract and does not describe standard SAP behaviour.

## Responsibility and provenance

Source: SYN-ERP-APP at revision 4.

Status: approved.

Effective from: 2026-11-01.

Owner: Purchasing process owner.

## Decision rules

- This rule covers external EUR purchase orders in the demonstration company.
- Manager approval is required when the net purchase value is >= 10000 EUR.
- Internal transfer orders are exempt from this external-purchase approval rule.
- A purchase in another currency requires conversion review before applying the threshold.
- Do not release a qualifying purchase until approval is recorded.

## Why this rule exists

The threshold is inclusive and uses the net purchase value. Currency and internal-order exceptions must stay attached to the rule when a short context is prepared.

## Worked example

An external EUR 10,000 net purchase needs approval. An internal transfer follows the internal movement process even when its value exceeds the threshold.

<!-- record:ERP-MAP -->
# ERP-MAP — Customer delivery-condition mapping

The demonstration inbound mapping chooses a delivery condition for one sales organization. Rules from another organization should not overwrite that organization’s values.

## Responsibility and provenance

Source: SYN-ERP-MAP at revision 1.

Status: approved.

Effective from: 2026-11-01.

Owner: Master data process owner.

## Decision rules

- This mapping covers inbound customer records for demonstration sales organization SYN1.
- Map source delivery condition EXPRESS to target value D7.
- An approved migration correction overrides the default source-to-target mapping.
- An unmapped source value must be flagged for review and must not silently become blank.
- Do not apply this mapping to any other sales organization.

## Why this rule exists

Mapping precedence is meaningful business knowledge. A generic conversion table can give the wrong result when a migration correction has a higher priority or a source value is unknown.

## Worked example

A source value of EXPRESS maps to D7 in organization SYN1. A formally approved migration correction takes priority over that default.

<!-- record:ERP-CLOSE -->
# ERP-CLOSE — Accounting-period posting gate

The demonstration posting gate checks both the accounting period and the status of a temporary exception. A closed period is a process state, not a missing date to be guessed.

## Responsibility and provenance

Source: SYN-ERP-CLOSE at revision 1.

Status: approved.

Effective from: 2026-11-01.

Owner: Finance process owner.

## Decision rules

- This gate covers postings to the demonstration company accounting periods.
- Block postings to a closed accounting period.
- An approved temporary exception permits only the named company and period.
- The exception is valid only while posting_time < exception_expires_at.
- Every posting using an exception must retain the exception reference.

## Why this rule exists

An exception has a named scope and an expiry timestamp. Keeping those limits explicit prevents an old exception from becoming a permanent way around the posting control.

## Worked example

A posting to a closed period is blocked unless a current approved exception names that period and company. An expired exception does not permit posting.
