# Research findings and decision log

Summary of the previously executed exploratory simulations (not newly rerun during archive import). All conclusions are subject to the assumptions in the stage-specific notes. No physical experiments or journal submissions are represented here.

| Project/stage | Main result | Decision |
|---|---|---|
| P03 stage 2 | Correlation-aware reconstruction pooled RMS 0.070324 versus balanced memory 0.182890; 0 observed certificate violations across 36,504 switching events at the stated tolerance. Metadata overhead was substantial. | Advance to scalability test |
| P03 stage 3 | Event-log (16) RMS 0.082372; hybrid (16 samples) RMS 0.053233; hybrid (128 samples) RMS 0.005107. Simpler architecture outperformed proposed method. | Hold |
| P05 stage 1 | Reconfigurable load uniquely identified 223/270 simulated cases versus 58 fixed-load and 11 unloaded. | Advance |
| P05 stage 2 | Joint certification increased unique identifications from 107 to 199 of 248 with diverse D-optimal design. Out-of-library cases exposed misleading singleton conclusions. | Advance |
| P05 stage 3 | Mixed voltage/current measurements yielded 32/32 conditional in-model identifications versus 25/32 voltage-only. One of eight out-of-model cases still admitted a misleading alternative witness. | Advance |
| P05 stage 4 | On 88 held-out cases, mixed E-optimal gave 84 witnessed unique diagnoses vs 77 for proposed robust proxy. Proposed design separated 68/224 fault pairs using its conservative disk criterion, but failed the comparative performance gate. | Hold |
| P04 stage 1 | 600 parameter-recovery simulations. Three-load diversity did not consistently improve over fixed termination repetitions at equal observation count; literature contains close prior art. | Hold original concept |

## Publication strategy

No journal submission approved on these results alone. P03 and P05 retain useful numerical platforms. P04 is an exploratory coupled electromechanical model, not a calibrated beam or finite-element experiment. Future work should identify an unmet physical measurement capability and establish originality before committing to hardware. All mathematical guarantees are conditional on the declared models, bounds and arithmetic assumptions.

## Data provenance

The original local archive is authoritative. Retrieved CSV copies are explicitly noncanonical and may contain truncated records or changed numerical representations. The complete original files are required to reproduce results.

## P02 RFRef — Stage 1 (29 November 2026)
1,200 smooth-drift in-model simulations plus 300 unmodelled transient stress trials. Timestamp-aware interpolation pooled RMSE 0.0024373 vs simple average reference scans 0.0055190. Structured global bound median radius 0.010327; 1,033/1,200 <=0.03, zero observed in-model violations. Original disk radius median 0.024382; 712/1,200 <=0.03 (per-case drift bound). Unmodelled DUT transient causes 283/300 structured bound violations; accounting for the transient restores coverage but no radius <=0.03. Conditional proceed to a single validation gate; no established novelty, formal finite-precision verification or physical validation. [Details](P02-RFRef/stage1/README.md).

## P02 RFRef — Stage 2 (29 November 2026)
Independent quadratic/tanh drift models: original order RMSE .0027723 vs nominal minimax proxy .0032640; sector enclosure reduces original median bound only .25%. Simultaneous matched pilot cancels modeled common additive transient (RMSE .0029472 vs duplicate DUT .0630479) but cannot detect DUT-only errors; 687/800 violations if that disturbance is omitted from the bound. With .08 differential allowance all observed errors covered, zero useful bounds <=.03. Hold due to limited advantage, established differential reflectometry, unverified hardware model and absent physical evidence. [Details](P02-RFRef/stage2/README.md).

## P02 Paper 1 — finite-error enclosure (29 November 2026)
Reframed as a theoretical uncertainty-propagation paper. 2,400 paired time-dependent evaluations (800 specimens) and 900 independent static stress cases. Median centred bound .019237 vs .049452 compositional disk and .034526 uncentred polynomial. Median upper/witness ratio 1.03274; maximum 1.19216. Static finite certificates 760/900, max ratio 86.07, 140 abstentions. 26,400 checked witnesses; 3,600 exact static input checks. No serialized truth exclusions for 3,160 accepted certificates. Full manuscript, integer implementation and complete datasets saved under P02-RFRef/paper1. Originality, local reproduction and author approval outstanding; no hardware or publication claim.
