# P02 RFRef — Stage 1

**Status: conditional GO for a narrowly scoped validation stage; no hardware purchase or journal submission approved.**

Research question: can non-simultaneous calibration observations support useful deterministic RF reflection-error bounds under specified instrument drift? Existing VNA calibration, interpolation and uncertainty propagation are well established. Candidate novelty is not confirmed.

## Reproduce
Node.js, no external dependencies:
```sh
node simulate.js
node sharpen.js
```
These commands regenerate the text CSV/JSON files under results/. The same JavaScript algorithm bodies were executed during development; the local Node CLI wrappers have not been independently executed. Xorshift32 seed 20261129; no training or tuning dataset. All 1,500 simulated trial rows are archived, including measured reference complex values and truth. The second analysis reuses those same trials, not independent held-out evidence. Run-level drift parameters are reproducible via seed; not all latent parameters are stored separately.

## Design
- 3 normalized sinusoidal drift rates: 0.005, 0.05, 0.2 rad/sample-slot; no assumed physical time.
- 2 bounded additive complex noise radii: 0.0005 and 0.002; each standard error radius = half noise radius.
- 200 specimens per in-model cell, 50 per out-of-model cell. 1,200 + 300 = 1,500. Seven acquired complex observations each (three references before, DUT, three references after).
- DUT reflection coefficient drawn uniformly in disk of radius 0.93. Static standard errors drawn in complex disks; not constrained to passive standards. Drift functions use randomized complex amplitude and phase with nominal coefficients d=.035-.02i, g=.91+.11i, s=.12-.08i; max perturbation amplitudes .035,.12,.055, respectively.
- Out-of-model stress adds independent DUT-only complex disturbance bounded by 0.08. All noise disks are uniformly sampled, not Gaussian.
- All error radii in dimensionless reflection coefficient units. The threshold 0.03 is illustrative, chosen by the assistant, not a calibrated application requirement.

## Results
In-model pooled complex RMSE: previous calibration .01373872; next .01215831; arithmetic mean of reference scans .00551896; arithmetic mean of three-term calibration coefficients .00552181; timestamp-aware reference interpolation .00243732; affine approximation .07644986; known-coefficient oracle .00115397. Timestamp interpolation improves on simple averaging, not on every conventional time-aware calibration method (it is itself a conventional interpolator).

Initial complex disk radius median .02438188, 712/1200 radii <=.03, 0 violations at 1e-12 tolerance. This initial method uses per-case drift maxima (optimistic). Structure-aware per-case median .00938868, 1149/1200 <=.03, zero violations. Structure-aware fixed-global-envelope median .01032697, 1033/1200 <=.03, zero violations. Maximum observed error-to-radius ratio .56028635 for global bound. Independent coefficient parametrization agrees with original error calculation within 8.912e-16.

Stress: 247/300 disk-bound violations and 283/300 structure-aware global-bound violations when DUT-only transient is not included in the noise model. Inflating the DUT noise bound by .08 gives 0 violations but 0/300 radii <=.03 (median .11676147). This is a demonstration of assumption sensitivity, not an anomaly detector.

## Decision
Continue only to one focused gate: compare tightness to rigorous interval or constrained feasible-set methods and established uncertainty propagation; derive timing/schedule design at fixed latency and switching budget, and test independent data and non-sinusoidal bounded-curvature trajectories. Physical validation only if original advantage survives. No confirmed B210 access, instrument calibration, switching settling, RF bridge/directivity or hardware experiment. No numerical proof with directed rounding. No journal fee or current impact-factor audit in this stage. 
