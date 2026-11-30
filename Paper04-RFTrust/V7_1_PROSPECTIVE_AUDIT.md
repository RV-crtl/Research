# RFTrust V7.1 — completed prospective experiment audit

Status: both hardware sessions completed; experimental audit passed with explicitly retained quality exclusions. Manuscript not yet authorised for submission.

## Protocol
Frozen V7.1, L=0.0025 dB/dB, delta=0.020 dB, tolerance=0.050 dB; four paired blocks per frequency, alternating baseline order. No retuning or threshold relaxation.

| Metric | 920 MHz | 2400 MHz |
|---|---:|---:|
| Captures | 288 | 189 |
| Raw frames independently refitted | 1728 | 1134 |
| Max amplitude replay discrepancy (dB) | 4.547473508864641e-13 | 4.973799150320701e-13 |
| RX readbacks | 288 | 189 |
| TX readbacks | 280 | 181 |
| Selected source rows (1-based, every block) | 1,4,6 | 1,5 |
| Accepted predictions | 60 | 36 |
| Scorable predictions | 59 | 36 |
| Covered scorable predictions | 59 | 36 |
| Observed tolerance violations | 0 | 0 |
| RMSE (dB) | 0.008946829521185976 | 0.006783696072083904 |
| Max absolute error (dB) | 0.0428735416286727 | 0.0171526154957924 |
| Sparse/full capture count per block | 19/34 | 13/22 |
| Valid timing pairs | 3/4 | 4/4 |
| Valid-pair acquisition duration reduction | 42.6925% | 38.5195% |
| All-pair duration reduction | 42.0932% | 38.5195% |

Independent audit checked ZIP CRC, frozen configuration, raw tone amplitudes and residual SNR, cell median/SD and quality flags, retained and warm-up lengths/overruns, TX/RX readbacks and bracketing flags, minimum row count and secondary radius against exhaustive enumeration, reconstructed calibration matrices, plan/freeze/decision/validation chronological ordering, recalculated envelope bounds and comparator results, score flags and phase capture counts. MATLAB proprietary table objects in MAT files were not decoded; their CSV exports were independently recomputed from the raw-linked calibration matrix. No retained-frame overrun, clipping or TX underrun increments; discarded warm-up transport events occurred and are retained.

920 MHz block 4 case 233 (full_grid) and case 274 (validation): TX gain 50 dB, digital amplitude 0.6, RX gain 70 dB; frame SD 0.154307 and 0.192376 dB respectively, exceeding frozen 0.15 dB cell limit. Do not count missing target as success or failure of interval coverage. Exclude this pair from primary quality-valid timing; show all-pair sensitivity. No claim of demonstrated runtime fallback under actual fault conditions.

Constant comparator, same adaptive anchor budget, retrospectively accepts 50/60 (49 scorable, all covered) at 920 MHz and 36/36 at 2400 MHz. Endpoint comparator accepts 54/72 (53 scorable, all covered) at 920 MHz and 36/36 at 2400 MHz. Endpoint has different target set; avoid direct unqualified acceptance count comparison. Adaptive and endpoint policies identical at 2400 MHz. Both experiments use one hardware pair, one session per frequency; no population-level reliability or absolute metrology claim.

## Original archive SHA-256
- 920 MHz: 46cd8d9164015c77f4889860f730a526c534d9440c58561902950b364c7e9adc
- 2400 MHz: aef70f5867b5b9e27b2497a19fe906a27288202829d3d56292cf872f4905c52d

Raw archives retained separately for author privacy/ownership review and eventual Zenodo deposition. No raw archives, hardware serials or manuscript uploaded in this update. Next: final analysis, bounded claims, reproducibility archive, editorial assessment, then submission decision. No additional acquisition required solely to erase the rejected observations.
