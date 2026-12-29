#!/usr/bin/env python3
"""Prepare exact Pages deployment inputs for the IndexNow workflow."""

import argparse
import json
from pathlib import Path
import re
import shutil
import subprocess
import tarfile
import time

NATIVE_PAGES = "dynamic/pages/pages-build-deployment"
PAGES_WORKFLOWS = {NATIVE_PAGES, ".github/workflows/publish-stable-pages.yml"}
RELEASE_ARTIFACT = "indexnow-production-release"


def gh(*args):
    return subprocess.check_output(["gh", *args], text=True)


def api(route):
    return json.loads(gh("api", route))


def wait_for_native(repo, commit):
    """Let the native publisher finish before stable Pages creates its deployment."""
    route = f"repos/{repo}/actions/runs?head_sha={commit}&per_page=100"
    while True:
        runs = api(route)["workflow_runs"]
        if not any(run["path"] == NATIVE_PAGES and run["head_sha"] == commit
                   and run["status"] != "completed" for run in runs):
            return
        print("Waiting for native Pages on the same revision", flush=True)
        time.sleep(10)


def pages_artifact(repo, status, commit, destination, *, stable_only=False):
    match = re.fullmatch(
        rf"https://github\.com/{re.escape(repo)}/actions/runs/(\d+)/job/\d+",
        status["log_url"],
    )
    if match is None:
        raise ValueError("Pages deployment lacks a supported build run URL")
    run_id = match[1]
    run = api(f"repos/{repo}/actions/runs/{run_id}")
    if run["path"] not in PAGES_WORKFLOWS or run["head_branch"] != "main" or run["head_sha"] != commit:
        raise ValueError("Pages artifact source does not match the deployment")
    # Native Pages lacks the structured data added by the stable publisher.
    # Submitting both builds would alternately remove and restore those signals.
    if stable_only and run["path"] == NATIVE_PAGES:
        return None
    artifacts = api(f"repos/{repo}/actions/runs/{run_id}/artifacts")["artifacts"]
    candidates = [a for a in artifacts if a["name"] == "github-pages" and not a["expired"]]
    if len(candidates) != 1:
        raise FileNotFoundError(f"Missing Pages artifact from run {run_id}")
    artifact = candidates[0]
    destination.mkdir(parents=True)
    gh("run", "download", run_id, "--repo", repo, "--name", "github-pages", "--dir", str(destination))
    archive = destination / "artifact.tar"
    with tarfile.open(archive) as tar:
        for member in tar:
            path = destination / member.name
            if not member.isfile() or path.suffix not in {".html", ".xml"}:
                continue
            if destination.resolve() not in path.resolve().parents or path.exists():
                raise ValueError(f"Invalid Pages artifact member: {member.name}")
            path.parent.mkdir(parents=True, exist_ok=True)
            with tar.extractfile(member) as source, path.open("xb") as target:
                shutil.copyfileobj(source, target)
    archive.unlink()
    return {"id": artifact["id"], "run": int(run_id), "digest": artifact.get("digest")}


def deployed(repo, limit=2):
    deployments = api(f"repos/{repo}/deployments?environment=github-pages&ref=main&per_page=12")
    successful = []
    for deployment in deployments:
        statuses = api(f"repos/{repo}/deployments/{deployment['id']}/statuses")
        receipt = next((s for s in statuses if s["state"] == "success"), None)
        if receipt:
            successful.append((deployment, receipt, statuses[0]["state"]))

    # Native and custom Pages jobs can finish in reverse creation order.
    # Only a current success may be submitted. Earlier receipts can serve
    # as the baseline even after GitHub marks their deployments inactive.
    successful.sort(key=lambda row: row[1]["created_at"], reverse=True)
    for index, row in enumerate(successful):
        if row[2] == "success":
            return successful[index:index + limit]
    raise ValueError("No active successful production Pages deployment")


def prepare(repo, event, root):
    root.mkdir(parents=True)
    active, *previous = deployed(repo)
    deployment, status, _ = active
    if "deployment" in event and event["deployment"]["id"] != deployment["id"]:
        return {"state": "superseded", "deployment": event["deployment"]["id"]}
    current = pages_artifact(repo, status, deployment["sha"], root / "current", stable_only=True)
    if current is None:
        return {"state": "native_pages", "deployment": deployment["id"], "commit": deployment["sha"]}
    result = {
        "state": "ready", "commit": deployment["sha"], "deployment": deployment["id"], "artifact": current,
        "baseline": None,
    }
    # Only successful production processing uploads this artifact. Failed
    # deliveries keep the preceding baseline available for the next release.
    history = api(f"repos/{repo}/actions/artifacts?name={RELEASE_ARTIFACT}&per_page=20")["artifacts"]
    production = [a for a in history if a["workflow_run"]["head_branch"] == "main"]
    latest = max(production, key=lambda a: a["created_at"], default=None)
    if latest and latest["expired"]:
        raise ValueError("Previous IndexNow release artifact expired; restore its manifest before retrying")
    if latest:
        run = str(latest["workflow_run"]["id"])
        run_info = api(f"repos/{repo}/actions/runs/{run}")
        if run_info["path"] != ".github/workflows/indexnow.yml" or run_info["event"] not in {"deployment_status", "workflow_dispatch"}:
            raise ValueError("Unexpected source of the production release manifest")
        gh("run", "download", run, "--repo", repo, "--name", RELEASE_ARTIFACT, "--dir", str(root / "previous"))
        result["baseline"] = "accepted_manifest"
    elif previous:
        prior, prior_status, _ = previous[0]
        try:
            artifact = pages_artifact(repo, prior_status, prior["sha"], root / "previous-site")
        except FileNotFoundError:
            result["baseline"] = "initialize"
        else:
            result["baseline"] = "pages_artifact"
            result["prior"] = {"commit": prior["sha"], "deployment": prior["id"], "artifact": artifact}
    else:
        result["baseline"] = "initialize"
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", required=True)
    parser.add_argument("--event", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    event = json.loads(args.event.read_text(encoding="utf-8"))
    try:
        result = prepare(args.repo, event, args.output)
    except (KeyError, ValueError, OSError, subprocess.CalledProcessError) as exc:
        parser.exit(1, f"Unable to prepare Pages release: {exc}\n")
    (args.output / "release.json").write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(f"Pages release state: {result['state']}")


if __name__ == "__main__":
    main()
