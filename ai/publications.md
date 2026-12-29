---
layout: default
title: Publications Dataset
description: "Markdown dataset of public publications, technical notes, and knowledge surfaces by Dzmitryi Kharlanau."
permalink: /ai/publications/
sitemap: true
last_modified_at: 2026-04-24
hide_global_cta: true
content_model: "dataset"
---

# Publications Dataset

Use this table to locate an article by publisher or date. For example, a title match with a different publisher may point to a second edition. Follow the URL field to read the original before quoting it. One limitation of this export is its date. Check the source for later updates.

Source: LinkedIn profile export (Publications.csv)

Updated: 2026-04-24

Privacy note: {{ site.data.publications.privacy_note }}

| Name | Publisher | Published | Category | Description | URL |
| --- | --- | --- | --- | --- | --- |
{% for item in site.data.publications.items -%}
| {{ item.name | replace: '|', '/' }} | {{ item.publisher }} | {{ item.published | default: "Not listed" }} | {{ item.category }} | {{ item.description | default: "" | replace: '|', '/' }} | [Open]({{ item.url }}) |
{% endfor %}
