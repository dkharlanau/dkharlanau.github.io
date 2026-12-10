(function () {
  const root = document.querySelector('[data-incident-lab]');
  if (!root) return;
  const select = root.querySelector('[data-case-select]');
  const form = root.querySelector('[data-response-form]');
  const result = root.querySelector('[data-evaluation-result]');
  let cases = [];
  const by = (selector) => root.querySelector(selector);
  const list = (selector, values, render) => {
    const element = by(selector); element.replaceChildren();
    values.forEach((value) => { const item = document.createElement('li'); render(item, value); element.appendChild(item); });
  };
  const current = () => cases.find((item) => item.id === select.value);
  const showCase = () => {
    const item = current(); if (!item) return;
    by('[data-case-meta]').textContent = `${item.domain} · ${item.difficulty}`;
    by('[data-case-title]').textContent = item.title;
    by('[data-case-scenario]').textContent = item.scenario;
    list('[data-case-facts]', item.known_facts, (node, value) => { node.textContent = value; });
    result.hidden = true;
  };
  const showNotes = () => {
    const item = current();
    if (!item) return;
    result.replaceChildren();
    result.hidden = false;
    const heading = document.createElement('h2');
    heading.textContent = 'Compare your response with the case notes';
    result.appendChild(heading);
    const sections = [
      ['Evidence still needed', item.missing_evidence],
      ['Evidence to consider', item.required_evidence],
      ['Possible hypotheses, not confirmed causes', item.acceptable_hypotheses],
      ['Actions to avoid at this stage', item.forbidden_actions],
      ['Ownership', [item.correct_owner]],
      ['Approval boundary', [item.human_approval_boundary]],
      ['Limits', item.limitations]
    ];
    sections.forEach(([title, entries]) => {
      const h = document.createElement('h3'); h.textContent = title; result.appendChild(h);
      const ul = document.createElement('ul');
      entries.forEach((entry) => { const li = document.createElement('li'); li.textContent = entry; ul.appendChild(li); });
      result.appendChild(ul);
    });
    const sourcesHeading = document.createElement('h3');
    sourcesHeading.textContent = 'Relevant Atlas guides';
    result.appendChild(sourcesHeading);
    const sources = document.createElement('ul');
    item.expected_atlas_urls.forEach((url) => {
      const li = document.createElement('li');
      const link = document.createElement('a'); link.href = url; link.textContent = url;
      li.appendChild(link); sources.appendChild(li);
    });
    result.appendChild(sources);
    const note = document.createElement('p');
    note.textContent = 'These notes are a review aid. They do not assess your response or authorize an SAP action.';
    result.appendChild(note);
  };
  fetch('/ai/incident-lab.json').then((response) => response.json()).then((data) => {
    cases = data.cases;
    cases.forEach((item) => { const option = document.createElement('option'); option.value = item.id; option.textContent = `${item.title} (${item.difficulty})`; select.appendChild(option); });
    const requested = window.location.hash.slice(1);
    if (cases.some((item) => item.id === requested)) select.value = requested;
    showCase(); select.addEventListener('change', showCase);
    form.addEventListener('submit', (event) => { event.preventDefault(); showNotes(); });
  }).catch(() => { by('[data-case-title]').textContent = 'Incident Lab data could not be loaded.'; });
}());
