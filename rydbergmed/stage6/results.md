# Stage 6 results: experimental reanalysis
Data: 300 binned frames (250 x 251), 30 powers, five on and five off frames per power; 200 ms per frame. Low-power cutoff 640 fW at archived bin4 calibration, ten powers. Published centre [125,125] and zero-intercept weighted regression.

- Responsivity: 1.2466397237 counts/fW.
- MDP: 190.3693 fW, matching published 190 fW; formal regression-derived error 20.9811 fW (not total calibration uncertainty; published +/-30 fW).
- Reduced chi-squared: 0.1247043.
- 2023 Gaussian linewidth: 13.754711 MHz, fit SE 0.229440 MHz.
- Rational saturation fit: gain 1411.353 counts/pW, scale 68.09953 pW, weighted RMS 1.45250, leave-one-power-out weighted RMS 1.81056.
- Exponential fit: gain 1225.029 counts/pW, scale 56.54832 pW, weighted RMS 1.34232, leave-one-power-out weighted RMS 1.63813.
- 21x21 central ROI: effective independent bin4 pixel counts 1.10569 (off), 1.10578 (on), based on within-power residuals pooled over ten low-power settings, 40 residual degrees of freedom per state.
- With reference ROI offset 40 bins, correlations 0.99436 (off), 0.99493 (on).
- Held-out alternating-power folds (five groups train, five test): weighted reference subtraction reduces target ROI SD by 9.07x and 8.97x (off); 10.48x and 9.44x (on). These are conditional within-power noise reductions, not sensitivity improvements or independent clinical observations.
- FITS frame multisets do not exactly match NPZ even after a constant centre-pixel offset of 15878 counts; no pooling as independent records.
- 2023 Fig 13 raw fluorescence arrays missing from supplied subset; local spatial mean reductions required.
