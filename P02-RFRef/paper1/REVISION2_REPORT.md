# Paper 1 — revised submission candidate, 29 November 2026

The original draft and mock referee report are preserved. A complete ten-page PDF, LaTeX, supplementary evidence and journal submission dossier have been generated locally. This note records the new scientific findings. The complete original-byte revision package is not yet imported into GitHub; the included local upload_revision.py transfers the full revision to paper1/revision2 without overwriting earlier work. This repository is public; author contact information is deliberately not reproduced in this note.

## Scope and technical contribution
New title: Finite-error residual certificates for one-port vector network analyser calibration with uncertain nonideal standards.
Target: Measurement Science and Technology; subscription route. No actual submission or acceptance is claimed.

At a fixed frequency h(x)=(a+b*x)/(1-c*x), with |c|<=S and passive |x|<=1. Standard i has true coefficient alpha_i+delta_i, |delta_i|<=rho_i, and observation m_i=h(alpha_i+delta_i)+eta_i, |eta_i|<=e_i. Let A have rows [1,alpha_i,m_i*alpha_i], K=A^-1, theta_hat=K*m. With r=A(theta-theta_hat),
r_i=-delta_i*(b+m_i*c)-eta_i*(1-c*(alpha_i+delta_i)).
Define f_i=rho_i*|b_hat+m_i*c_hat|+e_i*(1+S*(|alpha_i|+rho_i)), M_ij=rho_i*|([0,1,m_i]K)_j|. Then |r|<=f+M|r|. If max row sum of M<1, E=(I-M)^-1*f bounds |r|. This retains a particular correlated coefficient combination in observation coordinates. Comparison-matrix bounds and centered-form theory are established; no new general theorem is claimed.

Let D=b_hat+y*c_hat nonzero, x_hat=(y-a_hat)/D, v0=[1,0,0]K, v1=[0,1,y]K. The exact DUT identity yields |D|*|x_hat-x|<=e_y*(1+S*|x|)+sum E_i*|v0_i+x*v1_i|. Passivity and local triangle inequalities give sufficient radii B0, B1 and B2. Retain the smallest valid radius and passive-only cap 1+|x_hat|. B0 does not require denominator separation across the relaxed rational input product. A failed contraction or a singular nominal estimate is not evidence of inconsistency.

## Results
288 independently generated synthetic specimens, 12 cells with 24 replicates; tracking magnitudes .025,.15,.8; observation disk radii .0005,.006; standard disk radii .002,.025; 3 nonideal standard geometries; S=.4, seed 271129. Exact rational computations, directed 1e-24 magnitude bounds. 2016 input constraints and 288 truth checks rechecked; 321 stored best witnesses rechecked; max truth-to-residual ratio .6702746161764942. No discrepancies over 1e-12 in residual readback. A separate one-level exact subdivision re-evaluated all 321 cases and checked 288 truth constraints.

| method | pooled median physical radius | count <=.03 |
|---|---:|---:|
| parameter box | .2111477878052367 | 38 |
| semi-centred | .08621602692572655 | 62 |
| stronger second-order centred | .08083615235499467 | 65 |
| exact one-level subdivision | .08621602692572655 | 62 |
| residual | .09452475957714068 | 52 |
| hybrid | .08083615235499467 | 65 |

All methods include the passive cap or fallback. Residual was smaller than parameter box in 275/288, than second-order in 37/288, than subdivision in 51/288. Generic denominator test: 249/288 finite; of 39 failures, 27 received residual radius smaller than passive-only cap. Weak tracking (96 cases): second-order median .803550450820857, residual .6650253899970978, hybrid .6549244973326955, no cases <=.03. Exact residual median runtime ~2.36 ms, parameter box 1.71 ms, semi-centred 4.03 ms, second-order combined ~128 ms, exact subdivision ~110 ms on one implementation/host. No general speed or performance superiority claim.

## Third-party measurement case
Source: scikit-rf One Port Tiered Calibration, https://scikit-rf.readthedocs.io/en/latest/examples/metrology/One%20Port%20Tiered%20Calibration.html . 11 fixed frequency points from 500–750 GHz in steps of 25 GHz. Calibrate short/load/delay short; held-out radiating open. Median discrepancy from nominal .04376717278093457. Three hypothetical (e,rho) scenarios (.002,.002),(.01,.01),(.025,.02), assumed S=.8, 33 evaluations. Hybrid encloses nominal coefficient in 0/11, 8/11, 11/11 respectively. Residual 0/11,9/11,11/11. Nominal coefficient is not traceable ground truth; no deterministic input radii were established for this instrument. No original author-collected physical data. Provenance and BSD notice in local package.

## Submission decision
Freeze this focused manuscript revision; do not restart open-ended research. Technical preparation complete for author review, not an assertion of publication readiness or originality against all literature. Final author approval and declarations still required. Editors may ask for calibrated physical evidence. The public-data example is sensitivity analysis, not experimental calibration validation. Prior art: Lin and Rokne (1992), DOI 10.1016/0377-0427(92)90141-J; Rohn (1994), A perturbation theorem for linear equations; Stumper (2003), DOI 10.5194/ars-1-1-2003; Zeier et al. (2025), DOI 10.3390/metrology5040072. The new candidate contribution is RF-specific residual propagation, not invention of centred forms or comparison matrices. IOP AI disclosure is included in the manuscript. No further generic simulations are proposed.
