---
layout: default
title: Publications Dataset
description: "Markdown dataset of public publications, technical notes, and knowledge surfaces by Dzmitryi Kharlanau."
permalink: /ai/publications/
sitemap: true
last_modified_at: 2026-12-17
hide_global_cta: true
---

# Publications Dataset

By [{{ site.data.identity.name }}](/about/) · Updated {{ site.data.publications.updated }}

[View the publication register](/publications/) · [Read the JSON-LD graph](/ai/entity-graph.jsonld)

## Courses

{% for work in site.data.publications.courses -%}
{% assign route = work.path | default: site.data.study_courses[work.syllabus].path -%}
- [{{ work.name }}]({{ route }}) — {{ work.description }}
{% endfor %}

## Practice programs and guides

{% for work in site.data.publications.programs -%}
- [{{ work.name }}]({{ work.path }}) — {{ work.description }}
{% endfor %}

## Tools

{% for tool in site.data.enterprise_engineering_toolkit.tools -%}
- [{{ tool.name }}](/lab/#{{ tool.id }}) · [Source code]({{ tool.source_url }})
{% endfor %}

## Articles and datasets

{{ site.data.publications.privacy_note }}

| Name | Publisher | Published | Category | Description | URL |
| --- | --- | --- | --- | --- | --- |
{% for item in site.data.publications.items -%}
| {{ item.name | replace: '|', '/' }} | {{ item.publisher }} | {{ item.published | default: "Not listed" }} | {{ item.category }} | {{ item.description | default: "" | replace: '|', '/' }} | [Open]({{ item.url }}) |
{% endfor %}
