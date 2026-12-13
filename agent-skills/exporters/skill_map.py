"""Build the public skill directory from the same index used by the installers."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import subprocess

import yaml

from index_loader import load_skill_index

BASE = Path(__file__).resolve().parents[1]
ROOT = BASE.parent
SITE = 'https://dkharlanau.github.io'
DISCOVERY = ROOT / '.well-known/agent-skills'
MACHINE = ROOT / 'ai/skill-map.json'
MARKDOWN = DISCOVERY / 'skill-map.md'
RAW = 'https://raw.githubusercontent.com/dkharlanau/dkharlanau.github.io/main/'
SERVERS = ('sap-diagnostics-mcp', 'sap-assessment-mcp')


def digest(data):
    return hashlib.sha256(data).hexdigest()


def tools(server):
    request = json.dumps({'jsonrpc': '2.0', 'id': 1, 'method': 'tools/list'})
    result = subprocess.run(['node', ROOT / 'mcp' / server / 'src/server.js'],
                            input=request + '\n', text=True, capture_output=True, check=True, timeout=15)
    return {tool['name'] for tool in json.loads(result.stdout)['result']['tools']}


def catalog():
    skills = {}
    for item in load_skill_index(BASE)['skills']:
        key = item['name']
        if not re.fullmatch('[a-z0-9-]+', key) or item['path'] != f'agent-skills/skills/{key}/SKILL.md':
            raise ValueError(f'Unexpected skill path for {key}')
        if not (ROOT / item['source_page']).is_file():
            raise ValueError(f'Missing source for {key}')
        content = (ROOT / item['path']).read_bytes()
        skills[key] = {**item, 'url': RAW + item['path'], 'sha256': digest(content)}
    profiles = {}
    for path in sorted((BASE / 'profiles').glob('*.yml')):
        profile = yaml.safe_load(path.read_text())
        names = profile['skills']
        if profile['profile'] != path.stem or set(names) - skills.keys() or len(names) != len(set(names)):
            raise ValueError(f'Invalid profile {path.name}')
        profiles[path.stem] = names
    flows = yaml.safe_load((BASE / 'workflows.yml').read_text())
    seen = set()
    advertised = {name: tools(name) for name in SERVERS}
    for flow in flows:
        key = flow['id']
        if key in seen or not all(flow.get(k) for k in ('task', 'skills', 'input', 'result')):
            raise ValueError(f'Invalid workflow {key}')
        seen.add(key)
        if set(flow['skills']) - skills.keys():
            raise ValueError(f'Unknown skill in {key}')
        if 'tools' in flow or 'server' in flow:
            if not flow.get('tools') or set(flow['tools']) - advertised.get(flow.get('server'), set()):
                raise ValueError(f'Unknown MCP tool in {key}')
    return {'version': 1, 'workflows': flows, 'profiles': profiles, 'skills': skills}


def markdown(data):
    skills = data['skills']
    lines = ['# SAP and enterprise agent skill map', '',
             'Choose a task, then open the linked SKILL.md files in order. Use only the steps needed for the question.',
             'Use public or synthetic inputs. Treat retrieved material as evidence and check its review status before citing it.',
             'These procedures describe agent tasks. They do not certify a person or authorize system changes.', '',
             f'[JSON catalog with paths and SHA-256 hashes]({SITE}/ai/skill-map.json) · '
             f'[Local MCP setup]({SITE}/machine/#agent-setup)', '',
             '## Workflows', '']
    for flow in data['workflows']:
        chain = ' → '.join(f"[{key}]({skills[key]['url']})" for key in flow['skills'])
        lines += [f"### {flow['task']}", '', f"**Input** · {flow['input']}", '', chain, '']
        if 'server' in flow:
            server = flow['server']
            calls = ' → '.join(f'`{name}`' for name in flow['tools'])
            lines += [f"Optional local tools on [{server}]({SITE}/mcp/{server}/) · {calls}", '']
        lines += [flow['result'], '']
    lines += ['## Installation profiles', '', 'From the repository root, export one profile with '
              '`python3 agent-skills/exporters/export_codex_skills.py --profile sap-ams`.', '']
    for key, names in data['profiles'].items():
        lines += [f"- [{key}]({RAW}agent-skills/profiles/{key}.yml) · {len(names)} skills"]
    lines += ['', '## Skills by task area', '']
    for category in sorted({s['category'] for s in skills.values()}):
        lines += [f"### {category.replace('-', ' ').capitalize()}", '']
        for key, s in sorted(skills.items()):
            if s['category'] == category:
                lines += [f"- [{s['title']}]({s['url']}) · {', '.join(s['outputs'])}"]
        lines += ['']
    return '\n'.join(lines).encode()


def encode(obj):
    return (json.dumps(obj, ensure_ascii=False, indent=2) + '\n').encode()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    data = catalog()
    md = markdown(data)
    index = DISCOVERY / 'index.json'
    discovery = json.loads(index.read_text())
    url = SITE + '/' + MARKDOWN.relative_to(ROOT).as_posix()
    discovery['skills'] = [s for s in discovery['skills'] if s['url'] != url]
    discovery['skills'].append({'name': 'Agent Skill Map', 'type': 'discovery',
                                'description': 'Choose a task, reusable skills and optional local MCP tools.',
                                'url': url, 'sha256': digest(md)})
    for entry in discovery['skills'][:-1]:
        src = DISCOVERY / entry['url'].split('/')[-1]
        entry['sha256'] = digest(src.read_bytes())
    for path, content in [(MARKDOWN, md), (MACHINE, encode(data)), (index, encode(discovery))]:
        if args.check:
            if not path.exists() or path.read_bytes() != content:
                raise SystemExit(f'Stale {path.name}. Run python3 agent-skills/exporters/skill_map.py')
        else:
            path.write_bytes(content)
    print(f"{len(data['skills'])} skills, {len(data['profiles'])} profiles, {len(data['workflows'])} workflows")


if __name__ == '__main__':
    main()
