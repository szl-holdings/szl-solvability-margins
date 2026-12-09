# Leader pack digest (domain: preference-optimization + abstention)

Full pack: wave-logs mesh/2026-12-09/ouroboros/domain-leader-dpo-study/pack.json (sha256 33d3e9da44331a1f547b6dd5209b15c22dd2ce47c162a6ddf48fc56308c2442e, byte-exact readback 5405 bytes).

## The five leaders

1. KCAPO (EMNLP 2026 Findings 2451): query-level solvability probe, four capability-behavior cases (missing knowledge vs under-expressed capability), preference pairs from solvability-confidence mismatch, adaptive margin in the DPO objective. Code: github.com/zxg-x/KCAPO. Absorbed in src/solvability_pairs.py.
2. TIAR (arXiv 2605.25850, Penn State): GRPO trajectories as a free confidence signal, abstention advantage reweighted by trajectory consistency, SOTA abstention F1 on 17/31 AbstentionBench datasets with accuracy preserved. Absorbed probe-time only in src/consistency_shell.py (the estate chassis is SFT/DPO, not GRPO).
3. OXRL (arXiv 2603.19335): 51 algorithms, ~240 runs. Rankings invert across scale; no DPO variant beats vanilla after Bonferroni; leverage is task-specific. Absorbed as doctrine, docs/oxrl_doctrine.md.
4. Nemotron-Cascade 2 (NVIDIA): per-domain strongest-intermediate-teacher on-policy distillation during Cascade RL; IMO/IOI/ICPC gold at 20x fewer parameters. Absorbed as the owner-gated receipt pattern in src/nemotron_wiring.py for the Nemotron rung3 backbone.
5. MASH (arXiv 2510.01152) + EpiCaR (ACL 2026 long 1026): abstain-or-ask as a third trained action. LATER WAVE, front-door UX only; the eval battery has no clarification axis, so it must not touch the gates.

## Do-not-absorb (honored)

- No DPO loss-variant fads (OXRL evidence).
- No gate changes, ever, in this lane.
- No adoption of unmeasured workhorse speculations (the Kimi study percentages were marked UNVERIFIED and stay out of every artifact).
- No GRPO infrastructure swap.