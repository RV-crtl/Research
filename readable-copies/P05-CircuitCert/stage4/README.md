# CircuitCert P05 — Stage 4

## Decision
HOLD the proposed robust measurement-selection method as a journal contribution. The mixed E-optimal baseline has higher witnessed conditional identification on the held-out subset. The certificate engine and the measurement-diversity findings remain useful; no physical instrument has been tested. No new equipment purchases are recommended at this gate.

## Reproduce (Python 3.10+)
```
python -m pip install -r requirements.txt
python stage4.py
python cover_check.py
python joint_check.py
python joint_check2.py
python verify_spice.py
python summarize.py
```
Set OPENBLAS_NUM_THREADS=1 if desired. The two joint-check scripts have identical exclusion logic; the second adds constrained SLSQP feasibility after least squares, and is the primary witness result. The earlier results are retained to document the improvement. Runtime varies by machine. `verify_spice.py --run` requires externally installed ngspice; its external execution path was NOT tested here. 64 AC decks and direct-nodal expected results are supplied. All other commands above have been executed in this environment. No hardware measurements.

## Design and assumptions
Four known passive topologies from Stage 3. Normalization G0=1 mS, omega0=100 krad/s, C0=10 nF, L0=10 mH. Independent variables are conductance, capacitance, inverse inductance, NOT resistance or inductance. Healthy component bounds [0.95,1.05], single-fault bounds [0.5,0.8] or [1.2,1.5]. Output parasitic G in [0,0.005] normalized, C in [0,0.01] normalized, load scale in [1-1/64,1+1/64]. Separate channel complex gain disks |cV-1|<=0.008 and |cI-1|<=0.012; additive disk radii 0.002 (V/V) and 0.004 (I normalized by G0 times excitation). Gains shared across queries within each channel when data are generated and witnesses checked; exclusion algorithms relax calibration independently by observation. 6 dyadic frequencies, 4 termination conductances, 2 ports = 48 candidate observations. Eight distinct observations per design. Training 24 samples per hypothesis (seed 4182026); holdout 30 per hypothesis (seed 88029). Same specimens/noise per design. Same topologies and distributions for train/test, not held-out topologies. The subset takes first two of 30 per hypothesis, 88 distinct specimens. Stage 4 deliberately restricts to healthy and single faults; multi-fault and gap conditions were only explored in previous stages. No preregistration or global optimality of sampled proxy. Nearest-training-sample classification is empirical, not an exclusion certificate. Disk screening counts are floating-point screening, not exact witnesses. Joint singleton claims are conditional on an exhaustive correct library, and witnesses do not prove real hardware follows the model.

## Outputs
- `results/designs.csv`: selected query indices, certified pair coverage
- `results/queries.csv`: query lookup (row index, zero-based)
- `results/heldout.csv`: 9240 numerical classifications and disk screening records
- `results/cases.json`: all 1320 specimens, parameters, gains and observed complex responses
- `results/separation_certificates.csv`: 523 exact-checked pair/query disjointness inequalities
- `results/cover_optimum.csv`: minimum cover of individually certifiable pairs, exhaustive smaller-set check
- `results/joint_subset_v2.csv`: final joint exclusions and exact witness results; JSON witness order physical parameters incl parasitics/load, V gain real/imag, I gain real/imag
- `results/summary.csv`, `results/joint_summary.csv`: aggregate counts
- `results/verification.txt`: direct-nodal response checks
- `spice/`: external simulation decks and expected results (not run)
- `THEORY.md`, `PRIOR_ART.md`: methodology, limitations, references.
