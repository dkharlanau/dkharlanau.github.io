---
topics: ["business-analysis", "business-rules-discovery"]
layout: default
title: "Business Rules Discovery Working Skill"
description: "Discover a business rule from documents and interviews. Record the decision, inputs, exceptions and examples that a process owner can verify."
permalink: /skill-hub/business-analysis/business-rules-discovery-working-skill/
last_modified_at: 2026-12-26
status: reviewed
verified: true
---

<nav class="breadcrumbs" aria-label="Breadcrumb">
  <ol>
    <li><a href="/">Home</a></li>
    <li><a href="/skill-hub/">Skill Hub</a></li>
    <li><a href="/skill-hub/business-analysis/">Business Analysis</a></li>
    <li aria-current="page">Business Rules Discovery</li>
  </ol>
</nav>

<article class="section note-detail atlas-page">
  <p class="eyebrow">Skill Hub — Business Analysis</p>
  <h1>Business Rules Discovery Working Skill</h1>
  <p class="lead">Find the hidden decision logic that runs your business, write it down, and check whether your systems actually enforce it.</p>

  <section>
    <h2 id="listen-discover-the-rule-before-routing">Listen: Discover the rule before routing an order</h2>
    <p>A business rule is understood when two people can apply it to the same relevant facts and explain why they reach the same outcome. It is not understood simply because a sentence appears in a requirements document, or because the current system seems to behave consistently. Before automating a decision, make the conditions, the result and the exceptions explicit. Then challenge the rule with examples the person responsible for the policy is willing to confirm.</p>
    <p>Consider a company buying equipment for its offices and warehouses. The procurement team creates purchase orders in an enterprise system. Managers, directors and a vice president can approve different values of orders. The company wants to replace a collection of approval spreadsheets and emails with a clear workflow. Everyone agrees that large purchases should receive more careful approval. On the surface, this looks like a straightforward configuration exercise. But let us spend a little time understanding the decision before opening the configuration screen.</p>
    <p>During a workshop, the purchasing manager says that small orders go to a manager and larger orders go to a director. The finance team explains that a director approves purchases from five thousand euros to fifty thousand euros. A process document says that a manager may approve orders up to five thousand euros. Now imagine a purchase order for exactly five thousand euros. Both descriptions appear to apply. One person expects the manager, another expects the director. The system has to choose a route, but no one has yet established which route is correct.</p>
    <p>This is a good example of why a rule needs more than a name and a threshold. We need an exact boundary, the amount being compared, the currency and the point in the process at which the amount is measured. We also need the result of the decision. Does it identify an approval role, start an approval process, or approve the purchase immediately? Those are different outcomes. For this case, the decision only selects the required route. It does not authorize anyone to approve or release an actual order.</p>
    <h3>Start with the decision, not the current implementation</h3>
    <p>I would ask the business to explain what it is trying to protect. Perhaps the requirement is to prevent commitments above a person&#x27;s approved limit. The process includes submitting an order for approval, recording a decision, and releasing it for further processing. The business rule assigns the required approver based on the facts of the order and the applicable policy. The workflow implements that rule. We can separate all four without pretending they are independent: the rule supports the requirement, the decision happens in the process, and the implementation makes the decision operational.</p>
    <p>Now we can investigate the current system. If the existing workflow puts an order of exactly five thousand euros in the manager&#x27;s queue, that gives us evidence of its current behaviour. It does not establish the approved policy. Perhaps the approval process was configured from an older version of the document. Perhaps an implementation used a comparison that included the boundary accidentally. Or perhaps the finance team described its rule imprecisely in the workshop. The observed outcome helps us find where to ask a better question. It cannot answer that question on its own.</p>
    <p>The same is true of transactions from the past. An emergency order may have been processed without the ordinary approval route. The order might have been covered by a legitimate temporary exception, or somebody might have used a manual recovery process when the workflow failed. We should not infer a general emergency exemption from one historical case. Ask which authority approved it, what the exception covered and whether it was allowed to become permanent. A repeated workaround may be evidence that a rule needs attention, but frequency does not turn it into an approved policy.</p>
    <p>When working with an AI assistant, the distinction becomes even more useful. We can ask the model to read a policy document and propose a list of conditions, or compare a procedure with the available examples. It may find sentences that our eyes skipped. But it should not silently resolve a conflict between the manager&#x27;s document and the finance document and present a clean decision table as if the disagreement had disappeared. Keep the competing statements attached to their sources, including the versions and relevant passages. The model is helping to discover the decision. The business owns the decision.</p>
    <h3>Turn vague boundaries into examples someone can approve</h3>
    <p>Let us return to the amount thresholds. Imagine the owner of the procurement policy agrees that the manager route covers positive amounts below five thousand euros; the director route covers amounts from five thousand euros to fifty thousand euros, including fifty thousand; and the vice president route covers amounts above fifty thousand. These figures are an agreed example for this exercise, not an assertion about SAP standard behavior or a real company policy.</p>
    <p>With that definition, four thousand nine hundred and ninety-nine euros and ninety-nine cents goes to a manager. Exactly five thousand goes to the director. Exactly fifty thousand remains with the director. Fifty thousand euros and one cent goes to the vice president. Each of those examples tells us something different. Values far away from the boundary do not reveal whether the comparison includes or excludes the amount at the boundary. This is why I would write the smallest meaningful amount on each side of every limit and ask the policy owner to confirm the result. A ten-thousand-euro example cannot test the five-thousand-euro boundary.</p>
    <p>We also need to be careful with the money itself. Does the policy use net value before tax or the gross value including tax? Does it include freight, discounts and other costs? Does it apply to an individual line or to the complete commercial commitment? An order for four thousand nine hundred euros with a tax amount that takes it over the limit could take a different approval route depending on the answer. If we only document an amount called total, a developer and an analyst may choose different fields and both believe they followed the rule.</p>
    <p>For this lesson, assume the company has explicitly chosen the approved net amount of the complete order expressed in euros, with a defined rounding convention to cents. The examples below use integer cents to avoid the accidental approximation of decimal currency values in ordinary binary floating-point arithmetic. The business must still define how the net amount and the conversion to euros are calculated. If an order is entered in another currency, choose a permitted exchange rate source, the effective date and how rounding is performed before the approval amount is compared. An exchange rate selected by convenience at the moment of reporting might not match the rate used when the decision was made.</p>
    <p>What should we do if the approved amount is absent or the currency conversion has not been established? The amount is not zero. We do not know the value to compare. In this example the order needs review, not the lowest approval route. The same principle applies to a policy that does not cover the legal entity requesting the order. A missing or out-of-scope rule is a different result from a rule that explicitly allows a manager to approve.</p>
    <h3>Make the exception explicit rather than hiding it in the flow</h3>
    <p>Suppose a warehouse suddenly needs a replacement component. Someone calls it an emergency purchase and wants the workflow to be faster. A phrase like “emergencies are expedited” may have a clear intention but still lacks a decision rule. What qualifies as an emergency? Who establishes it? Is there a value limit? Does the classification change an approver, allow a different sequence or only request higher priority for the same approval?</p>
    <p>For the example, imagine the owner has chosen a narrow rule: a verified emergency of at most ten thousand euros can request expedited processing. It does not replace the required amount-based approver, and the system still checks that the request is in scope. A record without an agreed emergency reason remains on review until it can be resolved. An emergency request above the limit cannot enter that expedited route. We do not conclude that the purchase itself is prohibited; we record that the exception requires review. The standard route and the exception decision have separate responsibilities.</p>
    <p>Notice how much ambiguity disappears if we make those two decisions separate. One gives us the minimum required approval role. The other says whether the request is eligible for expedited processing or needs review. If we instead use one long list of rules that starts with “if emergency, approve,” we may accidentally bypass the amount policy just because it appears later in the list. In a real implementation, the exact priority and interaction between rules must be documented and agreed rather than guessed from their order in the spreadsheet.</p>
    <p>A decision table is a useful way to make this visible. The rows have conditions and outcomes, and the decision table needs a defined rule for what happens when more than one row applies. Decision Model and Notation, or DMN, provides formal ways to represent decision tables and their matching policies. A unique-hit table is suitable when the intention is that no two rows match the same set of inputs. If overlap is intentional, a suitable hit policy must express how the outcomes are selected or combined. The rule owner needs to agree on this meaning; a tool&#x27;s default behaviour is not a substitute for that decision.</p>
    <p>For our three amount bands, I would use a unique result. If two rows match, return a policy conflict and stop the routing decision. If no row matches, return a policy gap. We can exercise those outcomes by deliberately changing one boundary in a copy of the table. A rule engine might be useful when many different teams maintain related decisions. For a small rule, a short deterministic function and a set of reviewed examples may be easier to test and understand. The value of the table is exposing the decision, not making the software architecture more fashionable.</p>
    <h3>Give the rule a version, a scope and an effective time</h3>
    <p>A complication appears when procurement changes its approval limits. Suppose the director&#x27;s lower threshold changes from five thousand euros to seven thousand euros on the first of July. An order for six thousand euros that was submitted for approval at the end of June belongs to the previous policy under one possible interpretation. The same amount submitted in July belongs to the new policy. This does not mean every company should use the date of submission. Some choose another decision event, and they may have specific transition rules. The important thing is to name the event and include it in the policy design.</p>
    <p>I would ask the owner what happens to orders that are already waiting for approval when the policy changes. Do they continue under the earlier policy? Are they evaluated again? What if the amount itself changes during the approval process? Those are distinct decisions. If an approved purchase order for four thousand euros is later changed to eight thousand euros, we cannot assume the original approval covers the revised amount. The example below deliberately routes the revised facts again and records the order revision and policy version. The rules for accepting or invalidating an actual approval are separate controls and require evidence of the approver&#x27;s authority and the approved revision.</p>
    <p>A version label alone is not enough if we cannot establish which policy applies. Keep the scope and effective interval beside each version. If two versions cover the same legal entity and time, the software must not choose the one that happens to appear last in a file. If no version covers that scope and time, we should not silently use the most convenient old rule. These conditions produce review outcomes that are useful to analysts and operations. A valid catalog can then let us reconstruct why a specific input took a particular route, without confusing today&#x27;s policy with yesterday&#x27;s decision.</p>
    <h3>Compare the policy model with the actual workflow</h3>
    <p>When the business has agreed on the conditions and examples, we can turn to implementation. SAP S/4HANA Flexible Workflow for purchasing documents supports the configuration of starting conditions, workflow steps and recipient determination. The SAP documentation for purchase orders explains the order in which workflows are evaluated, describes the default workflow in that configuration, and covers conditions that can restart approval after changes. This means that inspecting the order of the workflows and the fallback case can be just as important as inspecting an individual condition. The available configuration, fields and restart behaviour depend on the specific edition, release and setup.</p>
    <p>Do not assume that the example amount table is an exact description of an existing SAP workflow. Instead, compare the expected route for the same order facts and policy with what the target implementation actually produces. Try the exact thresholds, missing values, the special exception, and a change in the amount after submission. Record which workflow was chosen, what the system actually did, and the evidence of any discrepancy. For an ERP migration, that comparison also helps distinguish current behaviour that must be preserved from old behaviour that the business has deliberately decided to change.</p>
    <p>An enforcement map is useful here. If the target system selects a role but a person still decides which recipient is authorized, the map should record that boundary. If an exception is checked outside the system, it may still be a valid manual control, but the owner and evidence must be clear. If an approval result can be overridden, the override mechanism deserves its own rule and tests. A missing rule in code is not always a missing business control, and a rule present in code is not always actually effective.</p>
    <p>As a final check, return to the person who owns the decision. Show the examples without revealing the expected route first. Ask what would happen at the boundary, when information is missing, which exception can apply, and which version is in force. If the answer is different from the decision table, investigate the reason and correct the draft. Do not silently change a policy to make tests pass. The aim is to create examples that expose disagreement early, when the cost of changing a sentence is much smaller than changing a workflow or repairing wrongly routed transactions.</p>
    <p>Remember four things about any business rule: the facts it uses, the outcome it produces, the exception it permits, and the version under which it applies. If those are explicit, we can hold a practical discussion with the policy owner and a developer can implement a rule that is easier to verify. If they are not explicit, an AI-generated document, a decision table or an ERP configuration may look complete while still leaving the business decision unresolved.</p>
  </section>

  <section>
    <h2 id="after-listening-test-the-approval-boundaries">After listening: Test the approval boundaries</h2>
    <p>The following example is a deterministic routing exercise, not an organization’s policy or an SAP implementation. Purchase order amounts are positive integer euro cents under an assumed agreed net-value basis; conversion and rounding are outside this model. The submission date and legal entity select one applicable policy version. A route names the required role, never an authorized individual or evidence that the order was approved or released.</p>
    <ol>
      <li>Copy the code into <code>route_policy.py</code> and run <code>python3 route_policy.py</code> with Python 3.10 or later. No credentials, material cost, external services or model are required.</li>
      <li>Predict the route for exactly 5,000 euros and 50,000 euros, one cent above each, and a 6,000 euro order submitted on either side of July 1. Ask what changes when the amount basis cannot be confirmed or the scope is not covered.</li>
      <li>Read the overlap and gap examples. Note that an expedited request preserves the same approval role and an unverified or over-limit exception requires review. These are example policy decisions, not general procurement rules.</li>
      <li>Compare a revision of the same order. The route is recalculated and the output includes the revised facts. In a real approval workflow, revision changes, policy transitions, evidence of approval and release authorization need their own explicit controls. The function does not implement those controls.</li>
    </ol>
    <pre><code class="language-python">from dataclasses import dataclass, replace
