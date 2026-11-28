# CircuitCert P05 Stage 2

Numerical research prototype. No hardware data. Python 3.11+ recommended; pinned packages from execution environment (use a compatible Python version). Run from this directory:

```
python -m pip install -r requirements.txt
python run.py
python refine.py
python joint.py
python hull_refine.py
python stress.py
python verify.py
```

`run.py`: 248 specimens x 6 methods, 8 distinct queries per run, 32 pre-generated candidate responses/specimen. Same specimens for paired comparisons. RC2 and RLC2 use three partitions per component, RC3 uses two. `joint.py`: compares five schedules after joint convex screening (1240 records). `refine.py`: predetermined RC3 subset of 26 specimens x two enclosure methods, bounded subdivision. `hull_refine.py`: bounded joint hull subdivision on predetermined RC3 subset, no improvement. `stress.py`: 62 in-model gain/phase cases, 60 out-of-model two-fault cases. `verify.py`: independent exact rational matrix product enclosure check. Data and summaries are in results/. Timing is illustrative host Python timing, not embedded latency; excludes offline precomputation. Stage 2 remains exploratory; the same cases were used during development and evaluation. No claim of publication-ready originality, global optimisation superiority or hardware performance.

Results: diverse D-optimal + joint screening 199/248 unique; adaptive envelope + joint screening 196/248; fixed-load D-optimal + joint 72/248. No in-model true hypotheses excluded. Out-of-model stress revealed 4/60 wrong singleton hypotheses; never interpret a singleton as unconditional diagnosis. See THEORY.md and PRIOR_ART.md.
