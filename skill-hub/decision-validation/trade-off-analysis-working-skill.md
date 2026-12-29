---
topics: ["decision-validation", "trade-off-analysis"]
layout: default
title: "Trade-Off Analysis Working Skill"
description: "Compare competing objectives across multiple dimensions so that decisions are made on evidence rather than on the loudest voice in the room."
permalink: /skill-hub/decision-validation/trade-off-analysis-working-skill/
last_modified_at: 2026-12-25
status: reviewed
verified: true
---

<nav class="breadcrumbs" aria-label="Breadcrumb">
  <ol>
    <li><a href="/">Home</a></li>
    <li><a href="/skill-hub/">Skill Hub</a></li>
    <li><a href="/skill-hub/decision-validation/">Decision & Validation</a></li>
    <li aria-current="page">Trade-Off Analysis</li>
  </ol>
</nav>

<article class="section note-detail atlas-page">
  <p class="eyebrow">Skill Hub — Decision & Validation</p>
  <h1>Trade-Off Analysis Working Skill</h1>
  <p class="lead">Compare competing objectives across multiple dimensions so that decisions are made on evidence rather than on the loudest voice in the room.</p>

  <section>
    <h2 id="listen-gates-weights-switch-point">Listen: gates, weights and the point where a decision changes</h2>
    <p>The principle I use in a trade-off analysis is simple: decide what an option must prove before deciding how attractive it is. A good score cannot make an unacceptable design acceptable. Among the designs that could actually work, the next question is how much each improvement is worth and whether the recommendation would change if our assumptions changed.</p>
    <p>Consider an enterprise team that receives supplier registration forms. Today, a clerk reads each form and prepares a supplier record for review in an ERP system. The forms contain names, addresses, tax identifiers and sometimes bank details. The team would like to reduce the effort of entering this information, but supplier creation is a sensitive process. A wrong bank account is not just an inconvenient typo. It could direct a payment to the wrong recipient.</p>
    <p>The decision is not whether artificial intelligence is better than traditional automation. It is which approach to adopt for an initial group of supplier registrations, given the controls that must remain in place. We will take that decision through three stages: establish the conditions for admission, compare the improvements that matter and find the point at which the recommendation changes.</p>
    <h3>First, establish what cannot be traded</h3>
    <p>Imagine that the team has three proposals. The first is a simple form with required fields and explicit validation rules. A clerk enters the data, the application checks it, and a separate reviewer approves the request. The second uses document extraction and an LLM to prepare a suggested record. An LLM, or large language model, can help interpret different layouts and labels. The reviewer still checks the suggestion against the original document and approves it through a separate workflow.</p>
    <p>The third proposal goes further. An autonomous agent reads the attachment and creates the supplier directly. It promises much faster registration and very little manual effort. This is the proposal that might look strongest in a presentation.</p>
    <p>Before comparing speed, write down the controls. For this case, no option may create a supplier without an independent approval. A reviewer must be able to see the origin of each material field, and the application must reject a write that lacks the required approval. Sensitive information may only be processed within the approved environment. These are conditions of the decision, not preferences that can be offset by a lower price.</p>
    <p>Notice that the approval rule is different from a statement such as &quot;the user will normally review the result.&quot; It needs a technical boundary. The component that authorises the final write checks a valid approval for the specific version of the proposed record. If the agent can call the ERP write operation through another route, the review screen alone is not sufficient.</p>
    <p>Suppose the third proposal has no independent approval mechanism. It does not qualify, however quickly it processes forms. We can redesign it, but we should not simply add a few points for its speed and continue ranking it with the other candidates.</p>
    <p>There is another state worth recording. What if the second team says it can keep sensitive information within the approved environment but nobody has demonstrated that configuration? That criterion is unresolved, rather than passed or failed. The team may investigate it, but the option cannot be recommended for release on the strength of that claim. This is particularly important with a new AI service. A feature listed in a product brochure does not establish that it is available, configured and enforceable in your particular environment.</p>
    <p>A gate is a condition you must pass in order to compete. A score describes how preferable an eligible option is. Keep the two separate. In a spreadsheet, I would put them in different sections, with the evidence for each gate and the person responsible for verifying it.</p>
    <h3>Compare improvements rather than labels</h3>
    <p>Now assume, for the sake of the example, that the two supervised approaches have sufficient evidence for the mandatory controls. We can choose between them. Which one would you recommend?</p>
    <p>The answer depends on the work. If almost every supplier submits the same structured form, basic validation may solve most of the problem. If the incoming documents have many layouts, interpreting them may be the most expensive part of registration. In the second case, document extraction could provide substantially more value.</p>
    <p>There are three preferences in our worked decision: effort to introduce the solution, the reduction in manual preparation work and the effort needed to support the solution when it is running. These are not three descriptions of the same benefit. We want to understand which costs arrive before launch, which work disappears from the registration process and which new work appears in operations.</p>
    <p>A score of five should have a clear meaning. For the first criterion, agree on an effort range for introducing the system, including integration, security review, testing and training. Smaller effort earns a better score. For the second criterion, compare the average minutes of manual preparation saved per request, including corrections to any automatically extracted values. Larger verified savings earn a better score. Finally, compare the recurring work required for monitoring, incident response and maintenance. Less recurring support work earns a better score. Record the scale, the assumptions and the evidence before assigning the scores.</p>
    <p>Use real measurements where they are available. To compare document extraction with manual entry, take a sample that reflects the actual mix of forms. Include clean templates, unusual layouts and documents that are incomplete or difficult to read. The clerk may still need to find missing information, correct an address, check a tax identifier or ask a supplier for a replacement document. Measure the entire preparation step, not merely the time the model spends generating an answer.</p>
    <p>The same discipline applies to operating effort. With a rule-based form, new fields and rules will still need maintenance. With document extraction, the team may also need to manage model versions, extraction quality, service availability and changes in document layouts. A quiet week after launch does not show that the system will be cheap to maintain for three years. Record what we know, what is estimated and which estimates depend on a particular supplier mix.</p>
    <p>Let us give the options simple illustrative scores, from one to five, where higher means more desirable. The rule-based form receives four for introduction effort, two for preparation work saved and five for operational effort. The supervised extraction approach receives two, five and three for the same criteria. These numbers are inputs to an exercise, not results of a supplier project or a claim about either technology.</p>
    <p>Imagine that the business and operations owners agree on weights of forty percent for introduction effort, thirty-five percent for preparation savings and twenty-five percent for operational effort. Multiply each score by its weight and add the results. Under those assumptions, the form scores three point five five and the supervised extraction approach scores three point three. The form leads by a quarter of a point.</p>
    <p>Why did the form win? It was not because rules are generally better than models. In this example, the initial delivery effort and the support profile matter enough to compensate for the smaller preparation savings.</p>
    <p>Weights need more thought than assigning a high value to the word &quot;cost&quot; or &quot;efficiency.&quot; Ask how much an improvement from the worst relevant level to the best relevant level would matter for this particular decision. That question helps make the scales comparable. If both designs consume almost the same introduction effort, even an important delivery deadline might not differentiate them. If both designs exceed the deadline, it belongs in the admission conditions instead.</p>
    <p>Avoid counting the same advantage twice. If the support criterion already includes the time a clerk spends correcting suggestions, do not also count those corrections as additional savings in another criterion. Define these responsibilities so that preparation and technical support are distinct. A weighted sum is only useful when its inputs have a coherent meaning.</p>
    <h3>Find the point where the answer changes</h3>
    <p>Now introduce a change in the business. A new region is being onboarded and may send many more forms in several formats. The supplier registration team asks whether the time saved during preparation should have more influence on the decision.</p>
    <p>We can change the preference weights and keep the scores for the moment. Give introduction effort twenty-five percent, preparation savings fifty percent and operational effort twenty-five percent. The scores become three point two five for the form and three point seven five for supervised extraction. The preferred option has switched.</p>
    <p>This is sensitivity analysis. It is a way to test how strongly the conclusion depends on the conditions of the decision. We are not changing the arithmetic until it produces the answer that someone wants. We are asking which believable priorities and which uncertain observations could change the result.</p>
    <p>It is useful to go one step further. Keep the operations weight fixed at twenty-five percent, and move weight between the introduction and preparation criteria. The two designs tie when preparation has forty percent and introduction has thirty-five percent. Below that point, the form leads; above it, the supervised extraction approach leads. That is a much more useful finding than saying that one option won by a small margin.</p>
    <p>A new region might also change the scores, not merely the weights. Perhaps extraction is less effective on its forms because there are more tables and handwritten entries. Perhaps the cost of supporting it rises because another language requires review. The previous measurements may not apply. Under the second set of weights, reducing the extraction preparation score from five to four brings both options to the same score. A single uncertain benefit can remove the apparent advantage.</p>
    <p>At this point, a pilot can be designed around the actual uncertainty. Rather than spending two months integrating the entire supplier process, first compare the two preparation approaches on a representative set of documents. Agree on the expected effort-saving level that would distinguish them. Have a reviewer record corrections and refusal cases. Test the approval boundary separately, including an attempt to write a record without authorisation. If either design fails a mandatory control, do not treat faster preparation as a reason to accept the failure.</p>
    <p>The pilot needs a stop rule. If the preparation saving is too small, or the repeated support effort exceeds what the team can absorb, the extraction proposal may not justify the extra complexity. If the experiment shows a clear advantage and the mandatory controls are demonstrated, we can plan an implementation with a much safer basis for the decision.</p>
    <p>Do not confuse the pilot with proof of production readiness. A pilot can tell us whether the proposal deserves investment. Full integration, security, reliability and operational checks still belong to the release process.</p>
    <h3>Turn the comparison into a decision people can use</h3>
    <p>In practice, a trade-off analysis is a small engineering project. My starting point would be a spreadsheet with a row for each criterion and a separate evidence register. Capture the measured values and their units, then turn them into preference scores using the agreed scales. Keep unknown or disputed values visible. Do not use a middle score just to fill a cell.</p>
    <p>For a larger set of alternatives, a short Python script can calculate weighted scores and run combinations of plausible assumptions. The exact same input can then be used in a later review. It is much easier to check a calculation when the weights and scores are explicit than when a model produces a recommendation in prose.</p>
    <p>An AI assistant can help prepare the comparison. Give it the decision statement, approved criteria and source material. Ask it to extract possible evidence for each option, identify contradictions and suggest questions for the relevant specialists. For example, it could notice that a supplier proposes support for several document formats but has only provided results for one. Its useful output would be the gap and the next verification step, not an invented score. Arithmetic can be performed by a deterministic function and the decision remains with the accountable people.</p>
    <p>Finally, write down the selected option, the alternatives, the conditions that must hold and the evidence that would cause you to reconsider. If we select the form for the initial region, we might leave document extraction as a later improvement rather than dismiss it entirely. The switch point gives us a clear reason to revisit the decision when the document mix or the savings change.</p>
    <p>When someone asks why we did not choose the most sophisticated solution, we can explain exactly what would make that solution worthwhile. That is a valuable skill for an architect. A decision is not more mature because it contains more decimal places. It is more mature when another person can see how the evidence, constraints and priorities lead to the result, and can tell what would have to change to reach a different one.</p>
  </section>

  <section>
    <h2 id="after-listening-tradeoff-sensitivity">After listening: test the recommendation</h2>
    <p>Build a small preference model for the supplier registration case. Treat all values as illustrative inputs, not measurements. Record mandatory controls separately from preferences. Once an option passes every gate, score introduction effort, preparation savings and operational effort on defined comparable preference scales. Keep scores and weights distinct. Save the following standalone fixture as <code>tradeoff.py</code> and run <code>python3 tradeoff.py</code>.</p>
    <pre><code class="language-python">from fractions import Fraction as F

