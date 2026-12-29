# Trace a source to a decision

Read the article's model assignment and follow the exact decision ID to its inputs and output. Resolve its source IDs within the bound register. Check publication state, release and deployment separately. Trace upstream until the first unexplained value. If only an article is available, work from the visible citations and state which graph relationships remain unchecked.

## Review a maintenance batch

For a website checkout, keep a copy of the rendered `reports/content-quality.json` before changes. Inspect `scripts/site warnings --historical` and map a representative source. A directory, a worked example and a policy have different readers. Use the source contract when deciding which signals are missing. Verify any historical modification date in Git. Never manufacture a review or replace an unknown with a guessed value.

Use `scripts/site topics` for missing taxonomy. Inspect the proposed path, title and collection together. Save only approved rows to a separate local JSON file. Use `scripts/site topics --apply reports/local-review/approved.json` from the same checkout. A stale or edited proposal needs a fresh review. Author exceptions directly in the source.

Refresh the generated files, run `scripts/site preserve --base <local-ref>` and examine any changed evidence or skill mapping. A new title can change automated recommendations. Rerun `scripts/site warnings --strict --refresh --before reports/local-review/before.json` after the production build. Keep counts of introduced and returning findings separate and report other validators independently.
