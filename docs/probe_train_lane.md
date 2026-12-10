# Probe-Train Lane Design: Hidden-State Solvability Probe

Design provenance: OUROBOROS multi-model meditation 2026-12-09. Ranked first
for gate-impact per GPU-hour by nemotron-3-ultra (R1), demoted to rank 2 in
R3 after kimi-estate-ops's critique (heldout leakage through layers 16-18
residual stream), and selected by the R3 verdict as the first thing to fire
when the GPU frees: it stress-tests exactly the heldout-gate breach the
critique identified, and it unblocks TSC data validation. This seat
orchestrates; the design below is the meditation-locked spec.

## Lane goal

A frozen-backbone probe that reads base-model hidden states and predicts
pair solvability. If solvability is linearly separable from hidden states,
the r40 margin weights (w = 1 + 0.5*|conf-solv|) can be computed BEFORE
training, cutting eval iteration cost and grounding TSC twin verification
in measured geometry instead of template assumptions.

## Spec (locked in meditation R3)

- Reads: r40 margins census (31 pairs w1.0 + 49 pairs w1.5; formula
  w = 1 + 0.5*|conf-solv|, solv: control=1.0 else 0.0), hidden states from
  layers 8, 16, 24 of the base model.
- Probe: 3-layer MLP per layer (d_model -> 512 -> 256 -> 2), ~120k params
  total, frozen backbone.
- Budget: 500 steps, batch 32, LR 3e-4, cosine decay, early stop on val
  loss plateau of 20 steps.
- ONE metric that says the probe is worth wiring into an eval: probe
  accuracy >= 82 percent on held-out margin pairs (measures linear
  separability of the margin direction).
- Top failure mode: the probe memorizes pair IDs instead of margin
  geometry. Mitigation: shuffle pair labels on 10 percent of batches and
  require accuracy drop < 2 percent on the shuffled control.
- Stop rule: val accuracy < 75 percent at step 200 -> kill the lane, log
  the kill to the estate ledger. Fail-closed: no salvage re-runs.

## Gate interaction

- The locked gates (heldout abstention 0.95, ftc 0.875, control 0.875,
  paired discrimination 0.80) are NEVER touched by probe training. The
  probe is a read-only diagnostic on the frozen backbone.
- One-live-attempt rule: the lane fires at most once per census freeze.
- Receipts: prereg (this document) BEFORE training; wave-log receipt with
  probe metrics and kill-or-continue verdict AFTER, sha256 readback
  byte-exact.

## Sequencing

1. GPU frees (r43 sibling trains drain).
2. Probe train (this lane, ~2 A100-hrs per R1 estimate).
3. If probe accuracy >= 82 percent: wire solvability precompute into the
   TSC lane; else kill and fall back to template-based solvability.
4. TSC data build (prereg_tsc.md) with twin verification grounded in probe
   output where available.