from datetime import date


@dataclass(frozen=True)
class Band:
    lower: int
    upper_exclusive: int | None
    role: str

    def matches(self, cents):
        return self.lower &lt;= cents and (
            self.upper_exclusive is None or cents &lt; self.upper_exclusive
        )


@dataclass(frozen=True)
class Policy:
    version: str
    entity: str
    start: date
    end_exclusive: date | None
    bands: tuple[Band, ...]


@dataclass(frozen=True)
class Order:
    id: str
    revision: int
    entity: str
    submitted: date
    approved_net_eur_cents: int | None
    amount_basis_confirmed: bool
    emergency: bool | None = False
    emergency_reason_verified: bool = False


def bands(manager_upper):
    # Half-open ranges in integer cents; 50,000.00 remains Director.
    return (
        Band(1, manager_upper, &quot;Manager&quot;),
        Band(manager_upper, 5_000_001, &quot;Director&quot;),
        Band(5_000_001, None, &quot;Vice President&quot;),
    )


V1 = Policy(&quot;P1&quot;, &quot;EU-DEMO&quot;, date(2027, 1, 1), date(2027, 7, 1), bands(500_000))
V2 = Policy(&quot;P2&quot;, &quot;EU-DEMO&quot;, date(2027, 7, 1), None, bands(700_000))
POLICIES = (V1, V2)


