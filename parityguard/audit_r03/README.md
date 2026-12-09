# R03 — numerical and antenna feasibility audit
2026-12-09. Nine completed openEMS simulations, 4509 complex reflection samples and 36 far-field exports. All logs reached the requested -40 dB energy stopping criterion and exited with code zero. The input impedance and S11 are internally consistent; the port-power identity is algebraic and does not establish independent energy conservation.

D01–D04 have identical exported X/Y/Z arrays, 109/125/61 lines and 831125 solver-reported cells. Nominal global S11 minima are at 3.370 GHz; perturbed minima at 3.360 GHz. Compared with the 120/125 MHz automatic-grid shifts in R02, the fixed-grid shift is 10 MHz for both geometries. This is evidence of mesh-policy contamination, not proof of convergence or an exact physical shift.

The notched variant's odd-power fraction is slightly lower at 3.30, 3.40 and 3.55 GHz but higher at 3.80 GHz. The finite-step incident-voltage-normalised odd-field sensitivity is approximately 3%, 7%, 3% lower and 14% higher respectively. One positive perturbation at 0.2 mm half-extent does not establish a derivative or higher-order scaling. The 3.55 GHz cases are poorly matched; do not confuse odd fraction with realised unwanted radiation or useful-band robustness.

No screening geometry reaches -10 dB in 3.30–3.80 GHz. S04 achieves -8.956 dB at 3.555 GHz, 6.385 dBi peak realised gain and 0.9425 simulated radiation efficiency at 3.55 GHz (PEC/lumped-feed model). The retuned R02 control T01 remains the better matched reference. R04 screens matching before more expensive robust geometry studies.

The ideal matching table represents lossless series reactance calculations using existing port impedances, not FDTD simulations of a matching circuit. The search maximises contiguous in-band -10 dB coverage over a discrete component grid; no case covers the entire 500 MHz band.

Source archive: RETURN_R03.zip, SHA-256 12217317b684c8ec8ea2e6437687fb4382cd4819e2ab619848fc5198a96057a8. These tables are rounded summaries; raw NPZ/XML, plots, and full-precision audit are retained in the local/ChatGPT archive. Personal machine logs are excluded from GitHub.
