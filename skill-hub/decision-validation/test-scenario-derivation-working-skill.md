---
topics: ["decision-validation", "test-scenario-derivation"]
layout: default
title: "Test Scenario Derivation Working Skill"
description: "Derive concrete test scenarios from requirements and acceptance criteria so that testers know exactly what to verify before development begins."
permalink: /skill-hub/decision-validation/test-scenario-derivation-working-skill/
last_modified_at: 2026-12-25
status: reviewed
verified: true
---

<nav class="breadcrumbs" aria-label="Breadcrumb">
  <ol>
    <li><a href="/">Home</a></li>
    <li><a href="/skill-hub/">Skill Hub</a></li>
    <li><a href="/skill-hub/decision-validation/">Decision & Validation</a></li>
    <li aria-current="page">Test Scenario Derivation</li>
  </ol>
</nav>

<article class="section note-detail atlas-page">
  <p class="eyebrow">Skill Hub — Decision & Validation</p>
  <h1>Test Scenario Derivation Working Skill</h1>
  <p class="lead">Convert approved requirements and acceptance criteria into concrete test scenarios so that testers, developers, and business owners know what must be verified before any code is written.</p>

  <section>
    <h2 id="listen-partition-boundary-combination-sequence">Listen: partition, boundary, combination and sequence</h2>
    <p>The principle of test scenario derivation is to find the situations in which a business rule should behave differently, before writing the steps for testing it. If ten test cases all prove the same behaviour, they can leave a dangerous gap. A useful scenario needs a reason to exist and an outcome that can be checked.</p>
    <p>Imagine a distributor introducing a credit control before releasing sales orders for fulfilment. A customer may already have orders or invoices that occupy part of their credit limit. The company does not want to release another order if the extra commitment would put the customer beyond the agreed limit. The sales team needs to know when it can proceed, and the credit team needs to know when an order requires a decision.</p>
    <p>The business requirement seems almost too simple to discuss. Block sales orders that exceed the customer&#x27;s credit limit. A developer could implement a comparison between two numbers, and a tester could create one order below the limit and another above it. Both tests might pass. The problem is that we have not yet established what the numbers mean, when the comparison takes place or what a block prevents.</p>
    <p>This is why I would start the test design before writing code. We will take one credit rule, find the boundaries of its behaviour, identify several conditions that can change the outcome, and test the sequence in which a business operation becomes allowed. Each of these views tells us something different.</p>
    <h3>Make the business rule precise</h3>
    <p>For our worked example, suppose the credit owner has agreed on a simplified rule for new orders in one credit segment, which is a defined area within which credit is managed. The limit is fifty thousand euros. The existing eligible commitment and the new order value are expressed in euros and measured to the nearest cent. The new order can be released automatically if the sum is at or below fifty thousand, provided that the data is current, the account is not independently blocked and the order value is valid. A larger sum requires a credit review. If required credit evidence is missing or stale, the system holds the order for investigation rather than assuming that there is sufficient credit.</p>
    <p>These are specific example requirements, not a description of how all SAP credit checks work. In an actual SAP landscape, the credit account, credit segment, check rule, exposure categories, currency conversion and business event determine the relevant data and behaviour. The organisation must agree which commitments count, what policy applies to missing data and what further processing is restricted. SAP Credit Management can perform different credit checks under the configured rules, including checks associated with sales documents. A credit block and a documented credit decision can support further review, but the exact configuration and available functions must be validated in the target landscape.</p>
    <p>A particularly important detail is whether we are checking a new order or changing an existing one. If the current exposure already contains the old value of the order, adding the entire new value can count part of that commitment twice. Our first scenario set is limited to new orders. An order change deserves separate requirements about the old and new amounts and the moment at which the committed value is updated. We should not pretend that a test for a new order proves the change flow as well.</p>
    <p>I would give the simplified requirement several acceptance criteria. The first says when automatic release is permitted, the second says what happens above the limit, the third covers a separate account block, and the fourth covers unavailable or invalid evidence. A fifth criterion describes what must happen if the same approval or request is repeated, and whether somebody may override an amount decision. In our exercise, repeated order requests must not create another commitment. An exceptional approval requires a separate policy, so it will not be part of automatic release. That distinction is important: an unresolved approval policy is not permission to assume that any employee can release a blocked order.</p>
    <h3>Choose the values that can reveal a mistake</h3>
    <p>Start with the amount rule. Suppose the current eligible commitment is forty-eight thousand euros. There are three useful groups of new order values: amounts that keep the total below the limit, amounts that reach it exactly, and amounts that take the total above it.</p>
    <p>One test could use a new order for a thousand euros. The resulting commitment is forty-nine thousand, which should allow automatic release under the other agreed conditions. But an implementation that rejects every order worth exactly two thousand euros would still pass this test. To distinguish the two implementations, we need a value at the edge.</p>
    <p>With a precision of one cent, choose three new order values: one thousand nine hundred and ninety-nine euros and ninety-nine cents, two thousand euros, and two thousand euros and one cent. The resulting totals are one cent below fifty thousand, exactly fifty thousand and one cent above it. Under the example rule, the first two should be eligible for release and the third should be held for credit review.</p>
    <p>This is boundary value analysis. It makes sense when a rule changes across an ordered boundary, such as an amount, age, capacity or date. The idea is to examine the values right next to that boundary. A mistake in a comparison operator could make the system reject an order exactly at the limit, or permit the first amount above it. Testing only forty thousand and sixty thousand would not necessarily reveal either error.</p>
    <p>Equivalence partitioning helps with another part of the design. Within a region where the specification expects the same decision, select representative values rather than automatically testing every possible amount. For the new order in our example, zero and negative amounts may be outside the permitted input domain. We must agree this fact instead of guessing how the real system should handle free-of-charge sales, returns or credit corrections. The worked exercise requires a strictly positive amount for this specific order type. A zero amount, a negative number or a value that is not expressed in whole cents must therefore be treated as invalid.</p>
    <p>The values for the test need the correct business units. A value in euros is not the same thing as a value in cents. I would use integer cents in a small exercise and an agreed decimal and currency model in a real implementation. Verify conversion, rounding and the underlying source precision when building the actual suite. Otherwise, the test may fail because the fixture represents the wrong amount, not because the credit rule is defective.</p>
    <h3>Combine the conditions that change a decision</h3>
    <p>An amount alone is not sufficient. Let us take the new order of two thousand euros, which reaches the limit exactly. If the credit account is independently blocked, that order must stay on hold. If the required data is unavailable, the system must not treat a missing balance as zero exposure.</p>
    <p>A decision table is useful for expressing this kind of business logic. Write down the conditions that affect the decision and the outcome of each relevant combination. In this example these include the validity and scope of the order, the availability and freshness of exposure evidence, the account block, and whether the sum exceeds the limit.</p>
    <p>Consider an order above the limit for an account that is also blocked. What reason should the service return? The business must decide whether to show both reasons or use an agreed priority. In the exercise, we use a simple order of evaluation: reject invalid input, hold when evidence cannot be trusted, then hold a blocked account, then check the amount. This is a policy choice for the example. It makes the expected outcome precise even when two conditions fail together.</p>
    <p>The table should expose distinctions that might get lost in a vague acceptance criterion. For instance, an unavailable credit service should not record a negative credit decision as if a genuine check had been made. An order held due to missing evidence needs a different recovery path from an order that actually exceeded the limit. A technical failure should not silently convert into a business refusal or an automatic release.</p>
    <p>There is no need to create hundreds of combinations simply because a table can generate them. Some conditions are irrelevant to a particular outcome. Some combinations cannot occur under the contract. Identify those explicitly, and give priority to combinations that can produce important risks. When a particular rule prevents unauthorised fulfilment, include cases in which the amount is acceptable but another necessary condition is not.</p>
    <h3>Test the sequence, not only the calculation</h3>
    <p>Now imagine two requests arriving within a short time for the same customer. The current eligible commitment is forty-eight thousand. A sales order for fifteen hundred is permitted, and another for a thousand is also below the limit if we evaluate it against the original exposure. If both decisions are made using that same old value, the total reaches fifty thousand five hundred.</p>
    <p>This is a problem that isolated amount tests cannot reveal. Once the first order has been accepted, its new commitment must be taken into account when the second order is assessed. In a real integration, we need an appropriate consistency mechanism around credit decisions, such as the supported transactional processing or locking and reservation behaviour of the chosen system. The exact business transaction that consumes credit must be understood. A local comparison in an adapter cannot replace authoritative control inside the relevant credit system.</p>
    <p>When deriving scenarios, describe the required observation. If the two orders are each assessed against current commitment, the first may proceed and the second must not automatically consume more credit than is available. We need to observe both the order status and the final commitment. The actual concurrency test must run with overlapping transactions in the relevant test environment rather than simulate two sequential function calls and label them a concurrency test.</p>
    <p>Think about recovery too. If an order is accepted but the response to the calling service is lost, the caller might submit it again. The system should recognise the same order request through its agreed identity and recover its earlier result. It must not create another commitment. If the same identity arrives with materially different content, investigate that conflict; do not silently assume the new request is a harmless retry. A separate state transition test should cover what changes after an order is held and evidence becomes available. A previously held order is not permitted simply because time has passed. The correct reassessment or review must occur under the agreed rules.</p>
    <p>A state transition test follows a sequence of events and checks the resulting states. It can reveal a valid amount check followed by an invalid release, or a retry that repeats a previous business effect. It also helps establish which evidence has to remain available from one action to another.</p>
    <h3>How I would build and review the scenario set</h3>
    <p>Start with a small register that contains requirement and criterion identifiers, the chosen preconditions, the relevant data and the expected decision and business effect. For this case I would link the below, exact and above limit scenarios to the amount criteria; the blocked-account, stale and missing evidence scenarios to their corresponding criteria; and the repeated order and competing requests to the continuation and consistency criteria. If there is no agreed policy for a situation, record the missing business decision, not a fabricated expected result.</p>
    <p>A spreadsheet can be enough for an initial workshop, provided that the scenario identities and approval status are clear. Then express the small amount and identity rules in automated tests or a suitable test framework. Python with integer cents gives us an inexpensive model of the agreed example; a real SAP integration needs its own supported test interfaces and prepared, authorised test data. Choose the level of the check deliberately. A fast local test can expose a boundary mistake, while the real environment is required to observe credit master data, exposure, configured statuses, delayed updates and follow-on processing.</p>
    <p>An AI assistant can help extract candidate rules from a specification and suggest cases. Ask it to state the source criterion and identify an uncertainty rather than invent the expected result. For example, if it suggests that an order at the limit is blocked, compare that claim with the actual approved rule. Let the people who own that rule resolve the ambiguity, then use deterministic tests to check the approved behaviour.</p>
    <p>Review coverage in terms of conditions, not simply the number of test rows. Ask which plausible incorrect implementation each test would detect. Remove the exact-limit test, and an accidental greater-than-or-equal comparison may survive. Remove the missing-evidence test, and a default of zero might be treated as good credit. Remove the repeated-request test, and duplicate commitment may survive. A small suite that can expose these distinct defects is more valuable than a long collection of nearly identical happy paths.</p>
    <p>The cue I would keep is partition, boundary, combination, sequence. Identify the important groups of inputs, exercise the transitions between them, combine the conditions that matter and test how the business state changes over time. This gives us a scenario set that explains the requirement as well as a basis for checking the implementation.</p>
  </section>

  <section>
    <h2 id="after-listening-scenario-design">After listening: derive tests that distinguish competing behaviours</h2>
    <p>Use the worked credit policy above. Assign criteria to amount eligibility, credit review, account block, evidence validity and repeated requests. Identify boundaries in cents and relevant combinations; agree the expected result before running an implementation. Save this standalone Python 3.10+ example as <code>scenario.py</code> and run <code>python3 scenario.py</code>.</p>
    <pre><code class="language-python">from dataclasses import dataclass, replace

