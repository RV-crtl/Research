# RFTrust — final internal editorial review, Revision 2

30 November 2026. Conditional GO for author verification and editorial consideration as a Measurement Science and Technology Technical Design Note. No submission, public raw-data deposit, or new measurements made. This is an AI-assisted author-side review, not independent peer review.

Re-ran V5 raw audit (388 captures, 2328 frames) and V6 (271 captures, 1626 frames, 504 predictions); all reproduced. Added 336 LP endpoint checks on frozen and constant response intervals; agreement within 1e-8 dB. Original V6 predictions unchanged. All 84 contained; 83 accepted at radius <=.05 dB, none at .02.

Stronger retrospective constant-response comparator: L=0, V5 maximum required discrepancy .027946458 dB rounded to .028 dB, same 17/14 calibration cells. 82/84 accepted at .05 dB (60/60 at 920, 22/24 at 2400), zero observed interval misses. At same .020 dB discrepancy, 80 intervals issued, 2 interval misses, 4 targets abstained for incompatible calibration; no issued point error >.05. Doubling slope to .005 at .020 dB accepts 60/84, no misses. Two-endpoint comparator 74/84. These are retrospective comparisons, not prospective tests. No universal advantage for amplitude adaptation.

Conservative counterfactual capture accounting: omitting only conditionally accepted targets while preserving V6 preflight, noise and anchors yields 102/161 captures (36.65% reduction) at 920 and 86/110 (21.82%) at 2400; not observed runtime saving or tested operational omission. Max all-pairs closure .0503467/.0437282 dB. Original 46.875%/30% grid reduction excludes overhead and fallback.

Revised paper: 5 pages, 7 numbered equations, 3 tables, 1 two-panel figure, 7 references, 2425 extracted words including references. Explicitly cites established McShane/set-membership mathematics and prior SDR calibration. Main residual risk incremental novelty and limited generalisation: same fixed radio pair/path, different source grids across frequencies, empirical assumptions, no absolute accuracy or failure-probability claim. Stronger constant baseline nearly matches proposed acceptance. No more broad hardware tests warranted for the narrow claims. Some full texts inaccessible; no exhaustive originality/similarity screen.

IOP Technical Design Note normally <=2500 words, novelty statement <100 words (75 prepared), free subscription route. Raw captures exceed 50 MB each/150 MB combined journal file limits; compact supplement includes derived data, scripts, original acquisition projects, hashes and instructions for separate deposit of author-retained originals. No DOI or full raw transfer yet; author must review privacy (serials/timestamps), confirm data access and declarations, and personally validate work. Actual manuscript states intended deposition, not completed.

Author downloads:
- RFTrust_Manuscript_Rev2.pdf eb14e8e0c6d3f09d02fc899df05162d9b91c394d136b6c1142584131942e3c55
- RFTrust_Manuscript_LaTeX_Rev2.zip 18b4d1377dc7bdda0922366e0cc11c2fd8640bdfaded11110ad8fd85ddfd4475
- RFTrust_Supplementary_Rev2.zip a926cbcef2704b7e3988742b3efad5a0aa39973b2bc32997aba01c9e52f0beb2
- RFTrust_MST_Submission_Rev2.zip 24fa8ef0ceee15f9ada1fc39c696fe32c355ad32004b507008bdfa05b7e1c0a7

Only summary and checksums committed; no raw archives or final binaries transferred.
