# OXRL doctrine (banked 2026-12-09, source arXiv 2603.19335)

Three externally-controlled findings, ~240 runs, 4 scales, 20-variant DPO taxonomy:

1. Algorithm rankings INVERT across scale. SimPO is the worst method at 1.5B and the best at 7B. Estate implication: conclusions from small-scale probes do NOT transfer to the 9B or the Nemotron rung3 backbone; every rung class re-earns its recipe at its own scale.
2. NO DPO loss variant beats vanilla DPO after Bonferroni correction; the one significant outlier (SimPO) is WORSE at -11.5pp. Estate implication: the hand-rolled vanilla DPO core (LAP152) is the right chassis; loss-variant swaps are banned in this lane.
3. Algorithm leverage is task-specific: the 19.3pp GSM8K spread collapses to 0.54pp on MATH and 0.47pp on general benchmarks. Estate implication: train on the distribution we actually evaluate (the frozen correction pairs); cross-domain promises are noise here.

This doctrine is fail-closed: any lane proposal that contradicts it requires an owner countersign.