LIMIT = 5_000_000  # cents

@dataclass(frozen=True)
class Order:
    request_id: str
    account: str
    segment: str
    currency: str
    cents: int

@dataclass(frozen=True)
class Evidence:
    account: str
    segment: str
    currency: str
    exposure: int | None
    current: bool
    blocked: bool

def decide(order, evidence):
    if type(order.cents) is not int or order.cents &lt;= 0 or order.currency != &quot;EUR&quot;:
        return &quot;invalid&quot;
    if (order.account, order.segment, order.currency) != (evidence.account, evidence.segment, evidence.currency):
        return &quot;evidence hold&quot;
    if not evidence.current or type(evidence.exposure) is not int or evidence.exposure &lt; 0:
        return &quot;evidence hold&quot;
    if evidence.blocked:
        return &quot;account hold&quot;
    if evidence.exposure + order.cents &gt; LIMIT:
        return &quot;credit review&quot;
    return &quot;eligible&quot;

class Ledger:
    # Single-process sequential illustration, not a distributed credit service.
    def __init__(self, evidence):
        self.evidence = evidence
        self.seen = {}
        self.accepted = set()

    def submit(self, order):
        prior = self.seen.get(order.request_id)
        if prior is not None and prior != order:
            return &quot;identity conflict&quot;
        if order.request_id in self.accepted:
            return &quot;already accepted&quot;
        # Invalid input may be corrected under a new request identity.
        self.seen[order.request_id] = order
        result = decide(order, self.evidence)
        if result == &quot;eligible&quot;:
            self.evidence = replace(self.evidence, exposure=self.evidence.exposure + order.cents)
            self.accepted.add(order.request_id)
            return &quot;accepted&quot;
        return result

