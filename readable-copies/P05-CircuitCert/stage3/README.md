# CircuitCert P05 — Stage 3

Reproducible preliminary research on conditional fault diagnosis, not a publication-ready or safety-critical diagnostic product. All datasets are synthetic. Four passive network topologies, 40 distinct specimens, 32 in-model and 8 deliberately outside the finite library. Three calibration nuisance variables are jointly modelled. Tests share a fixed seed and paired noise.

## Run
Python 3.10+ with NumPy, SciPy (tested versions recorded in environment.txt). On Windows:

    python -m venv .venv
    .\.venv\Scripts\python.exe -m pip install -r requirements.txt
    .\.venv\Scripts\python.exe stage3.py
    .\.venv\Scripts\python.exe polynomial.py
    .\.venv\Scripts\python.exe coverage.py
    .\.venv\Scripts\python.exe calibration.py
    .\.venv\Scripts\python.exe port_design.py
    .\.venv\Scripts\python.exe verify.py
    .\.venv\Scripts\python.exe spice.py

The last command creates SPICE decks only. To execute optional independent SPICE checks, install ngspice on PATH and run `python spice.py --run`. The ngspice executable was unavailable here; deck execution and output parser remain unverified. No external SPICE result is claimed. `port_model.py` is an internal experimental fork of the voltage model, not a separate run entry point.

## Results
- `runs.csv` and `cases.json`: 40 paired specimens x four numerical methods (160 rows). 25/32 in-model unique under joint certificate vs 5/32 coordinate screen; no true exclusions. Node budget for branching is small (3); comparison is not against a fully developed commercial solver.
- `polynomial_checks.csv`: 13 unwitnessed survivors; no new exclusions by squared residual Bernstein; differential evolution found 3 more exact witnesses. `cases_extended.json` stores witnesses.
- `coverage.csv`: full-domain component status tests; 23 of 200 statuses certified, no complete status vector. No cap on fault count inside the declared normalized parameter domain.
- `calibration.csv`: shared calibration 25/32 vs independently relaxed calibration 18/32; independent relaxation minimizes each residual coordinate over calibration vertices and is deliberately conservative.
- `port_design.csv`: paired 8 complex observations (4 voltage + 4 normalized input-current) vs 8 voltage, common complex calibration, same absolute normalized noise; 32/32 in-model correct conditional singleton vs 25/32, 7/8 out-of-model inconsistencies, one out-of-model singleton with genuine compatible model witness. Fixed design selected after inspecting voltage-only results; not held-out confirmation.
- `verification.txt`: replay of exact rational witness tests and interpolation checks.
- `spice/`: 64 generated decks, physical scaling, expected outputs (not measured). These are optional independent tool validation inputs.

`THEORY.md` details assumptions and proofs. `PRIOR_ART.md` details the incomplete novelty audit. Results have no implications for arbitrary circuits or actual field fault rates. The experiments are exploratory, with only eight in-model specimens per topology. No hardware purchase or submission is approved solely from these results.