def decide(order, policies=POLICIES):
    # Select by scope and the agreed submission event. No auto-approval.
    basis = (order.id, order.revision, order.entity, order.submitted.isoformat(),
             order.approved_net_eur_cents)
    candidates = [
        p for p in policies
        if p.entity == order.entity and p.start &lt;= order.submitted
        and (p.end_exclusive is None or order.submitted &lt; p.end_exclusive)
    ]
    if len(candidates) != 1:
        return basis, None, None, &quot;review-policy-gap&quot; if not candidates else &quot;review-policy-conflict&quot;
    p = candidates[0]
    amount = order.approved_net_eur_cents
    if order.amount_basis_confirmed is not True or type(amount) is not int or amount &lt;= 0:
        return basis, p.version, None, &quot;review-amount&quot;
    hits = [b.role for b in p.bands if b.matches(amount)]
    if len(hits) != 1:
        return basis, p.version, None, &quot;review-rule-gap&quot; if not hits else &quot;review-rule-conflict&quot;
    role = hits[0]
    if order.emergency is False:
        return basis, p.version, role, &quot;standard&quot;
    if order.emergency is True and order.emergency_reason_verified is True and amount &lt;= 1_000_000:
        return basis, p.version, role, &quot;expedited&quot;
    # Unresolved emergency classification or reason does not waive the role.
    return basis, p.version, role, &quot;review-exception&quot;


