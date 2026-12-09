"""Nemotron rung3 backbone wiring + owner-gated on-policy distillation receipts.

Estate absorb of Nemotron-Cascade 2 (per-domain strongest-intermediate-teacher
on-policy distillation). The estate analog: donor r33 acts as the intermediate
teacher for the Nemotron rung3 backbone. Every distillation step MUST emit a
receipt, and NO step happens without an owner GO receipt.

Fail-closed: no GO receipt found = RED_NO_OWNER_GO, emit nothing, touch nothing.
"""
from __future__ import annotations

import hashlib
import json
import sys
from dataclasses import dataclass
from pathlib import Path


@dataclass
class BackboneConfig:
    name: str
    adapter_path: str
    base_model: str
    gpu_note: str = "owner-gated"


QWEN_9B = BackboneConfig(
    name="qwen35_9b", adapter_path="runs/r20-shrink25/lora_candidate",
    base_model="Qwen3.5-9B", gpu_note="incumbent r20-shrink25, sha ca858ea1...")
NEMOTRON_RUNG3 = BackboneConfig(
    name="nemotron_rung3", adapter_path="PLANNED",
    base_model="Nemotron rung3 backbone", gpu_note="owner-gated; NOT szl-nemo (that repo is a doctrine rule_check surrogate)")


DONORS = {
    "frontier_abstention": {"donor": "r33", "adapter_sha256_16": "e5d5a9fc"},
    # other domains are PLANNED, honestly empty; never fabricate a donor
}


def verify_go_receipt(path: Path) -> dict:
    if not path.exists():
        sys.exit("RED_NO_OWNER_GO: " + str(path) + " not found; distillation stays parked")
    go = json.loads(path.read_text(encoding="utf-8"))
    if go.get("decision") != "GO":
        sys.exit("RED_NO_OWNER_GO: decision is not GO")
    if not go.get("owner") or not go.get("utc"):
        sys.exit("RED_NO_OWNER_GO: malformed GO receipt")
    return go


def emit_distill_receipt(domain: str, student: BackboneConfig, dataset_sha: str, out_path: Path, go_path: Path) -> dict:
    go = verify_go_receipt(go_path)
    if domain not in DONORS:
        sys.exit("RED: no registered donor for domain " + repr(domain) + "; do not fabricate one")
    receipt = {
        "utc_kind": "distillation_receipt",
        "domain": domain,
        "donor": DONORS[domain]["donor"],
        "donor_adapter_sha256_16": DONORS[domain]["adapter_sha256_16"],
        "student_backbone": student.name,
        "student_base": student.base_model,
        "dataset_sha256": dataset_sha,
        "owner_go": {"owner": go["owner"], "utc": go["utc"]},
        "honesty": "receipt emitted at plan time; execution happens under FIRE_LOCK only",
    }
    if out_path.exists():
        sys.exit("RED: refusing to overwrite " + str(out_path))
    out_path.write_text(json.dumps(receipt, indent=1) + "\n", encoding="utf-8")
    return receipt


if __name__ == "__main__":
    sys.exit("RED: module only; the dojo chain invokes it under FIRE_LOCK")