ev = Evidence(&quot;C1&quot;, &quot;S1&quot;, &quot;EUR&quot;, 4_800_000, True, False)
order = Order(&quot;O1&quot;, &quot;C1&quot;, &quot;S1&quot;, &quot;EUR&quot;, 200_000)
# Amount boundaries, invalid input and independent decision conditions.
assert decide(replace(order, cents=100_000), ev) == &quot;eligible&quot;
assert decide(replace(order, cents=199_999), ev) == &quot;eligible&quot;
assert decide(order, ev) == &quot;eligible&quot;
assert decide(replace(order, cents=200_001), ev) == &quot;credit review&quot;
assert decide(replace(order, cents=0), ev) == &quot;invalid&quot;
assert decide(replace(order, cents=-1), ev) == &quot;invalid&quot;
assert decide(replace(order, cents=200_000.0), ev) == &quot;invalid&quot;
assert decide(replace(order, cents=True), ev) == &quot;invalid&quot;
assert decide(replace(order, currency=&quot;USD&quot;), ev) == &quot;invalid&quot;
assert decide(order, replace(ev, blocked=True)) == &quot;account hold&quot;
assert decide(order, replace(ev, exposure=None)) == &quot;evidence hold&quot;
assert decide(order, replace(ev, current=False)) == &quot;evidence hold&quot;
assert decide(order, replace(ev, exposure=-1)) == &quot;evidence hold&quot;
assert decide(order, replace(ev, account=&quot;C2&quot;)) == &quot;evidence hold&quot;
assert decide(order, replace(ev, segment=&quot;S2&quot;)) == &quot;evidence hold&quot;
assert decide(order, replace(ev, currency=&quot;USD&quot;)) == &quot;evidence hold&quot;
assert decide(replace(order, cents=200_001), replace(ev, blocked=True)) == &quot;account hold&quot;
assert decide(order, replace(ev, current=False, blocked=True)) == &quot;evidence hold&quot;
# State changes and same-identity replay.
ledger = Ledger(ev)
first = replace(order, cents=150_000)
second = replace(order, request_id=&quot;O2&quot;, cents=100_000)
assert ledger.submit(first) == &quot;accepted&quot;
assert ledger.evidence.exposure == 4_950_000
assert ledger.submit(second) == &quot;credit review&quot;
assert ledger.evidence.exposure == 4_950_000
assert ledger.submit(first) == &quot;already accepted&quot;
assert ledger.evidence.exposure == 4_950_000
assert ledger.submit(replace(first, cents=1)) == &quot;identity conflict&quot;
assert ledger.submit(replace(second, cents=1)) == &quot;identity conflict&quot;
assert len(ledger.accepted) == 1
# A held order may be reassessed only when current evidence is supplied.
recover = Ledger(replace(ev, current=False))
assert recover.submit(order) == &quot;evidence hold&quot;
assert not recover.accepted
assert recover.submit(order) == &quot;evidence hold&quot;
recover.evidence = ev
assert recover.submit(order) == &quot;accepted&quot;
assert recover.evidence.exposure == LIMIT
assert recover.submit(order) == &quot;already accepted&quot;
assert recover.evidence.exposure == LIMIT
print(&quot;34 illustrative scenario checks passed&quot;)
</code></pre>
    <p>Expected: 34 illustrative scenario checks passed. Values immediately below, at and above the credit limit distinguish inclusive from exclusive comparisons. Unknown, stale, invalid or wrong-scope evidence does not authorise release. The first 1,500 EUR order increases the illustrative commitment to 49,500 EUR, so a second 1,000 EUR order needs review. Replaying the accepted identity causes no extra commitment; changed content under the same identity conflicts. A held request may be reassessed with confirmed current evidence. Nine deliberately faulty variants failed the checks.</p>
    <p>The model is sequential and uses a simplified new-order policy, not SAP configuration, live credit exposure, actual authentication, authorisation, persistence or overlapping transactions. In a real landscape use approved test data and validate source scope and precision, configured check rules, credit decisions, authorised release, order change and cancellation, failure recovery and concurrent operations through supported interfaces. The scenario design does not establish production readiness.</p>
    <h3>Further reading</h3>
    <ul>
      <li><a href="https://istqb.org/certifications/certified-tester-foundation-level-ctfl-v4-0/">ISTQB Certified Tester Foundation Level: test design techniques</a></li>
      <li><a href="https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/7b24a64d9d0941bda1afa753263d9e39/4e63bf186cc943be821bc0b8be3557a6.html">SAP Help: Credit Check Process</a></li>
      <li><a href="https://help.sap.com/docs/sap_s4hana_cloud/918bca53037f408f91a2295d04ac16bc/028c1ea8fcd743bc81fdd4c3b55983e3.html">SAP Help: Documented Credit Decisions</a></li>
    </ul>
  </section>

  <section>
    <h2>What this skill is for</h2>
    <p>Test scenarios are the bridge between "what the system must do" and "how we will prove it does it." This skill converts requirements and acceptance criteria into structured test scenarios that cover positive paths, negative paths, boundary conditions, and exploratory conditions. A test scenario is higher-level than a test case: it describes the condition to verify, not the exact click-by-click steps. The output is a Test Scenario Set that maps each scenario back to its requirement, classifies the test type, and identifies the data needed. This gives test planners coverage visibility and gives developers clarity on edge cases before they build.</p>
  </section>

  <section>
    <h2>When to use this skill</h2>
    <ul>
      <li>Acceptance criteria are approved and the test team needs to know what to verify.</li>
      <li>A test plan is being created and coverage must be estimated before effort is committed.</li>
      <li>Developers need to understand edge cases, error conditions, and boundary values before implementation.</li>
      <li>Regression testing must be scoped and you need to know which scenarios are already covered by existing tests.</li>
      <li>A new feature or change request needs verification, and no one has written down what to test.</li>
      <li>An AI agent is generating test cases and needs a structured scenario list as input.</li>
    </ul>
  </section>

  <section>
    <h2>Real work situations</h2>

    <h3>SAP credit management: positive, negative, and boundary</h3>
    <p>The illustrative approved rule allows a new order only when eligible existing commitment plus the positive new amount is at or below 50,000 EUR, with complete current evidence and no independent account block. With 48,000 EUR already committed, select 1,999.99, 2,000.00 and 2,000.01 EUR for boundary scenarios; the first two qualify and the third requires review. Verify the actual configured SAP rule, relevant exposure and currency, status and follow-on restrictions instead of assuming these example values always apply.</p>

    <h3>Order intake integration: error and retry scenarios</h3>
    <p>For an order intake interface (a web service, event consumer or existing IDoc flow), agree the permitted data, business completion target and retry contract. Test valid and invalid material references, the approved maximum payload size, maintenance downtime, duplicate request identity, uncertain response and overlapping operations for the same account. Verify the final business document and effect against the applicable status and recovery policy, rather than assuming a specific error queue or throughput.</p>

    <h3>Master data migration: validation and reconciliation</h3>
    <p>For a customer migration, derive scenarios from approved selection, key mapping and data quality rules: include a valid active customer, an excluded inactive customer, a missing tax number with the relevant country rule, conflicting target identity, and names containing supported special characters. Match the target customer and field-level reconciliation result to the actual migration contract. An account group is a classification, not a unique customer identifier.</p>
  </section>

  <section>
    <h2>Inputs required</h2>
    <ul>
      <li>Approved requirements with unique IDs and clear requirement statements.</li>
      <li>Acceptance Criteria Set for each requirement, covering normal, boundary, and error cases.</li>
      <li>System documentation showing transactions, fields, tables, and business objects involved.</li>
      <li>Approved synthetic or appropriately protected test data samples that represent normal and edge cases.</li>
      <li>Business rules catalog showing decision logic, validation rules, and exception handling.</li>
      <li>Existing test plan or regression test suite to avoid duplication (if available).</li>
      <li>Non-functional requirements: performance thresholds, availability windows, and data volume limits.</li>
    </ul>
  </section>

  <section>
    <h2>Questions to ask</h2>
    <ul>
      <li>What is the positive path: given valid data and normal conditions, what must happen?</li>
      <li>What is the boundary condition: the largest value, the smallest value, the edge of a range?</li>
      <li>What happens when required data is missing, invalid, or formatted incorrectly?</li>
      <li>What happens when the system is unavailable, under load, or in maintenance mode?</li>
      <li>What happens when two users or two processes attempt the same action simultaneously?</li>
      <li>What existing behavior must remain unchanged, and how do we verify it is not broken?</li>
      <li>Which data combinations are dangerous or historically problematic?</li>
      <li>What would a malicious or mistaken user do that the system must handle gracefully?</li>
    </ul>
  </section>

  <section>
    <h2>Working method</h2>
    <ol>
      <li><strong>Read the requirement and acceptance criteria.</strong> Ensure the requirement is approved and the acceptance criteria are testable. If criteria are missing, stop and request them.</li>
      <li><strong>Identify the positive scenario.</strong> Define the normal case: valid data, standard conditions, expected outcome. This is the baseline scenario.</li>
      <li><strong>Identify boundary scenarios.</strong> Find the edges of valid input: maximum credit limit, minimum order value, longest material description, largest supported message payload. Define the expected behavior at each boundary.</li>
      <li><strong>Identify negative and error scenarios.</strong> Define what happens with invalid data, missing fields, unauthorized access, system downtime, and concurrent actions. Specify the observable outcome and relevant recovery or non-effect; not every negative test requires a rollback or an error message.</li>
      <li><strong>Identify exploratory scenarios.</strong> Define unusual but realistic conditions: high volume, slow network, corrupted data, unexpected sequence of events. These are not always automated but must be considered.</li>
      <li><strong>Map each scenario to its basis.</strong> Link acceptance scenarios to approved requirements and criteria; link exploratory work to a defined risk or investigation objective.</li>
      <li><strong>Classify test type.</strong> Label each scenario: positive, negative, boundary, exploratory, regression, or performance. This helps with coverage estimation and test planning.</li>
      <li><strong>Estimate coverage.</strong> Map relevant partitions, boundaries, decisions, transitions and business risks to scenarios. Count planned and exercised coverage separately and flag gaps.</li>
      <li><strong>Document in a Test Scenario Set.</strong> Use the template below. Include scenario ID, description, linked requirement, test type, preconditions, expected outcome, and test data needs.</li>
      <li><strong>Validate with stakeholders.</strong> Walk through the scenario set with the requirement owner and a tester. Confirm that the scenarios match intent and are executable.</li>
    </ol>
  </section>

  <section>
    <h2>Decision rules</h2>
    <ul>
      <li>If a requirement has no acceptance criteria, do not derive scenarios yet. Request criteria first.</li>
      <li>If a scenario cannot be executed in the test environment, flag it and request environment or data changes.</li>
      <li>If multiple scenarios test the same condition with the same data, consolidate them into one scenario.</li>
      <li>If a scenario requires production data, require anonymization or synthetic data creation before testing.</li>
      <li>Prioritize critical business effects for appropriate verification in the relevant environment; combine automation and human review where each adds evidence.</li>
      <li>If a scenario changes existing data, require a rollback plan or a dedicated test environment refresh.</li>
      <li>For acceptance testing, define an expected outcome or observation before execution. For exploratory work, specify the investigation objective and how observations will be assessed.</li>
    </ul>
  </section>

  <section>
    <h2>Deliverables</h2>
    <ul>
      <li><strong>Test Scenario Set</strong> — Per requirement or per feature. Contains scenario ID, description, linked requirement, test type, preconditions, expected outcome, and test data needs. See template below.</li>
      <li><strong>Coverage Matrix</strong> — Table tracing accepted criteria to relevant conditions, scenarios, execution state and residual gaps.</li>
      <li><strong>Test Data Requirements</strong> — List of data needed, source system, creation method, and anonymization requirements.</li>
    </ul>
  </section>

  <section>
    <h2>Templates</h2>

    <h3>Test Scenario Set (compact)</h3>
    <pre><code>---