CRITERIA = (&quot;introduction&quot;, &quot;preparation&quot;, &quot;operations&quot;)
GATES = (&quot;independent_approval&quot;, &quot;field_evidence&quot;, &quot;approved_environment&quot;)


def evaluate(option, weights):
    if set(weights) != set(CRITERIA) or any(w &lt; 0 for w in weights.values()) or sum(weights.values()) != 1:
        raise ValueError(&quot;Use non-negative weights summing to one&quot;)
    gates = option[&quot;gates&quot;]
    if set(gates) != set(GATES) or any(x not in (&quot;pass&quot;, &quot;fail&quot;, &quot;unknown&quot;) for x in gates.values()):
        raise ValueError(&quot;Record each mandatory condition&quot;)
    if &quot;fail&quot; in gates.values():
        return &quot;excluded&quot;, None
    if &quot;unknown&quot; in gates.values():
        return &quot;pending&quot;, None
    scores = option[&quot;scores&quot;]
    if set(scores) != set(CRITERIA):
        raise ValueError(&quot;Record each preference&quot;)
    if any(s is not None and (type(s) != int or not 1 &lt;= s &lt;= 5) for s in scores.values()):
        raise ValueError(&quot;Use the agreed 1–5 scale or None&quot;)
    if None in scores.values():
        return &quot;incomplete&quot;, None
    return &quot;eligible&quot;, sum(weights[k] * scores[k] for k in CRITERIA)


