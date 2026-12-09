# Research notes — R01–R03
## Mathematical hypothesis
For a reflection-symmetric antenna with even excitation and an antisymmetric perturbation delta, vector reflection R maps E(delta) to E(-delta). The odd component E_o=(E-R E)/2 is odd in delta. If the response is smooth, E_o=delta A1+delta^3 A3+O(delta^5). Odd radiated power generally scales quadratically; if A1 vanishes and A3 is nonzero, ideal sixth-order power scaling follows. This is conditional theory, not a demonstrated antenna property. Broadband cancellation may be difficult or impossible within the selected geometry family.

The objective is a frequency-integrated norm of the first derivative of the incident-excitation-normalised odd far field, subject to matching, radiation and size constraints. Evaluate integrated odd radiation fraction separately from the derivative metric. An isolated improvement does not establish broadband cancellation.

## Numerical audit
R02 coarse/fine resonance shifts: B01 5 MHz, A01 10 MHz. Bandwidth changes: 1.71%, 0.47%. Maximum complex S11 differences in target band: 0.0964, 0.1468. Nominal B03 mesh has 115 Y-grid lines; perturbed cases 129. A01 nominal 130, perturbed 144. A signed 0.2 mm half-extent perturbation produces 0.8 mm difference in left/right full heights. Verify actual XML grid equality in R03; common anchors alone do not prove convergence.

At 3.55 GHz average odd-power fraction: B03 0.7061%, A01 0.7250%. The derivative metric is also reported separately; the notch gives only a small isolated reduction in that metric at 3.55 GHz and increases it at 3.30 and 3.80 GHz.

## Next gates
1. R03 screen S01–S05, compare matched bandwidth, gain, efficiency.
2. R03 D01–D04 shared mesh, check actual grid equality; D05–D06 mirrored cases.
3. Refine mesh and energy threshold and verify boundary convergence.
4. Only proceed with optimisation if competitive performance and a repeatable physical advantage emerge.
5. Fairly optimise baselines, verify held-out perturbations, realistic material/feed and independent validation.
6. Evaluate novelty against prior art and prototype feasibility before journal submission.
