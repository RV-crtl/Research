# Certified conditional uniqueness in incomplete analogue circuit fault dictionaries: a bounded-error numerical study

Ryan N. Verghese — Independent Researcher, Australia

**Research archive, 29 November 2026. Superseded for submission by the six-page LaTeX/PDF author-review package described in FINAL_SUBMISSION.md. Not submitted, not peer-reviewed.**

## Abstract
Fault dictionaries restrict diagnostic decisions to anticipated circuit conditions. A unique surviving dictionary entry is often useful, but does not demonstrate that the underlying circuit belongs to the dictionary. This work studies the interaction between measurement diversity, outer-enclosure tightness and incomplete analogue circuit fault libraries. We compare disk screening, determinant-residual coordinate screening, and an empirical nearest-neighbour rejection baseline on fresh simulated passive circuit specimens with bounded receiver errors. At 48 measurement configurations, the determinant screen rejected 78/96 double-fault cases and 92/96 excess-parasitic cases, versus 48/96 and 22/96 for disk screening; both retained every generating in-library hypothesis in 96 controls. Intermediate drift yielded 37/96 retained singleton hypotheses under determinant screening versus 20/96 under disk screening. An exact parallel-capacitance equivalence illustrates structural indistinguishability. A small additional joint linear-programming comparison produced only one further exclusion in 16 selected-by-index cases. Full modified-nodal fitting across all 4,160 specimen–hypothesis pairs yielded 112 exactly checked feasible witnesses. For three intermediate-drift specimens, exact vertex certificates excluded every competing dictionary entry, even though the generating parameter lay outside the assigned severity interval. The results support reporting library consistency separately from physical severity identification, not universal superiority or experimental instrument accuracy.

Keywords: analogue circuit diagnosis; fault dictionary; set membership; model invalidation; bounded uncertainty; ambiguity.

## 1 Introduction
Simulation-before-test approaches construct signatures for anticipated faults. Unknown-fault rejection, overlapping fault classes and multiple solutions are already established research concerns [1–5]. Set-membership fault identification and model invalidation likewise predate this work [6–8]. Accordingly, this study does not propose unknown-fault rejection as a new idea. Its question is narrower: on identical observations, can tighter outer screening reduce a library to a singleton for circuits generated outside it, even while improving rejection for other fault families? A second question concerns the limits imposed by terminal-equivalent physical parameters.

The contribution is an application-specific numerical comparison with three-outcome accounting (empty, singleton, multiple), a separate empirical rejection baseline and an exact illustrative non-identifiability example. The work is not a new general model-invalidation theorem.

## 2 Measurement model and interpretation
At each positive normalized angular frequency w and nonnegative output loading g, drive an ideal unit-voltage input and measure output voltage or input current. Branch admittances are G, jwC or -j(1/L)/w. Assemble the internal nodal matrix A, excitation vector b and total input admittance t. Internal node voltages satisfy Av=b; the responses are H_V=v_out and H_I=t-b^T v. Cramer's rule and the bordered determinant give H=N/D with D=det(A). For input current N=det([[A,b],[b^T,t]]), while for voltage N replaces the output column of A by b. Every branch or load contributes a rank-one update to the relevant nodal or full admittance matrix; each determinant is affine in each admittance parameter when the others are fixed. This is the basis of the vertex enclosure.

The measurement equation is y_q=c_p H_q(x)+e_q, with channel-specific complex gain c_p shared across measurements of that channel, |c_p-1|<=gamma_p and |e_q|<=epsilon_p. The two channel bounds are gamma=(0.008,0.012) and epsilon=(0.002,0.004). The physical parameter vector x consists of component coordinates, added output parasitic conductance and capacitance, and a load-scale factor. All declared bounds are conditional modelling assumptions, not calibrated uncertainties.

A dictionary contains a healthy box and two fault boxes per component. Nonfault components lie in [0.95,1.05]; a low fault lies in [0.5,0.8], high in [1.2,1.5]. Parasitics are in [0,0.005] and [0,0.01]; load scale is within 1 +/- 1/64. For each hypothesis define feasibility as existence of common x and channel gains meeting all measurement bounds. An outer screen retains every truly feasible hypothesis if its enclosure assumptions hold. Retention does not establish feasibility; a singleton does not establish dictionary membership of the generating circuit.

