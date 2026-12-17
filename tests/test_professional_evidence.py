"""Keep the public author graph tied to dated credentials and reviewed writing."""
from datetime import date
from pathlib import Path
import yaml

ROOT = Path(__file__).resolve().parents[1]


def data(name):
    return yaml.safe_load((ROOT / "_data" / f"{name}.yml").read_text(encoding="utf-8"))


def test_public_evidence_register():
    identity = data("identity")
    topics = identity["expertise_topics"]
    evidence = data("professional_evidence")
    areas = evidence["areas"]
    assert areas and len({area["id"] for area in areas}) == len(areas)
    assert {key for area in areas for key in area["articles"]} == set(topics)
    assert set(topics) <= set(data("knowledge_entities")["entities"])
    projects = data("enterprise_engineering_toolkit")["tools"]
    credentials = data("certifications")["items"]
    resume = data("resume")["schema"]["hasCredential"]
    checked = date.fromisoformat(evidence["checked_on"])
    for area in areas:
        assert area["question"].endswith("?") and area["approach"] and area["articles"]
        if "tool" in area:
            project, = [t for t in projects if t["id"] == area["tool"]]
            assert project["source_url"] == "https://github.com/" + project["repo"]
            assert area["example"].startswith(("/tree/", "/blob/")) and area["example_label"]
        if "credential" in area:
            badge, = [c for c in credentials if c.get("key") == area["credential"]]
            record, = [c for c in resume if c["url"] == badge["url"]]
            assert record["name"] == badge["name"]
            assert record["recognizedBy"]["name"] == badge["authority"]
            assert record["credentialCategory"] == "certification"
            assert badge["issued_on"][:7] == badge["issued"]
            assert badge["expires_on"][:7] == badge["expires"]
            assert date.fromisoformat(badge["issued_on"]) <= checked < date.fromisoformat(badge["expires_on"])
