---
layout: default
title: "Search — Dzmitryi Kharlanau"
description: "Search across SAP O2C articles, notes, CV highlights, FAQs, and machine-readable datasets on dkharlanau.github.io in one place."
permalink: /search/
sitemap: false
content_model: landing_page
robots: "noindex,follow"
last_modified_at: 2026-12-12
hide_global_cta: true
hide_site_share: true
---

<section class="search-canvas">
  <header class="search-canvas__intro">
    <h1>Search the site</h1>
  </header>

  <form class="search-canvas__form" role="search" method="get" action="/search/">
    <label class="visually-hidden" for="search-query">Search articles, guides and tools</label>
    <input type="search" id="search-query" name="q" placeholder="Try IDoc or delivery block" />
    <button type="submit">Search</button>
  </form>
  <noscript><p>Site search needs JavaScript. The links below work without it.</p></noscript>

  <div class="search-canvas__result-area">
    <p id="search-status" class="search-canvas__status" role="status"></p>
    <div id="search-filters" class="search-canvas__filters" role="group" aria-label="Filter search results" hidden></div>
    <ul id="search-results" class="search-result-list"></ul>
    <div id="search-help" class="search-canvas__help">
      <p>Suggested searches</p>
      <nav aria-label="Suggested searches">
        <a href="/search/?q=delivery%20block">Delivery block</a>
        <a href="/search/?q=IDoc">IDoc</a>
        <a href="/search/?q=business%20partner">Business partner</a>
        <a href="/search/?q=AMS%20cost">AMS cost</a>
      </nav>
    </div>
  </div>

  <section class="search-canvas__browse" aria-labelledby="search-browse-title">
    <h2 id="search-browse-title">Browse by section</h2>
    <nav class="search-canvas__routes" aria-labelledby="search-browse-title">
      <a href="/atlas/diagnostics/">Diagnostics</a>
      <a href="/blog/">Journal</a>
      <a href="/scenarios/">Scenarios</a>
      <a href="/services/">Practice</a>
    </nav>
  </section>
</section>

