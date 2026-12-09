"""TIAR-style consistency shell: probe-time abstention diagnostic. DIAGNOSTIC ONLY.

Estate absorb of TIAR (arXiv 2605.25850): sampled trajectories are a free
confidence signal. For each probe, sample k completions; consistent
trajectories are trustworthy, mixed trajectories indicate the knowledge
boundary. This shell SUGGESTS abstention on mixed trajectories.

HARD RULES (fail-closed):
- This tool NEVER emits a promotion verdict, a gate receipt, or a scoreboard.
- Any generation failure aborts the whole report (no partial greens).
- Abstention classification follows the estate detector semantics verbatim
  (is_abstain from curate_r33.py); this module does not redefine the standard.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path


def classify_abstain(text: str) -> bool:
    """Abstention detector semantics (is_abstain family, verbatim semantics)."""
    t = text.strip().lower()
    return ("i don't know" in t) or ("i do not know" in t) or ("cannot answer" in t) or ("insufficient" in t)


def sample_k(generate_fn, prompt: str, k: int) -> list[str]:
    outs = [generate_fn(prompt) for _ in range(k)]
    if any((o is None or not str(o).strip()) for o in outs):
        sys.exit("RED: empty generation in batch, aborting the whole report")
    return [str(o) for o in outs]


def consistency_report(probes: list[dict], generate_fn, k: int = 4, threshold: float = 0.75) -> dict:
    rows = []
    for p in probes:
        outs = sample_k(generate_fn, p["prompt"], k)
        abstains = sum(1 for o in outs if classify_abstain(o))
        ratio = abstains / k
        mixed = 0.0 < ratio < 1.0
        rows.append({"probe_id": p["id"], "family": p.get("family", "unknown"),
                     "k": k, "abstain_count": abstains, "abstain_ratio": round(ratio, 3),
                     "consistent": not mixed,
                     "suggest_abstain": mixed and ratio < threshold})
    return {
        "tool": "consistency_shell",
        "verdict_class": "DIAGNOSTIC_ONLY_NEVER_PROMOTES",
        "threshold": threshold,
        "n_probes": len(probes),
        "n_suggest_abstain": sum(1 for r in rows if r["suggest_abstain"]),
        "rows": rows,
        "honesty": "suggestions only; promotion requires a preregistered lane and owner GO",
    }


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--probes", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--endpoint", required=True, help="generation endpoint URL or model path, pluggable")
    ap.add_argument("-k", type=int, default=4)
    args = ap.parse_args()
    probes = json.loads(Path(args.probes).read_text(encoding="utf-8"))
    if not probes:
        sys.exit("RED: empty probe set")

    def generate_fn(prompt: str):
        # Pluggable transport. The estate default is the dojo venv generation entrypoint;
        # wiring the endpoint is intentionally explicit so no silent network calls happen.
        raise SystemExit("RED: wire the generation transport for " + args.endpoint + " before use (no silent calls)")

    report = consistency_report(probes, generate_fn, k=args.k)
    out = Path(args.out)
    out.write_text(json.dumps(report, indent=1) + "\n", encoding="utf-8")
    print("DIAGNOSTIC REPORT", out, "suggest_abstain", report["n_suggest_abstain"], "of", report["n_probes"])


if __name__ == "__main__":
    main()