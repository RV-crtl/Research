# StateWeave DSP — P03 stage 2 research prototype

**Status:** Numerical feasibility only; not a publication-ready or embedded-validated method. 29 November 2026 research programme.

## Reproduction
Python 3.10+ recommended. Install numpy, scipy, pandas, matplotlib (`pip install -r requirements.txt`). From this directory:

```sh
python study.py
python correlated.py
python verify.py
python event_test.py
python summarize.py
```

All CSVs and PNGs were generated from these scripts; input signals are synthetic, deterministic seeded sequences, not measurements. The full-order reference bank processes identical input continuously and emits the requested mode's correct output. No downloaded dataset is needed. `study.py` checks each state-space realization against independent SOS frequency responses. `verify.py` independently propagates 4096-sample weighted history kernels, checks event-only Gramian updates, and evaluates constructed worst-case histories. `event_test.py` checks agreement between event-only and per-sample implementations. `correlated.py` exposes `run_corr(..., event_only=True)`; the main benchmark uses the per-sample implementation. No firmware is included. See `docs/theory.md` and `docs/prior_art.md`.

## Results
- 216 scenarios: 3 filter banks x 3 shared memory dimensions x 4 dwell times x 3 input types x 2 seeds. Six methods, 1296 runs of 512 samples each. All methods use the same input and schedule per scenario; full-bank output is the reference, not counted as a method. Additional precision, kernel and event-only checks are separate.
- `results/runs.csv`: five original methods. `results/correlated_runs.csv`: sixth method. `results/all_methods_summary.csv`: pooled RMS and other aggregate statistics. `results/correlated_paired.csv`: matched per-run ratios. `results/independent_checks.csv`: finite-kernel verification. `results/precision.csv` and `results/correlated_precision.csv`: float32 sensitivity checks (not roundoff certificates). `results/event_only_checks.csv`: event-only agreement. All logs are numerical research evidence, not physical measurements.
- The correlation-aware method uses the actual outgoing state as an exact linear measurement of past input, not as a noisy proxy for the ideal outgoing state. Its error bound is optimal for the retained linear observations over the ideal weighted-history ball (not over every more restrictive physical input model). The projection and Gramian identities are established mathematics; novelty of the combination is unconfirmed.

## Critical limitations
- Same shared-memory dimension and active filter state does NOT mean same total RAM, computation or model storage. The correlation-aware method maintains cross-Gramian metadata and fixed model matrices; full-bank processing can be cheaper or exact for small banks. No timing or RAM advantage is established.
- The numerical eigenvalue cut discards weak directions. The ideal certificate assumes exact arithmetic and exact model coefficients. Floating-point checks do not certify quantization. Clamping negative residual energies in the prototype is not a valid substitute for a verified numerical bound; production code must use explicit error margins or fail closed.
- Only three curated banks, two seeds, one forgetting factor (.999), and a few stationary signal types. No independent test set, measurement hardware, uncertainty about physical coefficients, or full published transient-cancellation / optimal rational approximation baseline. No hypothesis test or population-level significance claim is justified.
- No arbitrary closed-loop stability claim: this concerns reconstruction errors in a feedforward bank. Repeated switching bound applies to zero-consistent initial state, exact arithmetic, stable filter/memory poles and bounded input; unmodeled dynamics excluded.
- Publication gate: modify for practical overhead and establish differentiated contribution against closest full text before committing to firmware and submission. IEEE TSP is an aspirational target, not an acceptance prediction.
