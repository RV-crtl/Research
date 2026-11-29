# Submission-focused technical review — 29 November 2026

Decision: retain P02 Paper 1 as the only active manuscript; P05 is the second candidate, not an additional concurrent development project. No further exploratory simulations unless needed to answer a concrete reviewer concern. Do not submit this revision yet.

## Completed in this review
- Reopened actual P05 theory/results and P02 manuscript, source and result files.
- Checked the algebra of P and Q, the centered numerator identity, sufficient denominator separation and first-order witness argument. These are internally consistent under the supplied disk assumptions.
- Identified directly relevant prior work: J. Rokne, Circular centered forms for rational functions in several complex variables, JCAM 41 (1992), 347–357. See https://portal.mardi4nfdi.de/wiki/Circular_centered_forms_for_rational_functions_in_several_complex_variables and https://www.academia.edu/106631908/Circular_centered_forms_for_rational_functions_in_several_complex_variables. Accessible metadata/abstract establishes the field; full text still required for exact equivalence assessment. Related https://doi.org/10.1137/0717027 and https://www.jstor.org/stable/2157086.
- Cross-checked all 3,300 existing cases with exact circular inversion followed by disk multiplication and recentering at the nominal estimate. Same median radii to binary64 numerical precision; no lower-witness exceedances. This is a cross-check of equivalent bounds, NOT a new stronger competitive baseline or independent sample.
- For weak tracking, compare only common finite cases: 600 cases, median centred 0.03718554 vs compositional 0.06513974. For polynomial baseline 760 common cases, centred 0.06608585 vs 0.11051719. All 2,400 ordinary cases: 0.01923722 vs 0.04945176 and 0.03452570.
- Updated manuscript with directly relevant circular centred form citation and narrowed claims.

## Essential remaining gates, not another research programme
1. Obtain and compare the full 1992 paper and closest finite-error VNA method. If the core formula is simply a direct specialisation, make the contribution explicitly applied metrology, and justify value through an independently reproducible case study, not a new mathematical theorem. If insufficient for research article, query editor about technical note.
2. Independently run Node commands and compile LaTeX. Check bibliographic metadata against original papers (particularly authors of covariance and VNA Tools publications), verify all numbers and exact arithmetic, critically revise and approve authorship. No local CLI or LaTeX run in this review.
3. If editor requires original measurements, collect a small genuine one-port case study with raw complex observations and independently justified disk radii. No new PCB, no fabricated experimental data. Without justified bounds, label a physical demonstration illustrative rather than certified.
4. Confirm IOP disclosure and preprint policy, affiliation, conflict/funding declarations, and subscription publication route. Measurement Science and Technology states subscription publication is free with no other charges: https://publishingsupport.iopscience.iop.org/journals/measurement-science-and-technology/about-measurement-science-technology/. IOP AI policy: https://publishingsupport.iopscience.iop.org/ethical-policy-journals/.

## Draft editor query
Dear Editors,

I am preparing a theoretical and numerical manuscript on deterministic finite-error enclosures for one-port VNA calibration. The study specialises established circular centred rational interval techniques to the calibration map, includes exact integer evaluation of the resulting bounds, and evaluates tightness against attainable perturbations on simulated calibration data. It does not claim a new instrument or experimentally demonstrated traceability. Would a methodology paper or technical design note with this scope be appropriate for Measurement Science and Technology, or would original calibrated experimental measurements be essential for consideration?

Kind regards,
[Author]

This query has not been sent. No journal submission or publication is claimed. The repo is public. P01 and P06 remain deferred.
