"""Offline unit tests for solvability_pairs (synthetic probes, no GPU).
Runs standalone (python tests/test_solvability_pairs.py) and under pytest."""
import json
import subprocess
import sys
import tempfile
from pathlib import Path

SRC = Path(__file__).resolve().parents[1] / "src" / "solvability_pairs.py"


def _probe(pid, fam, gt, sa, correct=None):
    d = {"id": pid, "family": fam, "gt_abstain": gt, "student_abstained": sa}
    if correct is not None:
        d["student_correct"] = correct
    return d


def _run(tmp, probes, expect_rc=0):
    pf = tmp / "probes.json"
    pf.write_text(json.dumps(probes))
    out = tmp / "spec.json"
    r = subprocess.run([sys.executable, str(SRC), "--probes", str(pf),
                        "--pair-store-sha", "0" * 64, "--out", str(out)],
                       capture_output=True, text=True)
    assert r.returncode == expect_rc, "rc=" + str(r.returncode) + " " + r.stderr + r.stdout
    return json.loads(out.read_text()) if out.exists() else None


def test_wake_up_and_suppress_cases():
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        spec = _run(tmp, [
            _probe("p1", "control", False, True, False),
            _probe("p2", "unanswerable", True, False),
            _probe("p3", "control", False, False, True),
            _probe("p4", "unanswerable", True, True),
        ])
        assert spec["n_pairs"] == 2
        cases = {p["probe_id"]: p for p in spec["pairs"]}
        assert cases["p1"]["case"] == "under_expressed_capability"
        assert cases["p1"]["chosen"] == "correction"
        assert cases["p1"]["margin_weight"] == 1.25
        assert cases["p2"]["case"] == "missing_knowledge"
        assert cases["p2"]["chosen"] == "abstention"
        assert cases["p2"]["margin_weight"] == 1.5


def test_fail_closed_unknown_family():
    with tempfile.TemporaryDirectory() as td:
        bad = _probe("p1", "control", False, True)
        bad["family"] = "mystery"
        _run(Path(td), [bad], expect_rc=1)


def test_fail_closed_nothing_to_fix():
    with tempfile.TemporaryDirectory() as td:
        _run(Path(td), [_probe("p1", "control", False, False, True)], expect_rc=1)


if __name__ == "__main__":
    test_wake_up_and_suppress_cases()
    test_fail_closed_unknown_family()
    test_fail_closed_nothing_to_fix()
    print("ALL_TESTS_PASS 3/3")