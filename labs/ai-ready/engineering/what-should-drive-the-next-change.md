---
layout: default
title: "What Should Drive the Next Change?"
description: "Choose between test-driven, behaviour-driven, domain-driven, spec-driven and eval-driven development by asking what you still need to find out."
permalink: /labs/ai-ready/engineering/what-should-drive-the-next-change/
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_reviewed: 2026-12-17
review_method: "Editorial and linked source review; local prepared examples check duplicate scans, receipt states and answer acceptance. No measured delivery or live AI outcomes are claimed."
evidence_review_mode: selective_or_heuristic
primary_topic: ai-architecture
search_intent: "choose between test-driven behavior-driven domain-driven spec-driven and evaluation-driven development"
source_links:
  - https://www.domainlanguage.com/ddd/reference/
  - https://dannorth.net/blog/introducing-bdd/
  - https://www.informit.com/store/test-driven-development-by-example-9780321146533
  - https://github.github.com/spec-kit/quickstart.html
  - https://developers.openai.com/api/docs/guides/evaluation-best-practices
last_modified_at: 2026-12-24
hide_global_cta: true
career_impact: mapped
career_skills: [delivery-lifecycle, delivery-testing, ai-evaluation]
tags: [engineering, architecture, testing, requirements, ai-evaluation]
# ai-discovery-managed:start
structured_data:
  type: TechArticle
primary_topic: "ai-architecture"
ai_sidecar: "/ai/pages/labs--ai-ready--engineering--what-should-drive-the-next-change.json"
semantic_links:
  - type: "same_domain"
    title: "Give the Pilot a Stop Rule"
    url: "/labs/ai-ready/engineering/give-the-pilot-a-stop-rule/"
  - type: "same_domain"
    title: "What Does the System Mean by Ready?"
    url: "/labs/ai-ready/engineering/what-does-the-system-mean-by-ready/"
  - type: "same_domain"
    title: "When the Record Is Not Enough"
    url: "/labs/ai-ready/engineering/when-the-record-is-not-enough/"
  - type: "parent_context"
    title: "AI engineering and architecture"
    url: "/labs/ai-ready/"
  - type: "same_domain"
    title: "When a Better Score Hides a Worse Decision"
    url: "/labs/ai-ready/engineering/when-a-better-score-hides-a-worse-decision/"
  - type: "same_domain"
    title: "AI Engineering for Consultants and Systems Analysts"
    url: "/labs/ai-ready/engineering-course/"
# ai-discovery-managed:end
---
# What Should Drive the Next Change?

Choose a development method by identifying the uncertainty you need to resolve. If the team is arguing about the meaning of a business term, writing more automated tests is unlikely to settle it. If everyone already agrees on the rule and the code behaves incorrectly, a good test may be the fastest way forward.

I use three words to keep that straight: **Decide. Check. Change.** Name the decision that matters, identify the evidence that would settle it, and then make the smallest change that will help. These words are a practical working habit, not a new software methodology.

## One delivery, three different answers

Ten boxes of spare parts arrive at a warehouse. Nine pass inspection. One is damaged. The warehouse says the delivery has arrived, but the sales planner sees no new stock in the business system. A manager asks the development team to fix the stock availability screen. They also want to use an AI assistant, because colleagues often ask about late receipts in natural language.

We could ask an AI coding tool to implement this ticket and receive a convincing set of changes within minutes. But what requirement would the tool implement? One person says there are ten boxes. Another says nine. The business system still says zero posted. All three observations might be correct. The problem is that they describe different stages of the same delivery.

For this example, we agree to show three quantities: physically arrived, accepted after inspection, and posted from the accepted quantity in the inventory system. The planner may consider only the confirmed posted quantity for this narrow demonstration. A real available-to-promise calculation may also depend on other reservations, stock categories, plant rules, and delivery conditions. We are not replacing those rules here.

Now we have a case on which we can compare several development approaches. I would not ask the team to select one label for the whole project. Each approach helps at a different moment.

## What would you do first?

### Domain-driven design: agree what a word means

The warehouse worker uses the word received when the boxes come through the door. The inventory clerk uses received when a goods receipt has been posted. If both teams pass a field called received to a third application, we should not be surprised when it gets the wrong meaning.

Domain-driven design, often shortened to DDD, starts with understanding the area of work and representing that knowledge in software. An important part of the approach is a shared language within a defined context. In receiving, a physical scan is a fact about something arriving. In inventory, a posting is an accounting or stock event governed by business rules. One term does not have to carry the same meaning across both contexts.

I would sit with the warehouse and inventory owners, draw the stages on paper and give each fact a separate name. We might use an arrival event, an accepted inspection quantity and a posted receipt. Then we would decide who owns each fact and which application publishes it. The model we agree should appear in the requirements, the API fields and the implementation rather than live only on a diagram.

That doesn't mean we need one microservice for every noun. The first version could be part of one application. The key is to avoid mixing responsibilities and meanings. DDD is not a synonym for a particular architecture or a naming convention. If all the business terms and ownership boundaries are already clear, it may be enough to document one new field rather than organise a full modelling workshop.

