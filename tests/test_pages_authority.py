from pathlib import Path
import yaml

def test_single_pages_authority():
    p=Path(__file__).resolve().parents[1]/'.github/workflows/publish-stable-pages.yml'
    w=yaml.safe_load(p.read_text())
    assert w[True]['workflow_dispatch'] is None
    assert w[True]['push']=={'branches':['main']}
    assert w[True]['pull_request']['paths']==['.github/workflows/publish-stable-pages.yml','tests/test_pages_authority.py']
    build=w['jobs']['build']
    assert build['if']=="github.ref == 'refs/heads/main' || github.event_name == 'pull_request'"
    assert build['permissions']=={'contents':'read','pages':'read'}
    s=build['steps']
    names=[i['name'] for i in s]
    def step(n): return s[names.index(n)]
    assert names.index('Materialize deterministic repository state') < names.index('Generate DAMA pages') < names.index('Build with Jekyll')
    assert names.index('Complete search metadata and build Decision Desk passages') < names.index('Validate the actual release artifact') < names.index('Upload Pages artifact')
    assert 'git rev-parse HEAD' in step('Validate the actual release artifact')['run']
    assert 'check_links.py' in step('Validate the actual release artifact')['run']
    assert 'check_seo.py' in step('Validate the actual release artifact')['run']
    assert 'check_sitemap_policy.py' in step('Validate the actual release artifact')['run']
    assert 'check_indexing_policy.py' in step('Validate the actual release artifact')['run']
    assert not any('git push' in i.get('run','') or 'git rebase' in i.get('run','') for i in s)
    assert w['jobs']['deploy']['needs']=='build'
    assert w['jobs']['deploy']['if']=="github.ref == 'refs/heads/main' && github.event_name != 'pull_request'"
    assert "github.event.pull_request.number" in w['concurrency']['group']
    assert step('Preserve a small preview sitemap receipt')['with']['retention-days']==1
    assert step('Preserve a small preview sitemap receipt')['if']=="github.event_name == 'pull_request'"
    assert step('Upload Pages artifact')['if']=="github.event_name != 'pull_request'"
    assert w['jobs']['deploy']['permissions']=={'pages':'write','id-token':'write','contents':'read'}
    assert step('Upload Pages artifact')['with']['include-hidden-files']