artifact: Test Scenario Set
id: TS-001
requirement: Link to requirement
status: draft | reviewed | approved
---

## Scenario: Positive — Normal case
- ID: TS-001-POS
- Description: &lt;What is being tested&gt;
- Requirement: REQ-001
- Acceptance Criterion: AC-001-A
- Preconditions: &lt;System state and data before test&gt;
- Steps: &lt;High-level actions, not click-by-click&gt;
- Expected outcome: &lt;What must be true after the test&gt;
- Test data: &lt;What data is needed and where to get it&gt;
- Environment: &lt;System and client&gt;

## Scenario: Boundary — Edge of valid range
- ID: TS-001-BND
- Description: &lt;What is being tested&gt;
- Requirement: REQ-001
- Acceptance Criterion: AC-001-B
- Preconditions: &lt;System state and data before test&gt;
- Steps: &lt;High-level actions&gt;
- Expected outcome: &lt;What must be true after the test&gt;
- Test data: &lt;What data is needed&gt;
- Environment: &lt;System and client&gt;

## Scenario: Negative — Error or invalid input
- ID: TS-001-NEG
- Description: &lt;What is being tested&gt;
- Requirement: REQ-001
- Acceptance Criterion: AC-001-C
- Preconditions: &lt;System state and data before test&gt;
- Steps: &lt;High-level actions&gt;
- Expected outcome: &lt;Error message, status, log entry, or block&gt;
- Test data: &lt;What data is needed&gt;
- Environment: &lt;System and client&gt;