JUNE = date(2027, 6, 30)
JULY = date(2027, 7, 1)


def sample(amount, **changes):
    return replace(Order(&quot;PO-17&quot;, 1, &quot;EU-DEMO&quot;, JUNE, amount, True), **changes)


def expected(order, version, role, result, policies=POLICIES):
    outcome = decide(order, policies)
    assert outcome[1:] == (version, role, result), (order, outcome)


if __name__ == &quot;__main__&quot;:
    for amount, role in [
        (1, &quot;Manager&quot;), (499_999, &quot;Manager&quot;), (500_000, &quot;Director&quot;),
        (500_001, &quot;Director&quot;), (5_000_000, &quot;Director&quot;),
        (5_000_001, &quot;Vice President&quot;), (5_000_002, &quot;Vice President&quot;),
    ]:
        expected(sample(amount), &quot;P1&quot;, role, &quot;standard&quot;)
    for amount, role in [
        (499_999, &quot;Manager&quot;), (500_000, &quot;Manager&quot;), (699_999, &quot;Manager&quot;),
        (700_000, &quot;Director&quot;), (700_001, &quot;Director&quot;),
        (5_000_000, &quot;Director&quot;), (5_000_001, &quot;Vice President&quot;)
    ]:
        expected(sample(amount, submitted=JULY), &quot;P2&quot;, role, &quot;standard&quot;)
    for amount in (None, 0, -1, True, 500_000.0):
        expected(sample(amount), &quot;P1&quot;, None, &quot;review-amount&quot;)
    expected(sample(500_000, amount_basis_confirmed=False), &quot;P1&quot;, None, &quot;review-amount&quot;)
    expected(sample(500_000, entity=&quot;OTHER&quot;), None, None, &quot;review-policy-gap&quot;)
    expected(sample(500_000, submitted=date(2026, 12, 31)), None, None, &quot;review-policy-gap&quot;)
    expected(sample(500_000, submitted=JULY), None, None, &quot;review-policy-gap&quot;, (V1,))
    duplicate = replace(V1, version=&quot;P1-duplicate&quot;)
    expected(sample(500_000), None, None, &quot;review-policy-conflict&quot;, (V1, duplicate, V2))
    # Deliberately introduce an overlapping boundary or a one-cent gap.
    overlap = replace(V1, bands=(replace(V1.bands[0], upper_exclusive=500_001), *V1.bands[1:]))
    gap = replace(V1, bands=(replace(V1.bands[0], upper_exclusive=499_999), *V1.bands[1:]))
    expected(sample(500_000), &quot;P1&quot;, None, &quot;review-rule-conflict&quot;, (overlap, V2))
    expected(sample(499_999), &quot;P1&quot;, None, &quot;review-rule-gap&quot;, (gap, V2))
    for amount, role in [(499_999, &quot;Manager&quot;), (500_000, &quot;Director&quot;), (1_000_000, &quot;Director&quot;)]:
        expected(sample(amount, emergency=True, emergency_reason_verified=True), &quot;P1&quot;, role, &quot;expedited&quot;)
    expected(sample(1_000_001, emergency=True, emergency_reason_verified=True), &quot;P1&quot;, &quot;Director&quot;, &quot;review-exception&quot;)
    expected(sample(5_000_001, emergency=True, emergency_reason_verified=True), &quot;P1&quot;, &quot;Vice President&quot;, &quot;review-exception&quot;)
    expected(sample(499_999, emergency=True), &quot;P1&quot;, &quot;Manager&quot;, &quot;review-exception&quot;)
    expected(sample(499_999, emergency=None), &quot;P1&quot;, &quot;Manager&quot;, &quot;review-exception&quot;)
    expected(sample(None, emergency=True, emergency_reason_verified=True), &quot;P1&quot;, None, &quot;review-amount&quot;)
    original = sample(400_000)
    revised = replace(original, revision=2, approved_net_eur_cents=800_000)
    expected(original, &quot;P1&quot;, &quot;Manager&quot;, &quot;standard&quot;)
    expected(revised, &quot;P1&quot;, &quot;Director&quot;, &quot;standard&quot;)
    assert decide(original)[0] != decide(revised)[0]
    assert decide(revised)[0] == (&quot;PO-17&quot;, 2, &quot;EU-DEMO&quot;, &quot;2027-06-30&quot;, 800_000)
    # This is a routing result, NOT evidence of approval or release.
    assert decide(revised)[3] in (&quot;standard&quot;, &quot;expedited&quot;, &quot;review-exception&quot;)
    print(&quot;39 illustrative routing checks passed; no actual workflow or approval tested.&quot;)</code></pre>
    <p>Expect 39 illustrative checks to pass. Thirteen deliberately faulty variants were rejected locally, including permissive boundary comparisons, choosing the first matching rule or policy, ignoring currency basis, skipping emergency conditions and losing the revision. This demonstrates expected example logic, not completeness of the actual policy inventory, enforcement in an ERP, transaction-level authorization, or observed business benefits.</p>
    <p>Teach-back: how would you discover whether an existing workflow has the wrong boundary without assuming that it is incorrect simply because the owner remembers a different rule?</p>
    <h3>Further reading</h3>
    <ul>
      <li><a href="https://www.omg.org/spec/DMN/1.5/About-DMN">OMG Decision Model and Notation 1.5</a> for decision tables and hit policies.</li>
      <li><a href="https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/af9ef57f504840d2b81be8667206d485/c1acc9fa4c2041be952bb7c1c8f902ae.html">SAP: How to Configure the Flexible Workflow for Purchase Orders</a> for workflow order, start conditions and restart configuration; verify edition and release.</li>
      <li><a href="/labs/ai-ready/engineering/what-does-the-system-mean-by-ready/">What Does the System Mean by Ready?</a> for business meaning, evidence and decision authority.</li>
    </ul>
    <h3>Update log</h3>
    <ul><li>2026-12-26: Added a podcast-readable procurement walkthrough, rule boundary and conflict exercises, effective policy selection, and a versioned example routing result. Corrected arbitrary violation thresholds and clarified that unvalidated rules and examples are not approved policies.</li></ul>
  </section>

  <section>
    <h2>What this skill is for</h2>
    <p>Business rules are the decision logic that determines what happens when: who approves what, which customers get which terms, when an order blocks, how a price is calculated. Most of this logic lives in people's heads, scattered spreadsheets, or buried in code. This skill extracts rules independently of any system, documents them with conditions and outcomes, and maps where they are enforced, violated, or missing. The output prevents the common failure where a new system is built without critical logic, or where existing systems enforce rules that the business no longer wants.</p>
    <p>Two analysts should get the same decision for the same input. Agree on the expected outcome for a borderline case with the rule owner, then record it alongside the rule. <a href="https://www.omg.org/spec/DMN/1.5/About-DMN">OMG’s Decision Model and Notation specification</a> provides a formal representation for decisions and decision tables.</p>
  </section>

  <section>
    <h2>Business rule vs requirement vs process</h2>
    <p>These concepts are connected, but they answer different questions. Mixing them creates weak analysis. A process describes the flow of work. A requirement describes what the business needs. A business rule controls a decision or constrains what is allowed. The system implementation is only the technical way the current solution applies that logic.</p>

    <div class="table-scroll study-table" role="region" aria-label="Business rule, requirement, process, and implementation comparison" tabindex="0">
      <table class="study-table__table">
        <thead>
          <tr>
            <th>Concept</th>
            <th>Question it answers</th>
            <th>Example</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td><strong>Business process</strong></td>
            <td>What work happens, in what order, and who performs it?</td>
            <td>Sales creates an order → credit is checked → delivery is released → goods are shipped → billing is created.</td>
          </tr>
          <tr>
            <td><strong>Business requirement</strong></td>
            <td>What outcome or capability does the business need?</td>
            <td>High-risk sales must not be released without an approved credit decision.</td>
          </tr>
          <tr>
            <td><strong>Business rule</strong></td>
            <td>What condition decides, limits, calculates, or classifies the outcome?</td>
            <td>If credit exposure exceeds the approved limit, block the order for release by an authorized credit manager.</td>
          </tr>
          <tr>
            <td><strong>System implementation</strong></td>
            <td>How does the current solution enforce the rule?</td>
            <td>SAP credit check, a delivery or credit block, authorization, workflow, custom logic, or a manual control.</td>
          </tr>
        </tbody>
      </table>
    </div>

    <p>A useful mental model is: <strong>business need → requirement → process step → decision → business rule → system implementation → evidence of the result</strong>. One requirement can affect several process steps. One process step can contain several rules. A rule can exist even when no system currently enforces it.</p>

    <h3>How to recognize what you are hearing in a workshop</h3>
    <ul>
      <li>If the statement describes a sequence, hand-off, actor, trigger, or end state, it is probably a <strong>process</strong> statement.</li>
      <li>If it describes a needed outcome, capability, control, or constraint, it is probably a <strong>requirement</strong>.</li>
      <li>If it contains logic such as <em>if</em>, <em>only when</em>, <em>must not</em>, a threshold, eligibility condition, priority, or exception, it is probably a <strong>business rule</strong>.</li>
      <li>If it names a transaction, workflow, table, configuration object, API, user exit, or custom program, it is probably <strong>implementation</strong>, not the business rule itself.</li>
    </ul>

    <h3>Example: keep the four layers separate</h3>
    <p><strong>Requirement:</strong> prevent unapproved high-risk sales. <strong>Process:</strong> release a sales order for delivery. <strong>Rule:</strong> if credit exposure is above the approved limit, the order is blocked and only an authorized credit manager may release it. <strong>Implementation:</strong> SAP credit management, block logic, authorization, workflow, or another controlled mechanism.</p>
    <p>This separation matters during SAP design. If the implementation changes, the business requirement and rule may remain valid. If the business rule changes, changing configuration without understanding the requirement can solve the wrong problem.</p>
  </section>

  <section>
    <h2>When to use this skill</h2>
    <ul>
      <li>A system implementation or replacement is planned and no one knows all the rules the current system enforces.</li>
      <li>A process redesign keeps failing because different teams apply different versions of the same rule.</li>
      <li>A data quality investigation reveals records that violate policy but were created anyway.</li>
      <li>A compliance audit asks for documented business rules and the answer is "ask the person who retired last year."</li>
      <li>An integration mapping exercise needs to know which rules apply at which system boundary.</li>
      <li>An incident shows system behavior that contradicts business expectation, suggesting a hidden or changed rule.</li>
      <li>A master data governance setup needs validation rules with clear owners and override conditions.</li>
    </ul>
  </section>

  <section>
    <h2>Real work situations</h2>

    <h3>Customer credit limit assignment</h3>
    <p>A sales team complains that credit limits seem arbitrary. In this example, discovery produces three candidate rules for owner validation: new customers receive a 10,000 EUR limit by default; existing customers receive 3 times their average monthly billing; exceptions require CFO approval and are logged to audit. The current system enforces only the default rule. The other two are applied manually via spreadsheet and email, causing delays and inconsistency. The rule documentation must separate the business intent from the current broken implementation.</p>

    <h3>Purchase order approval hierarchy</h3>
    <p>A procurement process has approval delays. In this example, the proposed routes are: positive orders under 5,000 EUR require a manager; 5,000 to 50,000 EUR inclusive require a director; over 50,000 EUR require a VP. A verified emergency of at most 10,000 EUR can request expedited processing without waiving the required approval role. The current approval workflow supports only the manager and director routes; the VP route is handled separately. Before changing it, confirm the exact amounts, authority and procedure with the policy owner.</p>

    <h3>Delivery block logic</h3>
    <p>A warehouse reports unpredictable delivery blocks. For this example, candidate rules to validate are: incomplete address blocks delivery for all customers; credit hold blocks delivery for non-cash customers; specific material groups (hazardous, cold chain) require special handling and block standard delivery. The current system checks address and credit but not material group. The material group rule is enforced by a warehouse clerk manually checking a paper list. The rules must be documented so the system can be extended or the manual check can be governed.</p>
  </section>

  <section>
    <h2>Inputs required</h2>
    <ul>
      <li>Current system configuration showing where rules are enforced: workflows, validation routines, condition tables.</li>
      <li>User interviews with people who apply, override, or suffer from the rules.</li>
      <li>Regulatory documents or compliance frameworks that mandate specific rules.</li>
      <li>Incident tickets showing where rules were violated or produced unexpected results.</li>
      <li>Existing procedure manuals, policy documents, or training materials.</li>
      <li>Master data samples showing how rules affect different record types.</li>
      <li>Workflow logs or approval history showing override frequency and approvers.</li>
    </ul>
  </section>

  <section>
    <h2>Questions to ask</h2>
    <ul>
      <li>What conditions must be true for this action to happen, and what conditions prevent it?</li>
      <li>Who can override this rule, under what conditions, and what evidence is required?</li>
      <li>What happens when two rules conflict? Which one takes precedence?</li>
      <li>Where is this rule enforced today: system, manual check, spreadsheet, or unwritten habit?</li>
      <li>What is the business consequence if this rule is not followed?</li>
      <li>Which rules are written down and which exist only in people's heads?</li>
      <li>When did this rule last change, and who authorized the change?</li>
      <li>Which rules are enforced by the system but no longer match business policy?</li>
      <li>Which business process and exact process step does this rule control?</li>
      <li>Which business requirement, policy, risk, or outcome does this rule support?</li>
      <li>Is the statement we just heard a process step, a requirement, a business rule, or only the current system implementation?</li>
    </ul>
  </section>

  <section>
    <h2>Working method</h2>
    <ol>
      <li><strong>Anchor the rule in business context.</strong> Name the business process, the exact process step, and the requirement or policy the rule supports. Do this before discussing configuration.</li>
      <li><strong>Identify decisions in the process.</strong> Look for points where the path splits: approve/reject, block/release, calculate price, assign category.</li>
      <li><strong>For each decision, list conditions and outcomes.</strong> Format: "If [condition] and [condition], then [outcome]." Be specific about field values, thresholds, and dates.</li>
      <li><strong>Separate business rule from system implementation.</strong> The rule is the intent. The implementation is how a specific system enforces it. Document both, but separately.</li>
      <li><strong>Identify rule owner and override authority.</strong> Who can change the rule? Who can override it? What evidence is required for override?</li>
      <li><strong>Map where the rule is enforced and where it is missing.</strong> Use a matrix: rule vs system. Mark enforced, partially enforced, manual, or missing.</li>
      <li><strong>Document conflicts between rules.</strong> When two rules produce different outcomes for the same conditions, record both and flag for governance decision.</li>
      <li><strong>Validate with the rule owner.</strong> Walk through each rule, condition, and outcome with the person who has authority to change it.</li>
      <li><strong>Document in a Business Rules Catalog.</strong> One entry per rule. Include conditions, outcomes, owner, enforcement map, override conditions, and related rules.</li>
    </ol>
  </section>

  <section>
    <h2>Decision rules</h2>
    <ul>
      <li>If a rule is described only verbally, record it as a candidate with its source. It may be an actual business rule, but do not treat it as validated policy until the appropriate owner confirms it.</li>
      <li>If two rules conflict, document both and flag for governance decision — do not silently pick one.</li>
      <li>If a rule is enforced in code but not documented, the rule is at risk of being lost in the next upgrade.</li>
      <li>If a rule has no owner, it is a governance gap, not a technical gap.</li>
      <li>Investigate material apparent violations, even a single high-impact case. Compare the applicable rule version, scope, exception evidence and transaction facts before classifying a mismatch. Count violations with a defined denominator and period; there is no universal percentage that establishes a broken rule.</li>
      <li>If a rule can be overridden, the override conditions must be as explicit as the rule itself.</li>
      <li>If observed enforcement contradicts the applicable approved policy, identify the specific scope, version, facts and evidence. Classify the discrepancy with the owner before changing the system.</li>
    </ul>
  </section>

  <section>
    <h2>Deliverables</h2>
    <ul>
      <li><strong>Business Rules Catalog</strong> — One entry per rule. Contains conditions, outcomes, owner, enforcement location, override conditions, and related rules. See template below.</li>
      <li><strong>Rule Ownership Matrix</strong> — Table mapping each rule to its business owner, technical implementer, and override authority.</li>
      <li><strong>Conflict Register</strong> — List of rule conflicts with business impact and governance decision status.</li>
      <li><strong>Enforcement Gap List</strong> — Rules that are documented but not enforced in any system, with proposed enforcement mechanism.</li>
    </ul>
  </section>

  <section>
    <h2>Templates</h2>

    <h3>Business Rules Catalog entry (compact)</h3>
    <pre><code>---
