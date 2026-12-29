---
layout: default
title: "Delta-Aware Merge / Patch Semantics | SAP Development Patterns"
description: "A missing field, an explicitly cleared field and a deleted segment must not mean the same thing. Practical SAP ABAP, RAP, CAP architecture pattern."
permalink: /atlas/sap/development-patterns/delta-aware-merge/
author: "Dzmitryi Kharlanau"
status: reviewed
verified: true
review_method: agent_source_review
robots: index,follow
sitemap: true
last_modified_at: 2026-12-29
last_reviewed: 2026-12-13
level: 2
search_intent: "How to safely process SAP IDoc deltas and partial updates"
hide_global_cta: true
tags:
  - sap
  - abap
  - software-architecture
  - design-patterns
study_example:
  comparison: true
  anchor: omitted-property
  name: How did a phone number disappear after an email update?
  description: A customer changes an email address and the saved phone number disappears. In this example an OData PATCH
    should leave an omitted phone property unchanged. Trace the first explicit blank through the request, the mapped
    fields and the database write. Assume this service accepts an empty string to clear the phone number.
  citation: https://docs.oasis-open.org/odata/odata/v4.01/odata-v4.01-part1-protocol.html
  reference: OASIS OData 4.01 protocol
  prompt: Where does the blank phone first appear?
  mode: trace
  stages: Request|Map|Write
  cases:
  - label: Request
    at: 0
    finding: The client sent a blank phone property.
    summary: Was that a request to clear the number?
    detail: Compare the submitted properties with the fields the user changed. A form can send a blank for a field the
      user never saw.
  - label: Mapping
    at: 1
    finding: The request omitted the phone. The mapper supplied a blank.
    summary: What information did the mapper lose?
    detail: Check whether the decoded structure distinguishes an absent property from an empty string. Preserve field
      presence alongside the value when building the change set.
  - label: Write
    at: 2
    finding: The mapped changes contain only the email address.
    summary: How can the database still lose the phone?
    detail: Inspect the fields included in the write for this record version. Replacing the full row from a partially
      populated structure can clear unrelated columns. Check for concurrent writes as well.
  related_example: /atlas/sap/sap-partner-determination-failures/#ship-to-origin
  related_label: Trace an unexpected ship-to from proposal to order item
---

<nav class="breadcrumbs" aria-label="Breadcrumb"><ol>
  <li><a href="/">Home</a></li><li><a href="/atlas/">Atlas</a></li><li><a href="/atlas/sap/">SAP</a></li>
  <li><a href="/atlas/sap/development-patterns/">Development Patterns</a></li><li aria-current="page">Delta-Aware Merge / Patch Semantics</li>