## Scenario: Exploratory — Unusual condition
- ID: TS-001-EXP
- Description: &lt;What is being tested&gt;
- Requirement: REQ-001
- Preconditions: &lt;System state and data before test&gt;
- Steps: &lt;High-level actions&gt;
- Investigation objective: &lt;What to investigate and how to assess observations&gt;
- Test data: &lt;What data is needed&gt;
- Environment: &lt;System and client&gt;

## Coverage summary
- Positive: &lt;count&gt;
- Boundary: &lt;count&gt;
- Negative: &lt;count&gt;
- Exploratory: &lt;count&gt;
- Total: &lt;count&gt;
- Gaps: &lt;list uncovered conditions, transitions, risks and unavailable evidence&gt;
</code></pre>

    <h3>Coverage Matrix (compact)</h3>
    <pre><code>| Criterion | Condition or risk | Scenario | Planned evidence | State |
|-----------|-------------------|----------|------------------|-------|
| AC-01 | Exact inclusive limit | TS-02 | Decision and commitment | Planned |
| AC-04 | Stale evidence | TS-05 | Hold and no release | Planned |
| AC-01/02 | Overlapping orders | TS-07 | Both orders and exposure | Environment needed |
</code></pre>
  </section>

  <section>
    <h2>Quality checklist</h2>
    <ul>
      <li>Every testable approved requirement maps to sufficient relevant scenarios or an explicit verification gap.</li>
      <li>Scenarios cover relevant partitions, boundaries, combinations and transitions; any inapplicable technique or coverage gap is documented.</li>
      <li>Each scenario links to a specific requirement ID and acceptance criterion ID.</li>
      <li>Each scenario has a clear expected outcome, not just a description of the action.</li>
      <li>Test data is identified with source, creation method, and anonymization requirements.</li>
      <li>Scenarios are higher-level than test cases: they describe what to verify, not how to click.</li>
      <li>The Coverage Matrix identifies missing or untested conditions and their risk.</li>
      <li>All scenarios are validated with the requirement owner and a tester before execution.</li>
    </ul>
  </section>

  <section>
    <h2>Common mistakes</h2>
    <ul>
      <li><strong>Writing test cases instead of test scenarios.</strong> Consequence: the scenario set is too granular to give coverage overview. Test cases belong in the test tool; scenarios belong in the planning document.</li>
      <li><strong>Missing negative paths.</strong> Consequence: production failures on invalid data, missing permissions, or system errors that were never tested because only the happy path was considered.</li>
      <li><strong>Not linking scenarios to requirements.</strong> Consequence: orphan tests that cannot be traced to business value, and requirements that appear covered but are not.</li>
      <li><strong>Defining scenarios without expected outcomes.</strong> Consequence: testers do not know what constitutes pass or fail. The scenario is a task description, not a verification standard.</li>
      <li><strong>Deriving scenarios from vague requirements.</strong> Consequence: the scenarios test assumptions, not approved criteria. When the requirement is clarified, the scenarios are invalid.</li>
    </ul>
  </section>

  <section>
    <h2>Weak output vs Strong output</h2>

    <h3>Weak output</h3>
    <p>A vague list of test ideas with no structure: "Test that the system works. Test with invalid data. Test with large orders. Test during downtime. Make sure everything is fast enough." No requirement links, no expected outcomes, no data specifications, no classification of test types.</p>
    <p><strong>Why it fails:</strong> Testers cannot plan effort. Developers cannot understand edge cases. Coverage is unmeasurable. The output is indistinguishable from a brainstorming session.</p>

    <h3>Strong output</h3>
    <pre><code>---
