from dataclasses import dataclass


@dataclass(frozen=True)
class Review:
    before: str
    after: str
    reason: str
    checked_evidence: bool


def route(review):
    if not review.checked_evidence:
        return "request review"
    return {
        "answer contradicted original evidence": "evaluation candidate",
        "policy changed after draft": "check evidence refresh",
        "approved order exception": "keep with order",
        "wording only": "editorial feedback",
    }.get(review.reason, "request review")


def verify():
    cases = [
        (Review("three days", "five days", "answer contradicted original evidence", True),
         "evaluation candidate"),
        (Review("three days", "five days", "policy changed after draft", True),
         "check evidence refresh"),
        (Review("three days", "five days", "approved order exception", True),
         "keep with order"),
        (Review("three days", "five days", "answer contradicted original evidence", False),
         "request review"),
        (Review("three days", "we hold it for three days", "wording only", True),
         "editorial feedback"),
        (Review("three days", "five days", "not sure", True), "request review"),
    ]
    for review, expected in cases:
        actual = route(review)
        if actual != expected:
            raise SystemExit(f"{review.reason}: expected {expected}, got {actual}")
        print(review.reason, "->", actual)
    print(f"{len(cases)}/{len(cases)} cases passed")


if __name__ == "__main__":
    verify()
