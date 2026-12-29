# Local maintenance

For site ownership or change impact, run `scripts/site map` from the repository root. Pass an exact route, a repository path, or `--base <local-ref>` for committed changes. Add `--check` to run a focused plan. For a Labs decision, start with `scripts/site find <terms>` and `scripts/site brief <route> --step <id>`. Keep large JSON and HTML on disk. Read the owner and relevant evidence before changing rules. Follow the root release checks when a release is in scope.

The launcher prefers `reports/local-review/.venv`, then `.venv`, then the current Python. It never installs dependencies. The prepared Mac checkout uses Python 3.12 with PyYAML, pytest and Pillow. A clean checkout needs its own environment. Use `scripts/site check sales-order` or `scripts/site check pricing` for source validation. Use `scripts/site visual sales-order` after changing the diagram. It rebuilds `_site`, so keep any earlier captures outside that directory. The [project map](../PROJECT_MAP.md#local-change-review) describes coverage and limitations.

For a warning batch, use `scripts/site warnings` to summarize the saved rendered audit. Check its timestamp. Use `--refresh` on a fresh production build, save the full audit and follow [the local comparison procedure](../PROJECT_MAP.md#review-warnings-on-the-mac). Keep all safety checks and historical warning fingerprints intact.