artifact: Test Scenario Set
id: TS-CREDIT-001
requirement: Illustrative new-order credit control
status: example; actual approval required
---

AC-01: A positive new order may auto-release at or below the
       limit when evidence is current and the account is unblocked.
AC-02: Above the limit, hold for credit review.
AC-03: Independent account block prevents release.
AC-04: Missing, stale or wrong-scope evidence prevents release.
AC-05: Repeated request identity cannot repeat a commitment.

TS-01 (AC-01): Exposure 48,000 EUR; order 1,999.99.
Expected: eligible, no extra credit condition fails.
TS-02 (AC-01): Same exposure; order 2,000.00.
Expected: eligible, total exactly 50,000.
TS-03 (AC-02): Same exposure; order 2,000.01.
Expected: credit review, no automatic release.
TS-04 (AC-03): Same amount as TS-02, account blocked.
Expected: account hold.
TS-05 (AC-04): Same amount as TS-02, exposure missing or stale.
Expected: evidence hold; no automatic release.
TS-06 (AC-05): Accept 1,500 EUR, replay identical identity.
Expected: one resulting commitment; changed content conflicts.
TS-07 (AC-01/02): Submit overlapping 1,500 and 1,000 EUR orders.
Expected: automatic release cannot consume more than the available
credit; inspect both order records and final exposure.

