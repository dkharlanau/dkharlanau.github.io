from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def test_google_search_workflow_uses_quota_safe_trigger_policies():
    text = (ROOT / ".github/workflows/google-search.yml").read_text(encoding="utf-8")
    assert 'echo "max=120"' in text
    assert 'echo "max=100"' in text
    assert 'echo "max=60"' in text
    assert 'echo "cooldown=6"' in text
    assert "--require-credentials" in text
    assert "--inspection-mode" in text
    assert "--min-inspection-interval-hours" in text


def test_google_search_workflow_runs_after_search_infrastructure_changes():
    text = (ROOT / ".github/workflows/google-search.yml").read_text(encoding="utf-8")
    assert "push:" in text
    assert 'branches:\n      - main' in text
    assert '"scripts/indexation_recovery_queue.py"' in text
    assert '"config/indexation-recovery.json"' in text
    assert "search infrastructure change validation" in text


def test_google_search_workflow_fails_closed_without_credentials():
    text = (ROOT / ".github/workflows/google-search.yml").read_text(encoding="utf-8")
    assert "GOOGLE_SEARCH_CONSOLE_SERVICE_ACCOUNT is not configured" in text
    assert 'echo "configured=false"' not in text
    assert "Production indexing checks cannot run" in text


def test_google_search_workflow_builds_indexation_recovery_queue():
    text = (ROOT / ".github/workflows/google-search.yml").read_text(encoding="utf-8")
    assert "Build indexation recovery queue" in text
    assert "scripts/indexation_recovery_queue.py" in text
    assert "config/indexation-recovery.json" in text
    assert "indexation-recovery.md" in text


def test_indexnow_waits_for_a_successful_pages_deployment():
    text = (ROOT / ".github/workflows/indexnow.yml").read_text(encoding="utf-8")
    assert "deployment_status:" in text
    assert "workflow_run:" not in text
    assert "github.event.deployment_status.state == 'success'" in text
    assert "github.event.deployment.environment == 'github-pages'" in text
    assert "github.event.deployment.ref == 'main'" in text
    assert "scripts/indexnow_pages.py" in text
    assert '--pages-release "$RUNNER_TEMP/indexnow-pages"' in text
    assert "Real IndexNow submission" in text


def test_indexnow_reports_no_changes_without_claiming_network_submission():
    text = (ROOT / ".github/workflows/indexnow.yml").read_text(encoding="utf-8")
    assert "Summarize IndexNow result" in text
    assert "data['submitted']" in text
    assert "data['http_status']" in text
    assert "data['status']" in text
    assert "--from-git-diff" not in text


def test_ci_publishes_built_site_for_search_workflows():
    text = (ROOT / ".github/workflows/ci.yml").read_text(encoding="utf-8")
    assert "Upload built site for downstream search workflows" in text
    assert "name: ci-built-site" in text
    assert "path: _site/" in text


def test_google_search_workflow_monitors_fixed_article_set():
    import json
    from pathlib import Path

    root = Path(__file__).resolve().parents[1]
    config = json.loads((root / "config/google-search-monitor-urls.json").read_text(encoding="utf-8"))
    urls = config["urls"]
    assert len(urls) == len(set(urls)) == 30
    assert all(url.startswith("https://dkharlanau.github.io/") for url in urls)
    assert any("/atlas/concepts/point-to-point-vs-middleware-vs-event-bus/" in url for url in urls)
    assert any("/labs/ai-ready/video-lessons/agentic-sdlc-governance/" in url for url in urls)
    assert any("/labs/ai-ready/video-lessons/evidence-backed-ai-prs/" in url for url in urls)
    assert any("/labs/business-ai/" in url for url in urls)
    assert any("/labs/solution-architecture-bytes/" in url for url in urls)
    workflow = (root / ".github/workflows/google-search.yml").read_text(encoding="utf-8")
    assert "--monitor-urls-file config/google-search-monitor-urls.json" in workflow
    assert 'echo "max=120"' in workflow


def test_ci_checks_committed_knowledge_metadata_before_materializing():
    text = (ROOT / ".github/workflows/ci.yml").read_text(encoding="utf-8")
    check = text.index("- name: Check committed knowledge metadata")
    materialize = text.index("- name: Materialize deterministic repository state for validation")
    assert check < materialize
    assert "python3 scripts/knowledge_publication_loop.py --check" in text[check:materialize]


def test_ai_search_trust_runs_when_ci_metadata_gate_changes():
    text = (ROOT / ".github/workflows/ai-search-trust.yml").read_text(encoding="utf-8")
    assert "- '.github/workflows/ci.yml'" in text
