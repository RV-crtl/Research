# RFTrust V6 — final planned physical stage (30 November 2026)

Both sessions complete at 920 and 2400 MHz. 161 and 110 captures; 966 and 660 retained frames; 60 and 24 prospective target observations. Recomputed all 1626 raw frame amplitudes, max difference 4.974e-13 dB; verified 271 RX and 255 TX readbacks; no retained overrun, clipping, underrun increment or recovery. All 8 frozen calibration masks/matrices and 504 model predictions reproduced; recorded timestamps between last calibration and first target frame in all blocks. File consistency, not independent attestation. Total V1–V6 879 completed captures and 172818432 IQ samples, including incomplete exploratory sessions.

| Method | 920 RMSE dB | 2400 RMSE dB |
|---|---:|---:|
| Nominal | .331280 | .979912 |
| Star | .019393 | .015143 |
| Separable | .013067 | .009818 |
| Linear | .008848 | .005792 |
| Interpolation | .008411 | .005687 |
| Interval midpoint | .008837 | .007948 |

Frozen L=.0025 dB/dB, delta=.020 dB. All 84 intervals issued and contained their target. At ±.02/.05/.10 dB: 0/83/84 accepted, no observed accepted failures. No risk guarantee: 8 blocks, 2 sessions, one radio pair. Radius ranges .036721–.050256 at 920 and .024379–.041851 at 2400; maximum anchor drift .007143 dB. Posthoc required half-slack at fixed slope .015095/.015621 dB on full V6 grids. Interpolation advantage over linear only 4.94%/1.80%; simpler star meets .1 dB in all 84 observations. 2400 uses reduced selected grid, not replication of wider failed V5 preflight.

Retrospective two-outer-anchor comparator at same L/delta and target set: 14/11 calibration cells per block rather than 17/14, accepts 50/60 and 24/24 at .05 dB (74/84 vs 83/84), no interval misses. Mean radii .046366/.031457 vs .041621/.031207. Extra anchor useful at 920; little benefit on narrower 2400 grid. Not a new prospective comparison.

Mathematical scope: zero reference closure contrasts iff the log-amplitude matrix is additively separable. Row/column biases and absolute power/loss gauge are unidentifiable. Pairwise Lipschitz compatibility necessary and sufficient; extrema of classical lower/upper envelopes attainable under bounded discrepancy model, midpoint minimax. Assumptions concern observed relative amplitudes, not absolute traceability. Prior art: Milanese and Novara 2004 (doi:10.1016/j.automatica.2004.02.002); Ettus UHD power controls; NTIA automated SDR calibration; B210 measurement and gain-related studies. No claim of a new mathematical theorem or unique novelty.

Decision: close planned hardware stage; draft focused measurement-method/technical design note, not yet submission-ready. Full-text originality assessment, author verification, bibliographic metadata and journal fit remain outstanding. No more broad experiments merely to improve outcomes. Some closest full texts inaccessible. No hardware purchased.

SHA256:
- 920 original c35fdde4a964138a18fa06dcdccb47332d5997c62b48be4011c0a9b9070fd8a1
- 2400 original cdac75ce7554faa9a7d4b9a51793f5877d1aadd2c7d70521614114422b7c9016
- V6 acquisition e9776eede8760cea7934c61e33120af8cb86e29300664c03851bae20e7850fe7
- working manuscript PDF d42055c313b62765c7058450098e0625e1b0f1d2f09adc1112200b614f822389
- companion audit and manuscript ZIP 1a07330a82841eb35bed5fa4b0791274ef3307af4f2e1b8de78d4e5e8ebf999a

Original binary archives not uploaded; retain separately. Working paper has five pages, six equations, three tables. No journal submission made.