def weights(a, b, c):
    return dict(zip(CRITERIA, (F(a, 100), F(b, 100), F(c, 100))))


def option(a, b, c, approval=&quot;pass&quot;, evidence=&quot;pass&quot;, environment=&quot;pass&quot;):
    return {
        &quot;gates&quot;: dict(zip(GATES, (approval, evidence, environment))),
        &quot;scores&quot;: dict(zip(CRITERIA, (a, b, c))),
    }


form = option(4, 2, 5)
extraction = option(2, 5, 3)
agent = option(5, 5, 5, approval=&quot;fail&quot;)
initial = weights(40, 35, 25)
expanded = weights(25, 50, 25)
tie = weights(35, 40, 25)
checks = [
    evaluate(form, initial) == (&quot;eligible&quot;, F(355, 100)),
    evaluate(extraction, initial) == (&quot;eligible&quot;, F(330, 100)),
    evaluate(agent, initial) == (&quot;excluded&quot;, None),
    evaluate(agent, expanded) == (&quot;excluded&quot;, None),
    evaluate(option(2, 5, 3, environment=&quot;unknown&quot;), initial) == (&quot;pending&quot;, None),
    evaluate(option(2, 5, 3, evidence=&quot;unknown&quot;), initial) == (&quot;pending&quot;, None),
    evaluate(option(5, 5, 5, approval=&quot;fail&quot;, environment=&quot;unknown&quot;), initial) == (&quot;excluded&quot;, None),
    evaluate(option(2, None, 3), initial) == (&quot;incomplete&quot;, None),
    evaluate(form, expanded) == (&quot;eligible&quot;, F(325, 100)),
    evaluate(extraction, expanded) == (&quot;eligible&quot;, F(375, 100)),
    evaluate(form, tie) == evaluate(extraction, tie),
    evaluate(form, weights(36, 39, 25))[1] &gt; evaluate(extraction, weights(36, 39, 25))[1],
    evaluate(form, weights(34, 41, 25))[1] &lt; evaluate(extraction, weights(34, 41, 25))[1],
    evaluate(option(2, 4, 3), expanded) == evaluate(form, expanded),
    evaluate(option(2, 3, 3), expanded)[1] &lt; evaluate(form, expanded)[1],
    evaluate(form, weights(100, 0, 0))[1] == 4,
    evaluate(extraction, weights(0, 100, 0))[1] == 5,
]


