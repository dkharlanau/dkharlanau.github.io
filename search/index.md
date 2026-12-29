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
agent_connection: true
---

<section class="search-canvas">
  <header class="search-canvas__intro">
    <h1>Search the library</h1>
    <p>Search by topic or ask a question. For selected decisions, you’ll see a passage from the original article and a question to take back to your team.</p>
  </header>

  <form class="search-canvas__form" role="search" method="get" action="/search/">
    <label class="visually-hidden" for="search-query">Search articles, guides and tools</label>
    <input type="search" id="search-query" name="q" placeholder="Topic or question" maxlength="240" required />
    <button type="submit">Search</button>
  </form>
  <noscript><p>Site search needs JavaScript. The links below work without it.</p></noscript>

  <section class="search-passage" id="search-passage" aria-labelledby="passage-heading" hidden>
    <h2 id="passage-heading">From the library</h2>
    <figure>
      <blockquote id="passage-text"></blockquote>
      <figcaption><a id="passage-source" data-open-same-tab="true"></a></figcaption>
    </figure>
    <a id="passage-exercise" hidden>Try the decision exercise →</a>
    <p class="search-passage__check"><strong>Check in your case</strong> <span id="passage-check"></span></p>
    <details class="agent-connection__prompt">
      <summary>Cite this passage</summary>
      <p id="passage-citation"></p>
      <button type="button" class="btn btn--secondary" data-copy-target="passage-citation" data-copy-status="citation-status" data-copy-success="Citation copied with its section link.">Copy citation</button>
      <a id="passage-ris" download="kharlanau.ris">Download RIS</a>
      <p id="citation-status" role="status"></p>
    </details>
    <details class="agent-connection__prompt">
      <summary>Use this passage with an AI assistant</summary>
      <pre id="passage-prompt"></pre>
      <button type="button" class="btn btn--secondary" data-copy-target="passage-prompt" data-copy-status="passage-status">Copy prompt and source</button>
      <p id="passage-status" class="agent-connection__status" role="status"></p>
    </details>
  </section>

  <div class="search-canvas__result-area">
    <p id="search-status" class="search-canvas__status" role="status"></p>
    <div id="search-filters" class="search-canvas__filters" role="group" aria-label="Filter search results" hidden></div>
    <ul id="search-results" class="search-result-list"></ul>
    <button type="button" class="btn btn--secondary" id="search-more" hidden>Show more results</button>
    <div id="search-help" class="search-canvas__help">
      <h2>Try a decision question</h2>
      <p><a href="/decisions/">Browse all decision exercises</a></p>
      <nav class="search-canvas__questions" aria-label="Decision questions">
        {% for decision in site.data.decision_passages limit:3 %}
        <a href="{{ decision.path }}#{{ decision.anchor }}" data-open-same-tab="true">{{ decision.question | escape }}</a>
        {% endfor %}
      </nav>
      <details>
        <summary>More decision questions</summary>
        <nav class="search-canvas__questions" aria-label="More decision questions">
          {% for decision in site.data.decision_passages offset:3 %}
          <a href="{{ decision.path }}#{{ decision.anchor }}" data-open-same-tab="true">{{ decision.question | escape }}</a>
          {% endfor %}
        </nav>
      </details>
      <h2>Browse by topic</h2>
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
      <a href="/frameworks/">Decision frameworks</a>
      <a href="/services/">Practice</a>
    </nav>
  </section>
</section>

