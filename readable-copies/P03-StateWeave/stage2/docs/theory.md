# Candidate mathematical formulation (research note, not a proof of novelty)

Let all stable filters have state-space matrices A_i,B_i,C_i,D_i; transform each observable realization by the Cholesky factor T_i of its observability Gramian Q_i=T_i^T T_i, so that in transformed coordinates A_i^T A_i+C_i^T C_i=I. For a frozen active mode, squared state error equals the energy of its future homogeneous output error. With further switches this is the hypothetical no-further-switch energy, not cumulative output energy.

## Weighted history
Set max(rho(A_i)^2,rho(F)^2)<lambda<1. Let h_t[k]=lambda^(k/2) u[t-1-k], k>=0. Track E_t=||h_t||^2 by E_(t+1)=lambda E_t+u[t]^2. Zero prehistory is assumed for numerical trials. Any bounded input |u|<=U implies E_t<=U^2/(1-lambda). The target state kernel K_i=[B_i,A_i B_i/sqrt(lambda),...] and memory kernel L=[G,F G/sqrt(lambda),...] are bounded linear maps from l2. A stable linear memory can be whitened so L L^T=I. Define R_i=K_i L^T, V_ij=K_i K_j^T-R_i R_j^T. All fixed quantities come from a discrete Lyapunov equation on the stacked bank and shared memory.

## Baseline and first attempt
The minimum-norm history compatible with z=Lh is L^T z, and the residual norm is at most r0=sqrt(E-||z||^2). Thus the memory-only estimate R_j z has radius gamma_j*r0, gamma_j=sqrt(lambda_max(V_jj)). If a is the actual outgoing state and ||a-K_i h||<=b, consider a_j=R_j z+S(a-R_i z). The conservative bound is r0 sqrt(lambda_max(V_jj-S V_ij-V_ji S^T+S V_ii S^T))+||S|| b. A search along the segment from zero to V_ji V_ii^+ always includes the baseline. Propagate b over a dwell of d using ||A_i^d||. This was numerically too conservative for rapid switching.

## Correlation-aware formulation
Treat a=U_t h_t as an exact linear observation for a fixed realized sequence of switching maps. The operator U_t is never explicitly stored. Let q=[x_1^*;...;x_M^*;z]=K h, with q'=H q+J u, H=blockdiag(A_1,...,A_M,F). Define P=K K^T, X=K U_t^T, W=U_t U_t^T. P solves P=H P H^T/lambda+J J^T. Initial actual state equals the initially active target state for zero history, so X and W can be initialized from the corresponding stationary subblocks of P; this extends the linear operator to hypothetical nonzero past histories, hence may overbound a strictly zero-padded history. During an active mode i:

X' = H X A_i^T/lambda + J B_i^T
W' = A_i W A_i^T/lambda + B_i B_i^T.

Over d samples the equivalent event-only formula is

X_d = P_:i + H^d (X-P_:i) (A_i^d)^T/lambda^d
W_d = P_ii + A_i^d (W-P_ii) (A_i^d)^T/lambda^d.

Here P_:i refers to the target state block. These follow by subtracting the fixed-point recurrences and iterating. At switch, define Z=X_z^T, V=W-Z Z^T, D=U_t-Z L. Then V=D D^T. Let N be the whitening transform of retained positive eigendirections of V. The whitened innovation w=N(a-Z z) is an exact measurement of the weighted history with rows orthonormal and orthogonal to L. The augmented observation map M=[L;N D] thus obeys M M^T=I. Let T_j=(X-P_:z Z^T)_j N^T. Incoming reconstruction is

xhat_j = R_j z + T_j w = (R_j-T_j N Z)z + T_j N a.

Residual covariance M_j=V_jj-T_j T_j^T. Certificate:

b_j = sqrt(lambda_max(M_j)) sqrt(E-||z||^2-||w||^2).

### Proof of conditional optimality and safety (exact arithmetic)
Given observations m=M h, the orthogonal decomposition h=M^T m+v gives Mv=0 and ||v||^2<=E-||m||^2. The admissible target set is the translated image of a ball under K_j(I-M^T M); it is centrally symmetric, with Chebyshev center K_j M^T m. The radius equals the operator norm times the remaining radius, achieved along a top right singular direction whenever that radius is positive. This establishes conditional minimax optimality over the enlarged history ball for the retained observations, not for discarded directions or all extra physical constraints. Since adding orthonormal rows can only decrease both the remaining norm and the residual operator norm, the certified radius cannot exceed the memory-only radius at the same event. It does not imply smaller actual error for every input. A finite bank and bounded E give a uniform bound across arbitrary sequences of switches; during a dwell A_i is nonexpansive in its observability coordinates. This is not a proof of stability of arbitrary physical feedback systems.

At reset with matrices R=R_j-T_j N Z, S=T_j N, update the operator U_new=R L+S U_t, hence X_new=P_:z R^T+X S^T and W_new=R R^T+S W S^T+R X_z S^T+S X_z^T R^T (L L^T=I). These identities keep correlations with the actual state, without treating previous error as independent noise. The finite-dimensional implementation tracks the operator's Gram products exactly in ideal arithmetic.

## Research gap and next extension
Classical projection/optimal recovery and switched Gramians are not novel. Candidate contribution is their specific eventwise integration for counterfactual filter states with on-demand, history-dependent certificates, and practical event-only propagation. Need a convincing scalable implementation: current metadata X and W costs (N_total+r)*d+d^2 scalars, plus model data, and can exceed full filter-bank state RAM. Investigate block-structured updates, offline reset-map libraries, compressed/certified cross-Gramians, genuinely unknown filter requests, and finite-precision error propagation. No universal computational advantage claimed.