def rejected(candidate, priorities):
    try:
        evaluate(candidate, priorities)
    except ValueError:
        return True
    return False


checks.extend([
    rejected(form, weights(40, 40, 25)),
    rejected(form, weights(-5, 80, 25)),
    rejected(form, {&quot;introduction&quot;: F(1)}),
    rejected(option(6, 5, 5), initial),
    rejected(option(True, 5, 5), initial),
    rejected(option(2, 5, 3, approval=&quot;approved&quot;), initial),
    rejected({&quot;gates&quot;: {}, &quot;scores&quot;: form[&quot;scores&quot;]}, initial),
])
assert all(checks), [i + 1 for i, passed in enumerate(checks) if not passed]
print(f&quot;{len(checks)} illustrative trade-off checks passed&quot;)
</code></pre>
    <p>Expected: 24 illustrative trade-off checks passed. With the initial priorities the form leads 3.55 to 3.30; with increased preparation weight the supervised extraction option leads 3.75 to 3.25. At a preparation weight of 40%, operations fixed at 25%, the options tie. An unverified gate or unknown preference does not produce a total, and a failed approval gate excludes the autonomous option regardless of its scores. Try changing the preparation benefit and the weights. The script checks arithmetic and decision states, not the accuracy of the inputs; it has not run an ERP, a document extractor or an LLM.</p>
    <p>For a real decision, bring the underlying measures, scoring scales, evidence dates and accountable authorities into a validated comparison. A simple weighted sum is an educational approximation, not a full formal multi-criteria analysis or a substitute for security, compliance or economic appraisal.</p>
    <h3>Further reading</h3>
    <ul>
      <li><a href="https://www.nasa.gov/reference/6-8-decision-analysis/">NASA Systems Engineering Handbook: Decision Analysis</a></li>
      <li><a href="https://analysisfunction.civilservice.gov.uk/policy-store/an-introductory-guide-to-mcda/">UK Government Analysis Function: introductory guide to Multi-Criteria Decision Analysis</a></li>
    </ul>
  </section>

  <section>
    <h2>What this skill is for</h2>
    <p>This skill helps you make structured decisions when no option is perfect. It forces you to separate what is mandatory from what is preferred, to score options against evidence rather than opinion, and to test whether your decision is robust if priorities shift. The output is a Trade-Off Analysis Note that shows stakeholders exactly why one option was chosen and why the others were rejected — with transparent evidence, calculations, assumptions and rationale.</p>
  </section>

  <section>
    <h2>When to use this skill</h2>
    <ul>
      <li>A technology choice requires comparing build, buy, and configure options with different cost and risk profiles.</li>
      <li>A scope decision must separate must-have capabilities from nice-to-have features under budget pressure.</li>
      <li>An architecture decision needs to balance implementation speed, operational complexity, and future scalability.</li>
      <li>Resource allocation requires choosing between projects when not all can be funded.</li>
      <li>A vendor selection must compare functionality, cost, support quality, and integration effort.</li>
      <li>A steering committee needs evidence for a go/no-go decision on a major change.</li>
    </ul>
  </section>

  <section>
    <h2>Real work situations</h2>

    <h3>SAP S/4HANA migration: custom code vs standard vs extension</h3>
    <p>An organization migrating from SAP ECC to S/4HANA must decide whether to keep a custom Z-program for credit checking, adopt the standard S/4 credit management function, or build a side-by-side extension. The trade-off spans the organisation’s clean-core and maintenance requirements, user experience (the custom screen is familiar), migration effort (the Z-program needs refactoring), and ongoing support cost. Without structured trade-off analysis, the project either carries dead code into the new system or breaks a critical business process by forcing standard functionality before it is ready.</p>

    <h3>Integration architecture: API vs event-driven vs batch</h3>
    <p>A team must choose how to connect a new e-commerce platform to SAP for order-to-cash processing. Synchronous APIs can provide an immediate response, durable messaging can decouple processing, and batch may be suitable when delay is acceptable. Each still needs evidence for delivery effort, recovery, throughput and cost. The trade-off requires scoring each option against criteria like real-time requirement, peak volume handling, operational monitoring complexity, and team skill availability. Without this analysis, the team defaults to what they know best, which may fail during Black Friday traffic.</p>

    <h3>Master data governance: central MDG vs decentralized ownership</h3>
    <p>A global company must decide whether to centralize master data governance in SAP MDG or allow regional business units to maintain their own data with periodic synchronization. Centralization can simplify consistent controls but may increase approval delays. Regional ownership can respond to local needs but requires shared identity, validation and conflict-resolution rules. The trade-off analysis must score each model against data quality targets, regulatory requirements, regional autonomy needs, and operational cost.</p>
  </section>

  <section>
    <h2>Inputs required</h2>
    <ul>
      <li>A precise decision statement: what exactly is being chosen, and by whom.</li>
      <li>A list of viable options (minimum 2, ideally 3–5). Include the "do nothing" option where relevant.</li>
      <li>Decision criteria from stakeholders, separated into must-haves (pass/fail/unknown) and weighted preferences on defined scales.</li>
      <li>Evidence for each option against each criterion: costs, capability references, benchmarks, system test results, or vendor documentation.</li>
      <li>Constraints: budget ceiling, compliance mandates, timeline deadlines, skill availability.</li>
      <li>Stakeholder weighting priorities for the scored criteria.</li>
      <li>Historical data or precedent from similar decisions (optional but valuable).</li>
    </ul>
  </section>

  <section>
    <h2>Questions to ask</h2>
    <ul>
      <li>What is the exact decision we are making, and who has the authority to decide?</li>
      <li>What happens to the business if we make the wrong choice — and how will we know?</li>
      <li>Which criteria are non-negotiable (must-haves), and which are preferred (weighted)?</li>
      <li>Who will live with the consequences of this decision for the next three years?</li>
      <li>What evidence do we have for each option, and what is still unknown?</li>
      <li>If we eliminate the worst option, does the ranking of the remaining options change?</li>
      <li>What would make us change our mind after the decision is made?</li>
    </ul>
  </section>

  <section>
    <h2>Working method</h2>
    <ol>
      <li><strong>Write the decision statement.</strong> One sentence: "We are deciding between X and Y for Z purpose, to be decided by [owner] by [date]."</li>
      <li><strong>List all viable options.</strong> Include the "do nothing" or "delay" option if it is realistic. Describe each option in enough detail that a non-technical reader understands it.</li>
      <li><strong>Define criteria.</strong> Separate must-haves (pass, fail or unknown) from weighted criteria on explicitly defined preference scales. Limit weighted criteria to 5–7 to avoid dilution.</li>
      <li><strong>Gather evidence.</strong> For each option and each criterion, find facts: vendor quotes, system test results, reference calls, benchmark data, or documented precedent. Do not rely on team opinion.</li>
      <li><strong>Check must-haves.</strong> Exclude failed conditions and hold unresolved gates before scoring eligible options.</li>
      <li><strong>Score options against weighted criteria.</strong> Use the same scale for every option. Document the evidence behind each score.</li>
      <li><strong>Apply weights.</strong> Weighted score = raw score × criterion weight. Sum for each option. Ensure weights sum to 1.0.</li>
      <li><strong>Analyze sensitivity.</strong> Test plausible alternative weights (renormalize to a sum of one) and score ranges. Identify switch points and evidence that could change the recommendation.</li>
      <li><strong>Document the rationale.</strong> State the winning option, the margin of victory, the reason the runner-up was rejected, and any key assumptions.</li>
      <li><strong>Present with uncertainty.</strong> State what evidence is weak, what is unknown, and what event would trigger a reconsideration.</li>
    </ol>
  </section>

  <section>
    <h2>Decision rules</h2>
    <ul>
      <li>Exclude options that fail a must-have condition; hold unresolved mandatory evidence pending verification.</li>
      <li>A small score margin warrants investigation if plausible changes in inputs can alter the preference. A universal percentage margin does not establish robustness.</li>
      <li>If evidence for a criterion is missing, mark it unknown rather than assuming a neutral score. A missing mandatory decision prevents admission; do not rank incomplete totals as if they were comparable.</li>
      <li>If stakeholders disagree on weights, run sensitivity analysis with both sets before forcing consensus.</li>
      <li>If the cheapest option wins but carries a high risk, flag the risk and the cost of mitigation separately.</li>
      <li>If "do nothing" is not a realistic option, still include it to show the cost of inaction.</li>
      <li>If the same person scores and weights all criteria, have a second reviewer challenge the scores.</li>
    </ul>
  </section>

  <section>
    <h2>Deliverables</h2>
    <ul>
      <li><strong>Trade-Off Analysis Note</strong> — decision statement, options, criteria, weights, scores, sensitivity analysis, must-have elimination, recommendation with rationale. See template below.</li>
      <li><strong>Criteria and Weights Register</strong> — table of criteria, type (must-have/weighted), weight, source of weight, and stakeholder who proposed it.</li>
      <li><strong>Evidence Log</strong> — supporting facts, references, and data for each score, with source and date.</li>
      <li><strong>Sensitivity Analysis Summary</strong> — table showing winner under different weight scenarios.</li>
    </ul>
  </section>

  <section>
    <h2>Templates</h2>

    <h3>Trade-Off Analysis Note</h3>
    <pre><code>---
