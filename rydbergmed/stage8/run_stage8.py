"""Within-run cross-validation of empirical illumination diversity. Not paired experimental validation.
Usage: python run_stage8.py FIG13_RETURN.zip [output_dir]
"""
import sys, io, zipfile, pathlib, json, hashlib
import numpy as np
import pandas as pd
from scipy.interpolate import interp1d,PchipInterpolator
from scipy.special import ndtr
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
src=pathlib.Path(sys.argv[1]);out=pathlib.Path(sys.argv[2] if len(sys.argv)>2 else 'results');out.mkdir(parents=True,exist_ok=True)
with zipfile.ZipFile(src) as z:
 assert z.testzip() is None
 v=np.loadtxt(io.BytesIO(z.read('Run_1_UCA.txt'))); p=(np.loadtxt(io.BytesIO(z.read('Run_1_Powers_on.npy')))-np.loadtxt(io.BytesIO(z.read('Run_1_Powers_off.npy')))).mean(0)
 d=pd.read_csv(z.open('run4_means.csv'));d['signal']=d.on_mean_counts-d.off_mean_counts
 g=d.pivot(index='voltage_V',columns='repeat',values='signal'); assert g.shape==(26,3)
cal={'linear':interp1d(v,p),'pchip':PchipInterpolator(v,p)}
# Source-equivalent coordinates; no absolute sample or detector power calibration.
curves={k:np.array([cf(g.index)[::-1],*g.to_numpy()[::-1].T]) for k,cf in cal.items()}
lo,hi=.005,.8
q=np.geomspace(lo,hi,801); truth=np.geomspace(lo,hi,81)
assert all(np.all(np.diff(c[0])>0) for c in curves.values())
# Fixed T=.4s total on/off (single .2+.2); dual divides time, independent white noise assumed.
# Budget average factor <=.75; single .75 and dual (1,.5) exact equal energy; low single uses less.
designs={'single_full':([1],[1]),'single_matched':([.75],[1]),'single_low':([.1],[1]),'dual_half':([1,.5],[.5,.5]),'dual_quarter':([1,.25],[.5,.5]),'dual_low':([.1,.5],[.5,.5])}
# Training-only minimax discrete separation for a single factor, using fixed noise and relative resolution of 10%.
mask=np.abs(np.log(q[:,None]/q[None,:]))>=np.log(1.1)
rows=[]; robust=[]; choices=[]
for fold in range(3):
 train=[i for i in range(3) if i!=fold]
 def pred(k,xx,fac,rep=None):
  c=curves[k];yy=c[1:][train].mean(0) if rep is None else c[1+rep]
  return np.array([np.interp(xx*a,c[0],yy) for a in fac]).T
 scores=[]
 for a in np.geomspace(.03,.75,41):
  worst=min(np.min(np.abs(pred(k,q,[a])-pred(k,q,[a]).T)[mask]) for k in cal)
  scores.append((worst,a))
 a=max(scores)[1]; choices.append({'fold':fold,'single_factor':a,'min_separation_counts':max(scores)[0]})
 dd={**designs,'single_tuned':([a],[1])}
 for name,(fac,frac) in dd.items():
  fac,frac=np.array(fac),np.array(frac);w=np.sqrt(frac)
  templates={k:pred(k,q,fac)*w for k in cal}
  for actual in cal:
   signal=pred(actual,truth,fac,fold)
   for noise in (5.,15.,30.):
    # paired seed across calibration assumptions, designs with same number of acquisitions
    rng=np.random.default_rng(18319+fold*100+int(noise));nrep=40
    y=np.repeat(signal,nrep,axis=0)*w + rng.normal(0,noise,(len(truth)*nrep,len(fac)))
    tr=np.repeat(truth,nrep)
    for fitted in ('linear','pchip','union'):
     keys=list(cal) if fitted=='union' else [fitted]
     predset=np.concatenate([templates[k] for k in keys]);qs=np.tile(q,len(keys))
     err=[];cover=[];wide=[]
     # 2D or 1D residual distance; union of calibration interpolants, not calibrated confidence bounds.
     from scipy.stats import chi2
     threshold=chi2.ppf(.95,len(fac))*noise**2
     for start in range(0,len(y),256):
      yy=y[start:start+256];tt=tr[start:start+256];cost=np.sum((yy[:,None,:]-predset[None,:,:])**2,axis=-1)
      estimate=qs[cost.argmin(1)];err.extend(np.abs(estimate/tt-1))
      if fitted=='union':
       good=cost<=threshold;valid=good.any(1);lower=np.min(np.where(good,qs,np.inf),axis=1);upper=np.max(np.where(good,qs,-np.inf),axis=1)
       cover.extend(valid&(lower<=tt)&(tt<=upper));wide.extend(valid&((upper-lower)<=.2*tt))
     err=np.array(err)
     rows.append(dict(fold=fold,design=name,energy_factor=np.dot(fac,frac),actual=actual,fitted=fitted,noise_counts=noise,n=len(err),median_error_pct=100*np.median(err),p95_error_pct=100*np.quantile(err,.95),within10_pct=100*np.mean(err<=.1),gross_error_pct=100*np.mean(err>=.5),coverage_pct=100*np.mean(cover) if cover else np.nan,narrow_pct=100*np.mean(wide) if wide else np.nan))