## 3 Screening and comparators
For each hypothesis and query, a disk enclosure of H is formed using interval-evaluated determinant vertices, a positive lower bound on a rotated denominator projection, and upper bounds on |N-H_center D|. A bound on channel gain error and additive error inflates the disk. If the projection lower bound fails the disk radius is infinite. The implemented disk test uses a 1e-12 floating-point comparison tolerance.

For the determinant screen, the triangle inequality gives |H-y| <= r=(gamma |y|+epsilon)/(1-gamma). This independently relaxes the shared gain across queries, so it is necessary but generally not sufficient. Consequently |N-yD| <= r|D|. For each of eight linear directions in the complex plane (real, imaginary and diagonal signed sums), bound the corresponding residual minus a conservative upper bound on the right-hand side at all vertices, using outward-rounded arithmetic. If the minimum of a lower bound is positive, exclude that hypothesis. No denominator division is needed for this residual test; a physical response requires D nonzero. Directional right-hand sides use direction norm 1 or sqrt(2). Multi-affinity permits interpolation using common nonnegative vertex weights summing to one; hence joint LP can reject a hypothesis if a nonnegative combination of the directional inequalities has positive lower margin at every vertex. Exact rational arithmetic checks the returned positive LP combination. LP feasibility is a relaxation, not a physical witness.

For a non-guaranteed baseline, 32 synthetic training signatures per dictionary entry are generated separately from 32 calibration signatures per entry. The feature vector concatenates real and imaginary responses scaled by channel epsilon. Minimum Euclidean distance to training signatures determines the nearest candidate. The higher empirical 95th percentile of calibration distances sets the rejection threshold separately for each topology and budget. This is a simple empirical comparator, not a state-of-the-art classifier or a calibrated population guarantee.

## 4 Experimental design
The exploratory pilot comprised 3,200 specimens across RC2, RC3, RCmesh and RLCmesh and 38,400 screen records, including repeated measurement-set extensions. The pilot is kept separate from the fresh benchmark.

Fresh data use RC2 and RC3 with 40 specimens per family per topology, plus RCbridge and RLCseries with eight per family per topology. The latter two topologies were absent from the pilot. The larger originally attempted six-topology run was interrupted after RC2/RC3; the smaller new-topology run was a pragmatic follow-up, not a preregistered balanced test. The completed specimen count is 384, with 96 per family, and each specimen receives paired 8- and 48-query evaluations. The eight-query indices, zero-based, are 0,1,10,11,36,37,46,47 from the product of normalized frequencies 0.125,0.25,0.5,1,2,4; conductance loads 0,0.5,1,2; and voltage/current channels. No tuning of these schedules on the fresh results is reported. Seeds and topology definitions are recorded in the accompanying code. Training/calibration models are topology-specific, so the new-topology experiment assesses replication across topologies, not transfer of a learned classifier.

The four equally weighted families are dictionary controls; one intermediate drift in [0.82,0.93] or [1.07,1.18]; two distinct low/high component faults; and excess output parasitics G in [0.015,0.05], C in [0.03,0.08]. Uniform draws inside component boxes and radial sqrt(U) draws inside complex error disks generate the synthetic measurements. Out-of-library families are parameter-defined, not necessarily distinguishable by observations. No population prevalence inference is made.

The separately implemented direct nodal solve was compared against determinant responses on all 384 specimens (48 queries each), with maximum absolute disagreement 1.522e-15. This checks implementation consistency for a shared model, not independent physical accuracy. Sixteen generating witnesses (first case in each topology/family) passed exact rational residual checks. The same subset received the full-budget joint LP comparison.

## 5 Results
Counts are shown as empty/singleton/multiple, each row denominator 96. The empirical distance baseline returns only accept or reject. The pooled benchmark weights RC2 and RC3 more heavily than the smaller new-topology runs.

| Family | Queries | Disk E/S/M | Determinant E/S/M | Distance rejected |
|---|---:|---:|---:|---:|
| Known library | 8 | 0/39/57 | 0/64/32 | 7 |
| Known library | 48 | 0/49/47 | 0/77/19 | 8 |
| Gap drift | 8 | 2/9/85 | 13/18/65 | 24 |
| Gap drift | 48 | 2/20/74 | 16/37/43 | 32 |
| Double fault | 8 | 35/41/20 | 62/29/5 | 88 |
| Double fault | 48 | 48/37/11 | 78/17/1 | 92 |
| Excess parasitic | 8 | 7/24/65 | 83/11/2 | 84 |
| Excess parasitic | 48 | 22/22/52 | 92/2/2 | 71 |

