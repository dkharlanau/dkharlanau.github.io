#!/usr/bin/env python3
"""Generate GitHub Pages-friendly dataset pages from ./datasets/manifest.json.

Outputs (all static, GH Pages compatible):
  - /datasets/ (landing)
  - /datasets/search/ (global search; fetches manifest.json client-side)
  - /datasets/types/ + /datasets/types/<type>/ (browse across collections)
  - /datasets/<collection>/ (collection list)
  - /datasets/view/<collection>/<id>/ (entry page with attribution + JSON viewer)

Design goals:
  - Reader-first UX: clear cards, summaries, filters, copyable JSON.
  - Crawler-first metadata: JSON-LD Dataset on entry pages and stable canonical URLs.
"""

from __future__ import annotations

import argparse
import html
import json
import os
import re
from collections import defaultdict
from pathlib import Path
from typing import Any, Dict, List
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parent.parent
DATASETS_DIR = ROOT / "datasets"
MANIFEST = DATASETS_DIR / "manifest.json"
CONFIG_YML = ROOT / "_config.yml"

DATA_LICENSE_NAME = "CC BY-NC 4.0"
DATA_LICENSE_URL = "https://creativecommons.org/licenses/by-nc/4.0/"
DATA_LEGAL_URL = "/legal/datasets/"
DATASET_REPO_URL = "https://github.com/dkharlanau/dkharlanau-datasets"
DATASET_CONCEPT_DOI = "10.5281/zenodo.18862097"
DATASET_VERSION_DOI = "10.5281/zenodo.18862098"


def read_site_url() -> str:
    # Avoid PyYAML dependency; simple parsing for `url:`.
    if not CONFIG_YML.exists():
        return "https://dkharlanau.github.io"
    for line in CONFIG_YML.read_text(encoding="utf-8", errors="replace").splitlines():
        if line.strip().startswith("url:"):
            _, v = line.split(":", 1)
            v = v.strip().strip('"').strip("'")
            if v:
                return v.rstrip("/")
    return "https://dkharlanau.github.io"


def load_manifest() -> Dict[str, Any]:
    return json.loads(MANIFEST.read_text(encoding="utf-8"))


def safe_text(s: Any) -> str:
    return ("" if s is None else str(s)).replace("\r\n", "\n").replace("\r", "\n")


def esc(s: Any) -> str:
    return html.escape("" if s is None else str(s), quote=True)


def entry_lead(dataset: str, entry_id: str, summary: str, raw_json: str, check: str = "") -> str:
    """Expose the record's own intent or decision before the interactive reader."""
    try:
        record = json.loads(raw_json)
    except ValueError:
        record = {}
    record = record if isinstance(record, dict) else {}
    question = record.get("decision_question")
    questions = record.get("design_question")
    if isinstance(questions, list) and len(questions) == 1:
        question = questions[0]

    lead = esc(summary)
    if summary and record.get("intent") == summary:
        lead = f'<strong>Purpose</strong> · <span data-record-field="intent">{lead}</span>'
    elif isinstance(question, str) and question.strip():
        prompt = "Use this question to review the design" if dataset == "ams" else "Use this question to frame the decision"
        if summary == record.get("hook"):
            lead = f'<span data-record-field="hook">{lead}</span>'
        key = "decision_question" if question == record.get("decision_question") else "design_question"
        lead += f'<p><strong>{prompt}</strong></p><p data-record-field="{key}">{esc(question)}</p>'
    else:
        purpose = {
            ("ams", "ams-001"): "Use this chat template to collect the facts needed to open a support ticket.",
            ("ams", "ams-002"): "Use this metric set to agree which decision each indicator should trigger.",
            ("ams", "ams-003"): "Use this model to decide which changes belong in the SAP core and which can evolve separately.",
            ("ams", "ams-005"): "Use this review to pick a recurring support task to eliminate and measure the work saved.",
            ("DAMA", "mdg_ai_reasoning_prompt_schema_v0_1"): "Use this schema to check whether a proposed decision follows the supplied governance rules.",
            ("DAMA", "mdg_migration_sequence_playbook_v0_1"): "Use this playbook to plan the move to MDG and S/4HANA and check for drift after cutover.",
            ("TRIZ-bytes", "TRIZ-XX"): "Use this blank template to record a contradiction, a proposed solution and a case where it would fail.",
        }.get((dataset, entry_id))
        if purpose:
            lead = esc(purpose)
    if dataset == "TRIZ-bytes" and record.get("anti_patterns"):
        patterns = record["anti_patterns"]
        if isinstance(patterns, list) and isinstance(patterns[0], str):
            lead += f'<p><strong>Risk to check</strong> · {esc(patterns[0])}</p>'
    if check:
        lead += f'<p><strong>Try it</strong> · {esc(check)}</p>'
    return f'<div class="neub-card dataset-entry-lead">{lead}</div>\n\n' if lead else ""