artifact: Business Rules Catalog Entry
id: BR-001
status: draft | reviewed | approved
---

## Rule name
<!-- Short, descriptive name. Example: "Customer Credit Limit Assignment" -->

## Business requirement / policy
<!-- What business outcome, control, policy, or risk does this rule support? -->

## Process context
<!-- Business process, process step, trigger, and affected business roles -->

## Decision point
<!-- What decision is being made here? Example: release, block, approve, classify, calculate -->

## Conditions
<!-- List all conditions that must be true. Example: "Customer is new (no prior orders) AND account group is Z001 (Domestic)." -->

## Outcomes
<!-- What happens when conditions are met. Example: "Credit limit = 10,000 EUR. Valid for 12 months." -->

## Business owner
<!-- Who can change this rule -->

## Override authority
<!-- Who can override and under what conditions -->

## Enforcement location
<!-- Where this rule is enforced: system, module, transaction, manual process -->

## Enforcement status
<!-- enforced | partially enforced | manual | missing -->

## System implementation
<!-- How the current system enforces this rule. Separate from business intent. -->

## Violation handling
<!-- What happens when the rule is broken -->

## Related rules
<!-- Links to rules that interact with this one -->

## Last validated
<!-- Date and validator name; only after actual confirmation -->

## Effective scope and version
<!-- Legal entities, policy version, effective interval, decision event, transition and revision rules -->