</ol></nav>
<article class="section note-detail atlas-page">
  <header class="note-header">
    <p class="eyebrow">SDP-05 · Integration · Architecture vocabulary</p>
    <h1>Delta-Aware Merge / Patch Semantics</h1>
    <p class="note-subtitle">A missing field, an explicitly cleared field and a deleted segment must not mean the same thing.</p>
    <div class="atlas-pill-row">{% include atlas/status-badge.html %}</div>
  </header>
  <div class="note-body">
    <p>Worked example · <a href="#omitted-property">Find where an update lost the phone number</a></p>
    <h2 id="listen-preserve-update-intent">Listen: preserve the meaning of a partial update</h2>
    <p>The principle of a delta-aware merge is that the absence of a value is not an instruction to clear it. When a system sends a partial change to another system, the receiving application must understand which record should change, which properties are intentionally supplied, and which properties it has permission to change. If those meanings are lost during mapping, even an interface that never fails technically can damage the receiving data.</p>
    <p>Imagine two applications that manage information about a customer. The central master data system owns a customer&#x27;s name and general address. The sales application is responsible for a local delivery preference, and the accounting application maintains a payment arrangement for its company code. One morning the customer asks to change their company name. The central system sends that change to the sales application. After processing, the name is correct, but the local delivery preference has disappeared. Nobody requested that change. The interface may show a successful message because the receiving application did exactly what its implementation told it to do.</p>
    <p>This is a very different kind of failure from a message which cannot be delivered. The message arrived. The application accepted it. The data is wrong because the meaning of the message was not preserved. When designing master data integration, we should describe which differences between the old and new state are intended, rather than only mapping the source structure to a target structure.</p>
    <h3>A field can carry more than a value</h3>
    <p>Consider a record with a customer name, a secondary contact reference and a local shipping preference. Now imagine receiving a message that contains a new name but no secondary contact reference. Does the sender say there is no secondary contact? Or does it say nothing about the secondary contact because it has not changed? Until we know the contract, these are two different possibilities.</p>
    <p>If the message explicitly says that the contact reference should be removed, and the sender has authority to do so, the receiving application should apply that clear operation if its rules allow it. If the contact reference is absent, it should not be modified under a partial-update contract. If the sender provides an empty string, the application needs to interpret that value according to the particular field and format. An empty string may intentionally remove text, may be invalid, or may have some other meaning defined by the interface. A property omitted from a JSON object is not the same as one explicitly set to null. Nor is an empty field in a fixed-format SAP segment necessarily equivalent to an omitted JSON property.</p>
    <p>The difficult part often happens earlier than the database update. A deserialiser or mapping layer fills in default values for fields that were not supplied. A string becomes empty, a number becomes zero, and an initial date appears. If we then send this completed structure to a generic update routine, the original distinction may already be gone. The routine is not necessarily defective. We have given it an ambiguous command.</p>
    <p>My recommendation is to preserve field presence until the point where we apply the business rules. An adapter can translate the incoming format into an explicit set of field operations. For example, it might say: set the name, clear the contact reference, preserve the shipping preference. A property outside the ownership agreement is not an allowed change even when the incoming message contains a value. The application needs a policy for that case: reject the unexpected update, or deliberately protect the field and record the ignored intent. Silent accidental overwrite is not an acceptable policy.</p>
    <h3>A record has a business key, not only a customer number</h3>
    <p>Now let&#x27;s make the example closer to ERP. Suppose customer 100 has two sales areas. The first is sales organisation A100, distribution channel 10 and division 00. The second belongs to B200 with the same channel and division. The source wants to change one shipping preference in B200. If we update a record by customer number alone, which of the two rows should be modified? Both would be wrong if only one is intended.</p>
    <p>General customer data, sales area data and company code data are different business scopes. Determining which target record exists requires the complete key at the relevant entity level. If the sender and receiver use different organisational codes, resolve the applicable value mapping before locating the target. Validate its scope and uniqueness. An unknown external code should produce a clear exception, not a default company code or the first record returned by a database query. If two external codes intentionally map to one internal record, the ownership and conflict rules require particular attention because two different incoming operations could affect the same state.</p>
    <p>The same reasoning applies to deletion. A command to remove or mark one sales area for deletion must not remove the customer from every sales area. A child entity may have open transactions or other dependencies, so the target&#x27;s supported business operation and permission requirements matter. Do not implement physical deletion merely because an external message says delete. First establish what the message means and which application-level operation is allowed. In the case of a master data record, a deletion indicator and a physical removal are not interchangeable.</p>
    <h3>From SAP segments to web service contracts</h3>
    <p>Many SAP landscapes still receive legacy master data via IDocs, alongside newer API and event-driven integrations. An IDoc contains structured segments and their hierarchical relationships. Some master data segment types contain a function indicator, MSGFN. SAP&#x27;s general inbound master data documentation describes operation values for adding, changing, deleting, unchanged data and refreshing, including the fact that several values can lead to adding or changing data at the receiver. It also describes preserving existing field values in reducible message types when the field carries the slash marker. These are specific documented contracts, not general rules for every IDoc implementation.</p>
    <p>For example, a parent segment whose function indicator is 018 can carry a changed child. One particular, explicitly agreed custom interface might treat that parent as a hierarchy carrier and skip modifying the parent while still processing its children. The parent&#x27;s function indicator is not a universal instruction to skip the entire branch. In another standard or message-specific implementation that same value may be processed as a record to add or update. That is why we must examine the actual message type, inbound process and reduction configuration before choosing the semantics. The general SAP guidance and message-specific behaviour both matter. Do not introduce a blanket condition in an inbound handler to ignore every 018 segment.</p>
    <p>The architecture is similar when an application uses OData PATCH. In the OData 4.01 protocol, omitted properties of an entity or complex property generally must not be directly changed, although provided properties may have documented side effects. The actual service metadata, property constraints and update permissions determine whether an explicit null or empty value is allowed. A PATCH against one entity also does not automatically express what should happen to a collection of associated records. We need the relevant API&#x27;s support for updates to related entities and its exact collection semantics.</p>
    <p>There is a useful design choice. If a system transfers all authoritative fields of a clearly scoped record, a snapshot replacement can recover a receiver that has missed a previous update. This can simplify reconstruction after an outage. But it requires proven completeness and authority: the receiver must know which fields and records belong to this replacement. A partial update may be more efficient and can preserve local ownership, but then missing or out-of-order changes require explicit treatment. I would use a patch for fields that the source intends to change and an explicit snapshot procedure when its completeness and reconciliation are defined. Sending a partial structure to a full replacement operation is a particularly dangerous combination.</p>
    <h3>What if two applications change the record?</h3>
    <p>There is one more situation to consider. A user reads a customer record and prepares a change. Before that update arrives, another authorised process changes the same field. The first application then sends its earlier decision. Field presence is understood correctly and the intended record is found, but the update may still overwrite a more recent value. Partial update semantics address what we intend to modify, not whether the state on which we based the decision is still current.</p>
    <p>Some APIs support optimistic concurrency using an entity tag, or ETag. An ETag represents a version or state validator provided by the service. The client reads the record and later sends a conditional change with the appropriate If-Match header. If the validator does not match the current representation, the server refuses the update according to its documented behaviour. The client then needs to read again and decide what to do, rather than simply accept the newest ETag and retry the old payload. Support depends on the actual API and configured concurrency contract. Inside a database-driven application, use the supported lock or version check in the same transaction as the write. A check done in a separate read is not sufficient if another update can arrive between that check and the write.</p>
    <p>Asynchronous replication introduces a different question. The sender may produce a sequence of changes, and the receiver might observe them out of order. Suppose version four sets the delivery preference to express, and version three sets it to economy. If version four arrives first, accepting the older value afterwards can undo the new decision. An ordered source stream with meaningful per-record sequence numbers can help detect missing or stale changes. The unit of ordering needs to match the contract. A sequence shared across many records may have legitimate gaps for any individual record, and an arrival timestamp is not necessarily the authoritative source version.</p>
    <p>I would treat deduplication and ordering as related but distinct controls. A stable operation reference can identify a repeated request. If the same reference arrives with different content, hold it as a conflict. A different operation may still be older than the last accepted state. If the receiver cannot safely establish the order of two changes, it should reconcile the authoritative state or follow the agreed recovery process. Do not guess an order from which message appeared last in a monitoring window.</p>
    <h3>How I would implement and test the pattern</h3>
    <p>The first deliverable for the development team is a short interface contract. Document the source operation at each meaningful node, the external and internal identity, which fields are authoritative, how presence or explicit clearing is represented, and which operation is permitted for creation, update and deletion. Include example messages of both valid and invalid changes. If the source uses IDoc reduction markers and the receiver exposes an OData API, translate the meaning at the adapter boundary. Do not forward a slash as though it were a standard PATCH marker.</p>
    <p>I would separate decoding from persistence. The decoder knows how to interpret the source representation and retains the details needed to resolve conflicts. The policy layer maps the exact organisational scope and determines the change allowed for each explicitly supplied field. The application uses its supported update mechanism to apply the resulting changes with the necessary validation, permissions and transaction controls. Preserve the original message reference, recognised business operation, decision and resulting target reference in appropriately protected evidence. Do not copy entire sensitive customer records to unrestricted logs just to make debugging convenient.</p>
    <p>For validation, give the developer a small target data set containing two sales areas, distinct shipping preferences and a protected contact field. Send an update of one name or one preference and confirm that the other values remain intact. Send an explicit allowed clear and verify that it is distinguishable from an omitted field. Introduce an unmapped organisation and check that no record changes. Rehearse a stale version and a repeated operation, including reuse with changed content. Finally send a parent carrying a child change under a documented carrier contract, and verify that the unchanged parent remains intact while the correct child is processed. These cases can be expressed as table-driven tests around the pure mapping and merge policy, followed by integration checks of the actual SAP message and supported APIs.</p>
    <p>The important measurement is not simply the number of successful messages. For each prepared case, compare the intended changes, the fields that must stay unchanged, the actual target records and the evidence of rejected or pending operations. In an incident, begin from the exact composite key and the previous and proposed values. Then find the first boundary that changed the intended interpretation. Did the source omit the field? Did a map substitute a blank? Did the receiver use the wrong scope? Or did a later retry overwrite another change?</p>
    <p>The memory aid is identity, intent, authority, version. Identity tells me which record the message describes. Intent tells me which changes it actually requests. Authority tells me which of those changes the source may make. Version tells me whether the decision is still applicable. If those four questions have clear answers, an SAP interface can preserve the business meaning of a change even when the underlying technology is replaced.</p>
    <h2>The situation</h2>
    <p>An update to a customer’s email address also clears the phone number. Inspect the record key and version, then compare which fields were present at each handover. An empty field in a decoded structure can hide two different instructions. The sender may have omitted the field or deliberately sent an empty value.</p>
    <h2>The mental model</h2>
    <pre><code>Decode segment intention → translate keys → field-presence policy → merge or delete</code></pre>
    <p><strong>Use when:</strong> Master-data IDocs, event-driven updates, partial API updates, reduced messages and selective field protection.</p>
    <h2>How to apply it</h2>
    <ol>
