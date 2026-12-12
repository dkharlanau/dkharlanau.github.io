# Search Discoverability Model

This document defines how public site content moves from working material to search-ready knowledge.

## Core rule

Do not make a page indexable just because it exists.

A governed knowledge page moves through this publication path:

`draft / needs_verification -> reviewed -> verified -> indexable`

For governed surfaces such as Labs, Atlas, Skill Hub, Scenarios, and Research, the safe working state is:

```yaml
status: draft
verified: false
robots: noindex,follow
sitemap: false
```

The normal published state is:

```yaml
status: reviewed
verified: true
robots: index,follow
sitemap: true
```

The exact metadata may be inherited from `_config.yml`, but the effective result must match the publication state.

## Route classifications

The source inventory in `scripts/search_discoverability_inventory.py` assigns one operational classification to each Markdown route.

- `INDEX` — allowed to be discovered and indexed.
- `KEEP_NOINDEX` — intentionally excluded working, low-value, private, or search-noise surface.
- `REVIEW_TO_INDEX` — reviewed and verified content that is still hidden. Promote consciously or downgrade the review state.
- `BLOCK_INDEX` — immature governed content escaped the publication gate. This is a policy error.
- `REVIEW_METADATA` — indexable content is missing essential search metadata.
- `REVIEW_DUPLICATE_TITLE` — multiple indexable routes use the same title and may compete for the same intent.
- `MERGE_OR_FIX_ROUTE` — multiple source pages resolve to the same route.

A page can optionally declare an explicit planning action:

```yaml
search_action: merge
```

Supported values are `index`, `keep_noindex`, `merge`, and `remove`. This field is for editorial planning; it does not replace `robots` or `sitemap` controls.

## Search intent

Every important published knowledge page should answer one clear question or task. Add a stable intent when the title alone is not precise enough:

```yaml
search_intent: "SAP route determination in S/4HANA Sales"
```

Prefer specific consultant questions over broad product keywords. A strong page should normally connect:

`question -> short answer -> process context -> mechanism -> configuration/data -> failure modes -> integration -> example -> related pages -> sources`

## Internal links

Knowledge-graph relationships should also become ordinary crawlable HTML links where they help a reader.

Use links to connect:

- process -> decision mechanism
- process -> master data
- process -> integration
- symptom -> diagnostic page
- concept -> working skill
- Lab deep dive -> reviewed Atlas reference

Do not create links only to manipulate ranking. The graph should reflect a real reading or diagnostic path.

## Structured data

The shared structured-data dispatcher is `_includes/seo/structured-data.html`.

Do not add page-specific JSON-LD when the shared dispatcher already covers the page type. Prefer front matter and shared rules so entity IDs stay stable.

Important stable entities:

- Person: `https://dkharlanau.github.io/#dkharlanau`
- WebSite: `https://dkharlanau.github.io/#website`
- Page/article entity: canonical URL plus `#webpage` or `#article`

## Route source bindings and provenance

`_data/labs/source_bindings.yml` connects routes to the registries under
`_data/labs/enterprise_context/sources/`. `scripts/knowledge_publication_loop.py`
can resolve an explicit ordered bibliography from their `sources` lists:

```yaml
routes:
  /labs/example/:
    registries: [shared_registry, topic_registry]
    source_ids:
      - SRC-EXAMPLE-PRIMARY
      - SRC-EXAMPLE-REPORTED-NEED
```

`source_ids` must be a non-empty list of unique ID strings. Every ID must resolve
in the bound registries or registries referenced by the page's Liquid source
assignments. Registry IDs must be unique; selected entries also need a title and
HTTP(S) URL. Unknown registries, unknown IDs, duplicates and invalid selections stop
generation. A binding cannot combine `source_ids` and `source_graph`.

Explicit selection preserves order and has no 12-source limit. Unselected entries
and URLs embedded in notes are not additional citations. Reuse canonical source IDs
when identity and evidence scope match. One PDF can use a document URL while article
links retain page fragments; notes identify the inspected sections. Corroborating
language versions can share one ID, with their URLs and access limits in notes.

Explicitly selected records pass intact into the sidecar's `sources` array, including
source type, status, access dates, optional verification dates, access scope, release
scope and notes. YAML date scalars serialize as ISO strings; prefer quoted dates.
Use `accessed_at: null` when the retrieval event is not known. Keep a prior article
review date in notes instead of inventing source access. `source_verified` applies
only to the source check described in the record; an accessed source does not prove
an implementation. Preserve indexed-only access, public-preview limits, reported
outcomes and synthetic-execution boundaries explicitly.

Existing frontmatter and JSON-LD consumers project `title` and `url`; provenance
remains in the sidecar and the article's evidence explanation. A source binding does
not change publication eligibility. Without `source_ids`, legacy recursive extraction
continues to emit title/URL pairs with its existing 12-link limit. Existing
`source_graph` bindings retain their current behavior.

Check selection and consumer compatibility with
`python3 -m pytest tests/test_knowledge_source_bindings.py`, and shared registry
integrity with `python3 scripts/validate_enterprise_context.py`. The publication
owner then regenerates artifacts and verifies rendered source links and JSON-LD.

## CI controls

The main CI workflow runs:

- SEO metadata validation
- indexing policy validation
- source-level search discoverability inventory
- Lab publication gate
- sitemap policy validation
- built-site indexability audit
- internal-link audit
- AI endpoint validation

The generated inventory is uploaded as a CI artifact:

- `reports/seo/search-discoverability.csv`
- `reports/seo/search-discoverability.md`

Use the CSV for filtering and the Markdown report for the publication review queue.

## Promotion checklist

Before changing a governed page to indexable:

1. Confirm the page has one clear search intent.
2. Confirm factual review is complete.
3. Set `status: reviewed` and `verified: true`.
4. Confirm title, description, H1, canonical, and meaningful internal links.
5. Confirm important claims have source support where needed.
6. Remove draft markers and private references.
7. Change the effective robots policy to indexable and include the route in the sitemap.
8. Run CI and check the search discoverability artifact.

The goal is not maximum URL count. The goal is a smaller set of strong, connected pages that are useful enough to retrieve, cite, and recommend.
