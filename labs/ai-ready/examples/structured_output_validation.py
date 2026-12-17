"""Read-only exercise: validate an AI proposal against a trusted request.

Run with no arguments for the sample inputs. To try your own, pass --proposal.
The --project argument stands in for context confirmed by the application.
"""
import argparse
import json

REQUIRED = {"category", "priority", "project_id", "summary"}
CATEGORIES = {"bug", "question", "request"}
PRIORITIES = {"low", "medium", "high"}
KNOWN_PROJECTS = {"alpha", "beta"}
MAX_SUMMARY = 240


def unique_fields(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("duplicate field")
        result[key] = value
    return result


def reject_nonfinite(_):
    raise ValueError("non-finite number")


def validate(raw, confirmed_project):
    try:
        payload = json.loads(
            raw, object_pairs_hook=unique_fields, parse_constant=reject_nonfinite
        )
    except (ValueError, RecursionError):
        return "reject", "invalid_json"
    if not isinstance(payload, dict):
        return "reject", "expected_object"
    if set(payload) != REQUIRED:
        return "reject", "unexpected_fields"
    if any(not isinstance(payload[key], str) for key in REQUIRED):
        return "reject", "expected_text"
    if payload["category"] not in CATEGORIES or payload["priority"] not in PRIORITIES:
        return "reject", "unknown_label"
    summary = payload["summary"]
    if not summary.strip() or len(summary) > MAX_SUMMARY:
        return "reject", "invalid_summary"
    if confirmed_project not in KNOWN_PROJECTS:
        return "reject", "unconfirmed_context"
    if payload["project_id"] not in KNOWN_PROJECTS:
        return "reject", "unknown_project"
    if payload["project_id"] != confirmed_project:
        return "reject", "different_project"
    return "preview", "confirmed_project"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project", default="alpha")
    parser.add_argument("--proposal", help="JSON proposal to check; omit to run the examples")
    args = parser.parse_args()
    if args.proposal is not None:
        status, reason = validate(args.proposal, args.project)
        print(f"{status}: {reason}")
        return 0 if status == "preview" else 1

    base = {"category": "bug", "priority": "high", "project_id": "alpha", "summary": "Login fails"}
    for label, changes in (
        ("confirmed project", {}),
        ("known but different project", {"project_id": "beta"}),
        ("unexpected type", {"priority": []}),
    ):
        status, reason = validate(json.dumps(base | changes), args.project)
        print(f"{label}: {status} ({reason})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