<li>For an IDoc, interpret the operation and, where present, MSGFN at the correct segment level before making a persistence decision. Other protocols have their own update contract.</li>
<li>Determine presence semantics from the actual message format: absent, not supplied, explicit blank, suppression marker and delete can differ.</li>
<li>Resolve external organizational keys through value mappings before locating the target record.</li>
<li>Apply only allowed changes; separately document replace and delete semantics per message type; do not treat 018 as 'delete' or blindly ignore descendants.</li>
</ol>
    <h2>A small SAP example</h2>
    <p>A prepared customer delta sends changed general data and an unchanged parent carrying a changed child. In this example interface, the contract says the unchanged parent is a hierarchy carrier: the parent is not rewritten, but child processing continues. Do not assume that treatment for every receiver; SAP’s general inbound master-data guidance describes adding or changing data for 018, and individual message types can differ. A protected existing field is left intact by an explicit merge rule.</p>
    <p><strong>Implementation sketch</strong> — conceptual only. This is not a compiled SAP sample, an API availability guarantee, or a production-ready implementation.</p>
    <pre><code>FOR EACH segment (illustrative):
  operation = classify_msgfn(segment)
  keys      = map_external_keys(segment)
  IF contract_classifies_as_carrier_only: process_children(); CONTINUE
  IF operation = DELETE: apply_authorized_delete(keys); CONTINUE
  changes = select_explicit_allowed_fields(segment)
  merge_into_target(keys, changes)</code></pre>
    <h2>Two contracts, different meanings</h2>
    <p>For reducible master-data IDocs, SAP describes a slash marker that preserves the existing database field. That is not a universal rule for every interface. OData version 3 describes PATCH as changing supplied properties and leaving omitted properties unchanged; whether a supplied null is accepted depends on the property and service contract. Check the actual protocol version and API, and do not carry IDoc markers into an OData request.</p>
    <p>Partial updates can still overwrite a concurrent change. Where the API supports an ETag, use its documented conditional-update behavior and handle conflicts rather than silently retrying with stale data. Repeated or out-of-order messages also need an explicit deduplication and ordering strategy.</p>
{% include study-comparison.html %}

    <h2>Say it in a design review</h2>
    <blockquote><p>We need Delta-Aware Merge: resolve MSGFN and field presence before lookup or write, then protect fields explicitly.</p></blockquote>
    <h2>Trade-offs and failure modes</h2>
    <p><strong>Watch for:</strong> Never infer that an empty string means 'not supplied' without the precise IDoc reduction and field semantics. Not every segment carries MSGFN. 005 and 009 also need message-specific handling.</p>
    <p><strong>Choose differently when:</strong> If a source sends complete, authoritative snapshots with proven replace semantics, use an explicit snapshot-replacement contract instead of a patch.</p>
    <h2>Acceptance question</h2>
    <p>Do tests cover 003, 004, 005, 009, 018, 023 where supported, blank vs missing, protected fields, parent/child segments and org mapping?</p>
    <h2 id="after-listening-merge-policy">After listening: rehearse the merge policy</h2>
    <p>This in-memory Python model accepts a prepared, decoded operation and uses a scoped key, explicit field presence, a protected-field allowlist and an expected record version. The source-specific carrier example and slash decoder are illustrative contracts, not a universal MSGFN interpreter. The model does not implement actual SAP, OData, message persistence, concurrent writes, transactional delivery or deletion. A real application must use the supported deletion operation and authority checks separately. Here a contact of null means an approved clear; an empty string is invalid by this example's explicit policy.</p>
    <pre><code class="language-python">from dataclasses import dataclass, replace