artifact: Trade-Off Analysis Note
id: TOA-001
date: YYYY-MM-DD
decision: "What is being decided"
authority: "Who decides"
---

## Decision Statement
<!-- One sentence. Example: "We are deciding between API-first, event-driven, and batch integration for e-commerce order-to-cash, to be decided by the Enterprise Architecture Board by 2026-07-15." -->

## Options
<!-- 2–5 options. Include 'do nothing' if relevant. Describe each in 1–2 sentences. -->

### Option 1: [Name]
<!-- Description and key characteristics -->

### Option 2: [Name]
<!-- Description and key characteristics -->

### Option 3: [Name]
<!-- Optional -->

## Must-Have Criteria
<!-- Pass/fail/unknown. Exclude failures; hold unresolved gates. -->
- [ ] Criterion 1: [Description] — Source: [Who required it]
- [ ] Criterion 2: [Description] — Source: [Who required it]

## Weighted Criteria and Weights
<!-- Weights sum to 1.0 -->
| Criterion | Weight | Source |
|-----------|--------|--------|
| Criterion 1 | 0.30 | Business sponsor |
| Criterion 2 | 0.25 | Operations lead |
| Criterion 3 | 0.20 | Architecture board |
| Criterion 4 | 0.15 | Compliance officer |
| Criterion 5 | 0.10 | Project manager |