# End-to-end nominal tissue task; 0.549 THz model, coherent Gaussian PSF, empirical response, 15-count white noise coefficient.
# Assume exactly known baseline, ideal transfer, no reference costs; not clinical sensitivity.
def idx(params,f):
 es,e2,ei,t1,t2=params;return np.sqrt(ei+(es-e2)/(1-2j*np.pi*f*t1)+(e2-ei)/(1-2j*np.pi*f*t2))
f=.549;c=299792458.;n=idx([76.5,3.9,2.1,10.3,.07],f);t=idx([77.9,4.3,2.5,9.1,.08],f);r=lambda a,b:(a-b)/(a+b);rn=r(1,n);rt=r(n,t)
tissue=[]
for depth in (0,25,50,100):
 z=rt*np.exp(4j*np.pi*f*1e12*n*depth*1e-6/c);rr=(rn+z)/(1+rn*z)
 for D in (.25,.5,1,2,5):
  # Gaussian amplitude width sqrt(2) times intensity width.
  w=1-np.exp(-D**2/(16*(.84/2.354820045)**2));k=abs(rn+w*(rr-rn))**2/abs(rn)**2
  for P in np.geomspace(.005,.7,61):
   for name,(fac,frac) in designs.items():
    vals=[]
    for ca,C in curves.items():
     for rep in range(3):
      a=np.array(fac);delta=np.interp(a*P*k,C[0],C[rep+1])-np.interp(a*P,C[0],C[rep+1]);vals.append(np.sqrt(np.dot(frac,delta**2))/15)
    tissue.append(dict(depth_um=depth,diameter_mm=D,baseline_mW=P,reflectivity_ratio=k,design=name,min_D=min(vals),max_D=max(vals),linear_receiver_fractional_contrast_pct=100*abs(k-1)))
D=pd.DataFrame(rows);D.to_csv(out/'inverse_folds.csv',index=False);pd.DataFrame(choices).to_csv(out/'training_choices.csv',index=False)
S=D.assign(matched=D.actual==D.fitted).groupby(['design','noise_counts','fitted','matched'],dropna=False).agg(median_fold_p95_pct=('p95_error_pct','median'),worst_fold_p95_pct=('p95_error_pct','max'),mean_within10_pct=('within10_pct','mean'),mean_gross_pct=('gross_error_pct','mean'),mean_coverage_pct=('coverage_pct','mean'),mean_narrow_pct=('narrow_pct','mean')).reset_index();S.to_csv(out/'inverse_summary.csv',index=False)
T=pd.DataFrame(tissue);T.to_csv(out/'tissue_task.csv',index=False)
print('choices',choices);print(D[(D.noise_counts==15)&(D.actual==D.fitted)].groupby('design')[['p95_error_pct','within10_pct','gross_error_pct']].mean());print('cross calibration',D[(D.noise_counts==15)&(D.actual!=D.fitted)&(D.fitted!='union')].groupby('design')[['p95_error_pct','within10_pct','gross_error_pct']].mean());print('union',D[(D.noise_counts==15)&(D.fitted=='union')].groupby('design')[['coverage_pct','narrow_pct']].mean());print('tissue',T[(T.diameter_mm==.5)&(T.depth_um==0)].groupby('design').min_D.agg(['min','max']));
fig,ax=plt.subplots(figsize=(9,4));g=D[(D.noise_counts==15)&(D.actual==D.fitted)].groupby('design').within10_pct.mean();g.plot.bar(ax=ax);ax.set(ylabel='Within 10% source-equivalent power (%)',ylim=(0,100));fig.tight_layout();fig.savefig(out/'inverse.png',dpi=160);plt.close(fig)
fig,ax=plt.subplots(figsize=(7,4));forplot=T[(T.diameter_mm==1)&(T.depth_um==0)];
for name in ('single_matched','single_low','dual_half'):
 u=forplot[forplot.design==name];ax.semilogx(u.baseline_mW,u.min_D,label=name)
ax.set(xlabel='Source-equivalent baseline (mW)',ylabel='Minimum conditional separation (noise units)');ax.legend();fig.tight_layout();fig.savefig(out/'task.png',dpi=160);plt.close(fig)
(out/'metadata.json').write_text(json.dumps({'input_sha256':hashlib.sha256(src.read_bytes()).hexdigest(),'fold_rows':len(D),'synthetic_estimates':int(D.n.sum()),'tissue_rows':len(T),'seed':18319,'note':'Within-run holdout; interpolation creates synthetic paired acquisitions; no clinical validation or measured time scaling.'},indent=2))
