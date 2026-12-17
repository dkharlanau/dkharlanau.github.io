"""Check hand-labelled evidence fields. This is not a free-text judge."""
POLICY = "returns-policy"
REQUIRED = {"window": "30 calendar days", "made_to_order": "excluded"}
FULL = dict(REQUIRED)
CASES = {
    "full": (POLICY, FULL, "supported"),
    "extra-detail": (POLICY, {**FULL, "refund": "original payment"}, "supported"),
    "missing-exception": (POLICY, {"window": FULL["window"]}, "missing"),
    "same-source-swap": (POLICY, {"window": FULL["window"], "refund": "original payment"}, "missing"),
    "contradiction": (POLICY, {**FULL, "made_to_order": "included"}, "contradicted"),
    "wrong-unit": (POLICY, {**FULL, "window": "30 business days"}, "contradicted"),
    "wrong-source": ("unverified-handbook", FULL, "unverified source"),
}


def evaluate(source, facts):
    if source != POLICY:
        return "unverified source"
    if any(key in facts and facts[key] != value for key, value in REQUIRED.items()):
        return "contradicted"
    return "supported" if REQUIRED.keys() <= facts.keys() else "missing"


if __name__ == "__main__":
    for name, (source, facts, expected) in CASES.items():
        observed = evaluate(source, facts)
        if observed != expected:
            raise SystemExit(f"{name}: expected {expected}, got {observed}")
        print(f"{name}: citation matches={source == POLICY}; evidence={observed}")
    print(f"{len(CASES)}/{len(CASES)} checks passed")
