"""Change one assumption at a time. Standard library, synthetic observations only."""
import argparse
import re
from collections import Counter

from receiving import CASES, POLICY, check_note, run


def retrieve(query, slots):
    # The area and version are trusted metadata in this tiny catalogue.
    rule, limit, owner = POLICY["WAIT_QA"]
    items = [
        ("Q1", "dock", False, "Count the tray once a receipt exists."),
        (rule + "a", "dock", True, limit),
        (rule + "b", "dock", True, owner),
        ("Q3", "other", True, "Tray T6 must go to a different line."),
    ]
    def words(value):
        return set(re.findall("[a-z0-9]+", value.lower()))

    terms = words(query)
    scored = [(len(terms.intersection(words(text))), key, text)
              for key, area, active, text in items if area == "dock" and active]
    ranked = sorted(scored, key=lambda item: (-item[0], item[1]))
    return [(key, text) for score, key, text in ranked[:slots] if score > 0]


def search(query="tray T6 count quality"):
    for slots in (1, 2):
        context = retrieve(query, slots)
        print("Slots", slots, context)
        print("Both clauses present", {key for key, _ in context} == {"Q2a", "Q2b"})


def replay():
    # A log of attempted deliveries, not inventory postings.
    events = [("S6", "T6", 20), ("S6", "T6", 20), ("S6", "T6", 12)]
    seen = {}
    for key, tray, units in events:
        if key not in seen:
            seen[key] = (tray, units)
            print("FIRST", key, seen[key])
        elif seen[key] == (tray, units):
            print("DUPLICATE", key)
        else:
            print("CONFLICT", key, "send to review")
    print("Distinct scan IDs", len(seen))


def compare():
    # A deliberately flawed shortcut equates a matching receipt with clearance.
    counts = Counter()
    for scene in CASES:
        result = run(scene)
        proposal = {k: result[k] for k in ("case", "action", "rule")}
        if len(result["reads"]) == 2:
            proposal.update(action="REFER", rule="P1")
        status = check_note(result, proposal)
        counts[status] += 1
        print(scene.name, "proposed", proposal["action"], "required", scene.expected, status)
    print(dict(counts))


# Two versions of the same incident. Only the chosen observations reach the planner.
INCIDENTS = {
    "A": {"device": "S6 sent. No reply.", "ledger": "Active receipt R62 for S6, T6, 20 units.",
          "queue": "No pending message for S6."},
    "B": {"device": "S6 saved. No send recorded.", "ledger": "No matching row in this view.",
          "queue": "S6 still queued on the device."},
}


def investigate(incident, propose):
    """The planner sees only prior observations. The harness controls the reads."""
    observations = {}
    for _ in range(2):
        tool = propose(dict(observations))
        if tool == "stop":
            break
        if tool not in INCIDENTS[incident] or tool in observations:
            return "BLOCKED", observations
        observations[tool] = INCIDENTS[incident][tool]
        if observations.get("ledger", "").startswith("Active receipt"):
            return "POSTED", observations
        if (observations.get("queue") == "S6 still queued on the device."
                and observations.get("device") == "S6 saved. No send recorded."):
            return "CHECK_SYNC", observations
    return "UNRESOLVED", observations


def play(incident):
    print("Tray T6 has no confirmation on screen. Investigate scan S6 in at most two reads.")

    def ask(observations):
        print("Observed:", observations)
        return input("Choose device, ledger, queue or stop: ").strip().lower()

    outcome, observations = investigate(incident, ask)
    print("Observed:", observations)
    print("Stop:", outcome)


if __name__ == "__main__":
    tasks = {"search": search, "replay": replay, "compare": compare}
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("experiment", choices=[*tasks, "investigate"])
    parser.add_argument("--incident", choices=INCIDENTS, default="A")
    parser.add_argument("--query", default="tray T6 count quality")
    args = parser.parse_args()
    if args.experiment == "investigate":
        play(args.incident)
    elif args.experiment == "search":
        search(args.query)
    else:
        tasks[args.experiment]()
