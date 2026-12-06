# Method

Start with an explicit contract: domain, assumptions, valid and invalid inputs, effect, and failure behavior. A property may be unary (identity preserved), relational (round trip), or temporal (replay creates no second receipt). An oracle should be simpler or independently justified. Include both negative and positive obligations: "never emit protected fields" alone accepts a function that always returns nothing.

Generate bounded inputs; deliberately reuse keys and include empty and unusual values. Use Hypothesis strategies and rule-based state machines for Python. Capture failure examples, version and command; shrinking simplifies a failure but does not promise a globally minimal witness. Preserve known failures as fixed regression tests. Use mutation testing to expose weak oracles. Distinguish actual executed results from expected teaching behavior.

For agentic generator optimization, freeze the contract and baseline, constrain the execution budget, compare distinct reproduced defects and coverage, and review changes independently. Never let the agent change its own acceptance criteria without a documented human decision. Do not run untrusted generators or target production services.

Primary references: [Hypothesis tutorial](https://hypothesis.readthedocs.io/en/latest/tutorial/introduction.html), [stateful testing](https://hypothesis.readthedocs.io/en/latest/stateful.html), [Datadog Ephyra announcement, 24 November 2026](https://www.datadoghq.com/blog/ai/agentic-property-based-testing-with-ephyra/). Ephyra is experimental; use only after separate authorization and evaluation.
