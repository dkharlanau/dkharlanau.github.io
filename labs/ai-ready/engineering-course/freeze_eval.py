"""Teaching receipt for a frozen evaluation; no model or independent custodian."""
import argparse
import hashlib
import json
import secrets
import unittest

ARTIFACTS = {"candidate", "configuration", "grader"}


def freeze(artifacts, cases, nonce):
    """Commit exact bytes; caller must retain the receipt before evaluation."""
    if set(artifacts) != ARTIFACTS or any(type(v) is not bytes or not v for v in artifacts.values()):
        raise ValueError("Require candidate, configuration and grader bytes")
    if type(cases) is not bytes or not cases or type(nonce) is not bytes or len(nonce) != 32:
        raise ValueError("Require nonempty case bytes and 32-byte reviewer nonce")
    return {
        "version": 1,
        "artifacts": {k: hashlib.sha256(v).hexdigest() for k, v in sorted(artifacts.items())},
        "cases_commitment": hashlib.sha256(b"course-eval-v1\0" + nonce + cases).hexdigest(),
    }


def verify(retained, artifacts, cases, nonce):
    """Reject drift relative to a separately retained receipt, not a fresh one."""
    if type(retained) is not dict or type(retained.get("version")) is not int:
        raise ValueError("Invalid evaluation receipt version type")
    if freeze(artifacts, cases, nonce) != retained:
        raise ValueError("Frozen evaluation changed")


def fixture():
    # Public placeholders, not an actual candidate, prompt, model or grader.
    return ({"candidate": b"runner-v1", "configuration": b"model=demo;prompt=v1",
             "grader": b"exact-v1"}, b'{"id":"A","expected":"MATCH"}', bytes(32))


def demo():
    artifacts, cases, _ = fixture()
    nonce = secrets.token_bytes(32)
    retained = freeze(artifacts, cases, nonce)
    verify(retained, artifacts, cases, nonce)
    return {"unchanged_verified": True, "blind_holdout_established": False,
            "runtime_observed": False, "receipt": retained}


class Tests(unittest.TestCase):
    def test_unchanged(self):
        a, c, n = fixture()
        verify(freeze(a, c, n), dict(reversed(list(a.items()))), c, n)

    def test_receipt_version_type(self):
        a, c, n = fixture()
        retained = freeze(a, c, n)
        verify(json.loads(json.dumps(retained)), a, c, n)
        for version in (True, 1.0, "1", 2, None):
            with self.subTest(version=version), self.assertRaises(ValueError):
                verify(json.loads(json.dumps({**retained, "version": version})), a, c, n)

    def test_artifact_drift(self):
        a, c, n = fixture()
        retained = freeze(a, c, n)
        for key in ARTIFACTS:
            with self.subTest(key=key), self.assertRaises(ValueError):
                verify(retained, {**a, key: a[key] + b"!"}, c, n)

    def test_case_and_nonce_drift(self):
        a, c, n = fixture()
        retained = freeze(a, c, n)
        for altered, nonce in ((c.replace(b"MATCH", b"WRONG"), n), (c+b"\n", n), (c, b"x"*32)):
            with self.subTest(cases=altered, nonce=nonce), self.assertRaises(ValueError):
                verify(retained, a, altered, nonce)

    def test_reissued_receipt_is_not_proof(self):
        a, c, n = fixture()
        altered = c.replace(b"MATCH", b"WRONG")
        verify(freeze(a, altered, n), a, altered, n)
        self.assertNotEqual(freeze(a, c, n), freeze(a, altered, n))

    def test_invalid_input(self):
        a, c, n = fixture()
        for args in (({}, c, n), ({**a, "extra": b"x"}, c, n), (a, b"", n), (a, c, b"short")):
            with self.subTest(args=args), self.assertRaises(ValueError):
                freeze(*args)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    if parser.parse_args().self_test:
        unittest.main(argv=[__file__], verbosity=2)
    else:
        print(json.dumps(demo(), indent=2))
