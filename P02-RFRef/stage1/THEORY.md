# P02 RFRef: mathematical research note

Scope: fixed-frequency, time-varying one-port reflection measurement, exact-arithmetic analysis. Not a proof of originality, traceability, or hardware accuracy.

## Error model and identifiability

m(t,x)=d(t)+g(t)x/(1-s(t)x). Assume g nonzero, |s|<=S<1, passive DUT |x|<=1. The nominal reference coefficients are r=-1,0,+1. Write a=d, b=g-ds, c=s. Then m(1-cx)=a+bx.

Two ideal standards +/-1 cannot fix a general Möbius map: for real |k|<1, T_k(x)=(x+k)/(1+kx) preserves both and maps 0 to k. Replacing x by T_k(x) and m by m composed with inverse T_k preserves all two-reference observations and the DUT observation. This is a structural nonidentifiability example (not a statement about every constrained error model). Three distinct known standards fix a nondegenerate Möbius map. The simulation uses k=.12+.03i to demonstrate fixed points and ambiguity at x=0 only; it does not assert that this complex-k transform maps the entire unit disk onto itself.

## Non-simultaneous reference measurements

Each reference is measured at l_i<0<r_i in dimensionless sample-slot units. Here l=(-3,-2,-1), r=(1,2,3). Let h_i(t)=m(t,Gamma_i) for the nominal standard. Timestamp-aware interpolation at t=0 is M_i=(r_i hobs_i(l_i)-l_i hobs_i(r_i))/(r_i-l_i). If |h_i''|<=L_i over the bracket, the complex interpolation error is bounded by L_i*(-l_i)*r_i/2, via the integral remainder with nonnegative kernel. A static standard coefficient error |delta Gamma|<=rho contributes at most G*rho/(1-S*(1+rho))^2 (when positive denominator), with G>=sup|g|. Additive observation noise has modulus <=e. Thus |M_i-h_i(0)|<=R_i=e+G*rho/(1-S*(1+rho))^2+L_i*(-l_i)*r_i/2.

For x constant with |x|=q, u=1-S*q>0, a sufficient second derivative bound is L(q)=D2+q*G2/u+2*q^2*G1*S1/u^2+q^2*G*S2/u^2+2*q^3*G*S1^2/u^3, where D2>=sup|d''|, G1,G2 bound derivatives of g, S1,S2 those of s. The smooth synthetic model uses complex sinusoidal perturbations with known maxima. The first disk experiment uses per-specimen amplitude information (optimistic); sharpen.js also tests fixed global maxima, not specimen-specific amplitudes.

Let n=M_-, d0=M_0, p=M_+. Then chat=(n+p-2*d0)/(p-n), ahat=d0, bhat=p-d0-p*chat, xhat=(y-ahat)/(bhat+y*chat). Singular denominators invalidate the reconstruction. This is classical three-standard calibration applied to interpolated reference values.

## Structure-aware exact-arithmetic bound

Let Ahat have rows [1,r_i,r_i*M_i] for r_i=-1,0,1. Let beta=(a,b,c)^T at t=0. Ahat*(betahat-beta)=e_ref where |e_ref_i|<=R_i*(1+S*|r_i|)=E_i. This follows from substituting M_i=h_i(0)+delta_i; the residual is delta_i*(1-c*r_i). For DUT observation y=m(0,x)+eta, |eta|<=e, let D=bhat+y*chat. Direct subtraction gives D*(xhat-x)=eta*(1-c*x)-[1,x,y*x]*(betahat-beta).

With k=(y-p)/(p-n), define v0=(0,1,0), v1=(k,-1-2*k,1+k), in order (-,0,+). Elimination of delta a,b,c gives [1,x,y*x]*Ahat^-1=v0+x*v1. Hence

B0 = (e*(1+S)+sum_i (|v0_i|+|v1_i|)*E_i)/|D|.

Define L=sum_i |v1_i|*E_i. Since v0+x*v1=v0+xhat*v1+(x-xhat)*v1,

B1 = (e*(1+S)+sum_i |v0_i+xhat*v1_i|*E_i)/(|D|-L), if |D|>L; otherwise B1 is not available.

Take min(B0,B1) when both are available. No statistical independence is needed. This avoids repeated dependency inflation of elementary complex disk operations. It is a sufficient bound, not the exact feasible-set radius or a proven new theorem relative to all existing RF uncertainty methods. Binary64 implementation is not outward rounded; rigorous finite-precision evaluation remains outstanding. Near singularity, production code must reject or abstain.

## Fundamental limitations

A reference-only observation schedule cannot distinguish a DUT-only additive impulse from a change of the DUT coefficient without more assumptions or another independent observation. For any smooth reference trace with |h''|<=L and endpoint observations alone, curvature uncertainty is intrinsic; a parabolic perturbation zero at both endpoints has midpoint magnitude L*(b-a)^2/8. Other measurements may constrain this uncertainty; this is a single-trace lower-bound example, not a global bound for all joint calibration schemes.

The estimator is retrospective: post-DUT references at +1,+2,+3 are required. No claim of causal real-time estimation. The trial-level error models are dimensionless and not empirically calibrated, with uncharacterised switching, standard parasitics, independent path drift, IQ imbalance and receiver noise. Synthetic uncertainty disks for nominal +/-1 references can include non-passive values, intentionally a conservative mathematical model rather than a physical calibration-kit model. Neither continuous DUT tracking nor a hardware implementation has been demonstrated.
