"""Anchor-preserving ambiguity witness. No inference of actual detector error."""
import io, zipfile, sys, pathlib, json, hashlib
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from scipy.interpolate import interp1d
src=pathlib.Path(sys.argv[1]); out=pathlib.Path(sys.argv[2] if len(sys.argv)>2 else 'results');out.mkdir(parents=True,exist_ok=True)
with zipfile.ZipFile(src) as z:
 assert z.testzip() is None
 v=np.loadtxt(io.BytesIO(z.read('Run_1_UCA.txt')))
 d=np.loadtxt(io.BytesIO(z.read('Run_1_Powers_on.npy')))-np.loadtxt(io.BytesIO(z.read('Run_1_Powers_off.npy')))
 raw=np.genfromtxt(z.open('run4_means.csv'),delimiter=',',names=True)
p=d.mean(0); ix=np.where(np.isclose(v,2.6))[0].item(); U,L=p[ix:ix+2];a0=.05;P=.205;Q=.310
assert L<a0*P<P<U and L<a0*Q<Q<U
xx=np.array([L,a0*P,P,U]); yy=np.array([L,a0*Q,Q,U]);assert (np.diff(xx)>0).all() and (np.diff(yy)>0).all()
def warp(x): return np.where((x>L)&(x<U),np.interp(x,xx,yy),x)
def inv(x): return np.where((x>L)&(x<U),np.interp(x,yy,xx),x)
k=(v>=2.5-1e-9)&(v<=2.8+1e-9); vc=v[k]; pc=p[k];assert np.all(np.diff(pc)<0)
volt=np.unique(raw['voltage_V']);counts=np.array([(raw['on_mean_counts'][raw['voltage_V']==t]-raw['off_mean_counts'][raw['voltage_V']==t]).mean() for t in volt]);H=interp1d(volt,counts);V=interp1d(pc[::-1],vc[::-1]);F=lambda x:H(V(x));a=np.linspace(a0,1,10001);s=F(a*P);t=F(inv(a*Q));err=float(np.max(abs(s-t)));assert err<1e-8 and np.max(abs(warp(p)-p))==0
lim=a0*U/L;bound=(lim-1)/(lim+1);witness=(Q-P)/(Q+P);eps=.1
peak_v=volt[counts.argmax()];assert 2.6<peak_v<2.7
result=dict(input_sha256=hashlib.sha256(src.read_bytes()).hexdigest(),lower_anchor_mW=float(L),upper_anchor_mW=float(U),anchor_ratio=float(U/L),lower_anchor_repeats_mW=d[:,ix+1].tolist(),upper_anchor_repeats_mW=d[:,ix].tolist(),peak_voltage_V=float(peak_v),peak_counts=float(counts.max()),attenuation_min=a0,witness_P_mW=P,witness_Q_mW=Q,witness_minimax_error=witness,supremum_local_gap_bound=float(bound),supremum_power_ratio=float(lim),maximum_signal_discrepancy_counts=err,maximum_anchor_discrepancy_mW=float(np.max(abs(warp(p)-p))),attenuation_threshold_to_remove_this_10pct_obstruction=float((1+eps)/(1-eps)*L/U),note='Assumes exact mean anchors and arbitrary continuous strictly increasing reparameterisations on the gap. Not a measured uncertainty range; no claim of actual error. Local interval is compatible with strictly decreasing nominal power vs control voltage. Other noisy near-zero anchors are held fixed, not asserted monotone.')
(out/'anchor_result.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
np.savetxt(out/'witness.csv',np.column_stack((a[::100],a[::100]*P,a[::100]*Q,s[::100],t[::100])),delimiter=',',header='attenuation,P_model1_mW,Q_model2_mW,signal1_counts,signal2_counts',comments='')
fig,ax=plt.subplots(figsize=(7,4));vv=np.linspace(2.5,2.8,1001);pbase=np.interp(vv,vc,pc);ax.plot(vv,pbase,label='Nominal linear calibration');ax.plot(vv,warp(pbase),label='Anchor-preserving alternative');ax.scatter(vc,pc,label='Archived anchors',zorder=3);ax.set(xlabel='UCA control voltage (V)',ylabel='Source power (mW)');ax.legend();fig.tight_layout();fig.savefig(out/'calibration_witness.png',dpi=180);plt.close(fig)
fig,ax=plt.subplots(figsize=(7,4));ax.plot(a,s,label=f'Model 1, P={P:.3f} mW');ax.plot(a,t,'--',label=f'Model 2, Q={Q:.3f} mW');ax.set(xlabel='Relative illumination factor',ylabel='Fluorescence difference (counts)');ax.legend();fig.tight_layout();fig.savefig(out/'indistinguishable_signals.png',dpi=180);plt.close(fig)
