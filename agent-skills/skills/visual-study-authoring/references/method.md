# Choose the visual by the question

| Reader needs to explain | Representation | Check |
|---|---|---|
| When did a change become durable? | Ordered process with the interruption beside the affected step | Can the reader distinguish a saved record from a sent message? |
| How was the input date calculated? | Backward timeline with a clock value and deduction per row | Can the reader reverse the arithmetic and identify the calendar assumption? |
| Which source won? | Ordered fallback with eligibility at each step | Keep explicit overrides separate from master data precedence. |
| Where did two values diverge? | Comparison table with observations, first difference and next check | Keep a legitimate difference as a counterexample. |
| Which dependency is missing? | Short path with an explicit unknown and two possible observations | Avoid inferring the intermediate input from a saved result. |
| Does a threshold change the decision? | Shared facts followed by two limits | Hold the facts fixed. Ask for a prediction before stating the conclusion. |

Use the existing engine for typed branches, joins and routes. A numbered list implies an order. Avoid implying that parallel prerequisites run in sequence. Keep simple rules in prose when a second representation would only repeat them.

Animate a deduction when the distance or direction helps explain a decision. Start with a concrete consequence and a counterexample. In Shipping, a noon receipt can fall on the correct date and still miss the picking start by 30 minutes. Check the precision of the evidence at each handoff. A schedule expressed in minutes does not prove that the stock check uses minutes.

Reuse the Atlas process map and its optional backward clock for an uninterrupted day. Keep all times and reasons in the list. Check the full sum in reverse, test the first and last steps, pause mid-interval, resize, and repeat with reduced motion and scripts disabled. Link the outcome to the next decision and give that page a way back to the prerequisite.

Keep the step number next to the action. On phones, give the explanation the full line below it. Check the actual page for inherited list indentation and stacked section padding. Run `node tests/mobile_reading.browser.mjs _site` and include new worked examples in `tests/fixtures/study_examples.json` so the width check covers them automatically.

For a comparison, write down the fixed facts and the one thing the reader changes. A marker can locate the first observable difference, a bar can track a cumulative quantity, and a moving limit can show when the same data becomes unusable. Use the study-comparison contract in the site's UI component catalog. State what the observation leaves open. Test a missing observation, each alternative and the return to the first case. Verify that the alternative is still understandable if only the article text is retrieved.

For optional practice, put the question near its evidence. Keep a short answer in ordinary text for direct readers and search. A reveal can explain how to verify the result. Use independent native disclosures for comparisons so the reader can keep the first explanation in view.