Coverage gap: TS-07 requires an actual overlapping transaction test.
Also derive policy for existing-order changes and authorised exceptions.
Fixture cases do not prove SAP statuses or target-system effects.
</code></pre>
  </section>

  <section>
    <h2>Agent instructions</h2>

    <h3>AI Prompt Pattern</h3>
    <p><strong>Role:</strong> Test scenario designer for an SAP enterprise project.</p>
    <p><strong>Context:</strong> You have approved requirements with acceptance criteria. You need to create a Test Scenario Set that testers can use for planning and developers can use for understanding edge cases.</p>
    <p><strong>Task:</strong> Derive the relevant partitions, boundaries, combinations and sequences from approved requirements. Map acceptance scenarios to criteria and exploratory work to risks. Identify uncovered conditions and do not invent expected results.</p>
    <p><strong>Output format:</strong> Structured Test Scenario Set per requirement, followed by a Coverage Matrix table.</p>

    <ul>
      <li><strong>Never derive scenarios from a requirement without acceptance criteria.</strong> Request criteria first, then derive scenarios.</li>
      <li><strong>Choose the techniques that fit the rule.</strong> Include relevant positive, negative, boundary and transition cases, with exploratory scenarios driven by risk.</li>
      <li><strong>Link each acceptance scenario to its approved criterion.</strong> Link exploratory work to its investigation objective or risk.</li>
      <li><strong>Write scenarios, not test cases.</strong> Describe what to verify and the expected outcome. Do not write click-by-click instructions.</li>
      <li><strong>Define expected outcomes precisely.</strong> Include system status, field values, error messages, or log entries.</li>
      <li><strong>Identify test data explicitly.</strong> State what data, in which system, and how to obtain or create it.</li>
      <li><strong>Do not invent requirements or acceptance criteria.</strong> Derive only from approved inputs. If gaps exist, flag them.</li>
      <li><strong>Link to Atlas diagnostics</strong> when scenarios touch SAP validation. For example, incompletion procedure scenarios should reference <a href="/atlas/diagnostics/sap-incompletion-procedure-diagnostics/">SAP Incompletion Procedure Diagnostics</a>.</li>
    </ul>
  </section>

  <section>
    <h2>Related skills</h2>
    <ul>
      <li><a href="/skill-hub/business-analysis/acceptance-criteria-working-skill/">Acceptance Criteria Working Skill</a> — Use to produce the acceptance criteria that feed scenario derivation.</li>
      <li><a href="/skill-hub/business-analysis/requirements-elicitation-working-skill/">Requirements Elicitation Working Skill</a> — Use to produce the requirements that scenarios must trace to.</li>
      <li><a href="/skill-hub/decision-validation/requirements-review-checklist-working-skill/">Requirements Review Checklist Working Skill</a> — Use to verify that requirements are ready before scenarios are derived.</li>
    </ul>
  </section>

  <section>
    <h2>Related Atlas pages</h2>
    <ul>
      <li><a href="/atlas/diagnostics/sap-incompletion-procedure-diagnostics/">SAP Incompletion Procedure Diagnostics</a> — Validation context for completeness scenarios in order-to-cash.</li>
      <li><a href="/atlas/diagnostics/sap-release-strategy-diagnostics/">SAP Release Strategy Diagnostics</a> — Approval workflow context for scenarios involving block and release.</li>
    </ul>
  </section>

  <section>
    <h2>Verification status and limitations</h2>
    <p>This skill is a public working interpretation of test scenario derivation practices. It is not official ISTQB, BABOK, or SAP documentation. It focuses on enterprise and SAP contexts where scenarios must be concrete enough for testers to plan and developers to understand edge cases.</p>
    <p>Known limitations: the skill assumes requirements and acceptance criteria are already approved. The standalone exercise illustrates selected rules; the skill does not prescribe complete product-specific test automation, performance tooling or security testing. It treats scenarios as planning artifacts, not executable test scripts. Non-functional scenarios may require specialized tools or environments that are not always available.</p>
  </section>
  <section>
    <h2>Update log</h2>
    <ul><li><time datetime="2026-12-25">25 December 2026</time>: added a spoken walkthrough of partitions, boundaries, decision combinations and lifecycle scenarios, clarified the SAP credit example and requirement-based coverage, and ran 34 illustrative local checks.</li></ul>
  </section>
</article>