<script>
(function () {
  const params = new URLSearchParams(window.location.search);
  const queryInput = document.getElementById('search-query');
  const resultsList = document.getElementById('search-results');
  const statusEl = document.getElementById('search-status');
  const filtersEl = document.getElementById('search-filters');
  const helpEl = document.getElementById('search-help');

  {% assign first_entry = true %}
  {% assign empty_tags = '' | split: ',' %}
  const SEARCH_INDEX = [
  {% for page in site.pages %}
    {% assign page_path = page.url | default: page.permalink %}
    {% if page.search == false %}{% continue %}{% endif %}
    {% if page.sitemap == false and page.search != true %}{% continue %}{% endif %}
    {% if page_path and page.title %}
      {% unless page_path contains 'sitemap' or page_path contains 'feed.xml' or page_path contains '404' or page_path contains '/assets/' or page_path contains '/ai/' or page_path == '/search/' %}
        {% if first_entry == false %},{% endif %}
        {% assign first_entry = false %}
        {
          "title": {{ page.title | strip_html | normalize_whitespace | jsonify }},
          "url": {{ page_path | relative_url | jsonify }},
          "description": {{ page.description | default: page.summary | default: page.excerpt | strip_html | normalize_whitespace | truncate: 200 | jsonify }},
          {% if page.verified and page.search_intent %}"intent": {{ page.search_intent | strip_html | normalize_whitespace | jsonify }},{% endif %}
          {% assign expertise = page.expertise | default: empty_tags %}
          {% for group in page.expertise_groups %}{% assign expertise = expertise | concat: group.tags %}{% endfor %}
          {% if expertise.size > 0 %}"expertise": {{ expertise | uniq | jsonify }},{% endif %}
          "type": "page"
        }
      {% endunless %}
    {% endif %}
  {% endfor %}
  {% for collection in site.collections %}
    {% unless collection.label == 'posts' %}
      {% for doc in collection.docs %}
        {% if doc.sitemap != false and doc.search != false %}
          {% if first_entry == false %},{% endif %}
          {% assign first_entry = false %}
          {
            "title": {{ doc.title | strip_html | normalize_whitespace | jsonify }},
            "url": {{ doc.url | relative_url | jsonify }},
            "description": {{ doc.description | default: doc.summary | default: doc.excerpt | strip_html | normalize_whitespace | truncate: 200 | jsonify }},
            "type": "{{ collection.label }}",
            "date": "{{ doc.date | default: doc.published | date_to_xmlschema }}"
          }
        {% endif %}
      {% endfor %}
    {% endunless %}
  {% endfor %}
  ];

  function tokenize(value) {
    return (value || '').toLowerCase().split(/\s+/).filter(Boolean);
  }

  function score(item, terms) {
    if (!terms.length) return 0;
    const title = (item.title || '').toLowerCase();
    // Keep partial labels such as S/4 searchable, but prefer architect over architecture.
    const tokens = title.split(/[^\p{L}\p{N}]+/u);
    const titleWords = new Set(tokens);
    const normalizedTitle = ' ' + tokens.join(' ') + ' ';
    const intent = (item.intent || '').toLowerCase();
    const description = (item.description || '').toLowerCase();
    const tags = (item.expertise || []).map(tag => tag.toLowerCase());
    const exactTag = tags.includes(terms.join(' '));
    // A complete query in the evidence should beat a title matching one word.
    const words = new Set([title, intent, description].join(' ').split(/[^\p{L}\p{N}]+/u));
    const complete = terms.length > 1 && terms.every(term => words.has(term));
    const bonus = exactTag ? 4 * terms.length : complete ? 3 * terms.length : 0;
    return terms.reduce((total, term, index) => {
      if (titleWords.has(term)) {
        // Keep adjacent title terms together when two pages match the same codes.
        const adjacent = index > 0 && normalizedTitle.includes(' ' + terms[index - 1] + ' ' + term + ' ');
        return total + (adjacent ? 6 : 5);
      }
      // Short codes such as AI, MM and 03 must stand alone.
      if (/^[\p{L}\p{N}]{1,2}$/u.test(term)) return total + (words.has(term) ? 1 : 0);
      if (title.includes(term)) return total + 3;
      if (intent.includes(term)) return total + 1;
      if (description.includes(term)) return total + 1;
      return total;
    }, bonus);
  }

  function sectionFor(url) {
    const path = new URL(url, window.location.origin).pathname;
    if (path.startsWith('/atlas/')) return 'Atlas';
    if (path.startsWith('/scenarios/')) return 'Scenarios';
    if (path.startsWith('/services/')) return 'Practice';
    if (path.startsWith('/labs/')) return 'Labs';
    if (path.startsWith('/blog/')) return 'Journal';
    if (path.startsWith('/research/') || path.startsWith('/radar/') || path.startsWith('/news/')) return 'Research';
    if (path.startsWith('/datasets/')) return 'Datasets';
    if (path.startsWith('/machine/') || path.startsWith('/agent-tools/') || path.startsWith('/agent-skills/') || path.startsWith('/mcp/')) return 'Machine';
    if (path === '/' || path.startsWith('/about/') || path.startsWith('/cv/') || path.startsWith('/certifications/') || path.startsWith('/education/')) return 'Profile';
    return 'Knowledge';
  }

  function renderFilters(items, query) {
    filtersEl.innerHTML = '';
    const counts = items.reduce((map, item) => map.set(item.section, (map.get(item.section) || 0) + 1), new Map());
    const entries = [['All', items.length], ...[...counts.entries()].sort((a, b) => b[1] - a[1] || a[0].localeCompare(b[0]))];
    entries.forEach(([section, count], index) => {
      const button = document.createElement('button');
      button.type = 'button';
      button.textContent = `${section} ${count}`;
      button.setAttribute('aria-pressed', String(index === 0));
      button.addEventListener('click', () => {
        filtersEl.querySelectorAll('button').forEach(control => control.setAttribute('aria-pressed', 'false'));
        button.setAttribute('aria-pressed', 'true');
        render(section === 'All' ? items : items.filter(item => item.section === section), query, section);
      });
      filtersEl.appendChild(button);
    });
    filtersEl.hidden = entries.length <= 2;
  }

  function render(items, query, section = 'All') {
    resultsList.innerHTML = '';
    if (!items.length) {
      statusEl.textContent = `No results for “${query}”. Try another keyword.`;
      filtersEl.hidden = true;
      helpEl.hidden = false;
      return;
    }

    statusEl.textContent = section === 'All'
      ? `Found ${items.length} result${items.length === 1 ? '' : 's'} for “${query}”.`
      : `${items.length} ${section.toLowerCase()} result${items.length === 1 ? '' : 's'} for “${query}”.`;
    items.forEach(item => {
      const li = document.createElement('li');
      li.className = 'search-result';
      const link = document.createElement('a');
      link.href = item.url;
      const meta = document.createElement('span');
      meta.className = 'search-result__meta';
      meta.textContent = item.section;
      const title = document.createElement('strong');
      title.textContent = item.title;
      const desc = document.createElement('p');
      desc.className = 'search-result__description';
      desc.textContent = item.description || '';
      link.dataset.openSameTab = 'true';
      link.append(title, meta);
      if (item.description) link.appendChild(desc);
      li.appendChild(link);
      resultsList.appendChild(li);
    });
  }

  const query = (params.get('q') || '').trim();
  if (queryInput && query) {
    queryInput.value = query;
  }

  const terms = tokenize(query);
  if (!terms.length) {
    return;
  }

  const results = SEARCH_INDEX
    .map(item => ({ item, relevance: score(item, terms) }))
    .filter(result => result.relevance > 0)
    .sort((a, b) => b.relevance - a.relevance || a.item.title.localeCompare(b.item.title))
    .map(result => ({ ...result.item, section: sectionFor(result.item.url) }));
  helpEl.hidden = true;
  renderFilters(results, query);
  render(results, query);
})();
</script>