@dataclass(frozen=True)
class Record:
    name: str
    preference: str
    contact: str | None
    version: int

@dataclass(frozen=True)
class Change:
    ref: str
    customer: str
    source_org: str
    expected_version: int
    fields: tuple

key_a = (&quot;100&quot;, &quot;A100&quot;, &quot;10&quot;, &quot;00&quot;)
key_b = (&quot;100&quot;, &quot;B200&quot;, &quot;10&quot;, &quot;00&quot;)
rows = {
    key_a: Record(&quot;Old&quot;, &quot;economy&quot;, &quot;local-contact&quot;, 1),
    key_b: Record(&quot;Old&quot;, &quot;express&quot;, &quot;other-contact&quot;, 4),
}
mapping = {&quot;SRC-A&quot;: key_a[1:], &quot;SRC-B&quot;: key_b[1:]}
receipts = {}

def merge(change):
    prior = receipts.get(change.ref)
    if prior is not None:
        return &quot;retry&quot; if prior == change else &quot;conflict&quot;
    scope = mapping.get(change.source_org)
    if scope is None:
        return &quot;unknown organisation&quot;
    key = (change.customer, *scope)
    current = rows.get(key)
    if current is None:
        return &quot;missing record&quot;
    if current.version != change.expected_version:
        return &quot;version conflict&quot;
    values = dict(change.fields)
    if len(values) != len(change.fields):
        return &quot;duplicate field&quot;
    if not set(values) &lt;= {&quot;name&quot;, &quot;contact&quot;}:
        return &quot;protected or unknown field&quot;
    if &quot;name&quot; in values and (not isinstance(values[&quot;name&quot;], str)
                             or not values[&quot;name&quot;].strip()):
        return &quot;invalid name&quot;
    if &quot;contact&quot; in values and values[&quot;contact&quot;] is not None and (
        not isinstance(values[&quot;contact&quot;], str) or not values[&quot;contact&quot;].strip()
    ):
        return &quot;invalid contact&quot;
    rows[key] = replace(current, **values, version=current.version + 1)
    receipts[change.ref] = change
    return &quot;updated&quot;

