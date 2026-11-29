# Paper 1 — certified finite-error enclosures for one-port VNA calibration

**Frozen manuscript candidate; not submitted or independently author-approved.** Publication-focused continuation of P02.

- [Full LaTeX manuscript](manuscript.tex) — abstract, literature context, proofs, methods, numerical results, limitations, references and AI disclosure.
- [Submission checklist and journal decision](SUBMISSION.md).
- [Exact bound implementation](exact_bounds.js), [full results](results/exact_bounds.csv), [static inputs](results/stress_inputs.csv), [summary](results/summary.csv), [verification](results/verification.json).

Reproduce using Node.js (no packages): run node exact_bounds.js in this folder. Requires adjacent stage2/results/runs.csv. The algorithm body executed successfully; CLI wrapper and LaTeX compilation have not been tested locally. Integer upper/lower units in CSV are authoritative. Upstream time-dependent input radius generation is not outward-rounded. All data are synthetic. Lower witnesses concern the relaxed disk product, not necessarily physical states.

| Metric | Result |
|---|---:|
| Time-dependent median centred radius | 0.019237 |
| Time-dependent median disk radius | 0.049452 |
| Time-dependent median uncentred radius | 0.034526 |
| Median upper / attainable lower | 1.03274 |
| Maximum time-dependent ratio | 1.19216 |
| Static finite centred certificates | 760/900 |
| Static finite disk baseline | 600/900 |
| Static maximum upper/lower ratio | 86.0683 |
| Total finite certificates | 3160/3300 |
| Exact serialized truth exclusions on accepted certificates | 0 |
| Exact static input checks | 3600/3600 |

Full-text comparison against the closest literature and independent author verification are mandatory before submission. No new hardware design approved.