### Behaviour-driven development: agree on the result of a case

Once the team understands the terms, it may still disagree about behaviour. Nine boxes have passed inspection but none have been posted. Should the screen report nine available? Or should it show that the posting is still outstanding?

Behaviour-driven development, or BDD, encourages us to use concrete examples to discuss the behaviour we expect and to express that behaviour in terms the whole team can understand. The analyst, developer and tester can sit with the process owner and agree on a specific result.

Take the same delivery. Given ten boxes have arrived and nine have passed inspection, when the inventory record confirms zero posted, the availability view should show zero posted from this delivery. It should also show nine accepted and one damaged. Change one fact: the system confirms nine posted. The view should now show nine posted without counting the damaged box.

We can record those scenarios in plain English. A team might use Gherkin and Cucumber to make agreed examples executable, but matching the format does not make a requirement correct. What matters is the shared business understanding. A green test using an expectation that nobody agreed on is not good evidence of the required behaviour.

### Test-driven development: prove the implementation follows the rule

Now we have a particular fault. The worker scans one label twice, perhaps because the first scan looked slow. Our view counts two arrived boxes even though only one physical box arrived. We know the rule: a repeat of the same delivery and box identifier must not increase the count. This is a good opportunity for test-driven development, or TDD.

I would start with one test that sends that same scan twice and expects a count of one. Run it against the current implementation and confirm it fails for the reason we expected. Then change the logic to count unique box identifiers within the delivery. Run the test again. If it passes, improve the structure of the code if necessary, keeping the same behaviour. This is the familiar red, green and refactor cycle.

It is easy to make the new test pass by applying a rule that is too broad. What if a different delivery uses the same box label? The identifiers must be considered in their proper business scope. Add a test covering a second delivery. We want to eliminate duplicate observations, not lose legitimate boxes.

Use something simple such as Python's unittest or pytest for this logic. If the actual application uses SAP, Java or TypeScript, the same ideas transfer to its normal test framework. The important part is knowing what the test checks. A function that counts unique identifiers in memory does not prove that a production scanner, queue and database will avoid duplicates during simultaneous writes. Test the persistence boundary separately.

### Spec-driven development: keep teams and agents aligned before they build

Now consider a larger change. The warehouse application will send an inspection status to an inventory view. A different development team will consume that information. We need to agree on more than one test inside a function.

I would write a short specification that states the problem, the user and the required business outcome. Then describe the delivery identity, units, owner of each quantity, event sequence or version, and how the receiver handles something it cannot verify. Include the acceptance cases and the limits of the change. In this example the view is read-only; it must not post receipts. The specification also says what remains outside scope, such as changing the enterprise's ATP rules.

This is the value of spec-driven development: an agreed description guides the design, implementation and verification. An API schema or an event contract is one useful part of it. It can tell teams how a message is structured. It still needs an explanation of what its fields mean and which events the business trusts.

We can keep the specification in Markdown beside the code. If the work becomes larger, tools such as GitHub Spec Kit offer a structured sequence from requirements to planning and implementation tasks. That is one possible way to organise the work, not a mandatory tool. For a small, clearly understood bug, a short test and an acceptance note may be sufficient.

When using an AI coding agent, I would give it the specification, the relevant files and explicit limits. Ask it to identify unresolved questions before editing. Let it propose one small change and the checks that support it. A long prompt cannot replace agreement on the correct business result. The specification must remain a record that the team can examine independently of the agent's explanation.

### Evaluation-driven development: measure the AI part on meaningful cases

The assistant is different. It may receive informal notes saying that deliveries have arrived, inspections finished or postings failed. A language model can help interpret those messages, especially when people use several ways of describing the same event. But the assistant may sometimes generate different wording or even different conclusions for the same kind of evidence.

Before choosing a better prompt or model, build a small evaluation set. One note says that all ten boxes arrived. A second confirms nine accepted. A third includes a trusted posting observation for nine. A fourth says posting is finished, but the corresponding record is unavailable. Which claims should the assistant be allowed to make?

In this design a deterministic service reads the inventory record and calculates the known posted quantity. The model helps with phrasing and finding the relevant business object. A prepared evaluation answer that says nine are posted when the posting record is unavailable should fail, even if it sounds professional and cites an inspection note.

Compare the baseline and candidate on the same cases, keep the expected decisions independent of the model, and look at individual high-risk failures as well as overall scores. For a genuine model comparison, run representative cases against the recorded model and prompt versions, repeat where variability matters, and calibrate judgments with a human reviewer. A model benchmark is not an acceptance test for our warehouse. No model's evaluation score should grant authority to post a receipt.

Use a small local evaluator to learn the method before paying for model tests. It can check prepared answers and demonstrate how a misleading change is caught. When the organisation approves real inference, reuse the same acceptance criteria in its evaluation pipeline. That is evaluation-driven development: use observed evidence to improve the behaviour of the AI application, not a competition to maximize an isolated number.

## Take it to your next ticket

Consider how these approaches work together. We needed domain design to agree what received meant, examples to agree how nine inspected boxes should appear, a failing test for the duplicate scan, a specification for the interface, and evaluations for the model's reading and explanation. None was a replacement for the others.