def decode_reduced_segment(values, *, reducible):
    return tuple((k, v) for k, v in values.items()
                 if not (reducible and v == &quot;/&quot;))

def process_parent(contract, parent_values, child_change):
    if contract != &quot;carrier-only&quot;:
        return &quot;contract review&quot;
    if parent_values:
        return &quot;unexpected parent change&quot;
    return merge(child_change)

a = Change(&quot;op-1&quot;, &quot;100&quot;, &quot;SRC-A&quot;, 1, ((&quot;name&quot;, &quot;New&quot;),))
assert merge(a) == &quot;updated&quot;
assert rows[key_a] == Record(&quot;New&quot;, &quot;economy&quot;, &quot;local-contact&quot;, 2)
assert rows[key_b] == Record(&quot;Old&quot;, &quot;express&quot;, &quot;other-contact&quot;, 4)
assert merge(a) == &quot;retry&quot;
assert rows[key_a].version == 2
assert merge(replace(a, fields=((&quot;name&quot;, &quot;Other&quot;),))) == &quot;conflict&quot;
clear = Change(&quot;op-2&quot;, &quot;100&quot;, &quot;SRC-A&quot;, 2, ((&quot;contact&quot;, None),))
assert merge(clear) == &quot;updated&quot;
assert rows[key_a].contact is None
assert rows[key_a].name == &quot;New&quot;
assert merge(Change(&quot;op-3&quot;, &quot;100&quot;, &quot;SRC-A&quot;, 2, ((&quot;name&quot;, &quot;Late&quot;),))) == &quot;version conflict&quot;
assert merge(Change(&quot;op-4&quot;, &quot;100&quot;, &quot;UNKNOWN&quot;, 3, ((&quot;name&quot;, &quot;Wrong&quot;),))) == &quot;unknown organisation&quot;
assert merge(Change(&quot;op-5&quot;, &quot;100&quot;, &quot;SRC-A&quot;, 3, ((&quot;preference&quot;, &quot;express&quot;),))) == &quot;protected or unknown field&quot;
assert merge(Change(&quot;op-6&quot;, &quot;100&quot;, &quot;SRC-A&quot;, 3, ((&quot;name&quot;, &quot;&quot;),))) == &quot;invalid name&quot;
assert merge(Change(&quot;op-7&quot;, &quot;100&quot;, &quot;SRC-A&quot;, 3, ((&quot;contact&quot;, &quot;&quot;),))) == &quot;invalid contact&quot;
assert merge(Change(&quot;op-8&quot;, &quot;100&quot;, &quot;SRC-A&quot;, 3, ((&quot;name&quot;, &quot;X&quot;), (&quot;name&quot;, &quot;Y&quot;)))) == &quot;duplicate field&quot;
assert merge(Change(&quot;op-9&quot;, &quot;101&quot;, &quot;SRC-B&quot;, 4, ((&quot;name&quot;, &quot;X&quot;),))) == &quot;missing record&quot;
assert rows[key_a] == Record(&quot;New&quot;, &quot;economy&quot;, None, 3)
assert decode_reduced_segment({&quot;name&quot;: &quot;New&quot;, &quot;contact&quot;: &quot;/&quot;}, reducible=True) == ((&quot;name&quot;, &quot;New&quot;),)
assert decode_reduced_segment({&quot;contact&quot;: &quot;/&quot;}, reducible=False) == ((&quot;contact&quot;, &quot;/&quot;),)
child = Change(&quot;op-10&quot;, &quot;100&quot;, &quot;SRC-B&quot;, 4, ((&quot;name&quot;, &quot;Child&quot;),))
assert process_parent(&quot;unknown&quot;, {}, child) == &quot;contract review&quot;
assert process_parent(&quot;carrier-only&quot;, {&quot;name&quot;: &quot;unexpected&quot;}, child) == &quot;unexpected parent change&quot;
assert process_parent(&quot;carrier-only&quot;, {}, child) == &quot;updated&quot;
assert rows[key_b] == Record(&quot;Child&quot;, &quot;express&quot;, &quot;other-contact&quot;, 5)
assert rows[key_a] == Record(&quot;New&quot;, &quot;economy&quot;, None, 3)
print(&quot;24 illustrative merge-policy checks passed&quot;)
</code></pre>
    <p>All 24 local checks should pass. The five faulty variants intentionally clear an omitted value, disregard scope, ignore version, permit protected fields, or fail to process a child. They are rejected by the checks. No actual SAP tenant, API or simultaneous write was exercised.</p>
    <h2 id="update-log">Update log</h2>
    <p>25 December 2026: Expanded the spoken explanation of field presence, organisational scope, source-specific contracts, safe partial updates, conditional changes and recovery. Added 24 local evidence checks.</p>
    <h2>References and scope</h2>
    <p>These are independent architecture explanations. Vendor sources establish platform capabilities; the design recommendation is a synthesis that still requires release, security and transaction-boundary verification in your own landscape.</p>
    <ul><li><a href="https://help.sap.com/saphelp_em900/helpdata/en/4a/66efbfcbff260be10000000a42189b/content.htm">Processing Inbound Master Data — SAP Help</a></li><li><a href="https://help.sap.com/saphelp_snc700_ehp04/helpdata/en/4a/6dcbe9c95261a3e10000000a421937/content.htm">Distributing Master Data Using the SMD Tool — SAP Help</a></li><li><a href="https://www.odata.org/documentation/odata-version-3-0/odata-version-3-0-core-protocol/">OData version 3 core protocol</a></li><li><a href="https://docs.oasis-open.org/odata/odata/v4.01/odata-v4.01-part1-protocol.html">OASIS OData 4.01 Part 1: Protocol</a></li></ul>
    <h2>Continue the design</h2>
    <ul><li><a href="/atlas/sap/development-patterns/anti-corruption-layer/">SDP-04 · Anti-Corruption Layer (ACL)</a></li>
<li><a href="/atlas/sap/development-patterns/idempotent-consumer/">SDP-14 · Idempotent Consumer</a></li><li><a href="/atlas/sap/development-patterns/design-review/">Design-review template</a></li></ul>
    <p><a href="/atlas/sap/development-patterns/">← Back to the Pattern Library</a></p>
  </div>
</article>
{% include atlas/author-block.html %}
{% include atlas/disclaimer.html %}
