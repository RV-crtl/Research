# CircuitCert — P05 Stage 1

Exploratory feasibility study, 29 November 2026. NOT a publication-ready method. No physical experiments were performed.

## Reproduce
Python 3.10+; `pip install -r requirements.txt`; run `python run.py`, then `python verify.py`. The fixed seed is 20261129. Runtime and numerical optimisation can vary by platform. `results/runs.csv` contains every simulated specimen, measurement, retained class and comparator outcome. The common seed and paired designs permit direct comparison. `summary.csv` aggregates by design and error bound. `checks.txt` compares independent nodal analysis and polynomial response. `exact_checks.txt` verifies every simulated true parameter and every measurement inequality in rational arithmetic. `run.log` preserves stdout.

## Scope
Two-section RC ladder, ideal voltage source, ideal output measurement, exact known loads, positive components. Normalised resistance R0=10 kOhm, capacitance C0=10 nF, time R0*C0=100 us. Normalised w=omega*R0*C0; g=R0/Rload. Normalised parameters have nominal value 1. Healthy +/-5%; one faulty component at -50 to -20% or +20 to +50%, all others healthy. Nine mutually exclusive hypotheses, assumed exhaustive only for this test. Three designs, eight complex measurements each: four frequencies w=.2,.5,1,2 with either repeated open output, repeated g=1, or g=0 and 1. Errors bounded in complex magnitude by epsilon=0.0005, 0.002 or 0.01 relative to unit input amplitude. 270 independent generated specimens (10 per class per error level), 810 paired design cases. 54 cases per design additionally compare a local constrained least-squares fit per hypothesis. The fit residual is not an infeasibility proof and the comparison is exploratory.

## Results
Unique correct diagnoses: unloaded 11/270, fixed load 58/270, switched load 223/270. No true class excluded in any of 810 cases. A singleton is conditional on exhaustive hypotheses, correct topology, stable component values and valid uncertainty bounds; the retained class need not be proved feasible by this method. Multiple retained classes are inconclusive, not proof of actual ambiguity. No retained classes means model inconsistency. Exact rational validation applies to declared numeric inputs and the ideal model, not physical calibration. The LP solver is only a search heuristic; positive multipliers are independently checked as exact fractions against the rational inequalities and box. The disk is relaxed to a rectangle, and physical lift constraints to necessary linear inequalities. Both can cause false retention, not exclusion of an admissible class.

## Next gate
Compare against direct interval/constraint methods and stronger optimal experiment design, extend to additional circuits, uncertain loads and nuisance gain/phase, examine extra observables including input current. No hardware purchase or journal submission approved.
