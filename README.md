# szl-solvability-margins

**KCAPO-style solvability-weighted DPO margins + TIAR-style consistency shell for the SZL governed-AI estate.**

This repo is the canonical GitHub source (szl-holdings) for the r40 abstention-via-preference absorb lane.
It is mirrored to the Hugging Face org as dataset [SZLHOLDINGS/szl-solvability-margins](https://huggingface.co/datasets/SZLHOLDINGS/szl-solvability-margins).

## Scope and data boundary

Pair construction uses student answers already on disk and performs zero new generation. Offline unit tests use synthetic probes and no GPU. Clinical scope and patient-data or PHI acceptance are UNKNOWN; no non-clinical boundary is stated.

## Why this exists

The frontier wall (receipted, r38rs RED 2026-12-09): heldout abstention 0.8333 vs the 0.95 gate, paired discrimination 0.625 vs the 0.80 gate.
The domain-leader deep-study lap (wave-logs mesh/2026-12-09/ouroboros/domain-leader-dpo-study/pack.json, sha256 33d3e9da) found the external leaders in exactly this space. This repo turns their moats into estate-native code, fail-closed, receipted, no manufactured green.

## What is in here

| Component | What it does | Honest status |
| --- | --- | --- |
| src/solvability_pairs.py | Builds DPO pairs weighted by solvability-confidence mismatch from student answers already on disk (zero new generation). KCAPO absorb. | WRITTEN, UNTESTED until dry-run on the box |
| src/consistency_shell.py | Probe-time k-sample consistency abstention gate over any candidate. TIAR absorb. DIAGNOSTIC ONLY, never promotes. | WRITTEN, UNTESTED until run on the box |
| src/nemotron_wiring.py | Backbone config (Qwen3.5-9B now, Nemotron rung3 next) + owner-gated on-policy distillation receipt emitter. Nemotron-Cascade 2 absorb. | CONFIG, owner-gated |
| prereg/prereg_r40.md | Preregistration for the r40 candidate: ONE-CHANGE vs the sibling r39dpo lane (margin weighting only), gates UNTOUCHED. | PREREG, not fired |
| docs/leaders.md | The five studied leaders with sources, absorb queue, do-not-absorb. | DONE |
| docs/oxrl_doctrine.md | The OXRL controlled-study discipline banked as estate doctrine. | DONE |
| tests/ | Offline unit tests for the pair construction (synthetic probes, no GPU). | PASS locally on device |

Nothing in this repo fires a training run. FIRE_LOCK stands: the dojo chain owns fires, the owner gives GO.

## Doctrine (standing)

- Fail-closed: every validation failure aborts with a non-zero exit and writes nothing.
- Receipts BEFORE ledger: wave-logs first, iron rule.
- No manufactured green: UNTESTED stays UNTESTED; no number is claimed without a receipt.
- Zero sibling stomps: the r39dpo and r39 LR-axis lanes (fired 2026-12-09T02:05Z) are sibling-owned and untouched; the eval harness lives in szl-abstention-frontier (sibling-owned, untouched).
- Gates UNTOUCHED: heldout 0.95, factual_trap_corrected 0.875, control 0.875, paired 0.80, balanced 0.9322.
- Nemotron note: szl-nemo is NOT the Nemotron backbone (it is a doctrine rule_check surrogate); the Nemotron duel wiring lives in szl-adversarial-arena; lineage proofs anchor in szl-lineage-ledger.

## Sources (all opened in full in the study lap)

- KCAPO, Knowing When to Speak: Aligning LLM Honesty via Solvability-Aware Preference Optimization, EMNLP 2026 Findings 2451, aclanthology.org/2026.findings-emnlp.2451
- TIAR, Trajectory-Informed Advantage Reweighting for LLM Abstention Learning, arXiv 2605.25850
- OXRL, Do Post-Training Algorithms Actually Differ?, arXiv 2603.19335
- Nemotron-Cascade 2, research.nvidia.com/labs/nemotron/nemotron-cascade-2/
- MASH, Modeling Abstention via Selective Help-Seeking, arXiv 2510.01152

Apache-2.0. Owner: Stephen Lutar, SZL Holdings.
## What this is NOT

- Nothing in the repository fires a training run; the dojo chain owns fires and the owner gives GO.
- `src/solvability_pairs.py` is WRITTEN but UNTESTED until a dry-run on the box.
- `src/consistency_shell.py` is WRITTEN but UNTESTED until run on the box; it is diagnostic only and never promotes.
- The r40 preregistration is not fired, and its gates are untouched.
- The evaluation harness is sibling-owned in `szl-abstention-frontier` and is untouched.
- `szl-nemo` is not the Nemotron backbone.
