# Reference subtraction: signal-retention control
The within-power noise suppression result is not a detector sensitivity gain. In the actual global attenuation sweep, target and reference illumination change together. For the central and 40-bin-offset 21x21 ROIs, low-power through-origin signal slopes are 1.379881 and 1.401699 counts/fW. Coefficients trained on low-power within-group residuals are 0.928593 (off) and 0.944253 (on). Applying those coefficients to the common global illumination response retains only 5.67% and 4.08% respectively of the target slope. A sample-only signal and genuinely invariant reference require a different geometry and independent validation.

Conditional noise SD reductions for coefficient trained on all ten low-power settings:
state,low (in-sample),middle (held-out),high (held-out)
off,9.43,38.02,21.09
on,9.94,43.69,7.35

These results describe within-power residuals, not total noise, absolute accuracy, or preserved medical contrast. No temporal scaling is inferred. The legacy NPZ n_exps field duplicates the attenuation index; exposure duration is taken from Params.txt.