## Input basis and evidence
<!-- Unit, currency and conversion/rounding policy, exact source and capture point; missing input behavior -->

## Expected boundary cases
<!-- Owner-confirmed outcomes below, at and above thresholds; conflicts, gaps and exception cases -->
</code></pre>
  </section>

  <section>
    <h2>Quality checklist</h2>
    <ul>
      <li>Every rule is linked to a business requirement, policy, risk, or intended outcome.</li>
      <li>Every rule is anchored to the process step or decision it controls.</li>
      <li>Every rule has explicit conditions and outcomes, scope, version, input basis and boundary examples.</li>
      <li>Every rule has a named business owner who can authorize changes.</li>
      <li>Rules are separated from current system implementation.</li>
      <li>Override conditions are documented, not assumed.</li>
      <li>Conflicts between rules are flagged with governance status.</li>
      <li>Enforcement locations are mapped for every rule.</li>
      <li>Rules are validated with owners, not just inferred from system behavior.</li>
    </ul>
  </section>

  <section>
    <h2>Common mistakes</h2>
    <ul>
      <li><strong>Documenting system behavior as business rules.</strong> Consequence: rules are tied to current system limitations. The new system inherits old constraints that were technical, not business.</li>
      <li><strong>Failing to identify override conditions.</strong> Consequence: exceptions break processes because no one knows who can approve them or what evidence is required.</li>
      <li><strong>Ignoring rule conflicts.</strong> Consequence: unpredictable outcomes when two rules apply to the same situation. Users develop private workarounds.</li>
      <li><strong>Not identifying rule owners.</strong> Consequence: rules change without authority, or stale rules persist because no one is responsible for updating them.</li>
      <li><strong>Missing tacit rules that exist only in people's heads.</strong> Consequence: new systems omit critical logic that was never written down. Business operations degrade after go-live.</li>
    </ul>
  </section>

  <section>
    <h2>Agent instructions</h2>
    <p>AI agents should use this skill to extract and document business rules before recommending system changes, integrations, or automation.</p>
    <ul>
      <li><strong>Classify the statement first.</strong> Decide whether it is a process step, business requirement, business rule, assumption, or current system implementation before using it as evidence.</li>
      <li><strong>Connect every rule to process and requirement.</strong> Record the process step it controls and the business outcome, policy, or risk it supports.</li>
      <li><strong>Start with decisions, not systems.</strong> For each decision point in a process, ask what conditions lead to what outcomes.</li>
      <li><strong>Separate the business intent from the current system implementation.</strong> Document both, but in separate fields.</li>
      <li><strong>Identify who can change the rule.</strong> If no one can, flag a governance gap.</li>
      <li><strong>Document override conditions explicitly.</strong> Who can override, what evidence is required, and how the override is logged.</li>
      <li><strong>Flag conflicts between rules instead of resolving them.</strong> Document both rules and ask who has governance authority.</li>
      <li><strong>Map where each rule is enforced.</strong> Use a matrix: rule vs system. Mark enforced, partial, manual, or missing.</li>
      <li><strong>Produce a Business Rules Catalog entry per rule.</strong> Validate every entry with the named owner.</li>
      <li><strong>Do not infer rules from system behavior alone.</strong> System behavior may be a bug, a workaround, or outdated configuration.</li>
      <li><strong>Link to Atlas diagnostics</strong> when rules relate to SAP validation. For example, delivery block rules should reference <a href="/atlas/diagnostics/sap-delivery-block-analysis/">SAP Delivery Block Analysis</a>.</li>
    </ul>
  </section>

  <section>
    <h2>Related skills</h2>
    <ul>
      <li><a href="/skill-hub/business-analysis/requirements-elicitation-working-skill/">Requirements Elicitation Working Skill</a></li>
      <li><a href="/skill-hub/business-analysis/process-analysis-working-skill/">Process Analysis Working Skill</a></li>
      <li><a href="/skill-hub/business-analysis/acceptance-criteria-working-skill/">Acceptance Criteria Working Skill</a></li>
      <li><a href="/skill-hub/dama-dmbok/data-governance-working-skill/">Data Governance Working Skill</a></li>
      <li><a href="/skill-hub/problem-solving-operations/business-rule-ownership-analysis-working-skill/">Business Rule Ownership Analysis</a> — identify who can change a rule and where it is enforced.</li>
    </ul>
  </section>

  <section>
    <h2>Related Atlas pages</h2>
    <ul>
      <li><a href="/atlas/diagnostics/sap-credit-management-diagnostics/">SAP Credit Management Diagnostics</a> — Rule context for credit limits.</li>
      <li><a href="/atlas/diagnostics/sap-release-strategy-diagnostics/">SAP Release Strategy Diagnostics</a> — Approval rule context.</li>
      <li><a href="/atlas/diagnostics/sap-delivery-block-analysis/">SAP Delivery Block Analysis</a> — Block rule context.</li>
      <li><a href="/scenarios/master-data-issues-blocking-sales-orders/">Master Data Issues Blocking Sales Orders</a> — Rule violation scenario.</li>
    </ul>
  </section>

  <section>
    <h2>Verification status and limitations</h2>
    <p>This skill is a public working interpretation of business rules discovery practices. It is not official BABOK, DMN, or SAP documentation. It focuses on operational decision logic in enterprise systems and may not cover complex decision models or predictive analytics rules.</p>
    <p>Known limitations: the skill assumes access to rule owners and system configuration. In environments with high turnover or poor documentation, rule discovery becomes archaeological work. The skill does not cover formal decision model notation (DMN) or business rules management systems (BRMS) implementation.</p>
  </section>
</article>
