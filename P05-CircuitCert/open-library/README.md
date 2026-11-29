# P05 CircuitCert — incomplete fault-library study
Status: author-review working research, not submitted. 29 November 2026.

## Results and interpretation
A 3,200-specimen pilot (summary archived here) motivated a fresh benchmark. The attempted full six-topology confirmatory run exceeded the execution limit after RC2 and RC3 (320 specimens); a separate, smaller run covered RCbridge and RLCseries (64 specimens). Pooled counts are descriptive, weighted toward the two larger original topologies, not a balanced cross-topology estimate. At 48 queries, determinant screening rejected 78/96 double faults and 92/96 excess-parasitic cases, versus 48/96 and 22/96 for disk screening. For gap drift, retained singletons increased from 20/96 to 37/96. All 96 in-library generating hypotheses were retained. A nearest-neighbour reject baseline rejected 8/96 controls at 48 queries but 92/96 double faults. Joint LP eliminated one additional hypothesis in a fixed 16-case subset. Do not claim joint LP superiority or global feasibility of remaining candidates. All data synthetic.

## Reproduction
Install requirements. Run python confirm.py and python confirm.py --heldout; these use the completed subsets and same seeds as the original execution, with a small wrapper change to avoid the interrupted portion. Run python structural_example.py. The port_model source and wrapper were transferred as text; original executed source, complete case files, pilot files and logs remain in the full local evidence archive. Repository counts are transcribed from completed outputs; no GitHub CI execution claimed. The earlier Stage 4 and interval reference files are reused as matching Git blobs.
Pilot archive SHA-256: 9ddd7b427427fd5b431db9c451e5c93a8bc8797b27c1c6a19854615d18217d43.
The 3.3 MB original pilot ZIP and raw case files were not transferred by this connector; retain the full evidence ZIP separately and attach it to a repository release if needed.

## Limits
No SPICE or physical measurements. Nodal comparison is an independently formulated calculation using the same topology data, not independently acquired evidence. Sixteen exact generating-witness checks are not an exact audit of every exclusion; determinant coordinate screen uses outward-rounded interval arithmetic, disk comparisons use floating tolerance. The parallel capacitance example shows structural indistinguishability, not a new theorem. Prior work already addresses unknown faults, ambiguity and model invalidation. Target: Journal of Electronic Testing, subject to stronger evidence and personal author verification.
