# DK Article Engine

The author edits structured English content. The compiler writes ordinary HTML into an existing Jekyll page. Its URL, publication metadata, semantic links, breadcrumb and site navigation stay under site control. The initial case, charts, exact values, branches and references are readable without JavaScript. Only the comparison at the top responds to the controls.

## Change the Pricing guide

Edit `pricing.json`. The Enterprise Context graph supplies the eight stage IDs and billing rules A–H. The source register supplies titles, releases and links. The numbered references in the article select existing source IDs. The worked prices and dates are synthetic.

From the repository root use Python with PyYAML and Node 22 or later.

```sh
python3 scripts/build_article.py pricing
python3 scripts/knowledge_publication_loop.py
python3 scripts/build_article.py pricing --check
python3 -m pytest -q tests/test_pricing_article.py
node --test tests/article-engine/*.test.mjs
bundle exec jekyll serve
```

Open [Pricing on localhost](http://127.0.0.1:4000/labs/enterprise-context/pricing/). Select the amount under **Invoice change** to inspect the record or rule behind it. In VK12 extend the customer rate through 31 July. The new lookup finds the customer record again. Restore the example and select D. Both actions yield the same invoice amount for different reasons.

## Reuse a Studio figure

1. Save the figure as JSON. Verify the exact units, dates, reference and limitations. Keep source data, interpretation and simulated numbers distinct.
2. Match its source to the topic's registered source ID. Assign that ID a number in the article's `sources` object. Include the number in the relevant section's `sources` list. Replace the figure's source object with the number.
3. Add `["visual", figure]` to the section's `blocks`. The content and data stay together. Use a table for codes, bars for magnitude or a line for equally spaced measurements. Use a process for a sequence and a tree for exclusive branches. Each chart retains an exact table. Use prose when a causal link is uncertain.
4. Regenerate the article, inspect the diff and verify it with scripts disabled and at phone width. A valid structure cannot establish whether a source supports the claim.

For another Enterprise Context topic, use a matching filename and route, its own source register and a reviewed page with `article_engine: true`. Put `<!-- article-engine:TOPIC:start -->` and `<!-- article-engine:TOPIC:end -->` around the generated region, replacing TOPIC with the route slug. Keep the topic's Liquid source assignment, managed metadata and source references. Omit `interactive`, `stageOrders`, the billing rule placeholder and inspector links for a static guide. Use the topic slug as the argument to the compiler. Enable inline provenance only where visible attribution and review information are already present.

## Ownership and limits

- `reader.js` validates block references, escapes text and renders semantic page structure. `visual.js`, `flow.js` and `measures.js` implement the figure format used by the offline editor.
- `assets/js/article-engine.js` supplies both the initial server-rendered comparison and its browser behaviour. It has no SAP connection. The model covers one fully delivered item, fixed units, two exclusive accesses and a flat illustrative tax. It omits partial deliveries, scales, tax determination, postings and clearing.
- `assets/css/article-engine.css` is loaded only by participating pages. The site provides typography, study tables and related routes. The comparison and diagnosis replace the automatic case, practice and FAQ appendices on these pages.
- Enterprise Context remains the owner of relationships. Visual Workbench supports larger graph projections, Process as Code represents governed workflows and Transformation Graph covers cross-system dependencies. The local figure renderer handles the small static examples. The calculator compares two document contexts.

### Ordered evaluation and local feedback

An interactive segment may project its model's actual lookup order through
`renderEvaluationPath(label, steps)`, an ordinary ordered HTML list. Each step
provides a label, explicit state (found, expired, skipped, disabled, copied or
waiting) and a short evidence description. A disabled/skipped access is not an
evaluated condition. A copied result or absent document has no second lookup.
This is a presentation of a bounded replay, not a general-purpose graph, and
no new graph identities are created. The Pricing projection references the
existing `PRC-STAGE-ACCESS` and `PRC-STAGE-RECORD` stages. Preserve the complete
source-backed static section and exact amounts table.

In the inspector, the compact sticky result and close control stay within the
replay rather than covering the entire page. The monetary result is invoice minus order. Each interaction replays both
documents from the selected illustrative inputs; it does not modify an
existing saved order or model a change to an already-created document. Equal amounts do not imply the same evaluation path. Screen
readers receive one active result announcement; users can leave with Close
or Escape and return to the opener. At very short viewport heights the
summary remains in normal flow. Other topics need not use this visual;
select the representation that fits each local mechanism.

Check editorial accuracy and release scope separately before merging. Keep the generated HTML and source changes in one pull request.