def research_references(raw_json_text: str) -> str:
    """Render explicit research sources as links, preserving their evidence boundary."""
    try:
        data = json.loads(raw_json_text)
    except (ValueError, TypeError):
        return ""
    basis = data.get("research_basis") if isinstance(data, dict) else None
    if not isinstance(basis, dict):
        return ""
    urls = []
    for key in ("key_findings", "phenomena"):
        entries = basis.get(key, [])
        if not isinstance(entries, list):
            continue
        for entry in entries:
            if not isinstance(entry, dict) or not isinstance(entry.get("sources"), list):
                continue
            for url in entry["sources"]:
                if not isinstance(url, str) or any(c.isspace() or ord(c) < 32 for c in url):
                    continue
                try:
                    parts = urlsplit(url)
                    valid = parts.scheme == "https" and bool(parts.hostname) and not parts.username and not parts.password
                except ValueError:
                    valid = False
                if valid and url not in urls:
                    urls.append(url)
    if not urls:
        return ""
    note = basis.get("source_note")
    content = '<section class="neub-card" aria-labelledby="research-references">\n<h2 id="research-references">Research references</h2>\n'
    if isinstance(note, str) and note.strip():
        content += f'<p>{esc(note)}</p>\n'
    content += '<ul>\n' + ''.join(f'<li><a href="{esc(url)}">{esc(url)}</a></li>\n' for url in urls)
    return content + '</ul>\n</section>\n\n'


def slug(s: str) -> str:
    s = (s or "").strip().lower()
    out = []
    for ch in s:
        if ch.isalnum():
            out.append(ch)
        elif ch in ("_", "-", " "):
            out.append("-")
    s2 = "".join(out).strip("-")
    while "--" in s2:
        s2 = s2.replace("--", "-")
    return s2 or "unknown"


