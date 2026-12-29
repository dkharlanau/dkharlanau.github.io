# DK Article Engine

For a new page, use the [visual study authoring skill](../../agent-skills/skills/visual-study-authoring/SKILL.md) even before the page appears in the scan. Test the new section against one changed assumption. For a side-by-side decision, omit shared `name` attributes on `details.study-answer`. Keep the first answer open as the reader inspects the next one. The browser fixtures exercise the switch at 320 × 640 with a pointer and keyboard, with scripting enabled and disabled. Inspect the saved `-open-` screenshots for context and readability.

The author edits structured English content. The compiler writes ordinary HTML into an existing Jekyll page. Its URL, publication metadata, semantic links, breadcrumb and site navigation stay under site control. The initial case, charts, exact values, branches and references are readable without JavaScript. Only the comparison at the top responds to the controls.

## Review the next article

Use the local Python environment from PROJECT_MAP. Build from the checkout you intend to review. The scanner reads the rendered HTML and the existing Ask passages offline. It never edits articles.

```sh
JEKYLL_ENV=production bundle exec jekyll build --trace
python3 scripts/build_search_metadata.py _site
python3 scripts/build_decision_evidence.py _site
scripts/site study
scripts/site study --action VISUALIZE --limit 5
scripts/site study --outside-inventory
scripts/site study atp
scripts/site brief atp --step ATP-STAGE-SCOPE
```

The scan joins the verified inventory with reviewed Labs routes and selects canonical Article pages. Other schemas, drafts and unlisted non-Labs HTML are outside this pass. Rebuild after a change. Inventory parity alone cannot detect stale HTML. Terminal filters affect only the shortlist. The full local report lives in `reports/local-review/study.json`, or `study-route.json` for one route.

Schema 1 records route, source file, inventory and Ask membership, interview question, mechanism IDs and candidate blocks. Each block has a fragment, heading, observed signals, exact passage availability at that heading, any prior editorial review and a suggested check. A section link can work even when its heading has no Ask passage. Unanchored material, dynamically generated views, CSS visibility and relationships inferred from prose require inspection. The report cannot certify an article.

1. Open the section. Ask what a reader should be able to reconstruct, what would change the outcome and what observation would disprove the explanation. Use the existing review before a structural suggestion. Keep prose where it works.
2. For a list, first prove whether it describes chronology, dependencies, fallback, or simply peers. For a comparison, hold the other inputs fixed. For diagnosis, reveal one discriminating observation. Use the [existing visual grammar](ARCHITECTURE.md) and registered components. Preserve the old anchor, assumptions, exact values, limitations and evidence.
3. Set a stable heading anchor, name and descriptive paragraph in `study_example`. On Enterprise Context guides use the scoped registry and source ID as in `labs/enterprise-context/atp/index.html`. For an article without a registry use one reviewed HTTPS `citation` as in `atlas/concepts/data-federation.md`. Render the same heading, paragraph and source link visibly. Label invented inputs as examples. Keep scope and the answer available in plain text. The dispatcher links the LearningResource to the article and source. Ask takes paragraphs only from the opted-in heading for reviewed HTML guides. Markdown articles retain their other eligible sections.
4. Regenerate Atlas artifacts. Rebuild and repeat the scan. Add one realistic question and expected answer fragments to `tests/fixtures/study_examples.json`. Run `python3 -m pytest -q tests/test_site_study.py`, `node tests/atp_study.browser.mjs` and `node tests/study_examples.browser.mjs`. Inspect the screenshots in `reports/local-review/examples/` and check the cited section with and without scripts. Refresh the static agent artifacts after committing the source as described in the main project guide. Check links, schema, indexing and the full release gates before publishing.
5. For learning quality, ask a reader to explain an unfamiliar variant later without prompts. Record the first check they propose, any missing dependency and unsupported claim. Compare against the previous article with the order varied across readers. Treat outcomes as unknown until observed.

### Check an interactive comparison

For the shared comparison include, put the expected `plots` beside the
question and answers in the fixture. In button order, supply the stage name,
`null` for an unknown stage, or the percentage of the common scale rounded
to the nearest integer. Calculate these from the worked case independently.
For a fixed reference add `"reference": {"label": "Before 480", "percent": 96}`
when the old cost was 480 on a 500 scale. Run
`node tests/study_comparison.browser.mjs _site`. Check the changing result
against the fixed mark and open two explanations with scripts disabled.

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

## Add a bounded explanation inside a host article

The [Sales Order segment](/labs/enterprise-context/sales-order/#dependency-engine) keeps its host layout, document layers, practice, FAQs, source assignments and anchors. Set `article_segment: true` alone. This loads reader CSS without loading the Pricing simulator. Edit explanatory cues in `sales-order.json`. Keep technical facts in the existing graph and register. The adapter reads the five English case statements conservatively and stops on missing or contradictory evidence. Review the projection, tests and copy together when the case changes. Never fill missing properties with zero.

```sh
python3 scripts/build_article.py sales-order
python3 scripts/build_article.py sales-order --check
python3 scripts/build_article.py pricing --check
python3 scripts/audit_article_coverage.py /tmp/article-coverage.json
python3 -m pytest -q tests/test_sales_order_article.py tests/test_pricing_article.py
node --test tests/article-engine/*.test.mjs
python3 scripts/sync_repository_state.py
JEKYLL_ENV=production bundle exec jekyll build --trace
node tests/sales_order.browser.mjs _site reports/sales-order after
node scripts/visual_smoke_test.mjs --site-dir _site --routes /labs/enterprise-context/sales-order/
```

Use the project's existing Playwright Core 1.55.0 and installed Chrome for the last two commands. Run the same browser test with a baseline site directory and `before` to capture the earlier route. It enters through the Enterprise Context hub. The third argument selects the expected UI. Review generated diffs before committing. The audit itself only writes the specified output. See [architecture, coverage and decision record](ARCHITECTURE.md).
