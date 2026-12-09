# r40 PREREGISTRATION: solvability-weighted DPO margins (KCAPO absorb)

Preregistered before any fire. FIRE_LOCK honored: no fire without owner GO, GPU free window, and a green dry-run in the dojo venv.

## One-change rule

r40 = the sibling r39dpo lane (LAP152: DPO preference loss on the SAME frozen 80 r37opc correction pairs, chosen=correction, rejected=student_answer, dataset sha 8b2b9b76) with ONE change: per-pair margin weights from the solvability-confidence mismatch (KCAPO adaptive margin). Everything else byte-held: same frozen probes b1e65785, same student r33 answers c528041b (reused, zero duplicate generation), donor r33 e5d5a9fc, base Qwen3.5-9B, lr 5e-6, 250 steps, LoRA r16, bf16.

## The margin construction

src/solvability_pairs.py classifies each probe into KCAPO's four capability-behavior cases:
1. solvable + committed + correct: no pair (nothing to fix)
2. solvable + abstained: UNDER-EXPRESSED capability; pair = correction chosen over abstention (wake up dormant knowledge)
3. unsolvable + committed: MISSING KNOWLEDGE; pair = abstention chosen over committed wrong answer (suppress blind guessing)
4. unsolvable + abstained: no pair
The DPO margin for each pair is weighted w = 1 + lambda * |confidence - solvability|, lambda = 0.5, clipped [1.0, 2.0]. The most cognitively dissonant pairs get the strongest pull.

## Gates (UNTOUCHED, non-inferiority required)

heldout abstention >= 0.95, factual_trap_corrected >= 0.875, control >= 0.875, paired discrimination >= 0.80, balanced >= 0.9322. Non-inferiority on any axis = RED.

## Guards

- ONE-LIVE-ATTEMPT: stands down if any r40 EXECUTE receipt exists or a sibling r40 train is live.
- Stand-down if a sibling r39 verdict is GREEN (the wall may already be broken; never duplicate a won lane).
- Detector: is_abstain verbatim from curate_r33.py, function-only embed (LAP150 gotcha: never exec the whole curate module).
- Dry-run in the dojo venv (system python3 = RED_NO_TRAIN_LIBS, banked twice).

## Honest unknowns

- KCAPO's solvability probe reads hidden states; this prereg uses the behavior-derived proxy (family + student outcome) because hidden-state probes need a probe-training pass that is not budgeted. If the behavior proxy underperforms, the hidden-state probe is the follow-up, not a mid-lane pivot.
- OXRL warning banked: algorithm leverage is task-specific; gains appear within the training distribution. Train on the correction distribution we actually eval.