# Investigation examples

## SAP BP/Fiori

Use this as a discovery seed, not a certified schema catalogue or a feature matrix for all releases. Reopen sources for each task and record the applicable version and access boundary.

### Keep the meanings separate

Create separate families for general BP relationships, contact-person relationship details, and customer sales-area partner functions. A section named Contacts does not establish support for other relationship categories. A section named Partners does not establish which data model it uses.

Use these technical anchors to formulate checks:

| Candidate anchor | Investigative meaning | Boundary |
|---|---|---|
| `BUT050` | BP relationships, categories, partners, validity | Confirm current keys and relevant categories in the installed Dictionary |
| `BUT051` | Additional contact relationship details | Does not represent every category-specific relationship extension |
| `BUT053` | Example of further category-specific relationship data | Legacy source; include only when the scoped category requires it |
| `BUT000` | BP identity/basic data, including GUID context | Do not assume a BP number equals a customer/contact number |
| `KNVK` and `CVI_CUST_CT_LINK` | Customer contact data and CVI contact linkage checks | Existence of a BP relationship does not prove these records exist |
| `KNVP` | Customer sales-area partner functions | Confirm keys, organizational dimensions, partner function/counter, and identifier semantics |

The [legacy SAP BW extractor documentation for 0BP_RELATIONS_ATTR](https://help.sap.com/saphelp_snc70/helpdata/EN/c6/8d80fc1597417787cf548d04216881/content.htm?no_cache=true) identifies BUT050/BUT051/BUT053 and BUT000 as sources for relationship extraction. Use it to discover families; it does not certify a current S/4HANA schema or Fiori UI.

[SAP KBA 3761387](https://userapps.support.sap.com/sap/support/knowledge/en/3761387) describes a symptom where BUT050 relationships exist while KNVK/CVI_CUST_CT_LINK records are missing. Its public preview motivates a separate identity/linkage check; do not invent the protected cause or resolution.

[SAP KBA 2904323](https://userapps.support.sap.com/sap/support/knowledge/en/2904323) discusses KNVP partner functions in SAP S/4HANA Cloud Public Edition. Keep that edition boundary; confirm the exact keys and behavior in the target system.

### Trace both ways

**Forward:** Start with a synthetic requirement: “display all in-scope non-contact relationships for a BP, including related partner and validity.” Trace meaning → data/entity → service → section → display permission. Include category, both partner directions, and validity as relevant dimensions.

**Reverse:** Inspect Contacts, Relationships, and Partner Functions in the exact app variant. Establish the records/categories included, identifier meaning, role, filtering, and navigation target. Reconcile with the forward inventory.

Use a BP with known qualifying data and at least one non-contact category. An empty facet does not prove unsupported functionality. Do not assume storage/API presence establishes a UI section.

### Retain limiting evidence

- [SAP KBA 3523614](https://userapps.support.sap.com/sap/support/knowledge/en/3523614) describes particular contact relationship types and placement in F3163. It does not establish the generic relationship scope of F0850A.
- [SAP KBA 3428341](https://userapps.support.sap.com/sap/support/knowledge/en/3428341) describes missing categories in the F3163 relationship value help. Do not infer full category coverage from a Relationships section.
- [SAP KBA 3555604](https://userapps.support.sap.com/sap/support/knowledge/en/3555604) names F3163, F1053A, and F0850A in a relationship-dropdown duplication symptom. Retain this against any universal claim that F0850A has no relationship functionality; the preview also does not prove the full section required by a particular task.

Distinguish F0850 from F0850A, edition/release, MDG active versus staged/change-request data, standard versus adapted UI, and role/configuration. Separate hiding Edit from backend read-only authorization. Add classification, tax, credit, text, attachment, and lifecycle families only when relevant to the bounded decision, with their own evidence.

## Outside SAP: audit-log export

Suppose two fictional admin tools both advertise audit logs. The mandatory task is to export the actor, old value, new value, and timestamp for a selected period.

Build the required data inventory independently of the product feature pages. Tool A may display old/new values but omit them from CSV. Tool B may expose them through an API but omit actor identity for a restricted role. A single “audit logs: yes” row conceals both gaps.

Trace each required field through the export operation and reverse-check every export column against its business meaning. Keep display and export separate, and preserve the role boundary. If only API metadata is available, label export support unknown and propose a sample export test. Do not recommend equivalence until mandatory gaps are resolved.
