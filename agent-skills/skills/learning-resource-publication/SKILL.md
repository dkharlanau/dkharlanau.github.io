---
name: learning-resource-publication
description: Use when publishing written technical lessons, podcast-ready scripts, learning-resource JSON-LD or a curated recording queue. Validate course links, learning outcomes, evidence-based dates and written-versus-audio boundaries without inventing search features.
---
# Learning Resource Publication

## Purpose
Keep the canonical content, human-visible learning information, structured data and generated indexes consistent. Make the resource discoverable without describing a manuscript as a recorded episode.

## Use when
Add or update a verified written lesson, course relationship, author metadata, recording-ready entry, learning-resource structured data, or actual approved audio release.

## Do not use when
A draft is not ready for public indexing, publication authority is absent, or the request asks to create false ratings, fabricated audio, search guarantees or unsupported certification.

## Required inputs
Public canonical route with reviewed status, actual content, title, technical learning outcome, skill level, spoken boundary and measured text length, identified source and publication evidence. Read the publication contracts in the repository.

## Workflow
1. Check the canonical source and current curriculum. Add or update the single entry in `_data/podcast_reading_list.json` only if the written narrative is genuinely prepared. Record `teaches`, `educational_level`, spoken words, actual stop boundary and reading estimates. Do not store personal recording progress or unpublished audio in the public manifest.
2. Keep explicit course membership in `_data/study_courses.yml`. Ensure each mapped lesson links back to the real course and exists in its visible syllabus. Avoid treating an unrelated article collection as an enrolled learning programme.
3. Regenerate `_data/podcast_resource_index.json` with `python3 scripts/generate_podcast_resource_index.py`. The rendered collection ItemList, course graph, per-article LearningResource and visible summary derive from the same source. Use the actual representative image when it exists, retain a truthful fallback otherwise.
4. Use real evidence for dates. `datePublished` is the first actual publication date, not the last review or a new metadata build; omit it when unknown. `dateModified` reflects a known substantive content change. If a historical correction is necessary, record the linked publication evidence and visible log. Preserve review dates unless the corresponding review was performed.
5. Run generator checks, targeted source tests, full publication checks and rendered JSON-LD tests, then verify exact CI/Pages and actual public routes. No competing release or claims based only on an unmerged branch.
6. If real, authorized audio is later published, use the separate recorded-audio contract in [method](references/method.md). Otherwise do not emit `PodcastEpisode`, `AudioObject`, a podcast feed or an actual runtime.

## Decision rules
- `Article` and `TechArticle` identify the canonical article and author. Add `LearningResource` for meaningful learning claims and a linked written manuscript only where reviewed. `timeRequired` is a disclosed estimate for the written script, not a measured audio duration.
- `Course`, `CollectionPage` and `ItemList` express genuine relationships. They do not promise Google Course rich results; free self-study without a verified instructor roster does not establish all eligibility requirements.
- `speakable` is not a general podcast ranking feature. No use of news-specific markup merely for search traffic.
- Each article keeps its existing canonical URL, author identity, topic, citation, noindex policy and page sidecar. Only publish claims supported by visible content and evidence, never hidden keyword blocks or fake authority.

## Output format
Provide the source patch, generated index, exact test results, content and metadata provenance, and verified public route. Keep unpublished work clearly separated.

## Quality gates
The rendered queue order and count, article metadata, real course membership, representative asset and written-script boundary must agree. Tests must fail for duplicate routes, unknown learning level, artificial audio or stale generated data. Never mask a hard publication blocker.

## References
- [Semantic metadata and audio contract](references/method.md)
- [Publication checklist](references/templates.md)
- [Good and bad markup examples](references/examples.md)
