# RFTrust Revision 5 — submission candidate

Technical GO for author review and submission to IOP Measurement Science and Technology as a full original research Paper. No further physical experiments required for the stated scope. Neither data deposition nor journal submission has occurred.

## Final common-target comparator analysis

All point-prediction errors below are evaluated on identical quality-valid target sets (59 at 920 MHz, 36 at 2400 MHz), including predictions rejected by the respective interval policy. Acceptance counts are on all 60/36 targets; one 920 MHz observation is unscorable.

| Method | RMSE 920 MHz (dB) | RMSE 2400 MHz (dB) | Accepted 920/2400 |
|---|---:|---:|---|
| Nominal gain | 0.314972 | 0.947711 | N/A |
| Mean transfer | 0.012806 | 0.008812 | N/A |
| Piecewise-linear interpolation | 0.009132 | 0.005731 | N/A |
| Constant interval | 0.013186 | 0.008812 | 50/60; 36/36 |
| Endpoint interval | 0.011764 | 0.006784 | 48/60; 36/36 |
| Adaptive interval | 0.008947 | 0.006784 | 60/60; 36/36 |

The earlier endpoint comparison on its own larger omitted target set (54/72 at 920 MHz) is distinct. Ordinary interpolation has lower RMSE at 2.4 GHz. Novelty is tolerance-based minimum common-row design and prospective acquisition efficiency, not universal point-estimation superiority or new general Lipschitz theory.

## Verification

Fresh V7.1 raw replay reproduced all 2,862 frame amplitudes within 5e-13 dB, all eight optimum plans and frozen interval/scoring chronology. 95/96 accepted targets scorable; all 95 contained. Two quality-rejected captures retained; seven valid timing pairs. Phase-duration reductions 42.6925% and 38.5195%, all-pair 920 MHz sensitivity 42.0932%. All 12 original session archive SHA-256 values checked. Fresh V5 raw replay completed. Fresh V6 raw replay passed 920 MHz but timed out during 2.4 GHz; previous complete V6 audit preserved. Derived analyses, 336 LP checks, 300 generated-grid and 128 experimental design checks, and 1000 additional independent Python exhaustive comparisons completed. MATLAB proprietary table objects verified via numeric arrays and CSV exports. No additional MATLAB hardware testing by assistant.

## Release status

Manuscript title: *Tolerance-driven sparse calibration for relative gain transfer in a software-defined radio measurement link*. Twelve-page LaTeX manuscript compiled and visually inspected. Final local package includes source, supplement, cover letter, 87-word novelty statement, release checklist, technical review, and Zenodo metadata. All raw archives recovered in four separate author-review collections. Author must critically review AI-assisted text/analysis, confirm authorship, rights, disclosures and data privacy, and establish actual data availability/DOI before submission. No DOI fabricated. No raw archives, device serials or unapproved preprint posted to GitHub in this update. Acceptance uncertain because of limited hardware population and potentially incremental novelty.
