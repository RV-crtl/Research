# RFRef Stage 2 — theory and limitations

## 1. Scope
Time-varying one-port three-term calibration at a fixed, unspecified frequency. Stage 1 equations are retained. All statements about guarantees below refer to exact arithmetic with valid stated bounds. Numerical implementation uses binary64 and has no outward rounding. Simulated noise is bounded, not Gaussian. This is not a calibrated VNA.

## 2. Independent bounded-drift trajectories
For each complex coefficient d,g,s, use nominal b plus complex amplitude A times a scalar f(t). In quadratic tests f(t)=r+q*w*t+s*(w*t)^2, |r|+|q|+|s|=1. Tanh tests use tanh(w*t+phase). For |t|<=3, w<=.2, both satisfy |f|<=1, |f'|<=1.2*w, |f''|<=2*w^2. Fixed global amplitude bounds for d,g,s are .035,.12,.055. Apply Stage 1 reference error formula using these derivatives; no specimen-specific drift amplitudes. Standard perturbation radius e/2; additive measurement disk e. Open/short perturbations are synthetic and not constrained to passive standards.

## 3. Angular-sector enclosure of relaxed feasible set
For the Stage 1 estimated reflection xhat, denominator D (magnitude), reference-residual bounds E_i and vectors v0,v1, any physically compatible passive x satisfies

D*|x-xhat| <= F(x) = e*(1+S*min(1,|x|)) + sum_i E_i*|v0_i+x*v1_i|.

This is a necessary condition, not the exact physical feasible set. It relaxes the relationships between calibration residuals and the DUT noise. It is equivalent to an independent residual-disk relaxation for fixed x inside the unit disk, without the additional beta/standard constraints. We intentionally allow candidate x outside the unit disk in the outer search; clipping the first term still safely extends the necessary condition.

F is Lipschitz with L=e*S+sum_i E_i*|v1_i|. The analytic Stage 1 radius B provides an initial enclosure. If D>L, choose N equally spaced angles phi_j. For any radius r<=B, the nearest sampled ray is within distance <=2*r*sin(pi/(2*N)); thus evaluate each ray with fixed slack L*B*2*sin(pi/(2*N)). Along a ray, D*r-F(xhat+r*exp(j*phi_j))-slack is strictly increasing (slope in difference-quotient sense at least D-L). Bisection gives a conservative upper endpoint for each ray, capped at B, and maximum over rays bounds every feasible radius. N=128, 26 bisections. This is a numerical enclosure of a relaxed feasible set, not rigorous floating-point interval optimization over the original calibration model. No claim of superiority to a complete global solver. Improvement was marginal.

## 4. Timing design
Enumerate 3! x 3!=36 reference orders using times -3,-2,-1 and +1,+2,+3. Select the minimum of the maximum analytic radius at 13 nominal DUT grid points (zero and 12 points on radius .9), for each of four known noise/drift regimes. This is a finite nominal-grid proxy, not a robust continuous minimax optimum. Compare to Stage 1 order and a symmetric order. Noise is paired by reference/side rather than absolute time. All schedules use the same seven complex measurements and three-slot retrospective latency. New independent random seed; no evaluation data used for selecting the order.

## 5. Simultaneous matched reference pilot
Let y_D=d+g*x/(1-s*x)+u+v+eta_D and y_P=d+u+delta_P+eta_P. Here u is an identical additive common disturbance in normalized measurement coordinates, v is confined to DUT path, |delta_P|<=m is residual pilot mismatch. |eta_D|,|eta_P|<=e. This is an assumed calibrated measurement architecture, not a claim that sharing an LO yields identical additive errors.

Set z=y_D-y_P. Then z=g*x/(1-s*x)+xi, |xi|<=2e+m+V when |v|<=V. Estimate xhat=z/(ghat+chat*z), with ghat=bhat+ahat*chat. Define y_corr=z+ahat, D=|ghat+chat*z|, and compute v1 from Stage 1 using y_corr. Since ghat-g=Delta b+ahat*Delta c+c*Delta a, |Delta g+z*Delta c|<=sum_i E_i*|v1_i|+S*E_0 = Lp, where E_0 is the matched reference residual radius. Subtract exact equations to get

D*|xhat-x| <= (2e+m+V)*(1+S)+Lp*|x|.

Using |x|<=1 gives B0=(n+Lp)/D; using |x|<=|xhat|+|xhat-x| gives B1=(n+Lp*|xhat|)/(D-Lp) when D>Lp. Use min of available bounds. n=(2e+m+V)*(1+S). No independence required. Pilot changes estimator, not just bound.

## 6. Detection and impossibility
Pilot residual y_P-M0=u+e_total with |e_total|<=T=R0+m+e. Alarm if |y_P-M0|>T. Under the model no false alarm when u=0; guaranteed alarm if |u|>2T. Smaller common disturbances need not be detected.

DUT-only v is absent from the pilot, so arbitrary v can exactly emulate a DUT coefficient change. More generally, in a local linearized multi-channel model delta y=J_x delta x+J_n delta n, local identification of a complex scalar DUT variation requires rank([J_n J_x])=rank(J_n)+1 over complex coordinates (or +2 for a general two-real-coordinate perturbation). If unrestricted nuisance includes a column equal to J_x, identifiability is impossible. A matched pilot does not observe a transient multiplicative tracking error acting on the DUT signal alone. Simultaneous reference channels help only for calibrated observable nuisance modes.

## 7. Decision
No dedicated hardware approved. Results show effective common additive cancellation by construction, not a new universal RF measurement capability. Timing proxy loses to original schedule; tighter sector bound offers negligible practical improvement. No full global-solver benchmark, calibrated drift model, hardware path calibration, time/frequency traceability, physical measurement, or established originality. Preserve as a useful simulation framework. A future revival needs a specific experimentally observable nuisance mode and a comparison against established differential/reference-receiver instruments.
