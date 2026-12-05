# RydbergMed
Independent theoretical and computational research on Rydberg-enabled biomedical electromagnetic measurement, including THz imaging and RF phantom dosimetry.

Status: Stage 13 — bounded-error limits of dielectric-diversity dosimetry, 2026-12-05. Computational author-review manuscript; no submission or experimental validation. No claim of medical diagnostic accuracy or quantum superiority.

## Evidence and reproducibility
- 2020 Downes et al., Physical Review X 10, 011027: https://doi.org/10.1103/PhysRevX.10.011027 ; dataset https://doi.org/10.15128/r16w924b81j.
- 2023 Downes et al., New Journal of Physics 25, 035002: https://doi.org/10.1088/1367-2630/acb80c ; dataset https://doi.org/10.15128/r22b88qc22x.
- Fitzgerald et al. tissue model: https://doi.org/10.1371/journal.pone.0099291.
- Bowman et al. tissue spectroscopy: https://doi.org/10.1117/1.JMI.6.2.023501.

Original third-party data and scripts are intentionally not redistributed here. Obtain original datasets from the DOI links and respect their respective licences. Run stage6/reproduce_core.py with the paths of the extracted original files. The full prior-stage archives, detailed reanalysis, and local extraction scripts are maintained in the accompanying local research bundle; this initial GitHub commit contains the core analysis, provenance and result summary, not every binary artifact.

## Research history
Stage 1: analytical dielectric and layered reflection calculations, candidate Cs frequencies, calibration identifiability.
Stage 2: fixed-time spectral and exposure optimisation, approximate cross-study spectra.
Stage 3: effective nonlinear receiver, one/two-reference comparison and Gaussian spatial model.
Stage 4: unified acquisition budget and data/ARC local runner.
Stage 5: user-executed ARC 3.10.2 atlas and selective experimental extraction.
Stage 6: reproduce published sensitivity, fit response and linewidth, measure binned spatial covariance and held-out reference subtraction.

Stage 7: independent 2023 Figure 13 reconstruction, empirical branch ambiguity, two-exposure feasibility and leakage-constrained reference correction. See [stage7](stage7/README.md).

Stage 8: matched-budget empirical inverse reconstruction, cross-calibration intersections, conditional biomedical task limits and manuscript working draft. See [stage8](stage8/README.md).

Stage 9: finite-design maximin illumination allocation, dual upper-bound check, Gaussian two-point estimation failure bound and operational candidate-hull evaluation. See [stage9](stage9/README.md).

Stage 10: exact-anchor ambiguity witness, continuous illumination-range identifiability bound and calibration-gap design requirement. See [stage10](stage10/README.md).

Stage 11: dielectric-diversity RF dosimetry for hyperthermia phantom QA; joint complex permittivity and field inversion, conditioning and uncertainty tradeoffs. See [stage11](stage11/README.md). Earlier THz work preserved.

Stage 12: complex liquid-jacket diversity, three-state passive-domain identifiability, fixed-budget SAR noise conditioning, synthetic inversion and finite-wavelength centre-field stress checks. See [stage12](stage12/README.md). Public-data-grounded computational study; no new probe measurements.

Stage 13: exact bounded-error host feasibility, conditional minimax SAR intervals, estimator-independent global ambiguity criterion, 16-state high-precision witness, source-fit stress and manuscript. See [stage13](stage13/README.md).

## Critical limitations
Camera datasets are not clinical data. Do not equate sensitivity camera results with high-speed camera performance. Noise covariance uses fixed 200 ms exposures; temporal scaling and native-pixel noise are unverified. Reference subtraction has not been tested on local tissue contrast and can suppress true common signals. Biological variability and fair conventional-system comparison remain outstanding. No original atomic laboratory experiment performed.