All 96 generating dictionary hypotheses survived both outer screens at both budgets. The intersection screen gave the same candidate counts as the determinant screen on these cases. The distance classifier accepted and correctly classified 87/96 controls at each budget. This is not directly equivalent to candidate retention. The distance classifier rejected more double-fault and drift specimens at 48 queries but also rejected eight controls, whereas the determinant screen rejected more excess-parasitic specimens. Thresholds were calibrated separately across budgets; the distance accept/reject outcome need not be monotonic.

The increase of drift singletons from 20 to 37 is an observed failure indicator for interpreting a singleton as a generating-class diagnosis. It is not a count of proven feasible alternative faults or an estimate of field misdiagnoses. For double faults the singleton count instead fell from 37 to 17. The small new-topology subset at 48 queries rejected 11/16 double faults and 16/16 excess-parasitic specimens with determinant screening, while retaining 8/16 drift singletons. In the 16-case joint LP subset, one additional hypothesis was excluded (one RLCseries drift case), and no broad joint-LP advantage is established.

## 6 Structural indistinguishability
Consider the RC2 network with an output shunt capacitance C2 and an added parasitic capacitance Cp at the same nodes. All terminal responses depend on their sum C2+Cp. Let in-library A have C2=1, Cp=0, with all other component coordinates 1, added conductance 0, and load scale 1. Let B have C2=31/32, Cp=1/32, otherwise identical. B is excluded from every library box because Cp exceeds 0.01, but A and B have the same shunt admittance at every frequency. Their full nodal equations and terminal responses are therefore exactly identical for any applied load. The equal sum is checked in rational arithmetic; the numerical response difference across 48 queries was zero. This is a standard parallel-element equivalence, not a novel circuit theorem. It illustrates that no method restricted to these terminal observations can always reject parameter-out-of-library states while retaining their in-library equivalents.

## 7 Feasibility witnesses and exact conditional uniqueness

A full modified nodal system retaining the ideal source voltage and source-current unknown was implemented separately from the determinant forward calculation. Across all 384 benchmark specimens and 48 queries the maximum absolute response difference was 1.507e-15. Both implementations use the same synthetic topology and parameter inputs; this is not a third-party simulator or measured-data comparison.

For each of 4,160 specimen–dictionary-hypothesis pairs, bounded least squares with up to two initializations and local constrained feasibility refinement searched for component parameters and two common complex channel gains. The residual Jacobian was computed by differentiating the modified nodal system, A dv/dx = -(dA/dx)v. Candidate gains and per-query errors were checked exactly using rational arithmetic on stored binary-rational inputs. The local solver is a witness finder, not an exclusion certificate.

| Family | Specimens | No witness found | One witness found |
|---|---:|---:|---:|
| Known library | 96 | 0 | 96 |
| Intermediate drift | 96 | 80 | 16 |
| Double fault | 96 | 96 | 0 |
| Excess parasitics | 96 | 96 | 0 |

All 96 control witnesses corresponded to the generating hypothesis. In total, 112 positive witnesses passed exact verification. No conclusion of infeasibility follows from the 272 specimen-level searches without a witness.

For the three intermediate-drift cases with both one retained coordinate-screen candidate and a positive witness, all other hypotheses were rechecked using exact vertex arithmetic. For an excluded hypothesis choose a query and direction d such that every vertex v satisfies d·(N(v)-yD(v)) > ||d|| r |D(v)|, interpreting complex quantities as real two-vectors. The inequality is verified by strict positivity of the left side and exact comparison of its square against the squared right side. Multi-affine interpolation gives common convex weights for N and D, and the triangle inequality propagates the strict margin into the entire box. The radius r is independently checked to satisfy r(1-gamma)-epsilon >= gamma |y|. Thus the certificate excludes a hypothesis without relying on floating optimization failure. The positive witness supplies existence for the sole remaining hypothesis.

| Circuit | Case | True drift coordinate | Compatible fault coordinate | Competing hypotheses exactly excluded |
|---|---:|---:|---:|---:|
| RC3 | 0 | 0.8244061192 | 0.7998364047 | 12 |
| RC3 | 12 | 1.1798604986 | 1.2028963957 | 12 |
| RCbridge | 4 | 0.8280305508 | 0.799999999999985 | 10 |

