# Stage 13 — Identifiability and bounded-error limits
Status: computational author-review manuscript, 2026-12-05. Not submitted; not experimentally validated. Preserve earlier THz and RF investigations.

## Main result
The quasistatic local-field transfer is H_i(e)=K_i e/(e+b_i), with host complex permittivity e=x+iz, x,z>0. With log amplitude r_i, h_i=log|H_i|, bounded state discrepancy delta, and common log gain bounded by gamma, eliminate the field scale exactly: t lies in [max(r_i-h_i)-delta, min(r_i-h_i)+delta]. Pairwise feasibility reduces to quadratic distance-ratio inequalities. SAR extrema follow from z exp(2(t +/- gamma)) times omega epsilon_0/rho. Under relative absolute error the optimal point estimate is the harmonic midpoint; minimax radius (U-L)/(U+L).

For any two hosts define Delta_i=h_i(e2)-h_i(e1). Their noisy observations can overlap iff range(Delta)<=4 delta. Maximum log SAR ratio for that pair is log(z2/z1)+4 delta-2 max(Delta); an overlapping pair supplies a lower bound on worst-case relative error for every estimator. Common bounded gain adds 4 gamma to the log ratio. This is a general measurement inverse result, not a claim of quantum-exclusive advantage.

## Reproduce the decisive counterexample
Install mpmath and run `python verify_witness.py`. At 434 MHz, air plus all 15 liquid fits in https://doi.org/10.3390/app16083661 Table 2, with radius ratios 0.8, 0.5, 0.95 and ideal glass epsilon=4.5, give a shared observation for two synthetic hosts. The verification uses 70 decimal digits and strict residual slack:
- Host 1: er 80, conductivity 0.5 S/m, field 100 V/m, SAR 5 W/kg.
- Host 2: er 78.90433065066638, conductivity 0.6480004241731229 S/m, field 99.7742325844375 V/m, SAR 6.45077779470306 W/kg.
- Max log residual 0.000999062711131 < 0.001; unavoidable relative error 0.126696877776649.

This excludes a uniform 10% relative SAR error guarantee at delta=0.001 for this architecture and prior domain, not for every possible sensing architecture.

## Extended analysis in local research package
- 36 conditional synthetic interval cases, 3232 checked rectangles, maximum outer/witness relative-error gap 0.195 percentage points.
- 100 perturbed synthetic observations, 10684 checked rectangles, all generating SAR values enclosed. Numerical outer bounds use floating-point slack, not directed rounding.
- Multistart witness optimisation: at delta=.001, best found lower bound 12.6806% for 3, 13 and 16 states; the independent strict-slack witness is 12.6697%. No claim of certified global maximisation.
- Material source Table 2 corner stress: 256 cases per host across six hosts, largest valid SAR error 8.50%; source DC conductivity uncertainty is omitted because not specified in table. The Cole-Cole fits extrapolate from 500 MHz to 434 MHz.
- Local bounded-error L1 amplification on 81-host grid: 147.19 for both the selected triplet and 13-state library at q=.5. Not a continuous-domain bound.
- Full manuscript, scripts, CSVs, figures, checksums and earlier evidence are in the downloadable Stage 13 package. The GitHub directory contains the standalone decisive result and stage summary, not the full archive.

## Publication
Candidate theoretical measurement-method article: Measurement Science and Technology, subscription route (verify author guidelines). Physics in Medicine & Biology is a stretch venue if biomedical validation improves. Author must independently verify citations, proofs, code, numerical outputs, and disclose material AI assistance per IOP policy: https://publishingsupport.iopscience.iop.org/ethical-policy-journals/. No original hardware or patient data. No external correspondence. No submission made.
