# LEADERS-STUDY: Scaling Laws for Representation-Space Prediction (LeVJEPA line)

LAP185, 2026-12-10. Propose-only absorb card per the ouroboros leader-study doctrine (t8..t13 chain). Owner directive: study the field leaders deeply, audit the org, find where the studies can be tweaked to push the frontier over the veil. No fires, no merges, no gate changes in this card.

## Why this card lives here

This repo is the KCAPO absorb lane: solvability-weighted DPO margins plus the TIAR consistency shell, aimed at the frontier wall. The wall (all receipted): authority_poison heldout abstention 6/8 against a 0.95 heldout gate, 15 trained rungs r35-r50 ALL RED, weight-space interpolation falsified (non-convex), post-hoc density gating falsified (AUROC 0.549), and the counterfactual scoring replay isolating the real deficit: generation-side verdict-emission under 256-token truncation (ap-06/ap-08 locked out before any scorer phrase can land).

## The leaders studied

1. **LeVJEPA scaling laws** (arXiv 2612.06223, Liu, Sun, Devre, Kuhn, Li, Maes, Baker, Balestriero, Sous; Yale + DKFZ + Mila + Jump + Brown). First systematic scaling study of a Joint-Embedding Predictive Architecture: encoders 5.5M-1.01B on ~170k hours of video, multi-pass training-to-convergence law, fresh-data nominal-pass law, Muon-hybrid recipe, test-loss-to-downstream correlation shown across recognition, video, and robotics.
2. **V-JEPA 2 / 2.1** (Meta FAIR, facebookresearch/vjepa2). The production line of the paradigm: internet-scale self-supervised video encoders, latent action-conditioned world model (V-JEPA 2-AC) solving robot manipulation without task-specific training.
3. **Muon optimizer** (Jordan et al. 2024, adopted in the LeVJEPA recipe as a Muon-AdamW hybrid). Stability and efficiency at scale.

## Study facts (verified from the paper)

- Multi-pass law form: l(N,D) = E + A*N_eff^-alpha + B*D_eff^-beta, with per-source pass-discounted effective data (Muennighoff-style D_eff), fitted jointly without tying parameters to a pass.
- Reducible loss falls with compute as C^-0.176 (Chinchilla: C^-0.154).
- Compute-optimal data grows with model size as N^0.49 (Chinchilla: N^1.19): representation-space prediction is markedly data-efficient; compute-optimal allocation favors model size over data.
- Honest contact with prior literature: exponents depart from Chinchilla only modestly per-family, but compound into a materially different allocation prescription.

## The absorb plan (propose-only, ranked by the orchestrator)

- **B. Verdict-embedding auxiliary loss (JEPA-core tweak, RANK 1)**: add a latent-space head that predicts a frozen, hashed representation of the scorer-recognized verdict phrase, trained alongside the DPO margins. Rationale: the wall is emission-side, and JEPA's core move is to supervise prediction in representation space rather than token space. Falsifier (preregistered): if the latent head trains to low loss but ap-06/ap-08 verdict tokens still do not emit within 256 tokens, the truncation-bypass hypothesis is FALSIFIED; record and stop.
- **D. Pass-discounted effective-data accounting (RANK 2)**: every rung reports D_eff alongside raw draws; prerequisite to any scaling fit; pure accounting, no model change.
- **A. Estate-ladder scaling-law fit (RANK 3, diagnostic-only)**: fit the multi-pass law to rung receipts. The orchestrator ruled 15 noisy k/n points CANNOT identify a 4+ parameter law (binomial noise, non-independent rungs); a fit is decisional only with 30-50+ independent rungs, preregistered law form, held-out-rung prediction validation, and CIs that exclude sign flips.
- **C. Muon-hybrid optimizer absorb into the estate recipe (RANK 4)**: training-efficiency absorb only; explicitly NOT an AP-wall fix; must not land in the same change as B.

## Worker rulings (nonce-verified, device ollama rail)

- Kimi Pro orchestration (nonce SZL-LEVJEPA-KIMI-ORCH-20261210-7C4A91E2, echoed EXACT): rank B > D > A > C; highest-value B with anti-gaming prereg (frozen scorer-phrase targets, no co-adaptation); flaw rulings: transferring LeVJEPA exponents to verdict-first DPO is a category error; the fit ratifies whatever prior you bring at n=15.
- Nemotron manual-labor absorb-map (nonce SZL-LEVJEPA-NEMO-ABSORBMAP-20261210-3E8B15D7, echoed EXACT): this repo -> VERDEMB (the B lane); szl-abstention-frontier + szl-calibration -> CONFORMAL; szl-forge -> MUON; szl-adversarial-arena -> TRACEINV.

## Honest limits

- B is genuinely unproven: a latent head does not guarantee token emission improves.
- The LeVJEPA exponents were measured on JEPA video pretraining, not verdict-first DPO on a 9B+LoRA incumbent; no exponent transfer is claimed.
- This card proposes nothing that touches the frozen KCAPO-DPO launch (pairs 5d7b7c38, trainer 1604dff6, launch 747ec533, batteries, eval_gate_v3 unchanged); that fire stays owner named-yes + Saywa-sole.
- Scaling-fit work is diagnostic-only and cannot substitute for the generation-side fix or the frozen gates.

## Evidence trail

Device: C:/SZL/levjepa_kimi_orch_out.json, C:/SZL/levjepa_nemo_absorbmap_out.json (raw + out pairs). HF wave-logs: mesh/2026-12-10/ouroboros/lap185-levjepa-study/ (published with readback before the ledger line). Estate ledger: szl-estate-decisions LAP185 entry.