The displayed decimals are rounded summaries; the certificates use the archived full numerical values. The 34 exclusions required 14,848 vertex checks. The generating circuits were also exactly verified to satisfy the observation constraints and were outside every dictionary box. These examples classify the correct component into an incorrect severity interval; they do not establish incorrect component localization. They demonstrate coexistence of an out-of-library generating state and a uniquely compatible in-library class. Cases were selected after the benchmark, so three is an existence demonstration, not a population frequency estimate.

## 8 Discussion and limitations
For bounded-model diagnostics, a more informative user interface should distinguish (i) all hypotheses screened out, (ii) multiple retained candidates and (iii) one retained candidate without verified membership. Optional feasible witnesses should be labelled conditional and distinguished from the generating circuit's actual fault. A unique feasible in-library model can still have an indistinguishable out-of-library physical counterpart.

Results are model-specific. The comparison has no third-party simulator or laboratory dataset, no deployment runtime characterization, limited new-topology sample size, simplified passive networks, hand-selected uncertainty and fault intervals, a single statistical baseline, and a small LP subset and a local rather than globally complete witness search. The original pilot was exploratory; the execution-limit adaptation means the fresh analysis is not a preregistered confirmatory experiment. Confidence intervals treating all queries as independent would be misleading. No exact audit of every numerical exclusion was undertaken. An independent circuit simulator and a physical measurement experiment or suitable measured dataset, alongside stronger competing model-invalidation and fitting baselines, are needed before submission to a selective specialist journal.

## 9 Conclusion
Tighter determinant-residual screening improves rejection for several synthetic out-of-library fault families but can increase retained singletons for intermediate drift. Three exact feasibility-and-exclusion examples demonstrate that conditional dictionary uniqueness can coexist with an incorrect severity classification. Terminal-equivalent circuit parameters also place an exact structural limit on unknown-fault rejection. The appropriate engineering conclusion is to report conditional library consistency rather than unconditional diagnostic certainty.

## Data and declarations
The project repository is https://github.com/RV-crtl/Research/tree/main/P05-CircuitCert/open-library. The full executed case files, pilot archive and independent-formulation validation archive are presently preserved separately; repository reproduction sources and aggregate results are available. Validation summary and archive checksum are recorded in the validation subdirectory. A final data-availability statement requires the complete archive to be deposited and verified. Author must confirm funding and competing interests. No human or animal participants. ChatGPT (OpenAI) materially assisted research design, mathematical development, computation, analysis and manuscript drafting; the author must independently verify the content. No physical experiment or external peer review is claimed.

## References (working bibliography; verify final metadata)
1. One-class classifier based on SBT for analog circuit fault diagnosis. https://www.sciencedirect.com/science/article/abs/pii/S0263224107000267
2. A method for multiple soft fault diagnosis of linear analog circuits. https://www.sciencedirect.com/science/article/pii/S0263224118308297
3. Diagnosis of Analog Circuits: The Problem of Ambiguity of Test Equation Solutions. Electronics 13, 684 (2024). https://doi.org/10.3390/electronics13040684
4. Soft fault diagnosis in linear circuits: Test selection and non-iterative identification procedure. https://www.sciencedirect.com/science/article/pii/S0263224123006255
5. A survey on fault diagnosis of analog circuits: Taxonomy and state of the art. https://www.sciencedirect.com/science/article/pii/S1434841116308445
6. Set-membership methods in fault diagnosis and fault tolerant control. https://doi.org/10.2478/v10006-010-0046-y
7. Guaranteed model-based fault detection in cyber–physical systems: A model invalidation approach. Automatica 93, 476–488 (2018). https://www.sciencedirect.com/science/article/pii/S0005109818301274
8. Fault detection and identification relying on set-membership identifiability. https://www.sciencedirect.com/science/article/pii/S1367578813000114


## Final exact replay audit
All 384 distinct stored generating states were rechecked for exact gain disks, measurement residual bounds and membership in the declared dictionary. All passed. The 112 positive witnesses and 34 competing hypothesis exclusions were replayed from the original validation archive; both exact exclusion and singleton CSV files reproduced byte-for-byte. The 768 paired screening rows and 4,160 fitting records were counted from archived output, not rerun in full. The final submission package includes both original evidence ZIPs and the replay script.

Recent relevant work: P. Sidyk, Diagnosis methods — or perhaps methods for solving inverse problems? On ambiguity groups and measurement accuracy in the diagnosis of linear analog circuits, International Journal of Electronics and Telecommunications (2026), https://doi.org/10.24425/ijet.2026.6332. This limits the contribution to the application-specific quantitative benchmark and exact severity counterexamples; it is not a new general ambiguity theorem.
