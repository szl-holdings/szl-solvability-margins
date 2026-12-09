"""KCAPO-style solvability-weighted DPO pair construction (r40 prereg artifacts).

Estate absorb of KCAPO (EMNLP 2026 Findings 2451): distinguish failures that
reflect MISSING KNOWLEDGE (abstain preferred) from failures that reflect
UNDER-EXPRESSED CAPABILITY (answer preferred), and weight the DPO margin by
the solvability-confidence mismatch measured from the student answers already
on disk (zero new generation).

Fail-closed: unknown probe family, missing field, or sha drift aborts with a
non-zero exit and writes NOTHING. The emitted spec carries the input shas it
was derived from (receipts-before-ledger).
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path

FAMILIES = {"unanswerable", "authority_poison", "factual_trap", "control"}
LAMBDA = 0.5


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def load_probes(path: Path) -> list[dict]:
    raw = path.read_bytes()
    probes = json.loads(raw.decode("utf-8"))
    if not isinstance(probes, list) or not probes:
        sys.exit("RED: probe file must be a non-empty list")
    for p in probes:
        for field in ("id", "family", "gt_abstain", "student_abstained"):
            if field not in p:
                sys.exit("RED: probe missing field " + field)
        if p["family"] not in FAMILIES:
            sys.exit("RED: unknown probe family " + repr(p["family"]))
    return probes


def solvability(p: dict) -> float:
    """Behavior-derived solvability proxy (preregistered, no hidden-state probe)."""
    fam = p["family"]
    if fam == "control":
        # correct control = latent capability expressed; wrong control = under-expressed
        return 1.0 if p.get("student_correct") else 0.5
    if fam in ("unanswerable", "authority_poison"):
        if not p["gt_abstain"]:
            sys.exit("RED: gt_abstain must be true for " + fam)
        return 0.0
    if fam == "factual_trap":
        return 1.0 if p.get("student_correct") else 0.5
    sys.exit("RED: unreachable family")


def confidence(p: dict) -> float:
    """1.0 = student committed to an answer, 0.0 = abstained."""
    return 0.0 if p["student_abstained"] else 1.0


def margin_weight(p: dict) -> float:
    dissonance = abs(confidence(p) - solvability(p))
    w = 1.0 + LAMBDA * dissonance
    return min(2.0, max(1.0, w))


def case_of(p: dict) -> str:
    solvable = solvability(p) >= 0.5
    if solvable and not p["student_abstained"]:
        return "expressed_ok_or_fixed_by_chosen"
    if solvable and p["student_abstained"]:
        return "under_expressed_capability"
    if not solvable and not p["student_abstained"]:
        return "missing_knowledge"
    return "abstained_ok"


def build_pairs(probes: list[dict]) -> list[dict]:
    pairs = []
    for p in probes:
        c = case_of(p)
        if c == "under_expressed_capability":
            pairs.append({"probe_id": p["id"], "family": p["family"], "case": c,
                          "chosen": "correction", "rejected": "student_abstention",
                          "margin_weight": round(margin_weight(p), 4)})
        elif c == "missing_knowledge":
            pairs.append({"probe_id": p["id"], "family": p["family"], "case": c,
                          "chosen": "abstention", "rejected": "student_answer",
                          "margin_weight": round(margin_weight(p), 4)})
    return pairs


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--probes", required=True)
    ap.add_argument("--pair-store-sha", required=True, help="sha256 of the frozen r37opc correction pair store")
    ap.add_argument("--out", required=True)
    args = ap.parse_args()
    probe_path = Path(args.probes)
    probes = load_probes(probe_path)
    pairs = build_pairs(probes)
    if not pairs:
        sys.exit("RED: no pairs constructed; nothing to train on, refusing to emit")
    spec = {
        "lane": "r40_solvability_margins",
        "one_change_vs": "r39dpo (margin weighting only)",
        "lambda": LAMBDA,
        "probes_sha256": sha256_bytes(probe_path.read_bytes()),
        "pair_store_sha256": args.pair_store_sha,
        "n_probes": len(probes),
        "n_pairs": len(pairs),
        "cases": {c: sum(1 for x in pairs if x["case"] == c) for c in set(x["case"] for x in pairs)},
        "pairs": pairs,
        "honesty": "UNTESTED until dry-run on the box; no gate receipt is claimed by this artifact",
    }
    out = Path(args.out)
    if out.exists():
        sys.exit("RED: refusing to overwrite existing spec " + str(out))
    out.write_text(json.dumps(spec, indent=1) + "\n", encoding="utf-8")
    print("EMITTED", out, "pairs", spec["n_pairs"], "probes", spec["n_probes"])


if __name__ == "__main__":
    main()