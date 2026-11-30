# RFTrust — Paper 4 (30 November 2026)

Status: Full research Paper submitted to IOP Measurement Science and Technology (author confirmed 1 December 2026, Australia/Sydney). Editorial decision pending; no acceptance claimed.

## Physical experiment record
Two B210s, fixed conducted path with two nominal 30 dB attenuators in series, 920 MHz, 500 kS/s, +62.5 kHz tone. No external standard or absolute calibration claim.
- V1: 6 captures, 1,179,648 IQ samples; signal present, preflight threshold too high; cleanup defects.
- V2: 14 completed captures, 2,752,512 IQ samples; temporary invalid hardware readback on case 15; persistent receiver introduced.
- V3: 64 captures, 12,582,912 IQ samples, 32 randomized cells; all 12 closure residuals positive, max 0.03325354 dB; one operating session.
- V4: 136 captures, 26,738,688 IQ samples, all 96 randomized cells accepted, 84 closure contrasts, zero retained overrun/underrun flags, clipping or recovery attempts. Independent raw IQ audit: 816/816 frame fits, max amplitude discrepancy 4.832e-13 dB, 136 RX and 128 TX readbacks correct. Maximum closure 0.03398537 dB; matched nominal-drive maximum 0.01415019 dB; max anchor drift 0.00397580 dB. No observed closure above 0.1 dB. Nominal matched drive is not equal measured RF power, and receiver causality is not established.
- Total 220 completed captures, 43,253,760 IQ samples across V1–V4, including incomplete pilots, not independent trials.

## V4 exploratory prediction comparison
Mask three source rows at non-reference gains; fit each block on other cells. 36 heldout observations (4 blocks x 9 cells), not independent validation. Nominal RMSE 0.333593 dB; single-anchor star 0.0193942; equal-budget separable 0.0130279; equal-budget linear 0.00953867; piecewise interpolation 0.00737471. Max absolute errors respectively 0.512665, 0.0339854, 0.0271883, 0.0174530, 0.0144301 dB. Errors above 0.02 dB: 36,14,2,0,0. All models are evaluated on the same target cells. Star uses 9 calibration cells; equal-budget models 15.

## Frozen V5 protocol (before acquisition)
Eight source settings (TX gain, digital amplitude): (40,.4), (50,.4/sqrt(10)), (40,.8), (50,.8/sqrt(10)), (50,.4), (50,.8), (40,.6), (50,.6). RX gains 40/50/60/70. Per block all eight RX40 reference cells and source rows 1,3,6 at remaining RX gains (17 calibration cells); test rows 2,4,5,7,8 at remaining RX gains (15 heldout cells). Compare nominal, star (11 measurements), equal-budget separable, linear and interpolation models. No extrapolation by level models; report coverage, paired per-block/session RMSE, maximum observed error and counts over 0.02/0.05/0.1 dB. Do not tune on V5 before frozen reporting. 176 captures / 128 grid cells / 60 heldout target cells per run. Required: two separately started 920 MHz sessions with different seeds, power cycle before second. Optional 2400 MHz only with verified accessory ratings and suitable lawful conducted setup. No new hardware or increased gain/drive. Retrospective masking of fresh randomized measurements is not actual prospective omission or blind validation. No general guarantee or independent device-population claim. MATLAB V5 not executed by assistant; numerical null, perturbation, missing-data and extrapolation tests passed.

## Evidence integrity
V4 original user archive SHA256 9800166238ab12bf1d03996ae9bda8c2151180f19f4f84d3af4371484f5961dd.
V4 project SHA256 587227d63bdffa67b6c1ec46405f8cb5d5ace15397ad8cd31d4c5fd8d627e4bf.
V5 project SHA256 27d92be51df69fc9def3c7b9a18d7f08719b3e153f339c0aa61b40af852a9d32.
Full original ZIPs retained locally by author/available as chat downloads; not uploaded by this commit. This note is a summary, not the canonical raw data. Originality and practical significance remain to be established.

## Latest stage
[Independent V5 validation and frozen V6 protocol](V5_VALIDATION_AND_V6_PROTOCOL.md). The two 920 MHz sessions completed; 2.4 GHz preflight rejected 18/32 cells. The proposed interpolation has a modest RMSE advantage over equal-budget linear regression. Prospective conditional validation is next. No manuscript or submission yet.

## V6 final planned experiment
[Completed prospective validation and manuscript decision](V6_FINAL_VALIDATION.md). All 84 target observations within conditional intervals; 83/84 accepted at 0.05 dB. Two-anchor comparison and limitations documented. Hardware stage closed; manuscript review pending.

## Final editorial review
[Revision 2 audit and submission decision](EDITORIAL_REV2.md). Stronger constant-response comparison and whole-session capture accounting included. Conditional GO for a Technical Design Note; raw-data deposit and author checks remain.

## Final language revision
[Revision 3 and reproduced scientific audit](FINAL_REVISION_3.md). Final author-side submission candidate; raw data deposition and author verification pending.

## Full original research article
[Revision 4 and exact calibration-row design](FULL_ARTICLE_REV4.md). Full Paper candidate; retrospective optimisation validated; targeted prospective confirmation recommended before final public release. Dataset/preprint release pending.

## Revision 5 — final submission candidate
[Prospective V7.1 audit](V7_1_PROSPECTIVE_AUDIT.md) and [final common-target analysis and release checklist](REV5_SUBMISSION_READINESS.md). Physical experiment stage closed. 95/95 scorable accepted targets contained, one unscorable; actual quality-valid paired phase-duration reductions 42.7% and 38.5%. No publication or DOI yet.

## Editorially reviewed article
The article has been reorganised around the measurement problem, conditional transfer model, minimum-row design, experimental methods and prospective results. Detailed earlier comparisons are retained as supplementary evidence; internal acquisition version identifiers are confined to archival provenance. The 95 scorable accepted targets, seven quality-valid timing pairs and two rejected measurements remain unchanged. No public manuscript, dataset release or submission has been performed in this update.

## Journal submission — 1 December 2026
Author confirms submission of *Tolerance-driven sparse calibration for relative gain transfer in a software-defined radio measurement link* to Measurement Science and Technology as a full Paper. Editorial assessment pending. Manuscript identifier and confirmation email not independently checked. Zenodo dataset and preprint release status awaits public DOI verification. No new experiments planned unless scientifically justified by peer review.