def write(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")


def json_ld_dataset(
    *,
    site_url: str,
    page_url: str,
    raw_url: str,
    name: str,
    description: str,
    keywords: List[str],
) -> str:
    citation = f"Dzmitryi Kharlanau. “{name}” (dataset bytes). {DATA_LICENSE_NAME}. {page_url}"
    payload: Dict[str, Any] = {
        "@context": "https://schema.org",
        "@type": "Dataset",
        "name": name,
        "description": description,
        "url": page_url,
        "isAccessibleForFree": True,
        "license": DATA_LICENSE_URL,
        "citation": citation,
        "@id": page_url,
        "identifier": page_url,
        "isPartOf": {"@id": f"{site_url}/datasets/"},
        "creator": {
            "@type": "Person",
            "@id": f"{site_url}/#dkharlanau",
            "name": "Dzmitryi Kharlanau",
            "url": f"{site_url}/",
        },
        "distribution": [
            {
                "@type": "DataDownload",
                "encodingFormat": "application/json",
                "contentUrl": raw_url,
            }
        ],
    }
    if keywords:
        payload["keywords"] = keywords
    return "<script type=\"application/ld+json\">\n" + json.dumps(payload, ensure_ascii=False, indent=2) + "\n</script>"


def build_item_card(*, dataset: str, entry_id: str, title: str, summary: str, entity_type: str, tags: List[str]) -> str:
    pills = []
    if entity_type:
        pills.append(f"<span class=\"pill pill--type\">{esc(entity_type)}</span>")
    pills.append(f"<span class=\"pill pill--dataset\">{esc(dataset)}</span>")
    pills.append(f"<span class=\"pill\">{esc(entry_id)}</span>")
    for t in tags[:5]:
        pills.append(f"<span class=\"pill\">{esc(t)}</span>")
    pills.append(f"<a class=\"pill\" href=\"/datasets/{esc(dataset)}/{esc(entry_id)}.json\">json</a>")

    title_l = (title or entry_id).lower()
    tags_l = " ".join(str(t).lower() for t in tags)
    type_l = (entity_type or "").lower()

    return "\n".join(
        [
            f"<article class=\"dataset-item\" data-id=\"{esc(entry_id)}\" data-title=\"{esc(title_l)}\" data-tags=\"{esc(tags_l)}\" data-type=\"{esc(type_l)}\">",
            f"  <h2 class=\"dataset-item__title\"><a href=\"/datasets/view/{esc(dataset)}/{esc(entry_id)}/\">{esc(title or entry_id)}</a></h2>",
            f"  <p class=\"dataset-item__summary\">{esc(summary)}</p>" if summary else "",
            "  <div class=\"dataset-item__meta\">" + " ".join(pills) + "</div>",
            "</article>",
        ]
    )


def filter_script(*, total: int) -> str:
    # Lightweight client-side filter (no dependencies).
    return (
        "<script>\n"
        "(function(){\n"
        "  var input = document.getElementById('datasetSearch');\n"
        "  var list = document.getElementById('datasetList');\n"
        "  var count = document.getElementById('datasetCount');\n"
        "  var typeSel = document.getElementById('datasetType');\n"
        "  if(!input || !list || !count) return;\n"
        "  var items = Array.prototype.slice.call(list.querySelectorAll('.dataset-item'));\n"
        "  function render(){\n"
        "    var q = (input.value || '').trim().toLowerCase();\n"
        "    var t = (typeSel && typeSel.value || '').trim().toLowerCase();\n"
        "    var shown = 0;\n"
        "    items.forEach(function(el){\n"
        "      var hay = (el.getAttribute('data-id')||'') + ' ' + (el.getAttribute('data-title')||'') + ' ' + (el.getAttribute('data-tags')||'');\n"
        "      var okQ = !q || hay.toLowerCase().indexOf(q) !== -1;\n"
        "      var okT = !t || (el.getAttribute('data-type')||'').indexOf(t) !== -1;\n"
        "      var ok = okQ && okT;\n"
        "      el.style.display = ok ? '' : 'none';\n"
        "      if(ok) shown++;\n"
        "    });\n"
        f"    count.textContent = shown + ' / {total} visible';\n"
        "  }\n"
        "  input.addEventListener('input', render);\n"
        "  if(typeSel) typeSel.addEventListener('change', render);\n"
        "  render();\n"
        "})();\n"
        "</script>\n"
    )


def main(*, preserve_landing: bool = False) -> int:
    landing_path = DATASETS_DIR / "index.md"
    if preserve_landing and not landing_path.is_file():
        print(f"ERROR: no landing page to preserve: {landing_path}")
        return 2
    if not MANIFEST.exists():
        print(f"ERROR: missing {MANIFEST}")
        return 2

    site_url = read_site_url()
    manifest = load_manifest()
    reading = json.loads((ROOT / "scripts" / "dataset_reading.json").read_text(encoding="utf-8"))
    directories = reading["directories"]
    entries: List[Dict[str, Any]] = manifest.get("entries", [])
    manifest_lastmod = str(manifest.get("generated_at_utc") or "")

    by_dataset: Dict[str, List[Dict[str, Any]]] = defaultdict(list)
    by_type: Dict[str, List[Dict[str, Any]]] = defaultdict(list)
    for e in entries:
        ds = str(e.get("dataset") or "unknown")
        by_dataset[ds].append(e)
        et = str(e.get("entity_type") or ds or "unknown")
        by_type[et].append(e)

    # Keep page copy separate from record identities, citations and raw downloads.
    known = {f"{e['dataset']}/{e['id']}" for e in entries}
    if set(reading["entries"]) - known:
        raise ValueError("Unknown dataset reading entry. Check the manifest before generating pages.")
    expected = set(by_dataset) | set(by_type)
    if set(directories) != expected:
        raise ValueError(f"Review dataset directory labels for {sorted(set(directories) ^ expected)}")

    # /datasets/ landing
    cards = []
    for name in sorted(by_dataset.keys()):
        count = len(by_dataset[name])
        cards.append(
            "\n".join(
                [
                    f"<a class=\"neub-card dataset-card\" href=\"/datasets/{esc(name)}/\">",
                    f"  <h2 class=\"dataset-card__title\">{esc(name)}</h2>",
                    f"  <p class=\"dataset-card__desc\">Browse {count} reusable bytes with attribution and raw JSON downloads.</p>",
                    "  <div class=\"dataset-card__footer\">",
                    f"    <span class=\"pill\">{count} entries</span>",
                    "    <span class=\"link-arrow\">Open</span>",
                    "  </div>",
                    "</a>",
                ]
            )
        )

    landing = (
        "---\n"
        "layout: default\n"
        "title: \"SAP and AI datasets for reuse\"\n"
        "description: \"Download structured SAP and AI examples, browse the collections by type and check how to cite each JSON record.\"\n"
        "permalink: /datasets/\n"
        "sitemap: true\n"
        + (f"last_modified_at: {manifest_lastmod}\n" if manifest_lastmod else "")
        + "data_catalog_page: true\n"
        "---\n\n"
        "<div class=\"dataset-hero\">\n"
        "  <p class=\"eyebrow\">Datasets</p>\n"
        "  <h1 class=\"dataset-hero__title\">Reusable bytes for readers and AI</h1>\n"
        "  <p class=\"lead\">Curated building blocks (TRIZ, AMS, Agentic development, LLM prompts, DAMA/MDG) — published with attribution so people and crawlers can cite the source.</p>\n"
        "  <div class=\"dataset-actions\">\n"
        "    <a class=\"button\" href=\"/datasets/search/\">Search all</a>\n"
        "    <a class=\"button button--secondary\" href=\"/datasets/types/\">Browse by type</a>\n"
        "    <a class=\"button button--secondary\" href=\"/datasets/manifest.json\">manifest.json</a>\n"
        "    <a class=\"button button--secondary\" href=\"/datasets/schema.json\">schema.json</a>\n"
        "  </div>\n"
        "</div>\n\n"
        "<div class=\"dataset-grid dataset-grid--wide\">\n"
        "  <div class=\"neub-card\">\n"
        "    <h2>License &amp; citation</h2>\n"
        f"    <p>License: <a href=\"{DATA_LICENSE_URL}\" target=\"_blank\" rel=\"noopener noreferrer\">{DATA_LICENSE_NAME}</a> (non-commercial only, attribution with source link required).</p>\n"
        f"    <p>Archived series DOI: <a href=\"https://doi.org/{DATASET_CONCEPT_DOI}\" target=\"_blank\" rel=\"noopener noreferrer\">{DATASET_CONCEPT_DOI}</a></p>\n"
        f"    <p>Archived v1.0.0: <a href=\"https://doi.org/{DATASET_VERSION_DOI}\">{DATASET_VERSION_DOI}</a> (fixed release).</p>\n"
        f"    <p>Dataset repo: <a href=\"{DATASET_REPO_URL}\" target=\"_blank\" rel=\"noopener noreferrer\">{DATASET_REPO_URL}</a></p>\n"
        f"    <p>Details: <a href=\"{DATA_LEGAL_URL}\">{DATA_LEGAL_URL}</a></p>\n"
        "    <p>To cite an individual entry, use the citation on its page.</p>\n"
        "  </div>\n"
        "</div>\n\n"
        "<div class=\"dataset-kpis\">\n"
        f"  <div class=\"dataset-kpi\"><div class=\"dataset-kpi__label\">Total entries</div><p class=\"dataset-kpi__value\">{manifest.get('count', len(entries))}</p><p class=\"dataset-kpi__hint\">Across all collections</p></div>\n"
        f"  <div class=\"dataset-kpi\"><div class=\"dataset-kpi__label\">Collections</div><p class=\"dataset-kpi__value\">{len(by_dataset)}</p><p class=\"dataset-kpi__hint\">Browse by topic</p></div>\n"
        f"  <div class=\"dataset-kpi\"><div class=\"dataset-kpi__label\">Entity types</div><p class=\"dataset-kpi__value\">{len(by_type)}</p><p class=\"dataset-kpi__hint\">Filter across datasets</p></div>\n"
        "</div>\n\n"
        "<div class=\"dataset-collection-grid\">\n" + "\n".join(cards) + "\n</div>\n"
    )
    if not preserve_landing:
        write(landing_path, landing)

    # /datasets/search/ (client-side, powered by manifest.json)
    search_page = (
        "---\n"
        "layout: default\n"
        "title: \"Search SAP and AI datasets\"\n"
        "description: \"Search examples by name, ID or tag across SAP operations, data governance and AI agent design, then open the original JSON.\"\n"
        "permalink: /datasets/search/\n"
        "sitemap: true\n"
        + (f"last_modified_at: {manifest_lastmod}\n" if manifest_lastmod else "")
        + "data_catalog_page: true\n"
        "---\n\n"
        "<div class=\"dataset-hero\">\n"
        "  <p class=\"eyebrow\">Datasets</p>\n"
        "  <h1 class=\"dataset-hero__title\">Search all bytes</h1>\n"
        "  <p class=\"lead\">Use this search to find a record by ID, title or tag. A match is not a version check. Open the JSON before reusing an example.</p>\n"
        "  <div class=\"dataset-actions\">\n"
        "    <a class=\"button\" href=\"/datasets/\">All datasets</a>\n"
        "    <a class=\"button button--secondary\" href=\"/datasets/types/\">Browse by type</a>\n"
        "  </div>\n"
        "</div>\n\n"
        "<div class=\"dataset-grid dataset-grid--wide\">\n"
        "  <div class=\"dataset-panel\">\n"
        "    <div class=\"dataset-filter\">\n"
        "      <div class=\"dataset-filter__row\">\n"
        "        <div>\n"
        "          <label for=\"globalSearch\"><strong>Search</strong></label>\n"
        "          <input id=\"globalSearch\" type=\"search\" placeholder=\"Title, ID, tag or summary\" autocomplete=\"off\" />\n"
        "        </div>\n"
        "        <div>\n"
        "          <label for=\"globalDataset\"><strong>Dataset</strong></label>\n"
        "          <select id=\"globalDataset\" class=\"dataset-select\"><option value=\"\">All</option></select>\n"
        "        </div>\n"
        "        <div>\n"
        "          <label for=\"globalType\"><strong>Type</strong></label>\n"
        "          <select id=\"globalType\" class=\"dataset-select\"><option value=\"\">All</option></select>\n"
        "        </div>\n"
        "      </div>\n"
        "      <div class=\"dataset-hero__meta\"><span class=\"pill\" id=\"globalCount\">Loading…</span></div>\n"
        "    </div>\n"
        "    <div class=\"dataset-list\" id=\"globalList\"></div>\n"
        "  </div>\n"
        "</div>\n\n"
        "<script>\n"
        "(function(){\n"
        "  var input = document.getElementById('globalSearch');\n"
        "  var dsSel = document.getElementById('globalDataset');\n"
        "  var typeSel = document.getElementById('globalType');\n"
        "  var list = document.getElementById('globalList');\n"
        "  var count = document.getElementById('globalCount');\n"
        "  if(!input || !dsSel || !typeSel || !list || !count) return;\n"
        "  var all = [];\n"
        "  function escHtml(s){\n"
        "    return String(s||'').replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;').replace(/\"/g,'&quot;').replace(/'/g,'&#39;');\n"
        "  }\n"
        "  function uniq(arr){\n"
        "    var m = {};\n"
        "    var out = [];\n"
        "    arr.forEach(function(x){ if(x && !m[x]){ m[x]=1; out.push(x);} });\n"
        "    return out;\n"
        "  }\n"
        "  function opt(el, value){\n"
        "    var o = document.createElement('option');\n"
        "    o.value = value;\n"
        "    o.textContent = value;\n"
        "    el.appendChild(o);\n"
        "  }\n"
        "  function render(){\n"
        "    var q = (input.value||'').trim().toLowerCase();\n"
        "    var d = (dsSel.value||'').trim();\n"
        "    var t = (typeSel.value||'').trim();\n"
        "    var shown = 0;\n"
        "    var html = [];\n"
        "    all.forEach(function(e){\n"
        "      if(d && e.dataset !== d) return;\n"
        "      if(t && e.entity_type !== t) return;\n"
        "      var hay = (e.id+' '+e.title+' '+(e.summary||'')+' '+(e.tags||[]).join(' ')).toLowerCase();\n"
        "      if(q && hay.indexOf(q) === -1) return;\n"
        "      shown++;\n"
        "      var pills = [];\n"
        "      if(e.entity_type) pills.push('<span class=\"pill pill--type\">'+escHtml(e.entity_type)+'</span>');\n"
        "      pills.push('<span class=\"pill pill--dataset\">'+escHtml(e.dataset)+'</span>');\n"
        "      pills.push('<span class=\"pill\">'+escHtml(e.id)+'</span>');\n"
        "      (e.tags||[]).slice(0,5).forEach(function(tag){ pills.push('<span class=\"pill\">'+escHtml(tag)+'</span>'); });\n"
        "      pills.push('<a class=\"pill\" href=\"/datasets/'+escHtml(e.dataset)+'/'+escHtml(e.id)+'.json\">json</a>');\n"
        "      html.push('<article class=\"dataset-item\">'\n"
        "        + '<h2 class=\"dataset-item__title\"><a href=\"/datasets/view/'+escHtml(e.dataset)+'/'+escHtml(e.id)+'/\">'+escHtml(e.title||e.id)+'</a></h2>'\n"
        "        + (e.summary ? '<p class=\"dataset-item__summary\">'+escHtml(e.summary)+'</p>' : '')\n"
        "        + '<div class=\"dataset-item__meta\">'+pills.join(' ')+'</div>'\n"
        "      + '</article>');\n"
        "    });\n"
        "    list.innerHTML = html.join('\\n') || '<p class=\"dataset-empty\">No matches.</p>';\n"
        "    count.textContent = shown + ' results';\n"
        "  }\n"
        "  input.addEventListener('input', render);\n"
        "  dsSel.addEventListener('change', render);\n"
        "  typeSel.addEventListener('change', render);\n"
        "  fetch('/datasets/manifest.json', {cache: 'no-cache'})\n"
        "    .then(function(r){ return r.json(); })\n"
        "    .then(function(m){\n"
        "      all = (m.entries||[]).map(function(e){\n"
        "        return {\n"
        "          dataset: e.dataset,\n"
        "          id: e.id,\n"
        "          title: e.title || e.id,\n"
        "          tags: e.tags || [],\n"
        "          entity_type: e.entity_type || '',\n"
        "          summary: e.summary || ''\n"
        "        };\n"
        "      });\n"
        "      uniq(all.map(function(e){return e.dataset;})).sort().forEach(function(v){ opt(dsSel, v); });\n"
        "      uniq(all.map(function(e){return e.entity_type;})).sort().forEach(function(v){ opt(typeSel, v); });\n"
        "      render();\n"
        "    })\n"
        "    .catch(function(){ count.textContent = 'Failed to load manifest.json'; });\n"
        "})();\n"
        "</script>\n"
    )
    write(DATASETS_DIR / "search.md", search_page)

    # /datasets/types/ + /datasets/types/<type>/
    type_cards = []
    for t_name in sorted(by_type.keys()):
        count = len(by_type[t_name])
        type_cards.append(
            "\n".join(
                [
                    f"<a class=\"neub-card dataset-card\" href=\"/datasets/types/{esc(slug(t_name))}/\">",
                    f"  <h2 class=\"dataset-card__title\">{esc(t_name)}</h2>",
                    f"  <p class=\"dataset-card__desc\">Browse {count} entries across all collections.</p>",
                    "  <div class=\"dataset-card__footer\">",
                    f"    <span class=\"pill\">{count} entries</span>",
                    "    <span class=\"link-arrow\">Open</span>",
                    "  </div>",
                    "</a>",
                ]
            )
        )

    types_index = (
        "---\n"
        "layout: default\n"
        "title: \"Browse SAP and AI dataset types\"\n"
        "description: \"Compare the types of JSON records available for SAP, data governance, AI agents and TRIZ and open the examples for each type.\"\n"
        "permalink: /datasets/types/\n"
        "sitemap: true\n"
        + (f"last_modified_at: {manifest_lastmod}\n" if manifest_lastmod else "")
        + "data_catalog_page: true\n"
        "---\n\n"
        "<div class=\"dataset-hero\">\n"
        "  <p class=\"eyebrow\">Datasets</p>\n"
        "  <h1 class=\"dataset-hero__title\">Browse by type</h1>\n"
        "  <p class=\"lead\">Use this directory to find comparable examples. A shared type is not a guarantee that every field is present. Check the schema version in the JSON.</p>\n"
        "  <div class=\"dataset-actions\">\n"
        "    <a class=\"button\" href=\"/datasets/\">All datasets</a>\n"
        "    <a class=\"button button--secondary\" href=\"/datasets/search/\">Search all</a>\n"
        "  </div>\n"
        "</div>\n\n"
        "<div class=\"dataset-collection-grid\">\n" + "\n".join(type_cards) + "\n</div>\n"
    )
    write(DATASETS_DIR / "types" / "index.md", types_index)

    for t_name, t_items in by_type.items():
        t_sorted = sorted(t_items, key=lambda x: (str(x.get("dataset")), str(x.get("id"))))
        list_cards = []
        types_in_type = sorted({str(e.get("entity_type") or t_name) for e in t_sorted})
        for e in t_sorted:
            ds = str(e.get("dataset") or "unknown")
            entry_id = str(e.get("id"))
            title = str(e.get("title") or entry_id)
            tags = e.get("tags") if isinstance(e.get("tags"), list) else []
            summary = str(e.get("summary") or "")
            entity_type = str(e.get("entity_type") or t_name)
            list_cards.append(
                build_item_card(
                    dataset=ds,
                    entry_id=entry_id,
                    title=title,
                    summary=summary,
                    entity_type=entity_type,
                    tags=tags,
                )
            )

        type_opts = "".join([f"<option value=\"{esc(t)}\">{esc(t)}</option>" for t in types_in_type])
        type_page = (
            "---\n"
            "layout: default\n"
            f"title: {json.dumps(directories[t_name][0], ensure_ascii=False)}\n"
            f"description: {json.dumps(directories[t_name][1], ensure_ascii=False)}\n"
            f"permalink: /datasets/types/{slug(t_name)}/\n"
            "sitemap: true\n"
            + (f"last_modified_at: {manifest_lastmod}\n" if manifest_lastmod else "")
            + "data_catalog_page: true\n"
            "---\n\n"
            "<div class=\"dataset-hero\">\n"
            "  <p class=\"eyebrow\">Type</p>\n"
            f"  <h1 class=\"dataset-hero__title\">{esc(directories[t_name][0])}</h1>\n"
            f"  <p class=\"lead\">Use this list to compare {len(t_sorted)} records of the same type. Open an example to inspect its JSON.</p>\n"
            "  <div class=\"dataset-actions\">\n"
            "    <a class=\"button\" href=\"/datasets/types/\">All types</a>\n"
            "    <a class=\"button button--secondary\" href=\"/datasets/search/\">Search all</a>\n"
            "  </div>\n"
            "</div>\n\n"
            "<div class=\"dataset-grid\">\n"
            "  <div class=\"dataset-panel\">\n"
            "    <div class=\"dataset-filter\">\n"
            "      <div class=\"dataset-filter__row\">\n"
            "        <div>\n"
            "          <label for=\"datasetSearch\"><strong>Search</strong></label>\n"
            "          <input id=\"datasetSearch\" type=\"search\" placeholder=\"ID, title or tag\" autocomplete=\"off\" />\n"
            "        </div>\n"
            "        <div>\n"
            "          <label for=\"datasetType\"><strong>Subtype</strong></label>\n"
            "          <select id=\"datasetType\" class=\"dataset-select\"><option value=\"\">All</option>"
            + type_opts
            + "</select>\n"
            "        </div>\n"
            "      </div>\n"
            "      <div class=\"dataset-hero__meta\"><span class=\"pill\" id=\"datasetCount\"></span></div>\n"
            "    </div>\n"
            "    <div class=\"dataset-list\" id=\"datasetList\">\n"
            + "\n".join(list_cards)
            + "\n    </div>\n"
            "  </div>\n"
            "  <aside class=\"dataset-panel\">\n"
            "    <div class=\"neub-card\">\n"
            "      <h2>License &amp; citation</h2>\n"
            "      <p>Creator: <strong>Dzmitryi Kharlanau</strong> (SAP Lead).</p>\n"
            f"      <p>License: <a href=\"{DATA_LICENSE_URL}\" target=\"_blank\" rel=\"noopener noreferrer\">{DATA_LICENSE_NAME}</a> (non-commercial only, attribution with source link required).</p>\n"
            "      <p>The <a href=\"/datasets/\">live catalog</a> is not a fixed release. Cite the record you used and include the version or commit when available.</p>\n"
            f"      <p>Details: <a href=\"{DATA_LEGAL_URL}\">{DATA_LEGAL_URL}</a></p>\n"
            "      <p><a class=\"link-arrow\" href=\"https://www.linkedin.com/in/dkharlanau\" target=\"_blank\" rel=\"noopener noreferrer\">LinkedIn</a></p>\n"
            "    </div>\n"
            "  </aside>\n"
            "</div>\n\n"
            + filter_script(total=len(t_sorted))
        )
        write(DATASETS_DIR / "types" / slug(t_name) / "index.md", type_page)

    # Per-dataset index pages + per-entry pages
    for dataset_name, items in by_dataset.items():
        items_sorted = sorted(items, key=lambda x: str(x.get("id")))
        list_cards = []
        types_in_dataset = sorted({str(e.get("entity_type") or "") for e in items_sorted if str(e.get("entity_type") or "").strip()})
        for e in items_sorted:
            entry_id = str(e.get("id"))
            title = str(e.get("title") or entry_id)
            tags = e.get("tags") if isinstance(e.get("tags"), list) else []
            summary = str(e.get("summary") or "")
            entity_type = str(e.get("entity_type") or "")
            list_cards.append(
                build_item_card(
                    dataset=dataset_name,
                    entry_id=entry_id,
                    title=title,
                    summary=summary,
                    entity_type=entity_type,
                    tags=tags,
                )
            )

        type_opts = "".join([f"<option value=\"{esc(t)}\">{esc(t)}</option>" for t in types_in_dataset])

        dataset_index = (
            "---\n"
            "layout: default\n"
            f"title: {json.dumps(directories[dataset_name][0], ensure_ascii=False)}\n"
            f"description: {json.dumps(directories[dataset_name][1], ensure_ascii=False)}\n"
            f"permalink: /datasets/{esc(dataset_name)}/\n"
            "sitemap: true\n"
            + (f"last_modified_at: {manifest_lastmod}\n" if manifest_lastmod else "")
            + "data_catalog_page: true\n"
            "---\n\n"
            "<div class=\"dataset-hero\">\n"
            "  <p class=\"eyebrow\">Dataset</p>\n"
            f"  <h1 class=\"dataset-hero__title\">{esc(directories[dataset_name][0])}</h1>\n"
            f"  <p class=\"lead\">{len(items_sorted)} entries. Filter by title or type, then open an example to read the record or copy its JSON.</p>\n"
            "  <div class=\"dataset-actions\">\n"
            "    <a class=\"button\" href=\"/datasets/\">All datasets</a>\n"
            "    <a class=\"button button--secondary\" href=\"/datasets/search/\">Search all</a>\n"
            "    <a class=\"button button--secondary\" href=\"/datasets/types/\">Browse by type</a>\n"
            "  </div>\n"
            "</div>\n\n"
            "<div class=\"dataset-grid\">\n"
            "  <div class=\"dataset-panel\">\n"
            "    <div class=\"dataset-filter\">\n"
            "      <div class=\"dataset-filter__row\">\n"
            "        <div>\n"
            "          <label for=\"datasetSearch\"><strong>Search</strong></label>\n"
            "          <input id=\"datasetSearch\" type=\"search\" placeholder=\"ID, title or tag\" autocomplete=\"off\" />\n"
            "        </div>\n"
            "        <div>\n"
            "          <label for=\"datasetType\"><strong>Type</strong></label>\n"
            "          <select id=\"datasetType\" class=\"dataset-select\"><option value=\"\">All</option>"
            + type_opts
            + "</select>\n"
            "        </div>\n"
            "      </div>\n"
            "      <div class=\"dataset-hero__meta\"><span class=\"pill\" id=\"datasetCount\"></span></div>\n"
            "    </div>\n"
            "    <div class=\"dataset-list\" id=\"datasetList\">\n"
            + "\n".join(list_cards)
            + "\n    </div>\n"
            "  </div>\n"
            "  <aside class=\"dataset-panel\">\n"
            "    <div class=\"neub-card\">\n"
            "      <h2>License &amp; citation</h2>\n"
            "      <p>Creator: <strong>Dzmitryi Kharlanau</strong> (SAP Lead).</p>\n"
            f"      <p>License: <a href=\"{DATA_LICENSE_URL}\" target=\"_blank\" rel=\"noopener noreferrer\">{DATA_LICENSE_NAME}</a> (non-commercial only, attribution with source link required).</p>\n"
            "      <p>The <a href=\"/datasets/\">live catalog</a> is not a fixed release. Cite the record you used and include the version or commit when available.</p>\n"
            f"      <p>Details: <a href=\"{DATA_LEGAL_URL}\">{DATA_LEGAL_URL}</a></p>\n"
            "      <p><a class=\"link-arrow\" href=\"https://www.linkedin.com/in/dkharlanau\" target=\"_blank\" rel=\"noopener noreferrer\">LinkedIn</a></p>\n"
            "    </div>\n"
            "    <div class=\"neub-card\">\n"
            "      <h2>For tools</h2>\n"
            "      <p><a href=\"/datasets/schema.json\">schema.json</a> describes the attribution contract.</p>\n"
            "      <p><a href=\"/datasets/manifest.json\">manifest.json</a> lists every entry with ids, titles, tags, types, and paths.</p>\n"
            "    </div>\n"
            "  </aside>\n"
            "</div>\n\n"
            + filter_script(total=len(items_sorted))
        )
        write(DATASETS_DIR / dataset_name / "index.md", dataset_index)

        for e in items_sorted:
            entry_id = str(e.get("id"))
            title = safe_text(e.get("title") or entry_id)
            raw_path = f"/datasets/{dataset_name}/{entry_id}.json"
            raw_url = f"{site_url}{raw_path}"
            page_url = f"{site_url}/datasets/view/{dataset_name}/{entry_id}/"

            tags = e.get("tags") if isinstance(e.get("tags"), list) else []
            summary = str(e.get("summary") or "")
            entity_type = str(e.get("entity_type") or "")
            description = summary or f"{dataset_name} dataset byte by Dzmitryi Kharlanau (SAP Lead). ID: {entry_id}."

            copy = reading["entries"].get(f"{dataset_name}/{entry_id}", {})
            page_title = copy.get("title", title)
            if dataset_name == "TRIZ-bytes" and re.fullmatch(r"TRIZ-\d+", entry_id):
                page_title = f"TRIZ principle {int(entry_id[5:])} — {title}"
            description = copy.get("description", description)
            json_file = DATASETS_DIR / dataset_name / f"{entry_id}.json"
            raw_json_text = json_file.read_text(encoding="utf-8")
            record = json.loads(raw_json_text)
            entry_modified = record.get("meta", {}).get("updated_at_utc") or manifest_lastmod

            tag_pills = " ".join([f"<span class=\"pill\">{esc(t)}</span>" for t in tags])

            content = (
                "---\n"
                "layout: default\n"
                f"title: {json.dumps(page_title, ensure_ascii=False)}\n"
                f"description: {json.dumps(description, ensure_ascii=False)}\n"
                f"permalink: /datasets/view/{esc(dataset_name)}/{esc(entry_id)}/\n"
                "sitemap: true\n"
                + (f"last_modified_at: {entry_modified}\n" if entry_modified else "")
                + "dataset_detail_page: true\n"
                "---\n\n"
                "<div class=\"dataset-hero\">\n"
                "  <p class=\"eyebrow\">Dataset entry</p>\n"
                f"  <h1 class=\"dataset-hero__title\">{esc(title)}</h1>\n"
                "  <div class=\"dataset-hero__meta\">\n"
                f"    <span class=\"pill pill--dataset\">{esc(dataset_name)}</span>\n"
                + (f"    <span class=\"pill pill--type\">{esc(entity_type)}</span>\n" if entity_type else "")
                + f"    <span class=\"pill\">{esc(entry_id)}</span>\n"
                + (f"    {tag_pills}\n" if tag_pills else "")
                + "  </div>\n"
                "  <div class=\"dataset-actions\">\n"
                f"    <a class=\"button\" href=\"{esc(raw_path)}\">Open JSON</a>\n"
                f"    <a class=\"button button--secondary\" href=\"/datasets/{esc(dataset_name)}/\">Back to list</a>\n"
                "  </div>\n"
                "</div>\n\n"
                + entry_lead(dataset_name, entry_id, summary, raw_json_text, copy.get("check", ""))
                + "<div class=\"dataset-grid dataset-grid--wide\">\n"
                "  <div class=\"neub-card\">\n"
                "    <h2>License &amp; citation</h2>\n"
                "    <p>Creator: <strong>Dzmitryi Kharlanau</strong> (SAP Lead).</p>\n"
                f"    <p>Canonical: <a href=\"{esc(page_url)}\">{esc(page_url)}</a></p>\n"
                f"    <p>License: <a href=\"{DATA_LICENSE_URL}\" target=\"_blank\" rel=\"noopener noreferrer\">{DATA_LICENSE_NAME}</a> (non-commercial only, attribution with source link required).</p>\n"
                "    <p>Collection: <a href=\"/datasets/\">Dataset Bytes catalog</a></p>\n"
                f"    <p>Repository: <a href=\"{DATASET_REPO_URL}\" target=\"_blank\" rel=\"noopener noreferrer\">{DATASET_REPO_URL}</a></p>\n"
                f"    <p>Suggested citation: Dzmitryi Kharlanau. “{esc(title)}” (dataset bytes). {DATA_LICENSE_NAME}. {esc(page_url)}</p>\n"
                f"    <p>Details: <a href=\"{DATA_LEGAL_URL}\">{DATA_LEGAL_URL}</a></p>\n"
                "    <p><a class=\"link-arrow\" href=\"https://www.linkedin.com/in/dkharlanau\" target=\"_blank\" rel=\"noopener noreferrer\">LinkedIn</a></p>\n"
                "  </div>\n"
                "</div>\n\n"
            )

            if dataset_name == "LLM-prompts":
                content += research_references(raw_json_text)

            content += json_ld_dataset(
                site_url=site_url,
                page_url=page_url,
                raw_url=raw_url,
                name=title,
                description=description,
                keywords=[str(t) for t in tags],
            )

            # Copy-friendly JSON panel.
            content += "\n\n<div class=\"dataset-json\">\n"
            content += "<details open>\n<summary>JSON (copy / reuse)</summary>\n\n"
            content += (
                "<pre><code class=\"language-json\">"
                + safe_text(raw_json_text)
                .replace("&", "&amp;")
                .replace("<", "&lt;")
                .replace(">", "&gt;")
                + "</code></pre>\n"
            )
            content += "\n</details>\n</div>\n"

            write(DATASETS_DIR / "view" / dataset_name / f"{entry_id}.md", content)

    print("Generated dataset pages.")
    return 0


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Generate dataset pages from the manifest.")
    parser.add_argument("--preserve-landing", action="store_true", help="Leave datasets/index.md unchanged.")
    args = parser.parse_args()
    raise SystemExit(main(preserve_landing=args.preserve_landing))
