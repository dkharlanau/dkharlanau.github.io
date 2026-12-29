# Decision brief

Write only the fields that affect this explanation.

| Field | Record |
|---|---|
| Task | One question in the reader's words and a stable section anchor |
| Evidence | Source URL or scoped registry ID, deployment, release and limits |
| Model | Observed inputs, assumptions, changed input and conclusion |
| Challenge | A plausible competing explanation and the check that separates it |
| Reading test | What the reader should explain in a different case without prompts |

## Local site workflow

Check the repository instructions and `scripts/article-engine/README.md` before editing. Use `atlas-process-map` for a sequence, `study-evidence` for shared facts, `study-table study-table--stacked` for a comparison and `details.study-answer` for optional reasoning. Keep table headers and matching mobile labels. Preserve older deep links.

For a reviewed worked example, link `study_example` to a unique heading and an exact, visible summary paragraph. Reuse a verified registry entry where available. Keep the supporting link in that section. A hypothetical scenario does not become verified by citing the underlying rule.

Add one case to `tests/fixtures/study_examples.json` using a source file, anchor, realistic question and distinctive answer fragments in DOM order. Set `original` for an older fragment that must keep working. After regenerating and rebuilding, run `scripts/site study`, `python3 -m pytest -q tests/test_site_study.py` and `node tests/study_examples.browser.mjs`. Inspect the phone screenshots, including the open states. Check that Ask returns the right passage. Leave drafts outside retrieval until eligible.
