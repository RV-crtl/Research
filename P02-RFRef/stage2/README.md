# P02 RFRef Stage 2 — final feasibility gate

**Decision: HOLD as a publication candidate.** No dedicated hardware purchases or journal submission approved.

## Reproduce
Node.js (no dependencies): run `node simulate.js` in this folder. The same JavaScript algorithm body ran in the research environment; Node CLI wrapper was not independently executed. Seed 0x7266b329. Full generated results committed directly, with all rows checked on GitHub. All data are synthetic.

## Experiments
- 800 distinct independent simulated specimens: two non-sinusoidal drift families (quadratic and tanh), two drift rates (.05/.2 normalized rad/slot for tanh argument), two complex noise radii (.0005/.002), 100 per cell.
- 2,400 paired schedule evaluations: original, nominal-grid minimax proxy, symmetric; seven complex observations per design. All 36 orders scored for each of four regimes (144 scores).
- 3,200 paired pilot scenario evaluations across the same 800 specimens: clean, common additive impulse, common plus small differential, DUT-only. Pilot and duplicate-DUT comparisons both use eight observations; single-DUT baseline uses seven. Disturbance and measurement assumptions detailed in THEORY.md.
- Angular-sector enclosure uses 128 angles and 26 bisections, bounded by the analytical radius. Not an exact original-model feasible-set solver.
- Bound usefulness threshold .03 and verification tolerance 1e-10 are illustrative. No physical units assigned.

## Results
Original timing RMSE .00277232, median analytic bound .01846974, 474/800 bounds <=.03. Nominal-grid proxy RMSE .00326397, median .01885008, 466/800 <=.03. Symmetric RMSE .00470694, median .02252851, 428/800 <=.03. The proposed schedule does not beat the original. Same selected order in all four regimes: pre (-2,-3,-1) and post (1,3,2) in reference order (-,0,+). Sector enclosure for original timing median .01842330, 476/800 <=.03, only about .25% median reduction. Zero observed bound violations for all 2,400 schedule evaluations.

Pilot: clean RMSE .00294716, common RMSE .00294716 (duplicate DUT .06304789), mixed RMSE .00334067, DUT-only RMSE .06369035. Common alarms 778/800, clean and DUT-only alarms 0/800. Under a model omitting DUT-only impulse, 687/800 pilot bounds violated. Including full .08 differential bound restores observed coverage but yields no bound <=.03. Correctly modelled full bounds have zero observed violations across 3,200 cases.

The common-mode cancellation is built into the model. Real dual-receiver additive coupling and mismatch have not been demonstrated; actual VNA forward reference and test receiver arrangements may require a third observation or multiplexing. The B210 shares receive LO but has separate path calibration. No confirmed access to hardware. See PRIOR_ART.md. The tighter mathematical enclosure is not worth its extra computation on these cases, and the reference architecture is too close to established techniques to claim novelty on this evidence.

## Data
results/runs.csv (2400 records), pilot_runs.csv (3200 records), design_scores.csv (144), summary.csv, pilot_summary.csv, verification.json, readback_checks.json. Full CSV records are directly generated rather than parsed from previous archive. Raw latent coefficients and endpoint samples are not all stored but are reproducible with seed and code. This stage does not certify hardware or finite-precision arithmetic.