<script type="module">
  const params = new URLSearchParams(window.location.search);
  const queryInput = document.getElementById('search-query');
  const resultsList = document.getElementById('search-results');
  const statusEl = document.getElementById('search-status');
  const filtersEl = document.getElementById('search-filters');
  const helpEl = document.getElementById('search-help');

  {% assign first_entry = true %}
  {% assign empty_tags = '' | split: ',' %}
  {% capture search_data %}[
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
            {% assign search_date = doc.date | default: doc.published %}
            {% if collection.label == 'glossary' and doc.last_modified_at %}
              {% comment %}An undated glossary document inherits the build time in Jekyll. Use its recorded revision for search.{% endcomment %}
              {% assign search_date = doc.last_modified_at %}
            {% endif %}
            "date": "{{ search_date | date_to_xmlschema }}"
          }
        {% endif %}
      {% endfor %}
    {% endunless %}
  {% endfor %}
  ]{% endcapture %}
  const SEARCH_INDEX = {{ search_data | normalize_whitespace | replace: '<', '\u003c' }};

  function tokenize(value) {
    // Drop question scaffolding without splitting compound identifiers like S/4.
    const words = value.toLowerCase().match(/[\p{L}\p{N}]+(?:[/-][\p{L}\p{N}]+)*/gu) || [];
    const filler = new Set('a an and are be can could did do does for from how i in is it my of on or our should the to we what when where which who why will with would you'.split(' '));
    return [...new Set(words.filter(word => words.length === 1 || !filler.has(word)))];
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
    filtersEl.replaceChildren();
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
    resultsList.replaceChildren();
    if (passage && !items.length) {
      statusEl.classList.add('visually-hidden');
      statusEl.textContent = 'Found one passage from ' + passage.title;
      return;
    }
    if (!items.length) {
      statusEl.textContent = `No results for “${query}”. Try another keyword.`;
      filtersEl.hidden = true;
      helpEl.hidden = false;
      return;
    }

    const label = section === 'All' ? '' : section.toLowerCase() + ' ';
    const suffix = passage ? 'related to this passage' : `for “${query}”`;
    statusEl.textContent = `${items.length} ${label}result${items.length === 1 ? '' : 's'} ${suffix}`;
    const batch = 12;
    let shown = 0;
    const more = document.getElementById('search-more');
    function appendResults() {
      const start = shown;
      for (const item of items.slice(start, start + batch)) {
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
        shown++;
      }
      more.hidden = shown === items.length;
      if (start) {
        resultsList.children[start].querySelector('a').focus();
        statusEl.textContent = 'Showing ' + shown + ' of ' + items.length + ' results.';
      }
    }
    more.onclick = appendResults;
    appendResults();
  }

  const query = (params.get('q') || '').trim().slice(0, 240);
  let passage = null;
  // Without scripting each sample question opens the cited section directly.
  for (const link of helpEl.querySelectorAll('.search-canvas__questions a')) {
    link.href = '/search/?' + new URLSearchParams({ q: link.textContent.trim() });
  }
  if (query) {
    queryInput.value = query;
    helpEl.hidden = true;
    const terms = tokenize(query);
    statusEl.textContent = 'Searching…';
    const passageData = terms.length >= 2 ? findPassage(query) : null;
    const ranked = SEARCH_INDEX
      .map(item => ({ item, relevance: score(item, terms) }))
      .filter(result => result.relevance > 0)
      .sort((a, b) => b.relevance - a.relevance || a.item.title.localeCompare(b.item.title));
    let results = ranked.map(({ item }) => ({ ...item, section: sectionFor(item.url) }));
    const found = await passageData;
    if (found) {
      const { match, item, href, prompt, matchPassage } = found;
      passage = match;
      document.getElementById('search-passage').hidden = false;
      document.getElementById('passage-text').textContent = match.excerpt;
      const link = document.getElementById('passage-source');
      link.textContent = match.title;
      link.href = href;
      if (/^[a-z][a-z0-9-]*$/.test(match.exercise?.id || '')) {
        const exercise = document.getElementById('passage-exercise');
        exercise.href = '/decisions/#' + match.exercise.id;
        exercise.hidden = false;
      }
      const title = match.title.replace(/\s+/g, ' ').trim();
      const original = new URL(href, 'https://dkharlanau.github.io').href;
      document.getElementById('passage-citation').textContent =
        'Dzmitryi Kharlanau. “' + title + '.” ' + original;
      const record = ['TY  - ELEC', 'AU  - Kharlanau, Dzmitryi', 'TI  - ' + title,
        'UR  - ' + original, 'ER  - ', ''].join('\r\n');
      document.getElementById('passage-ris').href =
        'data:application/x-research-info-systems;charset=utf-8,' + encodeURIComponent(record);
      document.getElementById('passage-check').textContent = match.check;
      document.getElementById('passage-prompt').textContent = prompt;
      // Keep the source in the citation and list other matches below it.
      results = results.filter(result => result.url !== item.url);
      if (/^(who|what|when|where|why|how|should|can|does)\b|\?$/i.test(query)) {
        results = results.filter(result =>
          matchPassage([match], [result.title, result.intent, result.description].join(' ')));
      }
    }
    renderFilters(results, query);
    render(results, query);
  }

  async function findPassage(query) {
    try {
      const [{ matchPassage, readingPrompt }, response] = await Promise.all([
        import('/mcp/sap-diagnostics-mcp/src/decision-search.mjs'),
        fetch('/ai/rag/decisions.json', { signal: AbortSignal.timeout(2000) })
      ]);
      if (!response.ok) return null;
      const match = matchPassage((await response.json()).entries, query);
      if (!match) return null;
      const source = new URL(match.url);
      const item = SEARCH_INDEX.find(candidate => candidate.url === source.pathname);
      if (!item || source.origin !== 'https://dkharlanau.github.io') return null;
      return { match, item, href: source.pathname + source.hash, prompt: readingPrompt(match), matchPassage };
    } catch {
      // The optional index can be unavailable. Keep regular site search working.
      return null;
    }
  }
</script>