If I only have an afternoon to fix the duplicate scan, I would not introduce a new requirements framework. If three teams are about to build an interface and they disagree on the meaning of a quantity, I would not ask an AI agent to start writing code. My priority is the missing evidence that could change the decision. That is also how I would assess a proposed method: what does it help us learn, and what problem still requires a different check?

The memory cue is **Decide. Check. Change.** Decide the business outcome. Check the uncertain part with the appropriate method. Change the smallest area that resolves the problem. The final release decision still depends on who owns the business rule, whether the system enforces it, and whether the evidence covers the important failures.

---

## After listening: pick a method for tomorrow’s work

**Operating context.** This exercise is for a change where the team has not agreed what problem it must solve or how to verify success. Keep project constraints visible: for the warehouse example, stock availability is an inventory decision, and neither the status view nor the AI assistant is allowed to post a receipt.

Find a ticket you’re about to start. Write its decision in a sentence and name a case that could make a plausible solution fail. Then ask what’s missing: shared meaning, an agreed example, a code check, an interface agreement, or a representative set of AI cases. Use the corresponding method to close that gap before adding process.

The warehouse case is a teaching example. It does not establish a particular ERP’s configuration or an AI model’s accuracy. A green test, signed-off spec or high evaluation score answers a narrower question than “Is this safe to release?”

### After listening: see the difference between a test and an eval

Use this small offline exercise to connect the five methods. Copy the code into a file named `method_evidence.py`. First run `python3 method_evidence.py --broken` to see the intended duplicate-scan test fail. Then run `python3 method_evidence.py`, which uses the corrected counter. This demonstrates red and green; it is not a real scanner or database integration.

The four posting examples check business-defined outcomes. The four answer comparisons assess prepared outputs against an independently defined inventory observation. Neither is a live model benchmark. A confirmed count of zero and an unknown posting are different states.

~~~python
"""An offline exercise: no model, SAP, scanner, or receipt write."""
import sys
import unittest

BROKEN = "--broken" in sys.argv
if BROKEN:
    sys.argv.remove("--broken")


def arrivals(scans, delivery):
    boxes = [box for doc, box in scans if doc == delivery]
    return len(boxes) if BROKEN else len(set(boxes))


def receipt_view(arrived, accepted, posted):
    # An explicitly simplified business view, not an ERP ATP calculation.
    if not 0 <= accepted <= arrived:
        return "invalid", None
    if posted is None:
        return "unknown", None
    if not 0 <= posted <= accepted:
        return "invalid", None
    return "confirmed", posted


def can_accept_note(proposed, trusted):
    # Assess prepared output against a reviewed record.
    # Acceptance is about the answer, not approval to write.
    return proposed == trusted


class EvidenceTests(unittest.TestCase):
    def test_same_box_twice(self):
        self.assertEqual(arrivals([("D1", "B1"), ("D1", "B1")], "D1"), 1)

    def test_other_delivery_is_not_a_duplicate(self):
        scans = [("D1", "B1"), ("D2", "B1"), ("D2", "B2")]
        self.assertEqual(arrivals(scans, "D2"), 2)

    def test_posting_examples(self):
        cases = [(0, ("confirmed", 0)), (9, ("confirmed", 9)),
                 (None, ("unknown", None)), (10, ("invalid", None))]
        for posted, expected in cases:
            with self.subTest(posted=posted):
                self.assertEqual(receipt_view(10, 9, posted), expected)

    def test_prepared_answers(self):
        cases = [(("confirmed", 9), 9, True),
                 (("confirmed", 9), None, False),
                 (("unknown", None), None, True),
                 (("confirmed", 0), None, False)]
        for proposed, posted, expected in cases:
            with self.subTest(proposed=proposed, posted=posted):
                self.assertEqual(can_accept_note(proposed, receipt_view(10, 9, posted)),
                                 expected)


if __name__ == "__main__":
    unittest.main()
~~~

Try deleting the missing-posting case or replacing its expected unknown state with confirmed zero. Which important failure could slip through? Explain the difference between agreeing what received means and testing whether a function handles a repeated scan.

### Further reading

- [Eric Evans, Domain-Driven Design Reference](https://www.domainlanguage.com/ddd/reference/)
- [Dan North, Introducing BDD](https://dannorth.net/blog/introducing-bdd/)
- [Kent Beck, Test-Driven Development: By Example](https://www.informit.com/store/test-driven-development-by-example-9780321146533)
- [GitHub Spec Kit quickstart](https://github.github.com/spec-kit/quickstart.html), one way to practise spec-driven development
- [OpenAI, Evaluation best practices](https://developers.openai.com/api/docs/guides/evaluation-best-practices)

## Update log

- **24 December 2026:** Expanded each development method through one delivery case and added offline red/green and prepared-answer checks.

**Related:** [AI Engineering course](/labs/ai-ready/video-lessons/) · [Prompt and Context](/labs/ai-ready/engineering/prompt-context/) · [Evals and Reliability](/labs/ai-ready/evals-reliability/).