## Scoring Matrix
<!-- Scale: 1 = Poor, 3 = Adequate, 5 = Excellent -->
| Criterion | Weight | Option 1 | Option 2 | Option 3 |
|-----------|--------|----------|----------|----------|
| Criterion 1 | 0.30 | score + evidence | score + evidence | score + evidence |
| Criterion 2 | 0.25 | score + evidence | score + evidence | score + evidence |

## Weighted Scores
| Option | Total Score | Margin |
|--------|-------------|--------|
| Option 1 | Calculate | Compare |
| Option 2 | Calculate | Compare |
| Option 3 | Calculate | Compare |

## Must-Have Elimination
<!-- List any options eliminated and why -->

## Sensitivity Analysis
<!-- Test plausible weights, renormalized, and uncertain scores. Does the preference change? -->
- Document whether the winner holds when weights and evidence change.
- Record a switch point if found.

## Recommendation
<!-- Winning option, margin, and why the runner-up was rejected -->

## Key Assumptions and Unknowns
<!-- What could change this decision? -->

## Evidence Sources
<!-- Links or references to supporting data -->
</code></pre>
  </section>

  <section>
    <h2>Quality checklist</h2>
    <ul>
      <li>The decision statement is explicit, narrow, and names the decision authority.</li>
      <li>At least two viable options are compared, including "do nothing" where relevant.</li>
      <li>Criteria distinguish mandatory pass/fail/unknown decisions from weighted preferences on defined scales.</li>
      <li>Weights are documented, sum to 1.0, and traceable to stakeholder input.</li>
      <li>Every score is backed by evidence with a source, not by team opinion.</li>
      <li>Sensitivity analysis is performed and the decision's robustness is stated.</li>
      <li>Must-have elimination is documented with clear reasons.</li>
      <li>The rationale explains why the winner won and why the runner-up lost.</li>
      <li>Key assumptions and unknowns are stated explicitly.</li>
    </ul>
  </section>

  <section>
    <h2>Common mistakes</h2>
    <ul>
      <li><strong>Treating stakeholder preference as evidence.</strong> Consequence: the analysis confirms existing bias instead of testing it. The comparison may conceal important implementation risks.</li>
      <li><strong>Using equal weights for all criteria to avoid conflict.</strong> Consequence: trivial criteria drown out critical ones. A decision that looks balanced is actually arbitrary.</li>
      <li><strong>Scoring an option as "average" when evidence is missing.</strong> Consequence: unknown risks are treated as safe. The project discovers the gap only after commitment.</li>
      <li><strong>Skipping sensitivity analysis.</strong> Consequence: the team cannot tell whether plausible alternative priorities would change the decision.</li>
      <li><strong>Forgetting to include the "do nothing" option.</strong> Consequence: the cost of inaction is invisible. The project may be solving the wrong problem or missing a simpler alternative.</li>
      <li><strong>Conflating must-haves and weighted criteria.</strong> Consequence: an option that fails a critical requirement wins because it scores high on preferences, creating a compliance or operational failure.</li>
    </ul>
  </section>

  <section>
    <h2>Weak output vs Strong output</h2>

    <h3>Weak output</h3>
    <p>A single paragraph stating: "Option A is recommended because it scores highest in the weighted matrix. The team feels it is the best fit for our needs. Option B was also good but more expensive. We should proceed with Option A."</p>
    <p><strong>Why it is weak:</strong> No evidence is cited. No criteria are listed. No sensitivity analysis is shown. The phrase "team feels" reveals opinion masquerading as analysis. A stakeholder cannot verify or challenge the conclusion.</p>

    <h3>Strong output</h3>
    <p>A supplier registration comparison that holds an unresolved environment gate pending evidence and excludes an unapproved automatic write. For otherwise eligible options it shows the agreed scales, measured or estimated values, priorities and scores. In the illustrative worked example above, the rule-based form leads at the initial weights, ties supervised extraction at a preparation weight of 40% with operations fixed at 25%, and loses at the expanded-region preference weights. The decision note identifies which measurements and controls must be validated in practice.</p>
    <p><strong>Why it is strong:</strong> The decision separates eligibility from preference, gives reasons and states what would change the outcome. The worked values above are illustrative.</p>
  </section>

  <section>
    <h2>Agent instructions</h2>

    <h3>AI Prompt Pattern</h3>
    <p><code>You are a trade-off analyst. I will give you a decision statement, a list of options, decision criteria, and evidence. Produce a Trade-Off Analysis Note with: (1) decision statement, (2) options described with evidence, (3) criteria classified as must-have or weighted with weights summing to 1.0, (4) scoring matrix with evidence cited for each score, (5) weighted scores, (6) sensitivity analysis (plausible weight and score changes, weights normalized to one), (7) must-have elimination, (8) recommendation with rationale. Do not use generic language like "best fit" or "optimal solution." Cite evidence for every score. Flag unknowns explicitly as "unknown — evidence missing."</code></p>

    <ul>
      <li><strong>Verify the decision statement is narrow.</strong> "Choose an integration approach" is too broad. "Choose between API-first and event-driven for order-to-cash" is usable.</li>
      <li><strong>Separate must-haves from weighted criteria before scoring.</strong> An option that fails a must-have is excluded; hold an unresolved condition pending evidence. Do not rank incomplete totals.</li>
      <li><strong>Never invent evidence.</strong> If data is missing, score the criterion as "unknown" and flag it.</li>
      <li><strong>Run relevant sensitivity analysis.</strong> Show which plausible weights or uncertain scores change the decision. Normalize changed weights and document the limits.</li>
      <li><strong>Document the rationale for rejecting the runner-up.</strong> A good trade-off note explains why the second-best option lost.</li>
      <li><strong>Do not use generic conclusions.</strong> Instead of "Option A is best," write "Option A is preferred under the agreed weights and evidence among options that pass all mandatory conditions. State the switch point or unresolved evidence that could alter this preference."</li>
      <li><strong>Link to Atlas diagnostics</strong> when the trade-off involves SAP architecture or integration. For example, reference <a href="/atlas/concepts/sap-integration-architecture/">SAP Integration Architecture</a> or <a href="/atlas/concepts/event-driven-architecture/">Event-Driven Architecture</a> for criteria definitions.</li>
    </ul>
  </section>

  <section>
    <h2>Related skills</h2>
    <ul>
      <li><a href="/skill-hub/architecture/architecture-decision-record-working-skill/">Architecture Decision Record Working Skill</a></li>
      <li><a href="/skill-hub/decision-validation/option-comparison-matrix-working-skill/">Option Comparison Matrix Working Skill</a></li>
      <li><a href="/skill-hub/decision-validation/evidence-based-recommendation-working-skill/">Evidence-Based Recommendation Writing Working Skill</a></li>
    </ul>
  </section>

  <section>
    <h2>Related Atlas pages</h2>
    <ul>
      <li><a href="/atlas/concepts/sap-integration-architecture/">SAP Integration Architecture</a> — Criteria and patterns for integration trade-offs.</li>
      <li><a href="/atlas/concepts/event-driven-architecture/">Event-Driven Architecture</a> — One of the common options in integration trade-offs.</li>
    </ul>
  </section>

  <section>
    <h2>Verification status and limitations</h2>
    <p>This skill is a public working interpretation of trade-off analysis practices. It is not official BABOK, TOGAF, or SAP documentation. It focuses on practical technology and architecture decisions in enterprise and SAP contexts.</p>
    <p>Known limitations: the skill requires access to evidence and stakeholder input. In environments with poor documentation or shifting requirements, trade-off analysis becomes iterative. The skill does not cover formal multi-criteria decision analysis (MCDA) mathematics or optimization algorithms. It assumes a small number of options and criteria; for large-scale procurement with dozens of vendors, specialized procurement tools are more appropriate.</p>
  </section>
  <section>
    <h2>Update log</h2>
    <ul><li><time datetime="2026-12-25">25 December 2026</time>: added a spoken trade-off walkthrough, explained eligibility, preference scales, uncertain evidence and sensitivity switch points, corrected unconditional ranking advice, and verified 24 illustrative local checks.</li></ul>
  </section>
</article>
