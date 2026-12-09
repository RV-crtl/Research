# ParityGuard (R07)
**Status:** exploratory antenna research, 2026-12-09. R01–R04 full-wave openEMS campaigns completed; R05 prepared, native execution pending. No publication-ready design, confirmed novelty, experimental validation or HFSS research results are claimed.

## Objective
Develop a passive planar antenna with competitive impedance bandwidth and reduced first-order sensitivity of symmetry-breaking radiation to antisymmetric manufacturing perturbations. Initial operating band: 3.30–3.80 GHz; 3.55 GHz nominal centre. The 500 MHz bandwidth goal is a stretch objective, not an achieved result.

## Results and decisions
- R01: B01 rectangular patch, B02 strips, B03 C-resonators, A01 notched ParityGuard. Five completed datasets including the repeated baseline; A01 matched bandwidth 61.38 MHz versus B01 67.06 MHz. B02 has a second matched resonance at 3.970 GHz.
- R02: 16 datasets (four recovered baselines and twelve new solves), 8,016 complex reflection samples and 64 frequency-specific far-field arrays. Retuned patch T01 remains the best screened design (71.93 MHz bandwidth, 6.87 dBi simulated peak realised gain at 3.55 GHz); T06 has 64.87 MHz and 6.35 dBi. No broadband improvement established.
- Perturbed B03 and A01 detuned by approximately 120 and 125 MHz respectively. Different mesh grids confound physical interpretation. The notched variant has slightly larger odd-radiation fractions at all three tested frequencies; no meaningful robustness advantage established.
- R03: 3.048 mm dielectric model, U-slot and stepped-slot seeds; shared-mesh diagnostic and optional mirrored perturbations. Nine native R03 solves completed (five screening, four shared-grid). Exact grid equality verified. S04 is the strongest R03 screening seed but none of the five screening cases meets -10 dB anywhere within the target band. See [R03 results](audit_r03/README.md).

- R04: twelve new geometry configurations for matching screening, followed by two data-selected radiation finalists. All 14 solves completed. E07 achieves 166.87 MHz contiguous in-band matching; F07 repeat full band 3.63342–3.81656 GHz, 183.13 MHz. See [R04 audit](audit_r04/README.md). R05 retunes the centre frequency and introduces an unstepped U-slot control and signed common-grid tip perturbations. See [R05 campaign](r05/README.md).

See [audit tables](audit_r02/) and [research notes](RESEARCH_NOTES.md). The [archive manifest](ARCHIVES.md) identifies the six original packages. This initial GitHub commit records the findings and selected audit artifacts; the full source revisions and binary datasets require the separate archive import and are not yet present here.

## Reproducibility and limits
Research solves use openEMS 0.37.0 / CSXCAD 0.7.0, PEC sheets and ideal lumped feed, with nominal dielectric parameters. HFSS Student 2025.2 automation was verified only with an educational cube; research requires an appropriate licence. Convergence of small perturbation derivatives, boundary sensitivity, realistic feed/material losses and experimental validation remain unresolved. Preserve negative results; do not present simulated performance as measurements.
